#!/usr/bin/env python3
"""Tidy's strict app release packaging boundary; never prints rejected paths/values."""
import argparse
import hashlib
import os
from pathlib import Path
import plistlib
import re
import stat
import struct
import sys
from tempfile import NamedTemporaryFile
import zipfile
import zlib
from xml.parsers.expat import ExpatError

APP = "Tidy.app"
BUNDLE_ID = "io.github.ajraba04.Tidy"
# Production target: generated Info/PkgInfo, executable, privacy manifest,
# English xcstrings, assets/icons, packaged MIT notice, and signing metadata.
REQUIRED = frozenset({
    "Contents/Info.plist",
    "Contents/MacOS/Tidy",
    "Contents/Resources/PrivacyInfo.xcprivacy",
    "Contents/Resources/LICENSE",
})
OPTIONAL = frozenset({
    "Contents/PkgInfo",
    "Contents/Resources/Assets.car",
    "Contents/Resources/AppIcon.icns",
    "Contents/Resources/Base.lproj/Localizable.strings",
    "Contents/Resources/en.lproj/Localizable.strings",
    "Contents/_CodeSignature/CodeResources",
    "Contents/CodeResources",  # Optional notarization ticket.
})
ALLOWED = REQUIRED | OPTIONAL
CHUNK = 1024 * 1024
MAX_FILE = 128 * CHUNK
FORBIDDEN_PAYLOAD = re.compile(
    rb"-----BEGIN (?:[A-Z0-9]+ )?PRIVATE KEY-----"
    rb"|\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}"
    rb"|AKIA[A-Z0-9]{16}|xox[baprs]-[A-Za-z0-9-]{20,})\b"
    rb"|runtime\.synthetic\.attestation|tidy-production-runtime-"
)


class BadPackage(Exception):
    """Arguments are safe diagnostic labels only."""


def parents(paths):
    return {"/".join(path.split("/")[:i]) for path in paths for i in range(1, len(path.split("/")))}


def digest(stream, size, *, scan=False):
    h = hashlib.sha256()
    remaining = size
    overlap = b""
    while remaining:
        block = stream.read(min(CHUNK, remaining))
        if not block:
            raise BadPackage("truncated payload")
        if scan:
            window = overlap + block
            if FORBIDDEN_PAYLOAD.search(window):
                raise BadPackage("sensitive or test-only payload marker")
            overlap = window[-512:]
        h.update(block)
        remaining -= len(block)
    if stream.read(1):
        raise BadPackage("payload longer than declared")
    return h.digest()


def original_bundle(app, license_path):
    if app.name != APP or not stat.S_ISDIR(app.lstat().st_mode):
        raise BadPackage("expected a real Tidy.app directory")
    return checked_bundle(app, license_path)


def checked_bundle(app, license_path):
    if not stat.S_ISDIR(app.lstat().st_mode):
        raise BadPackage("app bundle is not a real directory")
    files = {}

    def walk(directory):
        for item in directory.iterdir():
            rel = item.relative_to(app).as_posix()
            meta = item.lstat()
            if stat.S_ISDIR(meta.st_mode) and rel in parents(ALLOWED):
                walk(item)
            elif stat.S_ISREG(meta.st_mode) and rel in ALLOWED:
                if meta.st_nlink != 1 or not 0 < meta.st_size <= MAX_FILE:
                    raise BadPackage("invalid file size or link count in app")
                if rel == "Contents/MacOS/Tidy" and not meta.st_mode & stat.S_IXUSR:
                    raise BadPackage("app executable is not executable")
                with item.open("rb") as stream:
                    files[rel] = (meta.st_size, digest(stream, meta.st_size, scan=True))
            else:
                raise BadPackage("unexpected app member or link")
    walk(app)
    if not REQUIRED.issubset(files):
        raise BadPackage("required app files are missing")
    plist_path = app / "Contents/Info.plist"
    if files["Contents/Info.plist"][0] > CHUNK:
        raise BadPackage("unreasonable app plist size")
    info = plistlib.loads(plist_path.read_bytes())
    if not isinstance(info, dict) or (
        info.get("CFBundleIdentifier"), info.get("CFBundleExecutable")
    ) != (BUNDLE_ID, "Tidy"):
        raise BadPackage("not the production Tidy target")
    with license_path.open("rb") as stream:
        if digest(stream, files["Contents/Resources/LICENSE"][0]) != files["Contents/Resources/LICENSE"][1]:
            raise BadPackage("bundled license does not match the repository notice")
    return files


def verify_zip(files, path):
    expected = {f"{APP}/{rel}": (size, sha) for rel, (size, sha) in files.items()}
    directories = parents(expected)
    seen = set()
    with zipfile.ZipFile(path) as archive, path.open("rb") as raw:
        if archive.comment:
            raise BadPackage("unexpected archive comment")
        # Do not allow an opaque suffix, split archive or unused extra payload.
        raw.seek(-22, os.SEEK_END)
        end_offset = raw.tell()
        eocd = raw.read(22)
        sig, disk, cd_disk, items_here, items_all, cd_size, cd_offset, comment = struct.unpack(
            "<4sHHHHIIH", eocd
        )
        if (sig != b"PK\x05\x06" or disk or cd_disk or comment or
                items_here != items_all or items_all != len(archive.infolist()) or
                cd_offset != archive.start_dir or cd_size + cd_offset != end_offset):
            raise BadPackage("unexpected archive footer")
        # Early bound: a malicious appendix cannot expand processing or diagnostics.
        if len(archive.infolist()) > len(expected) + len(directories):
            raise BadPackage("too many ZIP members")
        offset = 0
        for info in archive.infolist():
            if offset != info.header_offset:
                raise BadPackage("unexpected bytes between archive members")
            raw.seek(offset)
            header = raw.read(30)
            if len(header) != 30 or header[:4] != b"PK\x03\x04":
                raise BadPackage("invalid local ZIP header")
            flags, = struct.unpack_from("<H", header, 6)
            name_size, extra_size = struct.unpack_from("<HH", header, 26)
            encoded_name = info.orig_filename.encode("utf-8" if flags & 0x800 else "cp437")
            if flags & 0x9 or extra_size or raw.read(name_size) != encoded_name:
                raise BadPackage("unexpected local ZIP filename or metadata")
            offset += 30 + name_size + info.compress_size
            name = info.orig_filename
            directory = name.endswith("/")
            key = name[:-1] if directory else name
            mode = info.external_attr >> 16
            if name != info.filename or key in seen or info.comment or info.extra or info.flag_bits & 1:
                raise BadPackage("ambiguous or unexpected ZIP metadata")
            seen.add(key)
            if directory:
                if key not in directories or not stat.S_ISDIR(mode) or info.file_size:
                    raise BadPackage("unexpected ZIP directory")
                continue
            if key not in expected or not stat.S_ISREG(mode):
                raise BadPackage("unexpected ZIP member or link")
            if key == f"{APP}/Contents/MacOS/Tidy" and not mode & stat.S_IXUSR:
                raise BadPackage("ZIP executable lost its mode")
            size, sha = expected[key]
            if info.file_size != size:
                raise BadPackage("ZIP member size differs from built app")
            with archive.open(info) as stream:
                if digest(stream, size) != sha:
                    raise BadPackage("ZIP member differs from built app")
        if offset != archive.start_dir:
            raise BadPackage("extra local ZIP payload")
    if not expected.keys() <= seen:
        raise BadPackage("ZIP omits expected app files")


def write_zip(app, files, output):
    # Write only reviewed regular files. Do not carry macOS sidecars, arbitrary
    # xattrs, symlinks, host timestamps, owner IDs, or ZIP comments forward.
    with NamedTemporaryFile(prefix=".tidy-zip-", dir=output.parent, delete=False) as temp:
        scratch = Path(temp.name)
    try:
        with zipfile.ZipFile(scratch, "w", zipfile.ZIP_DEFLATED, allowZip64=False) as archive:
            for rel in sorted(files):
                info = zipfile.ZipInfo(f"{APP}/{rel}")
                info.create_system = 3
                mode = 0o755 if rel == "Contents/MacOS/Tidy" else 0o644
                info.external_attr = (stat.S_IFREG | mode) << 16
                info.compress_type = zipfile.ZIP_DEFLATED
                with (app / rel).open("rb") as source, archive.open(info, "w") as target:
                    while chunk := source.read(CHUNK):
                        target.write(chunk)
        verify_zip(files, scratch)
        os.chmod(scratch, 0o644)
        scratch.replace(output)
    finally:
        scratch.unlink(missing_ok=True)


def verify_dmg(files, root, license_path):
    if not stat.S_ISDIR(root.lstat().st_mode):
        raise BadPackage("DMG root is not a real directory")
    entries = {item.name: item for item in root.iterdir()}
    if set(entries) != {APP, "Applications"}:
        raise BadPackage("unexpected DMG root members")
    link = entries["Applications"]
    if not stat.S_ISLNK(link.lstat().st_mode) or os.readlink(link) != "/Applications":
        raise BadPackage("unexpected Applications link")
    if checked_bundle(entries[APP], license_path) != files:
        raise BadPackage("DMG bundle differs from built app")


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("mode", choices=("bundle", "create-zip", "check-zip", "dmg-root"))
    cli.add_argument("app", type=Path)
    cli.add_argument("artifact", type=Path, nargs="?")
    cli.add_argument("--license", type=Path, required=True)
    args = cli.parse_args()
    if (args.artifact is None) != (args.mode == "bundle"):
        cli.error("artifact required except in bundle mode")
    try:
        files = original_bundle(args.app, args.license)
        if args.mode == "create-zip":
            write_zip(args.app, files, args.artifact)
        elif args.mode == "check-zip":
            verify_zip(files, args.artifact)
        elif args.mode == "dmg-root":
            verify_dmg(files, args.artifact, args.license)
    except BadPackage as error:
        print(f"Release packaging denied: {error}", file=sys.stderr)
        return 1
    except (OSError, ValueError, RuntimeError, ExpatError, plistlib.InvalidFileException,
            struct.error, zlib.error, zipfile.BadZipFile):
        print("Release packaging denied: unable to read or verify artifact. Details withheld.", file=sys.stderr)
        return 1
    print(f"PASS: {args.mode}; {len(files)} allowlisted app files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

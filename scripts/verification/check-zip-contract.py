#!/usr/bin/env python3
"""Compare the current ZIP command with the reviewed candidate, on inert fixtures."""
import hashlib
from pathlib import Path
import os
import plistlib
import subprocess
import sys
import tempfile
import types
import zipfile

ROOT = Path(__file__).resolve().parents[2]
PIN = '3319a23807a1be6730950ce6d29f8d2792b514a595575a5d65f0e208e6c910d1'


def main():
    source = Path(sys.argv[1]).read_bytes()
    if hashlib.sha256(source).hexdigest() != PIN:
        raise SystemExit('Candidate code differs from inspected hash; review before running')
    # Compile inspected source in memory: no writes or pycache in the candidate.
    gate = types.ModuleType('reviewed_package')
    exec(compile(source, '<reviewed-package>', 'exec'), gate.__dict__)
    release = (ROOT / 'scripts/make-release.sh').read_text()
    command = 'ditto -c -k --keepParent "$APP_PATH" "$ZIP_PATH"'
    if command not in release:
        raise SystemExit('Release ZIP command changed; reconcile this check')
    with tempfile.TemporaryDirectory(prefix='tidy-zip-contract-') as scratch:
        base = Path(scratch)
        app = base / 'Tidy.app'
        payloads = {
            'Contents/Info.plist': plistlib.dumps({'CFBundleIdentifier': gate.BUNDLE_ID,
                                                   'CFBundleExecutable': 'Tidy'}),
            'Contents/MacOS/Tidy': b'INERT synthetic executable placeholder\n',
            'Contents/Resources/PrivacyInfo.xcprivacy': plistlib.dumps({}),
            'Contents/Resources/LICENSE': (ROOT / 'LICENSE').read_bytes(),
        }
        for rel, data in payloads.items():
            path = app / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
            path.chmod(0o755 if rel.endswith('MacOS/Tidy') else 0o644)
        files = gate.original_bundle(app, ROOT / 'LICENSE')
        legacy = base / 'legacy.zip'
        subprocess.run(['/usr/bin/ditto', '-c', '-k', '--keepParent', str(app), str(legacy)], check=True)
        with zipfile.ZipFile(legacy) as archive:
            print('Current ditto: members=%d, metadata entries=%d' % (
                len(archive.infolist()), sum(bool(i.extra) or i.filename.startswith('__MACOSX/')
                                            for i in archive.infolist())))
        try:
            gate.verify_zip(files, legacy)
        except gate.BadPackage as error:
            print('CONFIRMED current ZIP incompatible with strict candidate: ' + str(error))
        else:
            raise AssertionError('Expected metadata mismatch absent; review contract assumptions')
        first, second = base / 'first.zip', base / 'second.zip'
        gate.write_zip(app, files, first)
        for rel in payloads:
            os.utime(app / rel, (1700000000, 1700000000))
        subprocess.run(['/usr/bin/xattr', '-w', 'com.apple.metadata:tidyFixture',
                        'synthetic', str(app / 'Contents/Resources/LICENSE')], check=True)
        gate.write_zip(app, gate.original_bundle(app, ROOT / 'LICENSE'), second)
        gate.verify_zip(files, second)
        assert first.read_bytes() == second.read_bytes(), 'Host metadata changed candidate ZIP'
        print('PASS candidate ZIP: identical bytes after timestamps/xattr changes; strict gate accepted')
    print('PASS disposable contract comparison; no extraction, signing, build or DMG')


if __name__ == '__main__':
    main()

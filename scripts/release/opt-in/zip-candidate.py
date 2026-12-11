#!/usr/bin/env python3
"""Opt-in ZIP-only candidate: stage, embed MIT notice, allowlist, write, verify."""
import argparse
import hashlib
from pathlib import Path
import shutil
import stat
import tempfile
import types

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PIN = '3319a23807a1be6730950ce6d29f8d2792b514a595575a5d65f0e208e6c910d1'


def package(app, output):
    source = (HERE / 'package.py').read_bytes()
    if hashlib.sha256(source).hexdigest() != PIN:
        raise ValueError('Reviewed packaging source hash changed')
    gate = types.ModuleType('pinned_package')
    exec(compile(source, '<pinned-package>', 'exec'), gate.__dict__)
    app, output = Path(app), Path(output)
    if app.name != 'Tidy.app' or not stat.S_ISDIR(app.lstat().st_mode):
        raise ValueError('Expected real Tidy.app directory')
    if output.exists() or output.is_symlink():
        raise ValueError('Output already exists')
    # Reject links and special files before copying; never follow source links.
    for path in app.rglob('*'):
        mode = path.lstat().st_mode
        if not (stat.S_ISDIR(mode) or stat.S_ISREG(mode)) or (
                stat.S_ISREG(mode) and path.stat().st_nlink != 1):
            raise ValueError('Source contains links or special files')
    with tempfile.TemporaryDirectory(prefix='tidy-opt-in-zip-') as scratch:
        staged = Path(scratch) / 'Tidy.app'
        shutil.copytree(app, staged, symlinks=True)
        notice = staged / 'Contents/Resources/LICENSE'
        notice.parent.mkdir(parents=True, exist_ok=True)
        notice.write_bytes((ROOT / 'LICENSE').read_bytes())
        notice.chmod(0o644)
        files = gate.original_bundle(staged, ROOT / 'LICENSE')
        gate.write_zip(staged, files, output)
        gate.verify_zip(files, output)
    print('PASS: staged license, allowlist, ZIP write and verification; source unchanged')


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('app', type=Path)
    cli.add_argument('output', type=Path)
    args = cli.parse_args()
    package(args.app, args.output)

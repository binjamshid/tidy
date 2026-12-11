#!/usr/bin/env python3
"""Disposable ditto ZIP exercise. Never reads or executes a real app."""
from pathlib import Path
import stat
import subprocess
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[2]


def verify(path, expected):
    with zipfile.ZipFile(path) as archive:
        files = [entry for entry in archive.infolist() if not entry.is_dir()]
        names = [entry.filename for entry in files]
        if len(names) != len(set(names)) or set(names) != set(expected):
            raise ValueError('Unexpected, missing or duplicate ZIP member')
        for entry in files:
            content, mode = expected[entry.filename]
            if archive.read(entry) != content:
                raise ValueError('ZIP member bytes changed')
            if stat.S_IMODE(entry.external_attr >> 16) != mode:
                raise ValueError('ZIP member mode changed')


def main():
    license_bytes = (ROOT / 'LICENSE').read_bytes()
    # Deliberately inert text, never a Mach-O or runnable script.
    expected = {
        'Tidy.app/Contents/MacOS/Tidy': (b'SYNTHETIC ONLY - DO NOT EXECUTE\n', 0o755),
        'Tidy.app/Contents/Resources/LICENSE': (license_bytes, 0o644),
        'Tidy.app/Contents/Resources/fixture.txt': (b'ZIP round trip\n', 0o644),
    }
    with tempfile.TemporaryDirectory(prefix='tidy-synthetic-zip-') as scratch:
        base = Path(scratch)
        for name, (content, mode) in expected.items():
            target = base / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(content)
            target.chmod(mode)
        output = base / 'synthetic.zip'
        subprocess.run(['/usr/bin/ditto', '-c', '-k', '--norsrc', '--keepParent',
                        str(base / 'Tidy.app'), str(output)], check=True)
        verify(output, expected)
        print('PASS: ditto ZIP layout, bytes, modes and MIT attribution')
        # Exercise rejection on actual ZIP files, without extracting any member.
        mutations = {
            'extra': {**expected, '../outside': (b'bad', 0o644)},
            'missing': {k: v for k, v in expected.items() if not k.endswith('LICENSE')},
            'bytes': {**expected, 'Tidy.app/Contents/Resources/fixture.txt': (b'changed', 0o644)},
            'mode': {**expected, 'Tidy.app/Contents/MacOS/Tidy': (expected['Tidy.app/Contents/MacOS/Tidy'][0], 0o644)},
        }
        for label, members in mutations.items():
            bad = base / (label + '.zip')
            with zipfile.ZipFile(bad, 'w') as archive:
                for name, (content, mode) in members.items():
                    info = zipfile.ZipInfo(name)
                    info.create_system = 3
                    info.external_attr = (stat.S_IFREG | mode) << 16
                    archive.writestr(info, content)
            try:
                verify(bad, expected)
            except ValueError:
                print('PASS: rejected ' + label)
            else:
                raise AssertionError('Accepted ' + label)
        print('PASS: temporary fixtures removed on exit; no app executed')


if __name__ == '__main__':
    main()

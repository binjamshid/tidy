"""Integration checks for the opt-in path, using inert fixtures only."""
import importlib.util
from pathlib import Path
import plistlib
import subprocess
import sys
import tempfile
import unittest
import zipfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


class CandidateTests(unittest.TestCase):
    def test_complete_path_and_source_preservation(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            app = base / 'Tidy.app'
            payload = {
                'Contents/Info.plist': plistlib.dumps({'CFBundleIdentifier': 'io.github.ajraba04.Tidy', 'CFBundleExecutable': 'Tidy'}),
                'Contents/MacOS/Tidy': b'INERT - never executed',
                'Contents/Resources/PrivacyInfo.xcprivacy': plistlib.dumps({}),
            }
            for rel, data in payload.items():
                p = app / rel
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_bytes(data)
                p.chmod(0o755 if rel.endswith('MacOS/Tidy') else 0o644)
            def run(output):
                return subprocess.run([sys.executable, '-B', str(HERE / 'zip-candidate.py'), str(app), str(output)], capture_output=True)
            first = base / 'first.zip'
            self.assertEqual(run(first).returncode, 0)
            self.assertFalse((app / 'Contents/Resources/LICENSE').exists())
            self.assertEqual({p.relative_to(app).as_posix(): p.read_bytes() for p in app.rglob('*') if p.is_file()}, payload)
            with zipfile.ZipFile(first) as archive:
                self.assertEqual(archive.read('Tidy.app/Contents/Resources/LICENSE'), (ROOT / 'LICENSE').read_bytes())
                self.assertTrue(all(not i.extra and not i.filename.startswith('__MACOSX/') for i in archive.infolist()))
            second = base / 'second.zip'
            self.assertEqual(run(second).returncode, 0)
            self.assertEqual(first.read_bytes(), second.read_bytes())
            self.assertNotEqual(run(first).returncode, 0)
            (app / 'Contents/Resources/unexpected.txt').write_bytes(b'inert')
            denied = base / 'denied.zip'
            self.assertNotEqual(run(denied).returncode, 0)
            self.assertFalse(denied.exists())


if __name__ == '__main__':
    unittest.main()

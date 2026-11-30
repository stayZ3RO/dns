"""Exercise ignore and index policy using disposable, synthetic repositories."""
import pathlib
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
PATHS = ('alertmanager/secrets/discord_webhook_url',
         'configs/phase-4-monitoring-alerting/alertmanager/secrets/discord_webhook_url',
         'webhook.secret')


class SecretPolicy(unittest.TestCase):
    def test_ignore_and_forced_index(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            subprocess.run(['git', 'init', '-q', tmp], check=True)
            shutil.copy(ROOT / '.gitignore', root)
            for path in PATHS:
                with self.subTest(path=path):
                    result = subprocess.run(['git', 'check-ignore', '--no-index', path], cwd=root,
                                            capture_output=True)
                    self.assertEqual(result.returncode, 0, path)
            guard = ROOT / 'scripts/check-secret-paths.py'
            self.assertTrue(guard.is_file(), 'index guard must exist')
            for path in PATHS:
                file = root / path
                file.parent.mkdir(parents=True, exist_ok=True)
                file.write_text('synthetic test value\n')
                subprocess.run(['git', 'add', '-f', path], cwd=root, check=True)
                result = subprocess.run(['python3', str(guard)], cwd=root, capture_output=True)
                self.assertNotEqual(result.returncode, 0, path)
                subprocess.run(['git', 'rm', '--cached', path], cwd=root, check=True, capture_output=True)
            (root / 'alertmanager.yml').write_text('receivers: []\n')
            subprocess.run(['git', 'add', 'alertmanager.yml'], cwd=root, check=True)
            subprocess.run(['python3', str(guard)], cwd=root, check=True)


if __name__ == '__main__':
    unittest.main()

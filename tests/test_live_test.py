from pathlib import Path
import stat
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
import live_test  # noqa: E402


class FakeGitHub:
    prefix = 'repos/acme/prf/'

    def __init__(self):
        self.posted = []

    def call(self, method, endpoint, payload=None):
        if method == 'GET':
            return [{'name': 'RE-Eingang'}, {'name': 'bug'}]
        self.posted.append(payload['name'])
        return {}


class LiveTestTests(unittest.TestCase):
    def test_only_missing_phase_labels_are_created(self):
        bot = FakeGitHub()
        live_test.ensure_github_labels(bot)
        self.assertEqual(bot.posted, ['RE-Analyse', 'RE-Umfang-zur-Sichtung', 'RE-Umfang-bestaetigt',
                                      'RE-Design', 'RE-QS'])

    def test_token_file_is_private_and_ignored(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            live_test.ensure_ignored(root)
            with patch('getpass.getpass', return_value='synthetic-token'):
                live_test.ensure_token(root, 'GITHUB_ANALYST_TOKEN')
            env = root / '.env.analyst'
            self.assertEqual(stat.S_IMODE(env.stat().st_mode), 0o600)
            self.assertEqual(env.read_text(), 'GITHUB_ANALYST_TOKEN=synthetic-token\n')
            self.assertIn('.env.analyst', (root / '.gitignore').read_text().splitlines())


if __name__ == '__main__':
    unittest.main()

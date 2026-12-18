"""Engine choice: the only place where Claude and Codex differ."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import factory_engine as e


class EngineTests(unittest.TestCase):
    def test_codex_command_is_unchanged(self):
        self.assertEqual(e.command('codex',Path('/w')),['codex','exec','--approve-for-me','--cd','/w','--json','-'])

    def test_claude_runs_headless_with_narrow_tools(self):
        args=e.command('claude',Path('/w'),extra_dirs=[Path('/factory')])
        self.assertEqual(args[:2],['claude','-p'])
        self.assertIn('acceptEdits',args)
        self.assertNotIn('bypassPermissions',args)
        self.assertNotIn('--dangerously-skip-permissions',args)
        self.assertEqual(args[-2:],['--add-dir','/factory'])

    def test_unknown_engine_is_refused(self):
        with self.assertRaises(ValueError):e.command('gemini',Path('/w'))

    def test_environment_drops_session_markers_and_empty_secrets(self):
        env=e.environment({'PATH':'/bin','CLAUDECODE':'1','CODEX_THREAD_ID':'t',
                           'ANTHROPIC_API_KEY':'','CLAUDE_CODE_OAUTH_TOKEN':'tok'})
        self.assertEqual(env,{'PATH':'/bin','CLAUDE_CODE_OAUTH_TOKEN':'tok'})

    def test_branch_prefix_names_the_engine(self):
        self.assertEqual(e.branch_prefix('codex'),'codex/re-feature-')
        self.assertEqual(e.branch_prefix('claude'),'claude/re-feature-')


if __name__=='__main__':unittest.main()

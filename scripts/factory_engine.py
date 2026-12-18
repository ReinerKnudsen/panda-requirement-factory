"""Which AI runs a worker, and how it is started without a person at the keyboard.

The dispatcher builds one prompt and hands it to an engine on stdin. Everything that
differs between Claude and Codex lives here, so the rest of the factory stays the same.

Example:

    >>> command('claude', Path('/w/prf'), extra_dirs=[Path('/factory')])[:2]
    ['claude', '-p']
"""
from __future__ import annotations

from pathlib import Path

ENGINES = ('codex', 'claude')

# Variables that tell a CLI it already runs inside a session of itself. A worker
# started from such a session must not think it is a nested sub-session.
SESSION_MARKERS = ('CODEX_THREAD_ID', 'CODEX_TURN_ID', 'CLAUDECODE', 'CLAUDE_CODE_ENTRYPOINT')

# Credentials each engine reads. In GitHub Actions an unset secret arrives as an empty
# string; an empty ANTHROPIC_API_KEY would hide a valid CLAUDE_CODE_OAUTH_TOKEN.
CREDENTIALS = ('ANTHROPIC_API_KEY', 'CLAUDE_CODE_OAUTH_TOKEN', 'CODEX_API_KEY', 'OPENAI_API_KEY')


def checked(engine):
    if engine not in ENGINES:
        raise ValueError(f'Unbekannte Engine {engine}; erlaubt sind {", ".join(ENGINES)}.')
    return engine


def command(engine, folder, extra_dirs=()):
    """The command line that runs one worker in `folder` and reads its prompt from stdin."""
    if checked(engine) == 'codex':
        return ['codex', 'exec', '--approve-for-me', '--cd', str(folder), '--json', '-']
    # Claude: edits inside the worktree are allowed, shell use only for the bot helper
    # (python3) and git. Every other tool request is refused, nobody is there to approve it.
    args = ['claude', '-p', '--output-format', 'stream-json', '--verbose',
            '--permission-mode', 'acceptEdits',
            '--allowedTools', 'Bash(python3:*)', 'Bash(git:*)']
    for directory in extra_dirs:
        args += ['--add-dir', str(directory)]
    return args


def environment(base):
    """A copy of `base` without session markers and without empty credentials."""
    env = {key: value for key, value in base.items() if key not in SESSION_MARKERS}
    for key in CREDENTIALS:
        if key in env and not env[key].strip():
            del env[key]
    return env


def branch_prefix(engine):
    """Codex branches keep their old name, so running projects see no change."""
    return f'{checked(engine)}/re-feature-'

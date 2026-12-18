"""Command line for analysts. Two entry points share one implementation:

  analyst_source.py --project-root <checkout> <command> ...      (reads factory-source.json)
  analyst_gitlab.py / analyst_linear.py --project-root ... --project-url ... <command>   (older form)

Output is always one JSON object on stdout; the token is never printed.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from .common import ENV_NAME, PHASES, AccessError, local_token
from .model import as_dict

LEGACY = ('show', 'comments', 'comment', 'describe', 'labels', 'phase')
CANONICAL = ('feature', 'dialog', 'draft')


def add_commands(parser, canonical):
    commands = parser.add_subparsers(dest='operation', required=True)
    commands.add_parser('check')
    commands.add_parser('setup-labels', help='Fehlende RE-Phasenlabels anlegen (GitHub, GitLab)')
    for name in LEGACY + (CANONICAL if canonical else ()):
        command = commands.add_parser(name)
        command.add_argument('issue', type=int, help='Nummer im Projekt, Repository oder Team')
        if name == 'comments':
            command.add_argument('--page', type=int, default=1)
        if name in ('comment', 'describe', 'draft'):
            command.add_argument('--body-file', type=Path, required=True)
        if name in ('describe', 'phase', 'draft'):
            command.add_argument('--expected-version', '--expected-updated-at', dest='expected', required=True)
        if name == 'phase':
            command.add_argument('phase_name', choices=PHASES)
        if name == 'labels':
            command.add_argument('--add', action='append', default=[])
            command.add_argument('--remove', action='append', default=[])


def run(bot, args):
    op = args.operation
    if op == 'check': return bot.check()
    if op == 'setup-labels':
        if not callable(getattr(bot, 'setup_labels', None)):
            raise AccessError('Diese Quelle legt Phasenlabels nicht selbst an; siehe Skill initialize-factory.')
        return bot.setup_labels()
    if op == 'show': return bot.show(args.issue)
    if op == 'feature': return as_dict(bot.feature(args.issue))
    if op == 'dialog': return bot.summary(args.issue)
    if op == 'comments': return bot.comments(args.issue, args.page)
    if op == 'phase': return bot.phase(args.issue, args.phase_name, args.expected)
    if op == 'labels': return bot.labels(args.issue, args.add, args.remove)
    if args.body_file.resolve() == (args.project_root / ENV_NAME).resolve():
        raise AccessError('Die Zugangsdatei ist kein Beitragstext.')
    text = args.body_file.read_text(encoding='utf-8-sig')
    if op == 'comment': return bot.write(args.issue, 'comment', text)
    if op == 'draft': return bot.update_draft(args.issue, text, args.expected)
    return bot.write(args.issue, 'describe', text, args.expected)


def report(connect, args):
    """Connect, run, print. Errors are reported without raw responses or secret values."""
    token = None
    try:
        token, bot = connect()
        result = run(bot, args)
        print(json.dumps(result, ensure_ascii=False, default=str).replace(token, '[REDACTED]'))
        return 0
    except (AccessError, OSError, UnicodeError, ValueError, TypeError, KeyError) as error:
        message = str(error) if isinstance(error, AccessError) else 'Zugriff oder Eingabedatei nicht auswertbar.'
        print(json.dumps({'error': message.replace(token, '[REDACTED]') if token else message}, ensure_ascii=False))
        return 2


def legacy_main(impl, argv=None, description=None):
    """Older helpers: the source is given by --project-url; `impl` is the calling script module.

    The transport is built from impl.Transport, so tests can replace it on the script.
    """
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument('--project-root', type=Path, required=True)
    parser.add_argument('--project-url', required=True)
    add_commands(parser, canonical=True)
    args = parser.parse_args(argv)

    def connect():
        impl.project_location(args.project_url)
        token = local_token(args.project_root, impl.Analyst.token_key)
        transport = impl.Transport(*impl.transport_args(args.project_url, token))
        return token, impl.Analyst(args.project_url, token, transport)
    return report(connect, args)


def main(argv=None):
    from . import registry
    parser = argparse.ArgumentParser(description='Zugriff des Analysten auf die Requirement-Quelle aus factory-source.json.')
    parser.add_argument('--project-root', type=Path, required=True)
    add_commands(parser, canonical=True)
    args = parser.parse_args(argv)

    def connect():
        cfg, bot = registry.open_source(args.project_root)
        return bot.token, bot
    return report(connect, args)

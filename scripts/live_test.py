#!/usr/bin/env python3
"""Live test of a Requirement source (GitLab, GitHub or Linear) from your own computer.

Runs the analyst's source access by hand, step by step, against a real test
project, so a person can watch every change in the tracker. Only the Python
standard library is used.

    python3 scripts/live_test.py setup  --project-root ~/prf --url https://github.com/<org>/prf
    python3 scripts/live_test.py scan   --project-root ~/prf
    python3 scripts/live_test.py run    --project-root ~/prf --issue 1
    python3 scripts/live_test.py dialog --project-root ~/prf --issue 1

The token is asked for once (input hidden), written to .env.analyst with mode
600 and never printed.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import getpass
import json
import os
from pathlib import Path
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / '.agents/skills/use-analyst/scripts'))

from factory_source import config, registry  # noqa: E402
from factory_source.common import ENV_NAME, PHASES, AccessError  # noqa: E402

DRAFT = '''Ziel
- (Live-Test) Die Factory schreibt diesen Abschnitt; alles oberhalb bleibt unverändert.

Offene Punkte
- Siehe Frage F1.1 in den Kommentaren.'''
QUESTION = 'F1.1: (Live-Test) Wer soll das Ergebnis dieses Features als Erstes nutzen?'


def say(text=''):
    print(text, flush=True)


def ensure_ignored(root):
    ignore = root / '.gitignore'
    lines = ignore.read_text(encoding='utf-8').splitlines() if ignore.exists() else []
    if ENV_NAME not in lines:
        ignore.write_text('\n'.join(lines + [ENV_NAME]) + '\n', encoding='utf-8')
        say(f'- {ENV_NAME} in .gitignore eingetragen (bitte später committen).')


def ensure_token(root, variable):
    env = root / ENV_NAME
    if env.exists():
        say(f'- {ENV_NAME} ist schon da, wird nicht verändert.')
        return
    token = getpass.getpass(f'Token des Bots für {variable} einfügen (Eingabe bleibt unsichtbar): ').strip()
    if not token:
        raise AccessError('Kein Token eingegeben.')
    fd = os.open(env, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, 'w', encoding='utf-8') as handle:
        handle.write(f'{variable}={token}\n')
    say(f'- {ENV_NAME} mit Rechten 600 angelegt.')


def ensure_github_labels(bot):
    existing = {label['name'] for label in bot.call('GET', bot.prefix + 'labels?per_page=100')}
    for name in PHASES:
        if name not in existing:
            bot.call('POST', bot.prefix + 'labels', {'name': name, 'color': 'd73a4a'})
            say(f'- Label {name} angelegt.')


def setup(args):
    root = Path(args.project_root).expanduser().resolve()
    if subprocess.run(['git', '-C', str(root), 'rev-parse'], capture_output=True).returncode:
        raise AccessError(f'{root} ist kein Git-Checkout.')
    path = root / config.CONFIG_NAME
    if path.exists():
        cfg = config.load(root)
        say(f'- {config.CONFIG_NAME} vorhanden: {cfg.connector} {cfg.url}')
    else:
        if not args.url:
            raise AccessError(f'{config.CONFIG_NAME} fehlt; --url der Quelle angeben.')
        cfg = config.build(args.url, repository=args.repository)
        path.write_text(cfg.to_json(), encoding='utf-8')
        say(f'- {config.CONFIG_NAME} geschrieben: {cfg.connector} {cfg.url}')
    ensure_ignored(root)
    ensure_token(root, cfg.token)
    cfg, bot = registry.open_source(root, cfg)
    say('- Identität laut Quelle: ' + json.dumps(bot.check()['bot'], ensure_ascii=False))
    say('  Hier muss der Bot stehen, nicht dein eigenes Konto. Sonst abbrechen und Token tauschen.')
    if cfg.connector == 'github':
        ensure_github_labels(bot)
    say('\nFertig. Jetzt von Hand ein Issue mit dem Label RE-Eingang anlegen und danach "scan" aufrufen.')


def scan(args):
    _, bot = registry.open_source(Path(args.project_root).expanduser().resolve())
    found = list(bot.candidates(args.since))
    say(json.dumps({'since': args.since, 'candidates': found}, ensure_ascii=False))
    if not found:
        say('Kein Kandidat. Ist RE-Eingang von einer Person gesetzt und liegt das nach --since?')


def run(args):
    _, bot = registry.open_source(Path(args.project_root).expanduser().resolve())
    feature = bot.feature(args.issue)
    say(f'1. Gelesen: "{feature.title}", Phase {feature.phase}')
    bot.set_phase(args.issue, 'RE-Analyse', feature.version)
    say('2. Phase auf RE-Analyse gesetzt.')
    bot.update_draft(args.issue, DRAFT, bot.feature(args.issue).version)
    say('3. Factory-Abschnitt in die Beschreibung geschrieben.')
    bot.add_contribution(args.issue, QUESTION)
    say('4. Frage F1.1 als Kommentar gestellt.')
    reply = 'im Thread der Frage antworten' if 'threaded_replies' in bot.capabilities else \
        'einen neuen Kommentar schreiben, der mit "F1.1:" beginnt'
    say(f'\nJetzt im Issue {feature.url} als Mensch {reply}. Danach "dialog" aufrufen.')


def dialog(args):
    _, bot = registry.open_source(Path(args.project_root).expanduser().resolve())
    summary = bot.summary(args.issue)
    feature = summary['feature']
    say(f'Issue: {feature["title"]} | Phase: {feature["phase"]}')
    for c in summary['contributions']:
        who = f'{c["author"]["name"]} ({c["author"]["kind"]})'
        ids = ','.join(c['question_ids']) or '-'
        say(f'- {who} | Frage {ids} | {c["body"].strip()[:100]}')


def main(argv=None):
    today = datetime.now(timezone.utc).replace(hour=0, minute=0, second=0, microsecond=0).isoformat()
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest='command', required=True)
    for name in ('setup', 'scan', 'run', 'dialog'):
        p = sub.add_parser(name)
        p.add_argument('--project-root', required=True)
        if name == 'setup':
            p.add_argument('--url', help='URL der Quelle, nur nötig wenn factory-source.json fehlt')
            p.add_argument('--repository', help='Git-URL des Fachprojekts (nur für Linear)')
        if name == 'scan':
            p.add_argument('--since', default=today, help='Aktivierungszeit (ISO), Standard: heute 00:00 UTC')
        if name in ('run', 'dialog'):
            p.add_argument('--issue', type=int, required=True)
    args = parser.parse_args(argv)
    try:
        {'setup': setup, 'scan': scan, 'run': run, 'dialog': dialog}[args.command](args)
    except AccessError as error:
        say(f'FEHLER: {error}')
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())

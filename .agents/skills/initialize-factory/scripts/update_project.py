#!/usr/bin/env python3
"""Plan/apply a three-way update of an existing Factory binding."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile

from initialize_project import apply, checked_url, git, plan_source, safe_target, source_url, table_value, plan_ui_workspace

TEMPLATE = '.gitlab/issue_templates/Feature.md'
CANDIDATES = (TEMPLATE, '.gitlab/issue_templates/Feature-Factory.md')
COMMIT_KEY = 'Verwendeter Factory-Commit'
TEMPLATE_KEY = 'Feature-Vorlage'


def replace_row(text: str, key: str, value: str, insert_after: str | None = None) -> str:
    pattern = re.compile(r'^(\|\s*' + re.escape(key) + r'\s*\|\s*)([^|]*)(\|.*)$', re.M)
    matches = list(pattern.finditer(text))
    if len(matches) == 1:
        return pattern.sub(lambda m: m[1] + value + ' ' + m[3], text)
    if matches or insert_after is None:
        raise ValueError(f'Konfigurationsfeld fehlt oder ist uneindeutig: {key}')
    lines = text.splitlines(keepends=True)
    positions = [i for i, line in enumerate(lines) if table_value(line, insert_after) is not None]
    if len(positions) != 1:
        raise ValueError(f'Einfügeposition ist uneindeutig: {key}')
    lines.insert(positions[0] + 1, f'| {key} | {value} |\n')
    return ''.join(lines)


def merge_template(current: str, previous: str, new: str) -> str:
    if current.rstrip() == new.rstrip() or previous.rstrip() == new.rstrip():
        return current
    if current.rstrip() == previous.rstrip():
        return new
    with tempfile.TemporaryDirectory(prefix='factory-template-merge-') as name:
        paths = [Path(name) / part for part in ('project.md', 'previous.md', 'new.md')]
        for path, content in zip(paths, (current, previous, new)):
            path.write_text(content)
        result = subprocess.run(['git', 'merge-file', '-p', *(str(p) for p in paths)],
                                capture_output=True, text=True)
        if result.returncode:
            raise ValueError('Feature-Vorlage: lokale und neue Änderungen überschneiden sich; keine Dateien geändert')
        return result.stdout


def plan_update(project: Path, factory: Path, revision: str, url: str) -> dict:
    project, factory = project.resolve(), factory.resolve()
    if project == factory:
        raise ValueError('Aktualisierung nur im Fachprojekt, nicht im Methodenrepository.')
    if Path(git(project, 'rev-parse', '--show-toplevel')).resolve() != project:
        raise ValueError('Als Projektpfad die Wurzel des Git-Checkouts verwenden.')
    url = checked_url(url)
    config_path = safe_target(project, 'factory.md')
    if not config_path.exists():
        raise ValueError('Keine Factory-Anbindung vorhanden; zuerst initialisieren.')
    config = config_path.read_text()
    origin = git(factory, 'remote', 'get-url', 'origin')
    if '://' in origin:
        checked_url(origin)
    if table_value(config, 'Factory-Repository') != origin or source_url(config) != url:
        raise ValueError('Vorhandene Projekt-/Factory-Bindung stimmt nicht mit dem Auftrag überein.')
    old = table_value(config, COMMIT_KEY)
    if not old or not re.fullmatch(r'[0-9a-f]{40}|[0-9a-f]{64}', old) or revision.startswith('-'):
        raise ValueError('Versionierte Factory-Bindung beziehungsweise Zielreferenz ist ungültig.')
    previous_commit = git(factory, 'rev-parse', '--verify', f'{old}^{{commit}}')
    target_commit = git(factory, 'rev-parse', '--verify', f'{revision}^{{commit}}')
    ancestry = subprocess.run(['git', '-C', str(factory), 'merge-base', '--is-ancestor', previous_commit, target_commit],
                              capture_output=True)
    if ancestry.returncode:
        raise ValueError('Ziel ist kein Nachfolger der gebundenen Version; kein automatischer Rücksprung oder Linienwechsel.')
    previous = git(factory, 'show', f'{previous_commit}:{TEMPLATE}') + '\n'
    new = git(factory, 'show', f'{target_commit}:{TEMPLATE}') + '\n'
    paths = {name: safe_target(project, name) for name in CANDIDATES}
    active = table_value(config, TEMPLATE_KEY)
    if active is not None and active not in CANDIDATES:
        raise ValueError('Nicht unterstützter aktiver Vorlagenpfad; bestehenden Pfad zuerst abgleichen.')
    if active is None:
        existing = [name for name, path in paths.items() if path.exists()]
        matching = [name for name in existing if paths[name].read_text().rstrip() in (previous.rstrip(), new.rstrip())]
        if len(existing) <= 1:
            active = existing[0] if existing else TEMPLATE
        elif len(matching) == 1:
            active = matching[0]
        else:
            raise ValueError('Aktive Feature-Vorlage ist zwischen bestehenden Dateien nicht eindeutig.')
    target = paths[active]
    current = target.read_text() if target.exists() else None
    merged = merge_template(current, previous, new) if current is not None else new
    updated_config = replace_row(config, COMMIT_KEY, target_commit)
    updated_config = replace_row(updated_config, TEMPLATE_KEY, active, insert_after=COMMIT_KEY)
    access_key = 'Lesbarer Factory-Checkout oder anderer geprüfter Lesezugang'
    access = table_value(updated_config, access_key)
    if previous_commit != target_commit and access and previous_commit in access:
        updated_config = replace_row(updated_config, access_key, access.replace(previous_commit, target_commit))
    ui_sources = git(factory, 'ls-tree', '-r', '--name-only', target_commit, '--', 'templates/ui-design/').strip()
    if ui_sources and table_value(updated_config, 'UI-Design-Arbeitsverzeichnis') is None:
        updated_config = replace_row(updated_config, 'UI-Design-Arbeitsverzeichnis', 'ui-design/', insert_after=COMMIT_KEY)
    changes = {}
    if current != merged:
        changes[active] = merged
    if config != updated_config:
        changes['factory.md'] = updated_config
    ui_preserved = []
    plan_ui_workspace(project, factory, target_commit, updated_config, changes, ui_preserved)
    source_conflicts = []
    plan_source(project, url, new, changes, ui_preserved, source_conflicts)
    if source_conflicts:
        raise ValueError(source_conflicts[0])
    watched = {'factory.md': config_path, **paths}
    watched.update({name: safe_target(project, name) for name in (*ui_preserved, *changes)})
    return {'project': str(project), 'previous_factory_commit': previous_commit,
            'factory_commit': target_commit, 'template': active, 'changes': changes,
            'preserved': [name for name, path in watched.items() if path.exists() and name not in changes],
            'conflicts': [], 'expected': {name: hashlib.sha256(path.read_bytes()).hexdigest()
                                        if path.exists() else None for name, path in watched.items()}}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project-root', type=Path, required=True)
    parser.add_argument('--project-url', required=True)
    parser.add_argument('--factory-root', type=Path, required=True)
    parser.add_argument('--factory-ref', required=True)
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    try:
        result = plan_update(args.project_root, args.factory_root, args.factory_ref, args.project_url)
        if args.apply:
            apply(result)
        report = {key: value for key, value in result.items() if key != 'expected'}
        report.update(changes=list(result['changes']), applied=args.apply)
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 0
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        print(json.dumps({'error': str(error) if isinstance(error, ValueError) else type(error).__name__}, ensure_ascii=False))
        return 2


if __name__ == '__main__':
    sys.exit(main())

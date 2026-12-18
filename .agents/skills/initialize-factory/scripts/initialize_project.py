#!/usr/bin/env python3
"""Plan/apply the local, non-destructive part of a Factory initialization."""
from __future__ import annotations

import argparse
import json
import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from urllib.parse import urlsplit

BEGIN = '<!-- requirement-factory:start -->'
END = '<!-- requirement-factory:end -->'
BLOCK = f'''{BEGIN}
## Requirement Factory

Bei „Initialisiere die Factory“ den verfügbaren Skill `initialize-factory` nutzen.
Für Requirements-Arbeit zuerst `factory.md` lesen und die dort gebundene
Methodenversion verwenden. Fachwissen bleibt in diesem Projekt. Der konkrete
Auftrag benennt Issue und erlaubte Änderungen; die Initialisierung startet
weder Featureanalyse noch weitere Worker oder Implementierung.
{END}
'''


def git(root: Path, *args: str) -> str:
    return subprocess.check_output(
        ['git', '-C', str(root), *args], text=True, stderr=subprocess.PIPE
    ).strip()


def checked_url(value: str) -> str:
    parsed = urlsplit(value)
    if parsed.scheme not in ('https', 'http', 'ssh') or not parsed.hostname:
        raise ValueError('Projekt-URL muss eine vollständige URL der Requirement-Quelle sein.')
    if parsed.password or (parsed.username and parsed.scheme != 'ssh'):
        raise ValueError('Keine Zugangsdaten in der Projekt-URL hinterlegen.')
    if parsed.query or parsed.fragment:
        raise ValueError('Projekt-URL ohne Query oder Fragment angeben.')
    return value.rstrip('/')


def cell(value: str) -> str:
    return str(value).replace('|', r'\|').replace('\n', ' ').replace('\r', ' ')


def table_value(text: str, key: str) -> str | None:
    for line in text.splitlines():
        columns = line.split('|')
        if len(columns) >= 4 and columns[1].strip() == key:
            return columns[2].strip()
    return None


def source_url(text: str) -> str | None:
    """Newer factory.md calls the row Requirement-Quelle; older ones GitLab-Arbeitsprojekt."""
    return table_value(text, 'Requirement-Quelle') or table_value(text, 'GitLab-Arbeitsprojekt')


def safe_target(root: Path, relative: str) -> Path:
    target = root / relative
    for part in (target, *target.parents):
        if part == root:
            break
        if part.is_symlink():
            raise ValueError(f'Zielpfad enthält einen symbolischen Link: {relative}')
    if target.exists() and not target.is_file():
        raise ValueError(f'Ziel ist keine reguläre Datei: {relative}')
    return target


ANALYST_SCRIPTS = Path(__file__).resolve().parents[2] / 'use-analyst' / 'scripts'
GITHUB_TEMPLATE = '.github/ISSUE_TEMPLATE/feature.md'
GITHUB_WORKFLOW = '.github/workflows/re-analyst.yml'
WORKFLOW_TEMPLATE = 'templates/github-re-analyst.yml'


def workflow_text(factory: Path, commit: str, token: str) -> str | None:
    """The Actions workflow that starts the Analyst on RE-Eingang; None for factory versions without it."""
    if not git(factory, 'ls-tree', '--name-only', commit, '--', WORKFLOW_TEMPLATE):
        return None
    text = git(factory, 'show', f'{commit}:{WORKFLOW_TEMPLATE}')
    return text.replace('__SECRET__', secret_name(token)).replace('__TOKEN_VAR__', token) + '\n'


def secret_name(token: str) -> str:
    """GitHub refuses secret names that start with GITHUB_, so every secret gets the prefix FACTORY_."""
    return f'FACTORY_{token}'


def source_config():
    """factory_source ships with the sibling skill use-analyst, in the repo and when installed."""
    if str(ANALYST_SCRIPTS) not in sys.path:
        sys.path.insert(0, str(ANALYST_SCRIPTS))
    from factory_source import config
    return config


def plan_source(project: Path, url: str, template: str, changes: dict, preserved: list, conflicts: list,
                connector: str | None = None, engine: str | None = None, workflow=None) -> None:
    """factory-source.json, .env.analyst.example and the .gitignore entry; existing files are kept."""
    config = source_config()
    connector = connector or config.guess_connector(url)
    repository = None
    if connector == 'linear':
        repository = git(project, 'remote', 'get-url', 'origin')
        if '://' in repository:
            checked_url(repository)
    try:
        wanted = config.build(url, connector, repository, engine or config.DEFAULT_ENGINE)
    except Exception as error:  # AccessError from the analyst package
        raise ValueError(str(error)) from None
    target = safe_target(project, config.CONFIG_NAME)
    if target.exists():
        try:
            current = config.parse(target.read_text(encoding='utf-8'))
        except Exception:
            current = None
        if current is None or (current.connector, current.url) != (wanted.connector, wanted.url) \
                or (engine and current.engine != engine):
            conflicts.append(f'{config.CONFIG_NAME}: vorhandene Quellenbindung zuerst prüfen')
        else:
            preserved.append(config.CONFIG_NAME)
        token = current.token if current else wanted.token
    else:
        changes[config.CONFIG_NAME] = wanted.to_json()
        token = wanted.token
    example = safe_target(project, '.env.analyst.example')
    if example.exists():
        preserved.append('.env.analyst.example')
    else:
        changes['.env.analyst.example'] = ('# Als .env.analyst kopieren, Token eintragen, dann: chmod 600 .env.analyst\n'
                                           '# .env.analyst niemals committen; diese Beispieldatei enthält keinen Wert.\n'
                                           f'{token}=\n')
    ignore = safe_target(project, '.gitignore')
    existing = ignore.read_text() if ignore.exists() else ''
    if '.env.analyst' in (line.strip() for line in existing.splitlines()):
        preserved.append('.gitignore')
    else:
        changes['.gitignore'] = existing + ('' if not existing or existing.endswith('\n') else '\n') + '.env.analyst\n'
    if connector == 'github':
        issue_template = safe_target(project, GITHUB_TEMPLATE)
        if issue_template.exists():
            preserved.append(GITHUB_TEMPLATE)
        else:
            changes[GITHUB_TEMPLATE] = ('---\nname: Feature\nabout: Neues Feature für die Requirement Factory\n'
                                        'labels: []\n---\n\n' + template)
        text = workflow(token) if workflow else None
        if text:
            target = safe_target(project, GITHUB_WORKFLOW)
            if target.exists():
                preserved.append(GITHUB_WORKFLOW)
            else:
                changes[GITHUB_WORKFLOW] = text


UI_FILES = ('README.md', 'vorlagen/README.md', 'entwuerfe/README.md')


def plan_ui_workspace(project: Path, factory: Path, commit: str,
                      config: str, changes: dict, preserved: list) -> None:
    """Install missing scaffolding only; preserve all existing project material."""
    prefix = 'templates/ui-design/'
    available = git(factory, 'ls-tree', '-r', '--name-only', commit, '--', prefix).splitlines()
    if not available:
        return  # Historical pinned versions have no UI workspace definition.
    raw = table_value(config, 'UI-Design-Arbeitsverzeichnis')
    directory = raw.strip() if raw else 'ui-design/'
    root = Path(directory)
    if root.is_absolute() or '..' in root.parts or not root.parts or any(part.startswith('.') for part in root.parts):
        raise ValueError('UI-Arbeitsverzeichnis muss ein relativer Projektpfad sein.')
    for name in UI_FILES:
        source = prefix + name
        if source not in available:
            raise ValueError('UI-Arbeitsbereichsvorlage ist unvollständig.')
        relative = (root / name).as_posix()
        target = safe_target(project, relative)
        if target.exists():
            preserved.append(relative)
        else:
            changes[relative] = git(factory, 'show', f'{commit}:{source}') + '\n'


def plan(project: Path, factory: Path, revision: str, url: str, context: dict, connector: str | None = None,
         engine: str | None = None) -> dict:
    project, factory = project.resolve(), factory.resolve()
    if project == factory:
        raise ValueError('Initialisierung nur im Fachprojekt, nicht im Methodenrepository.')
    if Path(git(project, 'rev-parse', '--show-toplevel')).resolve() != project:
        raise ValueError('Als Projektpfad die Wurzel des Git-Checkouts verwenden.')
    if revision.startswith('-'):
        raise ValueError('Ungültige Factory-Referenz.')
    commit = git(factory, 'rev-parse', '--verify', f'{revision}^{{commit}}')
    url = checked_url(url)
    factory_url = git(factory, 'remote', 'get-url', 'origin')
    # Reject credential-bearing URLs rather than recording them in a project file.
    if '://' in factory_url:
        checked_url(factory_url)
    template = git(factory, 'show', f'{commit}:.gitlab/issue_templates/Feature.md') + '\n'
    config = git(factory, 'show', f'{commit}:templates/factory-projekt.md') + '\n'
    values = {
        '<URL des Methodenrepositorys>': factory_url,
        '<vollständige Commit-ID; bei Änderung bewusst aktualisieren>': commit,
        '<Ablage mit genau diesem Stand>': f'Factory-Repository; versioniert lesen mit git show {commit}:PFAD; lokaler Checkout aus Skillbereitstellung',
        '<Projekt-URL>': url,
        '<Personen und @Kennungen>': context.get('res', 'Offen – im Fachprojekt zu benennen'),
        '<benannte Person und Kontakt>': context.get('po', 'Offen – im Fachprojekt zu benennen'),
        '<Session-Zuordnung und tatsächlicher GitLab-Verfasser>': context.get('analyst', 'Offen – beim ersten Lauf zuordnen'),
        '<vorhandene Fundstelle oder offen>': context.get('overview', 'Offen'),
        '<vorhandene Datei, z. B. domain-model.md, oder anzulegende Fundstelle>': context.get('domain_model', 'Offen – vorhandene Fundstelle zuerst prüfen'),
        '<vorhandene Datei, z. B. object-model.md, oder anzulegende Fundstelle>': context.get('object_model', 'Offen – vorhandene Fundstelle zuerst prüfen'),
        '<vorhandenes Register oder festgelegte führende Abschnitte; IDs vor Vergabe prüfen>': context.get('questions', 'Offen – vorhandene Register zuerst prüfen'),
        '<vorhandene Verzeichnisse beziehungsweise Index oder offen>': context.get('decisions_sources', 'Offen'),
    }
    for key, value in values.items():
        if key not in config:
            raise ValueError(f'Projektvorlage unterstützt erwartetes Feld nicht: {key}')
        config = config.replace(key, cell(value))
    changes, conflicts, preserved = {}, [], []
    config_path = safe_target(project, 'factory.md')
    if config_path.exists():
        current = config_path.read_text()
        if table_value(current, 'Verwendeter Factory-Commit') != commit or source_url(current) != url or table_value(current, 'Factory-Repository') != factory_url:
            conflicts.append('factory.md: vorhandene Bindung zuerst prüfen; kein automatischer Versionswechsel')
        else:
            preserved.append('factory.md')
    else:
        changes['factory.md'] = config
    configured_template = table_value(config_path.read_text(), 'Feature-Vorlage') if config_path.exists() else None
    template_name = configured_template or '.gitlab/issue_templates/Feature.md'
    allowed_templates = ('.gitlab/issue_templates/Feature.md', '.gitlab/issue_templates/Feature-Factory.md')
    if template_name not in allowed_templates:
        raise ValueError('Nicht unterstützter aktiver Vorlagenpfad; bestehenden Pfad zuerst abgleichen.')
    target = safe_target(project, template_name)
    if configured_template:
        # An explicitly bound template may legitimately contain project customizations.
        if target.exists():
            preserved.append(template_name)
        else:
            changes[template_name] = template
    else:
        if target.exists() and target.read_text().rstrip() != template.rstrip():
            template_name = '.gitlab/issue_templates/Feature-Factory.md'
            target = safe_target(project, template_name)
        if target.exists():
            if target.read_text().rstrip() != template.rstrip():
                conflicts.append(f'{template_name}: bestehende abweichende Vorlage bleibt erhalten')
            else:
                preserved.append(template_name)
        else:
            changes[template_name] = template
    agents = safe_target(project, 'AGENTS.md')
    existing = agents.read_text() if agents.exists() else ''
    if BEGIN in existing or END in existing:
        if existing.count(BEGIN) != 1 or existing.count(END) != 1:
            conflicts.append('AGENTS.md: uneindeutige Factory-Markierungen')
        else:
            block = re.search(re.escape(BEGIN) + r'.*?' + re.escape(END), existing, re.S)
            if not block or block.group().strip() != BLOCK.strip():
                conflicts.append('AGENTS.md: vorhandenen Factory-Einstieg zuerst abgleichen')
            else:
                preserved.append('AGENTS.md')
    else:
        changes['AGENTS.md'] = existing.rstrip() + ('\n\n' if existing.strip() else '') + BLOCK
    plan_ui_workspace(project, factory, commit, config_path.read_text() if config_path.exists() else config, changes, preserved)
    plan_source(project, url, template, changes, preserved, conflicts, connector, engine,
                lambda token: workflow_text(factory, commit, token))
    return {'project': str(project), 'factory_commit': commit, 'template': template_name,
            'changes': changes, 'preserved': preserved, 'conflicts': conflicts,
            'expected': {name: hashlib.sha256((project / name).read_bytes()).hexdigest()
                         if (project / name).exists() else None for name in changes}}


def apply(result: dict) -> None:
    if result['conflicts']:
        raise ValueError('Lokale Konflikte vor Änderungen auflösen.')
    root = Path(result['project'])
    for relative, expected in result['expected'].items():
        target = safe_target(root, relative)
        actual = hashlib.sha256(target.read_bytes()).hexdigest() if target.exists() else None
        if actual != expected:
            raise ValueError(f'Zwischenzeitliche Änderung erhalten: {relative}')
    for relative, content in result['changes'].items():
        target = safe_target(root, relative)
        target.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', dir=target.parent, delete=False) as out:
            out.write(content)
            temporary = Path(out.name)
        os.chmod(temporary, (target.stat().st_mode & 0o777) if target.exists() else 0o644)
        temporary.replace(target)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project-root', required=True, type=Path)
    parser.add_argument('--project-url', required=True, help='GitLab-Projekt, GitHub-Repository oder Linear-Team')
    parser.add_argument('--source', choices=('gitlab', 'github', 'linear'), help='Sonst aus der URL abgeleitet')
    parser.add_argument('--engine', choices=('codex', 'claude'),
                        help='KI, die die Worker ausführt; ohne Angabe codex')
    parser.add_argument('--factory-root', required=True, type=Path)
    parser.add_argument('--factory-ref', required=True)
    parser.add_argument('--context-json', type=Path)
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    try:
        context = json.loads(args.context_json.read_text()) if args.context_json else {}
        if not isinstance(context, dict):
            raise ValueError('Kontext muss ein JSON-Objekt sein.')
        result = plan(args.project_root, args.factory_root, args.factory_ref, args.project_url, context, args.source, args.engine)
        if args.apply:
            apply(result)
        report = {k: v for k, v in result.items() if k != 'expected'}
        report.update({'changes': list(result['changes']), 'applied': args.apply and not result['conflicts']})
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 2 if result['conflicts'] else 0
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        # Do not print commands or subprocess stderr, which could contain remote credentials.
        print(json.dumps({'error': str(error) if isinstance(error, ValueError) else type(error).__name__}, ensure_ascii=False))
        return 2


if __name__ == '__main__':
    sys.exit(main())

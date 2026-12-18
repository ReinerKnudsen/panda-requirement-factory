#!/usr/bin/env python3
"""Install pinned Factory skills locally; never copies product data or secrets."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

RECORD = '.factory-skill-install.json'
SELECTED = ('use-analyst',)
MAINTENANCE = ('initialize-factory', 'update-factory')
# Where each AI looks for personal skills.
SKILL_DIRS = {'claude': Path.home()/'.claude/skills', 'codex': Path.home()/'.codex/skills'}


def git(root, *args):
    return subprocess.check_output(['git', '-C', str(root), *args], stderr=subprocess.PIPE)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def install(root, revision, destination, maintenance=False):
    root, destination = Path(root).resolve(), Path(destination).expanduser().resolve()
    if revision.startswith('-'):
        raise ValueError('Ungültige Quellreferenz.')
    commit = git(root, 'rev-parse', '--verify', f'{revision}^{{commit}}').decode().strip()
    names = SELECTED + (MAINTENANCE if maintenance else ())
    plans = []
    for name in names:
        prefix = f'.agents/skills/{name}/'
        entries = git(root, 'ls-tree', '-rz', commit, '--', prefix).split(b'\0')
        files = {}
        for entry in filter(None, entries):
            info, raw_path = entry.split(b'\t', 1)
            if info.split()[0] not in (b'100644', b'100755'):
                raise ValueError('Nur reguläre versionierte Skill-Dateien werden installiert.')
            path = raw_path.decode()
            relative = path.removeprefix(prefix)
            if not relative or '..' in Path(relative).parts:
                raise ValueError('Ungültiger Skill-Pfad.')
            files[relative] = git(root, 'show', f'{commit}:{path}')
        if 'SKILL.md' not in files:
            raise ValueError(f'Skill fehlt in dieser Factory-Version: {name}')
        target = destination/name
        if target.is_symlink():
            raise ValueError(f'Vorhandener Skill ist ein symbolischer Link: {name}')
        previous = {}
        record = target/RECORD
        reference_path = target/'references/local-factory.json'
        for checked in (record, reference_path, target/'references'):
            if checked.is_symlink():
                raise ValueError(f'Symbolischer Link in lokaler Skillverwaltung: {name}')
        if record.exists():
            previous = json.loads(record.read_text()).get('files', {})
            if not isinstance(previous, dict) or any(Path(p).is_absolute() or '..' in Path(p).parts for p in previous):
                raise ValueError('Ungültiger lokaler Installationsnachweis.')
        else:
            # Adopt only byte-identical legacy files from a recorded trusted source version.
            legacy = reference_path if reference_path.exists() else destination/'initialize-factory/references/local-factory.json'
            if legacy.exists() and not legacy.is_symlink():
                binding = json.loads(legacy.read_text())
                if Path(binding.get('factory_root', '')).resolve() == root:
                    old_ref = binding.get('factory_ref', '')
                    if old_ref and not old_ref.startswith('-'):
                        for relative in files:
                            try:
                                previous[relative] = digest(git(root, 'show', f'{old_ref}:{prefix}{relative}'))
                            except subprocess.CalledProcessError:
                                pass
        for relative in set(files) | set(previous):
            path = target/relative
            if path.is_symlink() or any(parent.is_symlink() for parent in path.parents if parent != destination and destination in parent.parents):
                raise ValueError(f'Skill-Ziel enthält einen symbolischen Link: {name}')
            if path.exists():
                actual = digest(path.read_bytes())
                allowed = {previous.get(relative)}
                if relative in files:
                    allowed.add(digest(files[relative]))
                if actual not in allowed:
                    raise ValueError(f'Lokale Skill-Anpassung erhalten; vor Update abgleichen: {name}/{relative}')
        plans.append((name, target, files, previous))
    # All selected skills have passed preflight before any writes occur.
    changed = []
    for name, target, files, previous in plans:
        for relative, content in files.items():
            path = target/relative
            if not path.exists() or path.read_bytes() != content:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(content)
                changed.append(f'{name}/{relative}')
        for relative in set(previous)-set(files):
            path = target/relative
            if path.exists():
                path.unlink()
                changed.append(f'{name}/{relative} (entfernt)')
        references = target/'references'
        references.mkdir(exist_ok=True)
        location = json.dumps({'factory_root':str(root), 'factory_ref':commit}, ensure_ascii=False, indent=2)+'\n'
        local = references/'local-factory.json'
        if local.is_symlink():
            raise ValueError('Lokale Factory-Referenz ist ein symbolischer Link.')
        if not local.exists() or local.read_text() != location:
            local.write_text(location)
            changed.append(f'{name}/references/local-factory.json')
        record_text = json.dumps({'factory_ref':commit, 'files':{p:digest(data) for p,data in files.items()}},indent=2)+'\n'
        if not (target/RECORD).exists() or (target/RECORD).read_text()!=record_text:
            (target/RECORD).write_text(record_text)
    return {'factory_commit':commit, 'skills':list(names), 'changed':changed, 'destination':str(destination)}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--factory-root',type=Path,default=Path(__file__).resolve().parents[1])
    parser.add_argument('--factory-ref',default='HEAD')
    parser.add_argument('--for',dest='engine',choices=tuple(SKILL_DIRS)+('both',),default='codex',
                        help='Für welche KI installieren: claude (~/.claude/skills), codex (~/.codex/skills) oder both')
    parser.add_argument('--skills-dir',type=Path,help='Abweichender Zielordner; nur mit --for claude oder codex')
    parser.add_argument('--with-maintenance',action='store_true')
    args=parser.parse_args()
    try:
        if args.skills_dir and args.engine=='both':raise ValueError('--skills-dir nur mit einer einzelnen KI angeben.')
        targets=[args.skills_dir] if args.skills_dir else [SKILL_DIRS[e] for e in (SKILL_DIRS if args.engine=='both' else (args.engine,))]
        results=[install(args.factory_root,args.factory_ref,t,args.with_maintenance) for t in targets]
        print(json.dumps(results[0] if len(results)==1 else results,ensure_ascii=False,indent=2))
        return 0
    except (ValueError,OSError,subprocess.CalledProcessError) as error:
        print(json.dumps({'error':str(error) if isinstance(error,ValueError) else type(error).__name__},ensure_ascii=False))
        return 2


if __name__=='__main__':
    sys.exit(main())

"""Print the next unblocked packages or rebuild the dependency register."""
import argparse
import json
from collections import defaultdict
from graphlib import TopologicalSorter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
STATES = {'planned', 'active', 'blocked', 'prototype', 'qualified', 'released', 'independent'}
ACCEPTED = {'qualified', 'released'}


def schedule(data):
    packages = data['libraries']
    if packages.keys() & data['projects'].keys():
        raise ValueError('A project is also listed as a library')
    for name, row in (data['projects'] | packages).items():
        if row['state'] not in STATES or not row['next'] or not row['reference'].startswith('https://'):
            raise ValueError(f'{name}: invalid state, next step or reference')
        if row['state'] in ACCEPTED and not row.get('evidence', '').startswith('https://'):
            raise ValueError(f'{name}: missing acceptance evidence')
        if row['state'] == 'blocked' and not row.get('blocker'):
            raise ValueError(f'{name}: describe the blocker')
    graph = {name: row['requires'] for name, row in packages.items()}
    for name, deps in graph.items():
        if set(deps) - packages.keys() or len(set(deps)) != len(deps):
            raise ValueError(f'{name}: unknown or duplicate requirement')
    levels = {}
    waves = defaultdict(list)
    for name in TopologicalSorter(graph).static_order():
        levels[name] = 1 + max((levels[d] for d in graph[name]), default=0)
        waves[levels[name]].append(name)
    return waves


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--write', action='store_true', help='regenerate LIBRARIES.md')
    mode.add_argument('--check', action='store_true', help='fail on a stale register')
    args = parser.parse_args()
    data = json.loads((ROOT / 'registry.json').read_text(encoding='utf-8'))
    packages = data['libraries']
    waves = schedule(data)
    lines = ['# Library build order', '', '[Roadmap](README.md) · [Handoff](HANDOFF.md) · [Source](registry.json)', '',
             'Each name opens its own plan. Dependencies are design prerequisites, not installed packages. Work within a wave can run in parallel once its direct inputs qualify. The final column gives one consumer check, not the full release test. [Vive GUI](PROJECTS.md#vive-gui) is independent of the Bay package graph.', '']
    ready = []
    for wave, names in sorted(waves.items()):
        lines.extend([f'## Wave {wave}', '', '| Library | Status | Requires | Consumer check |', '| --- | --- | --- | --- |'])
        for name in sorted(names):
            row = packages[name]
            if row['state'] == 'planned' and all(packages[d]['state'] in ACCEPTED for d in row['requires']):
                ready.append(name)
            state = row['state']
            if state in ACCEPTED:
                state = f"[{state}]({row['evidence']})"
            deps = ', '.join(row['requires']) or '—'
            access = ' (member access)' if row.get('view') == 'member' else ''
            lines.append(f"| [{name}]({row['reference']}){access} · {row['subject']} | {state} | {deps} | {row['next']} |")
        lines.append('')
    out = ROOT / 'LIBRARIES.md'
    text = '\n'.join(lines)
    if args.write:
        out.write_text(text, encoding='utf-8')
    elif args.check:
        if text != out.read_text(encoding='utf-8'):
            raise SystemExit('Stale library register: run python3 order.py --write')
        print(f"{len(data['projects'])} projects, {len(packages)} libraries, {len(waves)} waves")
    else:
        print('\n'.join(ready) or 'No unclaimed packages with qualified direct inputs.')


if __name__ == '__main__':
    main()

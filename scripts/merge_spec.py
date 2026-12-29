#!/usr/bin/env python3
"""Turn Runn's published OpenAPI spec into the one this SDK is generated from.

    python3 scripts/merge_spec.py <downloaded.json> runn.json

The generator names methods after `operationId`. Runn renames those without changing the endpoint
(`addPersonToTeam` became `createPersonTeam`), so every operation already in runn.json keeps the
operationId it has there. New operations take Runn's name. Everything else is Runn's spec as is.

Prints what was added, removed and kept under our name. Fails, and leaves runn.json alone, when the
download is not a full OpenAPI spec or two operations would share a name.
"""

import json
import sys
from collections import Counter

METHODS = ('get', 'put', 'post', 'delete', 'options', 'head', 'patch', 'trace')


def operations(spec):
    return {
        (method, path): item[method]
        for path, item in spec['paths'].items()
        for method in METHODS
        if method in item
    }


def main(src, dst):
    with open(src, encoding='utf-8') as f:
        spec = json.load(f)
    with open(dst, encoding='utf-8') as f:
        ours = operations(json.load(f))

    if not spec.get('openapi') or not spec.get('paths') or not spec.get('security'):
        raise SystemExit('the download has no openapi version, paths or security: not a usable spec')
    theirs = operations(spec)
    if len(theirs) < len(ours) * 0.9:
        raise SystemExit(f'the download has {len(theirs)} operations and we have {len(ours)}: refusing')
    unnamed = [key for key, op in theirs.items() if not op.get('operationId')]
    if unnamed:
        raise SystemExit(f'operations with no operationId: {unnamed}')

    kept = []
    for key in sorted(theirs.keys() & ours.keys(), key=lambda k: (k[1], k[0])):
        name = ours[key]['operationId']
        if theirs[key]['operationId'] != name:
            kept.append(f"{name} (Runn: {theirs[key]['operationId']})")
            theirs[key]['operationId'] = name

    clashes = [name for name, n in Counter(op['operationId'] for op in theirs.values()).items() if n > 1]
    if clashes:
        raise SystemExit(f'two operations would share a name: {clashes}. Rename the new one here.')

    with open(dst, 'w', encoding='utf-8') as f:
        f.write(json.dumps(spec, indent=4, ensure_ascii=False) + '\n')

    def show(title, lines):
        print(f'{len(lines):5}  {title}')
        for line in lines:
            print(f'         {line}')

    show('operations added', [f"{theirs[k]['operationId']}  {k[0].upper()} {k[1]}" for k in theirs if k not in ours])
    show('operations removed', [f"{ours[k]['operationId']}  {k[0].upper()} {k[1]}" for k in ours if k not in theirs])
    show('operations kept under our name', kept)


if __name__ == '__main__':
    if len(sys.argv) != 3:
        raise SystemExit('usage: merge_spec.py <downloaded.json> <runn.json>')
    main(sys.argv[1], sys.argv[2])

"""Stage and verify the proposed Agent Skills discovery 0.2.0 single-file profile.

No network, hosting or publishing. Output is a new directory outside the source.
"""
import argparse
import hashlib
import json
import os
import shutil
import sys
from pathlib import Path

if __package__ in (None, ''):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.validate import ROOT, parse_skill, validate

SCHEMA = 'https://schemas.agentskills.io/discovery/0.2.0/schema.json'
PREFIX = '.well-known/agent-skills/'


def build_index(root=ROOT):
    root = Path(root)
    validate(root)
    entries, artifacts = [], {}
    for source in sorted((root/'skills').glob('*/SKILL.md')):
        metadata, _ = parse_skill(source)
        name = metadata['name']
        raw = source.read_bytes()
        url = name + '/SKILL.md'
        entries.append({'name': name, 'type': 'skill-md', 'description': metadata['description'],
                        'url': url, 'digest': 'sha256:' + hashlib.sha256(raw).hexdigest()})
        artifacts[PREFIX+url] = raw
    return {'$schema': SCHEMA, 'skills': entries}, artifacts


def payloads(root):
    index, artifacts = build_index(root)
    artifacts[PREFIX+'index.json'] = (json.dumps(index, indent=2, ensure_ascii=False)+'\n').encode('utf-8')
    return artifacts


def stage(output, root=ROOT):
    root = Path(root).resolve()
    # Check the supplied parents before normalization can remove a symlink or missing directory.
    supplied = Path(output)
    absolute = supplied if supplied.is_absolute() else Path.cwd() / supplied
    for parent in reversed(absolute.parents):
        if parent.is_symlink() or not parent.is_dir():
            raise ValueError('Choose an existing, non-symlinked output parent.')
    output = Path(os.path.abspath(absolute))
    if output == root or root in output.parents or output.exists() or output.is_symlink():
        raise ValueError('Choose a new output directory outside the source tree.')
    artifacts = payloads(root)
    output.mkdir(mode=0o755)
    try:
        for relative, raw in artifacts.items():
            path = output/relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(raw)
        verify(output, root)
    except Exception:
        shutil.rmtree(output)
        raise
    return len(artifacts)-1


def verify(output, root=ROOT):
    artifacts = payloads(root)
    output = Path(output)
    if output.is_symlink() or not output.is_dir() or any(p.is_symlink() for p in output.parents):
        raise ValueError('Expected a real staging directory.')
    seen = set()
    for current, dirs, files in os.walk(output, followlinks=False):
        for name in dirs + files:
            item = Path(current)/name
            if item.is_symlink():
                raise ValueError('Symlink in staged tree.')
        for name in files:
            item = Path(current)/name
            if not item.is_file():
                raise ValueError('Nonregular staged file.')
            seen.add(item.relative_to(output).as_posix())
    if seen != set(artifacts):
        raise ValueError('Unexpected staged file inventory.')
    for relative, raw in artifacts.items():
        path = output/relative
        if path.stat().st_size != len(raw) or path.read_bytes() != raw:
            raise ValueError('Staged artifact differs from its reviewed source: '+relative)
    return len(artifacts)-1


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=('stage','verify'))
    parser.add_argument('output')
    args = parser.parse_args(argv)
    try:
        count = (stage if args.action == 'stage' else verify)(args.output)
    except (OSError, ValueError) as error:
        print('FAIL: '+str(error), file=sys.stderr)
        return 1
    print(f'PASS — nudisco ai der: {count} verified staged skills; no publication.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())

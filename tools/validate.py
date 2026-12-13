#!/usr/bin/env python3
"""Maintainer-side, offline structural checks for nudisco ai der.

The frontmatter reader deliberately supports the small JSON-scalar YAML subset
used by this repository. This is not a general YAML or OpenAPI validator.
"""
import hashlib
import json
import re
import sys
from pathlib import Path

try:
    from .public_files import validate_public_files
    from .validate_workflows import validate_workflows
except ImportError:  # Direct execution: python3 tools/validate.py
    from public_files import validate_public_files
    from validate_workflows import validate_workflows

ROOT = Path(__file__).resolve().parents[1]
MANIFESTS = ['plugin.json', '.codex-plugin/plugin.json', '.claude-plugin/plugin.json']
COMMON = {'name','version','description','author','homepage','repository','license','keywords'}
SLUG = re.compile(r'^[a-z0-9]+(?:-[a-z0-9]+)*$')
VERSION = re.compile(r'^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)$')


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_json(path):
    def pairs(values):
        result = {}
        for key, value in values:
            require(key not in result, f'{path}: duplicate key {key}')
            result[key] = value
        return result
    return json.loads(path.read_text(encoding='utf-8'), object_pairs_hook=pairs)


def scalar(text):
    if text.startswith('"'):
        value = json.loads(text)
        require(isinstance(value, str), 'Expected a string')
        return value
    require(bool(re.fullmatch(r'[A-Za-z0-9.-]+', text)), 'Unsupported frontmatter scalar')
    return text


def validate_citation_metadata(root, manifest):
    """Check the reviewed metadata profile, not arbitrary YAML or JSON-LD.

    Der deliberately uses a small, deterministic CFF layout. A version or
    identity change requires updating both metadata files with the manifests.
    No external schema, context, URL or catalogue is fetched here.
    """
    author = {'@type': 'Organization', 'name': 'nudisco ai',
              'url': manifest['author']['url']}
    repository = manifest['repository']
    expected = {
        '@context': 'https://w3id.org/codemeta/3.0',
        '@type': 'SoftwareSourceCode', 'name': 'nudisco ai der',
        'description': manifest['description'], 'version': manifest['version'],
        'author': author, 'publisher': author, 'codeRepository': repository,
        'url': repository, 'license': 'https://spdx.org/licenses/MIT.html',
        'keywords': manifest['keywords'],
    }
    require(read_json(root/'codemeta.json') == expected,
            'CodeMeta metadata differs from reviewed project identity or version')
    quote = lambda value: json.dumps(value, ensure_ascii=False)
    cff = '\n'.join([
        'cff-version: "1.2.0"',
        'message: "If you use or adapt this collection, please cite it using this metadata."',
        'title: "nudisco ai der"', 'type: software', 'authors:',
        '  - name: "nudisco ai"', 'version: ' + quote(manifest['version']),
        'repository-code: ' + quote(repository), 'url: ' + quote(repository),
        'license: MIT', '',
    ])
    require((root/'CITATION.cff').read_text(encoding='utf-8') == cff,
            'CITATION.cff differs from reviewed project identity or version')


def validate_toolkit_metadata(root, manifest):
    # This constrained profile uses simple strings and arrays; avoid a runtime
    # TOML dependency on Python 3.10. A native build checks TOML separately.
    text = (root/'pyproject.toml').read_text(encoding='utf-8')
    section = text.split('[project]\n', 1)[1].split('\n[', 1)[0]
    for line in ('name = "nudisco-ai-der"', 'version = "'+manifest['version']+'"',
                 'authors = [{name = "nudisco ai"}]', 'license = "MIT"',
                 'requires-python = ">=3.10"', 'dependencies = []'):
        require(section.splitlines().count(line) == 1, 'Toolkit metadata diverges: '+line)
    require('[project.scripts]\nnudisco-ai-inspect-site = "nudisco_ai_der.inspect_site:main"\nnudisco-ai-check-site = "nudisco_ai_der.integrity:main"\n' in text,
            'Unexpected toolkit entry points')
    require('[tool.setuptools]\npackages = ["nudisco_ai_der"]\ninclude-package-data = false\n' in text,
            'Unexpected toolkit package boundary')


def parse_skill(path):
    text = path.read_text(encoding='utf-8')
    require(text.startswith('---\n'), f'{path}: missing frontmatter')
    parts = text.split('\n---\n', 1)
    require(len(parts) == 2, f'{path}: unclosed frontmatter')
    header, body = parts[0][4:], parts[1]
    data = {}
    for line in header.splitlines():
        if line == 'metadata:':
            require('metadata' not in data, f'{path}: duplicate metadata')
            data['metadata'] = {}
            continue
        m = re.fullmatch(r'(  )?([a-z-]+): (.+)', line)
        require(m is not None, f'{path}: unsupported frontmatter line: {line}')
        target = data.get('metadata') if m.group(1) else data
        require(isinstance(target, dict), f'{path}: invalid metadata indentation')
        key = m.group(2)
        require(key not in target, f'{path}: duplicate field {key}')
        target[key] = scalar(m.group(3))
    return data, body.strip()


def validate(root=ROOT):
    root = Path(root)
    for p in root.rglob('*'):
        require(not p.is_symlink(), f'No symlinks allowed: {p}')
    manifests = [read_json(root / p) for p in MANIFESTS]
    portable, codex, claude = manifests
    for i,m in enumerate(manifests):
        require(isinstance(m,dict), 'Manifest must be an object')
        require(COMMON <= m.keys(), f'{MANIFESTS[i]}: missing common fields')
        require(all(m[k] == portable[k] for k in COMMON), f'{MANIFESTS[i]}: inconsistent identity')
    require(set(portable) == COMMON | {'$schema','extensions'}, 'Unexpected portable manifest fields')
    require(set(codex) == COMMON | {'skills','interface'}, 'Unexpected Codex manifest fields')
    require(set(claude) == COMMON | {'displayName'}, 'Unexpected Claude manifest fields')
    require(portable['$schema'] == 'https://agent-plugins.org/schemas/1.0.0/plugin.schema.json', 'Wrong portable schema')
    require(portable['name'] == 'nudisco-ai-der', 'Unexpected plugin identity')
    require(bool(VERSION.fullmatch(portable['version'])), 'Expected a stable semantic version')
    require(portable['author']['name'] == 'nudisco ai', 'Publisher identity must be preserved')
    require(portable['repository'] == 'https://github.com/nudisco-ai/nudisco-ai-der', 'Unexpected repository identity')
    require(portable['author']['url'] == portable['homepage'] == 'https://nudisco-ai.whoismister-e.workers.dev/', 'Unexpected publisher URL')
    validate_citation_metadata(root, portable)
    validate_toolkit_metadata(root, portable)
    require(portable['description'].startswith('nudisco ai der:'), 'Missing concise branded description')
    require(portable['license'] == 'MIT' and (root/'LICENSE').is_file(), 'Expected a matching MIT license')
    require(codex['skills'] == './skills/', 'Skills path must remain local')
    require(portable['extensions'] == {'com.openai':{'interface':codex['interface']}}, 'Unexpected portable extensions')
    require(codex['interface']['displayName'] == claude['displayName'] == 'nudisco ai der', 'Inconsistent display name')
    require(not any((root/p).exists() for p in ('hooks','mcp.json','.mcp.json','.app.json','agents','commands','scripts','lsp.json','.lsp.json')), 'Unexpected runtime components')
    paths = sorted((root/'skills').glob('*/SKILL.md'))
    require(len(paths) >= 1, 'No skills found')
    require(set((root/'skills').glob('*')) == {p.parent for p in paths}, 'Unexpected skill directory layout')
    hashes, descriptions = set(), set()
    for p in paths:
        require(list(p.parent.iterdir()) == [p], f'{p.parent}: only reviewed text skill files are allowed')
        m, body = parse_skill(p)
        require(set(m) == {'name','description','license','metadata'}, f'{p}: unexpected skill fields')
        require(m['name'] == p.parent.name and bool(SLUG.fullmatch(m['name'])) and len(m['name'])<=64, f'{p}: invalid or mismatched skill name')
        require(m['name'].startswith('nudisco-ai-'), f'{p}: inconsistent publisher namespace')
        require(0 < len(m['description']) <= 1024 and 'nudisco ai' in m['description'], f'{p}: invalid description')
        require(set(m['metadata']) == {'author','version','project'}, f'{p}: unexpected metadata')
        require(m['metadata']['author'] == 'nudisco ai' and m['metadata']['project'] == 'nudisco ai der', f'{p}: inconsistent metadata')
        require(isinstance(m['metadata']['version'], str) and bool(VERSION.fullmatch(m['metadata']['version'])), f'{p}: invalid skill version')
        require(m['license'] == portable['license'], f'{p}: inconsistent license')
        require(180 <= len(body.split()) and len(body.splitlines()) < 500, f'{p}: skill body empty, too short, or too long')
        require('example' in body.lower(), f'{p}: include a practical example')
        h=hashlib.sha256(body.encode()).hexdigest()
        require(h not in hashes and m['description'] not in descriptions, f'{p}: duplicate material')
        hashes.add(h); descriptions.add(m['description'])
    api = read_json(root/'openapi.json')
    require(api.get('openapi') == '3.1.0', 'Unexpected OpenAPI version')
    require(api['info']['title'].startswith('nudisco ai') and 'source-reviewed REST subset' in api['info']['title'], 'API title must state the limited scope')
    require(api['x-nudisco-ai-provenance']['live-verified'] is False, 'This snapshot is not live verified')
    require(api['info']['version'] == portable['version'], 'API document version must match collection')
    require(api['x-nudisco-ai-provenance']['status'] == 'source-reviewed-rest-subset', 'Unexpected API provenance')
    require(api['externalDocs']['url'] == 'https://nudisco-api.whoismister-e.workers.dev/api/openapi.json', 'Authoritative API document link changed')
    require(api['servers'] == [{'url':'https://nudisco-api.whoismister-e.workers.dev'}], 'Unexpected service host')
    require(set(api['paths']) == {'/api/v1/capabilities','/api/v1/resources','/api/v1/search','/api/v1/records/{id}'}, 'Unexpected API route inventory')
    ids=set()
    for path, item in api['paths'].items():
        require(set(item)=={'get'}, f'{path}: only documented read operations allowed')
        op=item['get']; oid=op['operationId']
        require(oid not in ids, f'{path}: duplicate operationId');ids.add(oid)
        require('200' in op['responses'], f'{path}: missing success response')
        schema_name = {'/api/v1/capabilities':'Capabilities','/api/v1/resources':'Resources','/api/v1/search':'SearchResponse','/api/v1/records/{id}':'PublicRecord'}[path]
        require(op['responses']['200']['content']['application/json']['schema'] == {'$ref':'#/components/schemas/'+schema_name}, f'{path}: missing reviewed response schema')
        require(api['components']['schemas'][schema_name].get('required'), f'{path}: missing required response fields')
        params=op.get('parameters',[])
        for key in re.findall(r'\{([^}]+)\}',path):
            require(any(p['name']==key and p['in']=='path' and p['required'] is True for p in params), f'{path}: missing required path parameter {key}')
    require('nudisco ai' in (root/'README.md').read_text(), 'README lacks project identity')
    require((root/'SECURITY.md').is_file() and (root/'docs/discovery.md').is_file(), 'Missing review/provenance notes')
    rules = sorted((root/'.cursor/rules').glob('*.mdc'))
    require(len(rules) == 2, 'Expected two reviewed Cursor rules')
    for path in rules:
        source = path.read_text(encoding='utf-8')
        require(source.startswith('---\n'), f'{path}: missing rule frontmatter')
        parts = source[4:].split('\n---\n', 1)
        require(len(parts) == 2, f'{path}: unclosed rule frontmatter')
        header = parts[0].splitlines()
        require(len(header) == 2 and header[0].startswith('description: ') and header[1] == 'alwaysApply: false', f'{path}: rule must be selective and described')
        description = scalar(header[0].removeprefix('description: '))
        require(bool(description.strip()) and bool(parts[1].strip()), f'{path}: empty rule')
    imports = (root/'CLAUDE.md').read_text(encoding='utf-8').splitlines()
    require('@AGENTS.md' in imports, 'CLAUDE.md must import canonical repository instructions')
    workflows = validate_workflows(root)
    validate_public_files(root)
    return {'skills':len(paths),'manifests':len(manifests),'documented_read_routes':len(ids),'cursor_rules':len(rules),**workflows}


if __name__=='__main__':
    try:
        result=validate()
        print('PASS — nudisco ai der local structural checks:', json.dumps(result,sort_keys=True))
    except (OSError,ValueError,KeyError,TypeError,AttributeError) as e:
        print(f'FAIL: {e}',file=sys.stderr)
        sys.exit(1)

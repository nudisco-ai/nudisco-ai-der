"""Explicit publication boundary for reviewed nudisco ai der source.

Adding a file requires a deliberate allowlist change. Git metadata and Python
bytecode may exist locally but are never release inputs. No glob selects public
content, and no private handoff path is an implicit exception.
"""
import os
import stat
from pathlib import Path, PurePosixPath


PUBLIC_FILES = (
    '.claude-plugin/plugin.json',
    '.codex-plugin/plugin.json',
    '.cursor/rules/nudisco-ai-immersive-web.mdc',
    '.cursor/rules/nudisco-ai-privacy.mdc',
    '.github/workflows/validate.yml',
    '.gitignore',
    'AGENTS.md',
    'CHANGELOG.md',
    'CITATION.cff',
    'CLAUDE.md',
    'DESIGN.md',
    'LICENSE',
    'README.md',
    'SECURITY.md',
    'codemeta.json',
    'docs/developer-toolkit.md',
    'docs/discovery.md',
    'docs/markdown-discovery.md',
    'docs/n8n-discovery.md',
    'docs/site-inspector.md',
    'docs/skill-discovery.md',
    'docs/validation.md',
    'examples/README.md',
    'examples/immersive-rendering/README.md',
    'examples/immersive-rendering/index.html',
    'examples/interactive-history/README.md',
    'examples/interactive-history/index.html',
    'examples/listening-clock/README.md',
    'examples/listening-clock/index.html',
    'examples/offline-starter/README.md',
    'examples/offline-starter/index.html',
    'examples/public-release/README.md',
    'examples/spatial-text/README.md',
    'examples/spatial-text/index.html',
    'examples/workflow-publication/README.md',
    'examples/workflow-publication/clean.fixture.json',
    'examples/workflow-publication/expected-findings.md',
    'examples/workflow-publication/needs-review.fixture.json',
    'examples/workflow-publication/unknown-node.fixture.json',
    'nudisco_ai_der/__init__.py',
    'nudisco_ai_der/inspect_site.py',
    'nudisco_ai_der/integrity.py',
    'openapi.json',
    'plugin.json',
    'pyproject.toml',
    'skills/nudisco-ai-immersive-rendering/SKILL.md',
    'skills/nudisco-ai-interactive-history/SKILL.md',
    'skills/nudisco-ai-listening-clock/SKILL.md',
    'skills/nudisco-ai-passive-discovery/SKILL.md',
    'skills/nudisco-ai-privacy-audit/SKILL.md',
    'skills/nudisco-ai-readonly-api/SKILL.md',
    'skills/nudisco-ai-retire-counters/SKILL.md',
    'skills/nudisco-ai-static-release/SKILL.md',
    'skills/nudisco-ai-workflow-publication/SKILL.md',
    'tests/interactive_history_harness.cjs',
    'tests/listening_clock_harness.cjs',
    'tests/rendering_harness.cjs',
    'tests/spatial_text_harness.cjs',
    'tests/test_compare_urls.py',
    'tests/test_inspect_site.py',
    'tests/test_integrity.py',
    'tests/test_interactive_history.py',
    'tests/test_listening_clock.py',
    'tests/test_package_release.py',
    'tests/test_playback_coverage.py',
    'tests/test_rendering.py',
    'tests/test_skill_index.py',
    'tests/test_spatial_text.py',
    'tests/test_validate.py',
    'tests/test_workflows.py',
    'tools/check_site.py',
    'tools/compare_urls.py',
    'tools/inspect_site.py',
    'tools/package_release.py',
    'tools/playback_coverage.py',
    'tools/public_files.py',
    'tools/skill_index.py',
    'tools/validate.py',
    'tools/validate_workflows.py',
    'workflows/README.md',
    'workflows/n8n/nudisco-ai-public-api-record.json',
    'workflows/n8n/nudisco-ai-public-api-search.json',
    'workflows/n8n/nudisco-ai-response-headers.json',
    'workflows/n8n/nudisco-ai-rss-reader.json',
)


def validate_public_files(root):
    """Check the local tree without following links; return its public count.

    Only root .git, __pycache__ directories and regular .pyc files are ignored.
    Symlinks at an ignored boundary are still rejected. A .git tree is pruned
    entirely because its internal objects are not candidate content.
    """
    root = Path(root)
    if root.is_symlink() or not root.is_dir():
        raise ValueError('Public source root must be a real directory')
    if PUBLIC_FILES != tuple(sorted(set(PUBLIC_FILES))):
        raise ValueError('PUBLIC_FILES must be explicit, sorted and unique')
    allowed = set(PUBLIC_FILES)
    allowed_dirs = {
        str(parent)
        for name in PUBLIC_FILES
        for parent in PurePosixPath(name).parents
        if str(parent) != '.'
    }
    seen = set()

    def walk_error(error):
        raise error

    for current, dirs, files in os.walk(root, followlinks=False, onerror=walk_error):
        current = Path(current)
        for name in list(dirs):
            entry = current / name
            relative = entry.relative_to(root).as_posix()
            if entry.is_symlink():
                raise ValueError(f'No symlinks allowed in public source: {relative}')
            if relative == '.git' or name == '__pycache__':
                dirs.remove(name)
            elif relative not in allowed_dirs:
                raise ValueError(f'Unreviewed public directory: {relative}')
        for name in files:
            entry = current / name
            relative = entry.relative_to(root).as_posix()
            mode = entry.lstat().st_mode
            if stat.S_ISLNK(mode):
                raise ValueError(f'No symlinks allowed in public source: {relative}')
            if not stat.S_ISREG(mode):
                raise ValueError(f'Non-regular public file: {relative}')
            if relative == '.git' or name.endswith('.pyc'):
                continue
            if relative not in allowed:
                raise ValueError(f'Unreviewed public file: {relative}')
            seen.add(relative)
    missing = allowed - seen
    if missing:
        raise ValueError('Missing reviewed public files: ' + ', '.join(sorted(missing)))
    return {'public_files': len(PUBLIC_FILES)}

# nudisco ai der

Privacy-first agent skills and optional n8n workflows from **nudisco ai**. Practical material for independent publishing, public reading APIs, immersive interfaces and passive discovery.

**Version 0.2.0 · review candidate.** Choose the pieces that help your project. The plugin contains six text-only Agent Skills. Repository instructions, Cursor rules, the design reference and n8n templates have their own uses; installing the plugin does not automatically install or run them.

## What's here

| Material | Purpose |
| --- | --- |
| [Six Agent Skills](#agent-skills) | Review privacy, retire counters, test immersive rendering, verify releases, review APIs and assess passive discovery. |
| [Two Cursor rules](.cursor/rules/) | Selectively applied privacy and immersive-interface checks. |
| [AGENTS.md](AGENTS.md) and [CLAUDE.md](CLAUDE.md) | Instructions for agents maintaining this repository; one policy with a compatibility import. |
| [DESIGN.md](DESIGN.md) | A sourced reference for the existing nudisco ai Original reading surface. |
| [Three n8n workflows](workflows/README.md) | Manually read RSS, search the public API or inspect a public page's response headers. |
| [openapi.json](openapi.json) | Four historically documented read operations, explicitly a non-authoritative subset. |

## Agent Skills

| Skill | Use |
| --- | --- |
| [nudisco ai privacy audit](skills/nudisco-ai-privacy-audit/SKILL.md) | Trace browser storage, remote media and telemetry with clear evidence boundaries. |
| [nudisco ai retire counters](skills/nudisco-ai-retire-counters/SKILL.md) | Remove counting dependencies while preserving an intended historical display. |
| [nudisco ai immersive rendering](skills/nudisco-ai-immersive-rendering/SKILL.md) | Test offscreen admission, gestures, continuity and bounded rendering costs. |
| [nudisco ai static release](skills/nudisco-ai-static-release/SKILL.md) | Review guarded changes, generated output, mirrors and rollback. |
| [nudisco ai read-only API](skills/nudisco-ai-readonly-api/SKILL.md) | Review API schemas, tool metadata and retrieval boundaries. |
| [nudisco ai passive discovery](skills/nudisco-ai-passive-discovery/SKILL.md) | Assess independent indexing and prepare accurate public metadata. |

These six skill files are unchanged from 0.1.0 and retain their individual 0.1.0 metadata. The enclosing collection is 0.2.0. Read a skill before enabling it. An agent using it must respect the user's instructions and its permission boundaries.

## Use

### Agent clients

Load an individual `skills/<name>/` directory with a compatible Agent Skills client. Root `plugin.json` uses Agent Plugins 1.0; `.codex-plugin/plugin.json` and `.claude-plugin/plugin.json` describe the same plugin for compatible clients. The three manifests are one identity. No hooks, MCP connections or automatic network requests are registered.

For a local Claude Code checkout, the documented checks are `claude plugin validate .` and `claude --plugin-dir .`. Client loading has not been executed for this candidate. Root `CLAUDE.md` is for repository maintenance: current Claude documentation says plugin-root CLAUDE.md is not loaded as plugin context and can produce a validation warning. See [compatibility and validation](docs/validation.md).

### Cursor and repository instructions

Open this repository to use its maintainer instructions. To reuse a Cursor rule elsewhere, review and copy the selected `.mdc` file into that project's `.cursor/rules/`. Each rule has `alwaysApply: false` and a description; it is available when relevant. These are separate project rules. [Format evidence](docs/markdown-discovery.md).

### n8n

Import one JSON file from `workflows/n8n/` into an existing compatible n8n instance, inspect the displayed public URL and parameters, then execute it manually. Nothing is scheduled or activated. No new hosted service is needed to distribute the templates. See [workflow instructions](workflows/README.md) for node versions, execution settings and RSS limitations.

The workflow settings disable saving execution payloads. Instance diagnostics, host logs and the contacted server remain separate controls. Importing a file does not configure the privacy of an entire n8n installation.

## API material

The bundled [OpenAPI subset](openapi.json) leaves response schemas unspecified and points to the [service-owned document](https://nudisco-api.whoismister-e.workers.dev/api/openapi.json) as authoritative. This candidate's API and RSS fetch attempts could not be completed by the review environment; no downtime or live-contract conclusion follows. The API workflow remains a source-informed example awaiting native import and live validation.

## Validate and package

Python 3.10 or newer, standard library only:

Unzip the candidate and enter its `nudisco-ai-der/` directory. The archive's release inventory and checksum ledger sit alongside that directory, outside the repository source.

```bash
python3 tools/validate.py
python3 -m unittest discover -s tests -v
python3 tools/package_release.py pack ../nudisco-ai-der-v0.2.0.zip
python3 tools/package_release.py verify ../nudisco-ai-der-v0.2.0.zip
```

Validation is offline. It checks the reviewed file boundary, identity, text skills, API subset and manual workflow constraints. The packer uses an explicit file list, refuses extra files and existing output archives, and writes an inventory and checksums. It does not publish or install. GitHub Actions runs validation on real repository events. [Actual test scope](docs/validation.md).

## Discovery

Recognition of a file format, discovery of this repository and creation of an independent public listing are separate outcomes. This candidate claims no external listing. [Research and limits](docs/discovery.md) cover plugin/API catalogues, Markdown harvesting and n8n discovery, including thresholds and search limits.

No directory submissions, outreach, tracking, artificial activity or recurring discovery jobs are included. Existing nudisco ai projects keep their own roles.

## Identity and rights

Project: **nudisco ai der** · Author: **nudisco ai**

- [nudisco ai](https://nudisco-ai.whoismister-e.workers.dev/)
- [Public reading API](https://nudisco-api.whoismister-e.workers.dev/)
- [Intended repository](https://github.com/nudisco-ai/nudisco-ai-der) — no publication or existence claim is made by this local candidate.

The proposed MIT license is retained for new der material, subject to the owner's approval before public release. It does not license external writings, artwork or other nudisco ai projects. See [LICENSE](LICENSE), [security](SECURITY.md) and [changelog](CHANGELOG.md).

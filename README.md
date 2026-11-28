# nudisco ai der

Privacy-first agent skills, optional n8n workflows, local tools and offline examples from **nudisco ai**. Practical material for independent publishing, public reading APIs, immersive interfaces and passive discovery.

**Version 0.5.0.** Choose the pieces that help your project. The plugin contains nine text-only Agent Skills. Repository instructions, Cursor rules, the design reference, local tools, n8n templates and examples have their own uses; installing the plugin does not automatically install or run them.

## Something to open

Download and extract the source package, then open the **[offline publishing starter](examples/offline-starter/index.html)** in your browser. It is a self-contained HTML/CSS reading page that you can copy and edit, with system fonts, ordinary navigation and a print layout. Follow its [short guide](examples/offline-starter/README.md).

For an interactive example, open **[the immersive-rendering demonstration](examples/immersive-rendering/index.html)**. It shows how objects enter a moving view, including a deliberate failing case and a delayed arrival. See the rendering [walkthrough](examples/immersive-rendering/README.md).

Three further examples explore techniques developed through nudisco ai's publishing work:

| Example | Try it | What to learn |
| --- | --- | --- |
| [Interactive history](examples/interactive-history/README.md) | Open [index.html](examples/interactive-history/index.html), change a rendition's controls, then continue. | Preserve independent interface state while successive renditions lose elements and distant views leave the DOM. |
| [Listening clock](examples/listening-clock/README.md) | Open [index.html](examples/listening-clock/index.html), simulate playback, seek, pause and skip. | Account for played media ranges, advance independent story series and schedule a special at a safe boundary. The simulator is silent. |
| [Spatial text](examples/spatial-text/README.md) | Open [index.html](examples/spatial-text/index.html), move a note, pan away and find it again. | Keep displaced world coordinates independent of mounted text, preserve reading controls and switch to a lightweight overview. |

Each HTML file is self-contained and works locally without installation or a hosted service. The examples use synthetic content and state their own limits. Download or clone the repository to open them; GitHub's file view displays their source.

For a written example, start with the [workflow publication review](examples/workflow-publication/README.md): compare fictional exports with the expected findings. The JSON files there are inspection fixtures, separate from supported n8n templates. [All examples](examples/README.md).

## What's here

| Material | Purpose |
| --- | --- |
| [Nine Agent Skills](#agent-skills) | Review publishing and privacy, preserve immersive interfaces and interactive histories, and design playback accounting. |
| [Two Cursor rules](.cursor/rules/) | Selectively applied privacy and immersive-interface checks. |
| [AGENTS.md](AGENTS.md) and [CLAUDE.md](CLAUDE.md) | Instructions for agents maintaining this repository; one policy with a compatibility import. |
| [DESIGN.md](DESIGN.md) | A sourced reference for the existing nudisco ai Original reading surface. |
| [Three n8n workflows](workflows/README.md) | Manually read RSS, search the public API or inspect a public page's response headers. |
| [openapi.json](openapi.json) | Four historically documented read operations, explicitly a non-authoritative subset. |
| [Local site inspector](docs/site-inspector.md) | Review HTML, CSS and JavaScript files for recognizable network, storage and dynamic-code patterns without running them. |
| [Offline examples](examples/README.md) | Adapt a publishing starter, explore four interactive demonstrations, review synthetic workflow exports and walk through a public release. |

## Agent Skills

| Skill | Use |
| --- | --- |
| [nudisco ai privacy audit](skills/nudisco-ai-privacy-audit/SKILL.md) | Trace browser storage, remote media and telemetry with clear evidence boundaries. |
| [nudisco ai retire counters](skills/nudisco-ai-retire-counters/SKILL.md) | Remove counting dependencies while preserving an intended historical display. |
| [nudisco ai immersive rendering](skills/nudisco-ai-immersive-rendering/SKILL.md) | Test offscreen admission, displaced-object continuity, native reading controls, gestures and bounded rendering costs. |
| [nudisco ai interactive history](skills/nudisco-ai-interactive-history/SKILL.md) | Preserve independent state, cumulative changes, focus and scroll position across virtualized interface renditions. |
| [nudisco ai listening clock](skills/nudisco-ai-listening-clock/SKILL.md) | Separate played media time from seeks and pauses; advance stories and schedule specials at safe boundaries. |
| [nudisco ai static release](skills/nudisco-ai-static-release/SKILL.md) | Review guarded changes, generated output, mirrors and rollback. |
| [nudisco ai read-only API](skills/nudisco-ai-readonly-api/SKILL.md) | Review API schemas, tool metadata and retrieval boundaries. |
| [nudisco ai passive discovery](skills/nudisco-ai-passive-discovery/SKILL.md) | Assess independent indexing and prepare accurate public metadata. |
| [nudisco ai workflow publication](skills/nudisco-ai-workflow-publication/SKILL.md) | Review an n8n JSON export for private material, triggers, destinations and reuse limitations before public sharing. |

The immersive-rendering skill is version 0.2.0. The two new skills and six unchanged skills are version 0.1.0; the enclosing collection is 0.5.0. Read a skill before enabling it. An agent using it must respect the user's instructions and its permission boundaries. Each skill is understandable without the optional repository examples or tools.

## Use

### Local site inspection

From a local checkout, use Python 3.10 or newer:

```bash
python3 tools/inspect_site.py examples/offline-starter
python3 tools/inspect_site.py /path/to/your/site --format json
```

The inspector reads selected local source files and prints review locations. It does not execute the source or request its URLs. Reports omit source excerpts and destination values; relative filenames may still be sensitive. A finding is a reason to inspect the code, and a result with no recognized patterns is not a privacy certificate. File, byte and traversal limits are explicit. See [coverage, exit codes and examples](docs/site-inspector.md).

### Agent clients

Load an individual `skills/<name>/` directory with a compatible Agent Skills client. Root `plugin.json` uses Agent Plugins 1.0; `.codex-plugin/plugin.json` and `.claude-plugin/plugin.json` describe the same plugin for compatible clients. The three manifests are one identity. No hooks, MCP connections or automatic network requests are registered.

For a local Claude Code checkout, the documented checks are `claude plugin validate .` and `claude --plugin-dir .`. Native client loading remains untested in this release. Root `CLAUDE.md` is for repository maintenance: the baseline compatibility review found that plugin-root CLAUDE.md is not loaded as plugin context and can produce a validation warning. See [compatibility and validation](docs/validation.md).

### Cursor and repository instructions

Open this repository to use its maintainer instructions. To reuse a Cursor rule elsewhere, review and copy the selected `.mdc` file into that project's `.cursor/rules/`. Each rule has `alwaysApply: false` and a description; it is available when relevant. These are separate project rules. [Format evidence](docs/markdown-discovery.md).

### n8n

Import one JSON file from `workflows/n8n/` into an existing compatible n8n instance, inspect the displayed public URL and parameters, then execute it manually. Nothing is scheduled or activated. No new hosted service is needed to distribute the templates. See [workflow instructions](workflows/README.md) for node versions, execution settings and RSS limitations.

The workflow settings disable saving execution payloads. Instance diagnostics, host logs and the contacted server remain separate controls. Importing a file does not configure the privacy of an entire n8n installation.

## API material

The bundled [OpenAPI subset](openapi.json) leaves response schemas unspecified and points to the [service-owned document](https://nudisco-api.whoismister-e.workers.dev/api/openapi.json) as authoritative. Review-environment API and RSS retrieval attempts could not be completed; no downtime or live-contract conclusion follows. The API workflow remains a source-informed example awaiting native import and live validation. A proposed single-record lookup is deferred until its authoritative contract can be checked.

## Validate and package

Python 3.10 or newer, standard library only:

Unzip the source package and enter its `nudisco-ai-der/` directory. The archive's release inventory and checksum ledger sit alongside that directory, outside the repository source.

```bash
python3 tools/validate.py
python3 -m unittest discover -s tests -v
python3 tools/package_release.py pack ../nudisco-ai-der-v0.5.0.zip
python3 tools/package_release.py verify ../nudisco-ai-der-v0.5.0.zip
```

Validation is offline. It checks the reviewed file boundary, identity, text skills, API subset and manual workflow constraints. The suite also checks the local inspector. Interactive-example model tests use Node when it is available and are explicitly skipped otherwise; they execute the example scripts with controlled browser doubles. Native rendering and device behavior require separate checks. No npm installation is needed.

The packer uses an explicit file list, refuses extra files and existing output archives, and writes an inventory and checksums. It does not publish or install. GitHub Actions runs validation on real repository events. The [release walkthrough](examples/public-release/README.md) demonstrates a rejected extra file and a valid package. [Actual test scope](docs/validation.md).

## Discovery

Use the [source and compatibility guide](docs/discovery.md) to identify this package and understand what external catalogue entries can establish. Recognition of a file format, discovery of this repository and creation of an independent public listing are separate outcomes. Historical research on plugin/API catalogues, Markdown harvesting and n8n discovery is linked there. No independent listing is claimed for this update.

No directory submissions, outreach, tracking, artificial activity or recurring discovery jobs are included. Existing nudisco ai projects keep their own roles.

## Identity and rights

Project: **nudisco ai der** · Author: **nudisco ai**

- [nudisco ai](https://nudisco-ai.whoismister-e.workers.dev/)
- [Public reading API](https://nudisco-api.whoismister-e.workers.dev/)
- [Public repository](https://github.com/nudisco-ai/nudisco-ai-der)

The MIT license covers new der material. It does not license external writings, artwork or other nudisco ai projects. Synthetic examples contain no owner production records or private creative source. See [LICENSE](LICENSE), [security](SECURITY.md) and [changelog](CHANGELOG.md).

doctor.discoh doctordisco doc nudisco ai doc was here

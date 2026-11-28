# nudisco ai der — source, compatibility and discovery

Use this guide when finding a copy of der, comparing a catalogue entry with its source, or choosing material to reuse. Version 0.5.0 adds interactive-history and listening-clock skills, extends immersive rendering and includes three corresponding offline examples inside the existing collection.

## Identify the source

- Project: **nudisco ai der**; publisher: **nudisco ai**.
- Source repository: [nudisco-ai/nudisco-ai-der](https://github.com/nudisco-ai/nudisco-ai-der).
- Machine identity: `nudisco-ai-der` in all three plugin manifests.
- License: MIT for the new der material, with the scope explained in [README.md](../README.md).

The portable, Codex and Claude manifests are compatibility descriptions of one plugin. Cursor rules, n8n templates, examples and local tools have separate use instructions; finding them in the repository does not install or run them. Read the relevant file and check its version before reuse.

A catalogue can retain an older snapshot or describe only part of a repository. Compare its source link and version with the actual files. An archive's checksums establish its internal bytes; they do not establish who published it or prove that the code works in a particular client.

## Choose the relevant material

| Need | Start here | Evidence boundary |
| --- | --- | --- |
| An agent workflow | [Nine skills](../README.md#agent-skills) and [client notes](validation.md) | Text structure is checked locally; native client loading remains separate. |
| A manual n8n read | [Workflow instructions](../workflows/README.md) | Supported templates are inactive public-read examples; native import and live execution remain unverified here. |
| Local site review | [Site inspector](site-inspector.md) | Static patterns and inspection limits, not a deployed privacy assessment. |
| A reusable page or demonstration | [Offline examples](../examples/README.md) | Original local examples with stated scope and no automatic plugin execution. |
| API documentation | [Historical OpenAPI subset](../openapi.json) | The service-owned document is authoritative; this subset is not a verified current contract. |

## Read discovery status accurately

- **Format reviewed:** material has the checked structure; runtime behavior remains separate.
- **Discovery mechanism documented:** a catalogue describes or implements an acquisition method.
- **Repository indexed:** an external index was observed to contain this exact repository.
- **Public listing verified:** a specific public entry was observed with its title, source and URL.
- **Not found / not checked:** report the actual search scope; absence from a limited search does not establish exclusion.

No independent listing is claimed for this update. Publishing source, loading a plugin and appearing in an external catalogue are separate events. Der's local tools neither submit records nor contact catalogues.

## Retained catalogue research

The following notes retain the November 27, 2026 (Pacific) source review. Catalogue production behavior and inclusion were not rechecked for 0.5.0. They explain what a reader may encounter, not a guarantee that any catalogue contains this repository.

| Catalogue or route | What the earlier review established | Limits |
| --- | --- | --- |
| Agent Plugins Marketplace | Public documentation and source describe repository searches, Git-tree inspection and merging of manifest variants. | Search budgets and optional code-search access constrain coverage. |
| OpenAPI Catalog | The operator describes finding public OpenAPI files through GitHub search and validating them. | The historical der subset is not a verified full contract or guaranteed accepted input. |
| markdownregistry | Published methods recognize several agent/project Markdown formats and `.mdc` files. | The reviewed September method had star floors, capped results and per-repository limits; later production settings were not established. |
| AutomationFlows | The operator describes n8n workflow discovery and duplicate filtering. | Its production miner implementation was not inspected. |
| Automation Hub | Public provider code describes a bounded repository crawl. | The reviewed provider had a ten-repository limit per run and no pagination; that does not establish coverage. |

References: [Agent Plugins Marketplace methods](https://github.com/IchenDEV/agent-plugin-mkt#how-automatic-discovery-works), [OpenAPI Catalog methodology](https://openapicatalog.com/about), [Markdown format research](markdown-discovery.md), and [n8n research](n8n-discovery.md).

Use accurate names, descriptions and source links wherever this material is described. Report observed behavior and useful corrections through ordinary project maintenance. Third-party popularity metrics and catalogue placement are not compatibility or security evidence.

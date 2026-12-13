# nudisco ai der — source, compatibility and discovery

Use this guide to identify a copy of der, compare a catalogue entry with its source or choose material to reuse.

## Identify the source

- Project: **nudisco ai der**; publisher: **nudisco ai**.
- Source repository: [nudisco-ai/nudisco-ai-der](https://github.com/nudisco-ai/nudisco-ai-der).
- Machine identity: `nudisco-ai-der` in all three plugin manifests.
- License: MIT for the new der material, with the scope explained in [README.md](../README.md).

The portable, Codex and Claude manifests are compatibility descriptions of one plugin. Cursor rules, n8n templates, examples and local tools have separate use instructions; finding them in the repository does not install or run them. Read the relevant file and check its version before reuse.

A catalogue can retain an older snapshot or describe only part of a repository. Compare its source link and version with the actual files. An archive's checksums establish its internal bytes; they do not establish who published it or prove that the code works in a particular client.

## Software metadata

The root [CITATION.cff](../CITATION.cff) uses [Citation File Format 1.2.0](https://github.com/citation-file-format/citation-file-format/blob/main/schema-guide.md); [codemeta.json](../codemeta.json) uses the [CodeMeta](https://codemeta.github.io/user-guide/) 3.0 context. They describe the same collection, not two separate products. The author and publisher name represents the project identity, not a claim of legal incorporation or an individual identity.

The local validator checks the reviewed metadata profile and exact agreement with the plugin manifests. On collection version changes, update both metadata files together with the three manifests. These are static files; the local validator does not resolve the JSON-LD context, submit metadata or contact an archive. Their presence does not establish independent indexing, preservation, publication or compatibility with a particular catalogue. No identifier or release date is invented.

## Choose the relevant material

| Need | Start here | Evidence boundary |
| --- | --- | --- |
| An agent workflow | [Nine skills](../README.md#agent-skills) and [client notes](validation.md) | Text structure is checked locally; native client loading remains separate. |
| A manual n8n read | [Workflow instructions](../workflows/README.md) | Supported templates are inactive public-read examples; native import and live execution remain unverified here. |
| Local site review | [Site inspector](site-inspector.md) | Static patterns and inspection limits, not a deployed privacy assessment. |
| A reusable page or demonstration | [Offline examples](../examples/README.md) | Original local examples with stated scope and no automatic plugin execution. |
| API documentation | [Source-reviewed OpenAPI subset](../openapi.json) | Success schemas follow the supplied model; deployed HTTP is unverified. |
| Installable utilities | [Developer toolkit](developer-toolkit.md) | Local installation does not imply package-index publication. |
| Experimental discovery | [Skill index staging](skill-discovery.md) | Proposed format only; no endpoint or deployment. |

## Read discovery status accurately

- **Format reviewed:** material has the checked structure; runtime behavior remains separate.
- **Discovery mechanism documented:** a catalogue describes or implements an acquisition method.
- **Repository indexed:** an external index was observed to contain this exact repository.
- **Public listing verified:** a specific public entry was observed with its title, source and URL.
- **Not found / not checked:** report the actual search scope; absence from a limited search does not establish exclusion.

**Public listing verified on December 13, 2026.** [Agent Plugins Directory](https://agent-plugins.directory/nudisco-ai/nudisco-ai-der) lists **nudisco ai der** by **nudisco ai** with nine skills. Its [version history](https://agent-plugins.directory/nudisco-ai/nudisco-ai-der/versions) identifies **0.6.0** as the latest listed version and links to [`05bc6be`](https://github.com/nudisco-ai/nudisco-ai-der/commit/05bc6be2e5ceac5b1f370864cc94a1d85a643672), published on GitHub on December 3. The directory first saw that version on December 4.

**Second public listing verified on December 13, 2026.** [Awesome Claude Plugins](https://awesomeclaudeplugins.com/nudisco-ai/nudisco-ai-der) identifies the standalone plugin as `nudisco-ai-der`, credits the GitHub account `nudisco-ai`, and includes “nudisco ai der” in the description. Its [methodology](https://awesomeclaudeplugins.com/about) describes daily automated discovery from public GitHub data. The page reviewed showed no version.

These observations predate the 0.7.0 and 0.7.1 updates. A directory can still display a prior copy of a file. For the exact text, follow the commit link for the version you need. The listing establishes discovery only. Client compatibility and usage require separate evidence.

## Automatic collection reviewed December 13, 2026

| Source | Documented method | Implication for der |
| --- | --- | --- |
| [SkillOx](https://skillox.io/docs/sources) | Searches GitHub for `SKILL.md` across six file-size ranges. Each search has a result cap. | The nine existing skills already use that filename. Coverage is uncertain. |
| [SkillsLLM](https://skillsllm.com/about) | Describes a daily GitHub search for skill files and topics, with a minimum of 100 repository stars. | Adding another file format would not address that threshold. |
| [ecosyste.ms Timeline](https://docs.ecosyste.ms/docs/services/indexes/timeline/) | Imports public GitHub events hourly from GH Archive. | Event records alone cannot establish a reusable skill listing or publisher credit. |

A web search for the exact repository slug on the first two domains found no matching page. The Timeline entry describes a collection method only. This review made no submissions. The existing files already give the two skill catalogues a discovery route.

## Further discovery routes

[Citation File Format](https://citation-file-format.github.io/) and [CodeMeta](https://codemeta.github.io/) help readers and software archives identify a real software project. [Software Heritage](https://docs.softwareheritage.org/) is a potential preservation route; no deposit, archive record or DOI is asserted. The Python metadata describes the existing collection's offline tools; no package registry registration is claimed. The proposed [well-known skill format](https://github.com/cloudflare/agent-skills-discovery-rfc) is supported only as local staging. Do not submit or ping these services.

## Retained catalogue research

These notes summarize the November 27, 2026 review of catalogue methods. The December 13 observations above are separate from these earlier findings.

| Catalogue or route | What the earlier review established | Limits |
| --- | --- | --- |
| Agent Plugins Marketplace | Public documentation and source describe repository searches, Git-tree inspection and merging of manifest variants. | Search budgets and optional code-search access constrain coverage. |
| OpenAPI Catalog | The operator describes finding public OpenAPI files through GitHub search and validating them. | Der documents four reads. Acceptance by this catalogue remains unverified. |
| markdownregistry | Published methods recognize several agent/project Markdown formats and `.mdc` files. | The reviewed September method had star floors, capped results and per-repository limits; later production settings were not established. |
| AutomationFlows | The operator describes n8n workflow discovery and duplicate filtering. | Its production miner implementation was not inspected. |
| Automation Hub | Public provider code describes a bounded repository crawl. | The reviewed provider had a ten-repository limit per run and no pagination; that does not establish coverage. |

References: [Agent Plugins Marketplace methods](https://github.com/IchenDEV/agent-plugin-mkt#how-automatic-discovery-works), [OpenAPI Catalog methodology](https://openapicatalog.com/about), [Markdown format research](markdown-discovery.md), and [n8n research](n8n-discovery.md).

Use accurate names, descriptions and source links wherever this material is described. Report observed behavior and useful corrections through ordinary project maintenance. Third-party popularity metrics and catalogue placement are not compatibility or security evidence.

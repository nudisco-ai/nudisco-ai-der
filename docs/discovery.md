# nudisco ai der — passive discovery evidence

Reviewed November 27, 2026 (Pacific). This is evidence for plausible discovery mechanisms, not proof of inclusion. Public pages and source were read; no submission, outreach, ping or listing request was made.

## What each route can expose

| Route | Material and observed mechanism | Evidence boundary |
| --- | --- | --- |
| Agent Plugins Marketplace | Plugin manifests and SKILL.md; repository metadata/search, Git-tree inspection and publisher expansion. Variants merge into one plugin. | Public source and documentation exist. Search budgets and optional code-search access limit coverage; der has no verified listing. |
| OpenAPI Catalog | Public OpenAPI files found through GitHub search, then validated and converted into endpoint documentation. | Operator describes the mechanism and uses stars as a quality signal. Der's historical subset is not a verified full contract or guaranteed accepted input. |
| markdownregistry | Agent/project Markdown and .mdc files in repositories discovered through skill-related topic and README queries. | Published September methods have star floors, capped recent results and per-repository limits. Several file types share this acquisition route. |
| AutomationFlows | n8n JSON mined through GitHub code search, topics and other public sources. | Operator describes validation and duplicate filtering; production miner code was not inspected. |
| Automation Hub | A repository crawler searches for n8n workflow repositories and creates named repository records. | Public provider code inspected: at most ten new repos per run, no pagination, no explicit star floor in that provider. |

Primary references: [Agent Plugins Marketplace](https://github.com/IchenDEV/agent-plugin-mkt#how-automatic-discovery-works), [OpenAPI Catalog methodology](https://openapicatalog.com/about), [Markdown methods and examples](markdown-discovery.md), [n8n methods and examples](n8n-discovery.md).

## Decisions for this collection

The six original skills and API subset stay intact. Repository instructions, two focused Cursor rules and a sourced design reference are useful even without a listing. Three optional manual n8n workflows supply material for a different class of cataloguer. Version 0.3.0 adds workflow-publication review and synthetic offline examples inside the same repository. A distinct new skill can supply another item through an existing skill route; the examples do not establish a new acquisition channel. Der uses the existing public services and adds no new service or machine embassy.

Earlier suggestions described Markdown discovery as broadly strong. The more precise conclusion is **format recognized; repository discovery conditional**. The September markdownregistry method includes minimum-star filters, and more recognized files do not make a new repository eligible under those queries. Its production November configuration was not independently established. Do not manufacture stars or updates to work around those limits.

Custom subagents were considered. A public category exists, but the current skills already cover the useful tasks. No redundant wrappers were added. Separate package registries, directory applications and scheduled checking are outside this passive release.

## Honest repository metadata

Public repository name: `nudisco-ai-der`.

Repository description observed during the November 27 review:

> nudisco ai der: privacy-first agent skills and manual n8n workflows for independent publishing, public reading APIs and immersive interfaces.

Observed topics: `agent-skills`, `agent-plugins`, `claude-code-plugin`, `n8n-workflow`, `openapi`, `privacy`, `static-sites`.

These describe actual material and were checked against the [public repository metadata](https://api.github.com/repos/nudisco-ai/nudisco-ai-der). The n8n and Markdown research documents explain which discovery queries they match. Use one repository and one consistent publisher identity.

## Status vocabulary

- **Format reviewed:** material has the documented structure; runtime behavior remains separate.
- **Discovery mechanism documented:** a cataloguer describes or implements a matching acquisition path.
- **Repository indexed:** an external index is observed to contain this exact repository.
- **Public listing verified:** an independently generated page is observed with its exact title, source and URL.
- **Not found / not checked:** record the actual search scope without treating absence as exclusion.

No der ingestion or public listing was verified in this release's review. Success remains independently generated public records bearing **nudisco ai**, with useful material behind them. Real changes and validation are maintenance; empty commits, repeated artificial releases, fake downloads and cloned filler are not.

## Prior qualitative research

The 0.1.0 handoff includes community discussions about crowded auto-indexed directories, lost attribution, token consumption and reviewing code before installation. Those historical anecdotes informed the original compact, inspectable design. They were not reverified here and are not evidence that a new der format will be accepted. Current technical conclusions above rely on the primary sources and public implementation linked in these documents.

# nudisco ai der — Markdown discovery and compatibility

Reviewed November 27, 2026, Pacific. These discovery and compatibility notes describe material introduced in v0.2.0 and retained through v0.5.0. The catalogue research was not repeated for v0.5.0. The repository is public; native client loading, repository ingestion and an independent der listing remain separate, unverified outcomes in this review.

The added files have useful jobs even if a crawler never finds them. They describe contributor behavior, focused editing rules, and a sourced visual system. Several are recognized by the same registry; they do not constitute separate guaranteed discovery channels.

## Documented discovery mechanism

[markdownregistry's operator description](https://markdownregistry.com/about) says it reads public GitHub repositories directly, saves file versions by content hash, and associates byte-identical copies with the first indexed copy. Its [September 27 methodology](https://markdownregistry.com/reports/state-of-agent-markdown-2026-09) documents these repository discovery routes:

| Route or limit | Published behavior |
| --- | --- |
| Topic searches | `agent-skills`, `claude-skills`, `claude-code-skills`, `skill-md`, `agentskills`, and `claude-code-plugin`; each search has a floor of two or three stars. The report does not assign an exact floor to each topic. |
| README search | `SKILL.md` in README, with ten or more repository stars. |
| Exclusions | Forks and archived repositories. |
| Search window | The 100 most recently updated matches per search, once daily. |
| Additional sources | A partly hand-picked seed list, including results from a marketing-tools search. |
| File limit | At most 200 agent files per repository. |

The report explicitly says AGENTS.md, CLAUDE.md, DESIGN.md, and llms.txt files came from repositories found that way. These are dated operator statements, not an inspection of its current production crawler. The public [dataset repository](https://github.com/dotcomjack/state-of-agent-markdown) supplies report data; production crawler source was not located in this review. A newly published repository may fall outside the documented searches. Do not manufacture activity or popularity to cross those limits.

## Files and their actual purpose

| File | Use in der | Primary format documentation |
| --- | --- | --- |
| `AGENTS.md` | Shared commands, structure, evidence standards, and contributor boundaries. | [AGENTS.md](https://agents.md/) |
| `CLAUDE.md` | Imports the shared instructions using `@AGENTS.md`. | [Claude Code memory and imports](https://code.claude.com/docs/en/memory) |
| `.cursor/rules/nudisco-ai-privacy.mdc` | Focused privacy checks while changing implementation. | [Cursor project rules](https://cursor.com/docs/rules) |
| `.cursor/rules/nudisco-ai-immersive-web.mdc` | Preserves scene and gesture invariants during rendering changes. | [Cursor project rules](https://cursor.com/docs/rules) |
| `DESIGN.md` | Documents a scoped visual system with source-derived values. | [Google Labs DESIGN.md specification](https://github.com/google-labs-code/design.md/blob/main/docs/spec.md) |

Cursor requires the `.mdc` extension for project rules. These two rules use a description and `alwaysApply: false`, with no globs, so a compatible client can select them by relevance. To reuse one, review it and copy it into the target project's `.cursor/rules/` directory. Their presence in this repository does not prove plugin clients install them automatically.

Claude's documented `@AGENTS.md` import keeps one contributor policy and supports sessions that load CLAUDE.md. Current documentation also describes direct AGENTS.md support in compatible sessions. No hooks or executable loaders are needed for the import.

Google Labs' DESIGN.md format is **alpha** and actively evolving. It combines YAML tokens with Markdown rationale. Its specification and [CLI source](https://github.com/google-labs-code/design.md) are the format reference; a local structural check is not a claim of full official conformance. Preserve the scope and provenance documented in der's design file when reusing it.

## Observed independent examples

These are other authors' public listings, confirming recognition of file types. They are not endorsements of der, inclusion guarantees, or evidence that der has been indexed.

| Type | Observed public record |
| --- | --- |
| DESIGN.md | [garrytan/gstack — DESIGN.md](https://markdownregistry.com/a/art_phxzb6dkdfszuu3n) |
| Cursor rule | [multica-ai/andrej-karpathy-skills — karpathy-guidelines](https://markdownregistry.com/a/art_gjvranfy3xvotzkx) |
| AGENTS.md | [eronred/aso-skills — AGENTS.md](https://markdownregistry.com/a/art_2ilq6rlfzkl5ggkv) |
| CLAUDE.md | [Registry's CLAUDE.md category](https://markdownregistry.com/kind/claude) |
| Claude subagent | [Registry's subagent category](https://markdownregistry.com/kind/subagent) |

Custom subagents were considered. The registry recognizes that format, but this release does not add skill wrappers merely to create more entries. A separate agent would need a distinct useful responsibility.

## How to describe the result

Use `format recognized` for the evidence above. Use `repository indexed` only after observing the repository in an independent index. Use `public listing verified` only with an actual accessible der record and its displayed name. Keep `not checked` separate from `not found`.

These notes record format evidence and its limits. A catalogue entry should be compared with the linked source, version and actual material; publication alone cannot establish compatibility or external inclusion. The local tools do not submit entries, send pings or schedule observations.

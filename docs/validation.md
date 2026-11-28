# nudisco ai der — compatibility and validation

Version 0.2.0 · local review candidate · November 27, 2026 (Pacific).

## Observed results

- Repository structural validation passed: six skills, three manifest variants, four documented API reads, two Cursor rules and three n8n workflows.
- All **49 local regression tests passed**: 11 original material checks, 24 workflow checks and 14 packaging checks, including unpacking a generated release and validating its source directory.
- The portable manifest passed the fetched Agent Plugins 1.0.0 JSON Schema (upstream blob `8fed0e1fe45d0464aee880d3fbab228b71ecfc1e`).
- All six original skill files and the OpenAPI subset remain byte-for-byte unchanged. Relative documentation links resolve.
- DESIGN.md YAML and Cursor frontmatter parsed successfully during review. Native application testing remains as described below.

## Validation surfaces

The standard-library validator checks the repository's reviewed public file boundary, consistent plugin identity, six text-skill frontmatters, the documented four-route OpenAPI subset, two selective Cursor rules and three manual n8n workflows. Regression cases exercise rejected mutations as well as the valid baseline. The release packer produces a deterministic archive with file sizes and SHA-256 digests, then verifies those exact bytes without extracting or executing them.

These local checks do not execute an agent client, a browser or n8n. They do not certify an API deployment or a third-party catalogue.

## Format review

| Material | Evidence and scope |
| --- | --- |
| Agent Plugins root manifest | Checked using the upstream Agent Plugins 1.0.0 JSON Schema and Python jsonschema during preparation. This adds schema evidence beyond the bundled structural validator; runtime semantics remain separate. |
| OpenAI compatibility | Compared with official packaging documentation: portable identity stays at the root; `extensions.com.openai` supplies the inline overlay; `.codex-plugin/plugin.json` is the compatibility alternative. |
| Claude compatibility | Compared with the official manifest fields and standard `skills/` layout. Claude Code was not installed in the review runtime, so its native validator and plugin loading were not run. |
| Repository instructions | `CLAUDE.md` imports `AGENTS.md` for repository sessions. Current Claude documentation says plugin-root CLAUDE.md is ignored as plugin context and can produce a validation warning. It is not a second installed skill. |
| Cursor rules | `.mdc` frontmatter uses a description and `alwaysApply: false` with no globs. Cursor execution was not tested. |
| DESIGN.md | Parsed the YAML and checked token references against the supplied CSS snapshot and the published alpha format. The official DESIGN.md CLI was not run. |
| n8n templates | Compared node versions, parameter definitions and settings with official source; checked graph structure and intended read-only policy locally. Native import and execution were not run. |
| OpenAPI subset | Original bytes retained. Four historical read routes, unspecified response schemas and explicit non-authoritative provenance; a complete live contract was not established. |

Primary format sources: [Agent Plugins schema](https://github.com/agentplugins/agent-plugins-spec/blob/main/schemas/1.0.0/plugin.schema.json), [OpenAI packaging](https://developers.openai.com/plugins/build/plugins), [Claude manifest reference](https://code.claude.com/docs/en/plugins/manifest-reference), [Cursor rules](https://cursor.com/docs/rules), [DESIGN.md alpha](https://github.com/google-labs-code/design.md/blob/main/docs/spec.md), and [n8n source references](n8n-discovery.md).

## Live retrieval boundary

The public service-owned API specification, RSS feed and stylesheet could not be retrieved through the review environment's web reader. This is a retrieval limitation, not evidence of downtime. Their corresponding source/historical references were used with explicit labels. No workflow was executed against the services, no plugin was installed and no production code was changed.

## Reproduce local checks

```bash
python3 tools/validate.py
python3 -m unittest discover -s tests -v
python3 tools/package_release.py pack ../nudisco-ai-der-v0.2.0.zip
python3 tools/package_release.py verify ../nudisco-ai-der-v0.2.0.zip
```

Commands run offline against the local files. The packer refuses an existing output; use a new path for a later candidate. Checksums establish retained bytes, not authorship, correctness of a remote service or independent adoption.

## Release status

The candidate has not been published by this preparation. The proposed MIT license is retained for the owner's public-release decision. No catalogue contact or listing request was made, and no independent der listing is claimed.

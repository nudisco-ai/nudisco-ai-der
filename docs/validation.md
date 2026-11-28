# nudisco ai der — compatibility and validation

Version 0.3.0 · November 27, 2026 (Pacific).

## Observed results

- Repository structural validation passed: seven skills, three manifest variants, four documented API reads, two Cursor rules and three supported n8n workflows.
- All **49 regression tests passed**: 11 material checks, 24 workflow checks and 14 packaging checks, including unpacking a generated release and validating its source directory.
- The release boundary explicitly includes **46 public files**. Generated inventories and checksums remain outside the source directory.
- The six original skills, historical OpenAPI subset, three supported workflows, two Cursor rules and scoped DESIGN.md remain byte-for-byte unchanged from the published 0.2.0 naming revision.
- Relative documentation links resolve. The new skill's frontmatter parses using the repository's deliberately limited parser. The updated portable manifest passes the retained upstream Agent Plugins 1.0.0 schema.
- All three new inspection fixtures parse with duplicate-key rejection, have unique node identities and resolved graph references, remain inactive, and use fictional `.invalid` destinations. They were not imported or executed.
- A separate review using only the new skill and raw fixtures identified the disclosure/retention cases and unknown-node behavior, without access to the expected-findings document. No expressions were evaluated or destinations contacted. This is a qualitative skill exercise, not a guarantee about every future export.

## What the standard checks establish

The standard-library validator checks the reviewed public-file boundary, consistent plugin identity, text-skill frontmatter, the four-route historical API subset, two selective Cursor rules and three exact supported n8n graphs. Regression cases exercise rejected mutations as well as the valid baseline.

The packer produces a deterministic source archive with sizes and SHA-256 digests, then verifies those exact bytes without extracting or executing them. Its explicit inventory now includes the separately used examples. It does not interpret example HTML or treat synthetic workflow fixtures as supported templates.

These checks do not execute an agent client, browser or n8n. They do not certify an API deployment or a third-party catalogue. Packaging does not publish or install anything.

## Rendering example: model checks and remaining browser work

The inline JavaScript passed Node syntax checking. HTML tag balance, unique element IDs and script references were checked. A controlled execution with an in-memory DOM stub checked the actual script's deterministic transitions:

| Case | Observed model result |
| --- | --- |
| Initial state | Paused, with two intentional initial-scene objects |
| Whole-object rule | Zero recorded overlapping new admissions across seven states |
| Deliberately inadequate center-only rule | One overlapping first admission |
| Edge candidate | Queued at step 1; admitted at step 2 with the whole-object rule |
| Simulated late response | Queued against the current camera at step 4; admitted at step 5 |
| Return visit | Existing identity retained; no duplicate admission |
| Finite scene | At most four retained objects and two queued objects |
| Hidden-document handler | Stops playback and clears its timer in the stub |
| Dialog-close handler | Calls focus restoration in the stub |

**Native browser rendering was not completed.** The local Chromium wrapper's executable was unavailable, and the separate browser environment rejected local-file navigation under its URL policy. Model checks are not screenshots, native focus observations, browser network captures or responsive-layout checks. Actual browser focus, keyboard interaction, reduced-motion presentation, network/storage observations and mobile layout remain unverified here.

The page's local source and restrictive content policy were reviewed. It contains no external assets, network calls, storage APIs, service worker or telemetry. This is a source-level observation. The finite example does not establish performance, zoom, multitouch, every animation frame or general accessibility conformance.

To inspect it yourself, open [the local demonstration](../examples/immersive-rendering/index.html), try both rules, step through the delayed arrival, reset, and open/close the sample note with both its button and Escape. Check that focus returns, playback starts only when requested, and hiding the tab stops it. The [walkthrough](../examples/immersive-rendering/README.md) explains the expected states and limitations.

## Format and native compatibility

| Material | Evidence and scope |
| --- | --- |
| Agent Plugins root manifest | The updated 0.3.0 manifest passed the retained upstream Agent Plugins 1.0.0 JSON Schema, blob `8fed0e1fe45d0464aee880d3fbab228b71ecfc1e`. Runtime semantics remain separate. |
| OpenAI compatibility | Packaging was compared with official documentation during baseline preparation. The installed CLI inspected for this update was `codex-cli 0.172.0-alpha.2`; its help exposes marketplace-based operations, not a local plugin-validation command. Help inspection did not install or load der. |
| Claude compatibility | Baseline manifest fields and standard skills layout were compared with official documentation. Claude Code is unavailable in this review runtime; its native validator and plugin loading were not run. |
| Repository instructions | CLAUDE.md imports AGENTS.md for repository sessions. Current Claude documentation says plugin-root CLAUDE.md is ignored as plugin context and can produce a validation warning. It is not another installed skill. |
| Cursor rules | The unchanged rules have descriptions and `alwaysApply: false`, without globs. Native Cursor execution was not tested. |
| DESIGN.md | Baseline YAML parsing and token/source comparisons were retained. The official alpha-format CLI was not run. |
| n8n templates | Baseline node definitions and settings were compared with official source. Current local checks pass. n8n is unavailable here; native import and execution remain untested. |
| Workflow-publication skill | Self-contained text and a separate source-review exercise against three fictional fixtures. It is not a general executable workflow validator. |
| OpenAPI subset | Original bytes retained: four historical read routes, unspecified response schemas and explicit non-authoritative provenance. A complete live contract remains unverified. |

Primary references: [Agent Plugins schema](https://github.com/agentplugins/agent-plugins-spec/blob/main/schemas/1.0.0/plugin.schema.json), [Agent Skills specification](https://agentskills.io/specification), [OpenAI packaging](https://developers.openai.com/plugins/build/plugins), [Claude manifest reference](https://code.claude.com/docs/en/plugins/manifest-reference), [Cursor rules](https://cursor.com/docs/rules), [DESIGN.md alpha](https://github.com/google-labs-code/design.md/blob/main/docs/spec.md), and [n8n source evidence](n8n-discovery.md).

## Live retrieval boundary

The current attempt to retrieve the public service-owned API specification could not be completed by the review environment. Earlier RSS and stylesheet retrieval attempts had the same evidence limitation. This does not establish downtime. No workflow was executed against the services. The proposed extra record-lookup workflow remains deferred until its authoritative contract can be verified.

## Reproduce the local checks

Use Python 3.10 or newer; the repository's validation tools need only the standard library:

```bash
python3 tools/validate.py
python3 -m unittest discover -s tests -v
python3 tools/package_release.py pack ../nudisco-ai-der-v0.3.0.zip
python3 tools/package_release.py verify ../nudisco-ai-der-v0.3.0.zip
```

The packer refuses an existing output. The [release walkthrough](../examples/public-release/README.md) also demonstrates a fictional extra file being rejected in a disposable copy. Checksums establish retained bytes, not authorship, remote behavior or independent adoption.

## Publication and rights

The repository is public and includes the MIT license for new der material. A generated source package records that packaging itself does not publish; a GitHub commit and an independent catalogue record remain separate events. No catalogue contact or listing request was made, and no independent der listing is claimed by this validation record.

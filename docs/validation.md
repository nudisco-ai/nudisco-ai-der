# nudisco ai der — compatibility and validation

Version 0.4.0 with a decorative example revision · November 27, 2026 (Pacific).

## Observed results

- Repository structural validation passed: seven skills, three manifest variants, four documented API reads, two Cursor rules and three supported n8n workflows.
- All **73 regression tests passed**, with no skips in this review environment: 11 material checks, 24 workflow checks, 14 packaging checks, 17 site-inspector checks and seven rendering model checks. Packaging cases include unpacking a generated release and validating its source directory.
- The release boundary explicitly includes **53 public files**. Generated inventories and checksums remain outside the source directory.
- All seven skills, the historical OpenAPI subset, three supported workflows, two Cursor rules, scoped DESIGN.md, manifests, tools and tests remain byte-for-byte unchanged from public commit `b9c3133`. The two HTML examples have presentation changes detailed below.
- Relative documentation links resolve. Skill frontmatter parses using the repository's deliberately limited parser. The updated portable manifest passes the retained upstream Agent Plugins 1.0.0 schema.
- The workflow-publication fixtures retain the 0.3.0 checks: duplicate-key rejection, unique node identities, resolved graph references, inactive status and fictional `.invalid` destinations. They were not imported or executed.
- The 0.3.0 qualitative exercise using only the workflow-publication skill and raw fixtures is retained as prior evidence. It identified disclosure/retention cases and unknown-node behavior without evaluating expressions or contacting destinations; it was not repeated for this update and is not a guarantee about future exports.
- The working baseline matches the complete Git tree of public commit `b9c3133`. Its [GitHub Actions run](https://github.com/nudisco-ai/nudisco-ai-der/actions/runs/46115600979) completed successfully. The decorative revision was validated locally; no remote run for that revision is recorded here.

## Decorative revision checks

Both examples use local CSS for their new palettes, quiet gradients and shared four-point star. The rendering example also changes SVG fill/stroke paint and its browser color-scheme hint. The publishing starter's complete source outside its style block is byte-for-byte unchanged, including its writing, navigation and source comment. A parsed comparison of the rendering page found unchanged structure, IDs, labels, coordinates, dimensions, stroke widths and non-paint attributes apart from the color-scheme hint. Its JavaScript is byte-for-byte unchanged.

The existing 73 tests passed again with no skips. Both examples completed the local inspector with no recognized patterns. The collection versions, three plugin manifests, supported workflows and explicit 53-file inventory remain unchanged. No external resources, dependencies, controls, storage or motion were added.

Color calculations used the declared source values, including queued-object alpha fills, viewport overlays, grid dots and sampled gradient mixtures. Representative conservative minima were:

| Reviewed color pairs | Lowest checked ratio |
| --- | ---: |
| Starter normal text | 5.47:1 |
| Starter focus indicators | 5.41:1 |
| Rendering normal text | 5.84:1 |
| Rendering meaningful strokes and control boundaries | 3.35:1 |
| Rendering print text palette | 5.52:1 |
| Rendering print meaningful strokes | 3.56:1 |

These selected pairs exceed the W3C guidance of 4.5:1 for ordinary text and 3:1 for meaningful non-text boundaries. See [text contrast](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) and [non-text contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html). Decorative separators and inactive controls are not represented as text or active-control checks.

Print CSS explicitly restores light surfaces and dark text. These are source, color and model checks; native browser appearance, mobile layout, keyboard interaction, assistive technology and printed output remain unverified. The source comparison does not establish identical rendered pixels after a decorative change.

## What the standard checks establish

The standard-library validator checks the reviewed public-file boundary, consistent plugin identity, text-skill frontmatter, the four-route historical API subset, two selective Cursor rules and three exact supported n8n graphs. Regression cases exercise rejected mutations as well as the valid baseline.

The packer produces a deterministic source archive with sizes and SHA-256 digests, then verifies those exact bytes without extracting or executing them. Its explicit inventory now includes the separately used examples. It does not interpret example HTML or treat synthetic workflow fixtures as supported templates.

The rendering regression module additionally runs the checked-in demo JavaScript using Node and small DOM/timer doubles. It explicitly skips its seven cases when Node is absent. Python validation, inspection and packaging require no Node or third-party Python packages. This review used Python 3.12.14 and Node v24.22.3.

These checks do not execute an agent client, native browser or n8n. They do not certify an API deployment or a third-party catalogue. Packaging does not publish or install anything.

## Local inspector and publishing starter

The 17 inspector regression cases exercise potential resource/storage/code findings, value omission, duplicate HTML attributes, unchanged source bytes, status codes, deterministic ordering, read/report limits, invalid encodings, empty scope, and symlink/FIFO boundaries. Operating-system-dependent cases may skip elsewhere; none skipped in this run. Independent review reproduced the duplicate-attribute and symlink-component edge cases after their fixes.

The inspector returned `no-patterns-found` and `complete: true` for both supplied HTML examples after the decorative revision: one 9,459-byte starter file and one 25,752-byte rendering file. The directories' Markdown files are outside its declared inspection scope. These results establish only the selected-source checks documented in [the inspector guide](site-inspector.md).

The new starter's source was checked for unique IDs, resolving local fragment links, semantic landmarks, visible focus and print rules, and absence of scripts, forms or external resource references. Its words and layout are original synthetic material. Native rendering, print preview, keyboard interaction and assistive-technology behavior remain unverified. Source structure and color choices do not establish accessibility conformance.

## Rendering example: model checks and remaining browser work

The unchanged inline JavaScript retains the 0.3.0 syntax and source-structure checks. Seven repeatable tests now execute that actual script in Node using in-memory DOM/timer doubles. The harness reads the script directly from the example and checks these deterministic transitions:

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
| Snapshot copies | Mutating returned arrays or rectangles leaves the live model unchanged |

**Native browser rendering remains unverified.** During 0.3.0 review, the local Chromium wrapper's executable was unavailable and the separate browser environment rejected local-file navigation under its URL policy. No native browser check was added for 0.4.0 or this decorative revision. Model checks are not screenshots, native focus observations, browser network captures or responsive-layout checks. Actual browser focus, keyboard interaction, reduced-motion presentation, network/storage observations and mobile layout remain unverified here.

The page's local source and restrictive content policy were reviewed. It contains no external assets, network calls, storage APIs, service worker or telemetry. This is a source-level observation. The finite example does not establish performance, zoom, multitouch, every animation frame or general accessibility conformance.

To inspect it yourself, open [the local demonstration](../examples/immersive-rendering/index.html), try both rules, step through the delayed arrival, reset, and open/close the sample note with both its button and Escape. Check that focus returns, playback starts only when requested, and hiding the tab stops it. The [walkthrough](../examples/immersive-rendering/README.md) explains the expected states and limitations.

## Format and native compatibility

| Material | Evidence and scope |
| --- | --- |
| Agent Plugins root manifest | The updated 0.4.0 manifest passed the retained upstream Agent Plugins 1.0.0 JSON Schema, blob `8fed0e1fe45d0464aee880d3fbab228b71ecfc1e`. Runtime semantics remain separate. |
| OpenAI compatibility | Packaging was compared with official documentation during baseline preparation. The CLI help inspected during 0.3.0 preparation was `codex-cli 0.172.0-alpha.2`; it exposed marketplace-based operations, not a local plugin-validation command. Help inspection did not install or load der. This check was not repeated for 0.4.0. |
| Claude compatibility | Baseline manifest fields and standard skills layout were compared with official documentation. Claude Code is unavailable in this review runtime; its native validator and plugin loading were not run. |
| Repository instructions | CLAUDE.md imports AGENTS.md for repository sessions. The Claude documentation reviewed during baseline preparation said plugin-root CLAUDE.md is ignored as plugin context and can produce a validation warning. It is not another installed skill. |
| Cursor rules | The unchanged rules have descriptions and `alwaysApply: false`, without globs. Native Cursor execution was not tested. |
| DESIGN.md | Baseline YAML parsing and token/source comparisons were retained. The official alpha-format CLI was not run. |
| n8n templates | Baseline node definitions and settings were compared with official source. Current local checks pass. n8n is unavailable here; native import and execution remain untested. |
| Workflow-publication skill | Self-contained text and a separate source-review exercise against three fictional fixtures. It is not a general executable workflow validator. |
| OpenAPI subset | Original bytes retained: four historical read routes, unspecified response schemas and explicit non-authoritative provenance. A complete live contract remains unverified. |

Primary references: [Agent Plugins schema](https://github.com/agentplugins/agent-plugins-spec/blob/main/schemas/1.0.0/plugin.schema.json), [Agent Skills specification](https://agentskills.io/specification), [OpenAI packaging](https://developers.openai.com/plugins/build/plugins), [Claude manifest reference](https://code.claude.com/docs/en/plugins/manifest-reference), [Cursor rules](https://cursor.com/docs/rules), [DESIGN.md alpha](https://github.com/google-labs-code/design.md/blob/main/docs/spec.md), and [n8n source evidence](n8n-discovery.md).

## Live retrieval boundary

During 0.3.0 preparation, retrieval of the public service-owned API specification could not be completed by the review environment. Earlier RSS and stylesheet retrieval attempts had the same evidence limitation. Those requests were not repeated for 0.4.0. This does not establish downtime. No workflow was executed against the services. The proposed extra record-lookup workflow remains deferred until its authoritative contract can be verified.

## Reproduce the local checks

Use Python 3.10 or newer; the Python tools need only the standard library. Install no npm packages. An available Node executable enables the seven script-model tests; absent Node is reported as explicit skips:

```bash
python3 tools/validate.py
python3 -m unittest discover -s tests -v
python3 tools/inspect_site.py examples/offline-starter
python3 tools/package_release.py pack ../nudisco-ai-der-v0.4.0.zip
python3 tools/package_release.py verify ../nudisco-ai-der-v0.4.0.zip
```

The packer refuses an existing output. The [release walkthrough](../examples/public-release/README.md) also demonstrates a fictional extra file being rejected in a disposable copy. Checksums establish retained bytes, not authorship, remote behavior or independent adoption.

## Publication and rights

The repository is public and includes the MIT license for new der material. A generated source package records that packaging itself does not publish; a GitHub commit and an independent catalogue record remain separate events. No catalogue contact or listing request was made, and no independent der listing is claimed by this validation record.

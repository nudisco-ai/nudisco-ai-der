# nudisco ai der — compatibility and validation

Version 0.6.0 · December 3, 2026 (Pacific) · local candidate.

## Current review

The current source contains nine unchanged skill files, three plugin manifests, four REST read operations, two Cursor rules, four inactive n8n templates and an explicit 80-file public inventory. The enclosing collection is 0.6.0; immersive rendering remains 0.2.0 and the other eight skills remain 0.1.0. The old source inspector is byte-preserved at `nudisco_ai_der/inspect_site.py`; its original command remains a compatibility entry point. The optional Python package has no runtime dependencies. The skill index is staged locally from validated source, with exact raw-byte SHA-256 digests. The source packer records a deterministic local preparation date, not a publication date.

Local review on Python 3.13.5 and Node 22.16.0: all 126 regression cases passed, with no skips. A disposable copy built a Python wheel with setuptools 82.0.1 using `--no-index --no-build-isolation --no-deps`; it installed into a separate virtual environment without dependencies, and both installed commands successfully inspected the offline starter. The wheel contained the two implementation modules, package initializer, distribution metadata and MIT license, not the private handoffs, skills or maintainer utilities. Six synthetic success objects produced by the supplied service model were checked against the Draft 2020-12 response schemas in this review environment. These external schema checks used the available jsonschema library; the repository's offline regression suite still needs only the standard library and Node for interactive examples. Nine staged skill artifacts verified byte-for-byte. The original 67 baseline blobs were compared against the supplied source archive; all skills, HTML examples, Cursor rules, design, license, exact signature and relocated inspector implementation were preserved.

The service-model response shapes in `openapi.json` are derived from the supplied `service.mjs` and `live-corpus.mjs` files, whose hashes are recorded in provenance. The HTTP adapter and authoritative live OpenAPI document could not be retrieved or reviewed; error transport and actual deployed behavior remain unverified. No native n8n execution, agent-client loading, browser/device review, public skill endpoint, package-registry publication or archive deposit is claimed. On December 3, 2026, the independent [Agent Plugins Directory entry](https://agent-plugins.directory/nudisco-ai/nudisco-ai-der) was verified for 0.5.0, not for 0.6.0.

The following 0.5.0 results are retained historical evidence, not new claims about native behavior of 0.6.0.

## 0.5.0 baseline results

The local release checks pass with **nine text skills, three manifest variants, four documented API reads, two Cursor rules and three supported n8n workflows**. The explicit public inventory contains **67 files**. The enclosing collection is 0.5.0; immersive rendering is 0.2.0, and the other eight skills are 0.1.0.

The complete regression suite passes **98 tests with no skips** in this review environment:

| Test group | Passing cases | Scope |
| --- | ---: | --- |
| Material validation | 11 | Public structure, metadata and rejected mutations |
| Supported workflows | 24 | Exact supported graphs and publication constraints |
| Packaging | 14 | Deterministic archives, byte verification and rejected inputs |
| Site inspector | 17 | Source-pattern reporting, limits and filesystem boundaries |
| Existing rendering example | 7 | Actual inline script with DOM/timer doubles |
| Interactive history | 7 | Actual inline script with DOM/observer doubles |
| Listening clock | 8 | Actual inline script with DOM doubles |
| Spatial text | 10 | Eight inline-model cases and two page-adapter cases with DOM/event doubles |

The baseline source was compared with the complete public Git tree of commit [`2419e8e`](https://github.com/nudisco-ai/nudisco-ai-der/commit/2419e8e15dbd39eeb493f2311d28bde618820f08); all 53 baseline files matched. This update adds 14 public files and changes the reviewed integration files. The original two HTML examples, six unchanged skills, API subset, supported workflows, Cursor rules and design reference retain their baseline bytes.

Relative documentation links resolve. Skill frontmatter passes the repository's deliberately limited parser. The updated portable manifest passes the retained upstream Agent Plugins 1.0.0 JSON Schema. The current Agent Skills specification was consulted for the new skills' names, descriptions and optional metadata. These checks establish format and source consistency; native client loading remains separate.

A separate reader used only the three new or expanded skill texts to work through synthetic history, playback and spatial-interface scenarios. The playback trace correctly distinguished 16 credited media seconds from 19 seconds of active playback at 1×. This qualitative exercise prompted clearer visibility/exhaustion rules, selection-range pinning, immutable asynchronous epochs, final-geometry admission and population bounds. It was a text-guidance check, not a native client test or a guarantee of future agent behavior.

## What the new examples demonstrate

Each example is a self-contained HTML file with original synthetic content, inline code and no required build step. Opening a file deliberately runs its script. Installing the text-skill plugin does not open an example or execute its tests.

### Interactive history

The seven cases exercise cumulative removal without changing older renditions, Continue from an old stage extending the latest stage, independent search/filter/order state, exclusion of removed records, expansion restoration, measured-height placeholders, focus and selection pinning and later release. They also exercise the unsupported-observer fallback, hidden-document scheduling, printing the first rendition, reset, detached snapshots and absence of append-triggered focus, hash or scroll requests.

The exhaustion case appends 90 further blank continuations without adding feed state or observers. Historical section shells and their Continue controls still grow with clicks. Finite browser memory and document-height limits remain real; this example does not claim an infinite resource budget. Responsive remounting can change natural height.

See [continue.](../examples/interactive-history/README.md) for the sequence rule, stage-state contract and user walkthrough.

### Listening clock

The eight cases exercise pause, seek gaps, overlapping played intervals, replay within one load, fresh-load accounting, independent story progress, expected-episode completion, seek-to-end failure, target integration across a change, excluded interlude airtime, overdue-special dispatch, input bounds, reset, detached snapshots and finite session/load limits.

The policy counts each distinct media interval once per load. A fresh load starts a new epoch and may earn credit again. A story advances only after complete unique coverage and natural completion of its expected episode. One due interlude waits for a natural or Next boundary; its next deadline is anchored to actual dispatch. Logs, loads, session duration and airtime debt have explicit limits.

This is a synchronous, silent, fixed-1× simulator. It does not instantiate a media element, play recordings, reproduce asynchronous browser events or measure audible attention. The broader text skill describes epoch guards and real-player integration, which require separate browser and device tests. See [Time in the telling](../examples/listening-clock/README.md).

### Spatial text

Eight cases execute the actual finite scene model through its explicit CommonJS test adapter. They exercise displaced-coordinate rediscovery, whole-object late admission, overview return against the current camera, anchored zoom, culling and held-card retention, collision/motion bounds, convergence to rest, pinned and global-bound contacts, reading pause, reduced motion, hidden state, finite retention and detached snapshots.

Two additional cases execute the page adapter with DOM/event doubles. They exercise native-card versus grab pointer ownership, second-pointer cancellation, held styling, capture cleanup, stale throw velocity, camera restoration and the reader's focus request. The finite scene has nine initial notes, at most one late note and explicit geometry, substep, velocity, inertial-time and canvas budgets. A moved note retains its identity and current position when its element is unmounted.

The original admission demonstration remains unchanged. The new [Room to roam](../examples/spatial-text/README.md) extends its subject to selectable spatial text and deliberate movement. Approximate rectangle separation and finite retention do not establish continuous collision detection, every-frame visual continuity or unbounded-world performance.

## Source inspection

The local inspector returned `no-patterns-found` and `complete: true` for each new HTML example: one selected HTML file per directory, no skipped entries and no coverage issues. Markdown guides are outside that tool's declared source scope. Inspection was repeated after implementation review.

Manual source review also checked that the examples use synthetic content, local resources and in-memory state. This does not establish browser network behavior or constitute a privacy or accessibility certificate. The inspector recognizes selected patterns without executing source, resolving dependencies or requesting URLs; computed or obfuscated behavior can be missed. See [the inspector guide](site-inspector.md).

The 17 inspector regression cases retain checks for value omission, duplicate HTML attributes, unchanged source bytes, status codes, deterministic ordering, read/report limits, invalid encodings, empty scope and symlink/FIFO boundaries. Operating-system-dependent cases may skip elsewhere; none skipped in this run.

## Native checks still required

**Native browser rendering and device interaction remain unverified for this release.** The local Chromium wrapper did not have its required browser executable, and launching the native application produced no browser window. No screenshots, live media observations or browser network captures are claimed.

Model and DOM-double checks cannot establish actual layout, touch behavior, native text selection, focus retention, scroll anchoring, responsive remount heights, canvas output, printed output, screen-reader behavior or general accessibility conformance. The guides provide manual walkthroughs for these checks. Real playback integration additionally needs media-event ordering, source replacement, playback-rate and device-interruption testing.

The test harnesses read the checked-in example scripts rather than maintaining separate copies of their algorithms. All 32 JavaScript cases use an available Node executable; missing Node is reported as explicit skips. The Python tools require only the standard library. This review used Python 3.12.14 and Node v24.22.3, without installing npm packages.

## Formats and retained compatibility evidence

| Material | Evidence and scope |
| --- | --- |
| Agent Plugins root manifest | The 0.5.0 manifest passed the retained upstream Agent Plugins 1.0.0 schema. Runtime semantics remain separate. |
| Agent Skills | Nine standalone text workflows pass local metadata checks. Optional examples are not prerequisites for their use. |
| OpenAI compatibility | Official packaging comparisons and CLI-help inspection belong to the earlier baseline. No native plugin install or load was performed for 0.5.0. |
| Claude compatibility | Baseline manifest/layout comparisons are retained. Claude Code's native validator and plugin loading were not run here. |
| Repository instructions | CLAUDE.md imports AGENTS.md for repository sessions. Earlier Claude documentation distinguished this from installed plugin context. |
| Cursor rules | The unchanged rules have descriptions and `alwaysApply: false`, without globs. Native Cursor execution remains untested. |
| DESIGN.md | Baseline parsing and token/source comparisons are retained. The alpha-format CLI was not run. |
| n8n templates | Exact local graph checks pass. Native import and execution remain untested. The separate fictional review fixtures were inspected as data, not imported. |
| OpenAPI subset | Original bytes retain four historical read routes, unspecified response schemas and explicit non-authoritative provenance. A complete live contract remains unverified. |

The earlier [validation record at the published baseline](https://github.com/nudisco-ai/nudisco-ai-der/blob/2419e8e15dbd39eeb493f2311d28bde618820f08/docs/validation.md) retains the decorative revision's source/color checks, prior compatibility research and historical workflow-publication exercise. Those observations are not new native checks for 0.5.0.

Primary format references: [Agent Plugins schema](https://github.com/agentplugins/agent-plugins-spec/blob/main/schemas/1.0.0/plugin.schema.json), [Agent Skills specification](https://agentskills.io/specification), [OpenAI packaging](https://developers.openai.com/plugins/build/plugins), [Claude manifest reference](https://code.claude.com/docs/en/plugins/manifest-reference), [Cursor rules](https://cursor.com/docs/rules), [DESIGN.md alpha](https://github.com/google-labs-code/design.md/blob/main/docs/spec.md), and the retained [n8n source evidence](n8n-discovery.md).

## Live retrieval and discovery boundary

Earlier API-specification, RSS and stylesheet retrieval attempts could not be completed in the review environment. They were not repeated for 0.5.0 and do not establish service downtime. No workflow was executed against the services. The proposed extra record-lookup workflow remains deferred until its authoritative contract can be verified.

Catalogue research was not repeated for this release. No directory submission, outreach, artificial activity or scheduled discovery job was added. A checked source tree, a GitHub commit and an independent catalogue listing are separate events. This record makes no independent-listing claim.

## Reproduce the current checks

Use Python 3.10 or newer and run from the repository root. An available Node executable enables the 32 script-model and adapter cases; no npm installation is needed:

```bash
python3 tools/validate.py
python3 -m unittest discover -s tests -v
python3 tools/inspect_site.py examples/interactive-history
python3 tools/inspect_site.py examples/listening-clock
python3 tools/inspect_site.py examples/spatial-text
python3 tools/package_release.py pack ../nudisco-ai-der-v0.6.0.zip
python3 tools/package_release.py verify ../nudisco-ai-der-v0.6.0.zip
```

The current packer uses an explicit 80-file source inventory, refuses extra files and existing output archives, and writes sizes and SHA-256 digests outside the source directory. Verification checks those bytes without extracting or executing them. Regression cases also unpack a generated archive into a disposable directory and validate its source tree. The [release walkthrough](../examples/public-release/README.md) includes a rejected extra file.

Packaging does not publish or install anything. Checksums establish retained bytes, not authorship, remote behavior or independent adoption. The MIT license covers new der material; other nudisco ai writing, recordings, artwork and private production material remain outside this package.

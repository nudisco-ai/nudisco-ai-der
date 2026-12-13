# nudisco ai der — compatibility and validation

Version 0.7.1 · Reviewed December 13, 2026

## Current review

**157 tests passed with no skips** on both Python 3.12.16 and 3.13.5 with Node.js 24.24.0. The public source contains 84 files, including nine text skills, three plugin manifests, two Cursor rules and four manual n8n templates. The [two independent listings](discovery.md#read-discovery-status-accurately) were observed before this update. Neither confirms indexing of 0.7.1.

| Test group | Passing cases | Scope |
| --- | ---: | --- |
| Material validation | 22 | Identity, version references, documented workflows and rejected changes |
| Supported workflows | 26 | Exact graphs for RSS, search, record lookup and response headers |
| Packaging | 14 | Deterministic archives, byte verification and rejected inputs |
| Site inspector | 21 | Source patterns, line endings, limits and filesystem boundaries |
| Static site integrity | 18 | Root paths, line endings, local links, assets, fragments and inspection limits |
| URL comparison | 10 | Origin checks, exact differences, duplicate lines, output privacy and file limits |
| Playback coverage | 7 | Unique intervals, gaps, replays, precision and bounds |
| Skill discovery | 7 | Output paths, local staging, inventory and digest verification |
| Immersive rendering | 7 | Inline script with DOM and timer doubles |
| Interactive history | 7 | Inline script with DOM and observer doubles |
| Listening clock | 8 | Inline script with DOM doubles |
| Spatial text | 10 | Eight model cases and two page adapter cases with DOM and event doubles |

The package checks use the reviewed file list. The skill staging tool separately verified the bytes of all nine skills. Neither operation hosts or installs anything.

A separate offline check built a wheel from a disposable copy, installed it in an isolated Python environment and ran both site checkers on the five examples. Their JSON reports matched the source commands. The URL and playback examples in the [toolkit guide](developer-toolkit.md) also produced the documented results directly from source.

## Source checks

The [OpenAPI subset](../openapi.json) records the SHA-256 digests of the December 13 service model and freshness source. Eight synthetic responses from the model passed the Draft 2020-12 schemas using Python’s `jsonschema` library. The cases covered capabilities with and without a simulated freshness record, the resource directory, three searches and two record lookups, including a record with null text. This additional review used no live records. The regression suite itself has no dependency on `jsonschema`.

The [design reference](../DESIGN.md) follows the December 13 stylesheet. The ordinary page, posts and controls use `#181818`. The source review covered the scoped colors, typography and layout. Browser rendering and physical devices remain untested.

## What the interactive examples demonstrate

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

The original admission demonstration remains unchanged. The [Room to roam](../examples/spatial-text/README.md) example extends its subject to selectable spatial text and deliberate movement. Approximate rectangle separation and finite retention do not establish continuous collision detection, every-frame visual continuity or unbounded-world performance.

## Source inspection

The [site inspector](site-inspector.md) scanned all five HTML examples with no recognized patterns or skipped files. The [integrity checker](developer-toolkit.md) reported no missing local references or duplicate anchors. Both reported complete coverage within their documented scopes. Neither executes the examples or verifies browser behavior.

## Native checks still required

The 32 JavaScript tests run the checked-in example scripts with controlled browser doubles. Layout, touch, native text selection, focus retention, scroll anchoring, responsive heights, canvas output, printing and assistive technology require separate browser and device checks. Real playback also needs tests of event ordering, source replacement, playback rate and device interruptions.

## Formats and retained compatibility evidence

| Material | Evidence and scope |
| --- | --- |
| Agent Plugins root manifest | The three manifests agree on identity and version. The earlier upstream schema check is recorded below. |
| Agent Skills | Nine standalone text workflows pass local metadata checks. Optional examples are not prerequisites for their use. |
| OpenAI compatibility | The local manifest and skills path pass structural checks. Native installation and loading remain unverified. |
| Claude compatibility | Baseline manifest/layout comparisons are retained. Claude Code's native validator and plugin loading were not run here. |
| Repository instructions | CLAUDE.md imports AGENTS.md for repository sessions. Earlier Claude documentation distinguished this from installed plugin context. |
| Cursor rules | The unchanged rules have descriptions and `alwaysApply: false`, without globs. Native Cursor execution remains untested. |
| DESIGN.md | Source values were compared with the supplied stylesheet. The alpha-format CLI was not run. |
| n8n templates | Exact local graph checks pass. Native import and execution remain untested. The separate fictional review fixtures were inspected as data, not imported. |
| OpenAPI subset | Four GET operations have success schemas. The deployed HTTP adapter, error responses and live service specification remain unverified. |

## Earlier reviews

- [December 3 source review](https://github.com/nudisco-ai/nudisco-ai-der/blob/05bc6be2e5ceac5b1f370864cc94a1d85a643672/docs/validation.md#current-review) records the original wheel build, installation in an isolated environment and checks of both installed commands.
- [November 28 review](https://github.com/nudisco-ai/nudisco-ai-der/blob/5bfe781d5f49a2a82e21001f104dfc8779fd99c5/docs/validation.md#current-results) records the earlier manifest schema check and the history, listening and spatial example exercises.
- [Earlier presentation review](https://github.com/nudisco-ai/nudisco-ai-der/blob/2419e8e15dbd39eeb493f2311d28bde618820f08/docs/validation.md) records the original example palette and workflow review.

Primary format references: [Agent Plugins schema](https://github.com/agentplugins/agent-plugins-spec/blob/main/schemas/1.0.0/plugin.schema.json), [Agent Skills specification](https://agentskills.io/specification), [OpenAI packaging](https://developers.openai.com/plugins/build/plugins), [Claude manifest reference](https://code.claude.com/docs/en/plugins/manifest-reference), [Cursor rules](https://cursor.com/docs/rules), [DESIGN.md alpha](https://github.com/google-labs-code/design.md/blob/main/docs/spec.md), and the retained [n8n source evidence](n8n-discovery.md).

## Reproduce the current checks

Run from the repository root with Python 3.10 or newer. Node.js enables the 32 JavaScript cases without npm packages. Choose a new staging directory and a new archive filename.

```bash
python3 tools/validate.py
python3 -m unittest discover -s tests -v
python3 tools/inspect_site.py examples
python3 tools/check_site.py examples
python3 tools/skill_index.py stage ../nudisco-ai-der-skill-stage
python3 tools/skill_index.py verify ../nudisco-ai-der-skill-stage
python3 tools/package_release.py pack ../nudisco-ai-der-v0.7.1.zip
python3 tools/package_release.py verify ../nudisco-ai-der-v0.7.1.zip
```

The current packer uses an explicit 84-file source inventory, refuses extra files and existing output archives, and writes sizes and SHA-256 digests outside the source directory. Verification checks those bytes without extracting or executing them. For older archives, use the verifier from the corresponding source revision. Regression cases also unpack a generated archive into a disposable directory and validate its source tree. The [release walkthrough](../examples/public-release/README.md) includes a rejected extra file.

Packaging does not publish or install anything. Checksums establish retained bytes, not authorship, remote behavior or independent adoption. The MIT license covers new der material; other nudisco ai writing, recordings, artwork and private production material remain outside this package.

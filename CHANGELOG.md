# Changelog — nudisco ai der

## 0.7.1 — path checks and line numbers (2026-12-13, Pacific)

- Fixed a case where the integrity checker could scan the wrong directory or the skill staging tool could write to the wrong location. Both now reject a symlink or missing directory before `..` can hide it.
- Both site checkers now report the correct line numbers for files with CR, LF or CRLF line endings. Byte counts and limits still use the original file sizes.
- Added four regression tests covering the two fixes. The nine skills and four manual workflows are unchanged.

## 0.7.0 — URL comparison and playback coverage (2026-12-13, Pacific)

- Added two [offline commands](docs/developer-toolkit.md) for comparing local lists of public URLs and finding gaps in played media. Run both from source.
- Fixed a validator string that caused privacy filters to mistake a repository import for an email address and omit the public source from exports.
- Fixed duplicate reports for multiline event handlers and inline styles. The integrity checker now checks the fallback anchor in text fragments and preserves missing links outside skipped directories.
- Aligned deterministic ZIP timestamps with the source preparation date. Use the packer from the matching revision to check an older archive.
- Recorded a second [independent listing](docs/discovery.md#read-discovery-status-accurately). All nine skills retain their existing contents and versions.

## 0.6.0 — reusable software and passive discovery (2026-12-03, Pacific)

- Added CFF citation and CodeMeta software metadata for accurate reuse and attribution to nudisco ai.
- Added an installable, dependency-free offline toolkit with a static HTML integrity checker. Preserved the source inspector implementation and its existing command.
- Expanded the four documented REST reads with source-reviewed success schemas; added an inactive manual single-record n8n template. Live HTTP and native client execution remain unverified.
- Added an offline staging and verification tool for the proposed Agent Skills discovery 0.2.0 index. No endpoint has been deployed.
- Expanded the public inventory to 80 files and kept the nine skills, creative examples and front-page signature intact in the December 3 update.
- Published the source in [`05bc6be`](https://github.com/nudisco-ai/nudisco-ai-der/commit/05bc6be2e5ceac5b1f370864cc94a1d85a643672). [Agent Plugins Directory](https://agent-plugins.directory/nudisco-ai/nudisco-ai-der/versions) records December 4 as the first day it saw this version.

### Documentation update · December 13, 2026

- Corrected the listing status and the scope of the four manual n8n templates, including lookup by public record ID.
- Updated the Original reading surface reference and checked the four API response schemas against the December 13 source.
- Added checks for the documented collection version and workflow inventory.

## 0.5.0 — interactive histories, listening clocks and spatial text (2026-11-28, Pacific)

- Added two self-contained text skills for preserving independently functional interface renditions and accounting for played media time.
- Added a synthetic interactive-history example with cumulative erosion, independent controls, shared content and virtualized mounting.
- Added a silent listening-clock simulator with explicit play, pause, seek and skip behavior, independent story progress and boundary-based specials.
- Extended the existing immersive-rendering skill to 0.2.0 and added a separate spatial-text playground for displaced coordinates, reading interactions and overview/detail transitions.
- Added repeatable tests that execute the new example scripts, and extended the explicit public-file inventory. Native browser and physical-device evidence remain separate.
- Updated the three manifests to collection version 0.5.0. The two new skills and six unchanged skills retain version 0.1.0.
- Added the owner's requested closing line to the front-page README.
- Retained the original two HTML examples, existing workflows, API subset, scoped design reference and publishing boundaries.

## 0.4.0 — decorative example refresh (published as `2419e8e`)

- Gave the rendering demonstration inky violet surfaces, lavender headings, mint admission markers and warm amber warning markers.
- Gave the publishing starter lavender paper, purple ink and a quiet margin-note shadow; both examples share a small four-point CSS star.
- Added explicit print palettes with dark text on light surfaces and recorded source contrast checks.
- Preserved the demo's JavaScript and scene geometry, the starter's markup and writing, the existing package identity and the explicit file inventory.
- Updated the example guides and validation record. This is a presentation revision of 0.4.0; collection and skill versions are unchanged.

## 0.4.0 — local site review and publishing starter (2026-11-27, Pacific)

- Added a manually run, standard-library Python inspector for recognizable network, storage and dynamic-code patterns in local HTML, CSS and JavaScript. Reports identify source locations without copying source excerpts or destination values and distinguish incomplete inspection from no recognized patterns.
- Added bounded file and traversal limits, symlink/non-regular-file handling and focused inspector regression cases.
- Added a reusable, self-contained offline publishing starter with semantic HTML, local CSS, keyboard focus and print styles.
- Turned the rendering demonstration's model checks into repeatable regression tests. They use an available Node executable with small DOM doubles and explicitly skip if Node is absent; native browser testing remains separate.
- Updated the source/discovery guide around identity, provenance and compatibility evidence, and extended the explicit public-file inventory.
- Kept all seven text skills, supported n8n templates, API subset, Cursor rules and scoped design reference unchanged. Local tools are separate from plugin loading.

## 0.3.0 — workflow publication and offline examples (2026-11-27, Pacific)

- Added a seventh text-only skill for reviewing n8n JSON exports before public sharing, with field-level findings and explicit verification limits.
- Added three synthetic inspection fixtures and expected findings, separately from the supported n8n templates.
- Added an offline immersive-rendering demonstration and walkthrough using original synthetic content.
- Added a public-release walkthrough showing an unexpected file rejected before a clean package is verified.
- Extended the explicit public-file inventory for the reviewed examples, preserving strict text-skill and workflow boundaries.
- Updated collection manifests together and reconciled current publication/license wording with the existing public repository. Packaging remains a local operation, separate from publication.
- Preserved the original six skills, three supported workflows, historical OpenAPI subset, Cursor rules and scoped design reference unchanged. No new hosted service or catalogue submission is introduced.

## 0.2.0 — broader useful material (2026-11-27, Pacific)

- Added three inactive, manual n8n templates: a ten-item RSS reading list, a public API search and a HEAD response-header inspection.
- Added two focused Cursor rules, AGENTS.md maintainer instructions and a thin CLAUDE.md import.
- Added a sourced DESIGN.md reference scoped to the existing Original reading surface, with final CSS values and separate-world boundaries.
- Rechecked discovery mechanisms and documented star thresholds, search budgets and the distinction between file recognition and public listings.
- Added offline workflow guard tests and an explicit-file-list release packer with integrity verification.
- Updated three manifest variants to collection version 0.2.0. Six skill files and the historical API subset remain byte-for-byte unchanged at their own 0.1.0 versions.
- Kept the candidate private pending public-release and license decisions; no independent listing is claimed.

## 0.1.0 — initial material (2026-11-27)

- Six distinct privacy, release, rendering, API and discovery skills.
- Portable Agent Plugins manifest and two compatibility manifests for the same plugin.
- A non-authoritative public reading API documentation subset.
- Local structural validator, regression tests and read-only GitHub Actions validation.

The initial material was prepared as a release candidate and was subsequently published in the public repository. No external catalogue submission or official client marketplace publication has been performed.

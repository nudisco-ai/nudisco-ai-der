# nudisco ai — workflow publication examples

Three **synthetic, offline inspection fixtures** for the [workflow-publication skill](../../skills/nudisco-ai-workflow-publication/SKILL.md). They are data to read, not supported n8n import templates. Do not import or execute them. The supported manual templates remain under [workflows/n8n](../../workflows/README.md).

All names, identifiers, records and authentication-like strings are fictional. Literal network destinations use the reserved `.invalid` suffix. No fixture contains a real credential or production export. The unknown-node fixture deliberately names a nonexistent node; do not install a package to satisfy it.

## Try the review

1. Open one fixture as text. Keep the original unchanged.
2. Apply the skill to that file only. Read expressions as strings; do not evaluate them or contact destinations.
3. Produce a report with field paths, categories, evidence, proposed treatments and unknowns. Omit sensitive values even though these examples use dummy data.
4. Compare your report with [expected findings](expected-findings.md). Distinguish a confirmed JSON field from a claim about runtime behavior.

| File | Exercise |
| --- | --- |
| [clean.fixture.json](clean.fixture.json) | Review a small manual graph with a fixed fictional destination and explicit execution-saving settings. Explain the remaining verification gaps. |
| [needs-review.fixture.json](needs-review.fixture.json) | Identify credential references, an authentication-like header, pinned records, instance metadata and retained execution data without copying their values into the report. |
| [unknown-node.fixture.json](unknown-node.fixture.json) | Explain why an unknown node and a dynamic destination remain unassessed despite an inactive flag and disabled execution saving. |

`clean` describes the fixture's intended review case, not a certificate of safety. None has been imported into n8n or executed against a service. JSON readability does not establish native compatibility, request behavior, privacy of a host or suitability of an arbitrary real export.

The fixtures use n8n-shaped fields so the review is concrete. They deliberately live outside `workflows/n8n/`, and der's strict three-template validator is not a general review tool for them. The minimal method is also included in SKILL.md, so downloading a standalone skill does not require this example pack.

Author: **nudisco ai**. These original examples follow der's license; that license does not cover n8n or external services.

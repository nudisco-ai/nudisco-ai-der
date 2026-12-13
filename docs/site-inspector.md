# nudisco ai — local site inspector

The inspector finds **potential source patterns worth reviewing** in a local
website. It reads selected files, prints a text or JSON report, and stops. It
does not execute JavaScript, open a browser, fetch URLs, resolve dependencies,
change source files, install anything or send a report anywhere.

Use Python 3.10 or later. The tool uses only the standard library and is separate
from the text skills; installing the plugin does not run it.

## Try it

From the repository root:

```bash
python3 tools/inspect_site.py examples/immersive-rendering/index.html
python3 tools/inspect_site.py /path/to/your/site --format json
```

Pass a local directory or one `.html`, `.htm`, `.css`, `.js` or `.mjs` file.
Directory scanning includes matching extensions case-insensitively. Select the
actual generated output when that is what will be published; `build/` and
`dist/` are included. Files are read as UTF-8, with an optional UTF-8 BOM.

Reports go to standard output. If keeping one, write it outside the inspected
source tree and inspect its filenames before sharing it:

```bash
python3 tools/inspect_site.py /path/to/your/site --format json > ../site-review.json
```

The JSON form includes `schema_version: 1`, scope, limits, read counts, findings,
skipped entries, and coverage issues. Each finding has a relative `path`, `line`,
`category`, stable `rule` identifier and fixed explanation. HTML resource and navigation
findings identify the start of the tag. JavaScript and CSS patterns in inline
attributes use the physical source line. Repeated matches of the
same rule on one line are grouped. LF, CRLF and CR each count as one line
break. Byte counts and limits use the original file bytes.

Source excerpts, URLs, query strings, cookie values and storage values are not
copied into findings. **Relative filenames can still contain private names or
identifiers.** Text output quotes and escapes path control characters; JSON
output escapes non-ASCII characters. Error explanations omit underlying OS and
parser exception text.

## Read the result accurately

| Status | Exit code | Meaning |
| --- | --- | --- |
| `no-patterns-found` | `0` | At least one supported file was read, no supported patterns matched, and selected-file coverage stayed within the limits. |
| `review-needed` | `1` | Selected-file coverage completed and potential patterns matched. Investigate the findings. |
| `incomplete` | `1` | At least one coverage boundary prevented a full read of selected source. Findings already obtained remain useful. |
| `invalid-input` | `2` | The input path or requested limits were invalid. CLI usage errors also exit `2`. |

`complete` describes **selected-file reading and configured budget coverage**.
It never means every behavior has been analyzed. An empty directory or a tree
containing only unsupported file types produces an incomplete result, not a
clean review. JSON consumers should check the status and coverage issues, not
only the number of findings.

An absolute URL is not automatically a third party: that depends on the deployed
site's origin. A relative URL can also cause a request when served. Ordinary
navigation links are reported separately from resource loading, form submission
and link-ping attributes. A finding does not mean the behavior is unwanted.

## Patterns covered

| Source | Potential patterns |
| --- | --- |
| HTML | Resource attributes such as script/image sources, stylesheets, media posters, SVG references and responsive candidates; absolute navigation links; form destinations; link pings; base URLs; refresh directives; script-valued URLs; embedded `srcdoc` documents. |
| CSS | `url(...)` resource references, including fonts and images, and `@import` directives, including quoted imports. Fragment-only references are omitted. |
| JavaScript | Literal references to Fetch, XMLHttpRequest, beacons, WebSockets/EventSource, workers, service-worker registration, static/dynamic module imports, cookies, Web Storage, IndexedDB, Cache Storage and selected dynamic-code APIs. |

HTML uses Python's standard `HTMLParser` for attributes. Lexical JavaScript and
CSS passes also inspect HTML source, including ordinary text and comments.
The inspector decodes character references in inline handlers and styles
before the lexical checks. Encoded newlines do not change source line numbers. This is intentionally a source triage tool, not an interpreter.

**Known false positives and gaps:** comments, strings, inactive branches and
documentation can match. Computed property names, aliases, escaped identifiers,
obfuscation, template expansion and other indirect behavior can be missed.
CSS matching does not implement the full CSS grammar; it examines URL operands
up to 4,096 characters. The static module-reference pattern covers a bounded
single-line form. Embedded HTML, data URLs and object URLs are flagged without
recursively inspecting their payloads. Dependencies are not followed, even when
linked files are outside the selected root. JSX, TypeScript, SVG files, JSON,
server templates, archives and other extensions are outside this version's
scope. A generated `.js` bundle is eligible, subject to the size limits.

Python's [`HTMLParser`](https://docs.python.org/3.10/library/html.parser.html)
is not a browser-equivalent HTML validator. Malformed source may be accepted
without diagnostics; a parser failure that does occur makes coverage incomplete.
Neither a zero-finding report nor a successfully parsed file establishes browser
behavior, accessibility, privacy, security, deployed headers, server logging or
hosting configuration. Use the [privacy audit workflow](../skills/nudisco-ai-privacy-audit/SKILL.md)
for the broader review and record runtime checks separately.

## Bounds and filesystem behavior

| Limit | Default | CLI flag | Maximum accepted value |
| --- | --- | --- | --- |
| Candidate files considered | 200 | `--max-files` | 10,000 |
| Bytes per file | 1,048,576 | `--max-file-bytes` | 16,777,216 |
| Total bytes read | 8,388,608 | `--max-total-bytes` | 67,108,864 |
| Directory entries examined | 10,000 | `--max-entries` | 100,000 |

Each configurable limit must be a positive integer. A candidate that cannot be
read still counts toward the file limit; non-UTF-8 bytes that were read count
toward the total byte limit. File sizes are checked before reading. If a file
exceeds its individual limit, it is skipped; reaching the file-count, total-byte
or entry limit stops further scanning. A directory listing that exceeds the
remaining entry budget is not partially selected according to filesystem order.

Fixed bounds are 1,000 combined findings/skipped records, directory depth 64,
and 512 characters per relative path. Reaching a record limit stops scanning and
sets a coverage issue. Overlong paths and over-deep directories are skipped and
make coverage incomplete. Paths in those skip records may be shortened. Results
are sorted for a stable, unchanged input tree and the same limits.

Ordinary directories named `.git`, `.hg`, `.svn`, `.venv`, `venv`,
`node_modules` and `__pycache__` are intentionally excluded. That exclusion is
part of the declared scope; it is not a claim about their contents. Unsupported
regular files are counted without reading their contents. Select built output
containing the code visitors receive if a dependency review is needed.

The input path cannot contain symlink components. Encountered symlinks,
including those named like an ignored directory, are skipped without following
them and make coverage incomplete. Special files such as FIFOs and devices are
not accepted as source. File reads use available no-follow/nonblocking OS flags
and check that the opened descriptor is a regular file.

Inspect an **unchanging, owner-controlled local tree**. These checks are not a
filesystem sandbox or protection against a hostile process concurrently
replacing directories, mount points or files. The source tool reads metadata
and bytes through the host OS; filesystem access-time accounting and host audit
logging remain outside its control.

## Follow up on a finding

Open the indicated file and line locally. Determine whether the pattern is
executable, its trigger, the data involved, and its destination or lifetime.
Decide whether it is intended for this project. Then test the relevant behavior
in an authorized browser and review hosting settings where necessary. Preserve
the distinction between source evidence, observed behavior and untested areas.

Useful reference details: MDN documents [CSS resource URLs](https://developer.mozilla.org/en-US/docs/Web/CSS/url_function)
and [localStorage behavior](https://developer.mozilla.org/en-US/docs/Web/API/Window/localStorage).
The inspector does not replace those APIs' runtime semantics with a privacy label.

## Maintainer checks

```bash
python3 -m unittest discover -s tests -p 'test_inspect_site.py' -v
```

Regression cases cover fictional resource and storage references, private-value
omission, duplicate HTML attributes, input immutability, fixed errors, control
character escaping, unsupported/empty input, symlink/FIFO boundaries, bounded
reads and reports, deterministic output and CLI status codes. No fixture makes
a real request. Operating-system-dependent cases can skip when a capability
is unavailable; report skips alongside results.

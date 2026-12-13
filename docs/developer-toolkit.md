# nudisco ai der — local developer toolkit

Four offline commands by **nudisco ai**. The two site checkers are also installable. URL comparison and playback coverage run directly from the source checkout. All four commands belong to [nudisco ai der](https://github.com/nudisco-ai/nudisco-ai-der) and use Python 3.10 or newer with the standard library. They run without hooks, network calls or telemetry. The MIT license covers the new der material only.

## Use from source (no installation)

For a site review, run these commands from the repository root.

```sh
python3 tools/inspect_site.py /path/to/generated/site
python3 tools/check_site.py /path/to/generated/site --format json
```

The [source inspector](site-inspector.md) reviews network, storage and dynamic-code patterns. The integrity checker reads a stable, local HTML output directory and checks literal internal navigation, asset references and HTML fragments. Neither runs the selected code.

## Compare public URL lists

Compare a reference text sitemap with a generated mirror before publishing. Choose files with the same intended scope. If the mirror deliberately omits routes, prepare the matching public subset first. The tool cannot determine which routes should be public.

For example, save these three lines as `sitemap.txt`.

```text
https://example.invalid/
https://example.invalid/radio/
https://example.invalid/notes/
```

Save these lines as `public-urls.txt`.

```text
https://example.invalid/
https://example.invalid/notes/
https://example.invalid/notes/
https://example.invalid/old/
```

```sh
python3 tools/compare_urls.py sitemap.txt public-urls.txt
```

The JSON report points to line 2 of the sitemap for the missing radio page and line 4 of the mirror for the extra page. The duplicate pair `[2, 3]` identifies the first and repeated lines in the mirror. The report omits filenames, URLs and query values. Exit 0 means the sets agree without duplicates, 1 means differences or duplicates, and 2 means invalid input.

- Use UTF-8 text, one absolute HTTP or HTTPS URL per line, with a single origin across both files. LF and CRLF work. Empty lines count toward line numbers but supply no URLs. Each list must contain at least one URL.
- Host and scheme are case insensitive. Default ports and an empty root path are normalized. Path case, escaping, trailing slashes, and query spelling and order matter. The comparison ignores line order.
- Use ASCII host labels. The tool rejects credentials, fragments, whitespace and malformed percent escapes. It does no DNS resolution, fetching, route validation, XML parsing or redirect checks.
- Select stable regular files without symlinks. Each file is limited to 1 MiB plus one detection byte, 10,000 lines and 4,096 characters per URL. Keep the files unchanged during the check.

## Measure played media

Use a single source load and decimal seconds. Supply the duration first, followed by the played intervals in any order. Each pair gives the start and end offsets. The command uses only the numbers provided and never opens a recording.

```sh
python3 tools/playback_coverage.py 90 0:15 5:20 60:90
```

```json
{"complete": false, "covered_seconds": 50.0, "duration_seconds": 90.0, "gaps_seconds": [[20.0, 60.0]], "uncovered_seconds": 40.0}
```

Replaying seconds 5 to 15 adds no new coverage. Seeking ahead leaves 40 seconds uncovered. Run the command separately for each new load. Omit all ranges to start with zero credit. `complete` means the intervals cover the entire duration. The calculation cannot establish elapsed listening time, natural completion or audible attention.

Use up to three decimal places, a positive duration up to 604800 seconds (seven days), and at most 1,000 positive-length ranges within the duration. Exit 0 indicates a valid calculation even with gaps. Invalid input exits 2. See the [listening clock](../examples/listening-clock/README.md) to try playback and scheduling together.

## Install the two site checkers locally

Use an isolated Python environment outside the checkout. Build from a disposable copy of the reviewed source, not inside the guarded Git checkout; build tooling can generate additional files. With pip and setuptools 77 or newer already available in that environment, run from the disposable source copy:

```sh
python -m pip install --no-index --no-build-isolation --no-deps .
nudisco-ai-inspect-site /path/to/generated/site
nudisco-ai-check-site /path/to/generated/site --format json
```

These commands do not fetch dependencies. If the build backend is absent or older, use the source commands instead. No Python package registry publication is claimed or required. Installing the toolkit does not load the agent skills or workflows.

## Integrity checker coverage

Checks literal HTML `href`, `src`, `poster` and `data` on a reviewed set of navigation and asset elements. Local root-relative URLs are resolved against the selected output root; directory URLs use `index.html`. Query strings do not select a different static file. HTML fragments are compared against IDs and legacy named anchors. Duplicate anchors are flagged. External URLs, dynamic routes, CSS URLs, `srcset`, forms, script-generated links, media/PDF fragments, service worker behavior, and HTTP rewrites are not verified. A page with a base href is marked incomplete rather than guessed. For `#intro:~:text=hello`, the checker looks up `intro` and leaves the text match to the browser. A percent-encoded delimiter remains part of the ID. A bare text directive and the conventional top fragment require no ID.

Choose an existing root directory. The checker rejects missing directories and symlinks in the supplied root path even when followed by `..`. Both site checkers count LF, CRLF and CR as line breaks and use the original bytes for read limits.

Only regular files in the selected stable tree are considered; symlinks and special files are skipped and reported as incomplete. The scanner uses a 10,000-entry traversal limit, depth 64, 500 HTML pages, 1 MiB per page, 8 MiB total HTML read budget (one detection byte at a boundary), and 1,000 findings. Skipped paths keep the result incomplete. A skipped directory still allows missing targets elsewhere to be reported. Reaching the global entry limit prevents reliable missing-file checks across the tree. The checker does not provide isolation from concurrent hostile filesystem changes. No URLs are fetched, no file is written and no source is executed. Relative paths and line numbers are reported; URLs, fragments and source excerpts are omitted. Review filenames before sharing.

Exit 0: no findings within scope; 1: findings or incomplete coverage; 2: invalid input. A zero result is not a browser, security or accessibility certificate. A missing target on a dynamically routed host may be intentional; verify against deployment routing before making corrections.

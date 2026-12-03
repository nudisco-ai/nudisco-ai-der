# nudisco ai der — local developer toolkit

Two independent, offline command-line utilities by **nudisco ai**. The Python package is a distribution of the tools from [nudisco ai der](https://github.com/nudisco-ai/nudisco-ai-der), not an additional plugin identity. Python 3.10 or newer; no runtime dependencies, automatic hooks, network calls or telemetry. The MIT license covers the new der material only.

## Use from source (no installation)

From the repository root:

```sh
python3 tools/inspect_site.py /path/to/generated/site
python3 tools/check_site.py /path/to/generated/site --format json
```

The [source inspector](site-inspector.md) reviews network, storage and dynamic-code patterns. The integrity checker complements it: read a stable, local HTML output directory and check literal internal navigation, asset references and HTML fragments. Neither runs the selected code.

## Install locally, optionally

Use an isolated Python environment outside the checkout. Build from a disposable copy of the reviewed source, not inside the guarded Git checkout; build tooling can generate additional files. With pip and setuptools 77 or newer already available in that environment, run from the disposable source copy:

```sh
python -m pip install --no-index --no-build-isolation --no-deps .
nudisco-ai-inspect-site /path/to/generated/site
nudisco-ai-check-site /path/to/generated/site --format json
```

These commands do not fetch dependencies. If the build backend is absent or older, use the source commands instead. No Python package registry publication is claimed or required. Installing the toolkit does not load the agent skills or workflows.

## Integrity checker coverage

Checks literal HTML `href`, `src`, `poster` and `data` on a reviewed set of navigation and asset elements. Local root-relative URLs are resolved against the selected output root; directory URLs use `index.html`. Query strings do not select a different static file. HTML fragments are compared against IDs and legacy named anchors. Duplicate anchors are flagged. External URLs, dynamic routes, CSS URLs, `srcset`, forms, script-generated links, media/PDF fragments, service worker behavior, and HTTP rewrites are not verified. A page with a base href is marked incomplete rather than guessed. Text fragments and the conventional top fragment are not treated as missing IDs.

Only regular files in the selected stable tree are considered; symlinks and special files are skipped and reported as incomplete. The scanner uses a 10,000-entry traversal limit, depth 64, 500 HTML pages, 1 MiB per page, 8 MiB total HTML read budget (one detection byte at a boundary), and 1,000 findings. A skipped entry or limit can prevent a complete conclusion. The checker does not provide isolation from concurrent hostile filesystem changes. No URLs are fetched, no file is written and no source is executed. Relative paths and line numbers are reported; URLs, fragments and source excerpts are omitted. Review filenames before sharing.

Exit 0: no findings within scope; 1: findings or incomplete coverage; 2: invalid input. A zero result is not a browser, security or accessibility certificate. A missing target on a dynamically routed host may be intentional; verify against deployment routing before making corrections.

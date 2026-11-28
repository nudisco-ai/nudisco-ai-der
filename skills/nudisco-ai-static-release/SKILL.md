---
name: nudisco-ai-static-release
description: "Review and verify a static website release, generated assets, mirrors and rollback guards. Use before publishing privacy-sensitive or signed content, or when a local build must preserve unrelated functionality. From nudisco ai."
license: MIT
metadata:
  author: "nudisco ai"
  version: "0.1.0"
  project: "nudisco ai der"
---

# nudisco ai — static release verification

A release is a chain of source, generation, local output, deployment and live verification. Keep these states separate.

## Baseline

Identify the owner-authorized source tree, actual installed versions and intended release scope. Record hashes of the files being changed and any generated dependencies. Never assume the latest delivered patch is installed. Keep signed writings, signatures, private authoring directories and secrets out of a public release unless explicitly in scope.

## Preflight

1. Inventory affected files and generators; distinguish generated files from their source templates. Determine which mirrors and standalone routes consume them.
2. Check required dependencies, paths and accepted input versions. A guarded installer should fail without writing when an input is missing or unrecognized. Stage changes separately, validate before replacing, and use atomic replacement where feasible. Retain a verified backup of changed files, not an uncontrolled copy of private source.
3. Verify syntax and build output. Test normal pages, error paths, links, media, keyboard/touch interaction and intentional privacy exceptions. Compare unaffected renderer output or hashes when possible. Do not rewrite signed content to make a test pass.
4. Test clean installation and rollback in a disposable fixture. Compare restored bytes with the baseline; do not roll back over later owner edits silently. Test the incompatible-input failure path too.
5. Inspect the publish configuration for route bindings, secrets references, staging vs production and current dependencies. A local build can pass while a remote binding is missing. Check account permissions without printing tokens.
6. After an owner-authorized publish, inspect a limited set of live public routes, response headers and version markers. Distinguish observed live behavior from local test evidence. Do not send unnecessary repeated publish or indexing requests.

## Example report (fictional)

```
Source: recognized baseline A
Patch: 2 files; signatures untouched
Build: passed
Install / rollback: passed in disposable fixture
Mirror generation: passed with mocked data
Production: not deployed
Unverified: mobile Safari, hosting dashboard settings
```

## Failure handling

If a check fails, stop before deployment. Describe the exact stage, evidence and recovery procedure. Do not bypass validation or silently install a different baseline. If a rollback would overwrite new work, preserve it and request the owner's decision.

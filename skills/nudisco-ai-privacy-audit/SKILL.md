---
name: nudisco-ai-privacy-audit
description: "Audit website source, response headers, and browser state for cookies, tracking, persistent storage and third-party requests. Use before a privacy-sensitive release or when investigating unexpected storage. From nudisco ai."
license: MIT
metadata:
  author: "nudisco ai"
  version: "0.1.0"
  project: "nudisco ai der"
---

# nudisco ai — privacy audit

A practical evidence-first method for an independent website. The goal is to identify what a site actually does, not to infer behavior from a library name.

## Inputs and scope

Identify the owner-authorized project, the pages or routes under test, and any intentional opt-in exceptions. Prefer provided source and offline fixtures. A live inspection, if authorized, must be read-only, limited to public URLs, and use a clean browser profile without existing accounts. Do not request credentials, collect visitor data or upload source to a third-party scanner.

## Workflow

1. Inventory executable client code, service workers, generated output, publisher templates, headers and redirect rules. Do not confuse historical comments with running code. Search for `document.cookie`, `localStorage`, `sessionStorage`, `indexedDB`, `caches`, service worker registration, `sendBeacon`, analytics URLs, URL identifiers and request bodies. Trace each reachable use to its trigger and destination. Include generated bundles when source is incomplete.
2. Separate data by lifetime and purpose: RAM state, ordinary HTTP cache, application-managed persistent storage, browser navigation state, server data, and hosting-provider logs. These have different privacy consequences. A public asset cache is not necessarily a visitor profile; it can still violate a no-persistence requirement.
3. For each route, compare a clean profile before visiting, after loading, after normal interaction, after reload, and after explicitly opting in (if supported). Inspect cookies, all storage buckets, service worker registration and network requests. In an opt-in test, verify that declining or disabling removes only that application's own saved keys. Do not clear unrelated storage.
4. Review request destinations, credentials, referrer policy and `Set-Cookie`. A remote image can reveal IP and browser metadata even if cookies and referrers are omitted. Do not claim anonymity just because a site omits analytics.
5. Check server/publisher configuration for application logs, tracing, telemetry export and counting endpoints. Infrastructure-level logging may require owner dashboard evidence. Mark unknowns instead of assuming a clean result.
6. Propose the narrowest change, with rollback and tests. Preserve art, accessibility, navigation, and any deliberately consented functions. Do not apply changes or disable security controls without the owner's request.

## Result format

For each finding record: route, source path and line or observed request, trigger, data, destination, lifetime, consent status, remediation and verification gap. Use `confirmed`, `potential`, `not observed`, or `not tested`; avoid global guarantees.

## Example (fictional)

`/gallery` loads `gallery.js`, which writes a viewed-item key before consent. This is confirmed persistent application storage. `/radio` uses a preference key only after a voluntary toggle; the same mechanism is permitted if that is the owner's policy. The browser's public image cache is a distinct finding, and CDN access logs remain unverified. Recommend removing only the gallery key and its writes, not deleting the entire storage origin.

## Completion gate

A source audit alone cannot certify the live deployment. Report browser tests, hosting settings, and untested routes separately. Never submit credentials, visitor histories or private data as evidence.

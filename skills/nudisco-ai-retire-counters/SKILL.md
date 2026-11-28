---
name: nudisco-ai-retire-counters
description: "Retire a website view counter or analytics dependency while preserving content and intended historical display. Use for removing counting endpoints, browser observers, database bindings or mirror dependencies. From nudisco ai."
license: MIT
metadata:
  author: "nudisco ai"
  version: "0.1.0"
  project: "nudisco ai der"
---

# nudisco ai — retire counters

Use this workflow when an owner wants to stop counting visitors or content views without damaging an independent website.

## Establish policy

Ask or use the owner's stated decision about old aggregate totals: retain a frozen number, hide it, or delete it. Distinguish public counters from private operational health metrics. Do not preserve individual visitor records merely for convenience. Do not erase live data or remote infrastructure unless specifically authorized.

## Map the dependency chain

Trace from UI to observer, timers, event listeners, client storage and network endpoints. Follow the server route to bindings, schema, update queries, snapshots, scheduled jobs and mirror publishers. Find all sort/filter options tied to counts. Inspect generated standalone pages, feeds, and cached application shells as well as the main page.

## Retire safely

1. If the owner wants a final aggregate, capture it once from an authoritative source. Record the source and capture time. If the read fails, report the blocker; never invent a number. Retain only the aggregate in owner-side configuration, not visitor identities.
2. Remove client counting observers, persistent deduplication keys, timers, per-item count markup and count-dependent sorting. Preserve unrelated consented features and media. If removing a legacy key on update, remove that exact key, not all storage.
3. Make previously deployed reporting routes inert. An old client may still send a request: it must not write to any database. A retired endpoint can return `410 Gone` if appropriate. Retain read-only compatibility only if it serves a genuine need.
4. Replace live database reads and mirror/vault dependencies with the frozen aggregate if retained. Update generation and deployment validation in every affected surface. Avoid requiring a deleted resource to publish future releases.
5. Build and test without the database or vault available. Check normal rendering, chronological sorting, old endpoint requests, a fresh page load, and mirrors. Confirm no database writes or new visitor storage. Use offline fixtures where feasible.
6. Deploy and verify before infrastructure deletion. List exact resources and check for other consumers. Do not delete unrelated repositories, accounts, databases, bindings or secrets. Keep rollback source and an owner-approved retention plan.

## Worked example (fictional)

A blog has 782 historical aggregate views, a per-post counter, and a mirror that reads a private count snapshot. The owner wants a historical footer only. Freeze 782, remove the count sort and client reports, return 410 from the old write route, replace the mirror snapshot requirement, and prove both sites build with the database absent. Delete the database only after owner verification and explicit authorization.

## Report

Provide a before/after dependency map, migration and rollback status, tests actually run, and live actions still required. A locally prepared patch is not a deployment or database deletion.

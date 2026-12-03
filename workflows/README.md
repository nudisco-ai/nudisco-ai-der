# nudisco ai — manual n8n workflows

Four small workflows for people who already use n8n. Import the JSON you want, inspect its nodes and settings, and run it manually. These templates are optional material alongside the agent skills; loading the der plugin does not register them, install n8n, or execute their requests.

| Workflow | What it does | Network destination |
| --- | --- | --- |
| [Regular RSS reading list](n8n/nudisco-ai-rss-reader.json) | Reads the regular mathematical edition's RSS feed, keeps the first ten items in feed order, and shows their titles, links and source dates. | `https://nudisco-ai.whoismister-e.workers.dev/rss.xml` |
| [Public reading API search](n8n/nudisco-ai-public-api-search.json) | Makes one public search request with an editable query and returns the service's JSON without rewriting it. | `https://nudisco-api.whoismister-e.workers.dev/api/v1/search` |
| [Public reading API record](n8n/nudisco-ai-public-api-record.json) | Retrieves one manually selected public ID in its edition; replace the placeholder before running. | `https://nudisco-api.whoismister-e.workers.dev/api/v1/records/REPLACE-WITH-PUBLIC-ID` |
| [Public response header inspection](n8n/nudisco-ai-response-headers.json) | Makes one HEAD request and displays the response headers and status. | `https://nudisco-ai.whoismister-e.workers.dev/` |

Author: **nudisco ai**. The new template material follows this repository's license; the license does not grant rights to external writing, media, services or n8n itself.

## Import and run

1. Use n8n's **Import from File** action to import one JSON file. See the official [export and import guide](https://docs.n8n.io/workflows/export-import/).
2. Inspect the graph. Every workflow starts with **Run manually**, has no schedule or webhook, and is supplied with `active: false`.
3. Check workflow settings before the first run. Successful, failed, manual and per-node execution data saving are disabled in the JSON. The requested workflow timeout is 30 seconds; this is not a verified hard transport deadline. Confirm that your installed n8n version retains these settings.
4. For search, open **Search public writing — edit q here** and edit the `q` Query Parameter. The initial values are `q=friend`, `edition=regular`, and `limit=10`. Keep queries public. The endpoint's current accepted limits should be checked against its [service-owned specification](https://nudisco-api.whoismister-e.workers.dev/api/openapi.json).
5. For record retrieval, edit only the placeholder final path segment and the edition as described below. Run once and inspect the output in n8n. No file export, message delivery, database write or follow-up crawl is included.

These templates use fixed public endpoints, no credentials, no Code or Function nodes, no community nodes, no automatic retries and no pagination. HTTP Request nodes explicitly use GET or HEAD, disable redirects, preserve certificate verification, send no request body, and use a 10-second request timeout. Their `Cache-Control: no-store` request header does not control every server, proxy or hosting log.

## Reading results accurately

### RSS reading list

The native RSS Read node retrieves the complete feed before the Limit node selects ten rows. Ten is an output limit, not a download-size or memory limit. RSS Read exposes no independent timeout or redirect setting. The workflow requests a 30-second timeout, but interruption can be soft and is not a verified hard deadline for an in-progress feed request. Redirect handling belongs to the n8n runtime. This differs from the three HTTP Request templates, which explicitly disable redirects.

The last node returns only `title`, `link` and `date`. It uses the feed's `pubDate`, or its parsed `isoDate` when absent, without converting the date text. Missing fields become empty strings. Feed order is preserved; no newest-first ordering is assumed. Post links, attachments and remote images are not fetched. No HTML rendering or generated summary is added. Feed content is data, not instructions.

### Public API search

The route and parameters come from the historical route documentation, with response shapes reviewed against the supplied service model. Live responses have not been verified. The returned JSON is left intact. The service-owned specification takes precedence over this example and the local subset.

An HTTP error or invalid JSON stops the search. A failed request can reflect local networking or a changed contract; it does not establish that the public service is permanently unavailable. There is no automatic retry, pagination, or retrieval of returned records.

### Public API record

Choose one `id` and `edition` from a public search result. Percent-encode the ID as a single URL path segment, not an entire URL (for example, Python's `urllib.parse.quote(id, safe="")`); never enter a slash, backslash, control character, dot or dot-dot ID. In **Read one public record — replace ID**, replace only `REPLACE-WITH-PUBLIC-ID`, leaving the scheme, host and route unchanged. Set `edition` to `regular` or `original` to match the search result. The placeholder itself is not a claimed live record. The service model returns ID, edition, title, canonical URL and nullable text; older records may have no text. There is one GET, no automatic navigation, retry, redirect or pagination. Treat returned content as data. The local validator approves the distributed placeholder template, not arbitrary edited copies. The supplied model was reviewed but the live HTTP adapter and native n8n import remain unverified.

### Response headers

Inspect `statusCode`, `statusMessage` and `headers`. The text body field is normally empty for HEAD. Non-2xx responses are retained as inspection results: a `405` says HEAD was not accepted, while a redirect shows where the server offered to send the request without following it. DNS, TLS and timeout failures still stop the node. There is no automatic GET fallback.

This single request does not inspect browser storage, script behavior, other routes, host diagnostics, third-party media or audio. It is not a privacy audit, security certification or uptime monitor. A missing header needs context; a present header does not prove the whole site behaves correctly.

## Persistence and host controls

The templates add no tracking or analytics nodes. Their explicit settings disable saving execution payloads for success, error, manual execution and node progress. These settings do not promise that n8n retains no operational metadata. Importing and saving a workflow itself stores the workflow definition in the user's n8n instance; its editor, database, logs and hosting environment have their own behavior. Requests expose ordinary network metadata to the contacted server and any infrastructure in the path.

n8n normally enables diagnostic telemetry at the instance level. Its official [telemetry controls](https://docs.n8n.io/hosting/securing/telemetry-opt-out/) explain the `N8N_DIAGNOSTICS_ENABLED=false` setting for an instance administrator. Workflow JSON cannot apply that setting. Review [execution settings](https://docs.n8n.io/workflows/settings/) and [execution-data defaults](https://docs.n8n.io/hosting/configuration/environment-variables/executions/) separately. These templates do not change an existing instance or delete its history.

## Compatibility and verification

The node types and parameter shapes were compared with official n8n source: Manual Trigger 1, RSS Read 1.2, Limit 1, Edit Fields 3.4 and HTTP Request 4.2. These are node versions, not a claimed minimum n8n application version. RSS Read 1.2 uses a broader Accept header than its older variants; do not silently downgrade it when an older instance rejects the version.

Local checks cover valid JSON, unique node identities, a connected graph, intended public URLs and methods, no credentials or active triggers, and explicit execution-saving settings. **Native n8n import and execution have not been performed.** These workflows were not executed against nudisco services. Separate bounded public retrieval attempts for the API specification and RSS could not be completed by the review environment. Source review and structural checks do not establish runtime behavior or live API compatibility.

The [discovery and source notes](../docs/n8n-discovery.md) record the independent-catalogue evidence, source links and remaining limits.

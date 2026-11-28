# nudisco ai der — n8n discovery and source evidence

Reviewed November 27, 2026, Pacific. This is evidence for a plausible passive discovery route, not evidence that der has been indexed or listed. Public documentation, code and existing third-party listings were read. No catalogue submission, ping, notification, email, service installation or workflow execution was performed.

## AutomationFlows

The operator's [About page](https://automationflows.io/about/) describes a miner using GitHub code search and repository topics, among other public sources, on a reported 12-hour cycle. It recommends the genuine repository topics `n8n-workflow` or `n8n-template`. It states that workflows below two or above 100 nodes, fragments using only set/function/noOp nodes, and content duplicates are excluded. Its miner source was not independently inspected, so these are documented operator claims.

An observed [individual workflow listing](https://automationflows.io/workflow/lead-discovery/) includes a manual-trigger graph, downloadable JSON, an original title and GitHub source attribution. It establishes that this kind of public record exists, not that every eligible workflow is collected. The example's content is not an endorsement and was not copied into der.

Implication: a few distinct, useful graphs with clear names and source attribution fit the documented format. A title such as **nudisco ai — public reading API search** identifies the creator and actual task. A missing future listing can reflect coverage, delay, validation or duplicate filtering. No outcome or timetable is promised.

## Automation Hub

The [project README](https://github.com/mgks/automation-hub) describes daily GitHub discovery. The inspected [n8n provider](https://github.com/mgks/automation-hub/blob/main/generator/providers/n8n.js) substantiates a narrower mechanism:

- Searches repositories for `n8n+workflows`, then `topic:n8n-workflow`, sorted by update time.
- Adds at most ten new repository IDs per run, without pagination or an explicit star filter.
- Copies the repository name, description, topics and GitHub URL into a repository record.
- Skips known repository IDs. The first search can consume the ten-repository budget before the topic search runs.
- Does not validate each discovered repository's workflow JSON in this provider.

The inspected provider blob was `3a125ba9fa7f9b15b1b87dbdc90cf81c25667cc3`. A separate [Zie619 provider](https://github.com/mgks/automation-hub/blob/main/generator/providers/zie619.js) imports individual workflows from that archive. The general repository crawler and archive ingestion are different paths.

An observed [n8n-CyberSecurity-Workflows repository listing](https://hub.mgks.dev/n8n/mahaishu-n8n-cybersecurity-workflows/) displays the source repository's name, description, topics and GitHub link. This supports the existence of a public named-record route. It does not prove that the provider will reach a new der repository.

Implication: a truthful repository description mentioning its actual n8n workflows and the `n8n-workflow` topic can make the material recognizable. No extra repositories, synthetic commits, duplicate templates, manufactured popularity or threshold evasion are needed. The files alone do not set GitHub topics; repository metadata is a separate owner-authorized publication step.

## Source basis for the templates

The RSS path was checked in the supplied publisher source: the regular edition publishes `/rss.xml` at `https://nudisco-ai.whoismister-e.workers.dev/`. It remains distinct from the literal edition. Private source and handoffs are not included in the public templates.

The API search example uses the existing historically documented GET route `/api/v1/search`, with `q`, `edition` and `limit`. Its default is the public term `friend`, regular edition and ten results. This preparation did not retrieve a live API response; no field schema is fabricated. The [service-owned OpenAPI document](https://nudisco-api.whoismister-e.workers.dev/api/openapi.json) remains authoritative.

The HEAD template targets the public homepage. Support for HEAD on the live deployment was not established; the graph deliberately exposes HTTP responses such as 405 instead of calling another method automatically.

### Official n8n implementation references

| Component | Inspected source and implementation fact |
| --- | --- |
| Manual Trigger | [ManualTrigger.node.ts](https://github.com/n8n-io/n8n/blob/master/packages/nodes-base/nodes/ManualTrigger/ManualTrigger.node.ts): node version 1 emits an empty input item when manually run. |
| RSS Read | [RssFeedRead.node.ts](https://github.com/n8n-io/n8n/blob/master/packages/nodes-base/nodes/RssFeedRead/RssFeedRead.node.ts): versions 1, 1.1 and 1.2; version 1.2 selects the relaxed Accept header. |
| RSS transport | [GenericFunctions.ts](https://github.com/n8n-io/n8n/blob/master/packages/nodes-base/nodes/RssFeedRead/GenericFunctions.ts): retrieves feed XML through the runtime request helper, then parses it. The node exposes no separate timeout or redirect switch. |
| Limit | [Limit.node.ts](https://github.com/n8n-io/n8n/blob/master/packages/nodes-base/nodes/Transform/Limit/Limit.node.ts): version 1 supports `maxItems` and `keep: firstItems`; it slices items after input has arrived. |
| Edit Fields | [Set.node.ts](https://github.com/n8n-io/n8n/blob/master/packages/nodes-base/nodes/Set/Set.node.ts), [SetV2.node.ts](https://github.com/n8n-io/n8n/blob/master/packages/nodes-base/nodes/Set/v2/SetV2.node.ts), and [manual.mode.ts](https://github.com/n8n-io/n8n/blob/master/packages/nodes-base/nodes/Set/v2/manual.mode.ts): version 3.4 supports explicit assignments and `includeOtherFields: false`. |
| HTTP Request versions | [HttpRequest.node.ts](https://github.com/n8n-io/n8n/blob/master/packages/nodes-base/nodes/HttpRequest/HttpRequest.node.ts): version 4.2 is supported alongside newer variants. |
| HTTP parameters | [Description.ts](https://github.com/n8n-io/n8n/blob/master/packages/nodes-base/nodes/HttpRequest/V3/Description.ts): GET/HEAD, no authentication, query/header fields, nested redirect and response options, and timeout. |
| HTTP behavior | [HttpRequestV3.node.ts](https://github.com/n8n-io/n8n/blob/master/packages/nodes-base/nodes/HttpRequest/V3/HttpRequestV3.node.ts): an explicit false redirect option prevents default following; full response returns headers/status; text output supports an empty HEAD body. |
| Workflow settings | [interfaces.ts](https://github.com/n8n-io/n8n/blob/master/packages/workflow/src/interfaces.ts) and [workflow settings documentation](https://docs.n8n.io/workflows/settings/): execution timeout and separate success/error/manual/progress saving settings. |

The HTTP timeout option is documented as the time to receive headers and start the body; it is not a byte cap or a guarantee that every stage ends in ten seconds. The requested workflow timeout is 30 seconds. The official [workflow runner](https://github.com/n8n-io/n8n/blob/master/packages/cli/src/workflow-runner.ts) sets this for manual execution too, but describes soft cancellation around the current running node. A hard transport deadline for RSS is not established. Runtime enforcement remains untested in this package.

## Privacy boundary

The official [execution environment documentation](https://docs.n8n.io/hosting/configuration/environment-variables/executions/) lists saving successful and failed executions as enabled by default and manual execution saving as true. The templates explicitly request none/false for those settings and disable per-node progress saving. That does not remove every execution record, operational metric, log, backup or stored workflow definition from an n8n instance.

The official [telemetry controls](https://docs.n8n.io/hosting/securing/telemetry-opt-out/) state that instance diagnostic telemetry is enabled by default and can be disabled by an administrator using `N8N_DIAGNOSTICS_ENABLED=false`. Template JSON cannot apply an environment setting. These workflows contain no telemetry nodes and do not assert that their host or contacted service is anonymous or has no logs.

## What was and was not checked

Checked: public catalogue documentation; one catalogue's provider code; existing public listing examples; official node and settings definitions; local JSON and graph structure; fixed public destinations; the supplied RSS publisher and historical API subset.

Not performed: native n8n import or execution, requests from these workflows to the nudisco services, runtime timeout/redirect tests, live API schema comparison, catalogue submissions, new external listings, or changes to any n8n instance. A fixture or structural check must never be described as a successful real n8n run.

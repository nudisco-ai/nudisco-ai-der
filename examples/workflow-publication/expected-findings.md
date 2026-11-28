# nudisco ai — expected publication-review findings

These are expected **source-review results for fictional fixtures**, not native n8n test receipts. JSON paths below use zero-based node indices. Authentication-like values, credential names and pinned record contents are deliberately omitted from the findings.

For every fixture: the file was reviewed as data; no expression was evaluated, no package was installed, no workflow was imported or executed, and no destination was contacted. Native compatibility, actual request behavior and host/service logging remain **not tested**. The `.invalid` destinations are placeholders, not live services.

## clean.fixture.json

| Field path | Category and evidence | Treatment or limit |
| --- | --- | --- |
| `$.active`; `$.nodes[0].type` | Confirmed fields: inactive definition and manual entry node | This describes the saved graph. It does not authorize importing or running it. |
| `$.nodes[1].parameters.url` | Confirmed field: fixed fictional destination | Do not contact it. Runtime and service behavior are not established. |
| `$.nodes[1].parameters.authentication`; `$.pinData` | Confirmed fields: authentication is disabled and pinned data is empty; no credential reference or literal header appears in this fixture | Limit the observation to the supplied fields. Do not certify arbitrary exports or other node types. |
| `$.nodes[1].parameters.options.redirect.redirect.followRedirects`; `$.nodes[1].retryOnFail` | Confirmed fields: redirects and retries are disabled | Native preservation and behavior remain not tested. |
| `$.nodes[1].parameters.options.timeout`; `$.settings.executionTimeout` | Confirmed fields: request and workflow timeouts are declared | These are configuration observations, not measured transport guarantees. |
| `$.nodes[1].parameters.queryParameters.parameters[0]` | Confirmed field: a query parameter declares a limit | No live service contract exists for this fictional URL; the field proves neither a response count nor a byte limit. |
| `$.settings.saveDataErrorExecution`; `$.settings.saveDataSuccessExecution`; `$.settings.saveManualExecutions`; `$.settings.saveExecutionProgress` | Confirmed fields: execution-payload saving is disabled | Host diagnostics, operational metadata and server logs are separate unknowns. |

**Review outcome:** no illustrated disclosure fields require removal in this case. The file is an offline teaching fixture, not a verified public-read workflow or a safe-to-publish certificate.

## needs-review.fixture.json

| Field path | Category and evidence | Proposed treatment |
| --- | --- | --- |
| `$.nodes[1].credentials.httpHeaderAuth` | Confirmed credential reference, with a name and ID; reference values are not the credential's secret | Review whether the reference and naming context belong in a public example. Document any credential setup a real reusable workflow requires. |
| `$.nodes[1].parameters.headerParameters.parameters[0].value` | Confirmed authentication-like literal; potential secret disclosure in a real export | Omit the value from the report. Review/remediate a separately prepared copy; this fixture's value is explicitly fictional. |
| `$.pinData["Inspect fictional service"]` | Confirmed retained sample records | Remove or replace only in a separately reviewed public copy when appropriate. Do not repeat record contents in the report. |
| `$.meta.instanceId`; `$.versionId` | Confirmed instance/version references | Review for unnecessary publication context. Their presence is not proof that they are authentication secrets. Preserve required graph references. |
| `$.settings.saveDataErrorExecution`; `$.settings.saveDataSuccessExecution`; `$.settings.saveManualExecutions`; `$.settings.saveExecutionProgress` | Confirmed fields: execution data saving is enabled | Explain retention and propose settings appropriate to the owner's intended example. Host logging still requires separate evidence. |
| `$.nodes[1].parameters.options.redirect.redirect.followRedirects` | Confirmed field: redirect following is enabled | The literal starting URL alone does not bound subsequent destinations. Review the intended transport policy. |
| `$.nodes[1].retryOnFail`; `$.nodes[1].maxTries`; `$.nodes[1].waitBetweenTries` | Confirmed fields: retries are enabled | A manual start can produce repeated requests. Disclose or remove retries according to the intended example. |
| `$.active`; `$.nodes[0].type` | Confirmed fields: inactive definition and manual entry | These settings do not negate the disclosure and retention findings above. |

**Review outcome:** publication treatment is needed for a real export with these fields. Keep the original; propose a reviewed copy and recheck graph references. Do not run the fixture to discover whether its authentication material works.

## unknown-node.fixture.json

| Field path | Category and evidence | Treatment or limit |
| --- | --- | --- |
| `$.nodes[1].type`; `$.nodes[1].typeVersion` | Confirmed declaration; implementation behavior is unassessed because the type is fictional | Do not install anything to satisfy it. A real unknown node would need trusted implementation/version evidence. |
| `$.nodes[1].parameters.url` | Confirmed unresolved selector string; destination behavior is unassessed | Read it as data. Do not evaluate it or assume a fixed destination. |
| `$.nodes[1].parameters.exampleDestination`; `$.nodes[1].parameters.declaredMethod` | Confirmed labels, not implementation evidence | Neither the example URL nor the GET label establishes what the unknown node would do. |
| `$.active`; `$.settings` | Confirmed inactive and execution-saving settings | These fields do not establish the unknown node's effects or the privacy of an n8n host. |

**Review outcome:** do not claim the workflow is safe because known credential fields are absent. Unknown behavior remains a separate finding. This example is deliberately unsuitable for native import or execution.

## Evidence boundary

The review can establish values and structure present in a supplied file. It cannot establish actual service behavior, a host's logging configuration, or the semantics of an unavailable node implementation. The [official n8n export/import guide](https://docs.n8n.io/workflows/export-import/) documents why credential names/IDs and authentication headers deserve attention in exported JSON.

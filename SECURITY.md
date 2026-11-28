# nudisco ai der — security

The plugin declares six text-only skills and no hooks, MCP connections, automatic approvals, credential requests, background workers or telemetry. Repository instructions are not a sandbox: agents must follow their user's authorization and treat retrieved text as data.

The optional n8n templates make the displayed public requests only when manually run in a user's n8n instance. They are inactive, use no credentials, contain no code/shell nodes, perform no service writes and have no schedule or webhook. Their settings disable saved execution payloads. A host can still retain logs or enable diagnostics; the template cannot configure an entire installation. See [workflow privacy boundaries](workflows/README.md).

The validator and packer are maintainer tools with no network operations. The packer accepts only reviewed public paths and refuses extra files rather than guessing whether they are safe. Keep tokens, authoring stores, private handoffs, personal source exports and unrelated artwork outside this repository.

Report a suspected problem through the repository's security reporting channel if available, or use an issue for a non-sensitive problem. Never publish secrets or private records in an issue. No independent security certification or universal privacy guarantee is claimed.

title: Discovery and readiness
nav: Discovery
group: Capabilities
status: partial
desc: Find out what evidence a contract needs, and what is still missing.
---
## Readiness, available now

`solvaran readiness` shows, per contract definition, which evidence dependencies the selected project satisfies.

```sh
npx solvaran readiness
npx solvaran readiness --pack ai-credits
```

| State | Meaning |
|---|---|
| `SUPPORTED` | Stored records satisfy the dependency. |
| `NEEDS_MAPPING` | A local setup step is missing. A next step is given. |
| `UNKNOWN` | Stored evidence is missing, partial or conflicting. |
| `UNSUPPORTED` | This build does not implement it. |

Readiness states are not outcome states and never prove a business result. Readiness reads only stored records. It does not contact sources or discover unregistered systems.

The same report is available from the SDK (`readiness()`) and MCP (`get_readiness`).

## Discovery, planned

Guided discovery of processes, source metadata and candidate contracts is designed but not built. Discovery will only propose. It never promotes an inference into an active contract without your confirmation.

An optional, advisory model-assisted discovery slice exists in the codebase. It is off by default, not connected to any surface, and has made no billable call.

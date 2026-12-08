title: Outcome Preflight
nav: Preflight
group: Capabilities
status: planned
desc: Check a proposed business action against your contracts before it runs.
---
> Outcome Preflight is planned. Nothing on this page is built yet, and there are no commands or endpoints to use.

## The idea

Before an action runs, such as granting credits or issuing a refund, Preflight evaluates it against your contracts and current evidence and returns a decision:

| Decision | Meaning |
|---|---|
| `ALLOW` | Eligible under the stated rules. |
| `BLOCK` | A proven violation. |
| `REVIEW` | Needs a human decision. |
| `INDETERMINATE` | Evidence is missing, conflicting, stale or unsupported. |

`UNKNOWN` is never passed as proof of safety. A decision is not proof that the action will run correctly, and your own system enforces it.

## Planned stages

1. A local deterministic evaluator in shadow mode.
2. Contract checks in CI/CD before merge or deploy.
3. Business action checks enforced by your own systems.
4. Hosted decisions in Cloud, once latency and availability are measured.

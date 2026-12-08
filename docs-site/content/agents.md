title: Agent Outcome Intelligence
nav: Agents
group: Capabilities
status: planned
desc: Verify that agent actions produced the business result they claimed.
---
> Agent Outcome Intelligence is planned. Today, agents can read outcomes and evidence through the read-only [MCP server](/mcp/).

## The idea

An agent saying it succeeded is not proof. Solvaran will check agent actions the same way it checks any business event: against contracts, with independent evidence of the actual effect.

Planned building blocks:

- Typed action intents bound to an authenticated identity, scope and policy version.
- Preflight decisions before execution, enforced by your own runtime.
- Independent verification of the actual effect.
- Centralized agent governance in Cloud.

No live enforcement exists until the production safety gates are met.

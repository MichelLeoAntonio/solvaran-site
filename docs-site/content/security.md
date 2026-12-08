title: Security
nav: Security
group: Operate
status: prerelease
desc: How the current build limits access, network use and side effects.
---
## Design in the current build

- **Local first.** Evaluation needs no network, hosted service, AI or customer credentials.
- **Read-only surfaces.** The SDK and MCP server open the project read-only and cannot write evaluation state.
- **Loopback dashboard.** The dashboard binds to the local machine only and applies no migrations.
- **No executable contracts.** Packs are declarative data. Solvaran never runs code from a pack.
- **No production writes.** Recovery execution against real systems is not supported.
- **Redacted export.** Exports and SDK responses pseudonymize source identifiers.

## What we do not claim

Solvaran holds no security certification, and no uptime or availability guarantee is offered. Cloud security controls will be documented when Cloud launches.

## Reporting a vulnerability

See [responsible disclosure](https://solvaran.com/disclosure/).

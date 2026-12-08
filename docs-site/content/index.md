title: Solvaran documentation
nav: Overview
group: Start
status: prerelease
desc: Business Outcome Infrastructure. Check that the business results you expect actually followed the events that should cause them.
---
Solvaran checks whether expected business results followed recorded business events. A payment should lead to an activated subscription. A purchase should lead to granted credits. An order should be fulfilled. Solvaran records the evidence, decides each obligation deterministically, and says `UNKNOWN` when the evidence cannot decide it.

> Solvaran is pre-release. The package and the source repository are not public yet, and the open-source license has not been selected. Pages show the status of what they describe: **Pre-release build** means it exists in the current build, pending independent acceptance. **Planned** means it is designed and not built.

## Start here

- [Quickstart](/quickstart/): from an empty directory to a first finding, using synthetic data.
- [Installation](/installation/): requirements and install paths.
- [Concepts](/concepts/): obligations, contracts, evidence, coverage and `UNKNOWN`.

## Two ways to run Solvaran

| | Community | Solvaran Cloud |
|---|---|---|
| Who runs it | You, on your own infrastructure | Solvaran |
| Account | Not required | GitHub sign-in |
| Engine | Deterministic outcome engine | The same engine |
| Status | Pre-release build | Planned, opens at launch |

Read more on [Community](/community/) and [Cloud](/cloud/).

## The eight capabilities

| Capability | Status today |
|---|---|
| [Post-Fix Verification](/post-fix-verification/) | Pre-release build, local |
| [Historical Impact Intelligence](/historical-impact/) | Pre-release build, local, basic |
| Cross-System Outcome Graph | Pre-release build, bounded local evidence graph |
| [Verified Recovery](/recovery/) | Read-only previews and a synthetic lab. Execution is not supported. |
| [Outcome Contracts](/outcome-contracts/) | Pre-release build, local |
| [Agent Outcome Intelligence](/agents/) | Planned |
| Continuous Business Assurance | Partial: repeated read-only syncs you run yourself |
| [Outcome Preflight](/preflight/) | Planned |

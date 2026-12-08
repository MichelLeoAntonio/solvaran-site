title: SDK
nav: SDK
group: Build
status: prerelease
desc: A typed, read-only TypeScript SDK over a local project.
---
The SDK is exported from `@solvaran/core` and reads an existing local project. It never writes evaluation state.

```ts
import { openSolvaranProject } from '@solvaran/core';

const { sdk, close } = openSolvaranProject('./.solvaran/project.sqlite');
try {
  const unresolved = sdk.listUnresolved({ limit: 20 });
  const readiness = sdk.readiness();
} finally {
  close();
}
```

Responses use the versioned envelope `silentleak.sdk/6`. Errors are `SolvaranError` with a stable `code`.

## Methods

| Method | Returns |
|---|---|
| `summary()` | Project summary |
| `sourceHealth()` | Source health |
| `listOutcomes(options)` / `listUnresolved(options)` | Paged findings |
| `getOutcome(outcomeId)` | One finding |
| `outcomeTimeline(outcomeId, limit)` | State and evidence history |
| `impact(options)` | Historical impact |
| `listPreviews(options)` / `getRecoveryPreview(outcomeId, previewId)` | Read-only recovery previews |
| `readiness({ packId })` | Readiness report |
| `listRunOutcomes(runId, options)` / `getRunOutcomeEvidence(runId, outcomeId)` | Findings and evidence of one evaluation run |
| `listIncidents()` / `getIncidentSummary(id)` / `listIncidentOutcomes(id, options)` / `getIncidentItemEvidence(id, itemId)` | Post-Fix Verification |

Source identifiers are pseudonymized per response. Run `solvaran db migrate` before opening a project created by an older build.

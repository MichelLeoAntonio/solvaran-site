title: Verified Recovery
nav: Recovery
group: Capabilities
status: partial
desc: Know exactly what needs restoring, and verify that it was restored.
---
## Available now: read-only previews

```sh
npx solvaran backfill --preview
npx solvaran backfill list --status active
```

A recovery preview lists what would need to be restored for proven unresolved items. Nothing is executed. Previews become stale when evidence changes.

## Synthetic Recovery Lab

The `solvaran lab` commands run an isolated, synthetic recovery workflow: plan, explicit human approval, execution against a dedicated synthetic fixture, and independent re-observation. It never touches real systems.

## Not supported

Recovery execution against real systems is not supported in this build. Readiness reports it as `UNSUPPORTED`. Managed and policy-approved recovery are planned, and will require explicit authorization, supported integrations and independent production safety acceptance.

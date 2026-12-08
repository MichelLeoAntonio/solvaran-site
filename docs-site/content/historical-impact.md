title: Historical Impact
nav: Historical Impact
group: Capabilities
status: prerelease
desc: Find past obligations that were missed, late or partial.
---
Historical impact looks back over stored evidence to find business outcomes that application fixes alone did not repair.

```sh
npx solvaran evaluate --as-of 2025-03-31T00:00:00Z
npx solvaran impact --as-of-from 2025-03-01T00:00:00Z --as-of-to 2025-03-31T00:00:00Z
npx solvaran unresolved
```

Queries filter by evaluation `asOf` time (`--as-of-from`, `--as-of-to`) and by wall-clock evaluation time (`--evaluated-from`, `--evaluated-to`). Exposure is summed per currency, never converted.

## Planned

Advanced impact intelligence, deployment correlation and incident investigation views are planned for Cloud. Deployment correlation will show correlation, not proof of cause.

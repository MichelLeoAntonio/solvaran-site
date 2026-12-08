title: Post-Fix Verification
nav: Post-Fix Verification
group: Capabilities
status: prerelease
desc: After a fix, verify which affected business outcomes actually recovered.
---
A deployed fix shows that the code changed. It does not show that the customers who were affected got what they paid for. Post-Fix Verification records an incident baseline, then checks current evidence against it.

## Walkthrough

```sh
P="--project ./shop"
npx solvaran incident open --pack digital-fulfilment@1.1.0 --definitions payment-to-fulfilment \
  --from 2025-03-01T08:00:00Z --to 2025-03-01T12:00:00Z --as-of 2025-03-01T13:00:00Z --fixed-at 2025-03-01T12:30:00Z $P
npx solvaran incident show <incident-id> $P
npx solvaran incident preview <incident-id> $P
# import the re-delivered evidence and coverage, then:
npx solvaran incident verify <incident-id> --as-of 2025-03-01T16:00:00Z $P
npx solvaran incident affected <incident-id> --transition resolved_after_baseline $P
```

## Rules

- The fix time is an operator label. It never changes a category.
- An item counts as verified only when a completion first observed after the baseline cutoff resolves it.
- `UNKNOWN` items stay indeterminate, with a fixed next action.
- Exposure is reported per currency.

Run `pnpm demo:phase10b` in a checkout for a complete synthetic journey.

title: Integrations
nav: Integrations
group: Build
status: prerelease
desc: Bring evidence in through generic events, supported exports and read-only syncs.
---
Solvaran does not require any specific vendor. Any system that can export events can be used through the generic path.

## Generic events

```sh
npx solvaran source add billing --events payment.succeeded --binding local
npx solvaran events import billing events.json
```

`events.json` is a JSON array:

```json
[
  { "id": "evt_001", "type": "payment.succeeded", "occurredAt": "2025-03-01T09:00:00Z", "data": {} }
]
```

`data` holds the fields your contract correlates on. Import is idempotent. Event IDs are deduplicated per source, and conflicting payloads are kept as separate observations.

## Coverage

```sh
npx solvaran coverage import coverage.json
```

```json
{
  "coverageId": "billing-activations-2025-03",
  "sourceId": "subscription-ops",
  "eventType": "subscription.activated",
  "startsAt": "2025-03-01T00:00:00Z",
  "endsAt": "2025-03-02T00:00:00Z",
  "status": "complete",
  "knownGaps": [],
  "provenance": { "kind": "caller_declared", "description": "Reviewed export" }
}
```

## Supported exports

`solvaran import stripe <export.json>` and `solvaran import app <export.json|export.csv>` normalize supported rows from local export files. They make no network or database connections.

## Read-only syncs

`solvaran sync stripe once` and `solvaran sync postgres once` run a bounded read-only sync. The `watch` variants repeat until stopped. `solvaran sync runs` shows run status and checkpoints. These readers are implemented but not yet validated against live customer accounts. Connection settings will be documented at release.

## Not available

No trusted connector is implemented, so connector-verified coverage is rejected. Managed integrations, webhooks and CI/CD contract checks are planned.

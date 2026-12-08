title: Outcome Contracts
nav: Outcome Contracts
group: Capabilities
status: prerelease
desc: Declarative, versioned rules for what must follow a business event, and by when.
---
An Outcome Contract states what must happen after a business event. In the current build, contracts are distributed as **packs**: declarative JSON with one or more definitions. Packs contain no executable code.

## Built-in packs

| Pack | Covers |
|---|---|
| `subscription` | A successful payment should activate a subscription. |
| `ai-credits` | A credit purchase should grant the purchased quantity. |
| `digital-fulfilment` | A paid order should be fulfilled. |

## Install and validate

```sh
npx solvaran packs install subscription
npx solvaran packs list
npx solvaran packs validate ./my-pack.json
```

Each install creates an immutable release. Evaluations record exactly which release they used, and earlier releases are retained.

## Correlation scope

Sources declare the correlation scope they belong to:

```sh
npx solvaran source add billing --events payment.succeeded --binding local
```

The built-in packs correlate within `bindingId`. An event without a `bindingId` is attributed to its source's binding only when that source has exactly one declared binding. Otherwise the obligation stays `UNKNOWN`.

## Planned

A visual Contract Studio, historical contract simulation, contract impact diffs and approval workflows are designed but not built.

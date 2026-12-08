title: Concepts
nav: Concepts
group: Learn
status: prerelease
desc: Business Outcome Infrastructure in five ideas: events, obligations, contracts, coverage and UNKNOWN.
---
Fixing your code is not the same as fixing your business. Solvaran checks the business result itself.

## Events

A recorded fact from one of your systems, such as `payment.succeeded` or `credits.granted`. Each event has an `id`, a `type`, an `occurredAt` time and `data`. Events belong to a registered **source**, and event IDs are deduplicated per source. Conflicting payloads are kept as separate observations, never silently merged.

## Obligations

A trigger event opens an obligation: something that must follow, within a deadline. A purchase obliges a credit grant within 15 minutes. The completion event closes it.

## Outcome Contracts

The declarative rules that define obligations: which event opens one, which event closes it, how they correlate, the deadline and, for quantity rules, the expected amount. Contracts are versioned and installed as immutable releases. See [Outcome Contracts](/outcome-contracts/).

## Coverage

A declaration of which events a source has fully delivered for a time window. It records `status` (`complete`, `partial`, `missing` or `conflicting`), known gaps and provenance. Coverage is what allows Solvaran to conclude that something is missing. Caller-declared coverage is recorded as an assertion, not independent proof.

## Findings

Each evaluated obligation gets a state:

| State | Meaning |
|---|---|
| `COMPLETE` | The completion arrived in time. |
| `LATE_COMPLETE` | It arrived after the deadline. |
| `OVERDUE` | The deadline passed and complete coverage shows no completion. |
| `PARTIAL` | A quantity rule was only partly met. |
| `DUPLICATE` | More was completed than expected. |
| `UNKNOWN` | The evidence cannot decide it. |

## UNKNOWN is an answer

When evidence is missing, partial, conflicting or unscoped, Solvaran says `UNKNOWN` instead of guessing. It never invents a scope or treats absence as proof. Time is explicit: every evaluation records the `asOf` time and the evidence cutoff it used.

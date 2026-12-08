# Commercial catalog

`catalog.json` is the single source for Solvaran plans, prices, billing intervals, provisional allowances, feature identifiers and per-plan availability states. The pricing page design (`design/billing/build.py`) reads it; nothing else should restate prices or entitlements.

Status: proposed packaging (2026-12-08). Prices and allowances are planning values, not live offers. Cloud is not launched, so every Cloud entitlement is a target. Platform is a future tier and is intentionally absent. Server-side entitlement enforcement belongs in the product, not here.

Cell states: `self` Self-hosted, `managed` Managed, `inc` Included, `basic` Basic, `adv` Advanced, `planned` Planned, `no` Not included, `gated` subject to supported integrations and production safety acceptance, `na` not applicable, `unl` no artificial limit, `own` managed by you. A Community `self` means the capability exists in the current pre-release build; `planned` means it is designed but not built.

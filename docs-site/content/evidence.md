title: Evidence and the Truth Ledger
nav: Evidence
group: Capabilities
status: partial
desc: What was observed, by whom, over which window, and what was concluded from it.
---
Every conclusion in Solvaran can be traced to the evidence it used.

## Available now

- **Ledger:** `solvaran ledger` lists stored observations per source and time range.
- **Coverage provenance:** each coverage record keeps its provenance, such as `caller_declared` or `imported`.
- **Timelines:** `solvaran timeline <outcome-id>` shows a finding's state and evidence history.
- **Evidence graph:** a bounded graph linking events, obligations and findings, shown in the local dashboard.
- **Export:** `solvaran ops export <outcome-id>` exports one redacted outcome.
- **Backup:** `solvaran db backup <new-file>` and `solvaran db restore` create and verify non-overwriting backups.
- **Retention plan:** `solvaran ops retention-plan` writes a dry-run manifest. It never deletes data.

## Principles

- Conflicting observations are kept, not merged.
- Absence is never treated as proof without covering evidence.
- Earlier conclusions are not rewritten. New evidence produces new records.

## Planned

The full Truth Ledger, with an interactive evidence timeline, AI decision history and re-verifiable before and after reports, is planned for Cloud.

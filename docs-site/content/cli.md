title: CLI reference
nav: CLI
group: Build
status: prerelease
desc: Commands of the solvaran CLI in the current pre-release build.
---
Run `solvaran <command>` from an installed package, or `pnpm solvaran <command>` in a checkout. Add `--json` for machine-readable output. Select a project with `--project <directory-or-database-file>` or `SOLVARAN_PROJECT`; the default is `./.solvaran/project.sqlite`.

## Projects and setup

| Command | Purpose |
|---|---|
| `init [name]` | Create a local project database and apply migrations |
| `quickstart [--pack <id>] [--project <new-dir>]` | Create a new synthetic project and run the setup steps to a first finding |
| `readiness [--pack <id>]` | Evidence-dependency report with next steps |
| `source add <id> --events <types> [--binding <id>]` | Register a source, its event types and its correlation scope |
| `source declare-binding <id> <binding>` / `source list` | Declare a binding, list sources |
| `packs install <id-or-file>` / `packs list` / `packs validate [file]` | Install and validate contract packs |
| `db status` / `db migrate` | Show migrations and sizes, apply pending migrations |
| `db backup <new-file>` / `db restore <backup-file> --project <new-destination>` | Non-overwriting backup and restore |

## Evidence

| Command | Purpose |
|---|---|
| `events import <source> <file.json>` | Import event records idempotently |
| `coverage import <coverage.json>` / `coverage list` | Record and list source coverage |
| `import stripe <export.json>` / `import app <file>` | Import supported local exports |
| `imports list` | Inspect import manifests |
| `sync stripe once` / `sync postgres once` | Bounded read-only sync |
| `sync stripe watch` / `sync postgres watch` | Repeat syncs until stopped (`--poll-ms`) |
| `sync runs` | Sync run status and checkpoints |
| `ledger [--source id] [--from ISO] [--to ISO]` | Inspect stored observations |

## Evaluation and findings

| Command | Purpose |
|---|---|
| `evaluate [--pack id@version] [--as-of ISO] [--from ISO] [--to ISO] [--summary]` | Run and persist an evaluation |
| `impact` / `unresolved` | Query findings by `--as-of-from`, `--as-of-to`, `--evaluated-from`, `--evaluated-to` |
| `timeline <outcome-id>` | A finding's state and evidence history |
| `report [--json]` | Incident summary |

## Post-Fix Verification

| Command | Purpose |
|---|---|
| `incident open --pack <id@release> --definitions <ids> --from ISO --to ISO` | Record an incident and its baseline |
| `incident verify <incident-id> [--as-of ISO]` | Compare current evidence with the baseline |
| `incident preview <incident-id>` | Previews for proven unresolved items |
| `incident list` / `incident show <id>` / `incident affected <id>` | Read incidents and affected items |

## Recovery and operations

| Command | Purpose |
|---|---|
| `backfill --preview [--as-of ISO]` / `backfill list` | Read-only recovery previews |
| `lab start` / `lab plan` / `lab approve` / `lab execute` / `lab reobserve` | Synthetic Recovery Lab only |
| `dashboard --project <existing.sqlite>` | Loopback-only read-only dashboard |
| `mcp --project <existing.sqlite>` | Local read-only MCP server |
| `ops inventory` / `ops retention-plan` / `ops export <outcome-id>` | Inventory, dry-run retention manifest, redacted export |

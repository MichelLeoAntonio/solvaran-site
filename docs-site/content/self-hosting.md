title: Self-hosting
nav: Self-hosting
group: Operate
status: prerelease
desc: Storage, migrations, backups and the dashboard for Community.
---
## Storage

Each project is one SQLite database, by default `./.solvaran/project.sqlite`. Select another with `--project` or `SOLVARAN_PROJECT`. PostgreSQL is supported for specific capabilities, such as the read-only PostgreSQL source reader. Full PostgreSQL storage parity is in progress.

## Migrations

```sh
npx solvaran db status
npx solvaran db migrate
```

The SDK, MCP server and dashboard never migrate a database themselves. Run `db migrate` first.

## Backups

```sh
npx solvaran db backup ./backups/project-2025-03-01.sqlite
npx solvaran db restore ./backups/project-2025-03-01.sqlite --project ./restored
```

Backups never overwrite an existing file. Restore writes to a new destination.

## Dashboard

```sh
npx solvaran dashboard --project ./.solvaran/project.sqlite
```

The dashboard is read-only and listens on the local machine only.

## Continuous checks

`solvaran sync stripe watch` and `solvaran sync postgres watch` repeat bounded read-only syncs until stopped. Scheduling them is up to you.

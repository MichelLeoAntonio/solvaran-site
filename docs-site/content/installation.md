title: Installation
nav: Installation
group: Start
status: prerelease
desc: Requirements and install paths for the current pre-release build.
---
> There is no public install path yet. The package is private and not published, and the repository is not public. This page describes how the current build is installed so the steps are ready at release.

## Requirements

- Node.js 22 LTS, or another supported Node.js release with a compatible `better-sqlite3` binary.
- pnpm 10 or later, for a checkout.
- No AI service, hosted service or external credentials.

## From a package tarball

```sh
npm install ./solvaran-core-0.1.0.tgz
npx solvaran quickstart
```

The package provides the `solvaran` CLI and the `solvaran-mcp` server. Built-in contract packs ship with the package.

## From a checkout

```sh
pnpm install --frozen-lockfile
pnpm build
node dist/cli.js db status
```

During development you can also run commands without building: `pnpm exec tsx src/cli.ts <command>`.

## Names

The product, package and commands are named Solvaran: package `@solvaran/core`, CLI `solvaran`, MCP server `solvaran-mcp`, project directory `.solvaran/` and environment variables `SOLVARAN_*`. The earlier names `outcome`, `silentleak-mcp`, `.outcome/` and `OUTCOME_*` keep working as deprecated aliases.

## Planned

A public npm package, `npx solvaran scan` for account-free local discovery, and published release notes are planned. None of them exists yet.

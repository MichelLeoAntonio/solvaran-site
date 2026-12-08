title: MCP server
nav: MCP
group: Build
status: prerelease
desc: A local, read-only MCP server so agents can read outcomes and evidence.
---
`solvaran-mcp` is a local stdio MCP server. It opens one existing project database read-only, and refuses to create or migrate a project.

```sh
solvaran-mcp --project /absolute/path/to/project.sqlite
```

From a checkout, after `pnpm build`:

```sh
node dist/mcp-server.js --project /absolute/path/to/project.sqlite
```

## Claude Code

```sh
claude mcp add --transport stdio solvaran -- node /path/to/dist/mcp-server.js --project /path/to/project.sqlite
```

## Editor configuration

```json
{
  "servers": {
    "solvaran": {
      "type": "stdio",
      "command": "node",
      "args": ["/path/to/dist/mcp-server.js", "--project", "/path/to/project.sqlite"]
    }
  }
}
```

## Tools

Tools include `get_project_summary`, `list_unresolved_outcomes`, `get_outcome`, `get_source_health`, `get_recovery_preview`, `get_outcome_timeline`, `get_readiness`, `get_incident_summary` and `get_incident_item_evidence`. All tools are read-only. MCP never grants permission to act on your systems.

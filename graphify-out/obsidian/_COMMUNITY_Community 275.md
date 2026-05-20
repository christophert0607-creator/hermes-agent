---
type: community
cohesion: 0.16
members: 17
---

# Community 275

**Cohesion:** 0.16 - loosely connected
**Members:** 17 nodes

## Members
- [[.test_interval_throttle_skips_check()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/cli/test_cli_mcp_config_watch.py
- [[.test_missing_config_file_does_not_crash()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/cli/test_cli_mcp_config_watch.py
- [[.test_mtime_change_with_same_mcp_servers_does_not_reload()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/cli/test_cli_mcp_config_watch.py
- [[.test_new_mcp_server_triggers_reload()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/cli/test_cli_mcp_config_watch.py
- [[.test_no_change_does_not_reload()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/cli/test_cli_mcp_config_watch.py
- [[.test_removed_mcp_server_triggers_reload()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/cli/test_cli_mcp_config_watch.py
- [[Adding a new MCP server to config triggers auto-reload.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/cli/test_cli_mcp_config_watch.py
- [[Create a minimal HermesCLI instance with mocked config.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/cli/test_cli_mcp_config_watch.py
- [[If called within CONFIG_WATCH_INTERVAL, stat() is skipped.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/cli/test_cli_mcp_config_watch.py
- [[If config.yaml doesn't exist, _check_config_mcp_changes is a no-op.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/cli/test_cli_mcp_config_watch.py
- [[If file mtime changes but mcp_servers is identical, no reload.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/cli/test_cli_mcp_config_watch.py
- [[If mtime and mcp_servers unchanged, _reload_mcp is NOT called.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/cli/test_cli_mcp_config_watch.py
- [[Removing an MCP server from config triggers auto-reload.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/cli/test_cli_mcp_config_watch.py
- [[TestMCPConfigWatch]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/cli/test_cli_mcp_config_watch.py
- [[Tests for automatic MCP reload when config.yaml mcp_servers section changes.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/cli/test_cli_mcp_config_watch.py
- [[_make_cli()_8]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/cli/test_cli_mcp_config_watch.py
- [[test_cli_mcp_config_watch.py]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/cli/test_cli_mcp_config_watch.py

## Live Query (requires Dataview plugin)

```dataview
TABLE source_file, type FROM #community/Community_275
SORT file.name ASC
```

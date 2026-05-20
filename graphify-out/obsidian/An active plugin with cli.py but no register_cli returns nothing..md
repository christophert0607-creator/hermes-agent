---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_plugin_cli_registration.py"
type: "rationale"
community: "Community 14"
location: "L150"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_14
---

# An active plugin with cli.py but no register_cli returns nothing.

## Connections
- [[.test_skips_plugin_without_register_cli()]] - `rationale_for` [EXTRACTED]
- [[PluginContext]] - `uses` [INFERRED]
- [[PluginManager]] - `uses` [INFERRED]
- [[PluginManifest]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_14
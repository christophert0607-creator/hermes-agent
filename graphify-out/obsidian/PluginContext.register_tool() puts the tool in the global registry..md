---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_plugins.py"
type: "rationale"
community: "Community 14"
location: "L321"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_14
---

# PluginContext.register_tool() puts the tool in the global registry.

## Connections
- [[.test_register_tool_adds_to_registry()]] - `rationale_for` [EXTRACTED]
- [[LoadedPlugin]] - `uses` [INFERRED]
- [[PluginContext]] - `uses` [INFERRED]
- [[PluginManager]] - `uses` [INFERRED]
- [[PluginManifest]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_14
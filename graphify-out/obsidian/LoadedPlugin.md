---
source_file: "/home/tsukii0607/.hermes/hermes-agent/hermes_cli/plugins.py"
type: "code"
community: "Community 14"
location: "L109"
tags:
  - graphify/code
  - graphify/INFERRED
  - community/Community_14
---

# LoadedPlugin

## Connections
- [[NOTE TestPluginCommands removed – register_command() was never implemented]] - `uses` [INFERRED]
- [[._load_plugin()]] - `calls` [INFERRED]
- [[.discover_and_load()]] - `calls` [INFERRED]
- [[A hook callback that raises does NOT crash the caller.]] - `uses` [INFERRED]
- [[Calling discover_and_load() twice does not duplicate plugins.]] - `uses` [INFERRED]
- [[ContextEngine_1]] - `uses` [INFERRED]
- [[Create a minimal plugin directory with plugin.yaml + __init__.py.]] - `uses` [INFERRED]
- [[Create a plugin that returns a specific value from pre_llm_call.]] - `uses` [INFERRED]
- [[Directories without plugin.yaml are silently skipped.]] - `uses` [INFERRED]
- [[Directory plugins are importable under hermes_plugins.name.]] - `uses` [INFERRED]
- [[Empty manager returns empty list.]] - `uses` [INFERRED]
- [[Entry-point based plugins are discovered (mocked).]] - `uses` [INFERRED]
- [[Multiple plugins returning context are all collected.]] - `uses` [INFERRED]
- [[Plain string returns are collected as-is (routing treats them as user_message).]] - `uses` [INFERRED]
- [[Plugin dir without __init__.py records an error.]] - `uses` [INFERRED]
- [[Plugin returning a context dict is collected by invoke_hook.]] - `uses` [INFERRED]
- [[Plugin tools are included when their toolset is in enabled_toolsets.]] - `uses` [INFERRED]
- [[Plugin without register() function records an error.]] - `uses` [INFERRED]
- [[Plugin-registered tools appear in get_tool_definitions().]] - `uses` [INFERRED]
- [[PluginContext.register_tool() puts the tool in the global registry.]] - `uses` [INFERRED]
- [[Plugins in ..hermesplugins are discovered.]] - `uses` [INFERRED]
- [[Plugins in ~.hermesplugins are discovered.]] - `uses` [INFERRED]
- [[Project plugins are not discovered unless explicitly enabled.]] - `uses` [INFERRED]
- [[Registered hooks are called on invoke_hook().]] - `uses` [INFERRED]
- [[Registering an unknown hook name logs a warning.]] - `uses` [INFERRED]
- [[Runtime state for a single loaded plugin.]] - `rationale_for` [EXTRACTED]
- [[Simulate the routing logic from run_agent.py.          All plugin context — dict]] - `uses` [INFERRED]
- [[TestPluginContext]] - `uses` [INFERRED]
- [[TestPluginDiscovery]] - `uses` [INFERRED]
- [[TestPluginHooks]] - `uses` [INFERRED]
- [[TestPluginLoading]] - `uses` [INFERRED]
- [[TestPluginManagerList]] - `uses` [INFERRED]
- [[TestPluginToolVisibility]] - `uses` [INFERRED]
- [[TestPreLlmCallTargetRouting]] - `uses` [INFERRED]
- [[Tests for PluginManager.list_plugins().]] - `uses` [INFERRED]
- [[Tests for lifecycle hook registration and invocation.]] - `uses` [INFERRED]
- [[Tests for plugin discovery from directories and entry points.]] - `uses` [INFERRED]
- [[Tests for plugin module loading.]] - `uses` [INFERRED]
- [[Tests for pre_llm_call hook return format with target-aware routing.      The ro]] - `uses` [INFERRED]
- [[Tests for the Hermes plugin system (hermes_cli.plugins).]] - `uses` [INFERRED]
- [[Tests for the PluginContext facade.]] - `uses` [INFERRED]
- [[invoke_hook() collects non-None return values from callbacks.]] - `uses` [INFERRED]
- [[invoke_hook() excludes None returns from the result list.]] - `uses` [INFERRED]
- [[list_plugins() returns info dicts for each discovered plugin.]] - `uses` [INFERRED]
- [[list_plugins() returns results sorted by name.]] - `uses` [INFERRED]
- [[plugins.py]] - `contains` [EXTRACTED]

#graphify/code #graphify/INFERRED #community/Community_14
---
source_file: "/home/tsukii0607/.hermes/hermes-agent/hermes_cli/model_switch.py"
type: "code"
community: "Community 23"
location: "L139"
tags:
  - graphify/code
  - graphify/INFERRED
  - community/Community_23
---

# DirectAlias

## Connections
- [[Alias names are lowercased and stripped.]] - `uses` [INFERRED]
- [[CLI model command should update requested_provider for session persistence.]] - `uses` [INFERRED]
- [[CLI model handler should update requested_provider and explicit fields.]] - `uses` [INFERRED]
- [[Completions filter by typed prefix.]] - `uses` [INFERRED]
- [[Completions include model name and provider in display_meta.]] - `uses` [INFERRED]
- [[DIRECT_ALIASES is populated after _ensure_direct_aliases.]] - `uses` [INFERRED]
- [[Direct aliases load from config.yaml model_aliases section.]] - `uses` [INFERRED]
- [[Direct aliases take priority over models.dev catalog lookup.]] - `uses` [INFERRED]
- [[Edge cases for _load_direct_aliases parsing.]] - `uses` [INFERRED]
- [[Edge cases for fallback OLLAMA_API_KEY logic.]] - `uses` [INFERRED]
- [[Edge cases for resolve_alias.]] - `uses` [INFERRED]
- [[Empty model_aliases dict returns only builtins (if any).]] - `uses` [INFERRED]
- [[Entries missing 'model' key are skipped.]] - `uses` [INFERRED]
- [[Entries with empty model string are skipped.]] - `uses` [INFERRED]
- [[Exact model mapping that bypasses catalog resolution.]] - `rationale_for` [EXTRACTED]
- [[Explicit api_key in fallback config is not overridden by OLLAMA_API_KEY.]] - `uses` [INFERRED]
- [[Fallback with no base_url doesn't crash.]] - `uses` [INFERRED]
- [[Full model names (e.g. 'kimi-k2.5') match via reverse lookup.]] - `uses` [INFERRED]
- [[If load_config raises, _load_direct_aliases returns builtins only.]] - `uses` [INFERRED]
- [[Input with whitespace is stripped before lookup.]] - `uses` [INFERRED]
- [[ModelCapabilities]] - `uses` [INFERRED]
- [[ModelInfo]] - `uses` [INFERRED]
- [[ModelSwitchResult has all required fields for CLI state update.]] - `uses` [INFERRED]
- [[ModelSwitchResult has sensible defaults.]] - `uses` [INFERRED]
- [[ModelSwitchResult supports provider_label for display.]] - `uses` [INFERRED]
- [[NamedTuple]] - `inherits` [EXTRACTED]
- [[Non-dict entry values are skipped.]] - `uses` [INFERRED]
- [[Non-dict model_aliases value is gracefully ignored.]] - `uses` [INFERRED]
- [[OLLAMA_API_KEY should NOT be used for non-ollama endpoints.]] - `uses` [INFERRED]
- [[OLLAMA_API_KEY should not be injected for localhost URLs.]] - `uses` [INFERRED]
- [[Reverse lookup is case-insensitive.]] - `uses` [INFERRED]
- [[SlashCommandCompleter provides model alias completions for model.]] - `uses` [INFERRED]
- [[TestCLIStateUpdate]] - `uses` [INFERRED]
- [[TestDirectAliases]] - `uses` [INFERRED]
- [[TestEnsureDirectAliases]] - `uses` [INFERRED]
- [[TestFallbackBaseUrlPassthrough]] - `uses` [INFERRED]
- [[TestFallbackEdgeCases]] - `uses` [INFERRED]
- [[TestLoadDirectAliasesEdgeCases]] - `uses` [INFERRED]
- [[TestModelSwitchPersistence]] - `uses` [INFERRED]
- [[TestModelTabCompletion]] - `uses` [INFERRED]
- [[TestOllamaCloudCredentials]] - `uses` [INFERRED]
- [[TestResolveAliasEdgeCases]] - `uses` [INFERRED]
- [[TestSwitchModelDirectAliasOverride]] - `uses` [INFERRED]
- [[Tests for Ollama Cloud authentication and model switch fixes.  Covers - OLLAMA]] - `uses` [INFERRED]
- [[Unknown alias not in direct or catalog returns None.]] - `uses` [INFERRED]
- [[Verify fallback_providers config structure supports base_url.]] - `uses` [INFERRED]
- [[When alias has base_url but no api_key, 'no-key-required' is set.]] - `uses` [INFERRED]
- [[When base_url contains ollama.com, OLLAMA_API_KEY is in the candidate chain.]] - `uses` [INFERRED]
- [[When fallback base_url is ollama.com and no api_key, OLLAMA_API_KEY is used.]] - `uses` [INFERRED]
- [[When resolved alias has base_url, switch_model should use it.]] - `uses` [INFERRED]
- [[_ensure_direct_aliases does not reload if already populated.]] - `uses` [INFERRED]
- [[_ensure_direct_aliases lazy-loading behavior.]] - `uses` [INFERRED]
- [[_load_direct_aliases()]] - `calls` [INFERRED]
- [[_model_completions yields direct aliases with model and provider info.]] - `uses` [INFERRED]
- [[_try_activate_fallback should pass base_url from fallback config.]] - `uses` [INFERRED]
- [[model_aliases null in config is handled gracefully.]] - `uses` [INFERRED]
- [[model_switch direct aliases from config.yaml model_aliases.]] - `uses` [INFERRED]
- [[model_switch.py]] - `contains` [EXTRACTED]
- [[runtime_provider should use OLLAMA_API_KEY for ollama.com endpoints.]] - `uses` [INFERRED]
- [[switch_model should use base_url from direct alias.]] - `uses` [INFERRED]

#graphify/code #graphify/INFERRED #community/Community_23
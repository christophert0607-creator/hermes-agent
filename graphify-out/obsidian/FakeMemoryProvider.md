---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_memory_provider.py"
type: "code"
community: "Community 5"
location: "L15"
tags:
  - graphify/code
  - graphify/INFERRED
  - community/Community_5
---

# FakeMemoryProvider

## Connections
- [[.__init__()_66]] - `method` [EXTRACTED]
- [[.get_tool_schemas()_3]] - `method` [EXTRACTED]
- [[.handle_tool_call()_5]] - `method` [EXTRACTED]
- [[.initialize()_1]] - `method` [EXTRACTED]
- [[.is_available()_1]] - `method` [EXTRACTED]
- [[.on_memory_write()_2]] - `method` [EXTRACTED]
- [[.on_pre_compress()_2]] - `method` [EXTRACTED]
- [[.on_session_end()_3]] - `method` [EXTRACTED]
- [[.on_turn_start()_2]] - `method` [EXTRACTED]
- [[.prefetch()_2]] - `method` [EXTRACTED]
- [[.queue_prefetch()_1]] - `method` [EXTRACTED]
- [[.shutdown()_2]] - `method` [EXTRACTED]
- [[.sync_turn()_2]] - `method` [EXTRACTED]
- [[.system_prompt_block()_2]] - `method` [EXTRACTED]
- [[.test_add_provider()]] - `calls` [INFERRED]
- [[.test_builtin_plus_external()]] - `calls` [INFERRED]
- [[.test_concrete_provider_works()]] - `calls` [INFERRED]
- [[.test_default_optional_hooks_are_noop()]] - `calls` [INFERRED]
- [[.test_get_provider_by_name()]] - `calls` [INFERRED]
- [[.test_handle_tool_call_routes_to_provider()]] - `calls` [INFERRED]
- [[.test_handle_tool_call_unknown_returns_error()]] - `calls` [INFERRED]
- [[.test_has_tool_returns_false_for_builtin_tools()]] - `calls` [INFERRED]
- [[.test_has_tool_returns_true_for_provider_tools()]] - `calls` [INFERRED]
- [[.test_initialize_all()]] - `calls` [INFERRED]
- [[.test_multiple_providers_route_to_correct_one()]] - `calls` [INFERRED]
- [[.test_on_pre_compress()]] - `calls` [INFERRED]
- [[.test_on_session_end()]] - `calls` [INFERRED]
- [[.test_on_turn_start()]] - `calls` [INFERRED]
- [[.test_prefetch_failure_doesnt_block()]] - `calls` [INFERRED]
- [[.test_prefetch_merges_results()]] - `calls` [INFERRED]
- [[.test_prefetch_skips_empty()]] - `calls` [INFERRED]
- [[.test_queue_prefetch_all()]] - `calls` [INFERRED]
- [[.test_second_external_rejected()]] - `calls` [INFERRED]
- [[.test_shutdown_all_reverse_order()]] - `calls` [INFERRED]
- [[.test_sync_all()]] - `calls` [INFERRED]
- [[.test_sync_failure_doesnt_block_others()]] - `calls` [INFERRED]
- [[.test_system_prompt_failure_doesnt_block()]] - `calls` [INFERRED]
- [[.test_system_prompt_merges_blocks()]] - `calls` [INFERRED]
- [[.test_system_prompt_skips_empty()]] - `calls` [INFERRED]
- [[.test_tool_name_conflict_first_wins()]] - `calls` [INFERRED]
- [[.test_tool_names_include_all_providers()]] - `calls` [INFERRED]
- [[.test_tool_routing()]] - `calls` [INFERRED]
- [[.test_tool_schemas_collected()]] - `calls` [INFERRED]
- [[MemoryManager]] - `uses` [INFERRED]
- [[MemoryProvider_1]] - `inherits` [EXTRACTED]
- [[MemoryProvider]] - `uses` [INFERRED]
- [[Minimal concrete provider for testing.]] - `rationale_for` [EXTRACTED]
- [[test_memory_provider.py]] - `contains` [EXTRACTED]

#graphify/code #graphify/INFERRED #community/Community_5
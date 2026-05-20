---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_delegate.py"
type: "code"
community: "Community 41"
location: "L35"
tags:
  - graphify/code
  - graphify/INFERRED
  - community/Community_41
---

# _make_mock_parent()

## Connections
- [[.test_active_children_tracking()]] - `calls` [INFERRED]
- [[.test_build_child_agent_assigns_parent_pool_when_shared()]] - `calls` [INFERRED]
- [[.test_build_child_agent_does_not_raise_name_error()]] - `calls` [INFERRED]
- [[.test_child_inherits_parent_print_fn()]] - `calls` [INFERRED]
- [[.test_child_inherits_runtime_credentials()]] - `calls` [INFERRED]
- [[.test_child_uses_thinking_callback_when_progress_callback_available()]] - `calls` [INFERRED]
- [[.test_depth_increments()]] - `calls` [INFERRED]
- [[.test_depth_limit()]] - `calls` [INFERRED]
- [[.test_different_provider_empty_pool_returns_none()]] - `calls` [INFERRED]
- [[.test_different_provider_load_failure_returns_none()]] - `calls` [INFERRED]
- [[.test_different_provider_loads_own_pool()]] - `calls` [INFERRED]
- [[.test_direct_endpoint_does_not_fall_back_to_openrouter_api_key_env()]] - `calls` [INFERRED]
- [[.test_direct_endpoint_falls_back_to_openai_api_key_env()]] - `calls` [INFERRED]
- [[.test_direct_endpoint_uses_configured_base_url_and_api_key()]] - `calls` [INFERRED]
- [[.test_empty_goal()]] - `calls` [INFERRED]
- [[.test_exit_reason_interrupted()]] - `calls` [INFERRED]
- [[.test_exit_reason_max_iterations()]] - `calls` [INFERRED]
- [[.test_global_tool_names_restored_after_child_failure()]] - `calls` [INFERRED]
- [[.test_global_tool_names_restored_after_delegation()]] - `calls` [INFERRED]
- [[.test_heartbeat_includes_child_activity_desc_when_no_tool()]] - `calls` [INFERRED]
- [[.test_heartbeat_stops_after_child_completes()]] - `calls` [INFERRED]
- [[.test_heartbeat_stops_after_child_error()]] - `calls` [INFERRED]
- [[.test_heartbeat_touches_parent_activity_during_child_run()]] - `calls` [INFERRED]
- [[.test_missing_config_keys_inherit_parent()]] - `calls` [INFERRED]
- [[.test_model_only_no_provider()]] - `calls` [INFERRED]
- [[.test_no_goal_or_tasks()]] - `calls` [INFERRED]
- [[.test_no_provider_inherits_parent_pool()]] - `calls` [INFERRED]
- [[.test_no_provider_returns_none_credentials()]] - `calls` [INFERRED]
- [[.test_observability_fields_present()]] - `calls` [INFERRED]
- [[.test_parallel_tool_calls_paired_correctly()]] - `calls` [INFERRED]
- [[.test_run_single_child_acquires_and_releases_lease()]] - `calls` [INFERRED]
- [[.test_run_single_child_releases_lease_after_failure()]] - `calls` [INFERRED]
- [[.test_same_provider_shares_parent_pool()]] - `calls` [INFERRED]
- [[.test_saved_tool_names_set_on_child_before_run()]] - `calls` [INFERRED]
- [[.test_task_missing_goal()]] - `calls` [INFERRED]
- [[.test_tool_trace_detects_error()]] - `calls` [INFERRED]
- [[Create a mock parent agent with the fields delegate_task expects.]] - `rationale_for` [EXTRACTED]
- [[test_batch_capped_at_3()]] - `calls` [INFERRED]
- [[test_batch_ignores_toplevel_goal()]] - `calls` [INFERRED]
- [[test_batch_mode()]] - `calls` [INFERRED]
- [[test_batch_mode_all_children_get_credentials()]] - `calls` [INFERRED]
- [[test_config_provider_credentials_reach_child_agent()]] - `calls` [INFERRED]
- [[test_credential_error_returns_json_error()]] - `calls` [INFERRED]
- [[test_cross_provider_delegation()]] - `calls` [INFERRED]
- [[test_delegate.py]] - `contains` [EXTRACTED]
- [[test_direct_endpoint_credentials_reach_child_agent()]] - `calls` [INFERRED]
- [[test_empty_config_inherits_parent()]] - `calls` [INFERRED]
- [[test_failed_child_included_in_results()]] - `calls` [INFERRED]
- [[test_inherits_parent_reasoning_when_no_override()]] - `calls` [INFERRED]
- [[test_invalid_reasoning_effort_falls_back_to_parent()]] - `calls` [INFERRED]
- [[test_model_only_no_provider_inherits_parent_credentials()]] - `calls` [INFERRED]
- [[test_nous_provider_resolves_nous_credentials()]] - `calls` [INFERRED]
- [[test_override_reasoning_effort_from_config()]] - `calls` [INFERRED]
- [[test_override_reasoning_effort_none_disables()]] - `calls` [INFERRED]
- [[test_provider_resolution_failure_raises_valueerror()]] - `calls` [INFERRED]
- [[test_provider_resolves_but_no_api_key_raises()]] - `calls` [INFERRED]
- [[test_provider_resolves_full_credentials()]] - `calls` [INFERRED]
- [[test_single_task_mode()]] - `calls` [INFERRED]

#graphify/code #graphify/INFERRED #community/Community_41
---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_run_agent.py"
type: "code"
community: "Community 2"
location: "L1570"
tags:
  - graphify/code
  - graphify/EXTRACTED
  - community/Community_2
---

# TestRunConversation

## Connections
- [[._setup_agent()]] - `method` [EXTRACTED]
- [[.test_context_compression_triggered()]] - `method` [EXTRACTED]
- [[.test_empty_response_emits_status_for_gateway()]] - `method` [EXTRACTED]
- [[.test_empty_response_fallback_also_empty_returns_empty()]] - `method` [EXTRACTED]
- [[.test_empty_response_triggers_fallback_provider()]] - `method` [EXTRACTED]
- [[.test_glm_prompt_exceeds_max_length_triggers_compression()]] - `method` [EXTRACTED]
- [[.test_inline_think_blocks_reasoning_only_accepted()]] - `method` [EXTRACTED]
- [[.test_interrupt_breaks_loop()]] - `method` [EXTRACTED]
- [[.test_invalid_tool_name_retry()]] - `method` [EXTRACTED]
- [[.test_length_empty_content_detected_as_thinking_exhausted()]] - `method` [EXTRACTED]
- [[.test_length_finish_reason_requests_continuation()]] - `method` [EXTRACTED]
- [[.test_length_thinking_exhausted_skips_continuation()]] - `method` [EXTRACTED]
- [[.test_length_with_tool_calls_returns_partial_without_executing_tools()]] - `method` [EXTRACTED]
- [[.test_nous_401_refreshes_after_remint_and_retries()]] - `method` [EXTRACTED]
- [[.test_reasoning_only_local_resumed_no_compression_triggered()]] - `method` [EXTRACTED]
- [[.test_reasoning_only_prefill_succeeds_on_continuation()]] - `method` [EXTRACTED]
- [[.test_reasoning_only_response_prefill_then_empty()]] - `method` [EXTRACTED]
- [[.test_request_scoped_api_hooks_fire_for_each_api_call()]] - `method` [EXTRACTED]
- [[.test_stop_finish_reason_returns_response()]] - `method` [EXTRACTED]
- [[.test_tool_calls_then_stop()]] - `method` [EXTRACTED]
- [[.test_truly_empty_response_retries_3_times_then_empty()]] - `method` [EXTRACTED]
- [[.test_truly_empty_response_succeeds_on_nudge()]] - `method` [EXTRACTED]
- [[.test_truncated_tool_call_retries_once_before_refusing()]] - `method` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[FailoverReason]] - `uses` [INFERRED]
- [[Tests for the main run_conversation method.      Each test mocks client.chat.com]] - `rationale_for` [EXTRACTED]
- [[test_run_agent.py]] - `contains` [EXTRACTED]

#graphify/code #graphify/EXTRACTED #community/Community_2
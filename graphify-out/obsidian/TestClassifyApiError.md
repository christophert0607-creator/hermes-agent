---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_error_classifier.py"
type: "code"
community: "Community 2"
location: "L196"
tags:
  - graphify/code
  - graphify/EXTRACTED
  - community/Community_2
---

# TestClassifyApiError

## Connections
- [[.test_400_context_length()]] - `method` [EXTRACTED]
- [[.test_400_descriptive_format_error()]] - `method` [EXTRACTED]
- [[.test_400_flat_body_descriptive_not_context_overflow()]] - `method` [EXTRACTED]
- [[.test_400_flat_body_generic_large_session_still_context_overflow()]] - `method` [EXTRACTED]
- [[.test_400_generic_large_session()]] - `method` [EXTRACTED]
- [[.test_400_generic_small_session_is_format_error()]] - `method` [EXTRACTED]
- [[.test_400_prompt_too_long()]] - `method` [EXTRACTED]
- [[.test_400_too_many_tokens()]] - `method` [EXTRACTED]
- [[.test_401_classified_as_auth()]] - `method` [EXTRACTED]
- [[.test_402_plain_billing()]] - `method` [EXTRACTED]
- [[.test_402_transient_usage_limit()]] - `method` [EXTRACTED]
- [[.test_403_classified_as_auth()]] - `method` [EXTRACTED]
- [[.test_403_key_limit_classified_as_billing()]] - `method` [EXTRACTED]
- [[.test_403_spending_limit_classified_as_billing()]] - `method` [EXTRACTED]
- [[.test_404_generic()]] - `method` [EXTRACTED]
- [[.test_404_model_not_found()]] - `method` [EXTRACTED]
- [[.test_413_payload_too_large()]] - `method` [EXTRACTED]
- [[.test_422_format_error()]] - `method` [EXTRACTED]
- [[.test_429_rate_limit()]] - `method` [EXTRACTED]
- [[.test_500_server_error()]] - `method` [EXTRACTED]
- [[.test_502_server_error()]] - `method` [EXTRACTED]
- [[.test_503_overloaded()]] - `method` [EXTRACTED]
- [[.test_529_anthropic_overloaded()]] - `method` [EXTRACTED]
- [[.test_alibaba_rate_increased_too_quickly()]] - `method` [EXTRACTED]
- [[.test_anthropic_long_context_tier()]] - `method` [EXTRACTED]
- [[.test_anthropic_thinking_signature()]] - `method` [EXTRACTED]
- [[.test_chinese_context_overflow()]] - `method` [EXTRACTED]
- [[.test_connect_error()]] - `method` [EXTRACTED]
- [[.test_connection_error_builtin()]] - `method` [EXTRACTED]
- [[.test_disconnect_large_session_context_overflow()]] - `method` [EXTRACTED]
- [[.test_disconnect_small_session_timeout()]] - `method` [EXTRACTED]
- [[.test_error_code_context_length_exceeded()]] - `method` [EXTRACTED]
- [[.test_error_code_model_not_found()]] - `method` [EXTRACTED]
- [[.test_error_code_resource_exhausted()]] - `method` [EXTRACTED]
- [[.test_generic_exception_is_unknown()]] - `method` [EXTRACTED]
- [[.test_message_auth_pattern()]] - `method` [EXTRACTED]
- [[.test_message_billing_pattern()]] - `method` [EXTRACTED]
- [[.test_message_context_overflow_pattern()]] - `method` [EXTRACTED]
- [[.test_message_extracted()]] - `method` [EXTRACTED]
- [[.test_message_limit_exceeded_with_wait_is_rate_limit()]] - `method` [EXTRACTED]
- [[.test_message_model_not_found_pattern()]] - `method` [EXTRACTED]
- [[.test_message_quota_with_reset_window_is_rate_limit()]] - `method` [EXTRACTED]
- [[.test_message_rate_limit_pattern()]] - `method` [EXTRACTED]
- [[.test_message_usage_limit_no_retry_signal_is_billing()]] - `method` [EXTRACTED]
- [[.test_message_usage_limit_transient_is_rate_limit()]] - `method` [EXTRACTED]
- [[.test_non_anthropic_400_with_signature_not_classified_as_thinking()]] - `method` [EXTRACTED]
- [[.test_normal_429_not_long_context()]] - `method` [EXTRACTED]
- [[.test_peer_closed_large_session()]] - `method` [EXTRACTED]
- [[.test_provider_and_model_in_result()]] - `method` [EXTRACTED]
- [[.test_read_timeout()]] - `method` [EXTRACTED]
- [[.test_timeout_error_builtin()]] - `method` [EXTRACTED]
- [[ClassifiedError]] - `uses` [INFERRED]
- [[End-to-end classification tests.]] - `rationale_for` [EXTRACTED]
- [[FailoverReason]] - `uses` [INFERRED]
- [[test_error_classifier.py]] - `contains` [EXTRACTED]

#graphify/code #graphify/EXTRACTED #community/Community_2
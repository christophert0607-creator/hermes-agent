---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/agent/test_error_classifier.py"
type: "code"
community: "Community 2"
location: "L17"
tags:
  - graphify/code
  - graphify/INFERRED
  - community/Community_2
---

# MockAPIError

## Connections
- [[.__init__()_63]] - `method` [EXTRACTED]
- [[.test_400_context_length()]] - `calls` [INFERRED]
- [[.test_400_descriptive_format_error()]] - `calls` [INFERRED]
- [[.test_400_flat_body_descriptive_not_context_overflow()]] - `calls` [INFERRED]
- [[.test_400_flat_body_generic_large_session_still_context_overflow()]] - `calls` [INFERRED]
- [[.test_400_generic_large_session()]] - `calls` [INFERRED]
- [[.test_400_generic_small_session_is_format_error()]] - `calls` [INFERRED]
- [[.test_400_prompt_too_long()]] - `calls` [INFERRED]
- [[.test_400_too_many_tokens()]] - `calls` [INFERRED]
- [[.test_400_with_billing_text()]] - `calls` [INFERRED]
- [[.test_400_with_rate_limit_text()]] - `calls` [INFERRED]
- [[.test_401_classified_as_auth()]] - `calls` [INFERRED]
- [[.test_402_plain_billing()]] - `calls` [INFERRED]
- [[.test_402_transient_usage_limit()]] - `calls` [INFERRED]
- [[.test_403_classified_as_auth()]] - `calls` [INFERRED]
- [[.test_403_key_limit_classified_as_billing()]] - `calls` [INFERRED]
- [[.test_403_spending_limit_classified_as_billing()]] - `calls` [INFERRED]
- [[.test_404_generic()]] - `calls` [INFERRED]
- [[.test_404_model_not_found()]] - `calls` [INFERRED]
- [[.test_413_payload_too_large()]] - `calls` [INFERRED]
- [[.test_422_format_error()]] - `calls` [INFERRED]
- [[.test_429_rate_limit()]] - `calls` [INFERRED]
- [[.test_500_server_error()]] - `calls` [INFERRED]
- [[.test_500_with_none_body()]] - `calls` [INFERRED]
- [[.test_502_server_error()]] - `calls` [INFERRED]
- [[.test_503_overloaded()]] - `calls` [INFERRED]
- [[.test_529_anthropic_overloaded()]] - `calls` [INFERRED]
- [[.test_alibaba_rate_increased_too_quickly()]] - `calls` [INFERRED]
- [[.test_anthropic_long_context_tier()]] - `calls` [INFERRED]
- [[.test_anthropic_thinking_signature()]] - `calls` [INFERRED]
- [[.test_body_message_enrichment()]] - `calls` [INFERRED]
- [[.test_chinese_context_overflow()]] - `calls` [INFERRED]
- [[.test_credit_balance_too_low()]] - `calls` [INFERRED]
- [[.test_deepseek_402_chinese()]] - `calls` [INFERRED]
- [[.test_error_code_context_length_exceeded()]] - `calls` [INFERRED]
- [[.test_error_code_model_not_found()]] - `calls` [INFERRED]
- [[.test_error_code_resource_exhausted()]] - `calls` [INFERRED]
- [[.test_from_body_attr()]] - `calls` [INFERRED]
- [[.test_from_cause_chain()]] - `calls` [INFERRED]
- [[.test_from_status_code_attr()]] - `calls` [INFERRED]
- [[.test_generic_400_large_by_message_count()]] - `calls` [INFERRED]
- [[.test_message_extracted()]] - `calls` [INFERRED]
- [[.test_non_anthropic_400_with_signature_not_classified_as_thinking()]] - `calls` [INFERRED]
- [[.test_normal_429_not_long_context()]] - `calls` [INFERRED]
- [[.test_ollama_context_size_exceeded()]] - `calls` [INFERRED]
- [[.test_openrouter_wrapped_context_overflow_in_metadata_raw()]] - `calls` [INFERRED]
- [[.test_openrouter_wrapped_model_not_found_in_metadata_raw()]] - `calls` [INFERRED]
- [[.test_openrouter_wrapped_rate_limit_in_metadata_raw()]] - `calls` [INFERRED]
- [[.test_provider_and_model_in_result()]] - `calls` [INFERRED]
- [[.test_thinking_signature_via_openrouter()]] - `calls` [INFERRED]
- [[.test_three_level_cause_chain()]] - `calls` [INFERRED]
- [[ClassifiedError]] - `uses` [INFERRED]
- [[Exception]] - `inherits` [EXTRACTED]
- [[FailoverReason]] - `uses` [INFERRED]
- [[Simulates an OpenAI SDK APIStatusError.]] - `rationale_for` [EXTRACTED]
- [[test_error_classifier.py]] - `contains` [EXTRACTED]

#graphify/code #graphify/INFERRED #community/Community_2
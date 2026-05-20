---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_openai_client_lifecycle.py"
type: "code"
community: "Community 284"
location: "L1"
tags:
  - graphify/code
  - graphify/EXTRACTED
  - community/Community_284
---

# test_openai_client_lifecycle.py

## Connections
- [[FakeRequestClient]] - `contains` [EXTRACTED]
- [[FakeSharedClient]] - `contains` [EXTRACTED]
- [[OpenAIFactory]] - `contains` [EXTRACTED]
- [[_build_agent()_1]] - `contains` [EXTRACTED]
- [[_connection_error()]] - `contains` [EXTRACTED]
- [[run_agent.py]] - `imports` [EXTRACTED]
- [[test_closed_shared_client_is_recreated_before_request()]] - `contains` [EXTRACTED]
- [[test_concurrent_requests_do_not_break_each_other_when_one_client_closes()]] - `contains` [EXTRACTED]
- [[test_retry_after_api_connection_error_recreates_request_client()]] - `contains` [EXTRACTED]
- [[test_streaming_call_recreates_closed_shared_client_before_request()]] - `contains` [EXTRACTED]

#graphify/code #graphify/EXTRACTED #community/Community_284
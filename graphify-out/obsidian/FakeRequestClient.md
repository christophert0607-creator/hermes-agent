---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_openai_client_lifecycle.py"
type: "code"
community: "Community 284"
location: "L17"
tags:
  - graphify/code
  - graphify/EXTRACTED
  - community/Community_284
---

# FakeRequestClient

## Connections
- [[.__init__()_50]] - `method` [EXTRACTED]
- [[._create()]] - `method` [EXTRACTED]
- [[.close()_8]] - `method` [EXTRACTED]
- [[FakeSharedClient]] - `inherits` [EXTRACTED]
- [[test_closed_shared_client_is_recreated_before_request()]] - `calls` [INFERRED]
- [[test_concurrent_requests_do_not_break_each_other_when_one_client_closes()]] - `calls` [INFERRED]
- [[test_openai_client_lifecycle.py]] - `contains` [EXTRACTED]
- [[test_retry_after_api_connection_error_recreates_request_client()]] - `calls` [INFERRED]
- [[test_streaming_call_recreates_closed_shared_client_before_request()]] - `calls` [INFERRED]

#graphify/code #graphify/EXTRACTED #community/Community_284
---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_platform_reconnect.py"
type: "code"
community: "Community 236"
location: "L14"
tags:
  - graphify/code
  - graphify/INFERRED
  - community/Community_236
---

# StubAdapter

## Connections
- [[.__init__()_103]] - `method` [EXTRACTED]
- [[.connect()_9]] - `method` [EXTRACTED]
- [[.disconnect()_9]] - `method` [EXTRACTED]
- [[.get_chat_info()_9]] - `method` [EXTRACTED]
- [[.send()_10]] - `method` [EXTRACTED]
- [[.send_typing()_4]] - `method` [EXTRACTED]
- [[Adapter whose connect() result can be controlled.]] - `rationale_for` [EXTRACTED]
- [[BasePlatformAdapter]] - `inherits` [EXTRACTED]
- [[BasePlatformAdapter_1]] - `uses` [INFERRED]
- [[GatewayConfig]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SendResult]] - `uses` [INFERRED]
- [[test_nonretryable_error_triggers_shutdown()]] - `calls` [INFERRED]
- [[test_nonretryable_runtime_error_not_queued()]] - `calls` [INFERRED]
- [[test_platform_reconnect.py]] - `contains` [EXTRACTED]
- [[test_reconnect_nonretryable_removed_from_queue()]] - `calls` [INFERRED]
- [[test_reconnect_retryable_stays_in_queue()]] - `calls` [INFERRED]
- [[test_reconnect_succeeds_on_retry()]] - `calls` [INFERRED]
- [[test_retryable_error_exits_for_service_restart_when_all_down()]] - `calls` [INFERRED]
- [[test_retryable_error_no_exit_when_other_adapters_still_connected()]] - `calls` [INFERRED]
- [[test_retryable_runtime_error_queued_for_reconnect()]] - `calls` [INFERRED]

#graphify/code #graphify/INFERRED #community/Community_236
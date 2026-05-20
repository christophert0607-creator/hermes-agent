---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_run_agent.py"
type: "rationale"
community: "Community 2"
location: "L1415"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# _invoke_tool should route regular tools through handle_function_call.

## Connections
- [[.test_invoke_tool_dispatches_to_handle_function_call()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[FailoverReason]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2
---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_run_agent.py"
type: "rationale"
community: "Community 2"
location: "L88"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# Repeated AIAgent init should not accumulate duplicate errors.log handlers.

## Connections
- [[AIAgent]] - `uses` [INFERRED]
- [[FailoverReason]] - `uses` [INFERRED]
- [[test_aiagent_reuses_existing_errors_log_handler()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_2
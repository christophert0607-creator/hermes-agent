---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_run_agent.py"
type: "rationale"
community: "Community 2"
location: "L3527"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# After interrupting, the Anthropic client should be rebuilt.

## Connections
- [[.test_interruptible_rebuilds_anthropic_client()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[FailoverReason]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2
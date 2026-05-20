---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_run_agent.py"
type: "rationale"
community: "Community 2"
location: "L3520"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# The interrupt handler must check api_mode == 'anthropic_messages'.

## Connections
- [[.test_interruptible_has_anthropic_branch()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[FailoverReason]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_2
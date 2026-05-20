---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_run_agent.py"
type: "rationale"
community: "Community 2"
location: "L2887"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# Bug fix: max_tokens was always None for Anthropic mode, ignoring user config.

## Connections
- [[AIAgent]] - `uses` [INFERRED]
- [[FailoverReason]] - `uses` [INFERRED]
- [[TestBuildApiKwargsAnthropicMaxTokens]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_2
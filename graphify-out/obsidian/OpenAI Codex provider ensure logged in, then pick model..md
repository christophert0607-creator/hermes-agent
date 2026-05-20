---
source_file: "/home/tsukii0607/.hermes/hermes-agent/hermes_cli/main.py"
type: "rationale"
community: "Community 1"
location: "L1330"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_1
---

# OpenAI Codex provider: ensure logged in, then pick model.

## Connections
- [[AuthError]] - `uses` [INFERRED]
- [[InsightsEngine]] - `uses` [INFERRED]
- [[SessionDB]] - `uses` [INFERRED]
- [[_model_flow_openai_codex()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_1
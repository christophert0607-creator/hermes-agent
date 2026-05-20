---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_compressor_fallback_update.py"
type: "rationale"
community: "Community 2"
location: "L78"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# If the agent has no compressor, fallback should still succeed.

## Connections
- [[AIAgent]] - `uses` [INFERRED]
- [[ContextCompressor]] - `uses` [INFERRED]
- [[test_compressor_not_present_does_not_crash()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_2
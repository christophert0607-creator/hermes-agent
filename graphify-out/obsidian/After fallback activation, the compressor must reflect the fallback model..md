---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_compressor_fallback_update.py"
type: "rationale"
community: "Community 2"
location: "L48"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# After fallback activation, the compressor must reflect the fallback model.

## Connections
- [[AIAgent]] - `uses` [INFERRED]
- [[ContextCompressor]] - `uses` [INFERRED]
- [[test_compressor_updated_on_fallback()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_2
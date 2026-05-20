---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/test_ctx_halving_fix.py"
type: "rationale"
community: "Community 2"
location: "L225"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_2
---

# When the API returns 'max_tokens too large given prompt', the handler     must s

## Connections
- [[AIAgent]] - `uses` [INFERRED]
- [[ContextCompressor]] - `uses` [INFERRED]
- [[TestContextNotHalvedOnOutputCapError]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_2
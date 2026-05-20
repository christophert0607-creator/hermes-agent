---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tools/image_generation_tool.py"
type: "rationale"
community: "Community 19"
location: "L184"
tags:
  - graphify/rationale
  - graphify/EXTRACTED
  - community/Community_19
---

# Reuse the managed FAL client so its internal httpx.Client is not leaked per call

## Connections
- [[DebugSession]] - `uses` [INFERRED]
- [[_get_managed_fal_client()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/EXTRACTED #community/Community_19
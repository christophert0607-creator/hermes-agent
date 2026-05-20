---
source_file: "/home/tsukii0607/.hermes/hermes-agent/gateway/platforms/base.py"
type: "rationale"
community: "Community 0"
location: "L238"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Re-validate each redirect target to prevent redirect-based SSRF.      Without th

## Connections
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[_ssrf_redirect_guard()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0
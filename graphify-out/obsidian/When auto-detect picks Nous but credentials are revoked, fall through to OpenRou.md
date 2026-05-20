---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_runtime_provider_resolution.py"
type: "rationale"
community: "Community 1"
location: "L1125"
tags:
  - graphify/rationale
  - graphify/EXTRACTED
  - community/Community_1
---

# When auto-detect picks Nous but credentials are revoked, fall through to OpenRou

## Connections
- [[AuthError]] - `uses` [INFERRED]
- [[test_auto_detected_nous_auth_failure_falls_through_to_openrouter()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/EXTRACTED #community/Community_1
---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_runtime_provider_resolution.py"
type: "rationale"
community: "Community 1"
location: "L1183"
tags:
  - graphify/rationale
  - graphify/EXTRACTED
  - community/Community_1
---

# When user explicitly requests Nous and auth fails, the error should propagate.

## Connections
- [[AuthError]] - `uses` [INFERRED]
- [[test_explicit_nous_auth_failure_still_raises()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/EXTRACTED #community/Community_1
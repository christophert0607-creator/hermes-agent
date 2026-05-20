---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_runtime_provider_resolution.py"
type: "rationale"
community: "Community 1"
location: "L204"
tags:
  - graphify/rationale
  - graphify/EXTRACTED
  - community/Community_1
---

# When requested_provider is 'auto' and Qwen creds fail, fall through.

## Connections
- [[AuthError]] - `uses` [INFERRED]
- [[test_qwen_oauth_auto_fallthrough_on_auth_failure()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/EXTRACTED #community/Community_1
---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_website_policy.py"
type: "rationale"
community: "Community 119"
location: "L380"
tags:
  - graphify/rationale
  - graphify/EXTRACTED
  - community/Community_119
---

# Malformed config with default path should fail open (return None), not crash.

## Connections
- [[WebsitePolicyError]] - `uses` [INFERRED]
- [[test_check_website_access_fails_open_on_malformed_config()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/EXTRACTED #community/Community_119
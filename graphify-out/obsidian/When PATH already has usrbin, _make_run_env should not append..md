---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_local_env_blocklist.py"
type: "rationale"
community: "Community 4"
location: "L315"
tags:
  - graphify/rationale
  - graphify/EXTRACTED
  - community/Community_4
---

# When PATH already has /usr/bin, _make_run_env should not append.

## Connections
- [[.test_make_run_env_does_not_duplicate_on_full_path()]] - `rationale_for` [EXTRACTED]
- [[LocalEnvironment]] - `uses` [INFERRED]

#graphify/rationale #graphify/EXTRACTED #community/Community_4
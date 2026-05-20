---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_local_env_blocklist.py"
type: "rationale"
community: "Community 4"
location: "L176"
tags:
  - graphify/rationale
  - graphify/EXTRACTED
  - community/Community_4
---

# Force-prefix in self.env wins even when os.environ has the blocked var.

## Connections
- [[.test_force_prefix_overrides_os_environ_block()]] - `rationale_for` [EXTRACTED]
- [[LocalEnvironment]] - `uses` [INFERRED]

#graphify/rationale #graphify/EXTRACTED #community/Community_4
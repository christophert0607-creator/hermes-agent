---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_zombie_process_cleanup.py"
type: "rationale"
community: "Community 1"
location: "L68"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_1
---

# Explicitly terminating+waiting on Popen handles works.         This models what

## Connections
- [[.test_explicit_terminate_reaps_processes()]] - `rationale_for` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_1
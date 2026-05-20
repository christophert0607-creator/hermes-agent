---
source_file: "/home/tsukii0607/.hermes/hermes-agent/hermes_cli/main.py"
type: "rationale"
community: "Community 1"
location: "L3310"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_1
---

# Delete the update-check cache for ALL profiles so no banner     reports a stale

## Connections
- [[AuthError]] - `uses` [INFERRED]
- [[InsightsEngine]] - `uses` [INFERRED]
- [[SessionDB]] - `uses` [INFERRED]
- [[_invalidate_update_cache()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_1
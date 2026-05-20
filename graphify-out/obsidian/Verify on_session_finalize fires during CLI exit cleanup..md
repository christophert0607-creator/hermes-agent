---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/cli/test_session_boundary_hooks.py"
type: "rationale"
community: "Community 14"
location: "L38"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_14
---

# Verify on_session_finalize fires during CLI exit cleanup.

## Connections
- [[HermesCLI]] - `uses` [INFERRED]
- [[PluginManager]] - `uses` [INFERRED]
- [[test_session_finalize_on_cleanup()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_14
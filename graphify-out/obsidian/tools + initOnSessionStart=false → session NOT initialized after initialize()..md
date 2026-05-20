---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/honcho_plugin/test_session.py"
type: "rationale"
community: "Community 3"
location: "L322"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_3
---

# tools + initOnSessionStart=false → session NOT initialized after initialize().

## Connections
- [[.test_tools_lazy_default()]] - `rationale_for` [EXTRACTED]
- [[HonchoClientConfig]] - `uses` [INFERRED]
- [[HonchoSession]] - `uses` [INFERRED]
- [[HonchoSessionManager]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_3
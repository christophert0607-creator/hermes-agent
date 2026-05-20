---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/honcho_plugin/test_session.py"
type: "rationale"
community: "Community 3"
location: "L331"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_3
---

# tools + initOnSessionStart=true → session IS initialized after initialize().

## Connections
- [[.test_tools_eager_init()]] - `rationale_for` [EXTRACTED]
- [[HonchoClientConfig]] - `uses` [INFERRED]
- [[HonchoSession]] - `uses` [INFERRED]
- [[HonchoSessionManager]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_3
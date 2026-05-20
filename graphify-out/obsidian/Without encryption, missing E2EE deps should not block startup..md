---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_matrix.py"
type: "rationale"
community: "Community 0"
location: "L674"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Without encryption, missing E2EE deps should not block startup.

## Connections
- [[.test_check_requirements_encryption_false_no_e2ee_deps_ok()]] - `rationale_for` [EXTRACTED]
- [[GatewayConfig]] - `uses` [INFERRED]
- [[MatrixAdapter]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[MessageType]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[ProcessingOutcome]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0
---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_matrix.py"
type: "rationale"
community: "Community 0"
location: "L850"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# MATRIX_DEVICE_ID should be used for stable device identity.

## Connections
- [[GatewayConfig]] - `uses` [INFERRED]
- [[MatrixAdapter]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[MessageType]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[ProcessingOutcome]] - `uses` [INFERRED]
- [[TestMatrixDeviceId]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0
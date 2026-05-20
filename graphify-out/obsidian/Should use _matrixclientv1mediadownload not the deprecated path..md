---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_matrix.py"
type: "rationale"
community: "Community 0"
location: "L328"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Should use /_matrix/client/v1/media/download/ not the deprecated path.

## Connections
- [[.test_mxc_uses_client_v1_endpoint()]] - `rationale_for` [EXTRACTED]
- [[GatewayConfig]] - `uses` [INFERRED]
- [[MatrixAdapter]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[MessageType]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[ProcessingOutcome]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0
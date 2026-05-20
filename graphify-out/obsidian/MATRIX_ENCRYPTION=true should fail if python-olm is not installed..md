---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_matrix.py"
type: "rationale"
community: "Community 0"
location: "L664"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# MATRIX_ENCRYPTION=true should fail if python-olm is not installed.

## Connections
- [[.test_check_requirements_encryption_true_no_e2ee_deps()]] - `rationale_for` [EXTRACTED]
- [[GatewayConfig]] - `uses` [INFERRED]
- [[MatrixAdapter]] - `uses` [INFERRED]
- [[MessageEvent]] - `uses` [INFERRED]
- [[MessageType]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[ProcessingOutcome]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0
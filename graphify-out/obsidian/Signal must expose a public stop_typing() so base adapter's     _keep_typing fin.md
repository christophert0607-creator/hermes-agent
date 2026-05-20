---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_signal.py"
type: "rationale"
community: "Community 0"
location: "L762"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Signal must expose a public stop_typing() so base adapter's     _keep_typing fin

## Connections
- [[BasePlatformAdapter_1]] - `uses` [INFERRED]
- [[GatewayConfig]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[SignalAdapter]] - `uses` [INFERRED]
- [[TestSignalStopTyping]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0
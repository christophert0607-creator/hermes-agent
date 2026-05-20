---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_signal.py"
type: "rationale"
community: "Community 0"
location: "L638"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Verify the full pipeline: MEDIA: tag → extract → send_image_file/send_voice.

## Connections
- [[BasePlatformAdapter_1]] - `uses` [INFERRED]
- [[GatewayConfig]] - `uses` [INFERRED]
- [[GatewayRunner]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[SignalAdapter]] - `uses` [INFERRED]
- [[TestSignalMediaExtraction]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0
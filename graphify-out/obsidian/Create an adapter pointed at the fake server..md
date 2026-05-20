---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/integration/test_ha_integration.py"
type: "rationale"
community: "Community 128"
location: "L34"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_128
---

# Create an adapter pointed at the fake server.

## Connections
- [[FakeHAServer]] - `uses` [INFERRED]
- [[HomeAssistantAdapter]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[_adapter_for()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_128
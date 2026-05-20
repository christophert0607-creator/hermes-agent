---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_api_server.py"
type: "rationale"
community: "Community 0"
location: "L218"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Create the aiohttp app from the adapter (without starting the full server).

## Connections
- [[APIServerAdapter]] - `uses` [INFERRED]
- [[GatewayConfig]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[ResponseStore]] - `uses` [INFERRED]
- [[_create_app()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0
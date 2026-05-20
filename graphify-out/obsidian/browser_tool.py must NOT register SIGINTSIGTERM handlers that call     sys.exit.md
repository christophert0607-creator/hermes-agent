---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_voice_cli_integration.py"
type: "rationale"
community: "Community 3"
location: "L682"
tags:
  - graphify/rationale
  - graphify/EXTRACTED
  - community/Community_3
---

# browser_tool.py must NOT register SIGINT/SIGTERM handlers that call     sys.exit

## Connections
- [[HermesCLI]] - `uses` [INFERRED]
- [[TestBrowserToolSignalHandlerRemoved]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/EXTRACTED #community/Community_3
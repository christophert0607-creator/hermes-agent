---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_session.py"
type: "rationale"
community: "Community 0"
location: "L412"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Regression: corrupt JSONL lines (e.g. from mid-write crash) must be     skipped

## Connections
- [[GatewayConfig]] - `uses` [INFERRED]
- [[HomeChannel]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SessionDB]] - `uses` [INFERRED]
- [[SessionEntry]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[SessionStore]] - `uses` [INFERRED]
- [[TestLoadTranscriptCorruptLines]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0
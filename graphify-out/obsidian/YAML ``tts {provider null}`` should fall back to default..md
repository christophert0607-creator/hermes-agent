---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/tools/test_config_null_guard.py"
type: "rationale"
community: "Community 28"
location: "L18"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_28
---

# YAML ``tts: {provider: null}`` should fall back to default.

## Connections
- [[.test_explicit_null_provider_returns_default()]] - `rationale_for` [EXTRACTED]
- [[CompressionConfig]] - `uses` [INFERRED]
- [[TrajectoryCompressor]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_28
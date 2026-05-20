---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_slack_mention.py"
type: "rationale"
community: "Community 0"
location: "L114"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Empty/malformed strings keep gating ON (explicit-false parser).

## Connections
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SlackAdapter]] - `uses` [INFERRED]
- [[test_require_mention_empty_string_stays_true()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0
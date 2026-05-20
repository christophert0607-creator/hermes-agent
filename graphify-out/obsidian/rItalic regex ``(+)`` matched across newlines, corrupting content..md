---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_telegram_format.py"
type: "rationale"
community: "Community 0"
location: "L280"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# r"""Italic regex ``\*([^*]+)\*`` matched across newlines, corrupting content.

## Connections
- [[PlatformConfig]] - `uses` [INFERRED]
- [[TelegramAdapter]] - `uses` [INFERRED]
- [[TestItalicNewlineBug]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_0
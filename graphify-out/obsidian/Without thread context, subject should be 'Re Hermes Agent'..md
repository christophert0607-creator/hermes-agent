---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_email.py"
type: "rationale"
community: "Community 0"
location: "L646"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_0
---

# Without thread context, subject should be 'Re: Hermes Agent'.

## Connections
- [[.test_no_thread_context_uses_default_subject()]] - `rationale_for` [EXTRACTED]
- [[EmailAdapter]] - `uses` [INFERRED]
- [[GatewayConfig]] - `uses` [INFERRED]
- [[MessageType]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[SendResult]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_0
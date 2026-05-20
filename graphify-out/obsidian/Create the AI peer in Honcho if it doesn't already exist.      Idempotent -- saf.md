---
source_file: "/home/tsukii0607/.hermes/hermes-agent/plugins/memory/honcho/cli.py"
type: "rationale"
community: "Community 3"
location: "L74"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_3
---

# Create the AI peer in Honcho if it doesn't already exist.      Idempotent -- saf

## Connections
- [[HonchoClientConfig]] - `uses` [INFERRED]
- [[HonchoSessionManager]] - `uses` [INFERRED]
- [[_ensure_peer_exists()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_3
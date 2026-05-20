---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_update_gateway_restart.py"
type: "rationale"
community: "Community 96"
location: "L697"
tags:
  - graphify/rationale
  - graphify/EXTRACTED
  - community/Community_96
---

# systemd returns MainPID=0 for stopped services; skip those.

## Connections
- [[.test_excludes_zero_pid()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/EXTRACTED #community/Community_96
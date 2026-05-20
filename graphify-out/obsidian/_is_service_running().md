---
source_file: "/home/tsukii0607/.hermes/hermes-agent/hermes_cli/gateway.py"
type: "code"
community: "Community 32"
location: "L1993"
tags:
  - graphify/code
  - graphify/INFERRED
  - community/Community_32
---

# _is_service_running()

## Connections
- [[Check if the gateway service is currently running.]] - `rationale_for` [EXTRACTED]
- [[_systemctl_cmd()]] - `calls` [INFERRED]
- [[find_gateway_pids()]] - `calls` [INFERRED]
- [[gateway.py]] - `contains` [EXTRACTED]
- [[gateway_setup()]] - `calls` [INFERRED]
- [[get_launchd_label()]] - `calls` [INFERRED]
- [[get_launchd_plist_path()]] - `calls` [INFERRED]
- [[get_service_name()]] - `calls` [INFERRED]
- [[get_systemd_unit_path()]] - `calls` [INFERRED]
- [[is_macos()]] - `calls` [INFERRED]
- [[supports_systemd_services()]] - `calls` [INFERRED]

#graphify/code #graphify/INFERRED #community/Community_32
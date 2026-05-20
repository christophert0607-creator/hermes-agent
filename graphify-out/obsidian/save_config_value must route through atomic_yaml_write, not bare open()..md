---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/cli/test_cli_save_config_value.py"
type: "rationale"
community: "Community 291"
location: "L28"
tags:
  - graphify/rationale
  - graphify/EXTRACTED
  - community/Community_291
---

# save_config_value must route through atomic_yaml_write, not bare open().

## Connections
- [[.test_calls_atomic_yaml_write()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/EXTRACTED #community/Community_291
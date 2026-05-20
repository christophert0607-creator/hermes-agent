---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_commands.py"
type: "rationale"
community: "Community 1"
location: "L951"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_1
---

# Skills whose names collide with built-in commands should be skipped.

## Connections
- [[.test_reserved_names_not_overwritten()]] - `rationale_for` [EXTRACTED]
- [[CommandDef]] - `uses` [INFERRED]
- [[SlashCommandAutoSuggest]] - `uses` [INFERRED]
- [[SlashCommandCompleter]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_1
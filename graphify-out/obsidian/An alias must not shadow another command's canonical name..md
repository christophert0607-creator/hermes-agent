---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_commands.py"
type: "rationale"
community: "Community 1"
location: "L55"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_1
---

# An alias must not shadow another command's canonical name.

## Connections
- [[.test_no_alias_collides_with_canonical_name()]] - `rationale_for` [EXTRACTED]
- [[CommandDef]] - `uses` [INFERRED]
- [[SlashCommandAutoSuggest]] - `uses` [INFERRED]
- [[SlashCommandCompleter]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_1
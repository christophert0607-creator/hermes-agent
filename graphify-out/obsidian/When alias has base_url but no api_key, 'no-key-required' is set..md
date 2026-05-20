---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_ollama_cloud_auth.py"
type: "rationale"
community: "Community 23"
location: "L535"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_23
---

# When alias has base_url but no api_key, 'no-key-required' is set.

## Connections
- [[.test_switch_model_alias_no_api_key_gets_default()]] - `rationale_for` [EXTRACTED]
- [[DirectAlias]] - `uses` [INFERRED]
- [[ModelSwitchResult]] - `uses` [INFERRED]
- [[SlashCommandCompleter]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_23
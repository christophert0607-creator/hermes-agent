---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_ollama_cloud_auth.py"
type: "rationale"
community: "Community 23"
location: "L267"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_23
---

# When fallback base_url is ollama.com and no api_key, OLLAMA_API_KEY is used.

## Connections
- [[.test_ollama_key_lookup_for_fallback()]] - `rationale_for` [EXTRACTED]
- [[DirectAlias]] - `uses` [INFERRED]
- [[ModelSwitchResult]] - `uses` [INFERRED]
- [[SlashCommandCompleter]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_23
---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_ollama_cloud_auth.py"
type: "rationale"
community: "Community 23"
location: "L25"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_23
---

# When base_url contains ollama.com, OLLAMA_API_KEY is in the candidate chain.

## Connections
- [[.test_ollama_api_key_used_for_ollama_endpoint()]] - `rationale_for` [EXTRACTED]
- [[DirectAlias]] - `uses` [INFERRED]
- [[ModelSwitchResult]] - `uses` [INFERRED]
- [[SlashCommandCompleter]] - `uses` [INFERRED]

#graphify/rationale #graphify/INFERRED #community/Community_23
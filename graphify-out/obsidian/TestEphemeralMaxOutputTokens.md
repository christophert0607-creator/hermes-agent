---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/test_ctx_halving_fix.py"
type: "code"
community: "Community 2"
location: "L154"
tags:
  - graphify/code
  - graphify/EXTRACTED
  - community/Community_2
---

# TestEphemeralMaxOutputTokens

## Connections
- [[._make_agent()]] - `method` [EXTRACTED]
- [[.test_ephemeral_override_is_consumed_after_one_call()]] - `method` [EXTRACTED]
- [[.test_ephemeral_override_is_used_on_first_call()]] - `method` [EXTRACTED]
- [[.test_no_ephemeral_uses_self_max_tokens_directly()]] - `method` [EXTRACTED]
- [[.test_subsequent_call_uses_self_max_tokens()]] - `method` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[ContextCompressor]] - `uses` [INFERRED]
- [[_build_api_kwargs consumes _ephemeral_max_output_tokens exactly once     and fal]] - `rationale_for` [EXTRACTED]
- [[test_ctx_halving_fix.py]] - `contains` [EXTRACTED]

#graphify/code #graphify/EXTRACTED #community/Community_2
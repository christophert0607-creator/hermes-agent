---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/test_ctx_halving_fix.py"
type: "code"
community: "Community 2"
location: "L224"
tags:
  - graphify/code
  - graphify/EXTRACTED
  - community/Community_2
---

# TestContextNotHalvedOnOutputCapError

## Connections
- [[._make_agent_with_compressor()]] - `method` [EXTRACTED]
- [[.test_output_cap_error_safety_margin()]] - `method` [EXTRACTED]
- [[.test_output_cap_error_sets_ephemeral_not_context_length()]] - `method` [EXTRACTED]
- [[.test_prompt_too_long_still_triggers_probe_tier()]] - `method` [EXTRACTED]
- [[.test_safety_margin_never_goes_below_one()]] - `method` [EXTRACTED]
- [[AIAgent]] - `uses` [INFERRED]
- [[ContextCompressor]] - `uses` [INFERRED]
- [[When the API returns 'max_tokens too large given prompt', the handler     must s]] - `rationale_for` [EXTRACTED]
- [[test_ctx_halving_fix.py]] - `contains` [EXTRACTED]

#graphify/code #graphify/EXTRACTED #community/Community_2
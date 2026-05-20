---
type: community
cohesion: 0.16
members: 18
---

# Community 256

**Cohesion:** 0.16 - loosely connected
**Members:** 18 nodes

## Members
- [[Detect the vendor slug from a bare model name.      Uses the first hyphen-delimi]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/model_normalize.py
- [[Map any model input to one of DeepSeek's two accepted identifiers.      Rules]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/model_normalize.py
- [[Per-provider model name normalization.  Different LLM providers expect model ide]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/model_normalize.py
- [[Prepend the detected ``vendor`` prefix if missing.      Used for aggregator pro]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/model_normalize.py
- [[Remove a ``vendor`` prefix if present.      Examples           _strip_vend]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/model_normalize.py
- [[Replace dots with hyphens in a model name.      Anthropic's native API uses hyph]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/model_normalize.py
- [[Resolve provider aliases to Hermes' canonical ids.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/model_normalize.py
- [[Strip ``provider`` only when the prefix matches the target provider.      This]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/model_normalize.py
- [[Translate a model name into the format the target provider's API expects.      T]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/model_normalize.py
- [[_dots_to_hyphens()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/model_normalize.py
- [[_normalize_for_deepseek()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/model_normalize.py
- [[_normalize_provider_alias()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/model_normalize.py
- [[_prepend_vendor()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/model_normalize.py
- [[_strip_matching_provider_prefix()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/model_normalize.py
- [[_strip_vendor_prefix()_1]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/model_normalize.py
- [[detect_vendor()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/model_normalize.py
- [[model_normalize.py]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/model_normalize.py
- [[normalize_model_for_provider()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/model_normalize.py

## Live Query (requires Dataview plugin)

```dataview
TABLE source_file, type FROM #community/Community_256
SORT file.name ASC
```

---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tools/browser_tool.py"
type: "rationale"
community: "Community 33"
location: "L330"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_33
---

# Return True when the browser runs locally (no cloud provider).      SSRF protect

## Connections
- [[BrowserUseProvider]] - `uses` [INFERRED]
- [[BrowserbaseProvider]] - `uses` [INFERRED]
- [[CloudBrowserProvider_1]] - `uses` [INFERRED]
- [[FirecrawlProvider]] - `uses` [INFERRED]
- [[_is_local_backend()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_33
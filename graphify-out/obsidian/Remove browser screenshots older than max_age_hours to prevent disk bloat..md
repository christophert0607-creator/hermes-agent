---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tools/browser_tool.py"
type: "rationale"
community: "Community 33"
location: "L1955"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_33
---

# Remove browser screenshots older than max_age_hours to prevent disk bloat.

## Connections
- [[BrowserUseProvider]] - `uses` [INFERRED]
- [[BrowserbaseProvider]] - `uses` [INFERRED]
- [[CloudBrowserProvider_1]] - `uses` [INFERRED]
- [[FirecrawlProvider]] - `uses` [INFERRED]
- [[_cleanup_old_screenshots()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_33
---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/cron/test_cron_inactivity_timeout.py"
type: "rationale"
community: "Community 150"
location: "L238"
tags:
  - graphify/rationale
  - graphify/EXTRACTED
  - community/Community_150
---

# If agent lacks get_activity_summary, idle_secs stays 0 (never times out).

## Connections
- [[.test_agent_without_activity_summary_uses_wallclock_fallback()]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/EXTRACTED #community/Community_150
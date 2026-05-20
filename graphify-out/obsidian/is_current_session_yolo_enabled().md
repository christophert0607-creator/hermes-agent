---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tools/approval.py"
type: "code"
community: "Community 70"
location: "L317"
tags:
  - graphify/code
  - graphify/INFERRED
  - community/Community_70
---

# is_current_session_yolo_enabled()

## Connections
- [[Return True when the active approval session has YOLO bypass enabled.]] - `rationale_for` [EXTRACTED]
- [[approval.py]] - `contains` [EXTRACTED]
- [[check_all_command_guards()]] - `calls` [INFERRED]
- [[check_dangerous_command()]] - `calls` [INFERRED]
- [[get_current_session_key()]] - `calls` [INFERRED]
- [[is_session_yolo_enabled()]] - `calls` [INFERRED]

#graphify/code #graphify/INFERRED #community/Community_70
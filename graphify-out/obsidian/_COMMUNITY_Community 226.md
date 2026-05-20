---
type: community
cohesion: 0.09
members: 23
---

# Community 226

**Cohesion:** 0.09 - loosely connected
**Members:** 23 nodes

## Members
- [[.test_clear_session_removes_session_yolo_state()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_yolo_mode.py
- [[.test_combined_guard_bypasses_yolo_mode()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_yolo_mode.py
- [[.test_dangerous_command_approved_in_yolo_mode()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_yolo_mode.py
- [[.test_dangerous_command_blocked_normally()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_yolo_mode.py
- [[.test_session_scoped_yolo_bypasses_combined_guard_only_for_current_session()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_yolo_mode.py
- [[.test_session_scoped_yolo_only_bypasses_current_session()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_yolo_mode.py
- [[.test_yolo_mode_empty_string_does_not_bypass()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_yolo_mode.py
- [[.test_yolo_mode_not_set_by_default()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_yolo_mode.py
- [[.test_yolo_mode_works_for_all_patterns()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_yolo_mode.py
- [[Combined guard should honor session-scoped YOLO without affecting others.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_yolo_mode.py
- [[Empty string for HERMES_YOLO_MODE should not trigger bypass.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_yolo_mode.py
- [[Gateway yolo should only bypass approvals for the active session.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_yolo_mode.py
- [[HERMES_YOLO_MODE should not be set by default.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_yolo_mode.py
- [[Session cleanup must remove YOLO bypass state.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_yolo_mode.py
- [[TestYoloMode]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_yolo_mode.py
- [[Tests for --yolo (HERMES_YOLO_MODE) approval bypass.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_yolo_mode.py
- [[The new combined guard should preserve yolo bypass semantics.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_yolo_mode.py
- [[When HERMES_YOLO_MODE is set, all dangerous commands are auto-approved.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_yolo_mode.py
- [[With HERMES_YOLO_MODE, dangerous commands are auto-approved.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_yolo_mode.py
- [[Without yolo mode, dangerous commands in interactive mode require approval.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_yolo_mode.py
- [[Yolo mode bypasses all dangerous patterns, not just some.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_yolo_mode.py
- [[_clear_approval_state()_1]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_yolo_mode.py
- [[test_yolo_mode.py]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_yolo_mode.py

## Live Query (requires Dataview plugin)

```dataview
TABLE source_file, type FROM #community/Community_226
SORT file.name ASC
```

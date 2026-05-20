---
type: community
cohesion: 0.12
members: 17
---

# Community 274

**Cohesion:** 0.12 - loosely connected
**Members:** 17 nodes

## Members
- [[.test_dotdot_in_file_path()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_skill_view_traversal.py
- [[.test_dotdot_nested()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_skill_view_traversal.py
- [[.test_legitimate_file_still_works()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_skill_view_traversal.py
- [[.test_no_file_path_shows_skill()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_skill_view_traversal.py
- [[.test_sensitive_file_not_leaked()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_skill_view_traversal.py
- [[.test_symlink_escape_blocked()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_skill_view_traversal.py
- [[Calling skill_view without file_path should return the SKILL.md.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_skill_view_traversal.py
- [[Create a fake skills directory with one skill and a sensitive file outside.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_skill_view_traversal.py
- [[Direct .. traversal should be rejected.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_skill_view_traversal.py
- [[Even if traversal somehow passes, sensitive content must not leak.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_skill_view_traversal.py
- [[Nested .. traversal should also be rejected.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_skill_view_traversal.py
- [[Symlinks pointing outside the skill directory should be blocked.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_skill_view_traversal.py
- [[TestPathTraversalBlocked]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_skill_view_traversal.py
- [[Tests for path traversal prevention in skill_view.  Regression tests for issue]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_skill_view_traversal.py
- [[Valid paths within the skill directory should work normally.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_skill_view_traversal.py
- [[fake_skills()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_skill_view_traversal.py
- [[test_skill_view_traversal.py]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_skill_view_traversal.py

## Live Query (requires Dataview plugin)

```dataview
TABLE source_file, type FROM #community/Community_274
SORT file.name ASC
```

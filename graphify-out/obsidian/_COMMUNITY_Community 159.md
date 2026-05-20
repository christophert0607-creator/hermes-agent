---
type: community
cohesion: 0.07
members: 34
---

# Community 159

**Cohesion:** 0.07 - loosely connected
**Members:** 34 nodes

## Members
- [[.test_dot_prefix_not_false_positive()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_hidden_dir_filter.py
- [[.test_git_dir_filtered()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_hidden_dir_filter.py
- [[.test_github_dir_filtered()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_hidden_dir_filter.py
- [[.test_hub_quarantine_filtered()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_hidden_dir_filter.py
- [[.test_nested_skill_not_filtered()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_hidden_dir_filter.py
- [[.test_normal_skill_not_filtered()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_hidden_dir_filter.py
- [[.test_old_filter_misses_git_on_windows_path()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_hidden_dir_filter.py
- [[.test_old_filter_misses_hub_on_windows_path()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_hidden_dir_filter.py
- [[.test_old_filter_works_on_unix_path()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_hidden_dir_filter.py
- [[.test_parts_contains_hidden_dir()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_hidden_dir_filter.py
- [[.test_parts_does_not_contain_combined_string()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_hidden_dir_filter.py
- [[A SKILL.md inside .git must be filtered out.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_hidden_dir_filter.py
- [[A SKILL.md inside .github must be filtered out.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_hidden_dir_filter.py
- [[A SKILL.md inside .hubquarantine must be filtered out.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_hidden_dir_filter.py
- [[A deeply nested regular skill must NOT be filtered out.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_hidden_dir_filter.py
- [[A regular skill SKILL.md must NOT be filtered out.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_hidden_dir_filter.py
- [[A skill dir starting with dot but not in the filter list passes.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_hidden_dir_filter.py
- [[Demonstrate the bug hardcoded '' never matches Windows backslash paths.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_hidden_dir_filter.py
- [[Old filter fails to catch .git in a Windows-style path string.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_hidden_dir_filter.py
- [[Old filter fails to catch .hub in a Windows-style path string.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_hidden_dir_filter.py
- [[Old filter works fine on Unix paths (the original platform).]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_hidden_dir_filter.py
- [[Path.parts includes each directory component individually.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_hidden_dir_filter.py
- [[Path.parts splits by separator, not by substring.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_hidden_dir_filter.py
- [[TestNewFilterCrossPlatform]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_hidden_dir_filter.py
- [[TestOldFilterBrokenOnWindows]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_hidden_dir_filter.py
- [[TestWindowsPathParts]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_hidden_dir_filter.py
- [[Tests for the hidden directory filter in skills listing.  Regression test the o]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_hidden_dir_filter.py
- [[The BROKEN filter that used hardcoded forward slashes.      Returns True when th]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_hidden_dir_filter.py
- [[The FIXED filter using Path.parts.      Returns True when the path SHOULD be fil]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_hidden_dir_filter.py
- [[The fixed filter works on both Windows and Unix paths.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_hidden_dir_filter.py
- [[Verify Path.parts correctly splits on the native separator.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_hidden_dir_filter.py
- [[_new_filter_matches()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_hidden_dir_filter.py
- [[_old_filter_matches()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_hidden_dir_filter.py
- [[test_hidden_dir_filter.py]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_hidden_dir_filter.py

## Live Query (requires Dataview plugin)

```dataview
TABLE source_file, type FROM #community/Community_159
SORT file.name ASC
```

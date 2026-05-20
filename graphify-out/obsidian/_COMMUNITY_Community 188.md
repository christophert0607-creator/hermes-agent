---
type: community
cohesion: 0.10
members: 28
---

# Community 188

**Cohesion:** 0.10 - loosely connected
**Members:** 28 nodes

## Members
- [[.test_both_agree_on_completely_outside_path()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_symlink_prefix_confusion.py
- [[.test_both_agree_on_real_subpath()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_symlink_prefix_confusion.py
- [[.test_new_check_catches_sibling_with_shared_prefix()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_symlink_prefix_confusion.py
- [[.test_old_check_misses_sibling_with_shared_prefix()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_symlink_prefix_confusion.py
- [[.test_skill_dir_itself_allowed()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_symlink_prefix_confusion.py
- [[.test_symlink_to_parent_dir_blocked()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_symlink_prefix_confusion.py
- [[.test_symlink_to_sibling_prefix_dir_detected()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_symlink_prefix_confusion.py
- [[.test_symlink_within_skill_dir_allowed()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_symlink_prefix_confusion.py
- [[A symlink from axolotl to axolotl-backdoor must be caught.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_symlink_prefix_confusion.py
- [[A symlink pointing outside (to parent) is blocked.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_symlink_prefix_confusion.py
- [[A symlink that stays within the skill directory is fine.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_symlink_prefix_confusion.py
- [[Both checks allow a genuine subpath.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_symlink_prefix_confusion.py
- [[Both checks block a path that's completely outside.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_symlink_prefix_confusion.py
- [[Check if we can create symlinks (needs admindev-mode on Windows).]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_symlink_prefix_confusion.py
- [[Old startswith check fails on sibling dirs that share a prefix.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_symlink_prefix_confusion.py
- [[Requesting the skill directory itself is fine.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_symlink_prefix_confusion.py
- [[Test the full symlink scenario with real filesystem symlinks.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_symlink_prefix_confusion.py
- [[TestPrefixConfusionRegression]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_symlink_prefix_confusion.py
- [[TestSymlinkEscapeWithActualSymlinks]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_symlink_prefix_confusion.py
- [[Tests for the symlink boundary check prefix confusion fix in skills_guard.py.  R]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_symlink_prefix_confusion.py
- [[The BROKEN check that used startswith without separator.      Returns True when]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_symlink_prefix_confusion.py
- [[The FIXED check using is_relative_to().      Returns True when the path is OUTSI]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_symlink_prefix_confusion.py
- [[The core bug startswith() can't distinguish directory boundaries.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_symlink_prefix_confusion.py
- [[_can_symlink()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_symlink_prefix_confusion.py
- [[_new_check_escapes()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_symlink_prefix_confusion.py
- [[_old_check_escapes()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_symlink_prefix_confusion.py
- [[is_relative_to() correctly rejects sibling dirs.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_symlink_prefix_confusion.py
- [[test_symlink_prefix_confusion.py]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_symlink_prefix_confusion.py

## Live Query (requires Dataview plugin)

```dataview
TABLE source_file, type FROM #community/Community_188
SORT file.name ASC
```

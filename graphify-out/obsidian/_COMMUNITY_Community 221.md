---
type: community
cohesion: 0.09
members: 23
---

# Community 221

**Cohesion:** 0.09 - loosely connected
**Members:** 23 nodes

## Members
- [[.test_adds_missing_trailing_newline()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_config.py
- [[.test_preserves_clean_file()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_config.py
- [[.test_preserves_comments_and_blanks()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_config.py
- [[.test_sanitize_env_file_noop_on_clean_file()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_config.py
- [[.test_sanitize_env_file_returns_fix_count()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_config.py
- [[.test_save_env_value_fixes_corruption_on_write()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_config.py
- [[.test_splits_concatenated_keys()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_config.py
- [[.test_three_concatenated_keys()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_config.py
- [[.test_unknown_keys_not_split()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_config.py
- [[.test_value_ending_with_digits_still_splits()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_config.py
- [[.test_value_with_equals_sign_not_split()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_config.py
- [[A value containing '=' shouldn't be falsely split (lowercase in value).]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_config.py
- [[A well-formed .env file passes through unchanged (modulo trailing newlines).]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_config.py
- [[Concatenation is detected even when value ends with digits.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_config.py
- [[Lines missing trailing newline get one added.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_config.py
- [[No changes when file is already clean.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_config.py
- [[TestSanitizeEnvLines]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_config.py
- [[Tests for .env file corruption repair.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_config.py
- [[Three known keys on one line all get separated.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_config.py
- [[Two KEY=VALUE pairs jammed on one line get split.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_config.py
- [[Unknown key names on one line are NOT split (avoids false positives).]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_config.py
- [[sanitize_env_file reports how many entries were fixed.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_config.py
- [[save_env_value sanitizes corrupted lines when writing a new key.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_config.py

## Live Query (requires Dataview plugin)

```dataview
TABLE source_file, type FROM #community/Community_221
SORT file.name ASC
```

## Connections to other communities
- 1 edge to [[_COMMUNITY_Community 0]]

## Top bridge nodes
- [[TestSanitizeEnvLines]] - degree 13, connects to 1 community
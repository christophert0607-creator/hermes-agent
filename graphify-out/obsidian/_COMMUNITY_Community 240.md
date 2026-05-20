---
type: community
cohesion: 0.10
members: 20
---

# Community 240

**Cohesion:** 0.10 - loosely connected
**Members:** 20 nodes

## Members
- [[Dev install falls back to Path(__file__).parent.parent when HERMES_HOME has no]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_update_check.py
- [[Returns None when .git directory doesn't exist anywhere.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_update_check.py
- [[Tests for the update check mechanism in hermes_cli.banner.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_update_check.py
- [[When cache is expired, check_for_updates should call git fetch.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_update_check.py
- [[When cache is fresh, check_for_updates should return cached value without callin]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_update_check.py
- [[Works fine when no profiles directory exists (single-profile setup).]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_update_check.py
- [[__version__ should be bare semver without a 'v' prefix.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_update_check.py
- [[_invalidate_update_cache() should delete .update_check from ALL profiles.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_update_check.py
- [[get_update_result() returns None when check hasn't completed within timeout.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_update_check.py
- [[prefetch_update_check() should return immediately without blocking.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_update_check.py
- [[test_check_for_updates_expired_cache()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_update_check.py
- [[test_check_for_updates_fallback_to_project_root()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_update_check.py
- [[test_check_for_updates_no_git_dir()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_update_check.py
- [[test_check_for_updates_uses_cache()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_update_check.py
- [[test_get_update_result_timeout()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_update_check.py
- [[test_invalidate_update_cache_clears_all_profiles()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_update_check.py
- [[test_invalidate_update_cache_no_profiles_dir()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_update_check.py
- [[test_prefetch_non_blocking()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_update_check.py
- [[test_update_check.py]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_update_check.py
- [[test_version_string_no_v_prefix()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_update_check.py

## Live Query (requires Dataview plugin)

```dataview
TABLE source_file, type FROM #community/Community_240
SORT file.name ASC
```

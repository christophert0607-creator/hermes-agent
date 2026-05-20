---
type: community
cohesion: 0.25
members: 8
---

# Community 372

**Cohesion:** 0.25 - loosely connected
**Members:** 8 nodes

## Members
- [[.test_atomic_write_creates_valid_yaml()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_config.py
- [[.test_no_leftover_temp_files()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_config.py
- [[.test_no_partial_write_on_crash()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_config.py
- [[Failed writes must clean up their temp files.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_config.py
- [[If save_config crashes mid-write, the previous file stays intact.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_config.py
- [[TestSaveConfigAtomicity]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_config.py
- [[The written file must be valid YAML matching the input.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_config.py
- [[Verify save_config uses atomic writes (tempfile + os.replace).]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_config.py

## Live Query (requires Dataview plugin)

```dataview
TABLE source_file, type FROM #community/Community_372
SORT file.name ASC
```

## Connections to other communities
- 1 edge to [[_COMMUNITY_Community 0]]

## Top bridge nodes
- [[TestSaveConfigAtomicity]] - degree 5, connects to 1 community
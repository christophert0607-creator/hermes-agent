---
type: community
cohesion: 0.11
members: 18
---

# Community 259

**Cohesion:** 0.11 - loosely connected
**Members:** 18 nodes

## Members
- [[.test_closed_loop_client_discarded()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/agent/test_crossloop_client_cache.py
- [[.test_different_loops_get_different_clients()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/agent/test_crossloop_client_cache.py
- [[.test_gateway_simulation_no_deadlock()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/agent/test_crossloop_client_cache.py
- [[.test_same_loop_reuses_client()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/agent/test_crossloop_client_cache.py
- [[.test_sync_clients_not_affected()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/agent/test_crossloop_client_cache.py
- [[A cached client whose loop has closed should be replaced.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/agent/test_crossloop_client_cache.py
- [[Clear the client cache before each test.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/agent/test_crossloop_client_cache.py
- [[Different event loops must get separate client instances.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/agent/test_crossloop_client_cache.py
- [[Return a unique mock client each time, simulating AsyncOpenAI creation.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/agent/test_crossloop_client_cache.py
- [[Simulate gateway mode _run_async spawns a thread with asyncio.run(),         wh]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/agent/test_crossloop_client_cache.py
- [[Sync clients (async_mode=False) should still be cached globally,         since h]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/agent/test_crossloop_client_cache.py
- [[TestCrossLoopCacheIsolation]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/agent/test_crossloop_client_cache.py
- [[Tests for cross-loop client cache isolation fix (2681).  Verifies that _get_cac]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/agent/test_crossloop_client_cache.py
- [[Verify async clients are cached per-event-loop, not globally.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/agent/test_crossloop_client_cache.py
- [[Within a single event loop, the same client should be returned.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/agent/test_crossloop_client_cache.py
- [[_clean_client_cache()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/agent/test_crossloop_client_cache.py
- [[_stub_resolve_provider_client()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/agent/test_crossloop_client_cache.py
- [[test_crossloop_client_cache.py]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/agent/test_crossloop_client_cache.py

## Live Query (requires Dataview plugin)

```dataview
TABLE source_file, type FROM #community/Community_259
SORT file.name ASC
```

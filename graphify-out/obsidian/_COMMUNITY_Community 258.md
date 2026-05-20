---
type: community
cohesion: 0.11
members: 18
---

# Community 258

**Cohesion:** 0.11 - loosely connected
**Members:** 18 nodes

## Members
- [[.test_del_becomes_noop()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_async_httpx_del_neuter.py
- [[.test_keeps_entries_without_loop()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_async_httpx_del_neuter.py
- [[.test_keeps_live_entries()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_async_httpx_del_neuter.py
- [[.test_neuter_graceful_without_sdk()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_async_httpx_del_neuter.py
- [[.test_neuter_idempotent()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_async_httpx_del_neuter.py
- [[.test_removes_stale_entries()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_async_httpx_del_neuter.py
- [[After neuter, __del__ should do nothing (no RuntimeError).]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_async_httpx_del_neuter.py
- [[Calling neuter twice doesn't break anything.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_async_httpx_del_neuter.py
- [[Entries with a closed loop should be evicted.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_async_httpx_del_neuter.py
- [[Entries with an open loop should be preserved.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_async_httpx_del_neuter.py
- [[Sync entries (cached_loop=None) should be preserved.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_async_httpx_del_neuter.py
- [[TestCleanupStaleAsyncClients]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_async_httpx_del_neuter.py
- [[TestNeuterAsyncHttpxDel]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_async_httpx_del_neuter.py
- [[Tests for the AsyncHttpxClientWrapper.__del__ neuter fix.  The OpenAI SDK's ``As]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_async_httpx_del_neuter.py
- [[Verify neuter_async_httpx_del replaces __del__ on the SDK class.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_async_httpx_del_neuter.py
- [[Verify stale cache entries are evicted and force-closed.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_async_httpx_del_neuter.py
- [[neuter_async_httpx_del doesn't raise if the openai SDK isn't installed.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_async_httpx_del_neuter.py
- [[test_async_httpx_del_neuter.py]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/run_agent/test_async_httpx_del_neuter.py

## Live Query (requires Dataview plugin)

```dataview
TABLE source_file, type FROM #community/Community_258
SORT file.name ASC
```

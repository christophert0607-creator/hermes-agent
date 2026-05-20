---
type: community
cohesion: 0.07
members: 37
---

# Community 143

**Cohesion:** 0.07 - loosely connected
**Members:** 37 nodes

## Members
- [[.test_cached_transport_survives_between_calls()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_model_tools_async_bridge.py
- [[.test_loop_not_closed_after_run_async()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_model_tools_async_bridge.py
- [[.test_parallel_workers_get_separate_loops()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_model_tools_async_bridge.py
- [[.test_same_loop_reused_across_calls()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_model_tools_async_bridge.py
- [[.test_two_consecutive_vision_dispatches()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_model_tools_async_bridge.py
- [[.test_vision_dispatch_keeps_loop_alive()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_model_tools_async_bridge.py
- [[.test_worker_loop_separate_from_main_loop()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_model_tools_async_bridge.py
- [[.test_worker_thread_loop_not_closed()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_model_tools_async_bridge.py
- [[.test_worker_thread_reuses_loop_across_calls()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_model_tools_async_bridge.py
- [[A transportfuture created in call 1 must be valid in call 2.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_model_tools_async_bridge.py
- [[A worker thread's loop must stay open after _run_async returns,         so cache]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_model_tools_async_bridge.py
- [[After dispatching vision_analyze via the registry, the event         loop must r]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_model_tools_async_bridge.py
- [[Build a fake LLM response matching async_call_llm's return shape.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_model_tools_async_bridge.py
- [[Consecutive _run_async calls should reuse the same loop.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_model_tools_async_bridge.py
- [[Different worker threads must get their own loops to avoid         contention (t]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_model_tools_async_bridge.py
- [[Multiple _run_async calls on the same worker thread should         reuse the sam]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_model_tools_async_bridge.py
- [[Regression tests for the _run_async() event-loop lifecycle.  These tests verify]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_model_tools_async_bridge.py
- [[Return the running event loop from inside a coroutine.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_model_tools_async_bridge.py
- [[Simulate an async client creating a transport on the current loop.      Returns]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_model_tools_async_bridge.py
- [[Simulate the full registry.dispatch('vision_analyze') chain and     verify the e]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_model_tools_async_bridge.py
- [[TestRunAsyncLoopLifecycle]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_model_tools_async_bridge.py
- [[TestRunAsyncWithRunningLoop]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_model_tools_async_bridge.py
- [[TestRunAsyncWorkerThread]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_model_tools_async_bridge.py
- [[TestVisionDispatchLoopSafety]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_model_tools_async_bridge.py
- [[The loop used by _run_async must still be open after the call.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_model_tools_async_bridge.py
- [[Two back-to-back vision_analyze dispatches must both succeed         and share t]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_model_tools_async_bridge.py
- [[Verify _run_async() keeps the event loop alive after returning.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_model_tools_async_bridge.py
- [[Verify worker threads get persistent per-thread loops (delegate_task fix).]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_model_tools_async_bridge.py
- [[When a loop is already running, _run_async falls back to a thread.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_model_tools_async_bridge.py
- [[Worker thread loops must be different from the main thread's         persistent]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_model_tools_async_bridge.py
- [[Write minimal bytes so vision_analyze_tool thinks download succeeded.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_model_tools_async_bridge.py
- [[_create_and_return_transport()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_model_tools_async_bridge.py
- [[_get_current_loop()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_model_tools_async_bridge.py
- [[_mock_vision_response()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_model_tools_async_bridge.py
- [[_write_fake_image()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_model_tools_async_bridge.py
- [[test_model_tools_async_bridge.py]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_model_tools_async_bridge.py
- [[test_run_async_from_async_context()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_model_tools_async_bridge.py

## Live Query (requires Dataview plugin)

```dataview
TABLE source_file, type FROM #community/Community_143
SORT file.name ASC
```

---
type: community
cohesion: 0.10
members: 20
---

# Community 239

**Cohesion:** 0.10 - loosely connected
**Members:** 20 nodes

## Members
- [[Base delay should double each attempt (before jitter).]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_retry_utils.py
- [[Concurrent calls should generally produce different delays.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_retry_utils.py
- [[Even with high attempt numbers, delay should not exceed max_delay.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_retry_utils.py
- [[First attempt delay should equal base_delay (with no jitter).]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_retry_utils.py
- [[Negative attempt should not crash and behaves like attempt=1.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_retry_utils.py
- [[Seed derivation should use per-call tick captured under lock.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_retry_utils.py
- [[Tests for agent.retry_utils jittered backoff.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_retry_utils.py
- [[Very large attempt numbers should not overflow and should return max_delay.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_retry_utils.py
- [[With jitter enabled, delays should vary across calls.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_retry_utils.py
- [[base_delay=0 should return max_delay (guard against busy-wait).]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_retry_utils.py
- [[test_backoff_adds_jitter()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_retry_utils.py
- [[test_backoff_attempt_1_is_base()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_retry_utils.py
- [[test_backoff_is_exponential()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_retry_utils.py
- [[test_backoff_negative_attempt_treated_as_one()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_retry_utils.py
- [[test_backoff_respects_max_delay()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_retry_utils.py
- [[test_backoff_thread_safety()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_retry_utils.py
- [[test_backoff_uses_locked_tick_for_seed()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_retry_utils.py
- [[test_backoff_with_extreme_attempt_returns_max()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_retry_utils.py
- [[test_backoff_with_zero_base_delay_returns_max()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_retry_utils.py
- [[test_retry_utils.py]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_retry_utils.py

## Live Query (requires Dataview plugin)

```dataview
TABLE source_file, type FROM #community/Community_239
SORT file.name ASC
```

---
type: community
cohesion: 0.03
members: 118
---

# Community 38

**Cohesion:** 0.03 - loosely connected
**Members:** 118 nodes

## Members
- [[._mock_handle()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[.setup_method()_2]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[.setup_method()_1]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[.setup_method()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[.teardown_method()_2]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[.teardown_method()_3]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[.teardown_method()_1]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[.teardown_method()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[.test_cache_invalidation()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[.test_compute_next_run_tz_aware()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[.test_create_job_stores_tz_aware_timestamps()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[.test_empty_timezone_uses_local()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[.test_ensure_aware_due_job_not_skipped_when_system_ahead()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[.test_ensure_aware_naive_preserves_absolute_time()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[.test_ensure_aware_normalizes_aware_to_hermes_tz()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[.test_format_unchanged()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[.test_get_due_jobs_handles_naive_timestamps()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[.test_get_due_jobs_naive_cross_timezone()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[.test_hermes_timezone_not_leaked_to_child()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[.test_invalid_timezone_falls_back()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[.test_parse_schedule_duration_uses_tz_aware_now()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[.test_returns_none_for_empty()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[.test_returns_none_for_invalid()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[.test_returns_zoneinfo_for_valid()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[.test_tz_injected_when_configured()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[.test_tz_not_injected_when_empty()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[.test_us_eastern()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[.test_utc_timezone()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[.test_valid_timezone_applies()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[Already-aware datetimes should be normalized to Hermes tz.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[Backward compat naive timestamps from before tz support don't crash.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[Changing env var + reset_cache picks up new timezone.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[Compute how late a job can be and still catch up instead of fast-forwarding.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[Compute the next run time for a schedule.      Returns ISO timestamp string, or]] - rationale - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[Create a new cron job.      Args         prompt The prompt to run (must be sel]] - rationale - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[Cron job storage and management.  Jobs are stored in ~.hermescronjobs.json Ou]] - rationale - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[Ensure cron directories exist with secure permissions.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[Get all jobs that are due to run now.      For recurring jobs (croninterval), i]] - rationale - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[HERMES_TIMEZONE itself must NOT appear in child env (only TZ).]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[Invalid timezone logs warning and falls back to server-local.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[List all jobs, optionally including disabled ones.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[Load all jobs from storage.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[Mark a job as having been run.          Updates last_run_at, last_status, increm]] - rationale - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[Naive past timestamps must be detected as due even when Hermes tz         is beh]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[New jobs store timezone-aware created_at and next_run_at.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[No timezone configured → server-local time (still tz-aware).]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[Normalize legacysingle-skill and multi-skill inputs into a unique ordered list.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[Parse duration string into minutes.          Examples         30m → 30]] - rationale - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[Parse schedule string into structured format.          Returns dict with]] - rationale - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[Pause a job without deleting it.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[Preemptively advance next_run_at for a recurring job before execution.      Call]] - rationale - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[Read the configured IANA timezone string (or empty string).      This does file]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_time.py
- [[Reproduce the actual bug system tz ahead of Hermes tz caused         overdue jo]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[Reset the hermes_time module cache (replacement for removed reset_cache).]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[Resume a paused job and compute the next future run from now.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[Return a job dict with canonical `skills` and legacy `skill` fields aligned.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[Return a one-shot run time if it is still eligible to fire.      One-shot jobs g]] - rationale - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[Return a timezone-aware datetime in Hermes configured timezone.      Backward co]] - rationale - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[Return the current time as a timezone-aware datetime.      If a valid timezone i]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_time.py
- [[Return the user's configured ZoneInfo, or None (meaning server-local).      Reso]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_time.py
- [[Save all jobs to storage.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[Save job output to file.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[Schedule a job to run on the next scheduler tick.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[Set directory to owner-only access (0700). No-op on Windows.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[Set file to owner-only readwrite (0600). No-op on Windows.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[Test the timezone-aware now() helper.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[TestCodeExecutionTZ]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[TestCronTimezone]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[TestGetTimezone]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[TestHermesTimeNow]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[Tests for timezone support (hermes_time module + integration points).  Covers]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[Timestamp formatting matches original strftime pattern.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[Timezone-aware clock for Hermes.  Provides a single ``now()`` helper that return]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_time.py
- [[USEastern timezone works (DST-aware zone).]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[Update a job by ID, refreshing derived schedule fields when needed.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[Validate and return a ZoneInfo, or None if invalid.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_time.py
- [[Verify TZ env var is passed to sandboxed child process via real execute_code.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[Verify cron paths use timezone-aware now().]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[When HERMES_TIMEZONE is not set, child process has no TZ.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[When HERMES_TIMEZONE is set, child process sees TZ env var.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[With a valid IANA timezone, now() returns time in that zone.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[_apply_skill_fields()]] - code - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[_compute_grace_seconds()]] - code - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[_ensure_aware must preserve the absolute instant for naive datetimes.          R]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[_ensure_aware()]] - code - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[_get_zoneinfo()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_time.py
- [[_import_execute_code()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[_normalize_skill_list()]] - code - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[_recoverable_oneshot_run_at()]] - code - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[_reset_hermes_time_cache()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[_resolve_timezone_name()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_time.py
- [[_secure_dir()_1]] - code - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[_secure_file()_1]] - code - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[advance_next_run()]] - code - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[compute_next_run returns tz-aware timestamps.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[compute_next_run()]] - code - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[create_job()]] - code - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[ensure_dirs()]] - code - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[get_due_jobs()]] - code - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[get_job()]] - code - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[get_timezone()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_time.py
- [[hermes_time.py]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_time.py
- [[jobs.py]] - code - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[list_jobs()]] - code - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[load_jobs()]] - code - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[mark_job_run()]] - code - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[now()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_time.py
- [[parse_duration()]] - code - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[parse_schedule('30m') should produce a tz-aware run_at.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[parse_schedule()]] - code - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[pause_job()]] - code - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[remove_job()]] - code - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[resume_job()]] - code - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[save_job_output()]] - code - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[save_jobs()]] - code - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[test_timezone.py]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/test_timezone.py
- [[trigger_job()]] - code - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py
- [[update_job()]] - code - /home/tsukii0607/.hermes/hermes-agent/cron/jobs.py

## Live Query (requires Dataview plugin)

```dataview
TABLE source_file, type FROM #community/Community_38
SORT file.name ASC
```

## Connections to other communities
- 2 edges to [[_COMMUNITY_Community 9]]
- 1 edge to [[_COMMUNITY_Community 1]]

## Top bridge nodes
- [[hermes_time.py]] - degree 9, connects to 2 communities
- [[jobs.py]] - degree 28, connects to 1 community
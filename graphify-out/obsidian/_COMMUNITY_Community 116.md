---
type: community
cohesion: 0.06
members: 45
---

# Community 116

**Cohesion:** 0.06 - loosely connected
**Members:** 45 nodes

## Members
- [[.__init__()_116]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_docker_environment.py
- [[.poll()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_docker_environment.py
- [[Explicit docker_env values should appear in _build_init_env_args.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_docker_environment.py
- [[Explicit docker_env values should be passed via -e at docker run time.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_docker_environment.py
- [[Explicit user volumes for workspace should take precedence over cwd mount.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_docker_environment.py
- [[Helper to construct DockerEnvironment with minimal required args.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_docker_environment.py
- [[Host cwd should not be mounted unless the caller explicitly opts in.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_docker_environment.py
- [[Mock subprocess.run to intercept docker run -d and docker version calls.      Re]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_docker_environment.py
- [[Opt-in docker cwd mounting should bind the host cwd to workspace.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_docker_environment.py
- [[Persistent mode should still prefer the configured host cwd at workspace.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_docker_environment.py
- [[Shell env vars take priority over .env file values in init env args.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_docker_environment.py
- [[When docker cannot be found, raise a clear error before container setup.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_docker_environment.py
- [[When docker is found outside PATH, preflight should use that resolved path.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_docker_environment.py
- [[When docker version times out, surface a helpful error instead of hanging.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_docker_environment.py
- [[When persistent=false, cleanup() must schedule docker stop + rm.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_docker_environment.py
- [[_FakePopen]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_docker_environment.py
- [[_build_init_env_args picks up forwarded env vars from .env file at init time.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_docker_environment.py
- [[_make_dummy_env()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_docker_environment.py
- [[_make_execute_only_env()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_docker_environment.py
- [[_mock_subprocess_run()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_docker_environment.py
- [[_normalize_env_dict should coerce intfloatbool to str.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_docker_environment.py
- [[_normalize_env_dict should reject invalid variable names.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_docker_environment.py
- [[_normalize_env_dict should reject listdict values.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_docker_environment.py
- [[_normalize_env_dict should return empty dict for non-dict input.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_docker_environment.py
- [[docker_env and docker_forward_env with different keys should both appear.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_docker_environment.py
- [[docker_forward_env should override docker_env for the same key.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_docker_environment.py
- [[test_auto_mount_disabled_by_default()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_docker_environment.py
- [[test_auto_mount_host_cwd_adds_volume()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_docker_environment.py
- [[test_auto_mount_replaces_persistent_workspace_bind()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_docker_environment.py
- [[test_auto_mount_skipped_when_workspace_already_mounted()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_docker_environment.py
- [[test_docker_env_and_forward_env_merge_in_init_args()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_docker_environment.py
- [[test_docker_env_appears_in_init_env_args()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_docker_environment.py
- [[test_docker_env_appears_in_run_command()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_docker_environment.py
- [[test_docker_environment.py]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_docker_environment.py
- [[test_ensure_docker_available_logs_and_raises_on_timeout()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_docker_environment.py
- [[test_ensure_docker_available_logs_and_raises_when_not_found()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_docker_environment.py
- [[test_ensure_docker_available_uses_resolved_executable()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_docker_environment.py
- [[test_forward_env_overrides_docker_env_in_init_args()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_docker_environment.py
- [[test_init_env_args_prefers_shell_env_over_hermes_dotenv()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_docker_environment.py
- [[test_init_env_args_uses_hermes_dotenv_for_allowlisted_env()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_docker_environment.py
- [[test_non_persistent_cleanup_removes_container()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_docker_environment.py
- [[test_normalize_env_dict_coerces_scalars()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_docker_environment.py
- [[test_normalize_env_dict_filters_invalid_keys()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_docker_environment.py
- [[test_normalize_env_dict_rejects_complex_values()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_docker_environment.py
- [[test_normalize_env_dict_rejects_non_dict()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_docker_environment.py

## Live Query (requires Dataview plugin)

```dataview
TABLE source_file, type FROM #community/Community_116
SORT file.name ASC
```

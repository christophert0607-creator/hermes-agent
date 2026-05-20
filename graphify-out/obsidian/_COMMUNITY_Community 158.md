---
type: community
cohesion: 0.09
members: 34
---

# Community 158

**Cohesion:** 0.09 - loosely connected
**Members:** 34 nodes

## Members
- [[.test_case_insensitive()_1]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_set_config_value.py
- [[.test_config_command_accepts_empty_string()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_set_config_value.py
- [[.test_config_command_rejects_missing_value()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_set_config_value.py
- [[.test_empty_string_routes_to_config()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_set_config_value.py
- [[.test_empty_string_routes_to_env()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_set_config_value.py
- [[.test_nested_key()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_set_config_value.py
- [[.test_simple_key()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_set_config_value.py
- [[.test_terminal_docker_cwd_mount_flag_goes_to_config_and_env()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_set_config_value.py
- [[.test_terminal_image_goes_to_config()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_set_config_value.py
- [[.test_terminal_ssh_prefix_routes_to_env()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_set_config_value.py
- [[.test_zero_routes_to_config()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_set_config_value.py
- [[Any key ending in _API_KEY or _TOKEN should route to .env.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_set_config_value.py
- [[Blanking a config key should write an empty string to config.yaml.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_set_config_value.py
- [[Blanking an API key should write an empty value to .env.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_set_config_value.py
- [[Keys in the hardcoded allowlist should always go to .env.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_set_config_value.py
- [[Keys should be uppercased regardless of input casing.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_set_config_value.py
- [[Point HERMES_HOME at a temp dir so tests never touch real config.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_set_config_value.py
- [[Regular config keys should go to config.yaml, NOT .env.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_set_config_value.py
- [[Setting a config key to '0' should write 0 to config.yaml.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_set_config_value.py
- [[TERMINAL_DOCKER_IMAGE doesn't match _API_KEY or _TOKEN, so config.yaml.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_set_config_value.py
- [[TestCatchAllPatterns]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_set_config_value.py
- [[TestConfigYamlRouting]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_set_config_value.py
- [[TestExplicitAllowlist]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_set_config_value.py
- [[TestFalsyValues]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_set_config_value.py
- [[Tests for set_config_value — verifying secrets route to .env and config to confi]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_set_config_value.py
- [[_isolated_hermes_home()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_set_config_value.py
- [[_read_config()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_set_config_value.py
- [[_read_env()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_set_config_value.py
- [[config set KEY '' should not exit — it should set the value.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_set_config_value.py
- [[config set should accept empty strings and falsy values like '0'.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_set_config_value.py
- [[config set with no value arg (None) should still exit.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_set_config_value.py
- [[test_api_key_suffix_routes_to_env()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_set_config_value.py
- [[test_explicit_key_routes_to_env()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_set_config_value.py
- [[test_set_config_value.py]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/hermes_cli/test_set_config_value.py

## Live Query (requires Dataview plugin)

```dataview
TABLE source_file, type FROM #community/Community_158
SORT file.name ASC
```

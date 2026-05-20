---
type: community
cohesion: 0.03
members: 136
---

# Community 31

**Cohesion:** 0.03 - loosely connected
**Members:** 136 nodes

## Members
- [[ACP auth helpers — detect the currently configured Hermes provider.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/acp_adapter/auth.py
- [[Check if a credential source has been suppressed by the user.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Clear active_provider in auth.json without deleting credentials.     Used when t]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Clear auth state for a provider.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Clear auth state for a provider. Used by `hermes logout`.     If provider_id is]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Cross-process advisory lock for auth.json reads+writes.  Reentrant.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Deprecated use 'hermes model' or 'hermes setup' instead.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Detect if running in an SSH session where webbrowser.open() won't work.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Determine which inference provider to use.      Priority (when requested=auto]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Fetch available model IDs from the Nous inference API.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Generic auth status dispatcher.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Interactive model selection. Puts current_model first with a marker. Returns cho]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Map auth failures to concise user-facing guidance.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Mark a credential source as suppressed so it won't be re-seeded.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Mint (or reuse) a short-lived inference API key.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Nous Portal device authorization flow.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[OpenAI Codex login via device code flow. Tokens stored in ~.hermesauth.json.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[POST to the device code endpoint. Returns device_code, user_code, etc.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Persist one provider's credential pool under auth.json.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Poll the token endpoint until the user approves or the code expires.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Probe z.ai endpoints to find one that accepts this API key.      Returns {id]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Read Codex OAuth tokens from Hermes auth store (~.hermesauth.json).          R]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Refresh Codex OAuth tokens without mutating Hermes auth state.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Refresh Codex access token using the refresh token.          Saves the new token]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Refresh Nous OAuth from a state dict. Thin wrapper around refresh_nous_oauth_pur]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Refresh Nous OAuth state without mutating auth.json.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Reset config.yaml provider back to auto after logout.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Resolve API key and base URL for an API-key provider.      Returns dict with pr]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Resolve Nous inference credentials for runtime use.      Ensures access_token is]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Resolve a refresh-aware Nous Portal access token for managed tool gateways.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Resolve an API-key provider's token and indicate where it came from.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Resolve runtime credentials from Hermes's own Codex token store.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Resolve runtime details for local subprocess-backed providers.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Resolve the active Hermes runtime provider, or None if unavailable.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/acp_adapter/auth.py
- [[Return True if Hermes can resolve any runtime provider credentials.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/acp_adapter/auth.py
- [[Return True only if the user has explicitly configured this provider.      Check]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Return True when a configured secret looks usable, not emptyplaceholder.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Return a helpful hint string when provider resolution fails.      Checks for com]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Return a short hash fingerprint for telemetry without leaking token bytes.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Return a token from ``gh auth token`` when the GitHub CLI is available._1]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Return candidate ``gh`` binary paths, including common Homebrew installs._1]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Return persisted auth state for a provider, or None.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Return the correct Kimi base URL based on the API key prefix.      If the user h]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Return the correct Z.AI base URL by probing endpoints.      If the user has expl]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Return the currently active provider ID from auth store.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Return the persisted credential pool, or one provider slice.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Run the Nous device-code flow and return full OAuth state without persisting.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Run the OpenAI device code login flow and return credentials dict.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Save Codex OAuth tokens to Hermes auth store (~.hermesauth.json).]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Save the selected model to config.yaml (single source of truth).      The model]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Status snapshot for API-key providers (z.ai, Kimi, MiniMax).]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Status snapshot for Codex auth.          Checks the credential pool first (where]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Status snapshot for `hermes status` output.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Status snapshot for providers that run a local subprocess.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Try to read tokens from ~.codexauth.json (Codex CLI shared file).          Ret]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[Update config.yaml and auth.json to reflect the active provider.      When defa]] - rationale - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[_agent_key_is_usable()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[_auth_file_path()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[_auth_lock_path()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[_auth_store_lock()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[_codex_access_token_is_expiring()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[_codex_device_code_login()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[_coerce_ttl_seconds()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[_decode_jwt_claims()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[_get_config_hint_for_unknown_provider()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[_gh_cli_candidates()_1]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[_import_codex_cli_tokens()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[_is_expiring()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[_is_remote_session()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[_load_auth_store()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[_load_provider_state()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[_login_nous()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[_login_openai_codex()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[_mint_agent_key()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[_nous_device_code_login()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[_oauth_trace()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[_oauth_trace_enabled()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[_optional_base_url()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[_parse_iso_timestamp()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[_poll_for_token()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[_prompt_model_selection()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[_qwen_access_token_is_expiring()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[_qwen_cli_auth_path()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[_read_codex_tokens()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[_read_qwen_cli_tokens()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[_refresh_access_token()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[_refresh_codex_auth_tokens()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[_refresh_qwen_cli_tokens()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[_request_device_code()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[_reset_config_provider()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[_resolve_api_key_provider_secret()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[_resolve_kimi_base_url()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[_resolve_verify()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[_resolve_zai_base_url()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[_save_auth_store()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[_save_codex_tokens()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[_save_model_choice()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[_save_provider_state()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[_save_qwen_cli_tokens()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[_token_fingerprint()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[_try_gh_cli_token()_1]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[_update_config_for_provider()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[auth.py]] - code - /home/tsukii0607/.hermes/hermes-agent/acp_adapter/auth.py
- [[clear_provider_auth()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[deactivate_provider()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[detect_provider()]] - code - /home/tsukii0607/.hermes/hermes-agent/acp_adapter/auth.py
- [[detect_zai_endpoint()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[fetch_nous_models()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[format_auth_error()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[get_active_provider()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[get_api_key_provider_status()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[get_auth_status()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[get_codex_auth_status()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[get_external_process_provider_status()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[get_nous_auth_status()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[get_provider_auth_state()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[get_qwen_auth_status()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[has_provider()]] - code - /home/tsukii0607/.hermes/hermes-agent/acp_adapter/auth.py
- [[has_usable_secret()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[is_provider_explicitly_configured()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[is_source_suppressed()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[login_command()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[logout_command()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[read_credential_pool()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[refresh_codex_oauth_pure()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[refresh_nous_oauth_from_state()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[refresh_nous_oauth_pure()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[resolve_api_key_provider_credentials()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[resolve_codex_runtime_credentials()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[resolve_external_process_provider_credentials()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[resolve_nous_access_token()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[resolve_nous_runtime_credentials()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[resolve_provider()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[resolve_qwen_runtime_credentials()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[suppress_credential_source()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py
- [[write_credential_pool()]] - code - /home/tsukii0607/.hermes/hermes-agent/hermes_cli/auth.py

## Live Query (requires Dataview plugin)

```dataview
TABLE source_file, type FROM #community/Community_31
SORT file.name ASC
```

## Connections to other communities
- 16 edges to [[_COMMUNITY_Community 1]]
- 1 edge to [[_COMMUNITY_Community 9]]
- 1 edge to [[_COMMUNITY_Community 6]]
- 1 edge to [[_COMMUNITY_Community 24]]

## Top bridge nodes
- [[auth.py]] - degree 83, connects to 3 communities
- [[resolve_nous_runtime_credentials()]] - degree 16, connects to 1 community
- [[resolve_nous_access_token()]] - degree 13, connects to 1 community
- [[_login_nous()]] - degree 12, connects to 1 community
- [[_read_codex_tokens()]] - degree 7, connects to 1 community
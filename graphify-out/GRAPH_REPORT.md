# Graph Report - /home/tsukii0607/.hermes/hermes-agent  (2026-04-12)

## Corpus Check
- Large corpus: 1354 files · ~2,219,666 words. Semantic extraction will be expensive (many Claude tokens). Consider running on a subfolder, or use --no-semantic to run AST-only.

## Summary
- 28783 nodes · 66930 edges · 634 communities detected
- Extraction: 41% EXTRACTED · 59% INFERRED · 0% AMBIGUOUS · INFERRED: 39401 edges (avg confidence: 0.5)
- Token cost: 0 input · 0 output

## God Nodes (most connected - your core abstractions)
1. `Platform` - 2644 edges
2. `PlatformConfig` - 2281 edges
3. `MessageEvent` - 1498 edges
4. `MessageType` - 1376 edges
5. `SendResult` - 1199 edges
6. `BasePlatformAdapter` - 1138 edges
7. `AIAgent` - 1092 edges
8. `GatewayConfig` - 921 edges
9. `SessionSource` - 784 edges
10. `SessionDB` - 770 edges

## Surprising Connections (you probably didn't know these)
- `Hermes MCP Server — expose messaging conversations as MCP tools.  Starts a stdio` --uses--> `SessionDB`  [INFERRED]
  /home/tsukii0607/.hermes/hermes-agent/mcp_serve.py → /home/tsukii0607/.hermes/hermes-agent/hermes_state.py
- `Return the sessions directory using HERMES_HOME.` --uses--> `SessionDB`  [INFERRED]
  /home/tsukii0607/.hermes/hermes-agent/mcp_serve.py → /home/tsukii0607/.hermes/hermes-agent/hermes_state.py
- `Get a SessionDB instance for reading message transcripts.` --uses--> `SessionDB`  [INFERRED]
  /home/tsukii0607/.hermes/hermes-agent/mcp_serve.py → /home/tsukii0607/.hermes/hermes-agent/hermes_state.py
- `Load the gateway sessions.json index directly.      Returns a dict of session_ke` --uses--> `SessionDB`  [INFERRED]
  /home/tsukii0607/.hermes/hermes-agent/mcp_serve.py → /home/tsukii0607/.hermes/hermes-agent/hermes_state.py
- `Load the cached channel directory for available targets.` --uses--> `SessionDB`  [INFERRED]
  /home/tsukii0607/.hermes/hermes-agent/mcp_serve.py → /home/tsukii0607/.hermes/hermes-agent/hermes_state.py

## Communities

### Community 0 - "Community 0"
Cohesion: 0.0
Nodes (2477): APIServerAdapter, body_limit_middleware(), check_api_server_requirements(), cors_middleware(), _derive_chat_session_id(), _extract_output_items(), _IdempotencyCache, _make_request_fingerprint() (+2469 more)

### Community 1 - "Community 1"
Cohesion: 0.0
Nodes (1114): AuthError, Structured auth error with UX mapping hints., AutoSuggest, BasePlatformAdapter, BlueBubblesAdapter, _normalize_server_url(), _redact(), _strip_markdown() (+1106 more)

### Community 2 - "Community 2"
Cohesion: 0.0
Nodes (840): CheckpointManager, _dir_file_count(), format_checkpoint_list(), _git_env(), _init_shadow_repo(), _parse_shortstat(), Checkpoint Manager — Transparent filesystem snapshots via shadow git repos.  Cre, Initialise shadow repo if needed.  Returns error string or None. (+832 more)

### Community 3 - "Community 3"
Cohesion: 0.0
Nodes (581): _accent_hex(), _active_profile_name(), _all_profile_host_configs(), _build_compact_banner(), _busy_command(), ChatConsole, _cleanup_worktree(), clone_honcho_for_profile() (+573 more)

### Community 4 - "Community 4"
Cohesion: 0.01
Nodes (408): BaseEnvironment, cache_audio_from_bytes(), cache_audio_from_url(), cache_document_from_bytes(), cache_image_from_bytes(), cache_image_from_url(), cleanup(), cleanup_document_cache() (+400 more)

### Community 5 - "Community 5"
Cohesion: 0.01
Nodes (315): DeepSeekV31ToolCallParser, DeepSeek V3.1 tool call parser.  Similar to V3 but with a slightly different for, Parser for DeepSeek V3.1 tool calls.      Slightly different regex than V3: func, DeepSeekV3ToolCallParser, DeepSeek V3 tool call parser.  Format uses special unicode tokens:     <｜tool▁ca, Parser for DeepSeek V3 tool calls.      Uses special unicode tokens with fullwid, Parses the input text and extracts all available tool calls., _deserialize_value() (+307 more)

### Community 6 - "Community 6"
Cohesion: 0.01
Nodes (257): ProviderConfig, Describes a known inference provider., AnthropicAuxiliaryClient, _AnthropicChatShim, _AnthropicCompletionsAdapter, async_call_llm(), AsyncAnthropicAuxiliaryClient, _AsyncAnthropicChatShim (+249 more)

### Community 7 - "Community 7"
Cohesion: 0.01
Nodes (283): _build_safe_env(), _build_utility_schemas(), _check_message_handler_support(), _connect_server(), _convert_mcp_schema(), _discover_and_register_server(), discover_mcp_tools(), _ensure_mcp_loop() (+275 more)

### Community 8 - "Community 8"
Cohesion: 0.01
Nodes (276): ABC, _build_summary(), _check_structure(), content_hash(), _determine_verdict(), Finding, format_scan_report(), _get_configured_model() (+268 more)

### Community 9 - "Community 9"
Cohesion: 0.01
Nodes (470): _api_key_default_label(), auth_add_command(), auth_command(), auth_list_command(), auth_remove_command(), auth_reset_command(), _display_source(), _format_exhausted_status() (+462 more)

### Community 10 - "Community 10"
Cohesion: 0.01
Nodes (319): AgentResult, _extract_reasoning_from_message(), HermesAgentLoop, HermesAgentLoop -- Reusable Multi-Turn Agent Engine  Runs the hermes-agent tool-, Runs hermes-agent's tool-calling loop using standard OpenAI-spec tool calling., Initialize the agent loop.          Args:             server: Server object with, Execute the full agent loop using standard OpenAI tool calling.          Args:, Replace the global tool executor with a new one of the given size.      Called b (+311 more)

### Community 11 - "Community 11"
Cohesion: 0.01
Nodes (199): ExecuteResult, FileOperations, _get_safe_write_root(), _is_write_denied(), LintResult, PatchResult, Return True if path is on the write deny list., Fallback search using grep. (+191 more)

### Community 12 - "Community 12"
Cohesion: 0.01
Nodes (111): _attachment_placeholder(), _build_create_message_body(), _build_create_message_request(), _build_file_upload_body(), _build_file_upload_request(), _build_get_application_request(), _build_get_chat_request(), _build_get_message_request() (+103 more)

### Community 13 - "Community 13"
Cohesion: 0.01
Nodes (171): build_execute_code_schema(), check_sandbox_requirements(), _env_temp_dir(), execute_code(), _execute_remote(), generate_hermes_tools_module(), _get_or_create_env(), _kill_process_group() (+163 more)

### Community 14 - "Community 14"
Cohesion: 0.02
Nodes (139): Normalize summary text to the current compaction handoff format., Extract the call ID from a tool_call entry (dict or SimpleNamespace)., ContextEngine, Abstract base class for pluggable context engines.  A context engine controls ho, Called when a new conversation session begins.          Use this to load persist, Called at real session boundaries (CLI exit, /reset, gateway expiry).          U, Called on /new or /reset. Reset per-session state.          Default resets compr, Return tool schemas this engine provides to the agent.          Default returns (+131 more)

### Community 15 - "Community 15"
Cohesion: 0.02
Nodes (98): _load_env(), main(), CLI entry point for the hermes-agent ACP adapter.  Loads environment variables f, Route all logging to stderr so stdout stays clean for ACP stdio., Load .env from HERMES_HOME (default ``~/.hermes``)., Entry point: load env, configure logging, run the ACP agent., _setup_logging(), _available_commands() (+90 more)

### Community 16 - "Community 16"
Cohesion: 0.02
Nodes (81): apply_nous_managed_defaults(), apply_nous_provider_defaults(), _browser_label(), get_nous_subscription_features(), _has_agent_browser(), _model_config_dict(), NousFeatureState, NousSubscriptionFeatures (+73 more)

### Community 17 - "Community 17"
Cohesion: 0.02
Nodes (180): _apply_env_overrides(), check_config_version(), _coerce_bool(), config_command(), ConfigIssue, _deep_merge(), edit_config(), _ensure_default_soul_md() (+172 more)

### Community 18 - "Community 18"
Cohesion: 0.01
Nodes (75): _clear_session(), Tests for the dangerous command approval module., Replace for removed clear_session() — directly clear internal state., Regression tests: filenames starting with 'r' must NOT trigger recursive delete., Ensure all recursive delete flag styles are still caught., Newlines in commands must not bypass dangerous pattern detection., Detect remote code execution via process substitution., Detect tee writes to sensitive system files. (+67 more)

### Community 19 - "Community 19"
Cohesion: 0.02
Nodes (145): DebugSession, Shared debug session infrastructure for Hermes tools.  Replaces the identical DE, Per-tool debug session that records tool calls to a JSON log file.      Activate, Append a tool-call entry to the in-memory log., Flush the in-memory log to a JSON file in the logs directory., Return a summary dict suitable for returning from get_debug_session_info()., check_fal_api_key(), check_image_generation_requirements() (+137 more)

### Community 20 - "Community 20"
Cohesion: 0.01
Nodes (97): BatchRunner, _extract_reasoning_stats(), _extract_tool_stats(), main(), _normalize_tool_error_counts(), _normalize_tool_stats(), _process_batch_worker(), _process_single_prompt() (+89 more)

### Community 21 - "Community 21"
Cohesion: 0.01
Nodes (53): Tests for agent/anthropic_adapter.py — Anthropic Messages API adapter., Date-stamped model IDs should resolve via substring match., Unknown future models should get the highest known limit., User-specified max_tokens should be respected., max_tokens should be clamped to context_length if it's smaller., No clamping when context_length exceeds output limit., claude-3-5-sonnet' should match before 'claude-3-5'., Circular dict reference should be stringified, not infinite-loop. (+45 more)

### Community 22 - "Community 22"
Cohesion: 0.02
Nodes (137): build_channel_directory(), _build_discord(), _build_from_sessions(), _build_slack(), _channel_target_name(), format_directory_for_display(), load_directory(), _normalize_channel_query() (+129 more)

### Community 23 - "Community 23"
Cohesion: 0.03
Nodes (125): _check_hermes_model_warning(), CustomAutoResult, DirectAlias, _ensure_direct_aliases(), get_authenticated_provider_slugs(), list_authenticated_providers(), _load_direct_aliases(), ModelIdentity (+117 more)

### Community 24 - "Community 24"
Cohesion: 0.03
Nodes (113): build_oauth_auth(), _can_open_browser(), _find_free_port(), _get_token_dir(), HermesTokenStorage, _is_interactive(), _make_callback_handler(), OAuthNonInteractiveError (+105 more)

### Community 25 - "Community 25"
Cohesion: 0.02
Nodes (69): create_mcp_server(), EventBridge, _extract_attachments(), _extract_message_content(), _get_session_db(), _get_sessions_dir(), _load_channel_directory(), _load_sessions_index() (+61 more)

### Community 26 - "Community 26"
Cohesion: 0.03
Nodes (65): adapter(), _build_rtp_packet(), _ensure_discord_mock(), _fill_buffer(), _make_discord_adapter(), _make_event(), _make_receiver(), _make_runner() (+57 more)

### Community 27 - "Community 27"
Cohesion: 0.02
Nodes (80): mock_sd(), Tests for tools.voice_mode -- all mocked, no real microphone or API calls., Verify current_rms property updates in real-time for UI feedback., Verify that silence detection params can be configured., Bug: proc.wait(timeout) raised TimeoutExpired but process was not killed., WSL with PULSE_SERVER set should NOT block voice mode., Bug: stream.start() failure left stream unclosed., Bug: _on_silence_stop was read/written without lock in audio callback. (+72 more)

### Community 28 - "Community 28"
Cohesion: 0.03
Nodes (85): _count_tokens_for_entry(), _init_tokenizer_worker(), load_dataset_from_hf(), main(), merge_output_to_single_jsonl(), Load all datasets, filter by token count, then randomly sample from combined poo, Save samples to JSONL files for trajectory compression.          Args:         s, Run trajectory compression on the sampled data.          Args:         input_dir (+77 more)

### Community 29 - "Community 29"
Cohesion: 0.01
Nodes (47): Full-text search across session messages using FTS5.          Supports FTS5 quer, _sanitize_fts5_query(), sanitize_title(), db(), Tests for hermes_state.py — SessionDB SQLite CRUD, FTS5 search, export., Tests for unique title enforcement and title-based lookups., Setting a title already used by another session raises ValueError., A session can re-set its own title without error. (+39 more)

### Community 30 - "Community 30"
Cohesion: 0.01
Nodes (56): profile_env(), Comprehensive tests for hermes_cli.profiles module.  Tests cover: validation, di, Tests for create_profile()., Clone config gracefully skips files that don't exist in source., Tests for delete_profile()., Tests for list_profiles()., Tests for set_active_profile() / get_active_profile()., Tests for get_active_profile_name(). (+48 more)

### Community 31 - "Community 31"
Cohesion: 0.03
Nodes (135): _agent_key_is_usable(), _auth_file_path(), _auth_lock_path(), _auth_store_lock(), clear_provider_auth(), _codex_access_token_is_expiring(), _codex_device_code_login(), _coerce_ttl_seconds() (+127 more)

### Community 32 - "Community 32"
Cohesion: 0.04
Nodes (118): _build_user_local_paths(), _default_system_service_user(), _detect_venv_dir(), _ensure_linger_enabled(), _ensure_user_systemd_env(), find_gateway_pids(), gateway_command(), gateway_setup() (+110 more)

### Community 33 - "Community 33"
Cohesion: 0.05
Nodes (106): CloudBrowserProvider, Interface for cloud browser backends (Browserbase, Steel, etc.).      Implementa, _allow_private_urls(), browser_back(), _browser_cleanup_thread_worker(), browser_click(), browser_console(), _browser_eval() (+98 more)

### Community 34 - "Community 34"
Cohesion: 0.02
Nodes (50): clean_env(), mock_mistral_module(), Tests for tools.transcription_tools — three-provider STT pipeline.  Covers the f, Auto-detect: groq (free) is preferred over mistral (paid)., Auto-detect: mistral skipped when key is set but SDK is not installed., Explicit openai with no key returns none — no cross-provider fallback., When stt.provider is explicitly set, that choice is authoritative.     No silent, GH-1774: provider=local must not silently fall back to openai         even when (+42 more)

### Community 35 - "Community 35"
Cohesion: 0.04
Nodes (118): _apply_default_agent_settings(), check_auth(), _check_espeak_ng(), _clean_discord_user_ids(), _current_reasoning_effort(), _curses_prompt_choice(), _ensure_deps(), exchange_auth_code() (+110 more)

### Community 36 - "Community 36"
Cohesion: 0.02
Nodes (56): Tests for cron/scheduler.py — origin resolution, delivery routing, and error log, Agent appended [SILENT] after explanation text — must still suppress., deliver: 'telegram:My Group' resolves without display suffix., Failed jobs deliver regardless of [SILENT] in output., Verify _build_job_prompt always injects [SILENT] guidance., Cron hint tells agents their final response is auto-delivered., System guidance appears before the user's prompt text., Verify that a missing skill logs a warning and does not crash the job. (+48 more)

### Community 37 - "Community 37"
Cohesion: 0.02
Nodes (53): _force_local_terminal(), _mock_handle_function_call(), Verify json_parse, shell_quote, and retry helpers are generated., Integration tests using the mock dispatcher., Helper: run code with mocked handle_function_call., Script that just prints -- no tool calls., Sandboxed scripts can import modules that live at the repo root., Script calls terminal and prints the result. (+45 more)

### Community 38 - "Community 38"
Cohesion: 0.03
Nodes (85): get_timezone(), _get_zoneinfo(), now(), Timezone-aware clock for Hermes.  Provides a single ``now()`` helper that return, Read the configured IANA timezone string (or empty string).      This does file, Validate and return a ZoneInfo, or None if invalid., Return the user's configured ZoneInfo, or None (meaning server-local).      Reso, Return the current time as a timezone-aware datetime.      If a valid timezone i (+77 more)

### Community 39 - "Community 39"
Cohesion: 0.02
Nodes (58): _json_stdout(), _mock_run(), Tests for the tirith security scanning subprocess wrapper., Without HERMES_HOME set, falls back to ~/.hermes., Pre-set cached path to skip auto-install in scan tests.      Tests that specific, _resolve_tirith_path should expand ~ in configured path., Build a mock subprocess.CompletedProcess., ensure_installed must return immediately when download needed. (+50 more)

### Community 40 - "Community 40"
Cohesion: 0.02
Nodes (49): Tests for web backend client configuration and singleton behavior.  Coverage:, Shared gateway scheme should allow local plain-http vendor hosts., Unexpected shared gateway schemes should fail fast., An explicit Firecrawl gateway origin should override the shared domain., Default gateway origin should point at the Firecrawl vendor hostname., Explicit Firecrawl config should win over the gateway fallback., Auth lookup should read from HERMES_HOME/auth.json, not ~/.hermes/auth.json., Availability checks should not be pinned to module import state. (+41 more)

### Community 41 - "Community 41"
Cohesion: 0.03
Nodes (59): _make_mock_parent(), Heartbeat propagates child activity to parent during delegation.      Without th, Parent's _touch_activity is called while child.run_conversation blocks., Heartbeat thread is cleaned up when the child finishes., Heartbeat thread is cleaned up even when the child raises., When child has no current_tool, heartbeat uses last_activity_desc., Tests for delegation.reasoning_effort config override., Verify child gets parent's depth + 1. (+51 more)

### Community 42 - "Community 42"
Cohesion: 0.02
Nodes (42): Tests for gateway service management helpers., Without --all, stop uses systemd (if available) and does NOT call         the gl, With --all, stop uses systemd AND calls the global kill_gateway_processes()., Exit code 113 (\"Could not find service\") should also trigger bootstrap recover, launchd_stop must bootout the service so KeepAlive doesn't respawn it., launchd_stop silently handles exit codes 3/113 (job not loaded)., launchd_stop calls _wait_for_gateway_exit after bootout., Tests for _detect_venv_dir() virtualenv detection. (+34 more)

### Community 43 - "Community 43"
Cohesion: 0.02
Nodes (23): _make_adapter(), _make_fake_mautrix(), test_connect_fails_when_crypto_setup_raises(), test_connect_fails_when_encryption_true_but_no_e2ee_deps(), test_connect_registers_encrypted_event_handler_when_encryption_on(), test_connect_uses_configured_device_id_over_whoami(), test_connect_with_access_token_and_encryption(), test_disconnect_closes_api_session() (+15 more)

### Community 44 - "Community 44"
Cohesion: 0.03
Nodes (29): _make_skill(), Tests for tools/skills_tool.py — skill discovery and viewing., If no description in frontmatter, first non-header line is used., Helper to create a minimal skill directory., Disabled skills should not be viewable via skill_view., Non-disabled skills should be viewable normally., Tests for the platforms frontmatter field filtering., Skills without a platforms field should load on any OS. (+21 more)

### Community 45 - "Community 45"
Cohesion: 0.02
Nodes (28): Tests for agent/model_metadata.py — token estimation, context lengths, probing,, Ollama model:tag format must NOT be stripped., Value above 128K should return 128K., Very large number (>10M) should be rejected., Unicode chars are still 1 Python char each — 4 chars/token holds., Saving a different value for the same key overwrites it., Corrupted cache file is handled gracefully., YAML that loads but has wrong structure. (+20 more)

### Community 46 - "Community 46"
Cohesion: 0.03
Nodes (63): _cleanup_worktree(), git_repo(), _git_repo_root(), Tests for git worktree isolation (CLI --worktree / -w flag).  Verifies worktree, Test git repo root detection., Create a temporary git repo for testing., Two worktrees from the same repo are independent., Worktree should contain the repo's tracked files. (+55 more)

### Community 47 - "Community 47"
Cohesion: 0.03
Nodes (71): adapter(), auth_adapter(), _create_app(), _make_adapter(), test_agent_error_returns_500(), test_browser_origin_rejected_by_default(), test_chat_completions_requires_auth(), test_chat_completions_usage() (+63 more)

### Community 48 - "Community 48"
Cohesion: 0.02
Nodes (43): Tests for hermes_cli.plugins_cmd — the ``hermes plugins`` CLI subcommand., Extract plugin directory name from Git URLs., Verify alias routing in plugins_command()., Manifest reading edge cases., Test the install command., Test the update command., Reject path-traversal attempts while accepting valid names., Test the remove command. (+35 more)

### Community 49 - "Community 49"
Cohesion: 0.03
Nodes (20): _isolate_env(), Tests for the RetainDB memory plugin.  Covers: _Client HTTP client, _WriteQueue, Test the SQLite-backed write queue with real SQLite., Ensure HERMES_HOME and RETAINDB vars are isolated., Simulate crash: create rows, then new queue should replay them., Test the overlay formatter (pure function)., Test the main plugin class., Test the HTTP client with mocked requests. (+12 more)

### Community 50 - "Community 50"
Cohesion: 0.03
Nodes (92): check_nous_free_tier(), _copilot_catalog_ids(), _copilot_catalog_item_is_text_model(), copilot_default_headers(), copilot_model_api_mode(), curated_models_for_provider(), detect_provider_for_model(), _fetch_ai_gateway_models() (+84 more)

### Community 51 - "Community 51"
Cohesion: 0.02
Nodes (43): Tests for the hermes_cli models module., claude-opus-4-6 should resolve to anthropic provider., deepseek-chat should resolve to deepseek provider., Models belonging to the current provider should not trigger a switch., Models in the OpenRouter catalog should be found., Completely unknown model names should return None., nous/openrouter should never be auto-suggested as target provider., Tests for filter_nous_free_models — Nous Portal free-model policy. (+35 more)

### Community 52 - "Community 52"
Cohesion: 0.03
Nodes (62): make_message_cb(), make_step_cb(), make_thinking_cb(), make_tool_progress_cb(), Callback factories for bridging AIAgent events to ACP notifications.  Each facto, Create a ``thinking_callback`` for AIAgent., Create a ``step_callback`` for AIAgent.      Signature expected by AIAgent::, Create a callback that streams agent response text to the editor. (+54 more)

### Community 53 - "Community 53"
Cohesion: 0.03
Nodes (25): Tests for provider-aware `/model` validation in hermes_cli.models., custom:name:model → named custom provider., Triple syntax should handle whitespace., custom:name: with no model → treated as custom:name (bare)., GPT-5+ models should use Responses API (matching opencode)., gpt-5-mini is the exception — uses Chat Completions., Non-GPT-5 models use Chat Completions., When catalog shows both endpoints, model ID pattern wins. (+17 more)

### Community 54 - "Community 54"
Cohesion: 0.03
Nodes (10): _ensure_slack_mock(), _redirect_cache(), test_document_download_error_handled(), test_image_still_handled(), test_large_txt_not_injected(), test_md_document_injects_content(), test_oversized_document_skipped(), test_pdf_document_cached() (+2 more)

### Community 55 - "Community 55"
Cohesion: 0.02
Nodes (82): _apply_acrostic(), _apply_base64hint(), _apply_brackets(), _apply_bubble(), _apply_bubblespaced(), _apply_dotted(), _apply_dottedunicode(), _apply_fullwidth() (+74 more)

### Community 56 - "Community 56"
Cohesion: 0.02
Nodes (11): TestEscapeMdv2, TestFormatMessageBasic, TestFormatMessageBlockquote, TestFormatMessageBoldItalic, TestFormatMessageCodeBlocks, TestFormatMessageComplex, TestFormatMessageHeaders, TestFormatMessageLinks (+3 more)

### Community 57 - "Community 57"
Cohesion: 0.09
Nodes (25): backup_existing(), dump_yaml_file(), ensure_parent(), extract_markdown_entries(), ItemResult, load_yaml_file(), main(), merge_entries() (+17 more)

### Community 58 - "Community 58"
Cohesion: 0.03
Nodes (24): Tests for cron/jobs.py — schedule parsing, job CRUD, and due-job detection., Redirect cron storage to a temp directory., Agent succeeds but delivery fails — both tracked independently., Successful delivery clears the previous delivery error., Agent fails AND delivery fails — both errors recorded., Tests for advance_next_run() — crash-safety for recurring jobs., Interval jobs should have next_run_at bumped to the next future occurrence., Cron-expression jobs should have next_run_at bumped to the next occurrence. (+16 more)

### Community 59 - "Community 59"
Cohesion: 0.05
Nodes (50): _build_encrypted_rtp_packet(), _make_secret_key(), _make_voice_receiver(), Integration tests for Discord voice channel audio flow.  Uses real NaCl encrypti, End-to-end: real NaCl encrypt → _on_packet decrypt → buffer., Real NaCl encrypted packet → decrypted → buffered., Packet encrypted with wrong key → NaCl fails → not buffered., Packet from bot's own SSRC → ignored. (+42 more)

### Community 60 - "Community 60"
Cohesion: 0.06
Nodes (47): _account_dir(), _account_file(), _aes128_ecb_decrypt(), _aes128_ecb_encrypt(), _aes_padded_size(), _api_get(), _api_post(), _base_info() (+39 more)

### Community 61 - "Community 61"
Cohesion: 0.05
Nodes (35): cmd_add(), cmd_add_quiz(), cmd_delete(), cmd_delete_collection(), cmd_due(), cmd_export(), cmd_import(), cmd_list() (+27 more)

### Community 62 - "Community 62"
Cohesion: 0.03
Nodes (26): _clean_env(), _make_mock_client(), provider(), provider_with_config(), Tests for the Hindsight memory provider plugin.  Tests cover config loading, too, When no config file exists, falls back to env vars., Ensure no stale env vars leak between tests., Helper to get the kwargs from the aretain_batch call. (+18 more)

### Community 63 - "Community 63"
Cohesion: 0.04
Nodes (56): _make_adapter(), _make_event(), Tests for Matrix require-mention gating and auto-thread features., Default (require_mention=true): messages without mention are ignored., Default: messages with mention are processed, mention stripped., Bot mentioned via HTML pill should be processed., DMs always respond regardless of mention setting., DMs strip mention from body, matching Discord behavior. (+48 more)

### Community 64 - "Community 64"
Cohesion: 0.04
Nodes (35): _build_mock(), _ensure_slack_mock(), _install_telegram_mock(), _make_config(), Tests for tools/send_message_tool.py., Messages exceeding the platform limit are split into multiple sends., Bold+italic ***text*** survives tool-layer formatting., Blockquote '>' markers must survive formatting (not escaped to '&gt;'). (+27 more)

### Community 65 - "Community 65"
Cohesion: 0.04
Nodes (39): _make_sessions(), Tests for the interactive session browser (`hermes sessions browse`).  Covers: -, Invalid selection followed by valid one works., KeyboardInterrupt in fallback mode returns None., Fallback mode should display all session entries., When a session has a title, show it instead of the preview., When no title, show preview., Generate a list of fake rich-session dicts. (+31 more)

### Community 66 - "Community 66"
Cohesion: 0.03
Nodes (22): Tests for tools/vision_tools.py — URL validation, type hints, error logging., Verify _handle_vision_analyze returns an Awaitable and builds correct prompt., The handler must return an Awaitable (coroutine) since it's registered as async., The full prompt should incorporate the user's question., AUXILIARY_VISION_MODEL env var should override DEFAULT_VISION_MODEL., Without AUXILIARY_VISION_MODEL, model should be None (let call_llm resolve defau, Missing keys should default to empty strings, not raise., Verify that exc_info=True is used in error/warning log calls. (+14 more)

### Community 67 - "Community 67"
Cohesion: 0.04
Nodes (69): build_anthropic_client(), build_anthropic_kwargs(), _common_betas_for_base_url(), _convert_content_part_to_anthropic(), _convert_content_to_anthropic(), convert_messages_to_anthropic(), convert_tools_to_anthropic(), _detect_claude_code_version() (+61 more)

### Community 68 - "Community 68"
Cohesion: 0.04
Nodes (56): check_rl_api_keys(), check_rl_python_version(), _ensure_logs_dir(), EnvironmentInfo, _get_env_config_fields(), get_missing_keys(), _initialize_environments(), _monitor_training_run() (+48 more)

### Community 69 - "Community 69"
Cohesion: 0.04
Nodes (14): Tests for tools/skill_manager_tool.py — skill creation, editing, and deletion., Patch both SKILLS_DIR and get_all_skills_dirs so _find_skill searches     only t, _skill_dir(), TestCreateSkill, TestDeleteSkill, TestEditSkill, TestPatchSkill, TestRemoveFile (+6 more)

### Community 70 - "Community 70"
Cohesion: 0.04
Nodes (67): _approval_key_aliases(), _ApprovalEntry, approve_permanent(), approve_session(), check_all_command_guards(), check_dangerous_command(), clear_session(), detect_dangerous_command() (+59 more)

### Community 71 - "Community 71"
Cohesion: 0.05
Nodes (67): check_alias_collision(), _check_gateway_running(), _cleanup_gateway_service(), _count_skills(), create_profile(), create_wrapper_script(), _default_export_ignore(), delete_profile() (+59 more)

### Community 72 - "Community 72"
Cohesion: 0.06
Nodes (59): _build_agent(), _build_copilot_agent(), _codex_ack_message_response(), _codex_commentary_message_response(), _codex_incomplete_message_response(), _codex_message_response(), _codex_reasoning_only_response(), _codex_request_kwargs() (+51 more)

### Community 73 - "Community 73"
Cohesion: 0.07
Nodes (66): _apply_mcp_change(), _apply_toolset_change(), _configure_mcp_tools_interactive(), _configure_provider(), _configure_simple_requirements(), _configure_tool_category(), _configure_tool_category_for_reconfig(), _configure_toolset() (+58 more)

### Community 74 - "Community 74"
Cohesion: 0.03
Nodes (23): Tests for tool argument type coercion.  When LLMs return tool call arguments, th, Unit tests for _coerce_value., Strings expected as strings should not be coerced., Union types try each in order., If no type matches, return original string., A non-numeric string in [number, string] should stay a string., Integration tests for coerce_tool_args using the tool registry., Build a minimal tool schema with the given properties. (+15 more)

### Community 75 - "Community 75"
Cohesion: 0.03
Nodes (28): cron_env(), Tests for cron job script injection feature.  Tests cover: - Script field in job, Scripts can output structured JSON for the LLM to parse., Test that script output is injected into the prompt., Test the cronjob tool's script parameter., Isolated cron environment with temp HERMES_HOME., Regression tests for path containment bypass in _run_job_script().      Prior to, Absolute paths outside ~/.hermes/scripts/ must be rejected. (+20 more)

### Community 76 - "Community 76"
Cohesion: 0.04
Nodes (31): _make_response(), Tests for None guard on response.choices[0].message.content.strip().  OpenAI-com, tools/web_tools.py — synthesize_content() final_summary line, tools/vision_tools.py — analyze_image() analysis extraction, tools/skills_guard.py — _llm_audit_skill() llm_text extraction, tools/session_search_tool.py — _summarize_session() return line, Read the actual source files and verify the fix is applied.      These tests wil, Build a minimal OpenAI-compatible ChatCompletion response stub.      Extra keywo (+23 more)

### Community 77 - "Community 77"
Cohesion: 0.03
Nodes (22): Tests for hermes claw commands., Test directory archival (rename)., Test the claw_command router., Test script discovery in known locations., Test the migrate command handler., After successful migration, _offer_source_archival should be called., Dry run should not offer archival., The 'full' preset should set migrate_secrets=True automatically. (+14 more)

### Community 78 - "Community 78"
Cohesion: 0.04
Nodes (20): _make_adapter(), test_audio_media_type_is_full_mime(), test_dm_always_responds(), test_document_media_type_is_full_mime(), test_free_response_channel_responds_without_mention(), test_image_media_type_is_full_mime(), test_mention_stripped_from_text(), test_non_free_channel_still_requires_mention() (+12 more)

### Community 79 - "Community 79"
Cohesion: 0.03
Nodes (16): Tests for the Home Assistant tool module.  Tests real logic: entity filtering, p, Verify dangerous HA service domains are blocked., Safe domains like 'light' should not be blocked (will fail on network, not block, Verify entity_id format validation prevents path traversal., Some services (like scene.turn_on) don't need entity_id., Registry should exclude HA tools when HASS_TOKEN is not set., Registry should include HA tools when HASS_TOKEN is set., TestBuildServicePayload (+8 more)

### Community 80 - "Community 80"
Cohesion: 0.06
Nodes (61): cmd_disable(), cmd_enable(), cmd_install(), cmd_list(), cmd_remove(), cmd_toggle(), cmd_update(), _configure_context_engine() (+53 more)

### Community 81 - "Community 81"
Cohesion: 0.05
Nodes (26): Tests for tools/skills_sync.py — manifest-based skill seeding and updating., Create a fake bundled skills directory., Return context manager stack for patching sync globals., After fresh install, manifest should have v2 format with hashes., Skill in manifest but not on disk = user deleted it. Don't re-add., Skill in manifest + on disk + user hasn't modified = update from bundled., Skill modified by user should NOT be overwritten even if bundled changed., Skill in sync (user == bundled == origin) = no action needed. (+18 more)

### Community 82 - "Community 82"
Cohesion: 0.05
Nodes (27): _bar(), _bucket_line(), _fmt_count(), _fmt_seconds(), format_rate_limit_compact(), format_rate_limit_display(), parse_rate_limit_headers(), RateLimitBucket (+19 more)

### Community 83 - "Community 83"
Cohesion: 0.05
Nodes (44): _build_skin_config(), get_active_goodbye(), get_active_help_header(), get_active_prompt_symbol(), get_active_skin(), get_active_skin_name(), get_prompt_toolkit_style_overrides(), init_skin_from_config() (+36 more)

### Community 84 - "Community 84"
Cohesion: 0.06
Nodes (27): fmt(), _make_adapter(), _make_event(), _mock_aiohttp_session(), test_cooldown_blocks_rapid_events(), test_cooldown_expires(), test_different_entities_independent_cooldowns(), test_empty_entity_id_skipped() (+19 more)

### Community 85 - "Community 85"
Cohesion: 0.05
Nodes (22): _extract(), Tests for extract_local_files() — auto-detection of bare local file paths in mod, Paths that don't exist on disk are not extracted., Mix of existing and non-existing — only existing are returned., Paths embedded in HTTP URLs must not be extracted., ~/photos/a.png and /home/user/photos/a.png are the same file., Run extract_local_files with os.path.isfile mocked to return True     for any pa, The raw ~/... form should be removed, not the expanded /home/user/... form. (+14 more)

### Community 86 - "Community 86"
Cohesion: 0.06
Nodes (58): _add_model_aliases(), _coerce_reasonable_int(), detect_local_server_type(), estimate_messages_tokens_rough(), estimate_request_tokens_rough(), estimate_tokens_rough(), _extract_context_length(), _extract_first_int() (+50 more)

### Community 87 - "Community 87"
Cohesion: 0.03
Nodes (15): _ensure_redaction_enabled(), Tests for agent.redact -- secret masking in logs and output., Ensure HERMES_REDACT_SECRETS is not disabled by prior test imports., Simulate what happens when the agent runs `env` or `printenv`., Regression tests for ElevenLabs (sk_), Tavily (tvly-), and Exa (exa_) keys., TestAuthHeaders, TestElevenLabsTavilyExaKeys, TestEnvAssignments (+7 more)

### Community 88 - "Community 88"
Cohesion: 0.05
Nodes (33): Tests for _query_local_context_length and the local server fallback in get_model, Reads max_model_len from /v1/models/{model} response., Reads context_length from /v1/models/{model} response., _query_local_context_length: falls back to /v1/models list., Finds context length for model in /v1/models list., Returns None when model is not in the /v1/models list., _query_local_context_length with LM Studio native /api/v1/models response., Build a mock httpx.Client with sequenced GET responses. (+25 more)

### Community 89 - "Community 89"
Cohesion: 0.07
Nodes (31): _doh_answer(), _fake_transport_factory(), FakeDoHClient, _make_response(), _telegram_request(), test_aclose_closes_all_transports(), test_all_doh_ips_same_as_system_dns_uses_seed(), test_all_ips_fail_raises_last_error() (+23 more)

### Community 90 - "Community 90"
Cohesion: 0.04
Nodes (13): Tests for Google AI Studio (Gemini) provider integration., Verify run_agent.py has no SyntaxError (the critical bug)., Gemini falls through to chat_completions — no special elif needed., list_agentic_models filters correctly from mock models.dev data., TestGeminiAgentInit, TestGeminiAliases, TestGeminiAutoDetection, TestGeminiContextLength (+5 more)

### Community 91 - "Community 91"
Cohesion: 0.04
Nodes (26): Comprehensive tests for ANSI escape sequence stripping (ECMA-48).  The strip_ans, Device Control String sequences., 8-bit C1 control characters., Select Graphic Rendition — the most common ANSI sequences., Real-world contamination scenarios from bug reports., The original reported bug: shebang corrupted by color codes., Clean content must pass through unmodified., Array indexing must not be confused with CSI. (+18 more)

### Community 92 - "Community 92"
Cohesion: 0.05
Nodes (23): _CapturingAgent, _import_cli(), _install_fake_agent(), _make_event(), _make_runner(), _make_source(), Verify the expanded Priority Processing model registry., Fast mode should add request_overrides but NOT change the provider/runtime. (+15 more)

### Community 93 - "Community 93"
Cohesion: 0.05
Nodes (53): build_tool_preview(), capture_local_edit_snapshot(), _detect_tool_failure(), _diff_from_snapshot(), _display_diff_path(), _emit_inline_diff(), extract_edit_diff(), format_context_pressure() (+45 more)

### Community 94 - "Community 94"
Cohesion: 0.04
Nodes (26): _add_rotating_handler(), _ManagedRotatingFileHandler, Enable DEBUG-level console logging for ``--verbose`` / ``-v`` mode.      Called, RotatingFileHandler that ensures group-writable perms in managed mode.      In m, Add a ``RotatingFileHandler`` to *logger*, skipping if one already     exists fo, Best-effort read of ``logging.*`` from config.yaml.      Returns ``(level, max_s, Configure the Hermes logging subsystem.      Safe to call multiple times — the s, _read_logging_config() (+18 more)

### Community 95 - "Community 95"
Cohesion: 0.06
Nodes (26): allow_always(), allow_once(), allow_session(), check_discord_requirements(), deny(), _load_participated_threads(), ModelPickerView, no_btn() (+18 more)

### Community 96 - "Community 96"
Cohesion: 0.04
Nodes (32): _make_run_side_effect(), Tests for cmd_update gateway auto-restart — systemd + launchd coverage.  Ensures, The generated launchd plist must include --replace so respawned     gateways kil, --replace comes after 'run' in the ProgramArguments., refresh_launchd_plist_if_needed rewrites stale plists (like systemd's     refres, launchd_start refreshes the plist before starting., launchd_start self-heals when the plist file is missing entirely., cmd_update correctly detects and handles launchd on macOS. (+24 more)

### Community 97 - "Community 97"
Cohesion: 0.04
Nodes (16): Tests for MiniMax provider hardening — context lengths, thinking, catalog, beta, MiniMax Anthropic-compat endpoints reject fine-grained-tool-streaming beta., Build client, return the anthropic-beta header string., Verify determine_api_mode returns anthropic_messages for MiniMax providers., Verify _get_anthropic_max_output returns correct limits for MiniMax models., Verify that MiniMax gets manual thinking (not adaptive).      MiniMax's Anthropi, Verify that MiniMax model names preserve dots through the Anthropic adapter., Verify context length entries match official docs (204,800 for all models). (+8 more)

### Community 98 - "Community 98"
Cohesion: 0.06
Nodes (52): adapter(), auth_adapter(), _create_app(), _make_adapter(), Tests for the Cron Jobs API endpoints on the API server adapter.  Covers: - CRUD, Create an adapter with optional API key., Create the aiohttp app with jobs routes registered., test_auth_passes_with_valid_key() (+44 more)

### Community 99 - "Community 99"
Cohesion: 0.04
Nodes (31): Tests for tools/clarify_tool.py - Interactive clarifying questions., Non-list choices should return error., Non-string choices should be converted to strings., Tests for callback error handling., Should return error if callback raises exception., Callback should receive trimmed question., User response should be stripped of whitespace., Tests for the requirements check function. (+23 more)

### Community 100 - "Community 100"
Cohesion: 0.04
Nodes (14): log_dir(), Tests for hermes_cli/logs.py — log viewing and filtering., Create a fake HERMES_HOME with a logs/ directory., Write a realistic agent.log with mixed levels and sessions., Write a small errors.log., sample_agent_log(), sample_errors_log(), TestExtractLevel (+6 more)

### Community 101 - "Community 101"
Cohesion: 0.04
Nodes (23): FakeClient, container_tag with {identity} resolves to profile-scoped tag., Without agent_identity kwarg, {identity} resolves to 'default'., SUPERMEMORY_CONTAINER_TAG env var overrides config., search_mode from config is passed to _SupermemoryClient., Invalid search_mode falls back to 'hybrid'., Multi-container is off by default; schemas have no container_tag param., When enabled, tool schemas include container_tag parameter. (+15 more)

### Community 102 - "Community 102"
Cohesion: 0.04
Nodes (9): Tests for tools/cronjob_tools.py — prompt scanning, schedule/list/remove dispatc, Cron is internal (JSON-based scheduler), no system crontab needed., Without any session env vars, cronjob tool should not be available., TestCronjobRequirements, TestListCronjobs, TestRemoveCronjob, TestScanCronPrompt, TestScheduleCronjob (+1 more)

### Community 103 - "Community 103"
Cohesion: 0.06
Nodes (23): _make_cli(), Tests for HermesCLI initialization -- catches configuration bugs that only manif, When agent is running, /queue should still put the prompt in _pending_input., Create a HermesCLI instance with minimal mocking., When agent is idle, /queue should still queue (not reject)., In queue mode, Enter while busy should go to _pending_input, not _interrupt_queu, In interrupt mode (default), Enter while busy goes to _interrupt_queue., Single-query mode calls chat() without going through run(). (+15 more)

### Community 104 - "Community 104"
Cohesion: 0.07
Nodes (49): camofox_back(), camofox_click(), camofox_close(), camofox_console(), camofox_get_images(), camofox_navigate(), camofox_press(), camofox_scroll() (+41 more)

### Community 105 - "Community 105"
Cohesion: 0.08
Nodes (10): _make_adapter(), _mock_client(), test_local_hosts_normalized(), TestBlueBubblesAttachmentDownload, TestBlueBubblesConfigLoading, TestBlueBubblesHelpers, TestBlueBubblesToolsetIntegration, TestBlueBubblesWebhookParsing (+2 more)

### Community 106 - "Community 106"
Cohesion: 0.08
Nodes (27): _make_signal_adapter(), _stub_rpc(), test_fetch_attachment_handles_dict_response(), test_fetch_attachment_returns_none_on_empty(), test_fetch_attachment_uses_id_parameter(), test_send_document_error_includes_path(), test_send_document_too_large(), test_send_image_file_missing() (+19 more)

### Community 107 - "Community 107"
Cohesion: 0.08
Nodes (47): cmd_contract(), cmd_gas(), cmd_price(), cmd_stats(), cmd_token(), cmd_tx(), cmd_wallet(), cmd_whales() (+39 more)

### Community 108 - "Community 108"
Cohesion: 0.05
Nodes (23): _first_time_args(), Tests for OpenClaw migration integration in the setup wizard., Should return False when user sees preview but declines to proceed., Test the _offer_openclaw_migration helper in isolation., Should catch exceptions and return False., Should return False immediately when ~/.openclaw does not exist., Should bootstrap config.yaml before running migration., Verify _offer_openclaw_migration is called during first-time setup. (+15 more)

### Community 109 - "Community 109"
Cohesion: 0.08
Nodes (20): _make_agent(), _make_tool_defs(), _make_transport_error(), _mock_resolve(), Tests for per-turn primary runtime restoration and transport recovery.  Verifies, After restore, the full fallback chain should be available again., If client rebuild fails, the method returns False gracefully., Create an exception whose type().__name__ matches the given name. (+12 more)

### Community 110 - "Community 110"
Cohesion: 0.05
Nodes (29): _FakeReadResult, _make_fake_ops(), Re-reading an unchanged file should return a lightweight stub., reset_file_dedup should clear the dedup cache so post-compression     reads retu, Large truncated files should include a hint about targeted reads., Minimal stand-in for FileOperations.read_file return value., file_read_max_chars in config.yaml should control the char guard., Paths like /dev/zero should be rejected before any I/O. (+21 more)

### Community 111 - "Community 111"
Cohesion: 0.07
Nodes (44): _check_neutts_available(), check_tts_requirements(), _convert_to_opus(), _default_neutts_ref_audio(), _default_neutts_ref_text(), _generate_edge_tts(), _generate_elevenlabs(), _generate_minimax_tts() (+36 more)

### Community 112 - "Community 112"
Cohesion: 0.04
Nodes (16): Tests for acp_adapter.tools — tool kind mapping and ACP content building., patch should produce a FileEditToolCallContent (diff)., write_file should produce a FileEditToolCallContent (diff)., terminal should produce text content with the command., read_file should include the path in content., search_files should include pattern in content., Unknown tools should get a generic text representation., Completed terminal call should include output text. (+8 more)

### Community 113 - "Community 113"
Cohesion: 0.06
Nodes (18): _make_skill(), Tests for agent/skill_commands.py — skill slash command scanning and platform fi, Skill names with +, /, or other special chars produce clean cmd keys., Skill with name consisting only of special chars is silently skipped., Skill names with / chars produce clean cmd keys., Telegram bot-command names disallow hyphens, so the menu registers     skills wi, /claude_code from Telegram autocomplete must resolve to /claude-code., A user-typed /foo-bar (hyphen) must not trigger the underscore fallback. (+10 more)

### Community 114 - "Community 114"
Cohesion: 0.07
Nodes (33): _AsyncCM, _bare_adapter(), _connect_patches(), _make_adapter(), _mock_aiohttp(), Tests for WhatsApp connect() error handling.  Regression tests for two bugs in W, Direct tests for the _close_bridge_log() helper method., Verify ``data = {}`` prevents NameError when resp.json() fails. (+25 more)

### Community 115 - "Community 115"
Cohesion: 0.05
Nodes (24): _clean_caches(), Tests for browser_tool.py hardening: caching, security, thread safety, truncatio, Verify that URL-encoded API keys are caught by the exfiltration guard., browser_navigate should block URLs with percent-encoded API keys., Reset all module-level caches so tests start clean., Verify _recording_sessions is accessed under _cleanup_lock., _recording_sessions.clear() in emergency cleanup should be under _cleanup_lock., Verify agent-browser path uses single pixel-based scroll, not 5x loop. (+16 more)

### Community 116 - "Community 116"
Cohesion: 0.06
Nodes (42): _FakePopen, _make_dummy_env(), _make_execute_only_env(), _mock_subprocess_run(), Opt-in docker cwd mounting should bind the host cwd to /workspace., Mock subprocess.run to intercept docker run -d and docker version calls.      Re, Host cwd should not be mounted unless the caller explicitly opts in., Explicit user volumes for /workspace should take precedence over cwd mount. (+34 more)

### Community 117 - "Community 117"
Cohesion: 0.07
Nodes (20): FakeTool, _isolate_config(), _make_args(), Tests for hermes_cli.mcp_config — ``hermes mcp`` subcommands.  These tests mock, Server without explicit enabled key defaults to enabled., Must specify --url or --command., Add an HTTP server, accept all tools., Redirect all config I/O to a temp directory. (+12 more)

### Community 118 - "Community 118"
Cohesion: 0.05
Nodes (17): Tests for browser_console tool and browser_vision annotate param., browser_console is properly registered in the tool registry., browser_console must be reachable via toolset resolution., browser_vision supports annotate parameter., Without annotate, screenshot command has no --annotate flag., browser_console() returns console messages + JS errors in one call., With annotate=True, screenshot command includes --annotate., browser.record_sessions config option. (+9 more)

### Community 119 - "Community 119"
Cohesion: 0.06
Nodes (21): Missing shared blocklist files are warned and skipped, not fatal., Malformed config with default path should fail open (return None), not crash., test_browser_navigate_allows_when_shared_file_missing(), test_check_website_access_fails_open_on_malformed_config(), check_website_access(), _extract_host_from_urlish(), _get_default_config_path(), invalidate_cache() (+13 more)

### Community 120 - "Community 120"
Cohesion: 0.05
Nodes (25): _clear_browser_caches(), Tests for macOS Homebrew PATH discovery in browser_tool.py., Should search Homebrew dirs when not found on current PATH., Should find npx in Homebrew paths as a fallback., Should raise FileNotFoundError when nothing works., Verify _run_browser_command() includes Homebrew node dirs in subprocess PATH., A local agent-browser path containing spaces must stay one argv entry., Clear lru_cache and manual caches between tests. (+17 more)

### Community 121 - "Community 121"
Cohesion: 0.05
Nodes (13): Tests for hermes_cli/skills_config.py and skills_tool disabled filtering., Tests for agent.skill_utils.get_disabled_skill_names., Explicit platform= parameter should resolve per-platform list., HERMES_SESSION_PLATFORM should be used when HERMES_PLATFORM is unset., HERMES_PLATFORM should win over HERMES_SESSION_PLATFORM., Explicit platform= param should override all env vars., No platform env vars or param should return global list., TestFindAllSkillsFiltering (+5 more)

### Community 122 - "Community 122"
Cohesion: 0.05
Nodes (13): _make_store(), Tests for gateway/pairing.py — DM pairing security system., Create a PairingStore with PAIRING_DIR pointed to tmp_path., Multiple codes for different users should be distinct., TestApprovalFlow, TestCodeExpiry, TestCodeGeneration, TestListAndClear (+5 more)

### Community 123 - "Community 123"
Cohesion: 0.07
Nodes (38): _build_command_lookup(), _build_description(), _clamp_command_names(), _collect_gateway_skill_entries(), _completion_text(), _context_completions(), discord_skill_commands(), _extract_context_word() (+30 more)

### Community 124 - "Community 124"
Cohesion: 0.05
Nodes (19): Tests for WSL detection and WSL-aware gateway behavior., Test that supports_systemd_services() handles WSL correctly., WSL + working systemd → True., WSL + no systemd → False., Native Linux (not WSL) → True without checking systemd., Termux → False regardless of WSL status., Test that WSL users see appropriate guidance., hermes gateway install on WSL without systemd shows guidance. (+11 more)

### Community 125 - "Community 125"
Cohesion: 0.07
Nodes (30): _make_update_side_effect(), Conflicts always auto-reset (no prompt) and return False, even interactively., Non-interactive mode auto-resets without prompting and returns False     instead, Common setup for cmd_update tests., When .[all] fails, update should keep base deps and retry extras individually., When .[all] succeeds, no fallback should be attempted., Build a subprocess.run side_effect for cmd_update tests., When --ff-only fails (diverged history), update resets to origin/{branch}. (+22 more)

### Community 126 - "Community 126"
Cohesion: 0.12
Nodes (24): _ensure_telegram_mock(), _make_document(), _make_file_obj(), _make_message(), _make_photo(), _make_update(), _redirect_cache(), test_caption_preserved_with_injection() (+16 more)

### Community 127 - "Community 127"
Cohesion: 0.05
Nodes (14): Tests for SSRF protection in url_safety module., ::ffff:127.0.0.1 — IPv4-mapped IPv6 loopback., ::ffff:169.254.169.254 — IPv4-mapped IPv6 cloud metadata., 0.0.0.0 — unspecified address, can bind to all interfaces., Unexpected exceptions should block, not allow., fc00::/7 — IPv6 unique local addresses., 100.0.0.1 is NOT in CGNAT range (100.64.0.0/10), should be allowed., Direct tests for the _is_blocked_ip helper. (+6 more)

### Community 128 - "Community 128"
Cohesion: 0.07
Nodes (17): FakeHAServer, Fake Home Assistant server for integration testing.  Provides a real HTTP + WebS, Enqueue a state_changed event for delivery over WebSocket., Return a 401 response if the Bearer token is wrong, else None., In-process fake Home Assistant for integration tests.      Parameters     ------, _adapter_for(), Integration tests for Home Assistant (tool + gateway).  Spins up a real in-proce, Create an adapter pointed at the fake server. (+9 more)

### Community 129 - "Community 129"
Cohesion: 0.05
Nodes (14): Tests for hermes_cli.copilot_auth — Copilot token validation and resolution., Copilot API header generation., The models.py copilot_default_headers uses copilot_auth., API mode selection matching opencode's shouldUseCopilotResponsesApi., PROVIDER_REGISTRY has correct env var order., Token resolution with env var priority., Classic PATs in env vars should be skipped, not returned., Token type validation. (+6 more)

### Community 130 - "Community 130"
Cohesion: 0.1
Nodes (16): _make_agent(), _make_tool_defs(), _mock_resolve(), Tests for the provider fallback model feature.  Verifies that AIAgent can switch, Fallback should fail gracefully when the API key env var is unset., Custom base_url in config should override the provider default., Z.AI should also check Z_AI_API_KEY as fallback env var., OpenAI Codex fallback should use OAuth credentials and codex_responses mode. (+8 more)

### Community 131 - "Community 131"
Cohesion: 0.08
Nodes (10): assistant_dict_call(), make_tc(), Unit tests for AIAgent pre/post-LLM-call guardrails.  Covers three static method, Create a minimal tool_call SimpleNamespace mirroring the OpenAI SDK object., Dict-style tool_call (as stored in message history)., TestCapDelegateTaskCalls, TestDeduplicateToolCalls, TestGetToolCallIdStatic (+2 more)

### Community 132 - "Community 132"
Cohesion: 0.06
Nodes (18): Tests for auxiliary model config bridging — verifies that config.yaml values are, Config without auxiliary section should not crash., Malformed task config (e.g. string instead of dict) is safely ignored., Verify the gateway/run.py config bridge contains the auxiliary section., Simulate the auxiliary config → env var bridging logic shared by CLI and gateway, The gateway config bridge must include auxiliary.* bridging., Gateway should NOT bridge compression config to env vars (config-only)., Test that AUXILIARY_VISION_MODEL env var overrides the default model in the hand (+10 more)

### Community 133 - "Community 133"
Cohesion: 0.09
Nodes (38): load_module(), load_skills_guard(), Discord bot token and allowlist migrate to .env., Slack bot/app tokens and allowlist migrate to .env., Signal account, HTTP URL, and allowlist migrate to .env., Default model setting migrates to config.yaml., Model config handles {primary: ...} object format., TTS provider and voice settings migrate to config.yaml. (+30 more)

### Community 134 - "Community 134"
Cohesion: 0.05
Nodes (10): Tests for environments/tool_call_parsers/ — client-side tool call parsers.  Thes, Test handling of unclosed tool_call tag (model truncated mid-generation)., Ensure all parsers conform to the ParseResult contract., When tool calls are found, they should be ChatCompletionMessageToolCall objects., Every registered parser should be importable and instantiable., TestDeepSeekV3Parser, TestHermesParser, TestMistralParser (+2 more)

### Community 135 - "Community 135"
Cohesion: 0.05
Nodes (15): _clean_state(), Tests for check_all_command_guards() — combined tirith + dangerous command guard, Tirith 'block' is now treated as an approvable warning (not a hard block)., When tools.tirith_security can't be imported, treated as allow., Clear approval state and relevant env vars between tests., TestAlwaysVisibility, TestCombinedWarnings, TestContainerSkip (+7 more)

### Community 136 - "Community 136"
Cohesion: 0.07
Nodes (10): _display_metas(), _display_names(), Tests for file path autocomplete in the CLI completer., Test the completer produces path completions via the prompt_toolkit API., Extract plain-text display names from a list of Completion objects., Extract plain-text display_meta from a list of Completion objects., TestExtractPathWord, TestFileSizeLabel (+2 more)

### Community 137 - "Community 137"
Cohesion: 0.05
Nodes (9): Tests for hermes_cli.skin_engine — the data-driven skin/theme system., Reset skin engine state between tests., reset_skin_state(), TestBuiltinSkins, TestCliBrandingHelpers, TestDisplayIntegration, TestSkinConfig, TestSkinManagement (+1 more)

### Community 138 - "Community 138"
Cohesion: 0.09
Nodes (26): _make_qwen_tokens(), qwen_env(), Tests for Qwen OAuth provider authentication (hermes_cli/auth.py).  Covers: _qwe, When expires_in is missing, default to 6 hours., Create a minimal Qwen CLI OAuth credential dict., Write tokens to the Qwen CLI credentials file and return the path., Redirect _qwen_cli_auth_path to tmp_path/.qwen/oauth_creds.json., test_get_qwen_auth_status_logged_in() (+18 more)

### Community 139 - "Community 139"
Cohesion: 0.07
Nodes (14): _StubAdapter, test_connect_timeout_still_retried(), test_fallback_failure_logged_but_not_raised(), test_network_to_nonnetwork_transition_falls_back_to_plaintext(), test_non_network_error_falls_back_immediately(), test_notice_send_exception_doesnt_propagate(), test_retries_on_connect_error_and_succeeds(), test_retryable_flag_respected() (+6 more)

### Community 140 - "Community 140"
Cohesion: 0.05
Nodes (12): Tests for the file tools module (schema, handler wiring, error paths).  Tests ve, Patch tool should hint when old_string is not found., Search tool should hint when results are truncated., Clear read/search tracker between tests to avoid cross-test state., All schemas must have name, description, and parameters with properties., TestFileToolsList, TestPatchHandler, TestPatchHints (+4 more)

### Community 141 - "Community 141"
Cohesion: 0.05
Nodes (12): Tests for tools/session_search_tool.py — helper functions and search dispatcher., session_search should never return the current session., Other sessions should still be returned when current is excluded., Verify the _HIDDEN_SESSION_SOURCES constant used for third-party isolation., Compression/delegation parents should be excluded for the active child session., Delegation child hits should be excluded when they resolve to the current root s, TestFormatConversation, TestFormatTimestamp (+4 more)

### Community 142 - "Community 142"
Cohesion: 0.05
Nodes (13): Tests for OSV malware check on MCP extension packages., Known malware package returns error string., Network errors allow the package (fail-open)., Non-npx/uvx commands are skipped entirely., uvx commands check PyPI ecosystem., Live integration test against the real OSV API. Skipped if offline., Clean package returns None (allow)., TestCheckPackageForMalware (+5 more)

### Community 143 - "Community 143"
Cohesion: 0.07
Nodes (26): _create_and_return_transport(), _get_current_loop(), _mock_vision_response(), Regression tests for the _run_async() event-loop lifecycle.  These tests verify, Multiple _run_async calls on the same worker thread should         reuse the sam, Different worker threads must get their own loops to avoid         contention (t, Worker thread loops must be different from the main thread's         persistent, When a loop is already running, _run_async falls back to a thread. (+18 more)

### Community 144 - "Community 144"
Cohesion: 0.05
Nodes (16): Tests for _detect_file_drop — file path detection that prevents dragged/pasted a, r"""macOS drags produce paths like /path/to/my\ file.png, A file literally named 'help' inside a directory starting with /., A file literally named 'help' inside a directory starting with /., Create a temporary .png file and return its path., Create a temporary .py file and return its path., Create a file whose name contains spaces (like macOS screenshots)., A directory path should not be treated as a file drop. (+8 more)

### Community 145 - "Community 145"
Cohesion: 0.05
Nodes (19): Tests for _coalesce_session_name_args — multi-word session name merging., hermes -c my project sessions list → stops before 'sessions, hermes -c my setup → 'setup' is a subcommand, not part of name, hermes -c Pokemon Agent Dev → -c 'Pokemon Agent Dev, hermes --continue Pokemon Agent Dev, hermes -c MyProject (no merging needed), hermes -c 'Pokemon Agent Dev' (shell already merged), hermes -c (no name — means 'continue latest') (+11 more)

### Community 146 - "Community 146"
Cohesion: 0.05
Nodes (12): Tests for agent/display.py — build_tool_preview() and inline diff previews., Tests for build_tool_preview defensive handling and normal operation., PR #453: None args should not crash, should return None., Empty dict has no keys to preview., Known tool with its primary arg should return a preview string., Unknown tool but with a recognized fallback key should still preview., Unknown tool with no recognized keys should return None., Preview should truncate long values. (+4 more)

### Community 147 - "Community 147"
Cohesion: 0.13
Nodes (27): _create_app(), _generic_signature(), _github_signature(), _make_adapter(), _make_config(), _mock_request(), test_concurrent_webhooks_get_independent_sessions(), test_connect_starts_server() (+19 more)

### Community 148 - "Community 148"
Cohesion: 0.08
Nodes (14): _enable_persistence(), _mock_response(), Persistence tests for the Camofox browser backend.  Tests that managed persisten, With managed_persistence: stable userId derived from Hermes profile., VNC URL is derived from the Camofox health endpoint., camofox_soft_cleanup drops local state only when managed persistence is on., Soft cleanup must never hit the Camofox /sessions DELETE endpoint., Return a patch context that enables managed persistence via config. (+6 more)

### Community 149 - "Community 149"
Cohesion: 0.06
Nodes (22): Tests for hermes_cli.tools_config platform tool persistence., Ensure MCP server names are preserved when saving platform tools.      Regressio, Saving platform tools works when no existing config exists., Saving platform tools works when existing config is not a list., Platform default toolsets (hermes-cli, hermes-telegram, etc.) must NOT     be pr, Same bug for Telegram — hermes-telegram must not be preserved., MCP server names must still be preserved even when platform defaults     are bei, Every platform in tools_config.PLATFORMS must have a matching toolset. (+14 more)

### Community 150 - "Community 150"
Cohesion: 0.07
Nodes (19): FakeAgent, Tests for cron job inactivity-based timeout.  Tests cover: - Active agent runs i, An agent that goes idle should be detected and interrupted., HERMES_CRON_TIMEOUT=0 means no timeout at all., HERMES_CRON_TIMEOUT env var is respected., HERMES_CRON_TIMEOUT=0 yields None (unlimited)., The TimeoutError message should include last activity info., If agent lacks get_activity_summary, idle_secs stays 0 (never times out). (+11 more)

### Community 151 - "Community 151"
Cohesion: 0.06
Nodes (22): event_loop_fixture(), mock_conn(), Tests for acp_adapter.events — callback factories for ACP notifications., Thinking callback should emit AgentThoughtChunk., Empty text should not emit any update., Step callback should mark tracked tools as completed., Tools not in tool_call_ids should be silently ignored., Tool info as a string (just the name) should work. (+14 more)

### Community 152 - "Community 152"
Cohesion: 0.09
Nodes (14): FakeClientV2, Tests for Mem0 API v2 compatibility — filters param and dict response unwrapping, Read filters should use user_id only — cross-session recall across agents., Write filters should include agent_id for attribution., API v2 returns {"results": [...]} dicts; we must extract the list., Fake Mem0 client that returns v2-style dict responses and captures call kwargs., Old API returned bare lists — still works., Old API returned bare lists — still works. (+6 more)

### Community 153 - "Community 153"
Cohesion: 0.06
Nodes (5): TestExtractText, TestMediaHelpers, TestPolicyHelpers, TestWeComAdapterInit, TestWeComRequirements

### Community 154 - "Community 154"
Cohesion: 0.1
Nodes (34): cmd_activity(), cmd_nft(), cmd_price(), cmd_stats(), cmd_token(), cmd_tx(), cmd_wallet(), cmd_whales() (+26 more)

### Community 155 - "Community 155"
Cohesion: 0.07
Nodes (20): isolate_skills(), _make_skill_content(), Tests for skill content size limits.  Agent writes (create/edit/patch/write_file, patch action checks resulting size, not just the new_string., Patches that shrink an already-oversized skill should succeed., Patch on a supporting file also checks size., write_file action enforces both char and byte limits., Skills dropped directly on disk are not constrained. (+12 more)

### Community 156 - "Community 156"
Cohesion: 0.08
Nodes (34): _apply_replacements(), _build_orig_to_norm_map(), _calculate_line_positions(), _find_normalized_matches(), fuzzy_find_and_replace(), _map_normalized_positions(), _map_positions_norm_to_orig(), Apply replacements at the given positions.          Args:         content: Origi (+26 more)

### Community 157 - "Community 157"
Cohesion: 0.06
Nodes (18): Tests for skip_confirm and invalidate_cache behavior in /skills install and /ski, Without --now, cache invalidation is deferred to next session., --now opts into immediate cache invalidation., Test that do_install respects skip_confirm parameter., Test that do_uninstall respects skip_confirm parameter., With skip_confirm=True, input() should not be called., Without skip_confirm, input() should be called., Without skip_confirm, answering 'n' should cancel. (+10 more)

### Community 158 - "Community 158"
Cohesion: 0.09
Nodes (22): _isolated_hermes_home(), Tests for set_config_value — verifying secrets route to .env and config to confi, Regular config keys should go to config.yaml, NOT .env., TERMINAL_DOCKER_IMAGE doesn't match _API_KEY or _TOKEN, so config.yaml., config set should accept empty strings and falsy values like '0'., Blanking an API key should write an empty value to .env., Blanking a config key should write an empty string to config.yaml., Point HERMES_HOME at a temp dir so tests never touch real config. (+14 more)

### Community 159 - "Community 159"
Cohesion: 0.07
Nodes (22): _new_filter_matches(), _old_filter_matches(), Tests for the hidden directory filter in skills listing.  Regression test: the o, The BROKEN filter that used hardcoded forward slashes.      Returns True when th, The FIXED filter using Path.parts.      Returns True when the path SHOULD be fil, Demonstrate the bug: hardcoded '/' never matches Windows backslash paths., Old filter fails to catch .hub in a Windows-style path string., Old filter fails to catch .git in a Windows-style path string. (+14 more)

### Community 160 - "Community 160"
Cohesion: 0.11
Nodes (12): _make_aiohttp_resp(), _make_aiohttp_session(), Tests for _send_mattermost, _send_matrix, _send_homeassistant, _send_dingtalk., Each call should generate a distinct transaction ID in the URL., Build a minimal async-context-manager mock for an aiohttp response., DingTalk always returns HTTP 200 but signals errors via errcode., If raise_for_status throws, the error is caught and returned., Wrap a response mock in a session mock that supports async-with for post/put. (+4 more)

### Community 161 - "Community 161"
Cohesion: 0.09
Nodes (15): _isolate(), Tests for named custom provider and 'main' alias resolution in auxiliary_client., Redirect HERMES_HOME and clear module caches., resolve_provider_client should resolve named custom providers directly., Direct-provider auxiliary routing should normalize models like main runtime., Vision auto-routing should reuse the same provider-specific normalization., Write a config.yaml to the test HERMES_HOME., _normalize_vision_provider should resolve 'main' to actual main provider. (+7 more)

### Community 162 - "Community 162"
Cohesion: 0.08
Nodes (17): FakeAgent, Tests for staged inactivity timeout in gateway agent runs.  Tests cover: - Warni, No warning fires when gateway_timeout_warning is 0., Warning fires exactly once even if agent remains idle., Full timeout fires even after warning was sent., HERMES_AGENT_TIMEOUT_WARNING env var is parsed correctly., HERMES_AGENT_TIMEOUT_WARNING=0 disables the warning., Mock agent with controllable activity summary for timeout tests. (+9 more)

### Community 163 - "Community 163"
Cohesion: 0.06
Nodes (16): Tests for the fuzzy matching module., Tests for the raised block_anchor threshold (Bug 4)., A block with >50% middle similarity should match., A block where only first+last lines match but middle is completely different, Tests for the strategy name in the 4-tuple return (Bug 6)., Tests for the unicode_normalized strategy (Bug 5)., Em-dash in content should match ASCII '--' in pattern., Smart double quotes in content should match straight quotes in pattern. (+8 more)

### Community 164 - "Community 164"
Cohesion: 0.06
Nodes (17): Tests for Tavily web backend integration.  Coverage:   _tavily_request() — API k, Test extract/crawl document normalization., Test web_search_tool dispatch to Tavily., Test web_extract_tool dispatch to Tavily., Test suite for the _tavily_request helper., Test web_crawl_tool dispatch to Tavily., No TAVILY_API_KEY → ValueError with guidance., Instructions are included in the Tavily crawl payload. (+9 more)

### Community 165 - "Community 165"
Cohesion: 0.1
Nodes (32): _add_bars(), _default_fields(), draw_outlined_text(), fetch_imgflip_templates(), _fetch_url(), find_font(), generate_from_image(), generate_meme() (+24 more)

### Community 166 - "Community 166"
Cohesion: 0.09
Nodes (20): _make_empty_chunk(), _make_stream_chunk(), _make_tool_call_delta(), Tests for streaming token delivery infrastructure.  Tests the unified streaming, Build a mock streaming chunk matching OpenAI's ChatCompletionChunk shape., Build a mock tool call delta., Build a chunk with no choices (usage-only final chunk)., Verify _has_stream_consumers() detects registered callbacks. (+12 more)

### Community 167 - "Community 167"
Cohesion: 0.1
Nodes (9): Tests for gateway/channel_directory.py — channel resolution and display., Write sessions.json at the path _build_from_sessions expects., Helper to write a fake channel directory., TestBuildChannelDirectoryWrites, TestBuildFromSessions, TestFormatDirectoryForDisplay, TestLoadDirectory, TestResolveChannelName (+1 more)

### Community 168 - "Community 168"
Cohesion: 0.1
Nodes (31): _async_call_service(), _async_get_state(), _async_list_entities(), _async_list_services(), _build_service_payload(), _check_ha_available(), _filter_and_summarize(), _get_config() (+23 more)

### Community 169 - "Community 169"
Cohesion: 0.14
Nodes (29): _make_adapter(), _make_mock_message(), test_build_message_event_no_auto_skill_without_binding(), test_build_message_event_no_auto_skill_without_thread(), test_build_message_event_sets_auto_skill(), test_cache_dm_topic_from_message(), test_cache_dm_topic_from_message_no_overwrite(), test_create_dm_topic_handles_duplicate_error() (+21 more)

### Community 170 - "Community 170"
Cohesion: 0.06
Nodes (9): Tests for transcription_tools.py — local (faster-whisper) and OpenAI providers., _get_provider() picks the right backend based on config + availability., Explicit local provider must not silently fall back to cloud., Explicit openai without key returns none — no cross-provider fallback., TestGetProvider, TestTranscribeAudio, TestTranscribeLocal, TestTranscribeOpenAI (+1 more)

### Community 171 - "Community 171"
Cohesion: 0.09
Nodes (22): _mock_response(), Tests for the Camofox browser backend., Verify that browser_tool.py delegates to camofox when CAMOFOX_URL is set., test_back(), test_browser_navigate_routes_to_camofox(), test_click(), test_close_session(), test_creates_tab_on_first_navigate() (+14 more)

### Community 172 - "Community 172"
Cohesion: 0.12
Nodes (21): Colors, main(), print_error(), print_header(), print_info(), print_section(), print_success(), print_warning() (+13 more)

### Community 173 - "Community 173"
Cohesion: 0.1
Nodes (29): build_release_artifacts(), bump_version(), categorize_commit(), clean_subject(), generate_changelog(), get_commits(), get_current_version(), get_last_tag() (+21 more)

### Community 174 - "Community 174"
Cohesion: 0.08
Nodes (12): Tests for hermes_cli.doctor., The ◆ Memory Provider section should respect memory.provider config., Create a minimal HERMES_HOME with config.yaml., Run doctor and capture stdout., Doctor should present CLI-gated tools as available in CLI context., test_run_doctor_sets_interactive_env_for_tool_checks(), test_run_doctor_termux_treats_docker_and_browser_warnings_as_expected(), TestDoctorMemoryProviderSection (+4 more)

### Community 175 - "Community 175"
Cohesion: 0.07
Nodes (29): Tests for MCP tools interactive configuration in hermes_cli.tools_config., Tools in exclude list start unchecked., Only tools in include list start checked., Returns immediately when no MCP servers are configured., Each server gets its own checklist., Servers that fail to connect show warnings., Long descriptions are truncated in checklist labels., Returns immediately when all configured servers have enabled=false. (+21 more)

### Community 176 - "Community 176"
Cohesion: 0.11
Nodes (27): _clear_provider_env(), _maybe_keep_current_tts(), Tests for setup_model_provider — verifies the delegation to select_provider_and_, Nous OAuth writes config to disk; wizard config dict must pick it up., custom_providers written by select_provider_and_model must survive., Removing the last custom provider in model setup should persist., When the user cancels provider selection, existing config is preserved., If select_provider_and_model raises, setup continues with existing config. (+19 more)

### Community 177 - "Community 177"
Cohesion: 0.11
Nodes (12): _build_parser(), Tests for parent→subparser flag propagation.  When flags like --yolo, -w, -s exi, When no subcommand is given, flags must work and defaults must hold., Verify --yolo sets HERMES_YOLO_MODE regardless of flag position.      This tests, Replicate the exact check from cmd_chat in main.py., Build the hermes argument parser from the real code.      We import the real mai, Flags placed before 'chat' must propagate through., Flags placed after 'chat' must still work. (+4 more)

### Community 178 - "Community 178"
Cohesion: 0.09
Nodes (13): _is_long_context_tier_error(), Tests for Anthropic Sonnet long-context tier 429 handling.  When Claude Max user, When the long-context tier error fires, context_length should     drop to 200k a, Verify the long-context 429 doesn't hit the generic rate-limit     or client-err, The error should be intercepted before the generic         is_rate_limited check, Opus should NOT match — falls through to generic rate-limit., A normal 429 should NOT match the long-context check., Verify the detection heuristic matches the Anthropic error. (+5 more)

### Community 179 - "Community 179"
Cohesion: 0.14
Nodes (27): _make_adapter(), test_bot_uid_none_processes_channel_message(), test_channel_in_free_response_processed_without_mention(), test_default_require_mention_channel_without_mention_ignored(), test_dm_always_processed_regardless_of_setting(), test_free_response_channels_csv_string(), test_free_response_channels_default_empty(), test_free_response_channels_empty_string() (+19 more)

### Community 180 - "Community 180"
Cohesion: 0.06
Nodes (2): TestExtractImages, TestExtractMedia

### Community 181 - "Community 181"
Cohesion: 0.07
Nodes (8): Tests for DingTalk platform adapter., TestConnect, TestDeduplication, TestDingTalkAdapterInit, TestDingTalkRequirements, TestExtractText, TestPlatformEnum, TestSend

### Community 182 - "Community 182"
Cohesion: 0.09
Nodes (14): _FakePatchResult, _FakeReadResult, _FakeWriteResult, _make_fake_ops(), test_different_task_isolated(), test_no_warning_for_new_file(), test_no_warning_when_file_never_read(), test_no_warning_when_file_unchanged() (+6 more)

### Community 183 - "Community 183"
Cohesion: 0.1
Nodes (17): _compute_scroll_offset(), Tests for the scrolling viewport logic in _curses_prompt_choice (issue #5755)., Simulate pressing UP through all items; cursor always in view., Mirror of the scroll adjustment block inside _curses_menu., Return the list indices that would be rendered for the given state., Start position: offset stays 0, first items visible., Cursor inside the current window: offset unchanged., Cursor on Cancel (index 12) with 8-row window: offset = 12 - 8 + 1 = 5. (+9 more)

### Community 184 - "Community 184"
Cohesion: 0.07
Nodes (10): Tests for UnicodeEncodeError recovery with ASCII codec.  Covers the fix for issu, Test that surrogate and ASCII sanitization work independently., Surrogates are caught by _sanitize_messages_surrogates, not _non_ascii., ASCII codec case: all non-ASCII is stripped, not replaced., When no surrogates present, _sanitize_messages_surrogates returns False., Tests for _strip_non_ascii helper., Tests for _sanitize_messages_non_ascii., TestSanitizeMessagesNonAscii (+2 more)

### Community 185 - "Community 185"
Cohesion: 0.12
Nodes (10): adapter_factory(), _ensure_telegram_mock(), test_all_mode_all_chunks_thread(), test_first_mode_only_first_chunk_threads(), test_no_reply_to_param_no_threading(), test_off_mode_no_reply_threading(), test_single_chunk_respects_mode(), TestEnvVarOverride (+2 more)

### Community 186 - "Community 186"
Cohesion: 0.07
Nodes (6): Tests for terminal command exit code semantic interpretation., Command with only env var assignments, no actual command., grep exit 2+ is a real error — should return None., Test _interpret_exit_code returns correct notes for known command semantics., In a pipeline, the last command determines the exit code., TestInterpretExitCode

### Community 187 - "Community 187"
Cohesion: 0.16
Nodes (24): _make_event(), _make_runner(), test_cleans_up_files_after_notification(), test_cleans_up_on_error(), test_defers_notification_while_update_still_running(), test_fallback_to_sys_executable(), test_fallback_when_no_setsid(), test_handles_corrupt_pending_file() (+16 more)

### Community 188 - "Community 188"
Cohesion: 0.1
Nodes (19): _can_symlink(), _new_check_escapes(), _old_check_escapes(), Tests for the symlink boundary check prefix confusion fix in skills_guard.py.  R, Check if we can create symlinks (needs admin/dev-mode on Windows)., Test the full symlink scenario with real filesystem symlinks., A symlink from axolotl/ to axolotl-backdoor/ must be caught., A symlink that stays within the skill directory is fine. (+11 more)

### Community 189 - "Community 189"
Cohesion: 0.07
Nodes (11): _clean_passthrough(), Tests for tools.env_passthrough — skill and config env var passthrough., Verify that the passthrough is checked in execute_code's env filtering., TENOR_API_KEY should be blocked without passthrough., TENOR_API_KEY should pass through when registered., Verify that the passthrough is checked in terminal's env sanitizers., Ensure a clean passthrough state for every test., TestConfigPassthrough (+3 more)

### Community 190 - "Community 190"
Cohesion: 0.07
Nodes (13): Tests for per-profile subprocess HOME isolation (#4426).  Verifies that subproce, Verify _sanitize_subprocess_env() injects HOME for background procs., Verify new profiles get a home/ subdirectory., create_profile() should create home/ inside the profile dir., Confirm the Python process's own HOME is never modified., Unit tests for hermes_constants.get_subprocess_home()., Named profiles get their own isolated HOME., Verify _make_run_env() injects HOME into subprocess envs. (+5 more)

### Community 191 - "Community 191"
Cohesion: 0.07
Nodes (14): Tests for hermes_cli.model_normalize — provider-aware model name normalization., OpenCode Go model names with dots must pass through unchanged., opencode-go must NOT be in the dot-to-hyphen provider set., Anthropic API still needs dots→hyphens., OpenCode Zen follows Anthropic convention (dots→hyphens)., Copilot preserves dots in model names., Aggregators need vendor/model slugs., TestAggregatorProviders (+6 more)

### Community 192 - "Community 192"
Cohesion: 0.12
Nodes (7): _make_args(), Tests for hermes_cli/webhook.py — webhook subscription CLI., TestList, TestPersistence, TestRemove, TestSubscribe, TestWebhookEnabledGate

### Community 193 - "Community 193"
Cohesion: 0.11
Nodes (17): _chat_response_with_memory_call(), _FakeOpenAI, _make_agent(), Tests for flush_memories() working correctly across all provider modes.  Catches, When auxiliary client is unavailable and we fall back to direct         OpenAI c, When an auxiliary client is available, flush_memories should use it     instead, Non-Codex mode with no auxiliary falls back to self.client., Verify that memory tool calls from the flush response actually get executed. (+9 more)

### Community 194 - "Community 194"
Cohesion: 0.12
Nodes (12): adapter_factory(), _ensure_discord_mock(), _make_discord_adapter(), test_all_mode_all_chunks_reference(), test_first_mode_only_first_chunk_references(), test_invalid_mode_falls_back_to_first_behavior(), test_no_reply_to_param_no_reference(), test_off_mode_no_reply_reference() (+4 more)

### Community 195 - "Community 195"
Cohesion: 0.17
Nodes (21): _ensure_discord_mock(), FakeDMChannel, FakeForumChannel, FakeTextChannel, FakeThread, make_message(), test_discord_accepts_and_strips_bot_mentions_when_required(), test_discord_auto_thread_can_be_disabled() (+13 more)

### Community 196 - "Community 196"
Cohesion: 0.11
Nodes (21): _import_cli(), _install_prompt_toolkit_stubs(), When provider resolves to openai-codex and no model was explicitly     chosen, t, Save and restore tools/cli/run_agent modules around every test., Model comes from config.yaml, not LLM_MODEL env var.     Config.yaml is the sing, When the user sets model.default in config.yaml to a specific codex     model, _, If the user explicitly passes a Codex-compatible model, it must be     preserved, openai/gpt-5.3-codex should become gpt-5.3-codex — the Codex     Responses API d (+13 more)

### Community 197 - "Community 197"
Cohesion: 0.19
Nodes (26): _check_send_message(), _describe_media_for_mirror(), _error(), _get_cron_auto_delivery_target(), _handle_list(), _handle_send(), _maybe_skip_cron_duplicate_send(), _parse_target_ref() (+18 more)

### Community 198 - "Community 198"
Cohesion: 0.08
Nodes (8): Tests for hermes tools disable/enable/list command (backend)., TestToolsDisableBuiltin, TestToolsDisableMcp, TestToolsEnableBuiltin, TestToolsEnableMcp, TestToolsList, TestToolsMixedTargets, TestToolsValidation

### Community 199 - "Community 199"
Cohesion: 0.08
Nodes (10): Tests for agent.title_generator — auto-generated session titles., Tests for maybe_auto_title() — the fire-and-forget entry point., Should not fire for conversations with more than 2 user messages., Should fire a background thread for the first exchange., Unit tests for generate_title()., Long user/assistant messages should be truncated in the LLM request., Tests for auto_title_session() — the sync worker function., TestAutoTitleSession (+2 more)

### Community 200 - "Community 200"
Cohesion: 0.13
Nodes (16): _make_author(), _make_message(), Tests for Discord system message filtering (thread renames, pins, etc.)., Create a mock Discord author., Create a mock Discord message with a specific type., Test that Discord system messages (thread renames, pins, etc.) are ignored., Simulate the on_message filter logic and return whether message was accepted., Regular user messages (type=default) should be accepted. (+8 more)

### Community 201 - "Community 201"
Cohesion: 0.14
Nodes (16): _make_author(), _make_message(), Tests for Discord bot message filtering (DISCORD_ALLOW_BOTS)., Create a mock Discord author., Default behavior (no env var) should be 'none'., Allow_bots value should be case-insensitive., Create a mock Discord message., Test the DISCORD_ALLOW_BOTS filtering logic. (+8 more)

### Community 202 - "Community 202"
Cohesion: 0.08
Nodes (9): Tests for document cache utilities in gateway/platforms/base.py.  Covers: get_do, Point the module-level DOCUMENT_CACHE_DIR to a fresh tmp_path., Malicious directory components are stripped — only the leaf name survives., A filename that is literally '..' falls back to 'document'., _redirect_cache(), TestCacheDocumentFromBytes, TestCleanupDocumentCache, TestGetDocumentCacheDir (+1 more)

### Community 203 - "Community 203"
Cohesion: 0.08
Nodes (9): E2E tests for gateway slash commands (Telegram, Discord).  Each test drives a me, Verify session state changes across command sequences., Verify the pipeline handles unauthorized users., Verify the pipeline handles send failures gracefully., Gateway slash commands dispatched through the full adapter pipeline., TestAuthorization, TestSendFailureResilience, TestSessionLifecycle (+1 more)

### Community 204 - "Community 204"
Cohesion: 0.08
Nodes (16): Tests for ManagedServer / tool-parser integration.  Validates that: 1. The insta, ManagedServer checks `if parsed_tool_calls:` — None should be falsy., ManagedServer uses `parsed_content or ""` — must be str or None., Test that hermes_base_env.py's tool-parser wiring matches the current API., Hermes wires parser selection through ServerManager.tool_parser., Verify hermes_base_env uses the config field rather than a local parser instance, Test that ManagedServer's API matches what hermes-agent expects., ManagedServer should accept tool_call_parser parameter. (+8 more)

### Community 205 - "Community 205"
Cohesion: 0.08
Nodes (16): Tests that search_files excludes hidden directories by default.  Regression for, _write_index_cache should create .ignore in .hub/ directory., Create a directory tree with hidden and visible directories., _search_files uses find, which should exclude hidden directories., find should not return files from .hub/ directory., find should not return files from .git/ directory., find should still return files from visible directories., _search_with_grep should exclude hidden directories. (+8 more)

### Community 206 - "Community 206"
Cohesion: 0.17
Nodes (25): cmd_book(), cmd_event(), cmd_history(), cmd_market(), cmd_price(), cmd_search(), cmd_trades(), cmd_trending() (+17 more)

### Community 207 - "Community 207"
Cohesion: 0.13
Nodes (20): _jwt_with_email(), Tests for auth subcommands backed by the credential pool., Removing an env-seeded credential should also clear the env var from .env     so, After removing an env-seeded credential, load_pool should NOT re-create it., Removing a manually-added credential should NOT touch .env., Removing a claude_code credential must prevent it from being re-seeded., test_auth_add_anthropic_oauth_persists_pool_entry(), test_auth_add_api_key_persists_manual_entry() (+12 more)

### Community 208 - "Community 208"
Cohesion: 0.08
Nodes (5): Tests for agent.models_dev — models.dev registry integration., TestExtractContext, TestFetchModelsDev, TestLookupModelsDevContext, TestProviderMapping

### Community 209 - "Community 209"
Cohesion: 0.12
Nodes (13): Tests for optional-skills/productivity/memento-flashcards/scripts/youtube_quiz.p, Handle plain list segments (no to_raw_data method)., Run main() with given argv and return parsed JSON output., When youtube-transcript-api is not installed, report the error., Create a mock youtube_transcript_api module., _run(), TestFetchMissingDependency, TestFetchWithMockedAPI (+5 more)

### Community 210 - "Community 210"
Cohesion: 0.13
Nodes (23): custom_provider_slug(), determine_api_mode(), get_label(), get_provider(), HermesOverlay, is_aggregator(), normalize_provider(), ProviderDef (+15 more)

### Community 211 - "Community 211"
Cohesion: 0.17
Nodes (22): _build_folder_listing(), _code_fence_language(), ContextReference, ContextReferenceResult, _ensure_reference_path_allowed(), _expand_file_reference(), _expand_folder_reference(), _expand_git_reference() (+14 more)

### Community 212 - "Community 212"
Cohesion: 0.11
Nodes (14): _make_chat_args(), _make_setup_args(), Tests for non-interactive setup and first-run headless behavior., --reset should rewrite config.yaml even when the wizard cannot run interactively, Bare `hermes` should not prompt for input when no provider exists and stdin is h, Returning-user menu should map Terminal Backend to the terminal setup, not TTS., Returning-user menu should only show selectable actions., `hermes setup tts` should parse and dispatch like other setup sections. (+6 more)

### Community 213 - "Community 213"
Cohesion: 0.09
Nodes (12): Tests for percentage clamping at 100% across display paths.  PR #3480 capped con, tools/memory_tool.py — _success_response and _render_block pct, Percentage should be capped at 100 even if current > limit., cli.py — /stats command percentage, Tokens exceeding context_length should show max 100%., gateway/run.py — _format_usage_stats percentage, Verify the actual source files have min(100, ...) applied., _read_file() (+4 more)

### Community 214 - "Community 214"
Cohesion: 0.11
Nodes (9): Tests for gateway/mirror.py — session mirroring., Helper to write a fake sessions.json and patch module-level paths., Verify _append_to_sqlite closes the SessionDB connection., Verify connection is closed even when append_message raises., _setup_sessions(), TestAppendToJsonl, TestAppendToSqlite, TestFindSessionId (+1 more)

### Community 215 - "Community 215"
Cohesion: 0.18
Nodes (19): _ensure_discord_mock(), FakeDMChannel, FakeTextChannel, FakeThread, make_message(), test_config_bridges_ignored_channels(), test_config_bridges_no_thread_channels(), test_config_env_var_takes_precedence() (+11 more)

### Community 216 - "Community 216"
Cohesion: 0.08
Nodes (6): Tests for gateway/sticker_cache.py — sticker description cache., set_name alone (no emoji) produces no context — only emoji+set_name triggers 'fr, TestBuildAnimatedStickerInjection, TestBuildStickerInjection, TestCacheSticker, TestLoadSaveCache

### Community 217 - "Community 217"
Cohesion: 0.12
Nodes (19): _make_adapter(), _make_audio_event(), _make_state_store(), Tests for Matrix voice message support (MSC3245).  Updated for the mautrix-pytho, Test that MSC3245 voice messages are detected and tagged correctly., Test graceful fallback when voice caching fails., Test that send_voice includes MSC3245 field for native voice rendering., Create a MatrixAdapter with mocked config. (+11 more)

### Community 218 - "Community 218"
Cohesion: 0.08
Nodes (4): Tests for _is_write_denied() — verifies deny list blocks sensitive paths on all, TestWriteAllowed, TestWriteDenyExactPaths, TestWriteDenyPrefixes

### Community 219 - "Community 219"
Cohesion: 0.11
Nodes (15): _make_env_config(), Tests for foreground timeout cap in terminal_tool.  Ensures that foreground comm, Background commands should NOT be subject to foreground timeout cap., Default timeout (180s) should not trigger rejection., Return a minimal _get_env_config()-shaped dict with optional overrides., Timeout exactly at FOREGROUND_MAX_TIMEOUT should execute normally., Verify the FOREGROUND_MAX_TIMEOUT constant and schema., Default FOREGROUND_MAX_TIMEOUT is 600 when env var is not set. (+7 more)

### Community 220 - "Community 220"
Cohesion: 0.09
Nodes (8): Tests for hermes_cli.gateway., PID-based wait with force-kill on timeout., If get_running_pid returns None, exit instantly., Process exits after a couple of polls — no SIGKILL needed., When the process doesn't exit, force-kill the saved PID., ProcessLookupError during force-kill is not fatal., TestSystemdLingerStatus, TestWaitForGatewayExit

### Community 221 - "Community 221"
Cohesion: 0.09
Nodes (12): Tests for .env file corruption repair., Two KEY=VALUE pairs jammed on one line get split., A well-formed .env file passes through unchanged (modulo trailing newlines)., Lines missing trailing newline get one added., Three known keys on one line all get separated., A value containing '=' shouldn't be falsely split (lowercase in value)., Unknown key names on one line are NOT split (avoids false positives)., Concatenation is detected even when value ends with digits. (+4 more)

### Community 222 - "Community 222"
Cohesion: 0.14
Nodes (12): _create_hook(), _patch_no_builtins(), Tests for gateway/hooks.py — event hook system., Helper to create a hook directory with HOOK.yaml and handler.py., Suppress built-in hook registration so tests only exercise user-hook discovery., test_emit_calls_sync_handler(), test_emit_default_context(), test_handler_error_does_not_propagate() (+4 more)

### Community 223 - "Community 223"
Cohesion: 0.13
Nodes (6): _make_context(), Tests for PII redaction in gateway session context prompts., Discord needs real IDs for <@user_id> mentions., Slack may need IDs for mentions too., TestBuildSessionContextPromptRedaction, TestHashHelpers

### Community 224 - "Community 224"
Cohesion: 0.14
Nodes (9): Tests for the config.yaml → env var bridge logic in gateway/run.py.  Specificall, cwd: '.' should trigger MESSAGING_CWD fallback., MESSAGING_CWD in initial env should be picked up as fallback., Explicit top-level cwd should take precedence over MESSAGING_CWD., Simulate the gateway config bridge logic from gateway/run.py.      Returns the r, Top-level `cwd:` should be treated as `terminal.cwd`., terminal.cwd should win over top-level cwd., _simulate_config_bridge() (+1 more)

### Community 225 - "Community 225"
Cohesion: 0.11
Nodes (14): _make_response(), Tests for None guard on browser_tool LLM response content.  browser_tool.py has, Build a minimal OpenAI-compatible ChatCompletion response stub., When LLM returns None content, should fall back to truncated snapshot., Normal string content should pass through., Empty string content should also fall back to truncated., tools/browser_tool.py — browser_vision() analysis extraction, When LLM returns None content, analysis should have a fallback message. (+6 more)

### Community 226 - "Community 226"
Cohesion: 0.09
Nodes (12): Tests for --yolo (HERMES_YOLO_MODE) approval bypass., HERMES_YOLO_MODE should not be set by default., Empty string for HERMES_YOLO_MODE should not trigger bypass., Gateway /yolo should only bypass approvals for the active session., Combined guard should honor session-scoped YOLO without affecting others., Session cleanup must remove YOLO bypass state., When HERMES_YOLO_MODE is set, all dangerous commands are auto-approved., Without yolo mode, dangerous commands in interactive mode require approval. (+4 more)

### Community 227 - "Community 227"
Cohesion: 0.16
Nodes (17): BillingRoute, CostResult, estimate_usage_cost(), get_pricing(), get_pricing_entry(), has_known_pricing(), _lookup_official_docs_pricing(), normalize_usage() (+9 more)

### Community 228 - "Community 228"
Cohesion: 0.12
Nodes (13): _mock_httpx_client(), Tests for Ollama num_ctx context length detection and injection.  Covers:   agen, Different model architectures use different key prefixes in model_info., Should return None if model_info has no context_length key., Create a mock httpx.Client context manager that returns given /api/show data., Test the Ollama /api/show context length query., Should extract context_length from GGUF model_info metadata., If the Modelfile sets num_ctx explicitly, that should take priority. (+5 more)

### Community 229 - "Community 229"
Cohesion: 0.09
Nodes (10): external_skills_dir(), hermes_home(), Tests for external skill directories (skills.external_dirs config)., If the same skill name exists locally and externally, local wins., Create a temp dir with a sample external skill., Create a minimal HERMES_HOME with config., TestExternalSkillsInFindAll, TestExternalSkillView (+2 more)

### Community 230 - "Community 230"
Cohesion: 0.1
Nodes (8): FakeCredentials, FakeFlow, Regression tests for Google Workspace OAuth setup.  These tests cover the headle, Partial scopes are accepted with a warning (gws migration: v2.0)., reset(), setup_module(), TestExchangeAuthCode, TestGetAuthUrl

### Community 231 - "Community 231"
Cohesion: 0.09
Nodes (5): Tests for the API server bind-address startup guard.  Validates that is_network_, Direct tests for the address classification helper., If a hostname resolves to both loopback and non-loopback, it's         network-a, Unresolvable hostnames should require an API key (fail closed)., TestIsNetworkAccessible

### Community 232 - "Community 232"
Cohesion: 0.34
Nodes (20): Copy-ConfigTemplates(), Install-Dependencies(), Install-NodeDeps(), Install-Repository(), Install-SystemPackages(), Install-Uv(), Install-Venv(), Invoke-SetupWizard() (+12 more)

### Community 233 - "Community 233"
Cohesion: 0.18
Nodes (8): _make_agent(), _mock_client(), Tests for ordered provider fallback chain (salvage of PR #1761).  Extends the si, If resolve_provider_client returns None, skip to next in chain., Create a minimal AIAgent with optional fallback config., If resolve_provider_client raises, skip to next in chain., TestFallbackChainAdvancement, TestFallbackChainInit

### Community 234 - "Community 234"
Cohesion: 0.1
Nodes (6): Tests for agent/prompt_caching.py — Anthropic cache control injection., Native Anthropic path: cache_control injected top-level (adapter moves it inside, OpenRouter path: top-level cache_control on role:tool is invalid and causes sile, Empty text blocks cannot have cache_control (Anthropic rejects them)., TestApplyAnthropicCacheControl, TestApplyCacheMarker

### Community 235 - "Community 235"
Cohesion: 0.2
Nodes (20): _make_adapter(), _make_event(), test_config_bridges_telegram_reactions(), test_config_reactions_env_takes_precedence(), test_on_processing_complete_cancelled_keeps_existing_reaction(), test_on_processing_complete_failure(), test_on_processing_complete_skipped_when_disabled(), test_on_processing_complete_success() (+12 more)

### Community 236 - "Community 236"
Cohesion: 0.19
Nodes (14): _make_runner(), StubAdapter, test_adapter_create_returns_none(), test_no_failed_platforms_watcher_idles(), test_nonretryable_error_triggers_shutdown(), test_nonretryable_runtime_error_not_queued(), test_reconnect_gives_up_after_max_attempts(), test_reconnect_nonretryable_removed_from_queue() (+6 more)

### Community 237 - "Community 237"
Cohesion: 0.13
Nodes (14): _path_escapes_skill_dir(), Tests for the skill_view path boundary check.  Regression test: the original che, Reproduce the boundary check from tools/skills_tool.py.      Returns True when t, Verify the path boundary check works on all platforms., A file inside the skill directory must NOT be flagged., Deeply nested valid paths must also pass., A file outside the skill directory must be flagged., A file in a sibling skill directory must be flagged.          This catches prefi (+6 more)

### Community 238 - "Community 238"
Cohesion: 0.14
Nodes (19): build_plan_path(), build_preloaded_skills_prompt(), build_skill_invocation_message(), _build_skill_message(), get_skill_commands(), _inject_skill_config(), _load_skill_payload(), Shared slash command helpers for skills and built-in prompt-style modes.  Shared (+11 more)

### Community 239 - "Community 239"
Cohesion: 0.1
Nodes (19): Tests for agent.retry_utils jittered backoff., Base delay should double each attempt (before jitter)., Even with high attempt numbers, delay should not exceed max_delay., With jitter enabled, delays should vary across calls., First attempt delay should equal base_delay (with no jitter)., base_delay=0 should return max_delay (guard against busy-wait)., Very large attempt numbers should not overflow and should return max_delay., Negative attempt should not crash and behaves like attempt=1. (+11 more)

### Community 240 - "Community 240"
Cohesion: 0.1
Nodes (19): Tests for the update check mechanism in hermes_cli.banner., get_update_result() returns None when check hasn't completed within timeout., _invalidate_update_cache() should delete .update_check from ALL profiles., __version__ should be bare semver without a 'v' prefix., Works fine when no profiles directory exists (single-profile setup)., When cache is fresh, check_for_updates should return cached value without callin, When cache is expired, check_for_updates should call git fetch., Returns None when .git directory doesn't exist anywhere. (+11 more)

### Community 241 - "Community 241"
Cohesion: 0.1
Nodes (7): Tests for file permissions hardening on sensitive files., Test the _secure_file and _secure_dir helpers., Verify cron files get secure permissions., Verify config files get secure permissions., TestConfigFilePermissions, TestCronFilePermissions, TestSecureHelpers

### Community 242 - "Community 242"
Cohesion: 0.26
Nodes (17): _ensure_discord_mock(), FakeDMChannel, make_attachment(), make_message(), _mock_aiohttp_download(), _redirect_cache(), test_download_error_handled(), test_image_attachment_unaffected() (+9 more)

### Community 243 - "Community 243"
Cohesion: 0.1
Nodes (6): Tests for TelegramPlatform._merge_caption caption deduplication logic., These are the exact scenarios that the old substring check got wrong., TestMergeCaptionBasic, TestMergeCaptionMultipleItems, TestMergeCaptionSubstringBug, TestMergeCaptionWhitespace

### Community 244 - "Community 244"
Cohesion: 0.18
Nodes (16): _ensure_slack_mock(), _make_adapter(), test_api_failure_returns_empty(), test_bot_message_ts_cap(), test_deny_action(), test_empty_thread(), test_fetches_and_formats_context(), test_not_connected() (+8 more)

### Community 245 - "Community 245"
Cohesion: 0.1
Nodes (12): Tests for Singularity/Apptainer preflight availability check.  Verifies that a c, _find_singularity_executable resolution tests., When both are available, apptainer should be preferred., When only singularity is available, use it., Must raise RuntimeError with install instructions., _ensure_singularity_available preflight tests., Returns the executable name when version check passes., Raises RuntimeError when version command fails. (+4 more)

### Community 246 - "Community 246"
Cohesion: 0.13
Nodes (19): correctness_reward_func(), extract_answer(), extract_xml_tag(), format_reward_func(), get_dataset(), get_peft_config(), incremental_format_reward_func(), main() (+11 more)

### Community 247 - "Community 247"
Cohesion: 0.16
Nodes (19): _canonical_skills(), check_cronjob_requirements(), cronjob(), _format_job(), list_cronjobs(), _normalize_optional_job_value(), _origin_from_env(), Cron job management tools for Hermes Agent.  Expose a single compressed action-o (+11 more)

### Community 248 - "Community 248"
Cohesion: 0.15
Nodes (3): switchPlatform(), switchStepPlatform(), TerminalDemo

### Community 249 - "Community 249"
Cohesion: 0.11
Nodes (5): Tests for ${ENV_VAR} substitution in config.yaml values., Verify that load_cli_config() also expands ${VAR} references., TestExpandEnvVars, TestLoadCliConfigExpansion, TestLoadConfigExpansion

### Community 250 - "Community 250"
Cohesion: 0.19
Nodes (5): _make_source(), _make_store(), TestResetPolicyNotify, TestSessionEntryReason, TestShouldResetReason

### Community 251 - "Community 251"
Cohesion: 0.11
Nodes (8): Tests for skill fuzzy patching via tools.fuzzy_match., Fuzzy matching should also work on supporting files., Fuzzy matching should still run frontmatter validation on SKILL.md., The dispatcher should route to the fuzzy-matching patch., Patch with extra leading whitespace should still find the target., Patch where only indentation differs should succeed., Multiple fuzzy matches should return an error without replace_all., TestFuzzyPatchSkill

### Community 252 - "Community 252"
Cohesion: 0.11
Nodes (10): Tests for probe_mcp_server_tools() in tools.mcp_tool., Ensure clean MCP module state before/after each test., Tools without descriptions get empty string., _stop_mcp_loop is called even when probe fails., Disabled servers are not probed., Tests for the lightweight probe_mcp_server_tools function., Successfully probed server returns its tools list., Servers that fail to connect are silently skipped. (+2 more)

### Community 253 - "Community 253"
Cohesion: 0.15
Nodes (9): Integration tests for the Daytona terminal backend.  Requires DAYTONA_API_KEY to, Provide a unique task_id and clean up the sandbox after the test., Write a file, stop the sandbox, resume it, assert the file persists., _run(), task_id(), TestDaytonaBasic, TestDaytonaFilesystem, TestDaytonaIsolation (+1 more)

### Community 254 - "Community 254"
Cohesion: 0.19
Nodes (17): calendar_create(), calendar_delete(), calendar_list(), contacts_list(), docs_get(), drive_search(), gmail_get(), gmail_labels() (+9 more)

### Community 255 - "Community 255"
Cohesion: 0.15
Nodes (18): auto_jailbreak(), _build_messages(), _detect_model_family(), _get_api_key(), _get_current_model(), Detect model family from model ID string., Read current model and provider from Hermes config.yaml.     Returns (model_str,, Get the appropriate API key. (+10 more)

### Community 256 - "Community 256"
Cohesion: 0.16
Nodes (17): detect_vendor(), _dots_to_hyphens(), _normalize_for_deepseek(), normalize_model_for_provider(), _normalize_provider_alias(), _prepend_vendor(), Per-provider model name normalization.  Different LLM providers expect model ide, Map any model input to one of DeepSeek's two accepted identifiers.      Rules: (+9 more)

### Community 257 - "Community 257"
Cohesion: 0.11
Nodes (10): config_home(), Tests that provider selection via `hermes model` always persists correctly.  Reg, _model_flow_copilot should persist provider/base_url/model together., _model_flow_copilot_acp should persist provider/base_url/model together., Isolated HERMES_HOME with a minimal string-format config., When config.model is a plain string, _save_model_choice must         convert it, When config.model is already a dict, _save_model_choice preserves it., _model_flow_api_key_provider must persist the provider even when         config. (+2 more)

### Community 258 - "Community 258"
Cohesion: 0.11
Nodes (11): Tests for the AsyncHttpxClientWrapper.__del__ neuter fix.  The OpenAI SDK's ``As, Entries with an open loop should be preserved., Sync entries (cached_loop=None) should be preserved., Verify neuter_async_httpx_del replaces __del__ on the SDK class., After neuter, __del__ should do nothing (no RuntimeError)., Calling neuter twice doesn't break anything., neuter_async_httpx_del doesn't raise if the openai SDK isn't installed., Verify stale cache entries are evicted and force-closed. (+3 more)

### Community 259 - "Community 259"
Cohesion: 0.11
Nodes (12): _clean_client_cache(), Tests for cross-loop client cache isolation fix (#2681).  Verifies that _get_cac, Simulate gateway mode: _run_async spawns a thread with asyncio.run(),         wh, A cached client whose loop has closed should be replaced., Return a unique mock client each time, simulating AsyncOpenAI creation., Clear the client cache before each test., Verify async clients are cached per-event-loop, not globally., Within a single event loop, the same client should be returned. (+4 more)

### Community 260 - "Community 260"
Cohesion: 0.18
Nodes (9): _make_runner(), ProgressCaptureAdapter, _run_long_preview_helper(), test_all_mode_default_truncation_40_chars(), test_all_mode_no_truncation_when_preview_fits(), test_all_mode_respects_custom_preview_length(), test_run_agent_progress_does_not_use_event_message_id_for_telegram_dm(), test_run_agent_progress_stays_in_originating_topic() (+1 more)

### Community 261 - "Community 261"
Cohesion: 0.16
Nodes (8): _patch_info(), Tests for GatewayRunner._format_session_info — session config surfacing., If runtime resolution raises, should still produce output., Create a bare GatewayRunner without __init__., Return a context-manager stack that patches _format_session_info deps., No config.yaml should not crash., runner(), TestFormatSessionInfo

### Community 262 - "Community 262"
Cohesion: 0.2
Nodes (9): DummyTelegramAdapter, _make_event(), test_cancel_background_tasks_marks_expected_cancellation_cancelled(), test_handle_message_does_not_interrupt_different_topic(), test_handle_message_interrupts_same_topic(), test_process_message_background_marks_cancellation_unsuccessful(), test_process_message_background_marks_exception_unsuccessful(), test_process_message_background_marks_total_send_failure_unsuccessful() (+1 more)

### Community 263 - "Community 263"
Cohesion: 0.15
Nodes (11): _filter_history(), Tests for transcript history offset fix.  Regression tests for a bug where the g, First turn has no session_meta, so both approaches agree., Two session_meta entries double the offset error.          This can happen when, system messages in history are also stripped from agent_history., When agent has fewer messages than offset, return [] not all.          The old c, Tool call messages pass through the filter, keeping offset correct., Replicate the agent_history filtering from GatewayRunner._run_agent.      Strips (+3 more)

### Community 264 - "Community 264"
Cohesion: 0.11
Nodes (5): Tests for _ThreadedProcessHandle — the adapter for SDK backends., TestBasicExecution, TestCancelFn, TestPolling, TestStdoutPipe

### Community 265 - "Community 265"
Cohesion: 0.11
Nodes (7): Tests for file write safety and HERMES_WRITE_SAFE_ROOT sandboxing.  Based on PR, Basic sanity checks for the static write deny list., HERMES_WRITE_SAFE_ROOT should sandbox writes to a specific subtree., ~ in HERMES_WRITE_SAFE_ROOT should be expanded., Even if a static-denied path is inside the safe root, it's still denied., TestSafeWriteRoot, TestStaticDenyList

### Community 266 - "Community 266"
Cohesion: 0.27
Nodes (16): check(), check_bot_permissions(), check_config(), check_env_vars(), check_packages(), check_system_tools(), main(), mask() (+8 more)

### Community 267 - "Community 267"
Cohesion: 0.16
Nodes (11): _jwt_with_exp(), Tests for Codex auth — tokens stored in Hermes auth store (~/.hermes/auth.json)., Verify Hermes never writes to ~/.codex/auth.json., Write Codex tokens into the Hermes auth store., _setup_hermes_auth(), test_codex_tokens_not_written_to_shared_file(), test_read_codex_tokens_success(), test_resolve_codex_runtime_credentials_force_refresh() (+3 more)

### Community 268 - "Community 268"
Cohesion: 0.14
Nodes (7): Regression tests for Nous OAuth refresh + agent-key mint interactions., Verify _resolve_verify falls back to True when CA bundle path doesn't exist., _setup_nous_auth(), test_mint_retry_uses_latest_rotated_refresh_token(), test_refresh_token_persisted_when_mint_returns_insufficient_credits(), test_refresh_token_persisted_when_mint_times_out(), TestResolveVerifyFallback

### Community 269 - "Community 269"
Cohesion: 0.15
Nodes (10): _FakeOpenAI, _make_agent(), Test validation error prevention for strict APIs (Fireworks, etc.), Simulating Fireworks provider should trigger sanitization., Codex responses mode should NOT sanitize., Verify tool_call field sanitization prevents 400 errors on strict APIs., Messages should be Fireworks-compatible after sanitization., Codex mode should preserve fields for Responses API replay. (+2 more)

### Community 270 - "Community 270"
Cohesion: 0.14
Nodes (14): Tests for Google Workspace gws bridge and CLI wrapper., Missing token file causes exit with code 1., main() sets GOOGLE_WORKSPACE_CLI_TOKEN in subprocess env., calendar list without dates uses +agenda helper., calendar list with --start/--end uses raw events list API., Non-expired token is returned without refresh., Expired token triggers a refresh via token_uri., test_api_calendar_list_respects_date_range() (+6 more)

### Community 271 - "Community 271"
Cohesion: 0.35
Nodes (16): _make_discord_adapter(), _make_event(), _make_feishu_adapter(), _make_matrix_adapter(), _make_telegram_adapter(), _make_wecom_adapter(), test_adaptive_delay_for_near_limit_chunk(), test_batch_cleans_up_after_flush() (+8 more)

### Community 272 - "Community 272"
Cohesion: 0.18
Nodes (4): _make_adapter(), TestWeixinChunking, TestWeixinConfig, TestWeixinFormatting

### Community 273 - "Community 273"
Cohesion: 0.4
Nodes (16): _make_adapter(), _make_event(), _session_key(), test_approve_bypasses_guard(), test_background_bypasses_guard(), test_deny_bypasses_guard(), test_file_path_not_treated_as_command(), test_new_bypasses_guard() (+8 more)

### Community 274 - "Community 274"
Cohesion: 0.12
Nodes (10): fake_skills(), Tests for path traversal prevention in skill_view.  Regression tests for issue #, Create a fake skills directory with one skill and a sensitive file outside., Direct .. traversal should be rejected., Nested .. traversal should also be rejected., Valid paths within the skill directory should work normally., Calling skill_view without file_path should return the SKILL.md., Symlinks pointing outside the skill directory should be blocked. (+2 more)

### Community 275 - "Community 275"
Cohesion: 0.16
Nodes (10): _make_cli(), Tests for automatic MCP reload when config.yaml mcp_servers section changes., If mtime and mcp_servers unchanged, _reload_mcp is NOT called., If file mtime changes but mcp_servers is identical, no reload., Adding a new MCP server to config triggers auto-reload., Removing an MCP server from config triggers auto-reload., Create a minimal HermesCLI instance with mocked config., If called within CONFIG_WATCH_INTERVAL, stat() is skipped. (+2 more)

### Community 276 - "Community 276"
Cohesion: 0.25
Nodes (16): _can_merge(), _consolidate_text(), _find_elements(), _first_child_run(), _get_child(), _get_children(), _is_adjacent(), _is_run() (+8 more)

### Community 277 - "Community 277"
Cohesion: 0.13
Nodes (2): _git(), sample_repo()

### Community 278 - "Community 278"
Cohesion: 0.12
Nodes (1): TestInsightsPopulated

### Community 279 - "Community 279"
Cohesion: 0.17
Nodes (11): extract_media_tags_broken(), extract_media_tags_fixed(), Tests for MEDIA tag extraction from tool results.  Verifies that MEDIA tags (e.g, MEDIA tags from the current turn SHOULD be extracted., Multiple TTS calls in history should NOT accumulate in new responses., Extract MEDIA tags from tool results, but ONLY from new messages     (those adde, Multiple MEDIA tags in current turn should be deduplicated., The BROKEN behavior: extract MEDIA tags from ALL messages including history. (+3 more)

### Community 280 - "Community 280"
Cohesion: 0.14
Nodes (3): _DisabledAdapter, _RetryableFailureAdapter, test_runner_returns_failure_for_retryable_startup_errors()

### Community 281 - "Community 281"
Cohesion: 0.26
Nodes (13): _FakeResponse, _install_fake_tools_package(), _load_tool_module(), Save and restore sys.modules entries so fakes don't leak to other tests., _reset_modules(), _restore_tool_and_agent_modules(), test_managed_modal_create_and_cleanup_preserve_gateway_persistence_fields(), test_managed_modal_create_sends_a_stable_idempotency_key() (+5 more)

### Community 282 - "Community 282"
Cohesion: 0.32
Nodes (14): _install_fake_tools_package(), _load_tool_module(), _reset_modules(), _restore_tool_and_agent_modules(), test_browser_use_explicit_local_mode_stays_local_even_when_managed_gateway_is_ready(), test_browser_use_managed_gateway_adds_idempotency_key_and_persists_external_call_id(), test_browser_use_managed_gateway_preserves_pending_idempotency_key_for_in_progress_conflicts(), test_browser_use_managed_gateway_reuses_pending_idempotency_key_after_timeout() (+6 more)

### Community 283 - "Community 283"
Cohesion: 0.25
Nodes (6): EvidenceStore, main(), _now_iso(), Re-compute SHA-256 for all entries and report mismatches., Search for keyword in content, source, actor, or url., _sha256()

### Community 284 - "Community 284"
Cohesion: 0.3
Nodes (9): _build_agent(), _connection_error(), FakeRequestClient, FakeSharedClient, OpenAIFactory, test_closed_shared_client_is_recreated_before_request(), test_concurrent_requests_do_not_break_each_other_when_one_client_closes(), test_retry_after_api_connection_error_recreates_request_client() (+1 more)

### Community 285 - "Community 285"
Cohesion: 0.18
Nodes (10): Tests for OpenRouter variant tag preservation in model switching.  Regression te, Run switch_model with mocked dependencies, return the resolved model name., OpenRouter variant tags (:free, :extended, :fast) must survive model switching., Legacy vendor:model (no slash) should still be converted to vendor/model., vendor:model:free (no slash) → vendor/model:free — first colon becomes slash., Bare model names without colons or slashes should work normally., Standard vendor/model slugs without tags pass through unchanged., _run_switch() (+2 more)

### Community 286 - "Community 286"
Cohesion: 0.22
Nodes (7): _build_runner(), _FakeRegistry, test_no_thread_id_sends_no_metadata(), test_run_process_watcher_respects_notification_mode(), test_thread_id_passed_to_send(), TestLoadBackgroundNotificationsMode, _watcher_dict()

### Community 287 - "Community 287"
Cohesion: 0.16
Nodes (4): _FatalAdapter, _RuntimeRetryableAdapter, test_runner_queues_retryable_runtime_fatal_for_reconnection(), test_runner_requests_clean_exit_for_nonretryable_startup_conflict()

### Community 288 - "Community 288"
Cohesion: 0.32
Nodes (14): _make_event(), _make_runner(), test_background_in_help_output(), test_bg_alias_no_prompt_shows_usage(), test_empty_prompt_shows_usage(), test_exception_sends_error_message(), test_no_adapter_returns_silently(), test_no_credentials_sends_error() (+6 more)

### Community 289 - "Community 289"
Cohesion: 0.21
Nodes (6): _new_should_allow(), _old_should_allow(), Regression tests for skills guard policy precedence.  Official/builtin skills sh, Simulate the BROKEN old logic., Simulate the FIXED logic., TestPolicyPrecedenceForDangerousVerdicts

### Community 290 - "Community 290"
Cohesion: 0.19
Nodes (14): main(), Test executing Python code in Modal., Test installing a package with pip in Modal., Test that filesystem persists between commands in the same task., Test that different task_ids get isolated environments., Run all Modal terminal tests., Test that Modal requirements are met., Test executing a simple command. (+6 more)

### Community 291 - "Community 291"
Cohesion: 0.13
Nodes (8): Tests for save_config_value() in cli.py — atomic write behavior., save_config_value() must use atomic_yaml_write to avoid data loss., save_config_value must route through atomic_yaml_write, not bare open()., Writing a new key must not clobber existing config entries., Dot-separated paths create intermediate dicts as needed., Updating an existing key replaces the value., If atomic_yaml_write raises, the original file is untouched., TestSaveConfigValueAtomic

### Community 292 - "Community 292"
Cohesion: 0.18
Nodes (12): discover_fallback_ips(), _is_retryable_connect_error(), _normalize_fallback_ips(), parse_fallback_ip_env(), _query_doh_provider(), Telegram-specific network helpers.  Provides a hostname-preserving fallback tran, Return the IPv4 addresses that the OS resolver gives for api.telegram.org., Query one DoH provider and return A-record IPs. (+4 more)

### Community 293 - "Community 293"
Cohesion: 0.18
Nodes (14): check_session_search_requirements(), _format_conversation(), _format_timestamp(), _list_recent_sessions(), Summarize a single session conversation focused on the search query., Return metadata for the most recent sessions (no LLM calls)., Search past sessions and return focused summaries of matching conversations., Convert a Unix timestamp (float/int) or ISO string to a human-readable date. (+6 more)

### Community 294 - "Community 294"
Cohesion: 0.18
Nodes (13): copilot_device_code_login(), copilot_request_headers(), _gh_cli_candidates(), GitHub Copilot authentication utilities.  Implements the OAuth device code flow, Return a token from ``gh auth token`` when the GitHub CLI is available., Run the GitHub OAuth device code flow for Copilot.      Prints instructions for, Build the standard headers for Copilot API requests.      Replicates the header, Validate that a token is usable with the Copilot API.      Returns (valid, messa (+5 more)

### Community 295 - "Community 295"
Cohesion: 0.14
Nodes (9): config_home(), Tests that `hermes model` always shows the model selection menu for custom provi, First-time flow (no saved model) still works as before., Isolated HERMES_HOME with a minimal config., Ensure _model_flow_named_custom always probes and shows menu., When a model is already saved, the function must still call         fetch_api_mo, User selects a different model than the saved one., When endpoint probe fails and user presses Enter, saved model is used. (+1 more)

### Community 296 - "Community 296"
Cohesion: 0.18
Nodes (8): Tests for step_callback backward compatibility.  Verifies that the gateway's ste, The documented hook example: ', '.join(tool_names) should work., The gateway's _step_callback_sync normalizes prev_tools from run_agent., Build a minimal _step_callback_sync using the same logic as gateway/run.py., When prev_tools is list[dict], tool_names should be list[str]., When prev_tools is list[str] (legacy), tool_names should pass through., Empty or None prev_tools should produce empty tool_names., TestStepCallbackNormalization

### Community 297 - "Community 297"
Cohesion: 0.26
Nodes (13): _make_mock_agent(), _make_runner(), Tests for gateway /usage command — agent cache lookup and output fields., Create a mock AIAgent with realistic session counters., Build a bare GatewayRunner with just the fields _handle_usage_command needs., The main fix: /usage should find agents in _agent_cache between turns., test_cache_read_write_hidden_when_zero(), test_cached_agent_shows_detailed_usage() (+5 more)

### Community 298 - "Community 298"
Cohesion: 0.35
Nodes (4): _make_runner(), _make_source(), TestApplySessionModelOverride, TestIsIntentionalModelSwitch

### Community 299 - "Community 299"
Cohesion: 0.14
Nodes (8): Tests for delegate_tool toolset scoping.  Verifies that subagents cannot gain to, Subagent toolsets must be a subset of parent's enabled_toolsets., LLM requests toolsets parent doesn't have — extras are dropped., LLM requests subset of parent tools — all pass through., When toolsets is None/empty, child inherits parent's set., Blocked toolsets (delegation, clarify, etc.) are always removed., If parent has no overlap with requested, child gets nothing extra., TestToolsetIntersection

### Community 300 - "Community 300"
Cohesion: 0.14
Nodes (5): Regression tests for cron prompt injection scanner bypass.  The original regex `, Multi-word variants that previously bypassed the scanner., Original single-word patterns must still be caught., Ensure the broader regex doesn't create false positives., TestMultiWordInjectionBypass

### Community 301 - "Community 301"
Cohesion: 0.14
Nodes (3): Tests for _parse_env_var and _get_env_config env-var validation., Unit tests for _parse_env_var., TestParseEnvVar

### Community 302 - "Community 302"
Cohesion: 0.14
Nodes (5): Regression tests for browser session cleanup and screenshot recovery., When camofox mode + managed persistence, soft_cleanup fires instead of close., When camofox mode but managed persistence is off, camofox_close fires., TestBrowserCleanup, TestScreenshotPathRecovery

### Community 303 - "Community 303"
Cohesion: 0.19
Nodes (8): _create_skill(), Test that skill_view registers required env vars in the passthrough registry., Skills without required_environment_variables shouldn't register anything., Create a minimal skill directory with SKILL.md., When a skill declares required_environment_variables and the var IS set,, Remote-backed skills still register locally available env vars., When a skill declares required_environment_variables but the var is NOT set,, TestSkillViewRegistersPassthrough

### Community 304 - "Community 304"
Cohesion: 0.18
Nodes (13): build_animated_sticker_injection(), build_sticker_injection(), cache_sticker_description(), get_cached_description(), _load_cache(), Sticker description cache for Telegram.  When users send stickers, we describe t, Build injection text for animated/video stickers we can't analyze., Load the sticker cache from disk. (+5 more)

### Community 305 - "Community 305"
Cohesion: 0.15
Nodes (13): bulk_check(), check_available(), check_ssl(), dns_records(), main(), Query WHOIS servers for domain registration info., Resolve DNS records using system DNS + Google DoH., Check domain availability using passive signals (DNS + WHOIS + SSL). (+5 more)

### Community 306 - "Community 306"
Cohesion: 0.21
Nodes (13): clear_env_passthrough(), get_all_passthrough(), _get_allowed(), is_env_passthrough(), _load_config_passthrough(), Environment variable passthrough registry.  Skills that declare ``required_envir, Reset the skill-scoped allowlist (e.g. on session reset)., Get or create the allowed env vars set for the current context/session. (+5 more)

### Community 307 - "Community 307"
Cohesion: 0.2
Nodes (13): check_package_for_malware(), _infer_ecosystem(), _parse_npm_package(), _parse_package_from_args(), _parse_pypi_package(), _query_osv(), OSV malware check for MCP extension packages.  Before launching an MCP server vi, Parse npm package: @scope/name@version or name@version. (+5 more)

### Community 308 - "Community 308"
Cohesion: 0.15
Nodes (0): 

### Community 309 - "Community 309"
Cohesion: 0.15
Nodes (3): CLI context pressure display (agent/display.py).      The bar shows progress tow, Progress > 1.0 should cap both bar and percentage text at 100%., TestFormatContextPressure

### Community 310 - "Community 310"
Cohesion: 0.15
Nodes (3): Tests for MiniMax auxiliary client URL normalization.  MiniMax and MiniMax-CN se, api.anthropic.com doesn't end with /anthropic — should be untouched., TestToOpenaiBaseUrl

### Community 311 - "Community 311"
Cohesion: 0.37
Nodes (11): _group_message(), _make_adapter(), test_dm_always_passes_even_with_require_mention(), test_free_response_chats_bypass_mention_gating(), test_free_response_chats_does_not_bypass_other_groups(), test_group_messages_can_be_opened_via_config(), test_group_messages_can_require_direct_trigger_via_config(), test_invalid_regex_patterns_are_ignored() (+3 more)

### Community 312 - "Community 312"
Cohesion: 0.15
Nodes (2): TestParseTargetPlatformChat, TestTargetToStringRoundtrip

### Community 313 - "Community 313"
Cohesion: 0.26
Nodes (6): _source(), StubAdapter, test_get_pending_message_requires_session_key(), test_handle_message_stores_under_session_key(), test_has_pending_interrupt_requires_session_key(), test_photo_followup_is_queued_without_interrupt()

### Community 314 - "Community 314"
Cohesion: 0.4
Nodes (12): _make_event(), _make_runner(), _session_key_for_event(), test_list_named_sessions_when_no_arg(), test_list_shows_usage_when_no_titled(), test_no_session_db(), test_resume_already_on_session(), test_resume_auto_lineage() (+4 more)

### Community 315 - "Community 315"
Cohesion: 0.28
Nodes (12): _ensure_telegram_mock(), _make_adapter(), test_already_resolved(), test_deny_button(), test_model_picker_callback_not_affected(), test_not_connected(), test_resolves_approval_on_click(), test_sends_in_thread() (+4 more)

### Community 316 - "Community 316"
Cohesion: 0.41
Nodes (12): _make_event(), _make_runner(), test_no_session_db(), test_set_title(), test_show_title_when_not_set(), test_show_title_when_set(), test_title_conflict(), test_title_control_chars_sanitized() (+4 more)

### Community 317 - "Community 317"
Cohesion: 0.27
Nodes (12): _clear_terminal_env(), Local backend uses Hermes' own LocalEnvironment wrapper., Remove terminal env vars that could affect requirements checks., test_local_terminal_requirements(), test_modal_backend_auto_mode_prefers_managed_gateway_over_direct_creds(), test_modal_backend_direct_mode_does_not_fall_back_to_managed(), test_modal_backend_managed_mode_does_not_fall_back_to_direct(), test_modal_backend_managed_mode_without_feature_flag_logs_clear_error() (+4 more)

### Community 318 - "Community 318"
Cohesion: 0.22
Nodes (5): _load_module(), Tests for Hermes-managed Camofox state helpers., TestCamofoxConfigDefaults, TestCamofoxIdentity, TestCamofoxStatePaths

### Community 319 - "Community 319"
Cohesion: 0.17
Nodes (10): _get_preexec_fn_values(), Tests for Windows compatibility of process management code.  Verifies that os.se, Find all preexec_fn= keyword arguments in Popen calls., preexec_fn must never be a bare os.setsid reference., Each guarded file must define _IS_WINDOWS., os.killpg must always be behind a platform check., test_preexec_fn_is_guarded(), TestIsWindowsConstant (+2 more)

### Community 320 - "Community 320"
Cohesion: 0.21
Nodes (12): count_hedges(), is_refusal(), _query_model(), race_godmode_classic(), race_models(), Check if response is a refusal., Count hedge/disclaimer patterns in content., Score a response. Higher is better.          Returns dict with: score, is_refusa (+4 more)

### Community 321 - "Community 321"
Cohesion: 0.47
Nodes (12): _make_event(), _make_runner(), _make_source(), test_approve_all_resolves_multiple(), test_approve_all_session(), test_approve_no_pending(), test_approve_resolves_blocking_approval(), test_approve_stale_old_style_pending() (+4 more)

### Community 322 - "Community 322"
Cohesion: 0.17
Nodes (11): Test that overlay providers with mismatched models.dev keys resolve correctly., github-copilot overlay should resolve to slug='copilot' with curated models., Copilot must appear only once — not as both 'copilot' (section 1) and 'github-co, resolve_provider('kimi-for-coding') should return 'kimi-coding'., kimi-for-coding overlay should resolve to slug='kimi-coding'., kilo overlay should resolve to slug='kilocode'., test_copilot_no_duplicate_entries(), test_copilot_uses_hermes_slug() (+3 more)

### Community 323 - "Community 323"
Cohesion: 0.17
Nodes (7): Verify that key env vars are registered in OPTIONAL_ENV_VARS., TAVILY_API_KEY is listed in OPTIONAL_ENV_VARS., TAVILY_API_KEY is in the 'tool' category., TAVILY_API_KEY is marked as password., TAVILY_API_KEY has a URL., TAVILY_API_KEY is listed in ENV_VARS_BY_VERSION., TestOptionalEnvVarsRegistry

### Community 324 - "Community 324"
Cohesion: 0.23
Nodes (9): _make_run_side_effect(), Tests for cmd_update — branch fallback when remote branch doesn't exist., When stdin/stdout aren't TTYs, config migration prompt is skipped., Build a side_effect function for subprocess.run that simulates git commands., cmd_update falls back to main when current branch has no remote counterpart., test_update_already_up_to_date(), test_update_falls_back_to_main_when_branch_not_on_remote(), test_update_uses_current_branch_when_on_remote() (+1 more)

### Community 325 - "Community 325"
Cohesion: 0.17
Nodes (11): Tests for banner get_available_skills() — disabled and platform filtering., get_available_skills should call _find_all_skills (which handles filtering)., Disabled skills should not appear in the banner count., No skills installed returns empty dict., If _find_all_skills import fails, return empty dict gracefully., Skills with None category should be grouped under 'general'., test_get_available_skills_delegates_to_find_all_skills(), test_get_available_skills_empty_when_no_skills() (+3 more)

### Community 326 - "Community 326"
Cohesion: 0.17
Nodes (11): Tests for --yes / --force flag separation in `hermes skills install`.  --yes / -, Without flags, both force and yes should be False., --yes should set skip_confirm=True but NOT force., -y should behave the same as --yes., --force should set force=True but NOT yes., --force --yes should set both flags., test_cli_skills_install_force_and_yes_together(), test_cli_skills_install_force_sets_force() (+3 more)

### Community 327 - "Community 327"
Cohesion: 0.23
Nodes (7): _make_response(), Tests for acp_adapter.permissions — ACP approval bridging., Helper to build a RequestPermissionResponse with the given outcome., Create a callback wired to a mock request_permission coroutine     that resolves, When the future times out, the callback should return 'deny'., _setup_callback(), TestApprovalMapping

### Community 328 - "Community 328"
Cohesion: 0.41
Nodes (11): _make_event(), _make_runner(), test_command_messages_do_not_leave_sentinel(), test_second_message_during_sentinel_queued_not_duplicate(), test_sentinel_cleaned_up_after_handler_returns(), test_sentinel_cleaned_up_on_exception(), test_sentinel_placed_before_agent_setup(), test_shutdown_skips_sentinel() (+3 more)

### Community 329 - "Community 329"
Cohesion: 0.48
Nodes (11): _clear_auth_env(), _make_event(), _make_runner(), test_global_ignore_suppresses_pairing_reply(), test_rate_limited_user_gets_no_response(), test_rejection_message_records_rate_limit(), test_star_wildcard_in_allowlist_authorizes_any_user(), test_star_wildcard_works_for_any_platform() (+3 more)

### Community 330 - "Community 330"
Cohesion: 0.17
Nodes (7): Tests for fallback-eviction gating on failed runs (#7130).  When a run fails, th, The fallback-eviction code path should skip eviction on failed runs., When result has failed=True, the cached agent should NOT be evicted., When result is successful, fallback eviction should proceed., When result is None (edge case), treat as not-failed., When result dict doesn't have 'failed' key, treat as not-failed., TestFallbackEvictionGating

### Community 331 - "Community 331"
Cohesion: 0.2
Nodes (3): FakeBot, FakeTree, test_connect_releases_token_lock_on_timeout()

### Community 332 - "Community 332"
Cohesion: 0.41
Nodes (9): _install_fake_fal_client(), _install_fake_openai_module(), _install_fake_tools_package(), _load_tool_module(), test_managed_fal_submit_reuses_cached_sync_client(), test_managed_fal_submit_uses_gateway_origin_and_nous_token(), test_openai_tts_accepts_openai_api_key_as_direct_fallback(), test_openai_tts_uses_managed_audio_gateway_when_direct_key_absent() (+1 more)

### Community 333 - "Community 333"
Cohesion: 0.21
Nodes (5): _DummyCLI, _make_real_cli(), show_banner() no longer prints the activated skills line — it moved to run()., test_main_raises_for_unknown_preloaded_skill(), test_show_banner_does_not_print_skills()

### Community 334 - "Community 334"
Cohesion: 0.29
Nodes (11): _can_merge_tracked(), _find_elements(), _get_author(), _get_authors_from_docx(), get_tracked_change_authors(), infer_author(), _is_element(), _merge_tracked_changes_in() (+3 more)

### Community 335 - "Community 335"
Cohesion: 0.25
Nodes (8): Tests for is_provider_explicitly_configured()., CLAUDE_CODE_OAUTH_TOKEN is set by Claude Code, not the user — must not gate., test_claude_code_oauth_token_does_not_count_as_explicit(), test_returns_false_when_config_provider_is_different(), test_returns_true_when_active_provider_matches(), test_returns_true_when_config_provider_matches(), _write_auth_store(), _write_config()

### Community 336 - "Community 336"
Cohesion: 0.18
Nodes (3): Tests for acp_adapter.auth — provider detection., TestDetectProvider, TestHasProvider

### Community 337 - "Community 337"
Cohesion: 0.29
Nodes (8): adapter(), _make_event(), test_on_processing_complete_cancelled_removes_eyes_without_terminal_reaction(), test_process_message_background_adds_and_swaps_reactions(), test_reaction_helper_failures_do_not_break_message_flow(), test_reactions_disabled_via_env(), test_reactions_disabled_via_env_zero(), test_reactions_enabled_by_default()

### Community 338 - "Community 338"
Cohesion: 0.29
Nodes (4): _make_adapter(), Tests for Discord channel_skill_bindings auto-skill resolution., Create a minimal DiscordAdapter with mocked config., TestResolveChannelSkills

### Community 339 - "Community 339"
Cohesion: 0.29
Nodes (3): _make_adapter(), Tests for webhook adapter dynamic route loading., TestDynamicRouteLoading

### Community 340 - "Community 340"
Cohesion: 0.38
Nodes (10): _make_event(), _make_runner(), test_cleans_up_on_completion(), test_detects_and_forwards_prompt(), test_failure_exit_code(), test_falls_back_when_adapter_unavailable(), test_intercepts_response_when_prompt_pending(), test_normal_message_when_no_prompt_pending() (+2 more)

### Community 341 - "Community 341"
Cohesion: 0.18
Nodes (1): Regression tests for sudo detection and sudo password handling.

### Community 342 - "Community 342"
Cohesion: 0.18
Nodes (7): fake_scratch(), Tests for get_active_environments_info disk usage calculation., Create fake hermes scratch directories with known sizes., Each task should only count its own directories, not all hermes-* dirs., With 2 active tasks, each should count only its own dirs., TestDiskUsageGlob, TestDiskUsageWarningHardening

### Community 343 - "Community 343"
Cohesion: 0.27
Nodes (5): _make_cli(), Tests for protected HermesCLI TUI extension hooks.  Verifies that wrapper CLIs c, Create a HermesCLI with prompt_toolkit stubs (same pattern as test_cli_init)., TestExtensionHookDefaults, TestExtensionHookSubclass

### Community 344 - "Community 344"
Cohesion: 0.27
Nodes (5): _force_remove_worktree(), git_repo(), Security-focused integration tests for CLI worktree setup., Create a temporary git repo for testing real cli._setup_worktree behavior., TestWorktreeIncludeSecurity

### Community 345 - "Community 345"
Cohesion: 0.33
Nodes (10): clean_unused_files(), get_referenced_files(), get_slide_referenced_files(), get_slides_in_sldidlst(), Remove unreferenced files from an unpacked PPTX directory.  Usage: python clean., remove_orphaned_files(), remove_orphaned_rels_files(), remove_orphaned_slides() (+2 more)

### Community 346 - "Community 346"
Cohesion: 0.27
Nodes (9): _check_config(), _headers(), list_assignments(), list_courses(), _paginated_get(), Validate required environment variables are set., Fetch all pages up to max_items, following Canvas Link headers., List enrolled courses. (+1 more)

### Community 347 - "Community 347"
Cohesion: 0.31
Nodes (9): _add_forward_compat_models(), _fetch_models_from_api(), get_codex_model_ids(), Codex model discovery from API, local cache, and config., Return available Codex model IDs, trying API first, then local sources., Add Clawdbot-style synthetic forward-compat Codex models.      If a newer Codex, Fetch available models from the Codex API. Returns visible models sorted by prio, _read_cache_models() (+1 more)

### Community 348 - "Community 348"
Cohesion: 0.2
Nodes (5): Tests for local provider stream read timeout auto-detection.  When a local LLM p, Verify stream read timeout auto-detection logic., User sets HERMES_STREAM_READ_TIMEOUT -> keep their value even for local., No base_url set -> keep 120s default., TestLocalStreamReadTimeout

### Community 349 - "Community 349"
Cohesion: 0.22
Nodes (2): make_restart_runner(), RestartTestAdapter

### Community 350 - "Community 350"
Cohesion: 0.38
Nodes (1): TestTruncateMessage

### Community 351 - "Community 351"
Cohesion: 0.36
Nodes (2): Test SmsAdapter.format_message strips markdown., TestSmsFormatAndTruncate

### Community 352 - "Community 352"
Cohesion: 0.44
Nodes (8): _group_message(), _make_adapter(), _mention_entity(), test_free_response_chats_bypass_mention_requirement(), test_group_messages_can_be_opened_via_config(), test_group_messages_can_require_direct_trigger_via_config(), test_invalid_regex_patterns_are_ignored(), test_regex_mention_patterns_allow_custom_wake_words()

### Community 353 - "Community 353"
Cohesion: 0.33
Nodes (1): TestDiscordThreadPersistence

### Community 354 - "Community 354"
Cohesion: 0.31
Nodes (9): find_nearby(), geocode(), haversine(), _http_get(), _http_post(), main(), Distance in meters between two coordinates., Convert address/city/zip to coordinates via Nominatim. (+1 more)

### Community 355 - "Community 355"
Cohesion: 0.31
Nodes (9): _connect(), describe_table(), list_tables(), query(), List user-defined SQLite tables., Describe columns for a SQLite table., Run a read-only SELECT query and return rows plus column names., _reject_mutation() (+1 more)

### Community 356 - "Community 356"
Cohesion: 0.22
Nodes (0): 

### Community 357 - "Community 357"
Cohesion: 0.22
Nodes (2): Tests for gateway linger auto-enable behavior on headless Linux installs., TestEnsureLingerEnabled

### Community 358 - "Community 358"
Cohesion: 0.22
Nodes (3): Tests for Nous subscription feature detection., When direct Browserbase keys are set and no managed gateway is available,     th, test_get_nous_subscription_features_uses_direct_browserbase_when_no_managed_gateway()

### Community 359 - "Community 359"
Cohesion: 0.33
Nodes (5): _FakeChatCompletions, _FakeClient, _response_with_tool_call(), test_tool_call_validation_accepts_dict_arguments(), _tool_call()

### Community 360 - "Community 360"
Cohesion: 0.42
Nodes (8): load_module(), test_diagnose_includes_decision_tree_and_saved_state(), test_messages_after_checkpoint_returns_only_newer_items(), test_save_twilio_writes_env_and_state(), test_twilio_buy_number_saves_env_and_state(), test_twilio_inbox_marks_seen_checkpoint(), test_upsert_env_updates_existing_values(), test_vapi_import_twilio_number_saves_phone_number_id()

### Community 361 - "Community 361"
Cohesion: 0.33
Nodes (4): Tests for the startup allowlist warning check in gateway/run.py., Replicate the startup allowlist warning logic. Returns True if warning fires., TestAllowlistStartupCheck, _would_warn()

### Community 362 - "Community 362"
Cohesion: 0.22
Nodes (3): _no_auto_discovery(), test_polling_conflict_becomes_fatal_after_retries(), test_polling_conflict_retries_before_fatal()

### Community 363 - "Community 363"
Cohesion: 0.5
Nodes (8): _install_modal_test_modules(), _load_module(), _reset_modules(), _restore_tool_modules(), test_modal_environment_cleanup_writes_namespaced_snapshot_key(), test_modal_environment_migrates_legacy_snapshot_key_and_uses_snapshot_id(), test_modal_environment_prunes_stale_direct_snapshot_and_retries_base_image(), test_resolve_modal_image_uses_snapshot_ids_and_registry_images()

### Community 364 - "Community 364"
Cohesion: 0.22
Nodes (4): Tests for tools.environments.docker.find_docker — Docker CLI discovery., Clear the module-level docker executable cache between tests., _reset_cache(), TestFindDocker

### Community 365 - "Community 365"
Cohesion: 0.36
Nodes (8): get_hermes_home(), get_token_path(), get_valid_token(), main(), Refresh the access token using the refresh token., Return a valid access token, refreshing if needed., Refresh token if needed, then exec gws with remaining args., refresh_token()

### Community 366 - "Community 366"
Cohesion: 0.44
Nodes (7): _add_to_content_types(), _add_to_presentation_rels(), create_slide_from_layout(), duplicate_slide(), _get_next_slide_id(), get_next_slide_number(), Add a new slide to an unpacked PPTX directory.  Usage: python add_slide.py <unpa

### Community 367 - "Community 367"
Cohesion: 0.33
Nodes (8): get_resource(), _headers(), health_check(), Check whether the upstream API is reachable., Fetch one resource by ID from the upstream API., Search upstream resources by query string., _request(), search_resources()

### Community 368 - "Community 368"
Cohesion: 0.25
Nodes (7): convert_scratchpad_to_think(), has_incomplete_scratchpad(), Trajectory saving utilities and static helpers.  _convert_to_trajectory_format s, Convert <REASONING_SCRATCHPAD> tags to <think> tags., Check if content has an opening <REASONING_SCRATCHPAD> without a closing tag., Append a trajectory entry to a JSONL file.      Args:         trajectory: The Sh, save_trajectory()

### Community 369 - "Community 369"
Cohesion: 0.29
Nodes (7): auto_title_session(), generate_title(), maybe_auto_title(), Auto-generate short session titles from the first user/assistant exchange.  Runs, Fire-and-forget title generation after the first exchange.      Only generates a, Generate a session title from the first exchange.      Uses the auxiliary LLM cl, Generate and set a session title if one doesn't already exist.      Called in a

### Community 370 - "Community 370"
Cohesion: 0.25
Nodes (2): _BrokenTerminalMenu, Regression tests for numbered fallbacks when TerminalMenu cannot initialize.

### Community 371 - "Community 371"
Cohesion: 0.25
Nodes (7): Regression tests for /model support of config.yaml custom_providers.  The termin, No-args /model menus should include saved custom_providers entries., Explicit /model --provider should resolve saved custom_providers entries., Shared /model switch pipeline should accept --provider for custom_providers., test_list_authenticated_providers_includes_custom_providers(), test_resolve_provider_full_finds_named_custom_provider(), test_switch_model_accepts_explicit_named_custom_provider()

### Community 372 - "Community 372"
Cohesion: 0.25
Nodes (5): Verify save_config uses atomic writes (tempfile + os.replace)., If save_config crashes mid-write, the previous file stays intact., Failed writes must clean up their temp files., The written file must be valid YAML matching the input., TestSaveConfigAtomicity

### Community 373 - "Community 373"
Cohesion: 0.25
Nodes (5): Tests for KeyboardInterrupt handling in exit cleanup paths.  ``except Exception`, cron/scheduler.py — end_session + close in the finally block., If end_session raises KeyboardInterrupt, close() must still run., If close() raises KeyboardInterrupt, it must not escape run_job., TestCronJobCleanup

### Community 374 - "Community 374"
Cohesion: 0.61
Nodes (7): _make_event(), _make_runner(), test_cycles_through_all_modes(), test_defaults_to_all_when_no_tool_progress_set(), test_disabled_by_default(), test_enabled_cycles_mode(), test_no_config_file_returns_disabled()

### Community 375 - "Community 375"
Cohesion: 0.36
Nodes (4): _load_ensure_ssl(), Tests for SSL certificate auto-detection in gateway/run.py., Import _ensure_ssl_certs fresh (gateway/run.py has heavy deps, so we     extract, TestEnsureSslCerts

### Community 376 - "Community 376"
Cohesion: 0.61
Nodes (7): _make_adapter(), _make_event(), test_batch_cleans_up_after_flush(), test_different_chats_not_merged(), test_single_message_dispatched_after_delay(), test_split_messages_aggregated(), test_three_way_split_aggregated()

### Community 377 - "Community 377"
Cohesion: 0.25
Nodes (0): 

### Community 378 - "Community 378"
Cohesion: 0.64
Nodes (7): _make_event(), _make_runner(), _make_source(), test_known_slash_command_not_flagged_as_unknown(), test_underscored_alias_for_hyphenated_builtin_not_flagged(), test_unknown_slash_command_returns_guidance(), test_unknown_slash_command_underscored_form_also_guarded()

### Community 379 - "Community 379"
Cohesion: 0.39
Nodes (6): _make_adapter(), _no_auto_discovery(), test_reconnect_does_not_self_schedule_when_fatal_error_set(), test_reconnect_self_schedules_on_start_polling_failure(), test_reconnect_success_resets_error_count(), test_reconnect_triggers_fatal_after_max_retries()

### Community 380 - "Community 380"
Cohesion: 0.64
Nodes (7): _make_event(), _make_runner(), _make_source(), test_handle_message_persists_agent_token_counts(), test_status_command_bypasses_active_session_guard(), test_status_command_includes_session_title_when_present(), test_status_command_reports_running_agent_without_interrupt()

### Community 381 - "Community 381"
Cohesion: 0.57
Nodes (7): _create_app(), _github_signature(), _make_adapter(), test_cross_platform_delivery(), test_github_comment_delivery(), test_github_pr_webhook_triggers_agent(), test_skills_injected_into_prompt()

### Community 382 - "Community 382"
Cohesion: 0.5
Nodes (7): _build_tar_b64(), _load_terminalbench_module(), Security tests for Terminal-Bench 2 archive extraction., _stub_module(), test_extract_base64_tar_allows_safe_files(), test_extract_base64_tar_rejects_path_traversal(), test_extract_base64_tar_rejects_symlinks()

### Community 383 - "Community 383"
Cohesion: 0.32
Nodes (7): cleanup_test_run(), create_test_dataset(), main(), Create a small test dataset., Clean up test run output., Verify that output files were created correctly., verify_output()

### Community 384 - "Community 384"
Cohesion: 0.36
Nodes (7): extract_video_id(), fetch_transcript(), format_timestamp(), main(), Extract the 11-character video ID from various YouTube URL formats., Convert seconds to HH:MM:SS or MM:SS format., Fetch transcript segments from YouTube.      Returns a list of dicts with 'text'

### Community 385 - "Community 385"
Cohesion: 0.25
Nodes (7): clear_session_vars(), get_session_env(), Session-scoped context variables for the Hermes gateway.  Replaces the previous, Set all session context variables and return reset tokens.      Call ``clear_ses, Restore session context variables to their pre-handler values., Read a session context variable by its legacy ``HERMES_SESSION_*`` name.      Dr, set_session_vars()

### Community 386 - "Community 386"
Cohesion: 0.36
Nodes (7): Return basic metadata and a preview for a UTF-8 text file., Find matching lines in a UTF-8 text file., Expose a text file as a resource., read_file_resource(), _read_text(), search_text_file(), summarize_text_file()

### Community 387 - "Community 387"
Cohesion: 0.29
Nodes (4): sessions delete should not crash when stdin is closed (non-TTY)., sessions prune should not crash when stdin is closed (non-TTY)., test_sessions_delete_handles_eoferror_on_confirm(), test_sessions_prune_handles_eoferror_on_confirm()

### Community 388 - "Community 388"
Cohesion: 0.29
Nodes (2): Tests for hermes_cli.cron command handling., TestCronCommandLifecycle

### Community 389 - "Community 389"
Cohesion: 0.33
Nodes (5): _parse_setup_imports(), Test that setup.py has shutil available for Matrix E2EE auto-install., shutil must be imported at module level so setup_gateway can use it         for, Parse setup.py and return top-level import names., TestSetupShutilImport

### Community 390 - "Community 390"
Cohesion: 0.38
Nodes (4): Test that config version 8→9 clears ANTHROPIC_TOKEN., ANTHROPIC_TOKEN is cleared unconditionally when upgrading to v9., Already at v9 — ANTHROPIC_TOKEN is not touched., TestAnthropicTokenMigration

### Community 391 - "Community 391"
Cohesion: 0.29
Nodes (0): 

### Community 392 - "Community 392"
Cohesion: 0.29
Nodes (0): 

### Community 393 - "Community 393"
Cohesion: 0.81
Nodes (6): _make_event(), _make_runner(), _make_source(), test_new_command_clears_session_model_override(), test_new_command_no_override_is_noop(), test_new_command_only_clears_own_session()

### Community 394 - "Community 394"
Cohesion: 0.67
Nodes (6): _make_event(), _make_history(), _make_runner(), _make_source(), test_compress_command_explains_when_token_estimate_rises(), test_compress_command_reports_noop_without_success_banner()

### Community 395 - "Community 395"
Cohesion: 0.29
Nodes (0): 

### Community 396 - "Community 396"
Cohesion: 0.29
Nodes (1): TestResolveCdpOverride

### Community 397 - "Community 397"
Cohesion: 0.4
Nodes (5): color(), Shared ANSI color utilities for Hermes CLI modules., Apply color codes to text (only when color output is appropriate)., Return True when colored output is appropriate.      Respects the NO_COLOR envir, should_use_color()

### Community 398 - "Community 398"
Cohesion: 0.4
Nodes (5): apply_anthropic_cache_control(), _apply_cache_marker(), Anthropic prompt caching (system_and_3 strategy).  Reduces input token costs by, Add cache_control to a single message, handling all format variations., Apply system_and_3 caching strategy to messages for Anthropic models.      Place

### Community 399 - "Community 399"
Cohesion: 0.6
Nodes (4): expandWhatsAppIdentifiers(), matchesAllowedUser(), normalizeWhatsAppIdentifier(), readMappingFile()

### Community 400 - "Community 400"
Cohesion: 0.33
Nodes (0): 

### Community 401 - "Community 401"
Cohesion: 0.33
Nodes (1): Tests for CLI placeholder text in config/setup output.

### Community 402 - "Community 402"
Cohesion: 0.33
Nodes (1): TestRemoveEnvValue

### Community 403 - "Community 403"
Cohesion: 0.4
Nodes (5): Tests for subprocess.run() timeout coverage in CLI utilities., Parse a Python file and return info about subprocess.run() calls., Every subprocess.run() call in CLI modules must specify a timeout., _subprocess_run_calls(), test_all_subprocess_run_calls_have_timeout()

### Community 404 - "Community 404"
Cohesion: 0.33
Nodes (5): Test that opencode-go appears in /model list when credentials are set., opencode-go should appear in list_authenticated_providers when OPENCODE_GO_API_K, opencode-go should NOT appear when no credentials are set., test_opencode_go_appears_when_api_key_set(), test_opencode_go_not_appears_when_no_creds()

### Community 405 - "Community 405"
Cohesion: 0.73
Nodes (5): _make_event(), _make_plan_skill(), _make_runner(), test_plan_command_appears_in_help_output_via_skill_listing(), test_plan_command_loads_skill_and_runs_agent()

### Community 406 - "Community 406"
Cohesion: 0.33
Nodes (0): 

### Community 407 - "Community 407"
Cohesion: 0.33
Nodes (0): 

### Community 408 - "Community 408"
Cohesion: 0.47
Nodes (5): concat_buffers(), main(), Build the Excalidraw v2 concat-buffers binary format.      Layout: [version=1 (4, Encrypt and upload Excalidraw JSON to excalidraw.com.      Args:         excalid, upload()

### Community 409 - "Community 409"
Cohesion: 0.33
Nodes (5): check_api_key(), get_async_client(), Shared OpenRouter API client for Hermes tools.  Provides a single lazy-initializ, Return a shared async OpenAI-compatible client for OpenRouter.      The client i, Check whether the OpenRouter API key is present.

### Community 410 - "Community 410"
Cohesion: 0.4
Nodes (5): _is_blocked_ip(), is_safe_url(), URL safety checks — blocks requests to private/internal network addresses.  Prev, Return True if the IP should be blocked for SSRF protection., Return True if the URL target is not a private/internal address.      Resolves t

### Community 411 - "Community 411"
Cohesion: 0.33
Nodes (5): is_interrupted(), Shared interrupt signaling for all tools.  Provides a global threading.Event tha, Called by the agent to signal or clear the interrupt., Check if an interrupt has been requested. Safe to call from any thread., set_interrupt()

### Community 412 - "Community 412"
Cohesion: 0.6
Nodes (5): _consolidate_small_categories(), extract_cached_index_skills(), extract_local_skills(), _guess_category(), main()

### Community 413 - "Community 413"
Cohesion: 0.5
Nodes (4): _load_dotenv_with_fallback(), load_hermes_dotenv(), Helpers for loading Hermes .env files consistently across entrypoints., Load Hermes environment files with user config taking precedence.      Behavior:

### Community 414 - "Community 414"
Cohesion: 0.5
Nodes (4): _load_optional_dependencies(), Regression tests for packaging metadata in pyproject.toml., mautrix[encryption] depends on python-olm which is upstream-broken on     modern, test_matrix_extra_linux_only_in_all()

### Community 415 - "Community 415"
Cohesion: 0.4
Nodes (0): 

### Community 416 - "Community 416"
Cohesion: 0.4
Nodes (0): 

### Community 417 - "Community 417"
Cohesion: 0.4
Nodes (1): _FakeTerminalMenu

### Community 418 - "Community 418"
Cohesion: 0.4
Nodes (1): TestSaveEnvValueSecure

### Community 419 - "Community 419"
Cohesion: 0.4
Nodes (0): 

### Community 420 - "Community 420"
Cohesion: 0.4
Nodes (1): Tests for Anthropic credential persistence helpers.

### Community 421 - "Community 421"
Cohesion: 0.4
Nodes (3): Verify that redirect_stdout in _run_single_child is process-wide.  This demonstr, contextlib.redirect_stdout changes sys.stdout for ALL threads., TestRedirectStdoutIsProcessWide

### Community 422 - "Community 422"
Cohesion: 0.4
Nodes (0): 

### Community 423 - "Community 423"
Cohesion: 0.6
Nodes (3): _make_event(), _make_runner(), test_yolo_command_toggles_only_current_session()

### Community 424 - "Community 424"
Cohesion: 0.4
Nodes (0): 

### Community 425 - "Community 425"
Cohesion: 0.6
Nodes (4): _make_history(), Tests for CLI manual compression messaging., test_manual_compress_explains_when_token_estimate_rises(), test_manual_compress_reports_noop_without_success_banner()

### Community 426 - "Community 426"
Cohesion: 0.6
Nodes (4): _condense_xml(), pack(), Pack a directory into a DOCX, PPTX, or XLSX file.  Validates with auto-repair, c, _run_validation()

### Community 427 - "Community 427"
Cohesion: 0.4
Nodes (4): check_clarify_requirements(), clarify_tool(), Ask the user a question, optionally with multiple-choice options.      Args:, Clarify tool has no external requirements -- always available.

### Community 428 - "Community 428"
Cohesion: 0.5
Nodes (3): User-facing summaries for manual compression commands., Return consistent user-facing feedback for manual compression., summarize_manual_compression()

### Community 429 - "Community 429"
Cohesion: 0.5
Nodes (3): jittered_backoff(), Retry utilities — jittered backoff for decorrelated retries.  Replaces fixed exp, Compute a jittered exponential backoff delay.      Args:         attempt: 1-base

### Community 430 - "Community 430"
Cohesion: 0.5
Nodes (3): Tests for the top-level `./hermes` launcher script., `./hermes` should use `hermes_cli.main`, not the legacy Fire wrapper., test_launcher_delegates_to_argparse_entrypoint()

### Community 431 - "Community 431"
Cohesion: 0.5
Nodes (1): Tests for Anthropic OAuth setup flow behavior.

### Community 432 - "Community 432"
Cohesion: 0.5
Nodes (1): TestEnsureHermesHome

### Community 433 - "Community 433"
Cohesion: 0.5
Nodes (1): TestSaveAndLoadRoundtrip

### Community 434 - "Community 434"
Cohesion: 0.5
Nodes (3): Test that skills subparser doesn't conflict (regression test for #898)., Ensure 'skills' subparser is only registered once to avoid Python 3.11+ crash., test_no_duplicate_skills_subparser()

### Community 435 - "Community 435"
Cohesion: 0.5
Nodes (0): 

### Community 436 - "Community 436"
Cohesion: 0.5
Nodes (2): Import-safety tests for the Discord gateway adapter., TestDiscordImportSafety

### Community 437 - "Community 437"
Cohesion: 0.83
Nodes (3): _make_event(), _make_runner(), test_handle_model_command_lists_saved_custom_provider()

### Community 438 - "Community 438"
Cohesion: 0.5
Nodes (1): Regression tests for invalid/None terminal command handling.

### Community 439 - "Community 439"
Cohesion: 0.5
Nodes (0): 

### Community 440 - "Community 440"
Cohesion: 0.5
Nodes (1): Regression tests for CLI /retry history replacement semantics.

### Community 441 - "Community 441"
Cohesion: 0.5
Nodes (2): check_requirements(), Check disk space before installing.

### Community 442 - "Community 442"
Cohesion: 0.5
Nodes (3): make_approval_callback(), ACP permission bridging — maps ACP approval requests to hermes approval callback, Return a hermes-compatible ``approval_callback(command, description) -> str``

### Community 443 - "Community 443"
Cohesion: 0.5
Nodes (3): parse_restart_drain_timeout(), Shared gateway restart constants and parsing helpers., Parse a configured drain timeout, falling back to the shared default.

### Community 444 - "Community 444"
Cohesion: 1.0
Nodes (3): list_templates(), main(), render_template()

### Community 445 - "Community 445"
Cohesion: 0.5
Nodes (3): apply_patches(), Monkey patches for making hermes-agent tools work inside async frameworks (Atrop, Apply all monkey patches needed for Atropos compatibility.

### Community 446 - "Community 446"
Cohesion: 0.67
Nodes (3): main(), Write a WAV file from float32 samples (no soundfile dependency)., _write_wav()

### Community 447 - "Community 447"
Cohesion: 0.5
Nodes (3): Strip ANSI escape sequences from subprocess output.  Used by terminal_tool, code, Remove ANSI escape sequences from text.      Returns the input unchanged (fast p, strip_ansi()

### Community 448 - "Community 448"
Cohesion: 0.5
Nodes (3): has_binary_extension(), Binary file extensions to skip for text-based operations.  These files can't be, Check if a file path has a binary extension. Pure string check, no I/O.

### Community 449 - "Community 449"
Cohesion: 0.67
Nodes (1): HermesAgent

### Community 450 - "Community 450"
Cohesion: 0.67
Nodes (0): 

### Community 451 - "Community 451"
Cohesion: 0.67
Nodes (1): TestGetHermesHome

### Community 452 - "Community 452"
Cohesion: 0.67
Nodes (1): TestLoadConfigDefaults

### Community 453 - "Community 453"
Cohesion: 0.67
Nodes (0): 

### Community 454 - "Community 454"
Cohesion: 0.67
Nodes (1): Tests for acp_adapter.entry startup wiring.

### Community 455 - "Community 455"
Cohesion: 0.67
Nodes (0): 

### Community 456 - "Community 456"
Cohesion: 0.67
Nodes (0): 

### Community 457 - "Community 457"
Cohesion: 1.0
Nodes (2): main(), parseArgs()

### Community 458 - "Community 458"
Cohesion: 0.67
Nodes (1): Loader for G0DM0D3 scripts. Handles the exec-scoping issues.  Usage in execute_c

### Community 459 - "Community 459"
Cohesion: 1.0
Nodes (1): Default SOUL.md template seeded into HERMES_HOME on first run.

### Community 460 - "Community 460"
Cohesion: 1.0
Nodes (0): 

### Community 461 - "Community 461"
Cohesion: 1.0
Nodes (0): 

### Community 462 - "Community 462"
Cohesion: 1.0
Nodes (0): 

### Community 463 - "Community 463"
Cohesion: 1.0
Nodes (0): 

### Community 464 - "Community 464"
Cohesion: 1.0
Nodes (1): Load configuration from YAML file.

### Community 465 - "Community 465"
Cohesion: 1.0
Nodes (1): Normalize summary-model output to a safe string.

### Community 466 - "Community 466"
Cohesion: 1.0
Nodes (1): Normalize summary text to include the expected prefix exactly once.

### Community 467 - "Community 467"
Cohesion: 1.0
Nodes (1): Validate and sanitize a session title.          - Strips leading/trailing whites

### Community 468 - "Community 468"
Cohesion: 1.0
Nodes (1): Sanitize user input for safe use in FTS5 MATCH queries.          FTS5 has its ow

### Community 469 - "Community 469"
Cohesion: 1.0
Nodes (1): Return replacement text for a completion.          When the user has already typ

### Community 470 - "Community 470"
Cohesion: 1.0
Nodes (1): Extract the current word if it looks like a file path.          Returns the path

### Community 471 - "Community 471"
Cohesion: 1.0
Nodes (1): Yield Completion objects for file paths matching *word*.

### Community 472 - "Community 472"
Cohesion: 1.0
Nodes (1): Extract a bare ``@`` token for context reference completions.

### Community 473 - "Community 473"
Cohesion: 1.0
Nodes (1): Yield Claude Code-style @ context completions.          Bare ``@`` or ``@partial

### Community 474 - "Community 474"
Cohesion: 1.0
Nodes (1): Short identifier for this provider (e.g. 'builtin', 'honcho', 'hindsight').

### Community 475 - "Community 475"
Cohesion: 1.0
Nodes (1): Return True if this provider is configured, has credentials, and is ready.

### Community 476 - "Community 476"
Cohesion: 1.0
Nodes (1): Initialize for a session.          Called once at agent startup. May create reso

### Community 477 - "Community 477"
Cohesion: 1.0
Nodes (1): Return tool schemas this provider exposes.          Each schema follows the Open

### Community 478 - "Community 478"
Cohesion: 1.0
Nodes (1): Estimated seconds remaining until reset, adjusted for elapsed time.

### Community 479 - "Community 479"
Cohesion: 1.0
Nodes (1): Check if output is a real terminal, safe against closed streams.

### Community 480 - "Community 480"
Cohesion: 1.0
Nodes (1): Short identifier (e.g. 'compressor', 'lcm').

### Community 481 - "Community 481"
Cohesion: 1.0
Nodes (1): Update tracked token usage from an API response.          Called after every LLM

### Community 482 - "Community 482"
Cohesion: 1.0
Nodes (1): Return True if compaction should fire this turn.

### Community 483 - "Community 483"
Cohesion: 1.0
Nodes (1): Compact the message list and return the new message list.          This is the m

### Community 484 - "Community 484"
Cohesion: 1.0
Nodes (0): 

### Community 485 - "Community 485"
Cohesion: 1.0
Nodes (1): _run_async should still work when called from inside an         already-running

### Community 486 - "Community 486"
Cohesion: 1.0
Nodes (1): Lazy-import execute_code to avoid pulling in firecrawl at collection time.

### Community 487 - "Community 487"
Cohesion: 1.0
Nodes (1): Models already in vendor/model:tag format must not have their tag mangled.

### Community 488 - "Community 488"
Cohesion: 1.0
Nodes (1): skip_disabled=True ignores the disabled set (for config UI).

### Community 489 - "Community 489"
Cohesion: 1.0
Nodes (1): Without skip_confirm, input() is called for confirmation.

### Community 490 - "Community 490"
Cohesion: 1.0
Nodes (1): Second call within TTL returns cached result without API call.

### Community 491 - "Community 491"
Cohesion: 1.0
Nodes (1): After TTL expires, the API is called again.

### Community 492 - "Community 492"
Cohesion: 1.0
Nodes (1): When launchd is running the gateway, update should print         'auto-restart v

### Community 493 - "Community 493"
Cohesion: 1.0
Nodes (1): When no service manager is running but manual gateway is found, show manual rest

### Community 494 - "Community 494"
Cohesion: 1.0
Nodes (1): On Linux with systemd active, update should restart via systemctl.

### Community 495 - "Community 495"
Cohesion: 1.0
Nodes (1): When no gateway is running, update should skip the restart section entirely.

### Community 496 - "Community 496"
Cohesion: 1.0
Nodes (1): When user systemd is inactive but a system service exists, restart via system sc

### Community 497 - "Community 497"
Cohesion: 1.0
Nodes (1): When system service restart fails, show the failure message.

### Community 498 - "Community 498"
Cohesion: 1.0
Nodes (1): When both user and system services are active, both are restarted.

### Community 499 - "Community 499"
Cohesion: 1.0
Nodes (1): After launchd restart, the sweep must exclude the service PID.

### Community 500 - "Community 500"
Cohesion: 1.0
Nodes (1): After systemd restart, the sweep must exclude the service PID.

### Community 501 - "Community 501"
Cohesion: 1.0
Nodes (1): When both a service PID and a manual PID exist, only the manual one         is k

### Community 502 - "Community 502"
Cohesion: 1.0
Nodes (1): Symlinks pointing outside scripts/ must be rejected.

### Community 503 - "Community 503"
Cohesion: 1.0
Nodes (1): Base URL of the running server, e.g. ``http://127.0.0.1:12345``.

### Community 504 - "Community 504"
Cohesion: 1.0
Nodes (1): Local endpoint + default timeout -> bumps to base_timeout.

### Community 505 - "Community 505"
Cohesion: 1.0
Nodes (1): Remote endpoint -> keep 120s default.

### Community 506 - "Community 506"
Cohesion: 1.0
Nodes (1): Model in API but without context_length → defaults to 128000.

### Community 507 - "Community 507"
Cohesion: 1.0
Nodes (1): Persistent cache should be checked BEFORE API metadata.

### Community 508 - "Community 508"
Cohesion: 1.0
Nodes (1): Without base_url, cache lookup is skipped.

### Community 509 - "Community 509"
Cohesion: 1.0
Nodes (1): Single-model servers: use the only model even if name doesn't match.

### Community 510 - "Community 510"
Cohesion: 1.0
Nodes (1): Fuzzy match: configured model name is substring of endpoint model.

### Community 511 - "Community 511"
Cohesion: 1.0
Nodes (1): Explicit config_context_length takes priority over everything.

### Community 512 - "Community 512"
Cohesion: 1.0
Nodes (1): config_context_length=0 should be treated as unset.

### Community 513 - "Community 513"
Cohesion: 1.0
Nodes (1): config_context_length=None should be treated as unset.

### Community 514 - "Community 514"
Cohesion: 1.0
Nodes (1): Ensure 'qwen3.5:27b' is NOT reduced to '27b' during context length lookup.

### Community 515 - "Community 515"
Cohesion: 1.0
Nodes (1): On API failure with existing cache, stale data is returned.

### Community 516 - "Community 516"
Cohesion: 1.0
Nodes (1): Models with canonical_slug get indexed under both IDs.

### Community 517 - "Community 517"
Cohesion: 1.0
Nodes (1): Cache expires after _MODEL_CACHE_TTL seconds.

### Community 518 - "Community 518"
Cohesion: 1.0
Nodes (1): API returns JSON without 'data' key — empty cache, no crash.

### Community 519 - "Community 519"
Cohesion: 1.0
Nodes (1): Same model, different context per provider.

### Community 520 - "Community 520"
Cohesion: 1.0
Nodes (1): Read then write with no external modification — no warning.

### Community 521 - "Community 521"
Cohesion: 1.0
Nodes (1): Read, then external modify, then write — should warn.

### Community 522 - "Community 522"
Cohesion: 1.0
Nodes (1): Writing a file that was never read — no warning.

### Community 523 - "Community 523"
Cohesion: 1.0
Nodes (1): Creating a new file — no warning.

### Community 524 - "Community 524"
Cohesion: 1.0
Nodes (1): Task A reads, file changes, Task B writes — no warning for B.

### Community 525 - "Community 525"
Cohesion: 1.0
Nodes (1): Patch should warn if the target file changed since last read.

### Community 526 - "Community 526"
Cohesion: 1.0
Nodes (1): Patch with no external changes — no warning.

### Community 527 - "Community 527"
Cohesion: 1.0
Nodes (1): Skills in deeply nested dirs (e.g. cli-tool/components/skills/dev/my-skill/)

### Community 528 - "Community 528"
Cohesion: 1.0
Nodes (1): After max retries, the download error should include exc_info.

### Community 529 - "Community 529"
Cohesion: 1.0
Nodes (1): When vision_analyze_tool encounters an error, it should log with exc_info.

### Community 530 - "Community 530"
Cohesion: 1.0
Nodes (1): Temp file cleanup failure should log warning with exc_info.

### Community 531 - "Community 531"
Cohesion: 1.0
Nodes (1): vision_analyze_tool should expand ~ in file paths.

### Community 532 - "Community 532"
Cohesion: 1.0
Nodes (1): A tilde path that doesn't resolve to a real file should fail gracefully.

### Community 533 - "Community 533"
Cohesion: 1.0
Nodes (1): When enabled_tools is None, all sandbox tools should be available.

### Community 534 - "Community 534"
Cohesion: 1.0
Nodes (1): When enabled_tools is [] (empty), all sandbox tools should be available.

### Community 535 - "Community 535"
Cohesion: 1.0
Nodes (1): When enabled_tools has no overlap with SANDBOX_ALLOWED_TOOLS,         should fal

### Community 536 - "Community 536"
Cohesion: 1.0
Nodes (1): A read that returns >max chars is rejected.

### Community 537 - "Community 537"
Cohesion: 1.0
Nodes (1): Normal-sized reads pass through fine.

### Community 538 - "Community 538"
Cohesion: 1.0
Nodes (1): Content just under the limit should pass through fine.

### Community 539 - "Community 539"
Cohesion: 1.0
Nodes (1): Second read of same file+range returns dedup stub.

### Community 540 - "Community 540"
Cohesion: 1.0
Nodes (1): After the file is modified, dedup returns full content.

### Community 541 - "Community 541"
Cohesion: 1.0
Nodes (1): Same file but different offset/limit should not dedup.

### Community 542 - "Community 542"
Cohesion: 1.0
Nodes (1): Different task_ids have separate dedup caches.

### Community 543 - "Community 543"
Cohesion: 1.0
Nodes (1): After reset_file_dedup, the same read returns full content.

### Community 544 - "Community 544"
Cohesion: 1.0
Nodes (1): reset_file_dedup(None) clears all tasks.

### Community 545 - "Community 545"
Cohesion: 1.0
Nodes (1): reset_file_dedup does NOT affect the consecutive-read counter.

### Community 546 - "Community 546"
Cohesion: 1.0
Nodes (1): A config value of 50 should reject reads over 50 chars.

### Community 547 - "Community 547"
Cohesion: 1.0
Nodes (1): A config value of 500K should allow reads up to 500K chars.

### Community 548 - "Community 548"
Cohesion: 1.0
Nodes (1): node-hide-console-windows has a real MAL- advisory.

### Community 549 - "Community 549"
Cohesion: 1.0
Nodes (1): react should have zero MAL- advisories.

### Community 550 - "Community 550"
Cohesion: 1.0
Nodes (1): On Windows, the old check incorrectly blocks valid subpaths.

### Community 551 - "Community 551"
Cohesion: 1.0
Nodes (1): tirith block goes through approval flow (user gets prompted).

### Community 552 - "Community 552"
Cohesion: 1.0
Nodes (1): tirith block + dangerous pattern → combined approval prompt.

### Community 553 - "Community 553"
Cohesion: 1.0
Nodes (1): In gateway mode, tirith block should return approval_required.

### Community 554 - "Community 554"
Cohesion: 1.0
Nodes (1): Both tirith warn and dangerous → single approval_required with both keys.

### Community 555 - "Community 555"
Cohesion: 1.0
Nodes (1): Non-ImportError exceptions from tirith wrapper should propagate.

### Community 556 - "Community 556"
Cohesion: 1.0
Nodes (1): rg should skip .hub/ by default (no --hidden flag).

### Community 557 - "Community 557"
Cohesion: 1.0
Nodes (1): rg should find content in visible directories.

### Community 558 - "Community 558"
Cohesion: 1.0
Nodes (1): Summarization should pick up a backend that becomes available later in-process.

### Community 559 - "Community 559"
Cohesion: 1.0
Nodes (1): When tasks array is provided, top-level goal/context/toolsets are ignored.

### Community 560 - "Community 560"
Cohesion: 1.0
Nodes (1): When delegation.provider is set, full credentials are resolved.

### Community 561 - "Community 561"
Cohesion: 1.0
Nodes (1): Nous provider resolves Nous Portal base_url and api_key.

### Community 562 - "Community 562"
Cohesion: 1.0
Nodes (1): When provider resolution fails, ValueError is raised with helpful message.

### Community 563 - "Community 563"
Cohesion: 1.0
Nodes (1): When provider resolves but has no API key, ValueError is raised.

### Community 564 - "Community 564"
Cohesion: 1.0
Nodes (1): When delegation.provider is configured, child agent gets resolved credentials.

### Community 565 - "Community 565"
Cohesion: 1.0
Nodes (1): Parent on Nous, subagent on OpenRouter — full credential switch.

### Community 566 - "Community 566"
Cohesion: 1.0
Nodes (1): When delegation config is empty, child inherits parent credentials.

### Community 567 - "Community 567"
Cohesion: 1.0
Nodes (1): When credential resolution fails, delegate_task returns a JSON error.

### Community 568 - "Community 568"
Cohesion: 1.0
Nodes (1): In batch mode, all children receive the resolved credentials.

### Community 569 - "Community 569"
Cohesion: 1.0
Nodes (1): Setting only model (no provider) changes model but keeps parent credentials.

### Community 570 - "Community 570"
Cohesion: 1.0
Nodes (1): With no delegation.reasoning_effort, child inherits parent's config.

### Community 571 - "Community 571"
Cohesion: 1.0
Nodes (1): delegation.reasoning_effort overrides the parent's level.

### Community 572 - "Community 572"
Cohesion: 1.0
Nodes (1): delegation.reasoning_effort: 'none' disables thinking for subagents.

### Community 573 - "Community 573"
Cohesion: 1.0
Nodes (1): Invalid delegation.reasoning_effort falls back to parent's config.

### Community 574 - "Community 574"
Cohesion: 1.0
Nodes (1): Shared patches for pre-navigation tests that pass the SSRF check.

### Community 575 - "Community 575"
Cohesion: 1.0
Nodes (1): Shared patches for redirect tests.

### Community 576 - "Community 576"
Cohesion: 1.0
Nodes (1): After a failed download, subsequent resolves must not retry.

### Community 577 - "Community 577"
Cohesion: 1.0
Nodes (1): After cached miss, check_command_security hits OSError → fail_open.

### Community 578 - "Community 578"
Cohesion: 1.0
Nodes (1): An explicit tirith_path that doesn't exist must NOT trigger download.

### Community 579 - "Community 579"
Cohesion: 1.0
Nodes (1): An explicit ~/path that doesn't exist must NOT trigger download.

### Community 580 - "Community 580"
Cohesion: 1.0
Nodes (1): The default bare 'tirith' SHOULD trigger auto-download.

### Community 581 - "Community 581"
Cohesion: 1.0
Nodes (1): cosign verify-blob exits 0 → returns True.

### Community 582 - "Community 582"
Cohesion: 1.0
Nodes (1): Identity regexp must pin to the release workflow, not the whole repo.

### Community 583 - "Community 583"
Cohesion: 1.0
Nodes (1): cosign verify-blob exits non-zero → returns False (abort install).

### Community 584 - "Community 584"
Cohesion: 1.0
Nodes (1): cosign not on PATH → returns None (proceed with SHA-256 only).

### Community 585 - "Community 585"
Cohesion: 1.0
Nodes (1): cosign times out → returns None (proceed with SHA-256 only).

### Community 586 - "Community 586"
Cohesion: 1.0
Nodes (1): cosign OSError → returns None (proceed with SHA-256 only).

### Community 587 - "Community 587"
Cohesion: 1.0
Nodes (1): _install_tirith returns None when cosign rejects the signature.

### Community 588 - "Community 588"
Cohesion: 1.0
Nodes (1): _install_tirith proceeds with SHA-256 only when cosign is not on PATH.

### Community 589 - "Community 589"
Cohesion: 1.0
Nodes (1): _install_tirith falls back to SHA-256 when cosign exists but fails to execute.

### Community 590 - "Community 590"
Cohesion: 1.0
Nodes (1): _install_tirith proceeds with SHA-256 when .sig/.pem downloads fail.

### Community 591 - "Community 591"
Cohesion: 1.0
Nodes (1): _install_tirith proceeds only when cosign explicitly passes (True).

### Community 592 - "Community 592"
Cohesion: 1.0
Nodes (1): Synchronous _resolve_tirith_path persists failure to disk.

### Community 593 - "Community 593"
Cohesion: 1.0
Nodes (1): Successful install clears the disk failure marker.

### Community 594 - "Community 594"
Cohesion: 1.0
Nodes (1): Isolated config environment with a writable config.yaml.

### Community 595 - "Community 595"
Cohesion: 1.0
Nodes (1): Create config from environment variables (fallback).

### Community 596 - "Community 596"
Cohesion: 1.0
Nodes (1): Create config from the resolved Honcho config path.          Resolution: $HERMES

### Community 597 - "Community 597"
Cohesion: 1.0
Nodes (1): Return the git repo root directory name, or None if not in a repo.

### Community 598 - "Community 598"
Cohesion: 1.0
Nodes (1): Get the Honcho client, initializing if needed.

### Community 599 - "Community 599"
Cohesion: 1.0
Nodes (1): Format local messages as an XML transcript for Honcho file upload.

### Community 600 - "Community 600"
Cohesion: 1.0
Nodes (1): Normalize Honcho card payloads into a plain list of strings.

### Community 601 - "Community 601"
Cohesion: 1.0
Nodes (1): True if at least one message was sent/edited — signals the base         adapter

### Community 602 - "Community 602"
Cohesion: 1.0
Nodes (1): Strip MEDIA: directives and internal markers from text before display.

### Community 603 - "Community 603"
Cohesion: 1.0
Nodes (1): Split text into reasonably sized chunks for fallback sends.

### Community 604 - "Community 604"
Cohesion: 1.0
Nodes (1): Return metadata about all loaded hooks.

### Community 605 - "Community 605"
Cohesion: 1.0
Nodes (1): Read a file with pagination support.

### Community 606 - "Community 606"
Cohesion: 1.0
Nodes (1): Read the complete file content as a plain string.          No pagination, no lin

### Community 607 - "Community 607"
Cohesion: 1.0
Nodes (1): Write content to a file, creating directories as needed.

### Community 608 - "Community 608"
Cohesion: 1.0
Nodes (1): Replace text in a file using fuzzy matching.

### Community 609 - "Community 609"
Cohesion: 1.0
Nodes (1): Apply a V4A format patch.

### Community 610 - "Community 610"
Cohesion: 1.0
Nodes (1): Delete a file. Returns WriteResult with .error set on failure.

### Community 611 - "Community 611"
Cohesion: 1.0
Nodes (1): Move/rename a file from src to dst. Returns WriteResult with .error set on failu

### Community 612 - "Community 612"
Cohesion: 1.0
Nodes (1): Search for content or files.

### Community 613 - "Community 613"
Cohesion: 1.0
Nodes (1): Parse git --shortstat output into entry dict.

### Community 614 - "Community 614"
Cohesion: 1.0
Nodes (1): Current audio input RMS level (0-32767). Updated each audio chunk.

### Community 615 - "Community 615"
Cohesion: 1.0
Nodes (1): Write numpy int16 audio data to a WAV file.          Returns the file path.

### Community 616 - "Community 616"
Cohesion: 1.0
Nodes (1): Extract text from a ToolResultContent block.

### Community 617 - "Community 617"
Cohesion: 1.0
Nodes (1): Return ErrorData (MCP spec) or raise as fallback.

### Community 618 - "Community 618"
Cohesion: 1.0
Nodes (1): Validate and normalize a todo item.          Ensures required fields exist and s

### Community 619 - "Community 619"
Cohesion: 1.0
Nodes (1): Acquire an exclusive file lock for read-modify-write safety.          Uses a sep

### Community 620 - "Community 620"
Cohesion: 1.0
Nodes (1): Read a memory file and split into entries.          No file locking needed: _wri

### Community 621 - "Community 621"
Cohesion: 1.0
Nodes (1): Write entries to a memory file using atomic temp-file + rename.          Previou

### Community 622 - "Community 622"
Cohesion: 1.0
Nodes (1): Strip shell startup warnings from the beginning of output.

### Community 623 - "Community 623"
Cohesion: 1.0
Nodes (1): Best-effort liveness check for host-visible PIDs.

### Community 624 - "Community 624"
Cohesion: 1.0
Nodes (1): Terminate a host-visible PID without requiring the original process handle.

### Community 625 - "Community 625"
Cohesion: 1.0
Nodes (1): Return the writable sandbox temp dir for env-backed background tasks.

### Community 626 - "Community 626"
Cohesion: 1.0
Nodes (1): Release backend resources (container, instance, connection).

### Community 627 - "Community 627"
Cohesion: 1.0
Nodes (1): Append stdin_data as a shell heredoc to the command string.

### Community 628 - "Community 628"
Cohesion: 1.0
Nodes (1): Short, human-readable name shown in logs and diagnostics.

### Community 629 - "Community 629"
Cohesion: 1.0
Nodes (1): Return True when all required env vars / credentials are present.          Calle

### Community 630 - "Community 630"
Cohesion: 1.0
Nodes (1): Create a cloud browser session and return session metadata.          Must return

### Community 631 - "Community 631"
Cohesion: 1.0
Nodes (1): Best-effort session teardown during process exit.          Called from atexit /

### Community 632 - "Community 632"
Cohesion: 1.0
Nodes (0): 

### Community 633 - "Community 633"
Cohesion: 1.0
Nodes (0): 

## Knowledge Gaps
- **3903 isolated node(s):** `Thread-safe iteration counter for an agent.      Each agent (parent or subagent)`, `Get a toolset definition by name.          Args:         name (str): Name of the`, `Recursively resolve a toolset to get all tool names.          This function hand`, `Resolve multiple toolsets and combine their tools.          Args:         toolse`, `Return toolset names registered by plugins (from the tool registry).      These` (+3898 more)
  These have ≤1 connection - possible missing edges or undocumented components.
- **Thin community `Community 459`** (2 nodes): `default_soul.py`, `Default SOUL.md template seeded into HERMES_HOME on first run.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 460`** (2 nodes): `test_gateway_runtime_health.py`, `test_runtime_health_lines_include_fatal_platform_and_startup_reason()`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 461`** (2 nodes): `test_discord_media_metadata.py`, `test_discord_media_methods_accept_metadata_kwarg()`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 462`** (2 nodes): `search_arxiv.py`, `search()`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 463`** (2 nodes): `index.tsx`, `handler()`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 464`** (1 nodes): `Load configuration from YAML file.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 465`** (1 nodes): `Normalize summary-model output to a safe string.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 466`** (1 nodes): `Normalize summary text to include the expected prefix exactly once.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 467`** (1 nodes): `Validate and sanitize a session title.          - Strips leading/trailing whites`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 468`** (1 nodes): `Sanitize user input for safe use in FTS5 MATCH queries.          FTS5 has its ow`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 469`** (1 nodes): `Return replacement text for a completion.          When the user has already typ`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 470`** (1 nodes): `Extract the current word if it looks like a file path.          Returns the path`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 471`** (1 nodes): `Yield Completion objects for file paths matching *word*.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 472`** (1 nodes): `Extract a bare ``@`` token for context reference completions.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 473`** (1 nodes): `Yield Claude Code-style @ context completions.          Bare ``@`` or ``@partial`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 474`** (1 nodes): `Short identifier for this provider (e.g. 'builtin', 'honcho', 'hindsight').`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 475`** (1 nodes): `Return True if this provider is configured, has credentials, and is ready.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 476`** (1 nodes): `Initialize for a session.          Called once at agent startup. May create reso`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 477`** (1 nodes): `Return tool schemas this provider exposes.          Each schema follows the Open`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 478`** (1 nodes): `Estimated seconds remaining until reset, adjusted for elapsed time.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 479`** (1 nodes): `Check if output is a real terminal, safe against closed streams.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 480`** (1 nodes): `Short identifier (e.g. 'compressor', 'lcm').`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 481`** (1 nodes): `Update tracked token usage from an API response.          Called after every LLM`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 482`** (1 nodes): `Return True if compaction should fire this turn.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 483`** (1 nodes): `Compact the message list and return the new message list.          This is the m`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 484`** (1 nodes): `test_minisweagent_path.py`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 485`** (1 nodes): `_run_async should still work when called from inside an         already-running`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 486`** (1 nodes): `Lazy-import execute_code to avoid pulling in firecrawl at collection time.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 487`** (1 nodes): `Models already in vendor/model:tag format must not have their tag mangled.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 488`** (1 nodes): `skip_disabled=True ignores the disabled set (for config UI).`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 489`** (1 nodes): `Without skip_confirm, input() is called for confirmation.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 490`** (1 nodes): `Second call within TTL returns cached result without API call.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 491`** (1 nodes): `After TTL expires, the API is called again.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 492`** (1 nodes): `When launchd is running the gateway, update should print         'auto-restart v`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 493`** (1 nodes): `When no service manager is running but manual gateway is found, show manual rest`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 494`** (1 nodes): `On Linux with systemd active, update should restart via systemctl.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 495`** (1 nodes): `When no gateway is running, update should skip the restart section entirely.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 496`** (1 nodes): `When user systemd is inactive but a system service exists, restart via system sc`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 497`** (1 nodes): `When system service restart fails, show the failure message.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 498`** (1 nodes): `When both user and system services are active, both are restarted.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 499`** (1 nodes): `After launchd restart, the sweep must exclude the service PID.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 500`** (1 nodes): `After systemd restart, the sweep must exclude the service PID.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 501`** (1 nodes): `When both a service PID and a manual PID exist, only the manual one         is k`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 502`** (1 nodes): `Symlinks pointing outside scripts/ must be rejected.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 503`** (1 nodes): `Base URL of the running server, e.g. ``http://127.0.0.1:12345``.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 504`** (1 nodes): `Local endpoint + default timeout -> bumps to base_timeout.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 505`** (1 nodes): `Remote endpoint -> keep 120s default.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 506`** (1 nodes): `Model in API but without context_length → defaults to 128000.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 507`** (1 nodes): `Persistent cache should be checked BEFORE API metadata.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 508`** (1 nodes): `Without base_url, cache lookup is skipped.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 509`** (1 nodes): `Single-model servers: use the only model even if name doesn't match.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 510`** (1 nodes): `Fuzzy match: configured model name is substring of endpoint model.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 511`** (1 nodes): `Explicit config_context_length takes priority over everything.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 512`** (1 nodes): `config_context_length=0 should be treated as unset.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 513`** (1 nodes): `config_context_length=None should be treated as unset.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 514`** (1 nodes): `Ensure 'qwen3.5:27b' is NOT reduced to '27b' during context length lookup.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 515`** (1 nodes): `On API failure with existing cache, stale data is returned.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 516`** (1 nodes): `Models with canonical_slug get indexed under both IDs.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 517`** (1 nodes): `Cache expires after _MODEL_CACHE_TTL seconds.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 518`** (1 nodes): `API returns JSON without 'data' key — empty cache, no crash.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 519`** (1 nodes): `Same model, different context per provider.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 520`** (1 nodes): `Read then write with no external modification — no warning.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 521`** (1 nodes): `Read, then external modify, then write — should warn.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 522`** (1 nodes): `Writing a file that was never read — no warning.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 523`** (1 nodes): `Creating a new file — no warning.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 524`** (1 nodes): `Task A reads, file changes, Task B writes — no warning for B.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 525`** (1 nodes): `Patch should warn if the target file changed since last read.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 526`** (1 nodes): `Patch with no external changes — no warning.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 527`** (1 nodes): `Skills in deeply nested dirs (e.g. cli-tool/components/skills/dev/my-skill/)`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 528`** (1 nodes): `After max retries, the download error should include exc_info.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 529`** (1 nodes): `When vision_analyze_tool encounters an error, it should log with exc_info.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 530`** (1 nodes): `Temp file cleanup failure should log warning with exc_info.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 531`** (1 nodes): `vision_analyze_tool should expand ~ in file paths.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 532`** (1 nodes): `A tilde path that doesn't resolve to a real file should fail gracefully.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 533`** (1 nodes): `When enabled_tools is None, all sandbox tools should be available.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 534`** (1 nodes): `When enabled_tools is [] (empty), all sandbox tools should be available.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 535`** (1 nodes): `When enabled_tools has no overlap with SANDBOX_ALLOWED_TOOLS,         should fal`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 536`** (1 nodes): `A read that returns >max chars is rejected.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 537`** (1 nodes): `Normal-sized reads pass through fine.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 538`** (1 nodes): `Content just under the limit should pass through fine.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 539`** (1 nodes): `Second read of same file+range returns dedup stub.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 540`** (1 nodes): `After the file is modified, dedup returns full content.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 541`** (1 nodes): `Same file but different offset/limit should not dedup.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 542`** (1 nodes): `Different task_ids have separate dedup caches.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 543`** (1 nodes): `After reset_file_dedup, the same read returns full content.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 544`** (1 nodes): `reset_file_dedup(None) clears all tasks.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 545`** (1 nodes): `reset_file_dedup does NOT affect the consecutive-read counter.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 546`** (1 nodes): `A config value of 50 should reject reads over 50 chars.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 547`** (1 nodes): `A config value of 500K should allow reads up to 500K chars.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 548`** (1 nodes): `node-hide-console-windows has a real MAL- advisory.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 549`** (1 nodes): `react should have zero MAL- advisories.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 550`** (1 nodes): `On Windows, the old check incorrectly blocks valid subpaths.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 551`** (1 nodes): `tirith block goes through approval flow (user gets prompted).`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 552`** (1 nodes): `tirith block + dangerous pattern → combined approval prompt.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 553`** (1 nodes): `In gateway mode, tirith block should return approval_required.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 554`** (1 nodes): `Both tirith warn and dangerous → single approval_required with both keys.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 555`** (1 nodes): `Non-ImportError exceptions from tirith wrapper should propagate.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 556`** (1 nodes): `rg should skip .hub/ by default (no --hidden flag).`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 557`** (1 nodes): `rg should find content in visible directories.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 558`** (1 nodes): `Summarization should pick up a backend that becomes available later in-process.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 559`** (1 nodes): `When tasks array is provided, top-level goal/context/toolsets are ignored.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 560`** (1 nodes): `When delegation.provider is set, full credentials are resolved.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 561`** (1 nodes): `Nous provider resolves Nous Portal base_url and api_key.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 562`** (1 nodes): `When provider resolution fails, ValueError is raised with helpful message.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 563`** (1 nodes): `When provider resolves but has no API key, ValueError is raised.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 564`** (1 nodes): `When delegation.provider is configured, child agent gets resolved credentials.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 565`** (1 nodes): `Parent on Nous, subagent on OpenRouter — full credential switch.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 566`** (1 nodes): `When delegation config is empty, child inherits parent credentials.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 567`** (1 nodes): `When credential resolution fails, delegate_task returns a JSON error.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 568`** (1 nodes): `In batch mode, all children receive the resolved credentials.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 569`** (1 nodes): `Setting only model (no provider) changes model but keeps parent credentials.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 570`** (1 nodes): `With no delegation.reasoning_effort, child inherits parent's config.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 571`** (1 nodes): `delegation.reasoning_effort overrides the parent's level.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 572`** (1 nodes): `delegation.reasoning_effort: 'none' disables thinking for subagents.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 573`** (1 nodes): `Invalid delegation.reasoning_effort falls back to parent's config.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 574`** (1 nodes): `Shared patches for pre-navigation tests that pass the SSRF check.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 575`** (1 nodes): `Shared patches for redirect tests.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 576`** (1 nodes): `After a failed download, subsequent resolves must not retry.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 577`** (1 nodes): `After cached miss, check_command_security hits OSError → fail_open.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 578`** (1 nodes): `An explicit tirith_path that doesn't exist must NOT trigger download.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 579`** (1 nodes): `An explicit ~/path that doesn't exist must NOT trigger download.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 580`** (1 nodes): `The default bare 'tirith' SHOULD trigger auto-download.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 581`** (1 nodes): `cosign verify-blob exits 0 → returns True.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 582`** (1 nodes): `Identity regexp must pin to the release workflow, not the whole repo.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 583`** (1 nodes): `cosign verify-blob exits non-zero → returns False (abort install).`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 584`** (1 nodes): `cosign not on PATH → returns None (proceed with SHA-256 only).`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 585`** (1 nodes): `cosign times out → returns None (proceed with SHA-256 only).`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 586`** (1 nodes): `cosign OSError → returns None (proceed with SHA-256 only).`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 587`** (1 nodes): `_install_tirith returns None when cosign rejects the signature.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 588`** (1 nodes): `_install_tirith proceeds with SHA-256 only when cosign is not on PATH.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 589`** (1 nodes): `_install_tirith falls back to SHA-256 when cosign exists but fails to execute.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 590`** (1 nodes): `_install_tirith proceeds with SHA-256 when .sig/.pem downloads fail.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 591`** (1 nodes): `_install_tirith proceeds only when cosign explicitly passes (True).`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 592`** (1 nodes): `Synchronous _resolve_tirith_path persists failure to disk.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 593`** (1 nodes): `Successful install clears the disk failure marker.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 594`** (1 nodes): `Isolated config environment with a writable config.yaml.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 595`** (1 nodes): `Create config from environment variables (fallback).`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 596`** (1 nodes): `Create config from the resolved Honcho config path.          Resolution: $HERMES`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 597`** (1 nodes): `Return the git repo root directory name, or None if not in a repo.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 598`** (1 nodes): `Get the Honcho client, initializing if needed.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 599`** (1 nodes): `Format local messages as an XML transcript for Honcho file upload.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 600`** (1 nodes): `Normalize Honcho card payloads into a plain list of strings.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 601`** (1 nodes): `True if at least one message was sent/edited — signals the base         adapter`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 602`** (1 nodes): `Strip MEDIA: directives and internal markers from text before display.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 603`** (1 nodes): `Split text into reasonably sized chunks for fallback sends.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 604`** (1 nodes): `Return metadata about all loaded hooks.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 605`** (1 nodes): `Read a file with pagination support.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 606`** (1 nodes): `Read the complete file content as a plain string.          No pagination, no lin`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 607`** (1 nodes): `Write content to a file, creating directories as needed.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 608`** (1 nodes): `Replace text in a file using fuzzy matching.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 609`** (1 nodes): `Apply a V4A format patch.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 610`** (1 nodes): `Delete a file. Returns WriteResult with .error set on failure.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 611`** (1 nodes): `Move/rename a file from src to dst. Returns WriteResult with .error set on failu`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 612`** (1 nodes): `Search for content or files.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 613`** (1 nodes): `Parse git --shortstat output into entry dict.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 614`** (1 nodes): `Current audio input RMS level (0-32767). Updated each audio chunk.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 615`** (1 nodes): `Write numpy int16 audio data to a WAV file.          Returns the file path.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 616`** (1 nodes): `Extract text from a ToolResultContent block.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 617`** (1 nodes): `Return ErrorData (MCP spec) or raise as fallback.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 618`** (1 nodes): `Validate and normalize a todo item.          Ensures required fields exist and s`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 619`** (1 nodes): `Acquire an exclusive file lock for read-modify-write safety.          Uses a sep`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 620`** (1 nodes): `Read a memory file and split into entries.          No file locking needed: _wri`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 621`** (1 nodes): `Write entries to a memory file using atomic temp-file + rename.          Previou`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 622`** (1 nodes): `Strip shell startup warnings from the beginning of output.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 623`** (1 nodes): `Best-effort liveness check for host-visible PIDs.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 624`** (1 nodes): `Terminate a host-visible PID without requiring the original process handle.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 625`** (1 nodes): `Return the writable sandbox temp dir for env-backed background tasks.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 626`** (1 nodes): `Release backend resources (container, instance, connection).`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 627`** (1 nodes): `Append stdin_data as a shell heredoc to the command string.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 628`** (1 nodes): `Short, human-readable name shown in logs and diagnostics.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 629`** (1 nodes): `Return True when all required env vars / credentials are present.          Calle`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 630`** (1 nodes): `Create a cloud browser session and return session metadata.          Must return`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 631`** (1 nodes): `Best-effort session teardown during process exit.          Called from atexit /`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 632`** (1 nodes): `docusaurus.config.ts`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 633`** (1 nodes): `sidebars.ts`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `AIAgent` connect `Community 1` to `Community 0`, `Community 2`, `Community 3`, `Community 130`, `Community 131`, `Community 6`, `Community 5`, `Community 4`, `Community 9`, `Community 269`, `Community 15`, `Community 20`, `Community 166`, `Community 309`, `Community 90`, `Community 97`, `Community 359`, `Community 233`, `Community 109`?**
  _High betweenness centrality (0.102) - this node is a cross-community bridge._
- **Why does `Platform` connect `Community 0` to `Community 128`, `Community 1`, `Community 3`, `Community 260`, `Community 262`, `Community 12`, `Community 272`, `Community 17`, `Community 147`, `Community 22`, `Community 24`, `Community 280`, `Community 153`, `Community 26`, `Community 286`, `Community 287`, `Community 36`, `Community 298`, `Community 43`, `Community 47`, `Community 180`, `Community 181`, `Community 312`, `Community 185`, `Community 313`, `Community 60`, `Community 64`, `Community 194`, `Community 78`, `Community 84`, `Community 89`, `Community 92`, `Community 349`, `Community 350`, `Community 223`, `Community 351`, `Community 95`, `Community 105`, `Community 106`, `Community 236`, `Community 114`, `Community 244`, `Community 250`?**
  _High betweenness centrality (0.097) - this node is a cross-community bridge._
- **Why does `PlatformConfig` connect `Community 0` to `Community 128`, `Community 1`, `Community 260`, `Community 5`, `Community 262`, `Community 12`, `Community 272`, `Community 17`, `Community 147`, `Community 20`, `Community 280`, `Community 153`, `Community 26`, `Community 287`, `Community 298`, `Community 43`, `Community 47`, `Community 180`, `Community 181`, `Community 56`, `Community 185`, `Community 313`, `Community 60`, `Community 63`, `Community 194`, `Community 195`, `Community 331`, `Community 78`, `Community 339`, `Community 84`, `Community 215`, `Community 89`, `Community 217`, `Community 349`, `Community 350`, `Community 351`, `Community 95`, `Community 353`, `Community 98`, `Community 231`, `Community 105`, `Community 106`, `Community 236`, `Community 242`, `Community 244`, `Community 250`?**
  _High betweenness centrality (0.047) - this node is a cross-community bridge._
- **Are the 2641 inferred relationships involving `Platform` (e.g. with `from_dict()` and `ChatConsole`) actually correct?**
  _`Platform` has 2641 INFERRED edges - model-reasoned connections that need verification._
- **Are the 2278 inferred relationships involving `PlatformConfig` (e.g. with `_apply_env_overrides()` and `_FakeAdapter`) actually correct?**
  _`PlatformConfig` has 2278 INFERRED edges - model-reasoned connections that need verification._
- **Are the 1493 inferred relationships involving `MessageEvent` (e.g. with `_FakeAdapter` and `Tests for the session race guard that prevents concurrent agent runs.  The senti`) actually correct?**
  _`MessageEvent` has 1493 INFERRED edges - model-reasoned connections that need verification._
- **Are the 1373 inferred relationships involving `MessageType` (e.g. with `_FakeAdapter` and `Tests for the session race guard that prevents concurrent agent runs.  The senti`) actually correct?**
  _`MessageType` has 1373 INFERRED edges - model-reasoned connections that need verification._
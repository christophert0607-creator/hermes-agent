---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_session.py"
type: "code"
community: "Community 0"
location: "L555"
tags:
  - graphify/code
  - graphify/EXTRACTED
  - community/Community_0
---

# TestWhatsAppDMSessionKeyConsistency

## Connections
- [[.test_discord_group_includes_chat_id()]] - `method` [EXTRACTED]
- [[.test_discord_thread_sessions_shared_by_default()]] - `method` [EXTRACTED]
- [[.test_distinct_dm_chat_ids_get_distinct_session_keys()]] - `method` [EXTRACTED]
- [[.test_dm_thread_sessions_not_affected()]] - `method` [EXTRACTED]
- [[.test_group_sessions_are_isolated_per_user_when_user_id_present()]] - `method` [EXTRACTED]
- [[.test_group_sessions_can_be_shared_when_isolation_disabled()]] - `method` [EXTRACTED]
- [[.test_group_thread_includes_thread_id()]] - `method` [EXTRACTED]
- [[.test_group_thread_sessions_are_shared_by_default()]] - `method` [EXTRACTED]
- [[.test_group_thread_sessions_can_be_isolated_per_user()]] - `method` [EXTRACTED]
- [[.test_non_thread_group_sessions_still_isolated_per_user()]] - `method` [EXTRACTED]
- [[.test_store_creates_distinct_group_sessions_per_user()]] - `method` [EXTRACTED]
- [[.test_store_delegates_to_build_session_key()]] - `method` [EXTRACTED]
- [[.test_store_shares_group_sessions_when_disabled_in_config()]] - `method` [EXTRACTED]
- [[.test_telegram_dm_includes_chat_id()]] - `method` [EXTRACTED]
- [[.test_whatsapp_dm_includes_chat_id()]] - `method` [EXTRACTED]
- [[GatewayConfig]] - `uses` [INFERRED]
- [[HomeChannel]] - `uses` [INFERRED]
- [[Platform]] - `uses` [INFERRED]
- [[PlatformConfig]] - `uses` [INFERRED]
- [[Regression all session-key construction must go through build_session_key     s]] - `rationale_for` [EXTRACTED]
- [[SessionDB]] - `uses` [INFERRED]
- [[SessionEntry]] - `uses` [INFERRED]
- [[SessionSource]] - `uses` [INFERRED]
- [[SessionStore]] - `uses` [INFERRED]
- [[test_session.py]] - `contains` [EXTRACTED]

#graphify/code #graphify/EXTRACTED #community/Community_0
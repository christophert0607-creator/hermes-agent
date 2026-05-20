---
source_file: "/home/tsukii0607/.hermes/hermes-agent/acp_adapter/session.py"
type: "code"
community: "Community 15"
location: "L59"
tags:
  - graphify/code
  - graphify/INFERRED
  - community/Community_15
---

# SessionState

## Connections
- [[._restore()]] - `calls` [INFERRED]
- [[.create_session()_1]] - `calls` [INFERRED]
- [[.fork_session()_1]] - `calls` [INFERRED]
- [[ACP Agent implementation wrapping Hermes AIAgent.]] - `uses` [INFERRED]
- [[ACP agent server — exposes Hermes Agent via the Agent Client Protocol.]] - `uses` [INFERRED]
- [[ACP agents must keep stdout clean for JSON-RPC stdio transport.]] - `uses` [INFERRED]
- [[ACP sessions stored in SessionDB are searchable via FTS5.]] - `uses` [INFERRED]
- [[AIAgent]] - `uses` [INFERRED]
- [[Accept ACP config option updates even when Hermes has no typed ACP config surfac]] - `uses` [INFERRED]
- [[Advertise supported slash commands to the connected ACP client.]] - `uses` [INFERRED]
- [[Dispatch a slash command and return the response text.          Returns ``None``]] - `uses` [INFERRED]
- [[Extract plain text from ACP content blocks.]] - `uses` [INFERRED]
- [[Forking a session that is only in DB should work.]] - `uses` [INFERRED]
- [[HermesACPAgent]] - `uses` [INFERRED]
- [[Messages with tool_calls should round-trip through the DB.]] - `uses` [INFERRED]
- [[Persist the editor-requested mode so ACP clients do not fail on mode switches.]] - `uses` [INFERRED]
- [[Register ACP-provided MCP servers and refresh the agent tool surface.]] - `uses` [INFERRED]
- [[Restored ACP sessions should keep their original runtime provider.]] - `uses` [INFERRED]
- [[Run Hermes on the user's prompt and stream events back to the editor.]] - `uses` [INFERRED]
- [[Send the command advertisement after the session response is queued.]] - `uses` [INFERRED]
- [[SessionDB]] - `uses` [INFERRED]
- [[SessionManager with a mock agent factory (avoids needing API keys).]] - `uses` [INFERRED]
- [[Sessions only in DB (not in memory) appear in list_sessions.]] - `uses` [INFERRED]
- [[Simulate process restart create session, drop from memory, get again.]] - `uses` [INFERRED]
- [[Store the client connection for sending session updates.]] - `uses` [INFERRED]
- [[Switch the model for a session (called by ACP protocol).]] - `uses` [INFERRED]
- [[TestCreateSession]] - `uses` [INFERRED]
- [[TestForkSession]] - `uses` [INFERRED]
- [[TestListAndCleanup]] - `uses` [INFERRED]
- [[TestPersistence_1]] - `uses` [INFERRED]
- [[Tests for pluginsmemoryhonchosession.py — HonchoSession and helpers.]] - `uses` [INFERRED]
- [[Tracks per-session state for an ACP-managed Hermes agent.]] - `rationale_for` [EXTRACTED]
- [[Verify that sessions are persisted to SessionDB and can be restored.]] - `uses` [INFERRED]
- [[get_session should not restore non-ACP sessions from DB.]] - `uses` [INFERRED]
- [[session.py]] - `contains` [EXTRACTED]

#graphify/code #graphify/INFERRED #community/Community_15
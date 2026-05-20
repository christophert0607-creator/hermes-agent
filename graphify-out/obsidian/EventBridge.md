---
source_file: "/home/tsukii0607/.hermes/hermes-agent/mcp_serve.py"
type: "code"
community: "Community 25"
location: "L185"
tags:
  - graphify/code
  - graphify/INFERRED
  - community/Community_25
---

# EventBridge

## Connections
- [[.__init__()]] - `method` [EXTRACTED]
- [[._enqueue()]] - `method` [EXTRACTED]
- [[._poll_loop()]] - `method` [EXTRACTED]
- [[._poll_once()]] - `method` [EXTRACTED]
- [[.list_pending_approvals()]] - `method` [EXTRACTED]
- [[.poll_events()]] - `method` [EXTRACTED]
- [[.respond_to_approval()]] - `method` [EXTRACTED]
- [[.start()]] - `method` [EXTRACTED]
- [[.stop()]] - `method` [EXTRACTED]
- [[.wait_for_event()]] - `method` [EXTRACTED]
- [[Background poller that watches SessionDB for new messages and     maintains an i]] - `rationale_for` [EXTRACTED]
- [[Call an MCP tool through FastMCP's tool manager and return parsed JSON.]] - `uses` [INFERRED]
- [[Create a fully wired MCP server for E2E testing.]] - `uses` [INFERRED]
- [[Create a minimal SQLite DB mimicking hermes_state schema.]] - `uses` [INFERRED]
- [[Create a real SQLite DB with test messages and wire it up.]] - `uses` [INFERRED]
- [[End-to-end tests for the EventBridge polling loop with real files.]] - `uses` [INFERRED]
- [[Ensure an event loop exists for sync tests calling async tools.]] - `uses` [INFERRED]
- [[Redirect HERMES_HOME to a temp directory.]] - `uses` [INFERRED]
- [[Second poll with no file changes should be a no-op.]] - `uses` [INFERRED]
- [[SessionDB]] - `uses` [INFERRED]
- [[TestAttachmentExtraction]] - `uses` [INFERRED]
- [[TestCliIntegration]] - `uses` [INFERRED]
- [[TestContentExtraction]] - `uses` [INFERRED]
- [[TestE2EAttachmentsFetch]] - `uses` [INFERRED]
- [[TestE2EChannelsList]] - `uses` [INFERRED]
- [[TestE2EConversationGet]] - `uses` [INFERRED]
- [[TestE2EConversationsList]] - `uses` [INFERRED]
- [[TestE2EEventsPoll]] - `uses` [INFERRED]
- [[TestE2EEventsWait]] - `uses` [INFERRED]
- [[TestE2EMessagesRead]] - `uses` [INFERRED]
- [[TestE2EMessagesSend]] - `uses` [INFERRED]
- [[TestE2EPermissions]] - `uses` [INFERRED]
- [[TestEdgeCases]] - `uses` [INFERRED]
- [[TestEventBridge]] - `uses` [INFERRED]
- [[TestEventBridgePollE2E]] - `uses` [INFERRED]
- [[TestHelpers]] - `uses` [INFERRED]
- [[TestImports]] - `uses` [INFERRED]
- [[TestRunMcpServer]] - `uses` [INFERRED]
- [[TestServerCreation]] - `uses` [INFERRED]
- [[TestToolRegistration]] - `uses` [INFERRED]
- [[Tests for mcp_serve — Hermes MCP server.  Three layers of tests 1. Unit tests —]] - `uses` [INFERRED]
- [[Timeout should be capped at 300000ms (5 min).]] - `uses` [INFERRED]
- [[Verify the poll interval constant.]] - `uses` [INFERRED]
- [[Write a new message to the DB after first poll, verify it's detected.]] - `uses` [INFERRED]
- [[Write to SQLite + sessions.json, verify EventBridge picks it up.]] - `uses` [INFERRED]
- [[create_mcp_server()]] - `calls` [INFERRED]
- [[mcp_serve.py]] - `contains` [EXTRACTED]
- [[run_mcp_server()]] - `calls` [INFERRED]

#graphify/code #graphify/INFERRED #community/Community_25
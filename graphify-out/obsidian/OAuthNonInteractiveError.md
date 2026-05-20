---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tools/mcp_oauth.py"
type: "code"
community: "Community 24"
location: "L75"
tags:
  - graphify/code
  - graphify/INFERRED
  - community/Community_24
---

# OAuthNonInteractiveError

## Connections
- [[Raised when OAuth requires browser interaction in a non-interactive env.]] - `rationale_for` [EXTRACTED]
- [[RuntimeError]] - `inherits` [EXTRACTED]
- [[Some environments replace stdin with an object without isatty().]] - `uses` [INFERRED]
- [[TestBuildOAuthAuth]] - `uses` [INFERRED]
- [[TestBuildOAuthAuthNonInteractive]] - `uses` [INFERRED]
- [[TestCallbackHandlerIsolation]] - `uses` [INFERRED]
- [[TestHermesTokenStorage]] - `uses` [INFERRED]
- [[TestIsInteractive]] - `uses` [INFERRED]
- [[TestOAuthPortSharing]] - `uses` [INFERRED]
- [[TestPathTraversal]] - `uses` [INFERRED]
- [[TestRemoveOAuthTokens]] - `uses` [INFERRED]
- [[TestUtilities]] - `uses` [INFERRED]
- [[TestWaitForCallbackNoBlocking]] - `uses` [INFERRED]
- [[Tests for toolsmcp_oauth.py — OAuth 2.1 PKCE support for MCP servers.]] - `uses` [INFERRED]
- [[Two consecutive calls should return different ports (usually).]] - `uses` [INFERRED]
- [[Verify build_oauth_auth and _wait_for_callback use the same port.]] - `uses` [INFERRED]
- [[Verify concurrent OAuth flows don't share state.]] - `uses` [INFERRED]
- [[Verify server_name is sanitized to prevent path traversal.]] - `uses` [INFERRED]
- [[When no auth code arrives, raises OAuthNonInteractiveError.]] - `uses` [INFERRED]
- [[With cached tokens, non-interactive mode logs no 'no cached tokens' warning.]] - `uses` [INFERRED]
- [[Without cached tokens, non-interactive mode logs a clear warning.]] - `uses` [INFERRED]
- [[_is_interactive() detects headlessdaemoncontainer environments.]] - `uses` [INFERRED]
- [[_wait_for_callback()]] - `calls` [INFERRED]
- [[_wait_for_callback() must never call input() — it raises instead.]] - `uses` [INFERRED]
- [[build_oauth_auth() in non-interactive mode.]] - `uses` [INFERRED]
- [[mcp_oauth.py]] - `contains` [EXTRACTED]

#graphify/code #graphify/INFERRED #community/Community_24
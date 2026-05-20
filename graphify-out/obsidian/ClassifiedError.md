---
source_file: "/home/tsukii0607/.hermes/hermes-agent/agent/error_classifier.py"
type: "code"
community: "Community 2"
location: "L64"
tags:
  - graphify/code
  - graphify/INFERRED
  - community/Community_2
---

# ClassifiedError

## Connections
- [[200 status with error in body — should be unknown, not crash.]] - `uses` [INFERRED]
- [[400 with 'signature' but from non-Anthropic → format error.]] - `uses` [INFERRED]
- [[400 with descriptive message (not context overflow) → format error.]] - `uses` [INFERRED]
- [[402 with 'quota' + 'retry' = rate limit.]] - `uses` [INFERRED]
- [[402 with 'usage limit' + 'try again' = rate limit, not billing.]] - `uses` [INFERRED]
- [[402 with just 'quota' but no transient signal = billing.]] - `uses` [INFERRED]
- [[AlibabaDashScope returns a unique throttling message.          Port from anomal]] - `uses` [INFERRED]
- [[Body message must be included in pattern matching even when         str(error) d]] - `uses` [INFERRED]
- [[Chinese billing message should still match billing patterns.]] - `uses` [INFERRED]
- [[ConnectError]] - `uses` [INFERRED]
- [[Disconnect + large session must beat generic transport catch.]] - `uses` [INFERRED]
- [[Edge cases discovered during live testing with real SDK objects.]] - `uses` [INFERRED]
- [[End-to-end classification tests.]] - `uses` [INFERRED]
- [[Flat body with generic 'Error' message + large session → context overflow.]] - `uses` [INFERRED]
- [[Generic 400 with large session → context overflow heuristic.]] - `uses` [INFERRED]
- [[Generic 400 with small session → format error, not context overflow.]] - `uses` [INFERRED]
- [[Integers outside 100-599 on .status should be ignored.]] - `uses` [INFERRED]
- [[Many small messages (80) should trigger context overflow heuristic.]] - `uses` [INFERRED]
- [[MockAPIError]] - `uses` [INFERRED]
- [[MockTransportError]] - `uses` [INFERRED]
- [[Must not infinite-loop on circular __cause__.]] - `uses` [INFERRED]
- [[Normal 429 without 'extra usage' + 'long context' → rate_limit.]] - `uses` [INFERRED]
- [[OpenRouter 403 'key limit exceeded' is billing, not auth.]] - `uses` [INFERRED]
- [[OpenRouter wraps provider errors in metadata.raw JSON string.]] - `uses` [INFERRED]
- [[ReadTimeout]] - `uses` [INFERRED]
- [[RemoteProtocolError]] - `uses` [INFERRED]
- [[Responses API flat body with descriptive error + large session → format error.]] - `uses` [INFERRED]
- [[Server disconnect with 200+ messages should trigger context overflow.]] - `uses` [INFERRED]
- [[Server disconnect with large session → context overflow.]] - `uses` [INFERRED]
- [[Server disconnect with small session → timeout.]] - `uses` [INFERRED]
- [[ServerDisconnectedError]] - `uses` [INFERRED]
- [[Simulates a transport-level error with a specific type name.]] - `uses` [INFERRED]
- [[Simulates an OpenAI SDK APIStatusError.]] - `uses` [INFERRED]
- [[Some providers return strings instead of JSON.]] - `uses` [INFERRED]
- [[Some providers send billing errors as 400.]] - `uses` [INFERRED]
- [[Some providers send rate limits as 400 instead of 429.]] - `uses` [INFERRED]
- [[Structured classification of an API error with recovery hints.]] - `rationale_for` [EXTRACTED]
- [[TestAdversarialEdgeCases]] - `uses` [INFERRED]
- [[TestClassifiedError]] - `uses` [INFERRED]
- [[TestClassify402]] - `uses` [INFERRED]
- [[TestClassifyApiError]] - `uses` [INFERRED]
- [[TestExtractErrorBody]] - `uses` [INFERRED]
- [[TestExtractErrorCode]] - `uses` [INFERRED]
- [[TestExtractStatusCode]] - `uses` [INFERRED]
- [[TestFailoverReason]] - `uses` [INFERRED]
- [[Tests for agent.error_classifier — structured API error classification.]] - `uses` [INFERRED]
- [[The critical 402 billing vs rate_limit disambiguation.]] - `uses` [INFERRED]
- [[Thinking signature errors proxied through OpenRouter must be caught.]] - `uses` [INFERRED]
- [[error_classifier.py]] - `contains` [EXTRACTED]
- [[limit exceeded' + 'wait' with no status code → rate_limit.]] - `uses` [INFERRED]
- [[quota' + 'resets at' with no status code → rate_limit.]] - `uses` [INFERRED]
- [[usage limit' + 'try again' with no status code → rate_limit, not billing.]] - `uses` [INFERRED]
- [[usage limit' with no transient signal and no status code → billing.]] - `uses` [INFERRED]

#graphify/code #graphify/INFERRED #community/Community_2
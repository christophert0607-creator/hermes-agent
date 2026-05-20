---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tools/browser_providers/base.py"
type: "code"
community: "Community 33"
location: "L7"
tags:
  - graphify/code
  - graphify/INFERRED
  - community/Community_33
---

# CloudBrowserProvider

## Connections
- [[IMPORTANT Do NOT use --session with --cdp. In agent-browser =0.13,]] - `uses` [INFERRED]
- [[ABC]] - `inherits` [EXTRACTED]
- [[Background thread that periodically cleans up inactive browser sessions.]] - `uses` [INFERRED]
- [[Browser Use (httpsbrowser-use.com) cloud browser backend.]] - `uses` [INFERRED]
- [[Browser Use cloud browser provider.]] - `uses` [INFERRED]
- [[BrowserUseProvider]] - `uses` [INFERRED]
- [[Browserbase (httpsbrowserbase.com) cloud browser backend.      This provider]] - `uses` [INFERRED]
- [[Browserbase cloud browser provider (direct credentials only).]] - `uses` [INFERRED]
- [[BrowserbaseProvider]] - `uses` [INFERRED]
- [[Check if browser tool requirements are met.      In local mode (no cloud pro]] - `uses` [INFERRED]
- [[Clean up all active browser sessions.          Useful for cleanup on shutdown.]] - `uses` [INFERRED]
- [[Clean up browser session for a task.          Called automatically when a task c]] - `uses` [INFERRED]
- [[Clean up browser sessions that have been inactive for longer than the timeout.]] - `uses` [INFERRED]
- [[Cloud browser provider abstraction.  Import the ABC so callers can do      fro]] - `uses` [INFERRED]
- [[Create a session that connects to a user-supplied CDP endpoint.]] - `uses` [INFERRED]
- [[Emergency cleanup of all active browser sessions.     Called on process exit or]] - `uses` [INFERRED]
- [[Evaluate JS via Camofox's tabs{tab_id}eval endpoint (if available).]] - `uses` [INFERRED]
- [[Evaluate a JavaScript expression in the page context and return the result.]] - `uses` [INFERRED]
- [[Extract a screenshot file path from agent-browser human-readable output.]] - `uses` [INFERRED]
- [[Find Homebrew versioned Node.js bin directories (e.g. node@20, node@24).      Wh]] - `uses` [INFERRED]
- [[Find the agent-browser CLI executable.          Checks in order current PATH, H]] - `uses` [INFERRED]
- [[Firecrawl (httpsfirecrawl.dev) cloud browser backend.]] - `uses` [INFERRED]
- [[Firecrawl cloud browser provider.]] - `uses` [INFERRED]
- [[FirecrawlProvider]] - `uses` [INFERRED]
- [[Get a text-based snapshot of the current page's accessibility tree.          Arg]] - `uses` [INFERRED]
- [[Get all images on the current page.          Args         task_id Task identif]] - `uses` [INFERRED]
- [[Get browser console messages and JavaScript errors, or evaluate JS in the page.]] - `uses` [INFERRED]
- [[Get or create session info for the given task.          In cloud mode, creates a]] - `uses` [INFERRED]
- [[Interface for cloud browser backends (Browserbase, Steel, etc.).      Implementa]] - `rationale_for` [EXTRACTED]
- [[Model for browser_vision (screenshot analysis — multimodal).]] - `uses` [INFERRED]
- [[Model for page snapshot text summarization — same as web_extract.]] - `uses` [INFERRED]
- [[Navigate back in browser history.          Args         task_id Task identifie]] - `uses` [INFERRED]
- [[Navigate to a URL in the browser.          Args         url The URL to navigat]] - `uses` [INFERRED]
- [[Normalize a user-supplied CDP endpoint into a concrete connectable URL.      Acc]] - `uses` [INFERRED]
- [[Press a keyboard key.          Args         key Key to press (e.g., Enter,]] - `uses` [INFERRED]
- [[Remove browser recordings older than max_age_hours to prevent disk bloat.]] - `uses` [INFERRED]
- [[Remove browser screenshots older than max_age_hours to prevent disk bloat.]] - `uses` [INFERRED]
- [[Return True when the browser runs locally (no cloud provider).      SSRF protect]] - `uses` [INFERRED]
- [[Return True when the browser tool will use a local browser backend.]] - `uses` [INFERRED]
- [[Return a normalized user-supplied CDP URL override, or empty string.      When `]] - `uses` [INFERRED]
- [[Return a short temp directory path suitable for Unix domain sockets.      macOS]] - `uses` [INFERRED]
- [[Return the configured browser command timeout from config.yaml.      Reads ``con]] - `uses` [INFERRED]
- [[Return the configured cloud browser provider, or None for local mode.      Reads]] - `uses` [INFERRED]
- [[Return whether the browser is allowed to navigate to privateinternal addresses.]] - `uses` [INFERRED]
- [[Run an agent-browser CLI command using our pre-created Browserbase session.]] - `uses` [INFERRED]
- [[Scroll the page.          Args         direction up or down         task_i]] - `uses` [INFERRED]
- [[Start recording if browser.record_sessions is enabled in config.]] - `uses` [INFERRED]
- [[Start the background cleanup thread if not already running._1]] - `uses` [INFERRED]
- [[Stop recording if one is active for this session.]] - `uses` [INFERRED]
- [[Stop the background cleanup thread._1]] - `uses` [INFERRED]
- [[Structure-aware truncation for snapshots.      Cuts at line boundaries so that a]] - `uses` [INFERRED]
- [[Take a screenshot of the current page and analyze it with vision AI.          Th]] - `uses` [INFERRED]
- [[Type text into an input field.          Args         ref Element reference (e.]] - `uses` [INFERRED]
- [[Update the last activity timestamp for a session.]] - `uses` [INFERRED]
- [[Use LLM to extract relevant content from a snapshot based on the user's task.]] - `uses` [INFERRED]
- [[base.py]] - `contains` [EXTRACTED]

#graphify/code #graphify/INFERRED #community/Community_33
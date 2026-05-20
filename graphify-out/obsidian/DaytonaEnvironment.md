---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tools/environments/daytona.py"
type: "code"
community: "Community 4"
location: "L23"
tags:
  - graphify/code
  - graphify/INFERRED
  - community/Community_4
---

# DaytonaEnvironment

## Connections
- [[.__init__()_218]] - `method` [EXTRACTED]
- [[._before_execute()_3]] - `method` [EXTRACTED]
- [[._daytona_bulk_upload()]] - `method` [EXTRACTED]
- [[._daytona_delete()]] - `method` [EXTRACTED]
- [[._daytona_upload()]] - `method` [EXTRACTED]
- [[._ensure_sandbox_ready()]] - `method` [EXTRACTED]
- [[._run_bash()_5]] - `method` [EXTRACTED]
- [[.cleanup()_7]] - `method` [EXTRACTED]
- [[Background thread worker that periodically cleans up inactive environments.]] - `uses` [INFERRED]
- [[Backward-compatible no-op after minisweagent_path.py removal.]] - `uses` [INFERRED]
- [[BaseEnvironment]] - `inherits` [EXTRACTED]
- [[BaseEnvironment_1]] - `uses` [INFERRED]
- [[CWD is handled by _wrap_command() in the command string, not as a kwarg.]] - `uses` [INFERRED]
- [[Check for sudo failure and add helpful message for messaging contexts.]] - `uses` [INFERRED]
- [[Check if all requirements for the terminal tool are met.]] - `uses` [INFERRED]
- [[Check if total disk usage exceeds warning threshold.]] - `uses` [INFERRED]
- [[Clean up ALL active environments. Use with caution.]] - `uses` [INFERRED]
- [[Clean up environments that have been inactive for longer than lifetime_seconds.]] - `uses` [INFERRED]
- [[Clear environment overrides for a task after rollout completes.      Called duri]] - `uses` [INFERRED]
- [[Create an execution environment for sandboxed command execution.          Args]] - `uses` [INFERRED]
- [[Daytona cloud sandbox execution backend.      Spawn-per-call via _ThreadedProces]] - `rationale_for` [EXTRACTED]
- [[DaytonaError surfaces directly as rc=1 (retry logic was removed).]] - `uses` [INFERRED]
- [[Delegate to consolidated guard (tirith + dangerous cmd) with CLI callback.]] - `uses` [INFERRED]
- [[Execute a command in the configured terminal environment.      Args         com]] - `uses` [INFERRED]
- [[Factory that creates a DaytonaEnvironment with a mocked SDK.]] - `uses` [INFERRED]
- [[FileSyncManager]] - `uses` [INFERRED]
- [[Get information about currently active environments.]] - `uses` [INFERRED]
- [[Get terminal environment configuration from environment variables.]] - `uses` [INFERRED]
- [[Manually clean up a specific environment by task_id.]] - `uses` [INFERRED]
- [[Parse an environment variable with converter, raising a clear error on bad val]] - `uses` [INFERRED]
- [[Patch the daytona SDK so DaytonaEnvironment can be imported without it.]] - `uses` [INFERRED]
- [[Prompt user for sudo password with timeout.          Returns the password if ent]] - `uses` [INFERRED]
- [[Provide a mock daytona SDK module and return it for assertions.]] - `uses` [INFERRED]
- [[Read one shell token, preserving quotesescapes, starting at start.]] - `uses` [INFERRED]
- [[Register a callback for dangerous command approval prompts (used by CLI).]] - `uses` [INFERRED]
- [[Register a callback for sudo password prompts (used by CLI).]] - `uses` [INFERRED]
- [[Register environment overrides for a specific taskrollout.      Called by Atrop]] - `uses` [INFERRED]
- [[Reject workdir values that don't look like a filesystem path.      Uses an allow]] - `uses` [INFERRED]
- [[Resolve direct vs managed Modal backend selection.]] - `uses` [INFERRED]
- [[Return True if the active environment for task_id is configured for     cross-tu]] - `uses` [INFERRED]
- [[Return True when token is a leading shell environment assignment.]] - `uses` [INFERRED]
- [[Return True when PTY mode would break stdin-driven commands.      Some CLIs chan]] - `uses` [INFERRED]
- [[Return a human-readable note when a non-zero exit code is non-erroneous.      Re]] - `uses` [INFERRED]
- [[Return a log-safe preview for possibly-invalid command values.]] - `uses` [INFERRED]
- [[Return the active BaseEnvironment for task_id, or None.]] - `uses` [INFERRED]
- [[Rewrite only real unquoted sudo command words, not plain text mentions.]] - `uses` [INFERRED]
- [[SDK native timeout is passed to sandbox.process.exec().]] - `uses` [INFERRED]
- [[SDK-level timeout surfaces as exit code 124 via _wait_for_process.]] - `uses` [INFERRED]
- [[Start the background cleanup thread if not already running.]] - `uses` [INFERRED]
- [[Stop cleanup thread and shut down all remaining sandboxes on exit.]] - `uses` [INFERRED]
- [[Stop the background cleanup thread.]] - `uses` [INFERRED]
- [[TestCleanup]] - `uses` [INFERRED]
- [[TestCwdResolution]] - `uses` [INFERRED]
- [[TestEnsureSandboxReady]] - `uses` [INFERRED]
- [[TestExecute]] - `uses` [INFERRED]
- [[TestInterrupt_1]] - `uses` [INFERRED]
- [[TestPersistence_2]] - `uses` [INFERRED]
- [[TestResourceConversion]] - `uses` [INFERRED]
- [[TestRetryExhausted]] - `uses` [INFERRED]
- [[Transform sudo commands to use -S flag if SUDO_PASSWORD is available.      This]] - `uses` [INFERRED]
- [[Unit tests for the Daytona cloud sandbox environment backend.]] - `uses` [INFERRED]
- [[daytona.py]] - `contains` [EXTRACTED]

#graphify/code #graphify/INFERRED #community/Community_4
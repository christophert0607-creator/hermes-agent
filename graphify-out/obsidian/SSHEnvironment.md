---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tools/environments/ssh.py"
type: "code"
community: "Community 4"
location: "L24"
tags:
  - graphify/code
  - graphify/INFERRED
  - community/Community_4
---

# SSHEnvironment

## Connections
- [[.__init__()_216]] - `method` [EXTRACTED]
- [[._before_execute()_2]] - `method` [EXTRACTED]
- [[._build_ssh_command()]] - `method` [EXTRACTED]
- [[._detect_remote_home()]] - `method` [EXTRACTED]
- [[._ensure_remote_dirs()]] - `method` [EXTRACTED]
- [[._establish_connection()]] - `method` [EXTRACTED]
- [[._run_bash()_4]] - `method` [EXTRACTED]
- [[._scp_upload()]] - `method` [EXTRACTED]
- [[._ssh_delete()]] - `method` [EXTRACTED]
- [[.cleanup()_5]] - `method` [EXTRACTED]
- [[Background thread worker that periodically cleans up inactive environments.]] - `uses` [INFERRED]
- [[Backward-compatible no-op after minisweagent_path.py removal.]] - `uses` [INFERRED]
- [[BaseEnvironment]] - `inherits` [EXTRACTED]
- [[BaseEnvironment_1]] - `uses` [INFERRED]
- [[Check for sudo failure and add helpful message for messaging contexts.]] - `uses` [INFERRED]
- [[Check if all requirements for the terminal tool are met.]] - `uses` [INFERRED]
- [[Check if total disk usage exceeds warning threshold.]] - `uses` [INFERRED]
- [[Clean up ALL active environments. Use with caution.]] - `uses` [INFERRED]
- [[Clean up environments that have been inactive for longer than lifetime_seconds.]] - `uses` [INFERRED]
- [[Clear environment overrides for a task after rollout completes.      Called duri]] - `uses` [INFERRED]
- [[Create an execution environment for sandboxed command execution.          Args]] - `uses` [INFERRED]
- [[Delegate to consolidated guard (tirith + dangerous cmd) with CLI callback.]] - `uses` [INFERRED]
- [[Execute a command in the configured terminal environment.      Args         com]] - `uses` [INFERRED]
- [[FileSyncManager]] - `uses` [INFERRED]
- [[Get information about currently active environments.]] - `uses` [INFERRED]
- [[Get terminal environment configuration from environment variables.]] - `uses` [INFERRED]
- [[Local baseline — no file sync, no network. Sets the floor.]] - `uses` [INFERRED]
- [[Manually clean up a specific environment by task_id.]] - `uses` [INFERRED]
- [[Measure sync cost when the rate-limit window has expired.          Sleep past th]] - `uses` [INFERRED]
- [[Parse an environment variable with converter, raising a clear error on bad val]] - `uses` [INFERRED]
- [[Per-backend env var overrides the global default.]] - `uses` [INFERRED]
- [[Prompt user for sudo password with timeout.          Returns the password if ent]] - `uses` [INFERRED]
- [[Rapid sequential commands within 5s window — no sync at all.]] - `uses` [INFERRED]
- [[Read one shell token, preserving quotesescapes, starting at start.]] - `uses` [INFERRED]
- [[Register a callback for dangerous command approval prompts (used by CLI).]] - `uses` [INFERRED]
- [[Register a callback for sudo password prompts (used by CLI).]] - `uses` [INFERRED]
- [[Register environment overrides for a specific taskrollout.      Called by Atrop]] - `uses` [INFERRED]
- [[Reject workdir values that don't look like a filesystem path.      Uses an allow]] - `uses` [INFERRED]
- [[Reproducible perf benchmark for file sync overhead.  Measures actual env.execute]] - `uses` [INFERRED]
- [[Resolve direct vs managed Modal backend selection.]] - `uses` [INFERRED]
- [[Return True if the active environment for task_id is configured for     cross-tu]] - `uses` [INFERRED]
- [[Return True when token is a leading shell environment assignment.]] - `uses` [INFERRED]
- [[Return True when PTY mode would break stdin-driven commands.      Some CLIs chan]] - `uses` [INFERRED]
- [[Return a human-readable note when a non-zero exit code is non-erroneous.      Re]] - `uses` [INFERRED]
- [[Return a log-safe preview for possibly-invalid command values.]] - `uses` [INFERRED]
- [[Return the active BaseEnvironment for task_id, or None.]] - `uses` [INFERRED]
- [[Rewrite only real unquoted sudo command words, not plain text mentions.]] - `uses` [INFERRED]
- [[Run command n times and return per-call wall-clock durations.]] - `uses` [INFERRED]
- [[Run commands on a remote machine over SSH.      Spawn-per-call every execute()]] - `rationale_for` [EXTRACTED]
- [[SSH persistent defaults to True (via TERMINAL_PERSISTENT_SHELL).]] - `uses` [INFERRED]
- [[SSH with FileSyncManager — mtime skip should make sync ~0ms.]] - `uses` [INFERRED]
- [[Sequential echo commands — measures per-command overhead including sync check.]] - `uses` [INFERRED]
- [[Start the background cleanup thread if not already running.]] - `uses` [INFERRED]
- [[Stop cleanup thread and shut down all remaining sandboxes on exit.]] - `uses` [INFERRED]
- [[Stop the background cleanup thread.]] - `uses` [INFERRED]
- [[TERMINAL_PERSISTENT_SHELL=false disables SSH persistent by default.]] - `uses` [INFERRED]
- [[TestBuildSSHCommand]] - `uses` [INFERRED]
- [[TestLocalPerf]] - `uses` [INFERRED]
- [[TestOneShotSSH]] - `uses` [INFERRED]
- [[TestPersistentSSH]] - `uses` [INFERRED]
- [[TestSSHPerf]] - `uses` [INFERRED]
- [[TestSSHPreflight]] - `uses` [INFERRED]
- [[TestTerminalToolConfig]] - `uses` [INFERRED]
- [[Tests for the SSH remote execution environment backend.]] - `uses` [INFERRED]
- [[Transform sudo commands to use -S flag if SUDO_PASSWORD is available.      This]] - `uses` [INFERRED]
- [[ssh.py]] - `contains` [EXTRACTED]

#graphify/code #graphify/INFERRED #community/Community_4
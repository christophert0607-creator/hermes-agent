---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tools/environments/docker.py"
type: "code"
community: "Community 4"
location: "L217"
tags:
  - graphify/code
  - graphify/INFERRED
  - community/Community_4
---

# DockerEnvironment

## Connections
- [[.__init__()_220]] - `method` [EXTRACTED]
- [[._build_init_env_args()]] - `method` [EXTRACTED]
- [[._run_bash()_6]] - `method` [EXTRACTED]
- [[.cleanup()_8]] - `method` [EXTRACTED]
- [[Agent runner that uses Hermes-Agent's built-in execution environments     and ou]] - `uses` [INFERRED]
- [[Background thread worker that periodically cleans up inactive environments.]] - `uses` [INFERRED]
- [[Backward-compatible no-op after minisweagent_path.py removal.]] - `uses` [INFERRED]
- [[BaseEnvironment]] - `inherits` [EXTRACTED]
- [[BaseEnvironment_1]] - `uses` [INFERRED]
- [[Check for sudo failure and add helpful message for messaging contexts.]] - `uses` [INFERRED]
- [[Check if all requirements for the terminal tool are met.]] - `uses` [INFERRED]
- [[Check if total disk usage exceeds warning threshold.]] - `uses` [INFERRED]
- [[Clean up ALL active environments. Use with caution.]] - `uses` [INFERRED]
- [[Clean up environments that have been inactive for longer than lifetime_seconds.]] - `uses` [INFERRED]
- [[Cleanup the execution environment.]] - `uses` [INFERRED]
- [[Clear environment overrides for a task after rollout completes.      Called duri]] - `uses` [INFERRED]
- [[Convert internal message format to Hermes trajectory format.                  Th]] - `uses` [INFERRED]
- [[Create an execution environment for sandboxed command execution.          Args]] - `uses` [INFERRED]
- [[Create an execution environment using Hermes-Agent's built-in backends.]] - `uses` [INFERRED]
- [[Create the execution environment.]] - `uses` [INFERRED]
- [[Delegate to consolidated guard (tirith + dangerous cmd) with CLI callback.]] - `uses` [INFERRED]
- [[Execute a command in the configured terminal environment.      Args         com]] - `uses` [INFERRED]
- [[Execute a command in the environment.                  Args             command]] - `uses` [INFERRED]
- [[Format tool definitions for the system message.]] - `uses` [INFERRED]
- [[Get information about currently active environments.]] - `uses` [INFERRED]
- [[Get terminal environment configuration from environment variables.]] - `uses` [INFERRED]
- [[Hardened Docker container execution with resource limits and persistence.      S]] - `rationale_for` [EXTRACTED]
- [[Initialize the Mini-SWE Runner.                  Args             model Model]] - `uses` [INFERRED]
- [[Manually clean up a specific environment by task_id.]] - `uses` [INFERRED]
- [[MiniSWERunner]] - `uses` [INFERRED]
- [[Parse an environment variable with converter, raising a clear error on bad val]] - `uses` [INFERRED]
- [[Prompt user for sudo password with timeout.          Returns the password if ent]] - `uses` [INFERRED]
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
- [[Run SWE tasks with Hermes trajectory format output.          Args         task]] - `uses` [INFERRED]
- [[Run a single task and return the result with trajectory.                  Args]] - `uses` [INFERRED]
- [[Run multiple tasks and save trajectories to a JSONL file.                  Args]] - `uses` [INFERRED]
- [[Start the background cleanup thread if not already running.]] - `uses` [INFERRED]
- [[Stop cleanup thread and shut down all remaining sandboxes on exit.]] - `uses` [INFERRED]
- [[Stop the background cleanup thread.]] - `uses` [INFERRED]
- [[Transform sudo commands to use -S flag if SUDO_PASSWORD is available.      This]] - `uses` [INFERRED]
- [[docker.py]] - `contains` [EXTRACTED]

#graphify/code #graphify/INFERRED #community/Community_4
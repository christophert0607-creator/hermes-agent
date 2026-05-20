---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tools/process_registry.py"
type: "code"
community: "Community 13"
location: "L91"
tags:
  - graphify/code
  - graphify/INFERRED
  - community/Community_13
---

# ProcessRegistry

## Connections
- [[.__init__()_211]] - `method` [EXTRACTED]
- [[._env_poller_loop()]] - `method` [EXTRACTED]
- [[._move_to_finished()]] - `method` [EXTRACTED]
- [[._prune_if_needed()]] - `method` [EXTRACTED]
- [[._pty_reader_loop()]] - `method` [EXTRACTED]
- [[._reader_loop()]] - `method` [EXTRACTED]
- [[._refresh_detached_session()]] - `method` [EXTRACTED]
- [[._write_checkpoint()]] - `method` [EXTRACTED]
- [[.close_stdin()]] - `method` [EXTRACTED]
- [[.get()_7]] - `method` [EXTRACTED]
- [[.has_active_for_session()]] - `method` [EXTRACTED]
- [[.has_active_processes()]] - `method` [EXTRACTED]
- [[.kill_all()]] - `method` [EXTRACTED]
- [[.kill_process()]] - `method` [EXTRACTED]
- [[.list_sessions()_4]] - `method` [EXTRACTED]
- [[.poll()_1]] - `method` [EXTRACTED]
- [[.read_log()]] - `method` [EXTRACTED]
- [[.recover_from_checkpoint()]] - `method` [EXTRACTED]
- [[.spawn_local()]] - `method` [EXTRACTED]
- [[.spawn_via_env()]] - `method` [EXTRACTED]
- [[.submit_stdin()]] - `method` [EXTRACTED]
- [[.wait()]] - `method` [EXTRACTED]
- [[.write_stdin()]] - `method` [EXTRACTED]
- [[Calling _move_to_finished twice must NOT enqueue two notifications.          Reg]] - `uses` [INFERRED]
- [[Create a fresh ProcessRegistry.]] - `uses` [INFERRED]
- [[Create a fresh ProcessRegistry._1]] - `uses` [INFERRED]
- [[Helper to create a ProcessSession for testing.]] - `uses` [INFERRED]
- [[In-memory registry of running and finished background processes.      Thread-saf]] - `rationale_for` [EXTRACTED]
- [[Long output is truncated to last 2000 chars.]] - `uses` [INFERRED]
- [[Multiple notify processes all push to the same queue.]] - `uses` [INFERRED]
- [[Nonzero exit codes are captured correctly.]] - `uses` [INFERRED]
- [[Old checkpoint entries without the field default to False.]] - `uses` [INFERRED]
- [[Poll a predicate until it returns truthy or the timeout elapses.]] - `uses` [INFERRED]
- [[Processes with notify_on_complete push to queue.]] - `uses` [INFERRED]
- [[Processes without notify_on_complete don't enqueue.]] - `uses` [INFERRED]
- [[Spawn a portable short-lived Python sleep process.]] - `uses` [INFERRED]
- [[TestActiveQueries]] - `uses` [INFERRED]
- [[TestCheckpoint]] - `uses` [INFERRED]
- [[TestCheckpointNotify]] - `uses` [INFERRED]
- [[TestCodeExecutionBlocked]] - `uses` [INFERRED]
- [[TestCompletionQueue]] - `uses` [INFERRED]
- [[TestGetAndPoll]] - `uses` [INFERRED]
- [[TestKillProcess]] - `uses` [INFERRED]
- [[TestListSessions]] - `uses` [INFERRED]
- [[TestProcessSessionField]] - `uses` [INFERRED]
- [[TestProcessToolHandler]] - `uses` [INFERRED]
- [[TestPruning]] - `uses` [INFERRED]
- [[TestReadLog]] - `uses` [INFERRED]
- [[TestSpawnEnvSanitization]] - `uses` [INFERRED]
- [[TestStdinHelpers]] - `uses` [INFERRED]
- [[TestTerminalSchema]] - `uses` [INFERRED]
- [[Tests for notify_on_complete background process feature.  Covers   - ProcessSes]] - `uses` [INFERRED]
- [[Tests for toolsprocess_registry.py — ProcessRegistry query methods, pruning, ch]] - `uses` [INFERRED]
- [[_handle_terminal passes notify_on_complete to terminal_tool.]] - `uses` [INFERRED]
- [[process_registry.py]] - `contains` [EXTRACTED]

#graphify/code #graphify/INFERRED #community/Community_13
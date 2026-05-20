---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tools/environments/file_sync.py"
type: "code"
community: "Community 4"
location: "L63"
tags:
  - graphify/code
  - graphify/INFERRED
  - community/Community_4
---

# FileSyncManager

## Connections
- [[.__init__()_219]] - `method` [EXTRACTED]
- [[.sync()]] - `method` [EXTRACTED]
- [[Background thread with its own event loop for async-safe Modal calls.]] - `uses` [INFERRED]
- [[Batch-delete remote files in one SSH call.]] - `uses` [INFERRED]
- [[Batch-delete remote files via SDK exec.]] - `uses` [INFERRED]
- [[Batch-delete remote files via exec.]] - `uses` [INFERRED]
- [[Bulk upload failure rolls back synced state so next sync retries.]] - `uses` [INFERRED]
- [[Convert registry references or snapshot ids into Modal image objects.      Inclu]] - `uses` [INFERRED]
- [[Create a FileSyncManager with test callbacks.]] - `uses` [INFERRED]
- [[Create a few temp files to use as sync sources.]] - `uses` [INFERRED]
- [[Create base ~.hermes directory tree on remote in one SSH call.]] - `uses` [INFERRED]
- [[Daytona cloud execution environment.  Uses the Daytona Python SDK to run command]] - `uses` [INFERRED]
- [[Daytona cloud sandbox execution backend.      Spawn-per-call via _ThreadedProces]] - `uses` [INFERRED]
- [[DaytonaEnvironment]] - `uses` [INFERRED]
- [[Detect the remote user's home directory.]] - `uses` [INFERRED]
- [[Ensure sandbox is ready, then sync files via FileSyncManager.]] - `uses` [INFERRED]
- [[Fail fast with a clear error when the SSH client is unavailable.]] - `uses` [INFERRED]
- [[File listed by get_files but deleted before _file_mtime_key reads it.]] - `uses` [INFERRED]
- [[Modal cloud execution environment using the native Modal SDK directly.  Uses ``S]] - `uses` [INFERRED]
- [[Modal cloud execution via native Modal sandboxes.      Spawn-per-call via _Threa]] - `uses` [INFERRED]
- [[ModalEnvironment]] - `uses` [INFERRED]
- [[Restart sandbox if it was stopped (e.g., by a previous interrupt).]] - `uses` [INFERRED]
- [[Return a _ThreadedProcessHandle wrapping a blocking Daytona SDK call.]] - `uses` [INFERRED]
- [[Return a _ThreadedProcessHandle wrapping an async Modal sandbox exec.]] - `uses` [INFERRED]
- [[Return a get_files_fn that maps local files to remote paths.]] - `uses` [INFERRED]
- [[SSH remote execution environment with ControlMaster connection persistence.]] - `uses` [INFERRED]
- [[SSHEnvironment]] - `uses` [INFERRED]
- [[Snapshot the filesystem (if persistent) then stop the sandbox.]] - `uses` [INFERRED]
- [[Spawn an SSH process that runs bash on the remote host.]] - `uses` [INFERRED]
- [[Sync files to remote via FileSyncManager (rate-limited internally).]] - `uses` [INFERRED]
- [[Sync files to sandbox via FileSyncManager (rate-limited internally).]] - `uses` [INFERRED]
- [[TestBulkUpload]] - `uses` [INFERRED]
- [[TestDeletion]] - `uses` [INFERRED]
- [[TestEdgeCases_7]] - `uses` [INFERRED]
- [[TestMtimeSkip]] - `uses` [INFERRED]
- [[TestRateLimiting_2]] - `uses` [INFERRED]
- [[TestTransactionalRollback]] - `uses` [INFERRED]
- [[Tests for FileSyncManager — mtime tracking, deletion detection, transactional ro]] - `uses` [INFERRED]
- [[Tests for the optional bulk_upload_fn callback.]] - `uses` [INFERRED]
- [[Tracks local file changes and syncs to a remote environment.      Backends insta]] - `rationale_for` [EXTRACTED]
- [[Upload a single file via Daytona SDK.]] - `uses` [INFERRED]
- [[Upload a single file via base64-over-exec.]] - `uses` [INFERRED]
- [[Upload a single file via scp over ControlMaster.]] - `uses` [INFERRED]
- [[Upload many files in a single HTTP call via Daytona SDK.          Uses ``sandbox]] - `uses` [INFERRED]
- [[When bulk_upload_fn is set, it's called instead of per-file upload_fn.]] - `uses` [INFERRED]
- [[Without bulk_upload_fn, per-file upload_fn is used (backwards compat).]] - `uses` [INFERRED]
- [[_AsyncWorker]] - `uses` [INFERRED]
- [[file_sync.py]] - `contains` [EXTRACTED]

#graphify/code #graphify/INFERRED #community/Community_4
---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tools/budget_config.py"
type: "code"
community: "Community 10"
location: "L24"
tags:
  - graphify/code
  - graphify/INFERRED
  - community/Community_10
---

# BudgetConfig

## Connections
- [[.resolve_threshold()]] - `method` [EXTRACTED]
- [[6 results of 42K chars each (252K total) — each under 100K default         thres]] - `uses` [INFERRED]
- [[Abstract base environment for hermes-agent Atropos integration.      Handles two]] - `uses` [INFERRED]
- [[Build a BudgetConfig from env config fields.]] - `uses` [INFERRED]
- [[Build the persisted-output replacement block.]] - `uses` [INFERRED]
- [[Configuration for hermes-agent Atropos environments.      Extends BaseEnvConfig]] - `uses` [INFERRED]
- [[Content is persisted verbatim — no JSON extraction.]] - `uses` [INFERRED]
- [[Convert a dataset item into the user message for the agent.          Args]] - `uses` [INFERRED]
- [[Determine if we should use ManagedServer (Phase 2) or direct server (Phase 1).]] - `uses` [INFERRED]
- [[Format a conversation's messages into a readable trajectory string         for w]] - `uses` [INFERRED]
- [[HermesAgentBaseEnv_1]] - `uses` [INFERRED]
- [[HermesAgentBaseEnv -- Abstract Base Environment for Hermes-Agent + Atropos  Prov]] - `uses` [INFERRED]
- [[HermesAgentEnvConfig_1]] - `uses` [INFERRED]
- [[Immutable budget constants for the 3-layer tool result persistence system.]] - `rationale_for` [EXTRACTED]
- [[Layer 2 persist oversized result into the sandbox, return preview + path.]] - `uses` [INFERRED]
- [[Layer 3 enforce aggregate budget across all tool results in a turn.      If tot]] - `uses` [INFERRED]
- [[Load dataset, initialize state.          Called once when the environment starts]] - `uses` [INFERRED]
- [[Log base metrics including tool errors to wandb.]] - `uses` [INFERRED]
- [[Override collect_trajectories to resolve toolsets once per group,         then d]] - `uses` [INFERRED]
- [[Override to show formatted trajectories with tool calls visible,         instead]] - `uses` [INFERRED]
- [[Periodic evaluation. Called every steps_per_eval steps.          Typical impleme]] - `uses` [INFERRED]
- [[Resolve toolsets for a group. Called once in collect_trajectories(),         the]] - `uses` [INFERRED]
- [[Return a heredoc delimiter that doesn't collide with content.]] - `uses` [INFERRED]
- [[Return the best temp-backed storage dir for this environment.]] - `uses` [INFERRED]
- [[Return the next item from the dataset for rollout.          Called by the base e]] - `uses` [INFERRED]
- [[Run a single rollout agent loop + reward computation.          This is called g]] - `uses` [INFERRED]
- [[Score the rollout. Has full access to         - item the original dataset item]] - `uses` [INFERRED]
- [[TestBuildPersistedMessage]] - `uses` [INFERRED]
- [[TestEnforceTurnBudget]] - `uses` [INFERRED]
- [[TestGeneratePreview]] - `uses` [INFERRED]
- [[TestHeredocMarker]] - `uses` [INFERRED]
- [[TestMaybePersistToolResult]] - `uses` [INFERRED]
- [[TestPerToolThresholds]] - `uses` [INFERRED]
- [[TestResolveStorageDir]] - `uses` [INFERRED]
- [[TestWriteToSandbox]] - `uses` [INFERRED]
- [[Tests for toolstool_result_storage.py -- 3-layer tool result persistence.]] - `uses` [INFERRED]
- [[Tool result persistence -- preserves large outputs instead of truncating.  Defen]] - `uses` [INFERRED]
- [[Truncate at last newline within max_chars. Returns (preview, has_more).]] - `uses` [INFERRED]
- [[Verify registry wiring for per-tool thresholds.]] - `uses` [INFERRED]
- [[When threshold=None, looks up from registry.]] - `uses` [INFERRED]
- [[Write content into the sandbox via env.execute(). Returns True on success.]] - `uses` [INFERRED]
- [[budget_config.py]] - `contains` [EXTRACTED]
- [[read_file has threshold=inf, should never be persisted.]] - `uses` [INFERRED]

#graphify/code #graphify/INFERRED #community/Community_10
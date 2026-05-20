---
source_file: "/home/tsukii0607/.hermes/hermes-agent/trajectory_compressor.py"
type: "code"
community: "Community 28"
location: "L55"
tags:
  - graphify/code
  - graphify/INFERRED
  - community/Community_28
---

# CompressionConfig

## Connections
- [[Configuration for trajectory compression.]] - `rationale_for` [EXTRACTED]
- [[Count tokens for a single entry (used in parallel processing).          Args]] - `uses` [INFERRED]
- [[Create a TrajectoryCompressor with mocked tokenizer and summarizer.]] - `uses` [INFERRED]
- [[Ensure no ZeroDivisionError with empty data.]] - `uses` [INFERRED]
- [[Initialize tokenizer in worker process.]] - `uses` [INFERRED]
- [[Load a dataset from HuggingFace.          Args         dataset_name HuggingFac]] - `uses` [INFERRED]
- [[Load all datasets, filter by token count, then randomly sample from combined poo]] - `uses` [INFERRED]
- [[Merge all JSONL files in a directory into a single JSONL file.          Args]] - `uses` [INFERRED]
- [[No ``provider`` key at all should also return default.]] - `uses` [INFERRED]
- [[Only specified sections override defaults.]] - `uses` [INFERRED]
- [[Run trajectory compression on the sampled data.          Args         input_dir]] - `uses` [INFERRED]
- [[Sample trajectories from HuggingFace datasets and run compression.          Args]] - `uses` [INFERRED]
- [[Save samples to JSONL files for trajectory compression.          Args         s]] - `uses` [INFERRED]
- [[TestAggregateMetrics]] - `uses` [INFERRED]
- [[TestCompressionConfig]] - `uses` [INFERRED]
- [[TestExtractTurnContent]] - `uses` [INFERRED]
- [[TestFindProtectedIndices]] - `uses` [INFERRED]
- [[TestGenerateSummary]] - `uses` [INFERRED]
- [[TestMCPAuthNullGuard]] - `uses` [INFERRED]
- [[TestTTSProviderNullGuard]] - `uses` [INFERRED]
- [[TestTokenCounting]] - `uses` [INFERRED]
- [[TestTrajectoryCompressorNullGuard]] - `uses` [INFERRED]
- [[TestTrajectoryMetrics]] - `uses` [INFERRED]
- [[TestWebBackendNullGuard]] - `uses` [INFERRED]
- [[Tests for config.get() null-coalescing in tool configuration.  YAML ``null`` val]] - `uses` [INFERRED]
- [[Tests for trajectory_compressor.py — config, metrics, and compression logic.]] - `uses` [INFERRED]
- [[YAML ``auth null`` in MCP server config should not raise.]] - `uses` [INFERRED]
- [[YAML ``summarization {base_url null}`` should keep default.]] - `uses` [INFERRED]
- [[YAML ``tts {provider null}`` should fall back to default.]] - `uses` [INFERRED]
- [[YAML ``web {backend null}`` should not raise AttributeError.]] - `uses` [INFERRED]
- [[base_url=None should not crash _detect_provider().]] - `uses` [INFERRED]
- [[main()_2]] - `calls` [INFERRED]
- [[toolsmcp_tool.py — MCPServerTask.__init__() auth config line]] - `uses` [INFERRED]
- [[trajectory_compressor.py]] - `contains` [EXTRACTED]
- [[trajectory_compressor.py — _detect_provider() and config loading]] - `uses` [INFERRED]

#graphify/code #graphify/INFERRED #community/Community_28
---
source_file: "/home/tsukii0607/.hermes/hermes-agent/tests/gateway/test_stream_consumer.py"
type: "rationale"
community: "Community 1"
location: "L186"
tags:
  - graphify/rationale
  - graphify/INFERRED
  - community/Community_1
---

# Verify that on_delta(None) finalizes the current message and starts a     new on

## Connections
- [[GatewayStreamConsumer]] - `uses` [INFERRED]
- [[StreamConsumerConfig]] - `uses` [INFERRED]
- [[TestSegmentBreakOnToolBoundary]] - `rationale_for` [EXTRACTED]

#graphify/rationale #graphify/INFERRED #community/Community_1
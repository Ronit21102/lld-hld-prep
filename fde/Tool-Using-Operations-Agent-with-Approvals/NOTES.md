# Tool-Using Operations Agent with Approvals

## Practice Prompt

Design an agent that investigates an operational alert, gathers evidence from tools, proposes a remediation, and waits for approval before changing production state.

## Resources

- [Human-in-the-Loop Guide](https://openai.github.io/openai-agents-python/human_in_the_loop/)
- [Agent Tracing Guide](https://developers.openai.com/api/docs/guides/agents-api/tracing)

## Customer Context & Requirements

- Which tools are read-only and which require approval?
- How do retries, idempotency, and interruption recovery work?
- What trace proves why the agent proposed each action?

## Capacity Estimation

- Users, requests, documents or records, data growth, latency target, and cost budget:

## High-Level Architecture

- Components, data flow, trust boundaries, and external dependencies:

## AI Workflow & Data Integration

- Model calls, retrieval, tools, structured outputs, data freshness, and failure paths:

## Evaluation, Safety & Acceptance Criteria

- Baseline, test set, quality metrics, security checks, and human review:

## Bottlenecks, Scaling & Operations

- Throughput, rate limits, queues, retries, observability, rollout, and rollback:

## Trade-offs

-

## Diagrams

-

## Reflections / Interview Talking Points

-

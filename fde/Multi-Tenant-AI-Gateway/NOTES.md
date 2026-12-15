# Multi-Tenant AI Gateway

## Practice Prompt

Design a gateway for several customer applications that routes model requests, enforces per-tenant budgets and rate limits, and handles provider failures.

## Resources

- [Rate Limits Guide](https://developers.openai.com/api/docs/guides/rate-limits)
- [Latency Optimization Guide](https://developers.openai.com/api/docs/guides/latency-optimization)

## Customer Context & Requirements

- How are tenant identity, quotas, and API credentials isolated?
- When should requests queue, retry, fall back, or fail fast?
- How are token usage, latency, and cost attributed per tenant?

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

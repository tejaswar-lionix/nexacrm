# LangGraph Agentic Orchestration & Prompt Firewall

- **Status**: Accepted
- **Date**: 2026-08-27
- **Deciders**: NexaCRM Principal Architecture Team

## Context & Problem Statement
NexaCRM requires enterprise reliability, strict compliance, high throughput, and seamless maintainability across the customer lifecycle.

## Decision Outcome
We orchestrate 10 specialized domain agents with a zero-trust prompt firewall that strips injections before LLM invocation.

## Consequences
- Positive: High cohesion, loose coupling, deterministic testability, zero vendor lock-in.
- Negative: Requires discipline in keeping tenant filters and permission checks uniform across all endpoints.

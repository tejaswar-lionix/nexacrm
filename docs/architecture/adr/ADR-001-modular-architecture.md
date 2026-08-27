# Modular Monolithic Architecture

- **Status**: Accepted
- **Date**: 2026-08-27
- **Deciders**: NexaCRM Principal Architecture Team

## Context & Problem Statement
NexaCRM requires enterprise reliability, strict compliance, high throughput, and seamless maintainability across the customer lifecycle.

## Decision Outcome
We adopt a modular monolith architecture with FastAPI, domain layers, and Next.js frontend to balance development velocity, code organization, and zero-latency in-process service calls.

## Consequences
- Positive: High cohesion, loose coupling, deterministic testability, zero vendor lock-in.
- Negative: Requires discipline in keeping tenant filters and permission checks uniform across all endpoints.

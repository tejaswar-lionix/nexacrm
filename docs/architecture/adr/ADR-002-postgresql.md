# PostgreSQL as Primary Unified Datastore

- **Status**: Accepted
- **Date**: 2026-08-27
- **Deciders**: NexaCRM Principal Architecture Team

## Context & Problem Statement
NexaCRM requires enterprise reliability, strict compliance, high throughput, and seamless maintainability across the customer lifecycle.

## Decision Outcome
PostgreSQL is selected for relational ACID transactions, JSONB document extensibility, and unified multi-tenant schema isolation.

## Consequences
- Positive: High cohesion, loose coupling, deterministic testability, zero vendor lock-in.
- Negative: Requires discipline in keeping tenant filters and permission checks uniform across all endpoints.

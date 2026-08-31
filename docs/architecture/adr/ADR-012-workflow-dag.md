# ADR-012 Workflow DAG Engine

## Context
Need visual workflow builder for non-devs.

## Decision
- Frontend: React Flow for DAG
- Backend: Celery + Redis + Postgres `workflows` table
- Execution: topological sort, parallel branches

## Diagram
```mermaid
graph LR
  Trigger --> Condition --> Action
  Condition -->|false| End
  Action --> Worker
```

## Consequences
+ Visual, auditable
- Need idempotency keys

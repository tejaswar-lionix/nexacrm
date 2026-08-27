# NexaCRM System Architecture & Component Interactions

## Architectural Topology
NexaCRM utilizes a modular monolithic topology designed for high-performance enterprise operations.

```mermaid
graph TD
    Client[Next.js 14 Web App] -->|HTTPS/WSS| Nginx[Nginx Reverse Proxy]
    Nginx -->|Proxy Pass| FastAPI[FastAPI Backend Application]
    FastAPI -->|JWT/RBAC Auth| Security[Security & Tenant Layer]
    Security -->|Filtered Queries| DB[(PostgreSQL 16 + pgvector)]
    FastAPI -->|Cache & Session| Redis[(Redis 7 Cluster)]
    FastAPI -->|Async Tasks| Celery[Celery Task Workers]
    FastAPI -->|Agent Graph| LangGraph[LangGraph AI Agent Engine]
    LangGraph -->|Tool Calling| DB
    LangGraph -->|LLM Inference| NVIDIA[NVIDIA NIM / Llama-3.1-70B]
```


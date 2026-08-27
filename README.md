# NexaCRM — Enterprise CRM & AI-Powered Business Automation Platform

NexaCRM is a modular, production-grade CRM platform engineered for high-growth enterprise software companies. It provides full customer lifecycle management with native AI orchestration, intelligent workflows, and robust multi-tenancy.

---

## 🌟 Key Capabilities
- **Unified Customer 360**: Complete holistic timeline of leads, contacts, deals, activities, tickets, and communications.
- **Configurable Sales Pipelines**: Multi-stage sales board with drag-and-drop Kanban transitions and automated stage probabilities.
- **AI Sales & Risk Intelligence**: Explainable lead qualification scoring, deal stalling detection, next-best-action recommendations.
- **RAG Company Knowledge**: Hybrid vector + full-text search over enterprise sales playbooks, SOPs, and product docs.
- **Visual Workflow Builder**: Multi-node trigger-condition-action workflow automation executed over Celery/Redis.
- **Enterprise Security**: Role-based access control (8 roles), strict tenant query isolation, prompt injection firewalls, PII sanitization.

---

## 🚀 Quick Start

### 1. Prerequisites
- Docker & Docker Compose
- Python 3.12+ / uv package manager
- Node.js 18+ & npm

### 2. Local Setup
```bash
git clone <repository_url> nexacrm
cd nexacrm
cp .env.example .env

# Launch entire stack via Docker Compose
docker compose up -d
```

### 3. Access Interfaces
- **Web App**: `http://localhost:3000`
- **Swagger API Docs**: `http://localhost:8000/docs`
- **Grafana Dashboard**: `http://localhost:3001`
- **MinIO Object Console**: `http://localhost:9001`

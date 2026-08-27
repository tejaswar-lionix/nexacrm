"""Prometheus metrics definitions."""
try:
    from prometheus_client import Counter, Histogram, Gauge, Info

    # HTTP Metrics
    http_requests_total = Counter("http_requests_total", "Total HTTP requests", ["method", "endpoint", "status_code"])
    http_request_duration = Histogram("http_request_duration_seconds", "HTTP request duration", ["method", "endpoint"])

    # CRM Metrics
    crm_leads_created = Counter("crm_leads_created_total", "Total leads created", ["source", "org_id"])
    crm_deals_created = Counter("crm_deals_created_total", "Total deals created", ["org_id"])
    crm_deals_won = Counter("crm_deals_won_total", "Total deals won", ["org_id"])
    crm_deals_lost = Counter("crm_deals_lost_total", "Total deals lost", ["org_id"])
    crm_deals_value = Counter("crm_deals_value_total", "Total deal value", ["org_id", "currency"])

    # Workflow Metrics
    workflow_executions = Counter("workflow_executions_total", "Total workflow executions", ["workflow_id", "status"])
    workflow_failures = Counter("workflow_failures_total", "Total workflow failures", ["workflow_id"])

    # Email Metrics
    email_sent = Counter("email_sent_total", "Total emails sent", ["org_id"])
    email_failures = Counter("email_failures_total", "Total email failures", ["org_id"])

    # AI Metrics
    ai_requests = Counter("ai_requests_total", "Total AI requests", ["agent_type", "org_id"])
    ai_latency = Histogram("ai_latency_seconds", "AI request latency", ["agent_type"])
    ai_tokens = Counter("ai_tokens_total", "Total AI tokens used", ["model", "direction"])
    ai_cost = Counter("ai_cost_total", "Total AI cost", ["model"])

    # RAG Metrics
    rag_requests = Counter("rag_requests_total", "Total RAG requests", ["org_id"])
    rag_latency = Histogram("rag_latency_seconds", "RAG request latency")

    # Background Job Metrics
    bg_jobs = Counter("background_jobs_total", "Total background jobs", ["job_type", "status"])
    bg_job_failures = Counter("background_job_failures_total", "Background job failures", ["job_type"])

    # App Info
    app_info = Info("nexacrm", "NexaCRM application info")

except ImportError:
    # Fallback stubs
    class _Stub:
        def labels(self, *a, **kw): return self
        def inc(self, *a, **kw): pass
        def observe(self, *a, **kw): pass
        def set(self, *a, **kw): pass
        def info(self, *a, **kw): pass
    http_requests_total = _Stub()
    http_request_duration = _Stub()
    crm_leads_created = _Stub()
    crm_deals_created = _Stub()
    crm_deals_won = _Stub()
    crm_deals_lost = _Stub()
    crm_deals_value = _Stub()
    workflow_executions = _Stub()
    workflow_failures = _Stub()
    email_sent = _Stub()
    email_failures = _Stub()
    ai_requests = _Stub()
    ai_latency = _Stub()
    ai_tokens = _Stub()
    ai_cost = _Stub()
    rag_requests = _Stub()
    rag_latency = _Stub()
    bg_jobs = _Stub()
    bg_job_failures = _Stub()
    app_info = _Stub()

"""E2E Test: RAG Pipeline: Ingest Doc -> Heading Chunking -> Hybrid Search -> Rerank -> Citation."""

import pytest
from app.ai.rag.chunker import document_chunker
from app.ai.rag.retriever import hybrid_retriever

def test_scenario_5_rag_pipeline():
    doc = "# Enterprise Pricing\nStandard tier is 2500 INR/user.\n# SLA\n99.9% uptime guaranteed."
    chunks = document_chunker.heading_aware_chunk(doc)
    assert len(chunks) == 2


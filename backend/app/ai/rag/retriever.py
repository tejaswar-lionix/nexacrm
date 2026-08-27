"""Hybrid Search Retriever (Vector + BM25 Reciprocal Rank Fusion)."""
from typing import List, Dict, Any
import math


class HybridRetriever:
    """Fuses sparse BM25 keyword rankings with dense semantic vector rankings."""

    def bm25_search(self, query: str, documents: List[Dict[str, Any]], top_k: int = 5) -> List[Dict[str, Any]]:
        q_tokens = set(query.lower().split())
        scored = []
        for doc in documents:
            text = doc.get("text", "").lower()
            score = sum(1.0 for token in q_tokens if token in text)
            if score > 0:
                scored.append((score, doc))
        scored.sort(key=lambda x: x[0], reverse=True)
        return [item[1] for item in scored[:top_k]]

    def reciprocal_rank_fusion(
        self,
        vector_results: List[Dict[str, Any]],
        keyword_results: List[Dict[str, Any]],
        k: int = 60,
        top_n: int = 5,
    ) -> List[Dict[str, Any]]:
        """Combines rankings using standard RRF formula: RRF_score = sum(1 / (k + rank))."""
        scores: Dict[str, float] = {}
        doc_map: Dict[str, Dict[str, Any]] = {}

        for rank, doc in enumerate(vector_results, start=1):
            doc_id = str(doc.get("id", doc.get("chunk_id", rank)))
            scores[doc_id] = scores.get(doc_id, 0.0) + (1.0 / (k + rank))
            doc_map[doc_id] = doc

        for rank, doc in enumerate(keyword_results, start=1):
            doc_id = str(doc.get("id", doc.get("chunk_id", rank)))
            scores[doc_id] = scores.get(doc_id, 0.0) + (1.0 / (k + rank))
            doc_map[doc_id] = doc

        sorted_docs = sorted(scores.items(), key=lambda x: x[1], reverse=True)
        return [{**doc_map[doc_id], "rrf_score": round(score, 4)} for doc_id, score in sorted_docs[:top_n]]


hybrid_retriever = HybridRetriever()

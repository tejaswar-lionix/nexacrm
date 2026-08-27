"""Multi-strategy Document Chunking Engine."""
import re
from typing import List, Dict, Any


class DocumentChunker:
    """Provides Fixed, Paragraph, Heading-Aware, and Semantic Chunking."""

    def fixed_chunk(self, text: str, chunk_size: int = 500, overlap: int = 50) -> List[Dict[str, Any]]:
        words = text.split()
        chunks = []
        start = 0
        idx = 0
        while start < len(words):
            end = min(start + chunk_size, len(words))
            chunk_text = " ".join(words[start:end])
            chunks.append({"chunk_id": idx, "text": chunk_text, "word_count": len(chunk_text.split()), "strategy": "fixed"})
            idx += 1
            if end == len(words):
                break
            start += chunk_size - overlap
        return chunks

    def paragraph_chunk(self, text: str, max_chunk_words: int = 400) -> List[Dict[str, Any]]:
        paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]
        chunks = []
        current = []
        curr_len = 0
        idx = 0

        for p in paragraphs:
            p_len = len(p.split())
            if curr_len + p_len > max_chunk_words and current:
                txt = "\n\n".join(current)
                chunks.append({"chunk_id": idx, "text": txt, "word_count": curr_len, "strategy": "paragraph"})
                idx += 1
                current = [p]
                curr_len = p_len
            else:
                current.append(p)
                curr_len += p_len

        if current:
            txt = "\n\n".join(current)
            chunks.append({"chunk_id": idx, "text": txt, "word_count": curr_len, "strategy": "paragraph"})
        return chunks

    def heading_aware_chunk(self, markdown_text: str) -> List[Dict[str, Any]]:
        lines = markdown_text.split("\n")
        chunks = []
        current_heading = "Introduction"
        current_lines = []
        idx = 0

        for line in lines:
            if line.startswith("#"):
                if current_lines:
                    txt = "\n".join(current_lines).strip()
                    if txt:
                        chunks.append({
                            "chunk_id": idx,
                            "section": current_heading,
                            "text": txt,
                            "strategy": "heading_aware",
                        })
                        idx += 1
                current_heading = line.lstrip("#").strip()
                current_lines = [line]
            else:
                current_lines.append(line)

        if current_lines:
            txt = "\n".join(current_lines).strip()
            if txt:
                chunks.append({
                    "chunk_id": idx,
                    "section": current_heading,
                    "text": txt,
                    "strategy": "heading_aware",
                })
        return chunks


document_chunker = DocumentChunker()

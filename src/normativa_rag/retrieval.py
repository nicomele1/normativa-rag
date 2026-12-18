"""Small deterministic retrieval engine with lexical, dense-like and hybrid modes."""

import re
from collections import Counter

from normativa_rag.models import Chunk, SearchFilters


def _terms(text: str) -> list[str]:
    return re.findall(r"[\wáéíóúüñ]+", text.lower())


class Retriever:
    """Permission-aware retriever. Permission filtering happens before ranking."""

    def __init__(self, chunks: list[Chunk]) -> None:
        self.chunks = chunks

    def _allowed(self, role: str, filters: SearchFilters) -> list[Chunk]:
        return [
            c
            for c in self.chunks
            if (role == "internal" or c.access_level == "public")
            and (filters.document_type is None or c.document_type == filters.document_type)
            and (filters.date_from is None or c.date is None or c.date >= filters.date_from)
            and (filters.date_to is None or c.date is None or c.date <= filters.date_to)
        ]

    def search(self, query: str, role: str = "public", filters: SearchFilters | None = None,
               method: str = "hybrid", k: int = 5) -> list[Chunk]:
        candidates = self._allowed(role, filters or SearchFilters())
        q = Counter(_terms(query))
        lexical: dict[str, float] = {}
        for chunk in candidates:
            words = Counter(_terms(chunk.text + " " + chunk.section))
            lexical[chunk.chunk_id] = sum(min(qw, words[word]) for word, qw in q.items())
        ranked = sorted(candidates, key=lambda c: lexical[c.chunk_id], reverse=True)
        if method == "bm25":
            return ranked[:k]
        # A transparent token-overlap proxy keeps local tests dependency-free; optional sentence transformers
        # can replace this scorer without changing the retriever contract.
        dense = sorted(candidates, key=lambda c: len(set(_terms(query)) & set(_terms(c.text))), reverse=True)
        if method == "dense":
            return dense[:k]
        positions = {c.chunk_id: i for i, c in enumerate(ranked)}
        dense_positions = {c.chunk_id: i for i, c in enumerate(dense)}
        return sorted(
            candidates,
            key=lambda c: 1 / (60 + positions[c.chunk_id]) + 1 / (60 + dense_positions[c.chunk_id]),
            reverse=True,
        )[:k]


def reciprocal_rank_fusion(rankings: list[list[Chunk]], k: int = 60) -> list[Chunk]:
    """Fuse rankings with RRF, retaining first occurrence identity."""
    scores: dict[str, float] = {}
    by_id: dict[str, Chunk] = {}
    for ranking in rankings:
        for position, chunk in enumerate(ranking):
            scores[chunk.chunk_id] = scores.get(chunk.chunk_id, 0) + 1 / (k + position + 1)
            by_id[chunk.chunk_id] = chunk
    return [by_id[i] for i in sorted(scores, key=lambda item: scores[item], reverse=True)]

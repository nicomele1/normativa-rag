# 0004 — Hybrid retrieval and reranking

## Context
Exact article references favor lexical search while paraphrases favor dense search.

## Options considered
Dense only; BM25 only; reciprocal-rank fusion with optional cross-encoder.

## Decision
Implement dense, BM25, RRF hybrid, and an optional multilingual reranker behind configuration.

## Consequences
More memory and latency, but measurable recovery of both exact and semantic queries.

"""Retrieval metrics used by offline evaluation and easy to unit-test."""

import math


def recall_at_k(retrieved: list[str], relevant: set[str], k: int) -> float:
    """Fraction of relevant ids appearing in the first k results."""
    return len(set(retrieved[:k]) & relevant) / len(relevant) if relevant else 1.0


def reciprocal_rank(retrieved: list[str], relevant: set[str]) -> float:
    """Return reciprocal rank of the first relevant result."""
    for index, item in enumerate(retrieved, start=1):
        if item in relevant:
            return 1 / index
    return 0.0


def ndcg_at_k(retrieved: list[str], relevant: set[str], k: int) -> float:
    """Compute binary nDCG at k."""
    gains = [1 if item in relevant else 0 for item in retrieved[:k]]
    dcg = sum(gain / math.log2(index + 2) for index, gain in enumerate(gains))
    ideal = sum(1 / math.log2(index + 2) for index in range(min(k, len(relevant))))
    return dcg / ideal if ideal else 1.0

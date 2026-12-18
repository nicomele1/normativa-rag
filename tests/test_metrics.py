from evals.metrics import ndcg_at_k, recall_at_k, reciprocal_rank


def test_retrieval_metrics() -> None:
    result = ["a", "b", "c"]
    assert recall_at_k(result, {"b"}, 2) == 1
    assert reciprocal_rank(result, {"b"}) == 0.5
    assert ndcg_at_k(result, {"b"}, 3) > 0

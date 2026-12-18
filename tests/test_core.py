from normativa_rag.actuarial import compute_annuity_reserve
from normativa_rag.chunking import structure_chunks
from normativa_rag.models import Chunk
from normativa_rag.retrieval import Retriever
from normativa_rag.tools import ToolRegistry


def test_structure_chunking_and_public_filter() -> None:
    chunks = structure_chunks("d", "T", "Artículo 1. Reservas.\nArtículo 2. Otra regla.")
    chunks[1].access_level = "internal"
    found = Retriever(chunks).search("reservas", role="public")
    assert len(found) == 1 and found[0].chunk_id == "d-1"


def test_reserve_hand_computable_positive() -> None:
    result = compute_annuity_reserve(84, "F", 1000, 0.0, 0.0)
    assert result.reserve == 12000


def test_sql_is_allowlisted() -> None:
    registry = ToolRegistry(Retriever([Chunk(chunk_id="x", document_id="x", title="x", text="x")]))
    assert registry.sql_query("consulta SMMLV")[0]["smmlv"] == 1160000

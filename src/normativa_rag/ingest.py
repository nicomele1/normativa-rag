"""PDF ingestion helpers with optional PyMuPDF and content-hash idempotency."""

import hashlib
from pathlib import Path

from normativa_rag.chunking import structure_chunks
from normativa_rag.models import Chunk


def content_hash(path: Path) -> str:
    """Return a stable SHA-256 hash for a source file."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def parse_pdf(path: Path, document_id: str, title: str) -> list[Chunk]:
    """Extract text and page metadata from a PDF; dependency is optional until ingestion."""
    try:
        import fitz
    except ImportError as exc:
        raise RuntimeError("Install the retrieval extra to parse PDFs") from exc
    chunks: list[Chunk] = []
    document = fitz.open(path)
    for page_number, page in enumerate(document, start=1):
        chunks.extend(structure_chunks(document_id, title, page.get_text("text"), page_number))
    return chunks

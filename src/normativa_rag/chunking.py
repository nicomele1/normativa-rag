"""Structure-aware and fixed-size chunking."""

import re

from normativa_rag.models import Chunk


def structure_chunks(document_id: str, title: str, text: str, page: int = 1) -> list[Chunk]:
    """Split legal text at article headings, preserving the detected section path."""
    parts = re.split(r"(?=(?:Artículo|ARTÍCULO)\s+\d+[A-Za-zº.-]*)", text)
    result: list[Chunk] = []
    for index, part in enumerate(p.strip() for p in parts if p.strip()):
        heading = part.splitlines()[0][:160]
        result.append(Chunk(chunk_id=f"{document_id}-{index+1}", document_id=document_id, title=title, text=part, section=heading, page=page))
    return result


def fixed_chunks(document_id: str, title: str, text: str, size: int = 900, overlap: int = 120) -> list[Chunk]:
    """Naive character-window baseline for evaluation."""
    if overlap >= size:
        raise ValueError("overlap must be smaller than size")
    result: list[Chunk] = []
    start, index = 0, 1
    while start < len(text):
        result.append(Chunk(chunk_id=f"{document_id}-{index}", document_id=document_id, title=title, text=text[start:start + size]))
        start += size - overlap
        index += 1
    return result

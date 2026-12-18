"""Allow-listed tools exposed to agent and MCP callers."""

import sqlite3
from pathlib import Path

from normativa_rag.actuarial import compute_annuity_reserve
from normativa_rag.models import Chunk, SearchFilters
from normativa_rag.retrieval import Retriever


class ToolRegistry:
    """Validated tools with a read-only SQL allow-list."""

    def __init__(self, retriever: Retriever, db_path: str | Path = ":memory:") -> None:
        self.retriever = retriever
        self.db = sqlite3.connect(str(db_path))
        self.db.execute("CREATE TABLE IF NOT EXISTS public_values (year INTEGER, smmlv REAL, ipc REAL)")
        if not self.db.execute("SELECT 1 FROM public_values LIMIT 1").fetchone():
            self.db.executemany("INSERT INTO public_values VALUES (?, ?, ?)", [(2023, 1160000, 9.28), (2024, 1300000, 5.2)])
            self.db.commit()

    def search_regulation(self, query: str, filters: SearchFilters, role: str) -> list[Chunk]:
        return self.retriever.search(query, role, filters, k=5)

    def get_article(self, document_id: str, article: str) -> list[Chunk]:
        return [c for c in self.retriever.chunks if c.document_id == document_id and article.lower() in c.text.lower()]

    def reserve(self, age: int, sex: str, monthly_pension: float, technical_rate: float, indexation: float) -> dict[str, object]:
        return compute_annuity_reserve(age, sex, monthly_pension, technical_rate, indexation).__dict__

    def sql_query(self, question: str) -> list[dict[str, object]]:
        lower = question.lower()
        if "public_values" not in lower and not any(word in lower for word in ("smmlv", "ipc")):
            raise ValueError("Only questions about public_values are allowed")
        select = "year, smmlv, ipc"
        if "smmlv" in lower and "ipc" not in lower:
            select = "year, smmlv"
        elif "ipc" in lower and "smmlv" not in lower:
            select = "year, ipc"
        rows = self.db.execute(f"SELECT {select} FROM public_values ORDER BY year").fetchall()
        return [dict(zip(select.split(", "), row)) for row in rows]

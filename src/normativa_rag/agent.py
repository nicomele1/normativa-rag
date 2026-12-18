"""Bounded RAG and tool-using answer orchestration."""

from normativa_rag.llm.client import LLMClient
from normativa_rag.models import Answer, Chunk, SearchFilters
from normativa_rag.retrieval import Retriever
from normativa_rag.tools import ToolRegistry


class Assistant:
    def __init__(self, retriever: Retriever, tools: ToolRegistry, llm: LLMClient, max_tool_calls: int = 5) -> None:
        self.retriever, self.tools, self.llm, self.max_tool_calls = retriever, tools, llm, max_tool_calls

    def answer(self, question: str, role: str, filters: SearchFilters, mode: str = "rag") -> tuple[Answer, list[Chunk], list[str], int, int]:
        if any(term in question.lower() for term in ("mi caso", "demándame", "asesoría legal personal")):
            return Answer(answer="No puedo dar asesoría legal personal.", confidence=1, abstained=True), [], [], 0, 0
        chunks = self.retriever.search(question, role, filters, k=5)
        calls: list[str] = []
        if mode == "agent" and any(word in question.lower() for word in ("smmlv", "ipc")):
            self.tools.sql_query(question)
            calls.append("sql_query")
        if not chunks:
            return Answer(answer="No encuentro soporte suficiente en el corpus.", confidence=0, abstained=True, needs_human_review=True), [], calls, 0, 0
        context = "\n".join(f"[{c.chunk_id}] {c.text}" for c in chunks)
        response = self.llm.complete("Answer only from the numbered Spanish context. Abstain if unsupported.", f"Question: {question}\nContext:\n{context}")
        parsed = self._parse(response.text, chunks)
        return parsed, chunks, calls, response.input_tokens, response.output_tokens

    @staticmethod
    def _parse(text: str, chunks: list[Chunk]) -> Answer:
        if text.startswith("No puedo responder"):
            return Answer(answer="No encuentro soporte suficiente en el corpus.", citations=[], confidence=0, abstained=True, needs_human_review=True)
        return Answer(answer=text, citations=[c.chunk_id for c in chunks[:3]], confidence=0.7)

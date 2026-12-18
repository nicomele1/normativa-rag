"""FastAPI application and minimal HTML UI."""

import time
from fastapi import FastAPI
from fastapi.responses import HTMLResponse

from normativa_rag.agent import Assistant
from normativa_rag.config import get_settings
from normativa_rag.llm.client import build_client
from normativa_rag.logging_config import configure_logging
from normativa_rag.observability import span
from normativa_rag.models import AskRequest, AskResponse, Chunk, Citation
from normativa_rag.retrieval import Retriever
from normativa_rag.tools import ToolRegistry

configure_logging()
SAMPLE = [Chunk(chunk_id="fixture-1", document_id="fixture", title="Memoria sintética", text="El artículo 1 establece que las reservas deben documentarse con supuestos verificables.", section="Artículo 1", page=1)]
settings = get_settings()
retriever = Retriever(SAMPLE)
tools = ToolRegistry(retriever)
assistant = Assistant(retriever, tools, build_client(settings), settings.max_tool_calls)
app = FastAPI(title="Normativa RAG")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "index_version": settings.index_version}


@app.get("/", response_class=HTMLResponse)
def ui() -> str:
    return "<html><body><h1>Normativa RAG</h1><form method='post' action='/ask'><input name='question' placeholder='Pregunta en español'><button>Consultar</button></form></body></html>"


@app.post("/ask", response_model=AskResponse)
def ask(request: AskRequest) -> AskResponse:
    started = time.perf_counter()
    with span("ask"):
        answer, chunks, calls, input_tokens, output_tokens = assistant.answer(request.question, request.role, request.filters, request.mode)
    citations = [Citation(chunk_id=c.chunk_id, document=c.title, section=c.section, page=c.page) for c in chunks if c.chunk_id in answer.citations]
    return AskResponse(answer=answer, citations=citations, tool_calls=calls, latency_ms=(time.perf_counter() - started) * 1000, input_tokens=input_tokens, output_tokens=output_tokens, prompt_version=settings.prompt_version, model_version=settings.openai_model, index_version=settings.index_version)


@app.get("/sources/{chunk_id}")
def source(chunk_id: str) -> Chunk:
    for chunk in retriever.chunks:
        if chunk.chunk_id == chunk_id:
            return chunk
    from fastapi import HTTPException
    raise HTTPException(404, "chunk not found")


def run() -> None:
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

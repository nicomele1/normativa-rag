# Normativa RAG

Normativa RAG is a small, permissions-aware Spanish regulatory assistant for an actuarial or compliance team. It combines cited retrieval with bounded tools: exact article lookup, a transparent annuity-reserve calculation, and read-only SQL for public SMMLV/IPC data.

## Architecture

```mermaid
flowchart LR
  UI[FastAPI UI/API] --> A[Bounded RAG or agent]
  A --> R[Permission-aware hybrid retriever]
  R --> I[(LanceDB + BM25)]
  A --> T[Allow-listed tools]
  T --> C[Actuarial calculator / SQL]
  A --> L[Provider-neutral LLM]
```

The repository includes synthetic fixture content so tests work without downloaded documents. Official documents are candidates in `data/SOURCES.md`; download and verify them manually before relying on their content. Internal memos are explicitly synthetic and permission restricted.

## Run locally

```bash
uv sync --extra dev
uv run uvicorn normativa_rag.api:app --reload
curl -X POST http://localhost:8000/ask -H 'content-type: application/json' -d '{"question":"¿Qué debe documentar el equipo actuarial?"}'
```

Run checks with `uv run ruff check .`, `uv run ruff format --check .`, `uv run mypy src`, and `uv run pytest`.

## Evaluation

`evals/golden.jsonl` is deliberately marked `verified: false` until Nicolás checks every reference against the official source. The runner writes timestamped JSON and Markdown reports with retrieval, groundedness, latency and cost fields. The current checked-in baseline is not a claim of production accuracy; it records `0.0` until the corpus and questions are verified. See [failure modes](docs/failure_modes.md), [TODO](docs/TODO.md), and the [ADRs](docs/adr/0001-embedding-model.md).

## When not to use an LLM

Use SQL for exact tabular values, the calculator for deterministic actuarial arithmetic, and direct official-document lookup for a legally dispositive citation. This assistant is not legal advice, does not replace an actuary, and abstains when evidence is missing.

## Deployment

`docker compose up --build` runs the API locally. `render.yaml` describes a free Render service; connect the repository, configure the provider API key as a secret, and run ingestion as a separate build/job step. For Azure Container Apps, build and push the Docker image to ACR, create a Container App with port 8000, set the secret environment variables, and attach persistent storage for the index. Exact production setup remains in `docs/TODO.md`.

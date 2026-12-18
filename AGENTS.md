# Project conventions

- Target Python 3.11+ and use `uv` for dependency management.
- Use a `src/` layout with the `normativa_rag` package.
- Use full type hints; `mypy --strict`, `ruff check`, and `ruff format --check` must pass before each commit.
- Every module has unit tests with pytest. Mock every LLM call in tests.
- All LLM access goes through `llm/client.py`, a provider-agnostic interface with OpenAI and Anthropic implementations selected by configuration. The default provider is OpenAI.
- Read API keys from environment variables. Never commit secrets, downloaded PDFs, or large artifacts.
- Make small, meaningful commits after each milestone using conventional commit messages.
- Code, docstrings, and README are in English. Corpus documents and evaluation questions are in Spanish.
- Record decisions in `docs/adr/NNNN-title.md` with context, options considered, decision, and consequences.
- If an external URL or credential blocks work, record exact manual steps in `docs/TODO.md` and continue with a local fixture or mock.


# TODO and manual verification

- [ ] Download and hand-check the official source URLs in `data/SOURCES.md`; network access and legal-document URLs can change.
- [ ] Install optional retrieval dependencies and run `python scripts/download_corpus.py` to build the local index.
- [ ] Provide `OPENAI_API_KEY` or `ANTHROPIC_API_KEY` only for live evaluation; tests use mocked LLMs.
- [ ] Flip each `verified` field in `evals/golden.jsonl` only after checking the cited official document by hand.
- [ ] Configure OTLP and deployment secrets before production use.

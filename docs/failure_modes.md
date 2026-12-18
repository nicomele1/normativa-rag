# Failure modes

The checked-in baseline is intentionally conservative because the official corpus and golden references require human verification. Expected failure classes are:

| Layer | Failure | Mitigation |
|---|---|---|
| Chunking | A PDF has no detectable article headings | Fixed-size baseline and page metadata |
| Retrieval | Exact article numbers dominate semantic evidence | Hybrid RRF and optional reranker |
| Generation | Context does not support a claim | Structured abstention and citations |
| Judge | Automated judge disagrees with domain reviewer | 15 human labels and Cohen's kappa |

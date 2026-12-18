# 0001 — Embedding model

## Context
The corpus is Spanish and includes legal terminology.

## Options considered
Hosted embeddings; multilingual local embeddings; monolingual Spanish embeddings.

## Decision
Use `intfloat/multilingual-e5-small` locally with explicit `query: ` and `passage: ` prefixes.

## Consequences
Reproducible and privacy-friendly, with modest quality and a first-download cost.

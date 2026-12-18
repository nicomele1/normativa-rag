# 0002 — Vector store

## Context
The prototype needs a local, inspectable index.

## Options considered
Pinecone; PostgreSQL/pgvector; LanceDB.

## Decision
Use LanceDB when optional retrieval dependencies are installed, with a small in-memory adapter for tests.

## Consequences
Simple local deployment; production scale and backups require later work.

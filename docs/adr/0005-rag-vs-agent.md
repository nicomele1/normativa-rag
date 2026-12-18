# 0005 — RAG and agent modes

## Context
Some questions need cited regulation, others exact computation or SQL.

## Options considered
Plain RAG for everything; unrestricted agent; bounded RAG plus bounded tools.

## Decision
Expose both modes. Tools are allow-listed, validated, capped, timed, and auditable.

## Consequences
Clearer failure boundaries; tool orchestration adds implementation and testing cost.

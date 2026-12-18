# 0003 — Structure-aware chunking

## Context
Legal citations depend on article and section boundaries.

## Options considered
Fixed characters only; structure-aware splitting; sentence-only splitting.

## Decision
Preserve Título/Capítulo/Artículo paths and use recursive overlapping fallback. Keep fixed-size as an evaluation baseline.

## Consequences
Better citations and a more complex parser; imperfect PDFs still have a robust fallback.

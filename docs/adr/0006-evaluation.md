# 0006 — Evaluation design

## Context
Trust requires retrieval and answer metrics, not only demo quality.

## Options considered
Manual spot checks; automated golden set; automated set plus human judge validation.

## Decision
Use Spanish golden questions, recall/MRR/nDCG, groundedness and citation metrics, plus 15 human labels and Cohen's kappa.

## Consequences
Failures become reproducible; golden references must be verified by the domain owner.

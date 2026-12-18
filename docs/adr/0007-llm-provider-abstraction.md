# 0007 — Provider abstraction

## Context
The application must support OpenAI and Anthropic without spreading SDK calls through business logic.

## Options considered
Direct SDK calls; one provider only; protocol plus adapters.

## Decision
Use one typed `LLMClient` protocol and lazy provider adapters selected by environment configuration.

## Consequences
Mockable tests and portability; provider-specific features require adapter extensions.

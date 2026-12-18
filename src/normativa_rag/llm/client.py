"""Single boundary for all LLM access, with deterministic test-friendly fallback."""

from dataclasses import dataclass
from typing import Protocol

from normativa_rag.config import Settings


@dataclass(frozen=True)
class LLMResponse:
    """Text and lightweight usage metadata returned by a provider."""

    text: str
    input_tokens: int = 0
    output_tokens: int = 0


class LLMClient(Protocol):
    """Provider-neutral completion interface."""

    def complete(self, system: str, user: str) -> LLMResponse: ...


class MockLLMClient:
    """Safe local client used when no credential is configured and by tests."""

    def complete(self, system: str, user: str) -> LLMResponse:
        return LLMResponse("No puedo responder de forma fundamentada con el contexto disponible.")


class OpenAIClient:
    """Lazy OpenAI adapter; import and network access happen only on a real call."""

    def __init__(self, api_key: str, model: str) -> None:
        self.api_key, self.model = api_key, model

    def complete(self, system: str, user: str) -> LLMResponse:
        from openai import OpenAI

        response = OpenAI(api_key=self.api_key).chat.completions.create(
            model=self.model, messages=[{"role": "system", "content": system}, {"role": "user", "content": user}]
        )
        text = response.choices[0].message.content or ""
        usage = response.usage
        return LLMResponse(text, usage.prompt_tokens if usage else 0, usage.completion_tokens if usage else 0)


class AnthropicClient:
    """Lazy Anthropic adapter."""

    def __init__(self, api_key: str, model: str) -> None:
        self.api_key, self.model = api_key, model

    def complete(self, system: str, user: str) -> LLMResponse:
        from anthropic import Anthropic

        response = Anthropic(api_key=self.api_key).messages.create(
            model=self.model, max_tokens=1200, system=system, messages=[{"role": "user", "content": user}]
        )
        text = "".join(block.text for block in response.content if hasattr(block, "text"))
        return LLMResponse(text, response.usage.input_tokens, response.usage.output_tokens)


def build_client(settings: Settings) -> LLMClient:
    """Select the configured provider, falling back safely when credentials are absent."""
    if settings.llm_provider == "anthropic" and settings.anthropic_api_key:
        return AnthropicClient(settings.anthropic_api_key, settings.anthropic_model)
    if settings.llm_provider == "openai" and settings.openai_api_key:
        return OpenAIClient(settings.openai_api_key, settings.openai_model)
    return MockLLMClient()

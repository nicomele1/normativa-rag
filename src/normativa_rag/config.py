"""Typed application configuration."""

from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Settings loaded from environment variables and an optional .env file."""

    model_config = SettingsConfigDict(env_file=".env", env_prefix="", extra="ignore")

    llm_provider: str = "openai"
    openai_api_key: str | None = None
    anthropic_api_key: str | None = None
    openai_model: str = "gpt-4o-mini"
    anthropic_model: str = "claude-3-5-haiku-latest"
    embedding_model: str = "intfloat/multilingual-e5-small"
    chunk_size: int = 900
    chunk_overlap: int = 120
    enable_reranker: bool = False
    max_tool_calls: int = 5
    index_version: str = "local-fixture-v1"
    prompt_version: str = "v1"


@lru_cache
def get_settings() -> Settings:
    """Return one immutable-by-convention settings instance per process."""
    return Settings()

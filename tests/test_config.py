from normativa_rag.config import Settings


def test_defaults_are_safe() -> None:
    settings = Settings()
    assert settings.llm_provider == "openai"
    assert settings.embedding_model == "intfloat/multilingual-e5-small"

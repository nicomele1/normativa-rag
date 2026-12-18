from normativa_rag.llm.client import MockLLMClient, build_client
from normativa_rag.config import Settings


def test_missing_credentials_use_mock() -> None:
    assert isinstance(build_client(Settings(openai_api_key=None)), MockLLMClient)

"""Tests for model initialization."""

from unittest.mock import patch

from config.settings import Settings
from models.llm_factory import create_llm


@patch("models.llm_factory.init_chat_model")
def test_create_groq_llm(mock_init) -> None:
    settings = Settings(
        provider="groq",
        model="openai/gpt-oss-20b",
        groq_api_key="test",
    )
    create_llm(settings)
    mock_init.assert_called_once_with(
        "openai/gpt-oss-20b",
        model_provider="groq",
        temperature=0,
        max_retries=2,
    )

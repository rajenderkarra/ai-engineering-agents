"""LLM provider initialization."""

from typing import Any

from langchain.chat_models import init_chat_model

from config.settings import Settings


def create_llm(settings: Settings | None = None) -> Any:
    """Create a chat model for the configured provider."""
    resolved = settings or Settings.from_env()
    return init_chat_model(
        resolved.model,
        model_provider=resolved.provider,
        temperature=0,
        max_retries=2,
    )

"""Environment-based application settings."""

import os
from dataclasses import dataclass

from dotenv import load_dotenv


class ConfigurationError(ValueError):
    """Raised when required runtime configuration is missing or invalid."""


@dataclass(frozen=True, slots=True)
class Settings:
    """Validated settings loaded from environment variables."""

    provider: str
    model: str
    groq_api_key: str | None = None
    openai_api_key: str | None = None
    tavily_api_key: str | None = None

    @classmethod
    def from_env(cls) -> "Settings":
        """Load and validate settings from .env and process environment."""
        load_dotenv()
        provider = os.getenv("LLM_PROVIDER", "groq").strip().lower()
        if provider not in {"groq", "openai"}:
            raise ConfigurationError("LLM_PROVIDER must be either 'groq' or 'openai'.")

        groq_key = os.getenv("GROQ_API_KEY") or None
        openai_key = os.getenv("OPENAI_API_KEY") or None

        if provider == "groq":
            model = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")
            if not groq_key:
                raise ConfigurationError(
                    "GROQ_API_KEY is required when LLM_PROVIDER=groq."
                )
        else:
            model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
            if not openai_key:
                raise ConfigurationError(
                    "OPENAI_API_KEY is required when LLM_PROVIDER=openai."
                )

        return cls(
            provider=provider,
            model=model,
            groq_api_key=groq_key,
            openai_api_key=openai_key,
            tavily_api_key=os.getenv("TAVILY_API_KEY") or None,
        )

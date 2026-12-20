"""Tests for environment configuration."""

import pytest

from config.settings import ConfigurationError, Settings


def test_groq_defaults(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("LLM_PROVIDER", "groq")
    monkeypatch.setenv("GROQ_API_KEY", "test-groq")
    monkeypatch.delenv("GROQ_MODEL", raising=False)
    settings = Settings.from_env()
    assert settings.provider == "groq"
    assert settings.model == "openai/gpt-oss-20b"


def test_openai_configuration(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("LLM_PROVIDER", "openai")
    monkeypatch.setenv("OPENAI_API_KEY", "test-openai")
    monkeypatch.setenv("OPENAI_MODEL", "gpt-4o-mini")
    settings = Settings.from_env()
    assert settings.provider == "openai"
    assert settings.openai_api_key == "test-openai"


def test_missing_groq_key(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("config.settings.load_dotenv", lambda: None)
    monkeypatch.setenv("LLM_PROVIDER", "groq")
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    with pytest.raises(ConfigurationError, match="GROQ_API_KEY"):
        Settings.from_env()


def test_invalid_provider(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("LLM_PROVIDER", "anthropic")
    with pytest.raises(ConfigurationError, match="LLM_PROVIDER"):
        Settings.from_env()

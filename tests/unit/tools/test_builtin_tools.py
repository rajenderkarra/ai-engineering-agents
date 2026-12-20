"""Tests for built-in tool creation."""

import pytest

from tools.builtin_tools import create_tavily_search


def test_tavily_requires_api_key() -> None:
    with pytest.raises(ValueError, match="TAVILY_API_KEY"):
        create_tavily_search(None)


def test_tavily_creates_search_tool() -> None:
    tool = create_tavily_search("test-key")
    assert tool.name == "tavily_search"

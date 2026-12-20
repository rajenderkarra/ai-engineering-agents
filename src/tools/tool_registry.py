"""Small registry for inspecting and grouping tools."""

from collections.abc import Iterable
from typing import Any


def tool_names(tools: Iterable[Any]) -> list[str]:
    """Return the names exposed by a collection of LangChain tools."""
    return [tool.name for tool in tools]

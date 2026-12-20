"""Tests for tool registry helpers."""

from tools.tool_registry import tool_names


class NamedTool:
    name = "named_tool"


def test_tool_names() -> None:
    assert tool_names([NamedTool(), NamedTool()]) == [
        "named_tool",
        "named_tool",
    ]

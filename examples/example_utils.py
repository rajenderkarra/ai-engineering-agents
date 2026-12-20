"""Shared small presentation helpers for examples."""

from typing import Any


def print_trace(result: dict[str, Any]) -> None:
    """Print a readable LangChain message trace."""
    for message in result.get("messages", []):
        kind = message.type
        if kind == "ai" and getattr(message, "tool_calls", None):
            for call in message.tool_calls:
                print(f"[tool call] {call['name']}({call['args']})")
        elif kind == "tool":
            print(f"[tool result] {message.content}")
        elif kind == "ai":
            print(f"[answer] {message.content}")

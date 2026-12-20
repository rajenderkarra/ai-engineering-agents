"""Central LangChain agent construction."""

from collections.abc import Iterable
from typing import Any

from langchain.agents import create_agent

from prompts.agent_prompts import DEFAULT_SYSTEM_PROMPT


def create_chat_agent(
    model: Any,
    tools: Iterable[Any] | None = None,
    system_prompt: str = DEFAULT_SYSTEM_PROMPT,
    response_format: Any | None = None,
) -> Any:
    """Build a LangChain agent without embedding provider or tool details."""
    kwargs: dict[str, Any] = {
        "model": model,
        "tools": list(tools or []),
        "system_prompt": system_prompt,
    }
    if response_format is not None:
        kwargs["response_format"] = response_format
    return create_agent(**kwargs)

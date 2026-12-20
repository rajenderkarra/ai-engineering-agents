"""Simple agent execution helpers."""

from typing import Any, cast

from langchain_core.messages import HumanMessage


def invoke_agent(agent: Any, question: str) -> dict[str, Any]:
    """Invoke an agent with one human message."""
    result = agent.invoke({"messages": [HumanMessage(content=question)]})
    return cast(dict[str, Any], result)


def final_answer(result: dict[str, Any]) -> str:
    """Return the final message content from an agent result."""
    messages = result.get("messages", [])
    if not messages:
        return ""
    content = getattr(messages[-1], "content", "")
    return content if isinstance(content, str) else str(content)

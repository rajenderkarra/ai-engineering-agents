"""Tests for agent construction."""

from unittest.mock import patch

from agents.agent_factory import create_chat_agent
from agents.structured_output import AgentAnswer


@patch("agents.agent_factory.create_agent")
def test_create_chat_agent(mock_create_agent) -> None:
    model = object()
    tool = object()
    create_chat_agent(model, tools=[tool], system_prompt="Test prompt")
    mock_create_agent.assert_called_once_with(
        model=model,
        tools=[tool],
        system_prompt="Test prompt",
    )


@patch("agents.agent_factory.create_agent")
def test_create_chat_agent_with_structured_output(mock_create_agent) -> None:
    create_chat_agent(object(), response_format=AgentAnswer)
    assert mock_create_agent.call_args.kwargs["response_format"] is AgentAnswer

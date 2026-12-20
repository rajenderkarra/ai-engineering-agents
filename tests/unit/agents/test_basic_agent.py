"""Tests for basic agent helpers."""

from agents.basic_agent import final_answer, invoke_agent


def test_invoke_agent_builds_human_message(fake_agent) -> None:
    result = invoke_agent(fake_agent, "Hello")
    fake_agent.invoke.assert_called_once()
    payload = fake_agent.invoke.call_args.args[0]
    assert payload["messages"][0].content == "Hello"
    assert result == fake_agent.invoke.return_value


def test_final_answer_returns_last_message(fake_agent) -> None:
    result = invoke_agent(fake_agent, "Hello")
    assert final_answer(result) == "Mock answer"


def test_final_answer_handles_empty_result() -> None:
    assert final_answer({"messages": []}) == ""

"""Agent using validated custom arithmetic and weather tools."""

from agents.agent_factory import create_chat_agent
from agents.basic_agent import invoke_agent
from config.settings import ConfigurationError, Settings
from models.llm_factory import create_llm
from tools.custom_tools import (
    add_numbers,
    get_weather,
    multiply_numbers,
)


def main() -> None:
    try:
        settings = Settings.from_env()
    except ConfigurationError as exc:
        raise SystemExit(str(exc)) from exc

    tools = [add_numbers, multiply_numbers, get_weather]
    agent = create_chat_agent(create_llm(settings), tools=tools)
    question = "What is 137 plus 568, and what is the weather in Bengaluru?"
    result = invoke_agent(agent, question)
    print(f"Question: {question}")
    for message in result["messages"]:
        if message.type == "ai" and getattr(message, "tool_calls", None):
            for call in message.tool_calls:
                print(f"[tool call] {call['name']}({call['args']})")
        elif message.type == "tool":
            print(f"[tool result] {message.content}")
    print(f"Answer: {result['messages'][-1].content}")


if __name__ == "__main__":
    main()

"""Agent choosing among deterministic employee information tools."""

from agents.agent_factory import create_chat_agent
from agents.basic_agent import invoke_agent
from config.settings import ConfigurationError, Settings
from models.llm_factory import create_llm
from tools.custom_tools import (
    get_department_info,
    get_employee_info,
    get_leave_balance,
)


def main() -> None:
    try:
        settings = Settings.from_env()
    except ConfigurationError as exc:
        raise SystemExit(str(exc)) from exc

    tools = [get_employee_info, get_leave_balance, get_department_info]
    agent = create_chat_agent(create_llm(settings), tools=tools)
    questions = [
        "Which department does Alice work in?",
        "How many leave days does Bob have?",
        "What does the Engineering department do?",
    ]
    for question in questions:
        result = invoke_agent(agent, question)
        print(f"\nQuestion: {question}")
        for message in result["messages"]:
            if message.type == "tool":
                print(f"[tool result] {message.content}")
        print(f"Answer: {result['messages'][-1].content}")


if __name__ == "__main__":
    main()

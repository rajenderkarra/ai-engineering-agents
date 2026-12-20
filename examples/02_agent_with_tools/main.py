"""Agent using the official Tavily LangChain search tool."""

from agents.agent_factory import create_chat_agent
from agents.basic_agent import invoke_agent
from config.settings import ConfigurationError, Settings
from models.llm_factory import create_llm
from tools.builtin_tools import create_tavily_search
from tools.tool_registry import tool_names


def main() -> None:
    try:
        settings = Settings.from_env()
        search = create_tavily_search(settings.tavily_api_key)
    except (ConfigurationError, ValueError) as exc:
        raise SystemExit(str(exc)) from exc

    agent = create_chat_agent(create_llm(settings), tools=[search])
    question = "Find one recent developer event in Bengaluru and include a link."
    result = invoke_agent(agent, question)
    print(f"Registered tools: {tool_names([search])}")
    print(f"Question: {question}")
    for message in result["messages"]:
        if message.type == "tool":
            print(f"[tool result] {message.content[:300]}...")
    print(f"Answer: {result['messages'][-1].content}")


if __name__ == "__main__":
    main()

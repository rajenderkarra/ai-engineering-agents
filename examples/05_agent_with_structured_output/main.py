"""Agent returning a validated Pydantic response."""

from agents.agent_factory import create_chat_agent
from agents.basic_agent import invoke_agent
from agents.structured_output import AgentAnswer
from config.settings import ConfigurationError, Settings
from models.llm_factory import create_llm
from tools.builtin_tools import create_tavily_search


def main() -> None:
    try:
        settings = Settings.from_env()
        search = create_tavily_search(settings.tavily_api_key)
    except (ConfigurationError, ValueError) as exc:
        raise SystemExit(str(exc)) from exc

    agent = create_chat_agent(
        create_llm(settings),
        tools=[search],
        response_format=AgentAnswer,
    )
    question = "Find one upcoming developer meetup in Bengaluru."
    result = invoke_agent(agent, question)
    structured = result.get("structured_response")
    if not isinstance(structured, AgentAnswer):
        raise RuntimeError("The model did not return the expected structured response.")
    print(f"Answer: {structured.answer}")
    for source in structured.sources:
        print(f"- {source.title}: {source.url}")


if __name__ == "__main__":
    main()

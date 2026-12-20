"""Basic LangChain agent example."""

import sys

from agents.agent_factory import create_chat_agent
from agents.basic_agent import final_answer, invoke_agent
from config.settings import ConfigurationError, Settings
from models.llm_factory import create_llm


def main() -> None:
    try:
        settings = Settings.from_env()
    except ConfigurationError as exc:
        raise SystemExit(str(exc)) from exc

    agent = create_chat_agent(create_llm(settings))
    question = "Explain, in two sentences, what an AI agent is."
    result = invoke_agent(agent, question)
    print(f"Question: {question}")
    print(f"Answer: {final_answer(result)}")


if __name__ == "__main__":
    sys.exit(main())

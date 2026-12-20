# AI Engineering Agents

Production-oriented, beginner-friendly LangChain agent examples for learning
how language models, prompts, tools, and structured output work together.

## Table of Contents

- [Objectives](#objectives)
- [Learning Roadmap](#learning-roadmap)
- [Technology Stack](#technology-stack)
- [Repository Structure](#repository-structure)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Environment Setup](#environment-setup)
- [Examples](#examples)
- [Testing](#testing)
- [Adding a Custom Tool](#adding-a-custom-tool)
- [Creating an Agent](#creating-an-agent)
- [Troubleshooting](#troubleshooting)
- [Source and Version Analysis](#source-and-version-analysis)
- [Future Topics](#future-topics)
- [Contributing](#contributing)
- [License](#license)

## Objectives

- Provide clean, reusable LangChain agent implementations.
- Demonstrate the model-tool-response loop without framework overengineering.
- Use current LangChain 1.x APIs found in the source lab projects.
- Keep unit tests deterministic and independent of external APIs.

## Learning Roadmap

```text
Basic Agent
    ↓
Agent with Tools
    ↓
Custom Tools
    ↓
Multiple Tools
    ↓
Structured Output
```

## Technology Stack

- Python 3.11+
- LangChain 1.4.7
- LangChain Core 1.7.0
- LangChain OpenAI 1.7.2
- LangChain Groq 1.1.0
- LangChain Tavily 0.2.18
- Pydantic 2.14.1
- pytest, Ruff, Mypy, and uv

Groq is the default provider. OpenAI and Tavily are optional provider integrations.

## Repository Structure

```text
src/
  agents/       Agent creation and execution
  config/       Environment configuration
  models/       Provider and model initialization
  prompts/      Reusable system prompts
  tools/        Built-in and custom tool implementations
  utils/        Logging helpers
examples/       Five independent runnable examples
tests/          Unit tests and mocks
docs/           Architecture and learning documentation
```

## Prerequisites

- Python 3.11 or newer
- [uv](https://docs.astral.sh/uv/)
- A Groq API key, or an OpenAI API key
- A Tavily API key only for examples 02 and 05

## Installation

```bash
uv sync --all-groups
```

## Environment Setup

Copy the template and add only the credentials you need:

```bash
cp .env.example .env
```

```dotenv
LLM_PROVIDER=groq
GROQ_API_KEY=
GROQ_MODEL=openai/gpt-oss-20b
OPENAI_API_KEY=
OPENAI_MODEL=gpt-4o-mini
TAVILY_API_KEY=
```

The configured provider key is required. Do not commit `.env`.

## Examples

### 01 - Basic Agent

```bash
uv run python examples/01_basic_agent/main.py
```

Creates an agent with no tools and returns a direct model response.

### 02 - Agent with Built-in Tools

```bash
uv run python examples/02_agent_with_tools/main.py
```

Registers LangChain's official `TavilySearch` tool.

### 03 - Custom Tool Agent

```bash
uv run python examples/03_custom_tool_agent/main.py
```

Demonstrates custom arithmetic and deterministic weather tools.

### 04 - Multiple Custom Tools

```bash
uv run python examples/04_multiple_tools_agent/main.py
```

Demonstrates employee, leave balance, and department tool selection.

### 05 - Structured Output

```bash
uv run python examples/05_agent_with_structured_output/main.py
```

Validates the final response against `AgentAnswer`.

Example structured shape:

```json
{
  "answer": "A Bengaluru developer meetup is scheduled...",
  "sources": [
    {"title": "Event page", "url": "https://example.com/event"}
  ]
}
```

## Testing

```bash
uv run pytest
uv run pytest --cov=agents --cov=config --cov=models --cov=tools --cov=prompts --cov-report=term-missing
```

No unit test performs a real provider or Tavily request.

## Adding a Custom Tool

Add a `@tool` function in `src/tools/custom_tools.py`:

```python
from langchain.tools import tool


@tool
def get_city_temperature(city: str) -> str:
    """Get the temperature for a city."""
    return f"{city}: 28 degrees Celsius"
```

Register it when constructing the agent:

```python
create_chat_agent(model, tools=[get_city_temperature])
```

## Creating an Agent

```python
from agents.agent_factory import create_chat_agent
from models.llm_factory import create_llm

agent = create_chat_agent(create_llm(), tools=[], system_prompt="Be concise.")
result = agent.invoke({"messages": [{"role": "user", "content": "Hello"}]})
```

## Troubleshooting

| Problem | Resolution |
|---|---|
| `GROQ_API_KEY is required` | Set `LLM_PROVIDER=groq` and `GROQ_API_KEY` in `.env`. |
| `OPENAI_API_KEY is required` | Set `LLM_PROVIDER=openai` and `OPENAI_API_KEY`. |
| `TAVILY_API_KEY is required` | Set the key before running examples 02 or 05. |
| Import cannot find an application module | Run through `uv run`; uv adds `src` to `PYTHONPATH`. |
| Tool is not called | Make the tool docstring describe when it applies and ask a matching question. |

## Source and Version Analysis

The implementation consolidates patterns from:

- `2-langchain-tool-agent`
- `12-weekend-boot-camp/02-first-agent`
- `12-weekend-boot-camp/section-01-first-agent`
- `12-weekend-boot-camp/section-02-agent-tools`

The lab's 02-first-agent lock selected LangChain 1.4.7, LangChain Core 1.7.0,
LangChain OpenAI 1.7.2, LangChain Tavily 0.2.18, Tavily Python 0.8.5,
Pydantic 2.14.1, and python-dotenv 1.2.4. These versions are retained as exact
pins. LangChain Groq is pinned to 1.1.0, matching the compatibility range used
by the Groq variants in the lab (`langchain-groq>=1.1.0,<2.0.0`). Conflicting
unbounded requirements in the older tool-agent directory are not used for pins.

The selected source patterns are:

- `create_agent` and `@tool` from LangChain 1.x
- Groq and OpenAI providers
- Direct tool-result trace examples
- Official Tavily integration
- Pydantic `response_format`

AWS Bedrock, Strands, LangGraph, MCP, and AWS-specific teaching examples are
not copied into this repository because they are outside this project's initial
LangChain-agents scope.

## Future Topics

- Conversation memory
- Streaming responses
- Async agents
- LangSmith tracing
- Persistent tool state
- Additional provider integrations

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT License. See [LICENSE](LICENSE).

# Architecture

## Component Responsibilities

- `config/settings.py` loads and validates environment variables.
- `models/llm_factory.py` creates the configured chat model.
- `prompts/agent_prompts.py` centralizes system instructions.
- `tools/` defines built-in integrations and custom functions.
- `agents/agent_factory.py` builds LangChain agents.
- `agents/basic_agent.py` provides small invocation helpers.
- `examples/` demonstrates complete flows while reusing core modules.

## Dependency Flow

```text
Environment
    ↓
Settings
    ↓
LLM Factory → Chat Model
                    ↓
Tools → Agent Factory → Agent
                          ↓
                     Example runner
```

## Agent Initialization

The model factory receives validated settings and initializes a Groq or OpenAI
chat model. `create_chat_agent` combines that model with tools and a system
prompt. Structured output is passed only when an example declares a Pydantic
response model.

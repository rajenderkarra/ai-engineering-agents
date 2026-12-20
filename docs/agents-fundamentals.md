# Agent Fundamentals

An AI agent is an LLM-driven loop that can decide whether to call tools and
then use tool results to produce a final response. It differs from a plain
prompt-response call because it can perform multiple reasoning and tool steps.

## Execution Lifecycle

1. A human message enters the agent.
2. The model receives the system prompt and tool schemas.
3. The model may produce a text response or one or more tool calls.
4. LangChain executes requested tools.
5. Tool results become messages visible to the model.
6. The model returns a final answer or requests another tool.

The important APIs in this repository are `init_chat_model`,
`create_agent`, `@tool`, `HumanMessage`, and Pydantic `response_format`.

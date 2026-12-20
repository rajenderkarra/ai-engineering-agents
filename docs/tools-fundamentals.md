# Tool Fundamentals

A LangChain tool describes a Python function to an LLM. The model sees the tool
name, input schema, and docstring, but LangChain executes the Python function.

## Built-in versus Custom Tools

Built-in tools come from integrations such as Tavily. Custom tools are ordinary
Python functions decorated with `@tool`.

## Schemas and Validation

Type hints and Pydantic input models constrain tool arguments. Descriptive
docstrings tell the model when to use each tool.

## Error Handling

Validate required arguments, return meaningful text for expected not-found
cases, and raise clear exceptions for configuration or invalid input failures.

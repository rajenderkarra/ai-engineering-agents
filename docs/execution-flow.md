# Execution Flow

## Basic Agent

```mermaid
sequenceDiagram
    participant U as User
    participant E as Example
    participant A as Agent
    participant L as LLM
    U->>E: Enter question
    E->>A: invoke(messages)
    A->>L: Prompt and question
    L-->>A: Final AI message
    A-->>E: Result messages
    E-->>U: Display answer
```

## Agent with Tools

```mermaid
sequenceDiagram
    participant U as User
    participant A as Agent
    participant L as LLM
    participant T as Tool
    U->>A: Ask tool-dependent question
    A->>L: Prompt, question, and tool schemas
    L-->>A: Tool call
    A->>T: Execute tool call
    T-->>A: ToolMessage result
    A->>L: Send result
    L-->>A: Final AI message
    A-->>U: Final answer
```

## Agent-to-Tool Interaction

```mermaid
sequenceDiagram
    participant L as LLM
    participant C as LangChain Runtime
    participant T as Tool
    L->>C: name + arguments
    C->>C: Validate arguments
    C->>T: invoke(validated input)
    T-->>C: return value or error
    C-->>L: ToolMessage
    L-->>C: final response or next tool call
```

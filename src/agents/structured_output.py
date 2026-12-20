"""Pydantic models for structured agent responses."""

from pydantic import BaseModel, Field


class Source(BaseModel):
    """A source cited by the final answer."""

    title: str = Field(description="Short title of the source.")
    url: str = Field(description="Complete source URL.")


class AgentAnswer(BaseModel):
    """Validated final response produced by an agent."""

    answer: str = Field(description="The user-facing answer in plain text.")
    sources: list[Source] = Field(
        default_factory=list,
        description="Source pages used to produce the answer.",
    )

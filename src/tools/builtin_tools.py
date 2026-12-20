"""Tools supplied by a LangChain integration package."""

from langchain_tavily import TavilySearch


def create_tavily_search(api_key: str | None) -> TavilySearch:
    """Create the official Tavily LangChain search tool."""
    if not api_key:
        raise ValueError(
            "TAVILY_API_KEY is required for the built-in Tavily search example."
        )
    return TavilySearch(tavily_api_key=api_key, max_results=3)

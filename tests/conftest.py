"""Shared pytest fixtures."""

from unittest.mock import MagicMock

import pytest


@pytest.fixture
def fake_agent() -> MagicMock:
    """A deterministic mocked agent."""
    agent = MagicMock()
    agent.invoke.return_value = {
        "messages": [
            MagicMock(type="human", content="Hello"),
            MagicMock(type="ai", content="Mock answer"),
        ]
    }
    return agent

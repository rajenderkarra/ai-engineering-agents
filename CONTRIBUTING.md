# Contributing

## Development setup

```bash
uv sync --all-groups
```

## Checks

```bash
uv run ruff format .
uv run ruff check .
uv run mypy src
uv run pytest
```

Keep examples beginner-friendly, add deterministic unit tests, and do not commit
API keys or generated environment files.

# shiny-new

Terminal-based research tools, managed with [uv](https://docs.astral.sh/uv/) on Python 3.13.

## Setup

```sh
uv sync
```

## Run

```sh
uv run shiny-new                 # Hello, world!
uv run shiny-new --name Laura    # Hello, Laura!
uv run python -m shiny_new       # same, as a module
uv run shiny-new --help
```

## Develop

```sh
uv run pytest
uv run ruff check .
uv run ruff format .
```

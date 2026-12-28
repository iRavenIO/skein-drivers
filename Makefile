.PHONY: check fmt live recall speed

check:
	uv run python scripts/versions.py
	uv run ruff check .
	uv run ruff format --check .
	uv run mypy packages/*/src templates/*/src
	uv run mypy packages/*/tests templates/*/tests
	uv run pytest -q
	uv run skein lint packages/* templates/*
	uv run skein docs packages/* --out wiki/ --check

# The times, only reported; never a part of check.
speed:
	uv run pytest -m speed -q -rP

# Real APIs, with the keys in the environment; a test without its key is skipped.
live:
	uv run pytest -m live -q -rs -k "anthropic or minimax"

# The recall of the vectors driver against an exact search (docs/vectors.md).
recall:
	uv run python scripts/recall.py

fmt:
	uv run ruff format .
	uv run ruff check --fix .

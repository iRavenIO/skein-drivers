.PHONY: check fmt

check:
	uv run ruff check .
	uv run ruff format --check .
	uv run mypy packages/*/src templates/*/src
	uv run mypy packages/*/tests templates/*/tests
	uv run pytest -q
	uv run skein lint packages/* templates/*
	uv run skein docs packages/* --out wiki/ --check

fmt:
	uv run ruff format .
	uv run ruff check --fix .

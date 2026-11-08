.PHONY: setup lint format test check

setup:
	uv sync --dev
	uv run pre-commit install

lint:
	uv run ruff check .
	uv run ruff format --check .

format:
	uv run ruff format .

test:
	uv run pytest

check: lint test

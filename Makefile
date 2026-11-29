.PHONY: up down test lint seed eval

up:
	docker compose up -d

down:
	docker compose down

test:
	python -m pytest

lint:
	ruff check .
	mypy libs/py services

seed:
	python scripts/seed_demo_data.py

eval:
	python -m pytest tests/safety -q

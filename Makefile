.PHONY: help install lint format test docker-up docker-down dev-api dev-web

help:
	@echo "Aegis AI Platform Developer Commands:"
	@echo "  make install      Install Python dependencies"
	@echo "  make lint         Run linters (ruff, black)"
	@echo "  make format       Auto-format code"
	@echo "  make test         Run pytest unit and integration tests"
	@echo "  make docker-up    Start local infrastructure (Postgres, Redis, Mongo, MLflow)"
	@echo "  make docker-down  Stop local infrastructure"
	@echo "  make dev-api      Run FastAPI backend locally"
	@echo "  make dev-web      Run Next.js frontend locally"

install:
	pip install -r requirements.txt

lint:
	ruff check .
	black --check .

format:
	ruff check --fix .
	black .

test:
	pytest tests/

docker-up:
	docker compose up -d postgres redis mongodb rabbitmq mlflow

docker-down:
	docker compose down

dev-api:
	uvicorn apps.api.main:app --reload --port 8000

dev-web:
	cd apps/web && npm run dev

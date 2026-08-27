SHELL := /bin/bash

.PHONY: setup dev test lint format seed migrate build clean docker-up docker-down

setup:
	@echo "Setting up NexaCRM environment..."
	cp -n .env.example .env || true
	cd backend && uv venv && uv pip install -r requirements.txt
	cd frontend && npm install

dev-backend:
	cd backend && uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

dev-frontend:
	cd frontend && npm run dev

test:
	@echo "Running backend unit and integration test suite..."
	cd backend && pytest tests/ -v --cov=app

lint:
	cd backend && ruff check .
	cd frontend && npm run lint

format:
	cd backend && ruff format .

seed:
	@echo "Seeding synthetic CRM demo database..."
	cd backend && python seed/seed_data.py

migrate:
	cd backend && alembic upgrade head

docker-up:
	docker compose up -d

docker-down:
	docker compose down

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type d -name ".pytest_cache" -exec rm -rf {} +

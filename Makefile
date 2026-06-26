.PHONY: help install dev build test lint clean docker-up docker-down deploy

help:
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

install: ## Install all dependencies
	cd backend && pip install -r requirements.txt
	cd frontend && yarn install

dev: ## Start development environment
	@echo "Starting development services..."
	docker compose -f infrastructure/docker/docker-compose.yml up -d postgres redis kafka
	@echo "Starting backend..."
	cd backend && uvicorn app.main:app --reload --host 0.0.0.0 --port 8000 &
	@echo "Starting frontend..."
	cd frontend && yarn dev &

build: ## Build production images
	docker build -f infrastructure/docker/Dockerfile.backend -t titan/backend:latest .
	docker build -f infrastructure/docker/Dockerfile.frontend -t titan/frontend:latest .

test: ## Run tests
	cd backend && python -m pytest tests/ -v --cov=app --cov-report=term-missing

lint: ## Run linters
	cd backend && ruff check app/ tests/
	cd frontend && yarn lint

docker-up: ## Start all Docker services
	docker compose -f infrastructure/docker/docker-compose.yml up -d --build

docker-down: ## Stop all Docker services
	docker compose -f infrastructure/docker/docker-compose.yml down -v

deploy: ## Deploy to Kubernetes
	kubectl apply -k infrastructure/kubernetes/base/
	kubectl rollout status deployment/titan-backend -n titan-trading

clean: ## Clean build artifacts
	rm -rf frontend/dist
	rm -rf backend/build
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete

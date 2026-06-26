#!/bin/bash
set -euo pipefail

ENV=${1:-production}
echo "Deploying Titan Trading Platform to $ENV environment..."

echo "Building Docker images..."
docker build -f infrastructure/docker/Dockerfile.backend -t titan/backend:latest .
docker build -f infrastructure/docker/Dockerfile.frontend -t titan/frontend:latest .

if [ "$ENV" = "kubernetes" ]; then
    echo "Deploying to Kubernetes..."
    kubectl apply -k infrastructure/kubernetes/base/
    kubectl rollout status deployment/titan-backend -n titan-trading
    kubectl rollout status deployment/titan-frontend -n titan-trading
elif [ "$ENV" = "docker" ]; then
    echo "Deploying with Docker Compose..."
    docker compose -f infrastructure/docker/docker-compose.yml up -d --build
else
    echo "Starting development environment..."
    docker compose -f infrastructure/docker/docker-compose.yml up -d postgres redis kafka
    echo "Starting backend..."
    cd backend && uvicorn app.main:app --reload --host 0.0.0.0 --port 8000 &
    echo "Starting frontend..."
    cd frontend && yarn dev &
fi

echo "Deployment complete!"

#!/bin/bash

# Cloud Cost Monitoring Deployment Script
set -e

echo "Starting deployment of Cloud Cost Monitoring..."

# Configuration
ENVIRONMENT=${1:-production}
CONFIG_FILE="config/${ENVIRONMENT}.yaml"
DOCKER_COMPOSE_FILE="docker-compose.yml"

# Validate environment
if [ ! -f "$CONFIG_FILE" ]; then
    echo "Error: Configuration file $CONFIG_FILE not found"
    exit 1
fi

# Check if Docker is running
if ! docker info > /dev/null 2>&1; then
    echo "Error: Docker is not running"
    exit 1
fi

# Backup current deployment
echo "Backing up current deployment..."
if [ -f "$DOCKER_COMPOSE_FILE" ]; then
    docker-compose down
fi

# Pull latest changes (if using git)
if [ -d ".git" ]; then
    echo "Pulling latest changes..."
    git pull origin main
fi

# Build and start services
echo "Building and starting services..."
docker-compose -f "$DOCKER_COMPOSE_FILE" up --build -d

# Wait for services to be healthy
echo "Waiting for services to be healthy..."
sleep 30

# Run database migrations
echo "Running database migrations..."
docker-compose exec app alembic upgrade head

# Verify deployment
echo "Verifying deployment..."
curl -f http://localhost:8000/health || {
    echo "Error: Application health check failed"
    exit 1
}

echo "Deployment completed successfully!"
echo "Application is running at http://localhost:8000"
echo "API documentation: http://localhost:8000/docs"
#!/bin/bash

# Cloud Cost Monitoring Setup Script
set -e

echo "Setting up Cloud Cost Monitoring..."

# Check Python version
PYTHON_VERSION=$(python3 -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')
REQUIRED_VERSION="3.9"

if [ $(echo "$PYTHON_VERSION >= $REQUIRED_VERSION" | bc -l) -ne 1 ]; then
    echo "Error: Python $REQUIRED_VERSION or higher is required. Current version: $PYTHON_VERSION"
    exit 1
fi

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt
pip install -r requirements-dev.txt

# Setup pre-commit hooks
echo "Setting up pre-commit hooks..."
pre-commit install

# Create configuration files
echo "Creating configuration files..."
if [ ! -f "config/development.yaml" ]; then
    cp config/example.yaml config/development.yaml
    echo "Created config/development.yaml - please update with your settings"
fi

if [ ! -f ".env" ]; then
    cp .env.example .env
    echo "Created .env - please update with your environment variables"
fi

# Check if PostgreSQL is installed
if ! command -v psql &> /dev/null; then
    echo "Warning: PostgreSQL is not installed. Please install PostgreSQL to use the database."
fi

# Setup database (if PostgreSQL is available)
if command -v psql &> /dev/null; then
    echo "Setting up database..."
    if ! psql -lqt | cut -d \| -f 1 | grep -qw cloud_costs_dev; then
        createdb cloud_costs_dev
        echo "Created database: cloud_costs_dev"
    fi
fi

# Run tests
echo "Running tests..."
pytest

echo "Setup completed successfully!"
echo ""
echo "Next steps:"
echo "1. Update config/development.yaml with your cloud provider credentials"
echo "2. Update .env with your environment variables"
echo "3. Run 'python -m cloud_cost_monitoring.main' to start the application"
echo "4. Or run 'uvicorn src.cloud_cost_monitoring.api.main:app --reload' to start the API server"
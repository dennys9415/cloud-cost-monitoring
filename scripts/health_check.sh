#!/bin/bash

# Cloud Cost Monitoring Health Check Script
set -e

echo "Performing health check..."

# Configuration
API_URL="http://localhost:8000"
TIMEOUT=10

# Check API health
echo "Checking API health..."
if curl -f --max-time $TIMEOUT "${API_URL}/health" > /dev/null 2>&1; then
    echo "✓ API is healthy"
else
    echo "✗ API health check failed"
    exit 1
fi

# Check API readiness
echo "Checking API readiness..."
if curl -f --max-time $TIMEOUT "${API_URL}/ready" > /dev/null 2>&1; then
    echo "✓ API is ready"
else
    echo "✗ API readiness check failed"
    exit 1
fi

# Check database connection (if possible)
if command -v psql &> /dev/null; then
    echo "Checking database connection..."
    if pg_isready -d cloud_costs > /dev/null 2>&1; then
        echo "✓ Database is accessible"
    else
        echo "✗ Database connection failed"
        exit 1
    fi
fi

# Check Redis connection (if possible)
if command -v redis-cli &> /dev/null; then
    echo "Checking Redis connection..."
    if redis-cli ping | grep -q "PONG"; then
        echo "✓ Redis is accessible"
    else
        echo "✗ Redis connection failed"
        exit 1
    fi
fi

# Check disk space
echo "Checking disk space..."
DISK_USAGE=$(df / | awk 'NR==2 {print $5}' | sed 's/%//')
if [ "$DISK_USAGE" -lt 90 ]; then
    echo "✓ Disk space is sufficient (${DISK_USAGE}% used)"
else
    echo "✗ Disk space is critical (${DISK_USAGE}% used)"
    exit 1
fi

# Check memory usage
echo "Checking memory usage..."
MEMORY_USAGE=$(free | awk 'NR==2{printf "%.0f", $3*100/$2}')
if [ "$MEMORY_USAGE" -lt 90 ]; then
    echo "✓ Memory usage is normal (${MEMORY_USAGE}% used)"
else
    echo "✗ Memory usage is high (${MEMORY_USAGE}% used)"
    exit 1
fi

echo "All health checks passed! System is healthy."
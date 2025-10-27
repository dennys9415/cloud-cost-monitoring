#!/bin/bash

# Cloud Cost Monitoring Backup Script
set -e

echo "Starting backup..."

# Configuration
BACKUP_DIR="./backups"
TIMESTAMP=$(date +%Y%m%d_%H%M%S)
BACKUP_FILE="cloud_cost_backup_${TIMESTAMP}.sql"

# Create backup directory
mkdir -p "$BACKUP_DIR"

# Database backup
echo "Backing up database..."
if command -v pg_dump &> /dev/null; then
    pg_dump cloud_costs > "${BACKUP_DIR}/${BACKUP_FILE}"
    echo "Database backup created: ${BACKUP_DIR}/${BACKUP_FILE}"
else
    echo "Warning: pg_dump not found, skipping database backup"
fi

# Configuration backup
echo "Backing up configuration..."
tar -czf "${BACKUP_DIR}/config_backup_${TIMESTAMP}.tar.gz" config/

# Logs backup (if exists)
if [ -d "logs" ]; then
    echo "Backing up logs..."
    tar -czf "${BACKUP_DIR}/logs_backup_${TIMESTAMP}.tar.gz" logs/
fi

# Cleanup old backups (keep last 7 days)
echo "Cleaning up old backups..."
find "$BACKUP_DIR" -name "*.sql" -mtime +7 -delete
find "$BACKUP_DIR" -name "*.tar.gz" -mtime +7 -delete

echo "Backup completed successfully!"
echo "Backup files:"
ls -la "$BACKUP_DIR"/*_"${TIMESTAMP}"*
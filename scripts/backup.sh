#!/bin/bash
set -euo pipefail

BACKUP_DIR="/data/backups/titan"
TIMESTAMP=$(date +%Y%m%d_%H%M%S)
DB_NAME="titan_trading"

mkdir -p $BACKUP_DIR

echo "Backing up PostgreSQL database..."
pg_dump -h $PGHOST -U $PGUSER -d $DB_NAME -F c -f "$BACKUP_DIR/${DB_NAME}_${TIMESTAMP}.dump"

echo "Backing up Redis data..."
redis-cli -a $REDIS_PASSWORD --rdb "$BACKUP_DIR/redis_${TIMESTAMP}.rdb"

echo "Cleaning old backups (older than 30 days)..."
find $BACKUP_DIR -type f -mtime +30 -delete

echo "Backup completed: $BACKUP_DIR/${DB_NAME}_${TIMESTAMP}.dump"

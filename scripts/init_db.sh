#!/bin/bash
set -euo pipefail

echo "Initializing Titan Trading Platform database..."

PGHOST=${PGHOST:-localhost}
PGPORT=${PGPORT:-5432}
PGUSER=${PGUSER:-titan}
PGPASSWORD=${PGPASSWORD:-titan_secret}
PGDATABASE=${PGDATABASE:-titan_trading}

export PGPASSWORD

echo "Creating database if not exists..."
psql -h $PGHOST -p $PGPORT -U $PGUSER -tc "SELECT 1 FROM pg_database WHERE datname = '$PGDATABASE'" | grep -q 1 || psql -h $PGHOST -p $PGPORT -U $PGUSER -c "CREATE DATABASE $PGDATABASE"

echo "Running migrations..."
cd backend
alembic upgrade head

echo "Seeding initial data..."
psql -h $PGHOST -p $PGPORT -U $PGUSER -d $PGDATABASE -f infrastructure/docker/init-postgres.sql

echo "Database initialization complete!"

#!/bin/bash
set -e

echo "Removing application..."
docker compose down --remove-orphans --volumes
docker volume rm notes-data 2>/dev/null || true
docker network rm app-network 2>/dev/null || true
echo "Removed app."

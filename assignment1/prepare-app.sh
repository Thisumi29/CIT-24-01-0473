#!/bin/bash
set -e

echo "Preparing app..."

docker network create app-network 2>/dev/null || true
docker volume create notes-data 2>/dev/null || true
docker compose build

echo "Preparation complete."

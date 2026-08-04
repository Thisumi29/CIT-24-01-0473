#!/bin/bash
set -e

echo "Starting application..."
docker compose up -d --build
echo "Application running."
echo "Open: http://localhost:5000"

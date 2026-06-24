#!/bin/bash

echo "Removing application..."

docker compose down

docker volume rm mysql-data

docker network rm app-network

echo "Removed app."

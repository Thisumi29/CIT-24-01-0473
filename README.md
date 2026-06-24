# Docker Web Application

## Requirements
- Docker
- Docker Compose

## Application Description
This application consists of a web server and MySQL database running in separate Docker containers.

## Network
app-network

## Volume
mysql-data

## Containers
1. web-server (Nginx)
2. mysql-db (MySQL)

## Usage

Prepare:
./prepare-app.sh

Start:
./start-app.sh

Stop:
./stop-app.sh

Remove:
./remove-app.sh

Access:
http://localhost:5000

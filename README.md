# Docker Notes Web Application

## Deployment Requirements
- Docker Engine 24+ and Docker Compose v2
- A Linux or Windows host with access to Docker
- Internet access to pull base images if they are not already cached

## Application Description
This assignment deploys a small web-based notes application with two separate containers:
- A Flask web service that stores and displays notes in a browser
- A PostgreSQL database that keeps the notes data persistent across restarts

## Network and Volume Details
- Network: `app-network` (created and managed by Docker Compose)
- Persistent volume: `notes-data`
- The database stores its data in the named volume so it survives container restarts and shutdowns

## Container Configuration
- The web container exposes port 5000 and connects to the database using environment variables
- The database container exposes port 5432 internally and is backed by the persistent volume
- The web app waits for the database to become available before starting

## Container List
1. notes-web - Flask web application
2. notes-db - PostgreSQL database

## Instructions
### Prepare the application
```bash
./prepare-app.sh
```

### Start the application
```bash
./start-app.sh
```

### Stop the application
```bash
./stop-app.sh
```

### Remove all application resources
```bash
./remove-app.sh
```

### Access the application
Open your browser at:
```text
http://localhost:5000
```

## Example Workflow
```bash
# Create application resources
./prepare-app.sh

# Run the application
./start-app.sh

# Open a web browser and interact with the application

# Pause the application
./stop-app.sh

# Delete all application resources
./remove-app.sh
```

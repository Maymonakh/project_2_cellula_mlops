#!/bin/bash

# Assignment 14 - Write a Docker Compose File

# Display application files
cat app.py
cat requirements.txt
cat Dockerfile
cat compose.yaml

# Build the Docker image and start the service
sudo docker compose up -d --build

# Check running services
sudo docker compose ps

# Test the Flask application
curl http://localhost:5000

# Display container logs
sudo docker compose logs

# Stop the service
sudo docker compose stop

# Verify container status
sudo docker compose ps -a

# Explanation:
# Docker Compose defines and manages application services
# using a YAML configuration file.
# The build option builds the Docker image.
# The ports option maps port 5000 on the host to port 5000
# inside the container.
# docker compose up builds and starts the service.
# docker compose ps displays service status.
# docker compose logs displays application logs.
# docker compose stop stops the running service.

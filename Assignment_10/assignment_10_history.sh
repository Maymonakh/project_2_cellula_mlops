#!/bin/bash

# Assignment 10 - Use Docker Image Tags

# Pull two specific tags of the official Python image
sudo docker pull python:3.12-slim
sudo docker pull python:3.11-slim

# List available Docker images and compare their tags and sizes
sudo docker images

# Inspect both Python images and compare their details
sudo docker image inspect python:3.11-slim python:3.12-slim --format 'Tag: {{.RepoTags}} | OS: {{.Os}} | Architecture: {{.Architecture}} | Created: {{.Created}}'

# Display the Python application
cat app.py

# Display the Dockerfile
cat Dockerfile

# Build a custom image using a specific Python base-image tag
sudo docker build -t assignment-10-app:1.0 .

# Run a container from the custom image
sudo docker run --name assignment-10-container assignment-10-app:1.0

# Verify the custom image name and tag
sudo docker images assignment-10-app


# Explanation:

# Image Tags:
# Tags identify specific versions of Docker images.
# They help developers select and control which version is used.

# Why avoid relying on latest?
# The latest tag may point to a different version over time.
# This can cause inconsistent results when building or running images.
# Using a specific tag, such as python:3.12-slim,
# makes builds more predictable and reproducible.

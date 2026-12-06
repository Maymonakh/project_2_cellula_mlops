#!/bin/bash

# Assignment 11 - Dockerize a Small Python Application

# Create the Python application
# app.py prints a greeting and calculates the sum of two numbers.

# Display the Python application
cat app.py

# Display the required Python dependencies
cat requirements.txt

# Display the Dockerfile
cat Dockerfile

# Build the Docker image
sudo docker build -t python-greeting-app:1.0 .

# Run the application inside a Docker container
sudo docker run --name python-greeting-container python-greeting-app:1.0

# Verify that colorama is not installed on the host
python3 -m pip show colorama

# List all containers and verify the application container status
sudo docker ps -a


# Explanation:

# FROM:
# Uses the official Python 3.12 slim image.

# WORKDIR:
# Sets the working directory inside the container to /app.

# COPY:
# Copies requirements.txt and app.py into the image.

# RUN:
# Installs the required Python dependencies inside the Docker image.

# CMD:
# Runs the Python application when the container starts.

# Verification:
# The application ran successfully inside Docker.
# The colorama package was not installed on the host.
# This confirms that Docker provides an isolated environment
# with its own Python dependencies.

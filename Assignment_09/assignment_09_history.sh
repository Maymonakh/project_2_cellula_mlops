#!/bin/bash

# Assignment 09 - Build an Image with a Dockerfile

# Create a Python script
# app.py contains the code that will run inside the container.

# Python script content:
# print("Hello from my custom Docker image!")
# print("Dockerfile is running this Python script.")

# Display the Python script
cat app.py

# Display the Dockerfile
cat Dockerfile

# Build a custom Docker image with a meaningful name and tag
sudo docker build -t my-python-app:1.0 .

# List Docker images and verify the new image
sudo docker images

# Run a container from the custom image
# The Python script runs automatically because of CMD.
sudo docker run --name python-container my-python-app:1.0

# List all containers, including stopped containers
sudo docker ps -a


# Dockerfile Instructions Explanation:

# FROM:
# Specifies the base image.
# We used the official Python 3.12 slim image.

# WORKDIR:
# Sets the working directory inside the container.
# We set it to /app.

# COPY:
# Copies app.py from the host into the container's working directory.

# CMD:
# Specifies the default command executed when the container starts.
# It runs: python app.py


#!/bin/bash

# Assignment 03 - Run Your First Container

# Start an Nginx container in detached mode
sudo docker run -d --name nginx-assignment-03 nginx:latest

# List running containers
sudo docker ps

# View container logs
sudo docker logs nginx-assignment-03

# Confirm that the container is still running
sudo docker ps

# Stop the Nginx container
sudo docker stop nginx-assignment-03

# List all containers, including stopped ones
sudo docker ps -a

# Start the stopped container again
sudo docker start nginx-assignment-03

# Confirm that the container is running again
sudo docker ps


# Difference between Docker Image and Container:

# Image:
# A Docker image is a template that contains the application
# and everything needed to run it.

# Container:
# A container is a running or stopped instance created from an image.
# It can be started, stopped, and managed independently.


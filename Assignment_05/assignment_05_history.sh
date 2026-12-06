#!/bin/bash

# Assignment 05 - Explore Container Lifecycle Commands

# Download the official Ubuntu image
sudo docker pull ubuntu:latest

# Create a container without starting it
sudo docker create -it --name ubuntu-lifecycle ubuntu:latest

# Start the Ubuntu container
sudo docker start ubuntu-lifecycle

# Check running containers
sudo docker ps

# Enter the container using an interactive Bash shell
sudo docker exec -it ubuntu-lifecycle bash

# Commands executed inside the Ubuntu container:
# whoami
# pwd
# ls
# cat /etc/os-release
# exit

# Check container logs
sudo docker logs ubuntu-lifecycle

# Stop the container
sudo docker stop ubuntu-lifecycle

# Restart the container
sudo docker restart ubuntu-lifecycle

# Verify that the container is running again
sudo docker ps

# Execute a command inside the restarted container
sudo docker exec ubuntu-lifecycle cat /etc/os-release

# Stop the container before removing it
sudo docker stop ubuntu-lifecycle

# Remove the container
sudo docker rm ubuntu-lifecycle

# List all containers to verify removal
sudo docker ps -a

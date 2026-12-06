#!/bin/bash

# Assignment 07 - Work with Docker Volumes

# Create a named Docker volume
sudo docker volume create my-volume

# List available Docker volumes
sudo docker volume ls

# Inspect the volume details
sudo docker volume inspect my-volume

# Create the first Alpine container and mount the volume at /data
sudo docker run -it --name volume-container -v my-volume:/data alpine:latest sh

# Commands executed inside the first container:
# echo "Docker Volume Persistence Test" > /data/test.txt
# cat /data/test.txt
# exit

# Stop and remove the first container
sudo docker stop volume-container
sudo docker rm volume-container

# Create a second container using the same volume
sudo docker run -d --name volume-container-2 -v my-volume:/data alpine:latest sleep 3600

# Read the file from the second container
sudo docker exec volume-container-2 cat /data/test.txt

# Inspect the volume again
sudo docker volume inspect my-volume

# Stop and remove the second container
sudo docker stop volume-container-2
sudo docker rm volume-container-2


# Data Persistence Explanation:

# A Docker volume stores data independently of a container.
# The first container created test.txt inside the mounted volume.
# After removing the first container, the volume remained available.
# The second container mounted the same volume and accessed the file.
# This confirms that Docker volumes preserve data even when containers are removed.

#!/bin/bash

# Assignment 13 - Connect Containers with a User-Defined Network

# Create a user-defined bridge network
sudo docker network create my-network

# List Docker networks
sudo docker network ls

# Run the Nginx web server
sudo docker run -d --name web-server --network my-network nginx:latest

# Run the Alpine client container
sudo docker run -dit --name client --network my-network alpine:latest sh

# List running containers
sudo docker ps

# Enter the client container
sudo docker exec -it client sh

# Send an HTTP request to the web server using its container name
wget -qO- http://web-server

# Inspect the user-defined network
sudo docker network inspect my-network


# Explanation:

# User-defined bridge network:
# Allows containers connected to the same network
# to communicate with each other.

# Container name resolution:
# Docker provides an internal DNS service that allows
# containers to reach each other using their container names.

# Port publishing:
# No host ports were published.
# The client accessed the web server through the internal network.

# Verification:
# The client successfully received the default Nginx HTML page.
# Both containers appeared in the network inspection output.

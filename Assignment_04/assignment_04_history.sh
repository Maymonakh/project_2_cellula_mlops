
#!/bin/bash

# Assignment 04 - Publish a Container Port

# First test: Map host port 8080 to container port 80
sudo docker run -d --name nginx-port-8080 -p 8080:80 nginx:latest

# List running containers and verify port mapping
sudo docker ps

# Open http://localhost:8080 in the browser
# Confirm that the Nginx Welcome page appears.

# Stop and remove the first container
sudo docker stop nginx-port-8080
sudo docker rm nginx-port-8080


# Second test: Map host port 8081 to container port 80
sudo docker run -d --name nginx-port-8081 -p 8081:80 nginx:latest

# List running containers and verify the new port mapping
sudo docker ps

# Open http://localhost:8081 in the browser
# Confirm that the Nginx Welcome page appears.


# Difference between Host Port and Container Port:

# Host Port:
# The port on the local machine used to access the application.
# Examples: 8080 and 8081.

# Container Port:
# The port inside the container where the application listens.
# Nginx listens on port 80.

# Port mapping format: HOST_PORT:CONTAINER_PORT
# Examples: 8080:80 and 8081:80


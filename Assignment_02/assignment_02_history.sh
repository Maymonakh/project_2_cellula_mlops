
#!/bin/bash

# Assignment 02 - Download and Inspect Nginx Image

# Download the official Nginx image
sudo docker pull nginx:latest

# List all downloaded Docker images
sudo docker images

# Inspect the Nginx image details
sudo docker image inspect nginx:latest


# Three useful pieces of information from inspect:

# 1. Exposed Port: 80/tcp
# Nginx uses port 80 to receive HTTP requests.

# 2. Nginx Version: 1.31.10
# This environment variable shows the installed Nginx version.

# 3. Default Command: nginx -g "daemon off;"
# This command runs Nginx in the foreground inside the container.


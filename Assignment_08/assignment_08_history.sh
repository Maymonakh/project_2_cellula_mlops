#!/bin/bash

# Assignment 08 - Share Files with Bind Mounts

# Create a directory for the website on the host machine
mkdir website

# Create an HTML file on the host
echo "Hello from my host machine!" > website/index.html

# Display the original file content
cat website/index.html

# Run an Nginx container with a bind mount
sudo docker run -d --name nginx-bind-mount -p 8082:80 -v "$(pwd)/website:/usr/share/nginx/html" nginx:latest

# Open http://localhost:8082 in the browser
# Verify that the original message appears.

# Update the file on the host machine
echo "The file has been updated on the host!" > website/index.html

# Refresh http://localhost:8082 in the browser
# Verify that the updated message appears without restarting the container.

# Inspect the container configuration
sudo docker inspect nginx-bind-mount

# Bind Mount vs Named Volume:
#
# Bind Mount:
# Maps a specific directory from the host machine
# to a directory inside the container.
#
# Named Volume:
# Uses storage managed by Docker independently
# of the container.
#
# Main Difference:
# A bind mount uses a host directory path,
# while a named volume is managed by Docker.

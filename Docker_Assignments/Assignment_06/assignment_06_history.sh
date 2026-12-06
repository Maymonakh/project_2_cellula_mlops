
#!/bin/bash

# Assignment 06 - Use Environment Variables

# Download the official Alpine image
sudo docker pull alpine:latest

# Run a container with an environment variable
sudo docker run -d --name env-test -e MESSAGE="Hello from Docker!" alpine:latest sleep 3600

# Print the environment variable from inside the container
sudo docker exec env-test printenv MESSAGE

# Inspect the complete container configuration
sudo docker inspect env-test

# Display only the stored environment variables
sudo docker inspect --format='{{.Config.Env}}' env-test

# Stop the container
sudo docker stop env-test

# Remove the container
sudo docker rm env-test

# List all containers to verify removal
sudo docker ps -a


# Why Environment Variables Are Useful:

# 1. They allow us to configure applications without changing source code.
# 2. They make it easy to use different settings in different environments.
# 3. They help pass configuration values to Docker containers.
# 4. They can keep configuration separate from the application code.

# Example:
# MESSAGE=Hello from Docker!
# The application can read this value from its environment.


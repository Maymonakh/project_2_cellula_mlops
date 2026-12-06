#!/bin/bash

# Assignment 15 - Set Resource Limits and Inspect Usage

# Run Alpine container with memory and CPU limits
sudo docker run -d \
  --name resource-test \
  --memory="256m" \
  --cpus="0.5" \
  alpine:latest \
  sleep 3600

# Check running containers
sudo docker ps

# Generate a small amount of CPU activity
sudo docker exec resource-test sh -c 'i=0; while [ $i -lt 1000000 ]; do i=$((i+1)); done'

# Inspect container resource usage
sudo docker stats resource-test

# Confirm configured memory and CPU limits
sudo docker inspect resource-test --format='Memory: {{.HostConfig.Memory}} bytes | NanoCpus: {{.HostConfig.NanoCpus}}'

# Stop the container
sudo docker stop resource-test

# Verify container status
sudo docker ps -a --filter name=resource-test

# Explanation:
# --memory limits the container memory usage to 256 MB.
# --cpus limits the container to half of one CPU.
# docker stats displays real-time resource usage.
# docker inspect confirms the configured resource limits.
#
# Resource limits are important because multiple containers
# may share the same host resources.
# Without limits, one container could consume too much RAM
# or CPU and affect other containers and applications.
# Limits help prevent resource exhaustion and improve
# system stability and resource management.

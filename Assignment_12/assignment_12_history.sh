#!/bin/bash

# Assignment 12 - Use .dockerignore Effectively

# Display the application files
cat app.py
cat requirements.txt
cat Dockerfile

# Create the .dockerignore file
cat .dockerignore

# Create temporary files and directories for testing
mkdir -p .venv __pycache__ .git temp
touch .venv/test.txt
touch __pycache__/test.pyc
touch .git/test.txt
touch temp/test.tmp
touch debug.log
touch .env

# Build the Docker image
sudo docker build --no-cache -t python-greeting-app:1.1 .

# Inspect the application directory inside the image
sudo docker run --rm --entrypoint sh python-greeting-app:1.1 -c "ls -la /app"

# Run the Python application
sudo docker run --rm python-greeting-app:1.1


# Explanation:

# .dockerignore:
# Excludes unnecessary files and directories from the build context.

# Excluded files:
# Virtual environments, Python cache, Git metadata,
# temporary files, log files, IDE settings, and environment files.

# Verification:
# The Docker build context was only 324 bytes.
# The /app directory contained only app.py and requirements.txt.
# The Python application ran successfully.

# Benefits:
# .dockerignore reduces the build context size and build time.
# It prevents unnecessary files from being copied.
# It also helps avoid exposing sensitive files such as .env.

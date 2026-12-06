# Use the official Python image
FROM python:3.12-slim

# Set the working directory
WORKDIR /app

# Copy the requirements file
COPY requirements.txt .

# Install Python dependencies inside the image
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application source code
COPY app.py .

# Run the application
CMD ["python", "app.py"]

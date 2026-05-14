# Use official Python image
FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Copy files into container
COPY . .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Run Python script
CMD ["python", "app.py"]
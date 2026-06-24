FROM python:3.11-slim

WORKDIR /app

# Install dependencies first (for docker layer caching)
COPY requirements-headless.txt /app/
RUN pip install --no-cache-dir -r requirements-headless.txt

# Copy source code
COPY . /app/

# Expose gateway port
EXPOSE 8000

# Run in headless mode
ENTRYPOINT ["python", "main.py", "--headless"]

FROM python:3.11-slim

WORKDIR /app

# Install system dependencies for psycopg2 and lxml
RUN apt-get update && apt-get install -y \
    gcc \
    libpq-dev \
    libxml2-dev \
    libxslt-dev \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Set environment variable to ensure logs are displayed immediately
ENV PYTHONUNBUFFERED=1

CMD ["python", "-m", "app.main"]

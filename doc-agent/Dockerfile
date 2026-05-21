FROM python:3.11-slim

WORKDIR /app

# Install system deps (needed for some llama-index parsers)
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies first (cached layer)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY config.py ingest.py graph.py main.py ./

# Copy docs (can be overridden with a bind mount at runtime)
COPY docs/ ./docs/

# Storage dir for the vector index
RUN mkdir -p ./storage

COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

ENTRYPOINT ["/entrypoint.sh"]

#!/usr/bin/env bash
# entrypoint.sh
set -e

OLLAMA_HOST="${OLLAMA_HOST:-http://ollama:11434}"
LLM_MODEL="${OLLAMA_LLM_MODEL:-llama3.2:3b}"
EMBED_MODEL="${OLLAMA_EMBED_MODEL:-nomic-embed-text}"

# ----------------------------------------------------------------
# 1. Wait for Ollama — with timeout and visible retry counter
# ----------------------------------------------------------------
echo "⏳ Waiting for Ollama at ${OLLAMA_HOST}..."
MAX_RETRIES=40
RETRY=0
until curl -sf --max-time 5 "${OLLAMA_HOST}/api/tags" > /dev/null 2>&1; do
    RETRY=$((RETRY + 1))
    if [ "$RETRY" -ge "$MAX_RETRIES" ]; then
        echo "❌ Ollama not reachable after ${MAX_RETRIES} attempts. Diagnostics:"
        curl -v --max-time 5 "${OLLAMA_HOST}/api/tags" 2>&1 || true
        exit 1
    fi
    echo "   Attempt ${RETRY}/${MAX_RETRIES} — retrying in 3s..."
    sleep 3
done
echo "✅ Ollama is up."

# ----------------------------------------------------------------
# 2. Pull models (no-op if already downloaded)
# ----------------------------------------------------------------
echo "📦 Pulling LLM model: ${LLM_MODEL}..."
curl -sf --max-time 600 -X POST "${OLLAMA_HOST}/api/pull" \
    -H "Content-Type: application/json" \
    -d "{\"name\": \"${LLM_MODEL}\"}" | tail -1

echo "📦 Pulling embedding model: ${EMBED_MODEL}..."
curl -sf --max-time 600 -X POST "${OLLAMA_HOST}/api/pull" \
    -H "Content-Type: application/json" \
    -d "{\"name\": \"${EMBED_MODEL}\"}" | tail -1

echo "✅ Models ready."

# ----------------------------------------------------------------
# 3. Build the vector index if storage is empty
# ----------------------------------------------------------------
if [ -z "$(ls -A ./storage 2>/dev/null)" ]; then
    echo "🔢 No index found — running ingest.py..."
    python ingest.py
else
    echo "✅ Index already exists — skipping ingest."
fi

# ----------------------------------------------------------------
# 4. Start the agent
# ----------------------------------------------------------------
echo "🚀 Starting doc-agent..."
exec python main.py

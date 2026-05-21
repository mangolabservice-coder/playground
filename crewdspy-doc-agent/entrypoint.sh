#!/bin/bash
set -e

OLLAMA_HOST="${OLLAMA_HOST:-http://ollama:11434}"
OLLAMA_LLM_MODEL="${OLLAMA_LLM_MODEL:-llama3.2:3b}"
OLLAMA_EMBED_MODEL="${OLLAMA_EMBED_MODEL:-nomic-embed-text}"

echo "⏳ Waiting for Ollama at ${OLLAMA_HOST}..."
MAX_RETRIES=40
RETRY=0
until curl -sf --max-time 5 "${OLLAMA_HOST}/api/tags" > /dev/null 2>&1; do
    RETRY=$((RETRY + 1))
    if [ "$RETRY" -ge "$MAX_RETRIES" ]; then
        echo "❌ Ollama not reachable after ${MAX_RETRIES} attempts. Exiting."
        exit 1
    fi
    echo "   Attempt ${RETRY}/${MAX_RETRIES} — retrying in 3s..."
    sleep 3
done
echo "✅ Ollama is up."

echo "📦 Pulling ${OLLAMA_LLM_MODEL}..."
ollama pull "${OLLAMA_LLM_MODEL}"

echo "📦 Pulling ${OLLAMA_EMBED_MODEL}..."
ollama pull "${OLLAMA_EMBED_MODEL}"

if [ ! -f "/app/storage/index_store.json" ]; then
    echo "🔢 Building vector index..."
    python ingest.py
else
    echo "📚 Index exists — skipping ingestion."
fi

echo ""
echo "🚀 Starting crewdspy-doc-agent..."
echo ""
exec python main.py

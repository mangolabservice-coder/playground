#!/bin/bash
set -e

OLLAMA_HOST="${OLLAMA_HOST:-http://ollama:11434}"
ROUTER_MODEL="${ROUTER_MODEL:-llama3.2:1b}"
ANSWER_MODEL="${ANSWER_MODEL:-llama3.2:3b}"
DOCS_EMBED_MODEL="${DOCS_EMBED_MODEL:-nomic-embed-text}"
DB_EMBED_MODEL="${DB_EMBED_MODEL:-nomic-embed-text}"

# ── Wait for Ollama ───────────────────────────────────────────────────────────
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

# ── Pull models ───────────────────────────────────────────────────────────────
pull_model() {
    MODEL=$1
    echo "📦 Pulling ${MODEL}..."
    ollama pull "${MODEL}"
    echo "✅ ${MODEL} ready."
}

pull_model "${ROUTER_MODEL}"
pull_model "${ANSWER_MODEL}"

# Pull embed models (deduplicate if they're the same)
pull_model "${DOCS_EMBED_MODEL}"
if [ "${DB_EMBED_MODEL}" != "${DOCS_EMBED_MODEL}" ]; then
    pull_model "${DB_EMBED_MODEL}"
fi

# ── Seed database (only if data/knowledge.db doesn't exist) ──────────────────
if [ ! -f "/app/data/knowledge.db" ]; then
    echo "🗄️  Seeding database..."
    python db_setup.py
else
    echo "🗄️  Database already exists — skipping seed."
fi

# ── Build indexes (only if storage dirs are empty) ───────────────────────────
DOCS_INDEX_EMPTY=true
DB_INDEX_EMPTY=true

[ -f "/app/storage/docs_index/index_store.json" ] && DOCS_INDEX_EMPTY=false
[ -f "/app/storage/db_index/index_store.json"   ] && DB_INDEX_EMPTY=false

if $DOCS_INDEX_EMPTY || $DB_INDEX_EMPTY; then
    echo "🔢 Building vector indexes..."
    python ingest.py
else
    echo "📚 Indexes already exist — skipping ingestion."
fi

# ── Start the agent ───────────────────────────────────────────────────────────
echo ""
echo "🚀 Starting multi-rag agent..."
echo ""
exec python main.py

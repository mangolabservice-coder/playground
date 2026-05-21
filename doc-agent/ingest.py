"""
ingest.py — document ingestion & index persistence
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Frameworks used
───────────────
  LlamaIndex      llama-index-core
                    · SimpleDirectoryReader  — loads .txt / .md / .pdf from docs/
                    · VectorStoreIndex       — builds an in-memory FAISS-style
                                               vector index over the chunks
                    · StorageContext         — manages on-disk persistence
                    · Settings               — global LLM + embed model config
                    · load_index_from_storage— reloads a saved index (no re-embed)

  config.py       get_llama_index_models()
                    · Injects the active Ollama or OpenAI LLM + embedding model
                      into LlamaIndex Settings before indexing

Role in the system
──────────────────
  Ingestion pipeline (run once, or when docs change):
    1. Load   — SimpleDirectoryReader reads all files in docs/
    2. Chunk  — LlamaIndex splits documents into 512-token chunks (64 overlap)
    3. Embed  — OllamaEmbedding / OpenAIEmbedding converts each chunk to a vector
    4. Index  — VectorStoreIndex stores vectors in memory
    5. Persist— StorageContext writes index to storage/ as JSON files

  The load_index() function is called by main.py at agent startup to
  reload the persisted index instantly without re-embedding.

Usage
─────
  Run once (or whenever docs/ changes):
      python ingest.py
"""

import os
from pathlib import Path
from dotenv import load_dotenv

from llama_index.core import (
    SimpleDirectoryReader,
    VectorStoreIndex,
    StorageContext,
    Settings,
    load_index_from_storage,
)
load_dotenv()

from config import get_llama_index_models

BASE_DIR    = Path(__file__).parent
DOCS_DIR    = BASE_DIR / "docs"
STORAGE_DIR = BASE_DIR / "storage"

def build_index() -> VectorStoreIndex:
    llm, embed_model = get_llama_index_models()
    Settings.llm         = llm
    Settings.embed_model = embed_model
    Settings.chunk_size  = 512
    Settings.chunk_overlap = 64

    if not any(DOCS_DIR.iterdir()):
        raise FileNotFoundError(
            f"No documents found in {DOCS_DIR}/. "
            "Add .txt, .pdf, or .md files there and re-run."
        )

    print(f"📄 Loading documents from {DOCS_DIR}/...")
    documents = SimpleDirectoryReader(str(DOCS_DIR)).load_data()
    print(f"   Loaded {len(documents)} document(s).")

    print("🔢 Building vector index (embedding chunks)...")
    index = VectorStoreIndex.from_documents(documents, show_progress=True)

    STORAGE_DIR.mkdir(exist_ok=True)
    index.storage_context.persist(persist_dir=str(STORAGE_DIR))
    print(f"✅ Index saved to {STORAGE_DIR}/")
    return index


def load_index() -> VectorStoreIndex:
    """Load a previously built index from disk — fast, no re-embedding."""
    llm, embed_model = get_llama_index_models()
    Settings.llm         = llm
    Settings.embed_model = embed_model

    storage_context = StorageContext.from_defaults(persist_dir=str(STORAGE_DIR))
    index = load_index_from_storage(storage_context)
    return index


if __name__ == "__main__":
    build_index()

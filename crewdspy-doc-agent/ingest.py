"""
ingest.py — document ingestion & index persistence
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Frameworks used
───────────────
  LlamaIndex      llama-index-core
                    · SimpleDirectoryReader  — loads .txt / .md / .pdf from docs/
                    · VectorStoreIndex       — builds vector index over chunks
                    · StorageContext         — on-disk persistence
                    · Settings               — global embed model config
                    · load_index_from_storage— fast reload (no re-embedding)

  config.py       get_embed_model()
                    · Injects the active Ollama or OpenAI embedding model

Role in the system
──────────────────
  Identical to doc-agent's ingest.py — LlamaIndex is the data layer and
  does not change when the orchestration layer switches from LangGraph
  to CrewAI. This is the separation of concerns in action:

    LlamaIndex  → knows about documents, vectors, storage
    CrewAI      → knows about agents, tasks, roles
    DSPy        → knows about prompt signatures and optimization

  The index built here is loaded by main.py and passed to the
  DocumentSearchTool in tools.py, which CrewAI agents use at runtime.

Usage
─────
  python ingest.py      # run once, or when docs/ changes
"""

from pathlib import Path

from llama_index.core import (
    Settings,
    SimpleDirectoryReader,
    StorageContext,
    VectorStoreIndex,
    load_index_from_storage,
)

from config import get_embed_model

BASE_DIR    = Path(__file__).parent
DOCS_DIR    = BASE_DIR / "docs"
STORAGE_DIR = BASE_DIR / "storage"


def build_index() -> VectorStoreIndex:
    Settings.embed_model  = get_embed_model()
    Settings.llm          = None
    Settings.chunk_size   = 512
    Settings.chunk_overlap = 64

    if not DOCS_DIR.exists() or not any(DOCS_DIR.iterdir()):
        raise FileNotFoundError(
            f"No documents found in {DOCS_DIR}/. "
            "Add .txt, .pdf, or .md files and re-run."
        )

    print(f"📄 Loading documents from {DOCS_DIR}/...")
    docs = SimpleDirectoryReader(str(DOCS_DIR)).load_data()
    print(f"   Loaded {len(docs)} document(s).")

    print("🔢 Building vector index (embedding chunks)...")
    index = VectorStoreIndex.from_documents(docs, show_progress=True)

    STORAGE_DIR.mkdir(exist_ok=True)
    index.storage_context.persist(persist_dir=str(STORAGE_DIR))
    print(f"✅ Index saved to {STORAGE_DIR}/")
    return index


def load_index() -> VectorStoreIndex:
    """Reload persisted index — fast, no re-embedding."""
    Settings.embed_model = get_embed_model()
    Settings.llm         = None
    sc = StorageContext.from_defaults(persist_dir=str(STORAGE_DIR))
    return load_index_from_storage(sc)


if __name__ == "__main__":
    build_index()

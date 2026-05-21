"""
ingest.py — dual ingestion pipeline (docs + database)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Frameworks used
───────────────
  LlamaIndex      llama-index-core
                    · SimpleDirectoryReader  — loads docs/ (txt, md, pdf)
                    · Document               — wraps DB rows as indexable text
                    · VectorStoreIndex       — builds vector index over chunks
                    · StorageContext         — manages on-disk persistence
                    · Settings               — global LLM + embed model config
                    · load_index_from_storage— reloads saved index (no re-embed)

  sqlite3         Python standard library
                    · Reads all rows from team_members, projects, tech_notes
                    · Each row is converted to a human-readable text block
                      and wrapped in a LlamaIndex Document for indexing

  config.py       get_docs_embed_model() / get_db_embed_model()
                    · Two independently configured embedding models
                    · Same model by default, but can be changed per index

Key upgrade over doc-agent
──────────────────────────
  doc-agent had ONE index for documents.
  multi-rag has TWO separate indexes:

    storage/docs_index/  ← embeds chunks from docs/ using DOCS_EMBED_MODEL
    storage/db_index/    ← embeds DB rows using DB_EMBED_MODEL

  Each index has its own StorageContext and Settings so the embedding
  models and chunk sizes can be tuned independently.

  DB row → text conversion example:
    [team_members row]
    Name: Jorge L. Herrera | Title: Founder & Lead Engineer | ...
    Bio: Senior Computer Engineer at Collins Aerospace...
    Skills: Python, LangChain, LangGraph...

Usage
─────
  # First time (or when docs/ or database changes):
  python db_setup.py   # seed the database (only needed once)
  python ingest.py     # build both indexes

  # Reload without re-ingesting (used by main.py at startup):
  from ingest import load_docs_index, load_db_index
"""

import sqlite3
from pathlib import Path

from llama_index.core import (
    Document,
    Settings,
    SimpleDirectoryReader,
    StorageContext,
    VectorStoreIndex,
    load_index_from_storage,
)

from config import get_docs_embed_model, get_db_embed_model

BASE_DIR       = Path(__file__).parent
DOCS_DIR       = BASE_DIR / "docs"
DB_PATH        = BASE_DIR / "data" / "knowledge.db"
DOCS_INDEX_DIR = BASE_DIR / "storage" / "docs_index"
DB_INDEX_DIR   = BASE_DIR / "storage" / "db_index"


# ── Docs ingestion ────────────────────────────────────────────────────────────

def build_docs_index() -> VectorStoreIndex:
    """Load docs/, embed with DOCS_EMBED_MODEL, persist to storage/docs_index/."""
    Settings.embed_model = get_docs_embed_model()
    Settings.llm         = None          # no LLM needed during ingestion
    Settings.chunk_size  = 512
    Settings.chunk_overlap = 64

    if not DOCS_DIR.exists() or not any(DOCS_DIR.iterdir()):
        raise FileNotFoundError(f"No documents found in {DOCS_DIR}/.")

    print(f"📄 Loading documents from {DOCS_DIR}/...")
    docs = SimpleDirectoryReader(str(DOCS_DIR)).load_data()
    print(f"   Loaded {len(docs)} document(s).")

    print("🔢 Embedding document chunks...")
    index = VectorStoreIndex.from_documents(docs, show_progress=True)

    DOCS_INDEX_DIR.mkdir(parents=True, exist_ok=True)
    index.storage_context.persist(persist_dir=str(DOCS_INDEX_DIR))
    print(f"✅ Docs index saved → {DOCS_INDEX_DIR}/\n")
    return index


def load_docs_index() -> VectorStoreIndex:
    """Reload the persisted docs index — fast, no re-embedding."""
    Settings.embed_model = get_docs_embed_model()
    Settings.llm         = None
    sc = StorageContext.from_defaults(persist_dir=str(DOCS_INDEX_DIR))
    return load_index_from_storage(sc)


# ── Database ingestion ────────────────────────────────────────────────────────

def _db_rows_to_documents() -> list[Document]:
    """
    Read every row from the SQLite database and convert it to a LlamaIndex
    Document. Each document is a human-readable text block so the embedding
    model can capture the semantic meaning of structured fields.
    """
    if not DB_PATH.exists():
        raise FileNotFoundError(
            f"Database not found at {DB_PATH}. Run: python db_setup.py"
        )

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    documents = []

    # ── team_members ──
    cur.execute("SELECT * FROM team_members")
    for row in cur.fetchall():
        text = (
            f"[Team Member]\n"
            f"Name: {row['name']} | Title: {row['title']} | "
            f"Department: {row['department']} | Location: {row['location']}\n"
            f"Email: {row['email']}\n"
            f"Bio: {row['bio']}\n"
            f"Skills: {row['skills']}"
        )
        documents.append(Document(
            text=text,
            metadata={"source": "database", "table": "team_members", "name": row["name"]},
        ))

    # ── projects ──
    cur.execute("SELECT * FROM projects")
    for row in cur.fetchall():
        text = (
            f"[Project]\n"
            f"Name: {row['name']} | Status: {row['status']} | Type: {row['type']}\n"
            f"Started: {row['start_date']} | Team: {row['team']}\n"
            f"Description: {row['description']}\n"
            f"Tech Stack: {row['tech_stack']}\n"
            f"Notes: {row['notes']}"
        )
        documents.append(Document(
            text=text,
            metadata={"source": "database", "table": "projects", "name": row["name"]},
        ))

    # ── tech_notes ──
    cur.execute("SELECT * FROM tech_notes")
    for row in cur.fetchall():
        text = (
            f"[Tech Note] {row['topic']} ({row['category']})\n"
            f"{row['content']}\n"
            f"Tags: {row['tags']}"
        )
        documents.append(Document(
            text=text,
            metadata={"source": "database", "table": "tech_notes", "topic": row["topic"]},
        ))

    conn.close()
    return documents


def build_db_index() -> VectorStoreIndex:
    """Convert DB rows to Documents, embed with DB_EMBED_MODEL, persist to storage/db_index/."""
    Settings.embed_model = get_db_embed_model()
    Settings.llm         = None
    Settings.chunk_size  = 512
    Settings.chunk_overlap = 32

    print("🗄️  Reading database records...")
    db_docs = _db_rows_to_documents()
    print(f"   Converted {len(db_docs)} rows to documents.")

    print("🔢 Embedding database records...")
    index = VectorStoreIndex.from_documents(db_docs, show_progress=True)

    DB_INDEX_DIR.mkdir(parents=True, exist_ok=True)
    index.storage_context.persist(persist_dir=str(DB_INDEX_DIR))
    print(f"✅ DB index saved → {DB_INDEX_DIR}/\n")
    return index


def load_db_index() -> VectorStoreIndex:
    """Reload the persisted DB index — fast, no re-embedding."""
    Settings.embed_model = get_db_embed_model()
    Settings.llm         = None
    sc = StorageContext.from_defaults(persist_dir=str(DB_INDEX_DIR))
    return load_index_from_storage(sc)


# ── Entry point ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("=" * 60)
    print("multi-rag — ingestion pipeline")
    print("=" * 60)
    build_docs_index()
    build_db_index()
    print("🎉 Both indexes ready. Start the agent with: python main.py")

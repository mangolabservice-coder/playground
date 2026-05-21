"""
db_setup.py — SQLite database creation and seeding
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Frameworks used
───────────────
  sqlite3         Python standard library — no external dependency needed.
                  Creates data/knowledge.db with three tables.

Role in the system
──────────────────
  Structured knowledge source — complements the document corpus in docs/.
  While docs/ contains long-form text (wikis, reports, resumes),
  the database stores structured, queryable records:

    team_members  — people, roles, skills, contact info
    projects      — ongoing work, tech stacks, status
    tech_notes    — short reference entries (like a personal wiki)

  ingest.py reads every row from all three tables, converts each row into
  a human-readable text block, and embeds them into storage/db_index/.
  This makes the structured data searchable via semantic similarity,
  just like the documents — no SQL query needed from the agent.

Why SQLite?
──────────────────
  SQLite is a file-based relational database — zero server setup, no Docker
  service needed, and the .db file is a single portable file in data/.
  For production you would swap this for PostgreSQL + pgvector, which can
  store both the rows AND their embeddings in the same database.

Usage
─────
  python db_setup.py          # creates + seeds data/knowledge.db
  python db_setup.py --reset  # drops all tables and re-seeds
"""

import argparse
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "data" / "knowledge.db"


# ── Schema ───────────────────────────────────────────────────────────────────

SCHEMA = """
CREATE TABLE IF NOT EXISTS team_members (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    name        TEXT NOT NULL,
    title       TEXT,
    department  TEXT,
    location    TEXT,
    bio         TEXT,
    skills      TEXT,
    email       TEXT
);

CREATE TABLE IF NOT EXISTS projects (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    name        TEXT NOT NULL,
    status      TEXT,
    type        TEXT,
    description TEXT,
    tech_stack  TEXT,
    team        TEXT,
    start_date  TEXT,
    notes       TEXT
);

CREATE TABLE IF NOT EXISTS tech_notes (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    topic       TEXT NOT NULL,
    category    TEXT,
    content     TEXT,
    tags        TEXT
);
"""

# ── Seed data ─────────────────────────────────────────────────────────────────

TEAM_MEMBERS = [
    (
        "Jorge L. Herrera",
        "Founder & Lead Engineer",
        "Engineering",
        "Trujillo Alto, Puerto Rico",
        "Senior Computer Engineer at Collins Aerospace with a background in "
        "aerospace software, RAG systems, and compound AI architectures. "
        "NASA USRP alumnus and Purdue SURF Scholar. Passionate about "
        "democratizing AI education in Puerto Rico.",
        "Python, LangChain, LangGraph, LlamaIndex, PyTorch, Docker, FastAPI, "
        "RAG, LoRA, MLOps, C++, Java",
        "jherrera3@gmail.com",
    ),
    (
        "Sofia Reyes",
        "ML Research Engineer",
        "Research",
        "San Juan, Puerto Rico",
        "Specializes in fine-tuning large language models using LoRA and QLoRA. "
        "Leads the evaluation pipeline using RAGAS and LLM-as-judge patterns. "
        "Previously worked at a fintech startup on fraud detection models.",
        "PyTorch, Hugging Face, PEFT, LoRA, RAGAS, Python, scikit-learn",
        "sreyes@mangolab.ai",
    ),
    (
        "Andrés Colón",
        "Full-Stack Engineer",
        "Engineering",
        "Mayagüez, Puerto Rico",
        "Builds the web interfaces and API layer for MangóLab tools. "
        "Experienced in React, TypeScript, and FastAPI. Currently working on "
        "the MangóLab community portal and workshop registration system.",
        "React, TypeScript, FastAPI, PostgreSQL, Docker, Tailwind CSS",
        "acolon@mangolab.ai",
    ),
    (
        "Gabriela Torres",
        "Community Programs Coordinator",
        "Education",
        "Ponce, Puerto Rico",
        "Designs and facilitates AI/ML workshops for high school and university "
        "students across Puerto Rico. Bilingual (ES/EN) curriculum developer. "
        "Background in educational technology and community organizing.",
        "Curriculum design, workshop facilitation, Notion, Canva, Python basics",
        "gtorres@mangolab.ai",
    ),
    (
        "Miguel Ortiz",
        "DevOps & MLOps Engineer",
        "Infrastructure",
        "Bayamón, Puerto Rico",
        "Manages the CI/CD pipelines, Docker infrastructure, and experiment "
        "tracking for MangóLab projects. Implements MLflow for experiment "
        "logging and Langfuse for LLM observability. Kubernetes enthusiast.",
        "Docker, Kubernetes, GitHub Actions, MLflow, Langfuse, Terraform, "
        "Helm, Python, Bash",
        "mortiz@mangolab.ai",
    ),
]

PROJECTS = [
    (
        "AMPLIFY",
        "Active",
        "R&D",
        "A compound AI system architecture for mission-critical retrieval and "
        "orchestration. Implements multi-model routing, modular RAG with VALOR "
        "evaluation, DSPy-based prompt optimization, and Langfuse observability. "
        "Published as NASA/TM-20260000162 in collaboration with NASA Ames Research Center.",
        "Python, LangGraph, LlamaIndex, DSPy, Langfuse, Docker, FastAPI",
        "Jorge L. Herrera",
        "2025-09",
        "Referenced in 3 internal technical reports. Targets 95%+ retrieval recall@5.",
    ),
    (
        "multi-rag",
        "Active",
        "Open Source",
        "Educational project demonstrating multi-LLM orchestration with separate "
        "embedding pipelines for document and database sources. Built on top of "
        "doc-agent learnings. Features score-based routing, SQLite integration, "
        "and a dual-LLM architecture (router vs answerer).",
        "Python, LangGraph, LangChain, LlamaIndex, SQLite, Docker, Ollama",
        "Jorge L. Herrera",
        "2026-05",
        "Successor to doc-agent. Adds multi-source RAG and structured DB knowledge.",
    ),
    (
        "doc-agent",
        "Completed",
        "Open Source",
        "A local Document Q&A agent using LangChain, LangGraph, and LlamaIndex "
        "with Ollama for fully local inference. Demonstrates RAG, score-based "
        "routing, and Docker Compose deployment with no API keys required.",
        "Python, LangGraph, LangChain, LlamaIndex, Ollama, Docker",
        "Jorge L. Herrera",
        "2026-05",
        "Completed. Superseded by multi-rag for production use cases.",
    ),
    (
        "MangóLab Workshop Curriculum",
        "Planning",
        "Education",
        "A bilingual (ES/EN) AI/ML workshop series for Puerto Rico high school "
        "and university students. Covers ML fundamentals, RAG pipelines, prompt "
        "engineering, and AI ethics. Targets partnership with UPRM and the PR "
        "Department of Education.",
        "Python, Jupyter, Notion, Google Slides",
        "Gabriela Torres, Jorge L. Herrera",
        "2026-08",
        "Pilot workshop planned for August 2026 at UPRM Mayagüez campus.",
    ),
    (
        "MangóLab Community Portal",
        "In Progress",
        "Open Source",
        "A web application for MangóLab community members to register for "
        "workshops, track their learning progress, and access educational resources. "
        "Features bilingual support and integration with Notion for content management.",
        "React, TypeScript, FastAPI, PostgreSQL, Docker, Tailwind CSS",
        "Andrés Colón",
        "2026-04",
        "MVP expected Q3 2026. Authentication via GitHub OAuth.",
    ),
]

TECH_NOTES = [
    (
        "Score-Based RAG Routing",
        "RAG",
        "Instead of asking an LLM to classify whether a question needs document "
        "retrieval (unreliable with small models), use the cosine similarity score "
        "from the vector search itself. If the top retrieved chunk scores above a "
        "threshold (e.g. 0.62 for nomic-embed-text), the docs are relevant. "
        "This eliminates an LLM call and is more reliable for 1B models.",
        "RAG, routing, similarity, threshold, nomic-embed-text",
    ),
    (
        "Multi-Source RAG Architecture",
        "RAG",
        "When knowledge lives in both documents and a database, maintain two "
        "separate vector indexes with independent embedding configurations. "
        "At query time, retrieve from both indexes and compare top scores to "
        "decide the source: docs only, DB only, both (synthesize), or direct answer. "
        "This avoids a single flat index where document chunks and DB records "
        "compete for the same embedding space.",
        "RAG, multi-source, vector index, database, routing",
    ),
    (
        "LlamaIndex StorageContext",
        "LlamaIndex",
        "LlamaIndex's StorageContext manages persistence of a VectorStoreIndex "
        "to disk. After building an index, call index.storage_context.persist(persist_dir). "
        "To reload without re-embedding, use StorageContext.from_defaults(persist_dir=...) "
        "followed by load_index_from_storage(storage_context). "
        "Each index should have its own persist_dir to avoid collisions.",
        "LlamaIndex, StorageContext, persistence, vector index",
    ),
    (
        "LangGraph StateGraph Pattern",
        "LangGraph",
        "LangGraph's StateGraph defines agents as directed graphs where each node "
        "is a Python function that reads from and writes to a shared TypedDict state. "
        "add_messages is a special reducer that appends to the messages list instead "
        "of replacing it, enabling multi-turn conversation memory. Conditional edges "
        "route between nodes at runtime based on state values.",
        "LangGraph, StateGraph, AgentState, add_messages, routing",
    ),
    (
        "Ollama Model Management",
        "Infrastructure",
        "Ollama serves LLMs locally via a REST API on port 11434. Models are pulled "
        "with `ollama pull <model>` and stored in ~/.ollama/models. In Docker, use "
        "a named volume for /root/.ollama to persist models between container restarts. "
        "A healthcheck using `ollama list` confirms the server is ready before "
        "dependent services start.",
        "Ollama, Docker, model management, healthcheck",
    ),
    (
        "LoRA Fine-Tuning with Unsloth",
        "Fine-Tuning",
        "LoRA (Low-Rank Adaptation) adds small trainable adapter matrices to a frozen "
        "base model. Typical rank r=16, alpha=32. Unsloth accelerates LoRA training "
        "2-5x with custom CUDA kernels. QLoRA combines 4-bit quantization with LoRA "
        "for 70B fine-tuning on a single 48GB GPU. Adapter files are 10-100MB vs "
        "140GB+ for full model weights.",
        "LoRA, QLoRA, Unsloth, fine-tuning, PEFT, Hugging Face",
    ),
    (
        "RAGAS Evaluation Metrics",
        "Evaluation",
        "RAGAS (Retrieval Augmented Generation Assessment) measures RAG quality with: "
        "faithfulness (answer only uses retrieved context), answer relevance (answer "
        "addresses the question), context precision (retrieved chunks are relevant), "
        "context recall (relevant chunks were actually retrieved). Use RAGAS + "
        "LLM-as-judge with GPT-4o for automated evaluation pipelines.",
        "RAGAS, evaluation, RAG, faithfulness, recall, precision",
    ),
    (
        "pgvector vs FAISS vs Qdrant",
        "Vector Databases",
        "FAISS: C++ library, in-process, no persistence — best for prototyping and "
        "batch offline search. Qdrant: dedicated vector DB server, supports filtering, "
        "payloads, and named collections — best for production RAG. pgvector: "
        "PostgreSQL extension — best when your app already uses Postgres and you want "
        "vectors co-located with relational data. LlamaIndex supports all three.",
        "FAISS, Qdrant, pgvector, vector database, RAG",
    ),
]


# ── Setup function ────────────────────────────────────────────────────────────

def setup(reset: bool = False):
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    cur  = conn.cursor()

    if reset:
        cur.executescript(
            "DROP TABLE IF EXISTS team_members;"
            "DROP TABLE IF EXISTS projects;"
            "DROP TABLE IF EXISTS tech_notes;"
        )
        print("🗑️  Existing tables dropped.")

    cur.executescript(SCHEMA)

    cur.executemany(
        "INSERT INTO team_members (name, title, department, location, bio, skills, email) "
        "VALUES (?, ?, ?, ?, ?, ?, ?)",
        TEAM_MEMBERS,
    )
    cur.executemany(
        "INSERT INTO projects (name, status, type, description, tech_stack, team, start_date, notes) "
        "VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
        PROJECTS,
    )
    cur.executemany(
        "INSERT INTO tech_notes (topic, category, content, tags) "
        "VALUES (?, ?, ?, ?)",
        TECH_NOTES,
    )

    conn.commit()
    conn.close()

    print(f"✅ Database ready at {DB_PATH}")
    print(f"   team_members : {len(TEAM_MEMBERS)} rows")
    print(f"   projects     : {len(PROJECTS)} rows")
    print(f"   tech_notes   : {len(TECH_NOTES)} rows")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Set up the knowledge database.")
    parser.add_argument("--reset", action="store_true", help="Drop and recreate all tables.")
    args = parser.parse_args()
    setup(reset=args.reset)

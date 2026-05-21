# multi-rag

A compound AI agent that combines **two LLMs**, **two vector indexes**, and a
**SQLite database** to answer questions from multiple knowledge sources simultaneously.

Built on the lessons learned from [doc-agent](../doc-agent/), this project
demonstrates production patterns for multi-source RAG orchestration.

---

## What's new vs. doc-agent

| Feature | doc-agent | multi-rag |
|---|---|---|
| LLMs | 1 (llama3.2:1b) | **2** (1b router + 3b answerer) |
| Knowledge sources | 1 (docs/) | **2** (docs/ + SQLite database) |
| Vector indexes | 1 (flat) | **2** (docs_index + db_index) |
| Embedding configs | 1 | **2** (independently tunable) |
| Routing paths | 2 (docs / general) | **4** (docs / db / both / general) |
| Structured data | ❌ | ✅ SQLite (team_members, projects, tech_notes) |
| Score display | 1 score | **2 scores** (docs + db) |

---

## Architecture

```
question
   │
   ▼
[retrieve_all]
   · queries docs_index  (nomic-embed-text)
   · queries db_index    (nomic-embed-text, independently configurable)
   · computes two top similarity scores
   │
   ├── docs_score ≥ 0.62  AND  db_score ≥ 0.62  →  [synthesize]
   │                                                  llama3.2:3b answers
   │                                                  using BOTH sources
   │
   ├── docs_score ≥ 0.62  AND  db_score < 0.62  →  [generate_from_docs]
   │                                                  llama3.2:3b answers
   │                                                  from doc chunks
   │
   ├── docs_score < 0.62  AND  db_score ≥ 0.62  →  [generate_from_db]
   │                                                  llama3.2:3b answers
   │                                                  from DB records
   │
   └── both < 0.62                              →  [direct_answer]
                                                    llama3.2:3b answers
                                                    from general knowledge
```

Each response shows a route badge + both scores:
```
Agent 🗄️  database (docs=0.41  db=0.79):
Agent 📄 docs      (docs=0.74  db=0.38):
Agent 🔀 both      (docs=0.71  db=0.68):
Agent 💡 general   (docs=0.28  db=0.31):
```

---

## Project structure

```
multi-rag/
├── docs/                       ← long-form knowledge (md, txt, pdf)
│   └── ai_strategy_2026.md
├── data/                       ← SQLite database (created at runtime)
│   └── knowledge.db
├── storage/
│   ├── docs_index/             ← LlamaIndex index for documents
│   └── db_index/               ← LlamaIndex index for DB records
│
├── config.py     · Two LLMs (router + answerer) + two embed configs
├── db_setup.py   · Creates and seeds the SQLite database
├── ingest.py     · Embeds docs/ and DB rows into separate indexes
├── graph.py      · LangGraph: 5 nodes, 4 routing paths
├── main.py       · CLI entry point
│
├── Dockerfile
├── docker-compose.yml
├── entrypoint.sh
├── requirements.txt
└── .env.example
```

---

## Quick start — Docker (recommended)

```bash
cd multi-rag

# 1. Build and start everything
docker compose up --build -d

# 2. Watch startup (Ollama health → model pulls → DB seed → indexing → agent)
docker compose logs -f multi-rag

# 3. Attach to the interactive agent
docker compose attach multi-rag
```

The entrypoint automatically:
- Waits for Ollama to become healthy
- Pulls `llama3.2:1b`, `llama3.2:3b`, and `nomic-embed-text`
- Seeds `data/knowledge.db` (only on first run)
- Builds both vector indexes (only if `storage/` is empty)
- Starts the CLI

---

## Quick start — Local (no Docker)

```bash
cd multi-rag

# Copy and edit environment config
cp .env.example .env
# Edit OLLAMA_HOST=http://localhost:11434 (default)

pip install -r requirements.txt

# Seed the database (creates data/knowledge.db)
python db_setup.py

# Build both indexes
python ingest.py

# Start the agent
python main.py
```

> Requires Ollama running locally: https://ollama.ai

---

## Try these questions

Test the different routing paths:

| Question | Expected route |
|---|---|
| `Who is Sofia Reyes?` | 🗄️ database |
| `What skills does Andrés Colón have?` | 🗄️ database |
| `What is the AMPLIFY project?` | 🔀 both (in docs AND db) |
| `What is MangóLab's budget for 2026?` | 📄 docs |
| `What workshops are planned for 2026?` | 🔀 both |
| `What is the score-based RAG routing technique?` | 🗄️ database (tech_notes) |
| `What is the capital of Puerto Rico?` | 💡 general |
| `Explain the difference between FAISS and Qdrant` | 🗄️ database (tech_notes) |

---

## Tuning the similarity thresholds

The route badges show both similarity scores on every response:
```
Agent 🗄️  database (docs=0.41  db=0.79):
```

If a general-knowledge question hits docs or db, raise the threshold:
```python
# graph.py
DOCS_THRESHOLD = 0.65   # was 0.62
DB_THRESHOLD   = 0.65
```

If a genuine doc/db question is routed to general, lower it.

---

## Adding your own data

**Add documents:**
```bash
cp my_report.pdf multi-rag/docs/
docker compose exec multi-rag python ingest.py
```

**Add database records:**
Edit `db_setup.py` — add rows to `TEAM_MEMBERS`, `PROJECTS`, or `TECH_NOTES`,
then run:
```bash
docker compose exec multi-rag python db_setup.py --reset
docker compose exec multi-rag python ingest.py
```

**Add a new table:**
1. Add `CREATE TABLE` to `SCHEMA` in `db_setup.py`
2. Add seed data and insert logic
3. Add a new `cur.execute(...)` block in `_db_rows_to_documents()` in `ingest.py`
4. Re-run `db_setup.py --reset` and `ingest.py`

---

## Key commands

| Action | Command |
|---|---|
| Rebuild after code changes | `docker compose down && docker compose up --build -d` |
| Re-seed database | `docker compose exec multi-rag python db_setup.py --reset` |
| Re-index (docs + db) | `docker compose exec multi-rag python ingest.py` |
| Connect to agent | `docker compose attach multi-rag` |
| View logs | `docker compose logs -f multi-rag` |
| Inspect database | `sqlite3 data/knowledge.db` |

---

## What you learned building this

| Concept | Where it shows up |
|---|---|
| Multi-LLM architecture | `config.py` — `get_router_llm()` vs `get_answer_llm()` |
| Separate embedding configs | `config.py` — `get_docs_embed_model()` vs `get_db_embed_model()` |
| DB rows as vector embeddings | `ingest.py` — `_db_rows_to_documents()` |
| Dual-index retrieval | `graph.py` — `retrieve_all_node()` |
| Multi-source routing | `graph.py` — `DOCS_THRESHOLD` / `DB_THRESHOLD` |
| Synthesize from both | `graph.py` — `synthesize_node()` |
| Score-based routing | Learned from doc-agent's LLM-router failures |

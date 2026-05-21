# doc-agent

A document Q&A agent that shows how **LlamaIndex**, **LangChain**, and **LangGraph** fit together — each doing what it's best at. Supports both **OpenAI** (cloud) and **Ollama** (fully local, runs inside Docker) as the LLM/embedding provider.

---

## What each library does here

```
┌─────────────────────────────────────────────────────────────────┐
│                        doc-agent                                │
│                                                                 │
│  LlamaIndex ──► indexes your docs + retrieves relevant chunks  │
│  LangGraph  ──► orchestrates the agent as a stateful graph     │
│  LangChain  ──► wraps the LLM + formats prompts + CLI loop     │
└─────────────────────────────────────────────────────────────────┘
```

## How the agent thinks

```
[START]
   ↓
[route]         ← "Does this question need my docs, or can I answer from general knowledge?"
   ↓       ↓
[retrieve]  [direct_answer]
(LlamaIndex)    ↓
   ↓          [END]
[generate]
   ↓
[END]
```

---

## How your documents get indexed (deep dive)

Understanding what happens under the hood makes the system much easier to debug and extend.

### Phase 1 — Ingestion (runs once, or when docs change)

```
./docs/your-file.txt
        ↓
LlamaIndex splits it into chunks of ~512 tokens each
        ↓
Each chunk is sent to Ollama (nomic-embed-text model)
        ↓
nomic-embed-text converts each text chunk → 768 numbers (a vector)
        ↓
All vectors + raw text saved to ./storage/
```

### Phase 2 — Every question you ask

```
You type: "Where did Jorge go to school?"
        ↓
LangChain sends question to [route] node  ← LangGraph manages this flow
        ↓
llama3.2:1b decides: "docs" or "direct"
        ↓  (decides "docs")
LlamaIndex converts your question → vector (same nomic-embed-text)
        ↓
LlamaIndex searches ./storage/ for the 5 most similar vectors
  → finds the EDUCATION section (high cosine similarity score)
        ↓
LangGraph passes those raw text chunks to [generate] node
        ↓
LangChain feeds chunks + question to llama3.2:1b
        ↓
llama3.2:1b reads the actual document text and answers
```

### Who does what — one-line summary

| Library | Role | Model used |
|---|---|---|
| **LlamaIndex** | Chunks docs, creates embeddings, searches the index | `nomic-embed-text` |
| **LangGraph** | Decides the path: route → retrieve → generate | `llama3.2:1b` |
| **LangChain** | Wraps the LLM, formats prompts, drives the CLI | `llama3.2:1b` |

Two completely different models run simultaneously — `nomic-embed-text` for semantic search, `llama3.2:1b` for language understanding and generation. Neither ever leaves your machine.

---

## What lives inside ./storage/

LlamaIndex persists the index as five JSON files. Here's what each one contains:

```
storage/
├── default__vector_store.json   ← THE VECTORS  (largest file, ~2-3 MB)
├── docstore.json                ← THE RAW CHUNKS (original text, ~800 KB)
├── index_store.json             ← THE METADATA  (index type, ID, node map)
├── graph_store.json             ← UNUSED (empty — for Knowledge Graph indexes)
└── image__vector_store.json     ← UNUSED (empty — for multi-modal/image indexes)
```

**`default__vector_store.json`** — One 768-number vector per chunk:
```json
{
  "embedding_dict": {
    "chunk-id-abc": [0.0546, -0.0046, -0.1559, -0.0497, 0.0079, ...],
                    // ←————————————— 768 floats ——————————————→
    "chunk-id-def": [0.0231, -0.1102, 0.0872, ...]
  }
}
```
These numbers are what `nomic-embed-text` produces when it "reads" your document. They capture semantic meaning — similar topics produce similar numbers. This is what powers the search.

**`docstore.json`** — The raw text for every chunk:
```json
{
  "docstore/data": {
    "chunk-id-abc": {
      "__data__": {
        "text": "JORGE L. HERRERA\nSenior Computer Engineer · AI/ML...",
        "metadata": { "file_name": "jorge_herrera_resume.txt" }
      }
    }
  }
}
```
After vector search finds the closest chunk IDs, the system looks them up here to retrieve the actual words that get sent to the LLM.

**`index_store.json`** — Bookkeeping metadata:
```json
{
  "index_store/data": {
    "b7795d2c-...": {
      "__type__": "vector_store",
      "index_id": "b7795d2c-..."
    }
  }
}
```
Tells LlamaIndex which index exists and how to reload it. The index ID is stable — it's what `load_index_from_storage()` uses to find and reload the right index.

### The search in numbers

```
Your question → nomic-embed-text → [0.023, -0.11, 0.087, ...]  (768 numbers)
                                           ↓
                     Compare against every stored vector using cosine similarity:
                     Chunk 1 (education section): similarity = 0.87  ← closest
                     Chunk 2 (skills section):    similarity = 0.71
                     Chunk 3 (experience):         similarity = 0.63
                                           ↓
                     Return top-5 chunks → feed text to llama3.2:1b
```

Cosine similarity ranges from -1 to 1. In practice, scores above 0.6 indicate good semantic matches. The education section scores high for "school" questions because `nomic-embed-text` understands that "university", "degree", "B.S.", and "school" all exist in the same semantic neighborhood.

### Note on PDF parsing

Plain `.txt` and `.md` files index perfectly. PDFs can cause issues — some PDF generators (design tools like Canva, Adobe InDesign, PDFs with custom fonts) store text as encoded binary streams that `pypdf` extracts as garbage. If a PDF produces garbled chunks, convert it to `.txt` first:

```bash
# Quick check: does your PDF parse cleanly?
docker exec doc-agent-app python -c "
import os; os.environ['LLM_PROVIDER']='ollama'; os.environ['OLLAMA_HOST']='http://ollama:11434'
from ingest import load_index
index = load_index()
retriever = index.as_retriever(similarity_top_k=3)
nodes = retriever.retrieve('test query')
for n in nodes:
    print(n.metadata.get('file_name'), '|', n.get_content()[:100])
"
```

If the output looks like `S&Dmo-JZG<x^*5a#tkE+/gN%` — it's garbled. Convert the PDF to `.txt` and re-index.

---

## Option A — Run with Docker + Ollama (fully local, no API key needed)

This is the recommended path. Everything runs locally inside Docker: the Ollama LLM server and the agent itself.

### Prerequisites
- [Docker Desktop](https://www.docker.com/products/docker-desktop/) installed and running

### 1. Start the stack

```bash
cd doc-agent
docker compose up --build
```

What happens automatically:
1. **Ollama** container starts (serves models on port 11434)
2. **doc-agent** container waits for Ollama to be ready
3. Agent pulls `llama3.2:3b` (LLM) and `nomic-embed-text` (embeddings) — ~3 GB total, first run only
4. Agent indexes `./docs/` and starts the interactive CLI

> **First run note:** model downloads can take a few minutes depending on your internet connection. Subsequent runs are instant because models are stored in the `ollama-models` Docker volume.

### 2. Chat

The interactive CLI starts automatically in the terminal. Type your question and press Enter.

```
You: What is the vacation policy?
Agent 📄 from docs:
  All full-time employees receive 15 days of paid vacation per year...

You: What is Python?
Agent 💡 general knowledge:
  Python is a high-level, interpreted programming language...
```

### 3. Add your own documents

Drop `.txt`, `.pdf`, or `.md` files into `./docs/` on your host. The folder is bind-mounted into the container, so the agent sees them immediately.

To re-index after adding documents:

```bash
docker compose run --rm doc-agent python ingest.py
docker compose restart doc-agent
```

### Change the model

Edit `docker-compose.yml`:

```yaml
environment:
  OLLAMA_LLM_MODEL:   llama3.1:8b      # bigger, smarter, needs ~8 GB RAM
  OLLAMA_EMBED_MODEL: mxbai-embed-large  # higher-quality embeddings
```

Then rebuild: `docker compose up --build`

### GPU acceleration (NVIDIA)

Uncomment the `deploy` block in `docker-compose.yml` and ensure `nvidia-container-toolkit` is installed on your host:

```yaml
deploy:
  resources:
    reservations:
      devices:
        - driver: nvidia
          count: all
          capabilities: [gpu]
```

---

## Option B — Run locally with OpenAI

No Docker needed. Uses OpenAI's API for LLM and embeddings.

### 1. Install

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env — add your OPENAI_API_KEY
```

### 2. Index and run

```bash
python ingest.py    # build the vector index (once)
python main.py      # start the agent
```

---

## Provider comparison

| | Ollama (Docker) | OpenAI |
|---|---|---|
| Cost | Free (runs locally) | Pay per token |
| Privacy | 100% local — nothing leaves your machine | Data sent to OpenAI |
| Setup | Docker only | API key only |
| Speed | Depends on your CPU/GPU | Fast (cloud) |
| Quality | Good (llama3.2:1b) / Great (llama3.1:8b+) | Excellent (gpt-4o) |
| Internet required | Only for first model download | Always |

---

## Project structure

```
doc-agent/
├── docs/                  ← put your documents here
│   └── sample.md          ← included sample (ACME Corp handbook)
├── storage/               ← LlamaIndex vector index (auto-created)
├── config.py              ← provider abstraction (OpenAI ↔ Ollama)
├── ingest.py              ← LlamaIndex: load, chunk, embed, save index
├── graph.py               ← LangGraph: stateful agent graph
├── main.py                ← LangChain: LLM setup + CLI entry point
├── entrypoint.sh          ← Docker: waits for Ollama, pulls models, starts agent
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
└── README.md
```

## Architecture diagram (Docker mode)

```
┌─────────────────────────────── Docker network ───────────────────────────┐
│                                                                           │
│  ┌──────────────────────┐        HTTP :11434        ┌─────────────────┐  │
│  │     doc-agent        │ ◄────────────────────────► │     ollama      │  │
│  │                      │                            │                 │  │
│  │  LlamaIndex (ingest) │  embed text / generate     │  llama3.2:3b   │  │
│  │  LangGraph  (route)  │ ──────────────────────────► │  nomic-embed   │  │
│  │  LangChain  (CLI)    │                            │                 │  │
│  └──────────────────────┘                            └─────────────────┘  │
│           │                                                   │           │
│    ./docs (bind mount)                            ollama-models (volume)  │
│    doc-index (volume)                                                     │
└───────────────────────────────────────────────────────────────────────────┘
         ↑
    your terminal  (docker compose up → interactive CLI)
```

## Extending this project

| What to add | How |
|---|---|
| Switch to a bigger model | Change `OLLAMA_LLM_MODEL` in `docker-compose.yml` |
| Add PDF support | `pip install pypdf` — `SimpleDirectoryReader` handles it automatically |
| Add a web UI | Wrap `main.py` logic in a FastAPI endpoint |
| Stream responses | Use `app.stream()` instead of `app.invoke()` in `main.py` |
| Persist chat history | Save `conversation_history` to a file between sessions |
| Add more tools/nodes | Add new nodes to the LangGraph graph in `graph.py` |

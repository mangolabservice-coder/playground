# mcp-learn — MCP + two local LLMs (Docker)

Sandbox for **[Model Context Protocol (MCP)](https://modelcontextprotocol.io)** where:

- An **MCP server** exposes tools (including **`ask_primary_llm`** and **`ask_secondary_llm`**).
- Two **[Ollama](https://ollama.com)** containers run **two separate LLM stacks** (different volumes; optionally different model tags).
- The **agent** does **not** call Ollama directly — it only calls MCP tools so you can see **orchestration through MCP**.

| Piece | Role |
|-------|------|
| **`ollama-primary` / `ollama-secondary`** | Two inference servers (`ollama/ollama`), bootstrap pulls `${OLLAMA_*_MODEL}` on first boot |
| **`server/`** | FastMCP + **streamable HTTP** (`http://…:8765/mcp`): arithmetic tools + **`ask_primary_llm`** / **`ask_secondary_llm`** → HTTP to each Ollama |
| **`agent/`** | MCP client: default **`AGENT_MODE=dual_llm`** chains both LLM tools; **`AGENT_MODE=math`** keeps the tiny arithmetic demo |

## Mental model

```text
┌──────────┐   MCP tools             ┌─────────────┐         ┌─────────────────┐
│  Agent   │ ── ask_primary_llm ───► │ MCP server  │ ─HTTP──►│ Ollama primary  │
│ (client) │ ── ask_secondary_llm ─► │  (FastMCP)   │ ─HTTP──►│ Ollama secondary│
└──────────┘   list_tools / …       └─────────────┘         └─────────────────┘
```

The **models are not inside MCP** — MCP only routes **tool calls**. The server implements those tools by POSTing to Ollama (`/api/generate`). Swap Ollama for any HTTP LLM using the same pattern.

## Prerequisites

- Docker Engine + Compose v2
- Disk + patience for **first-time model pulls** (can take several minutes per model)

Published ports (defaults):

| Host | Service |
|------|---------|
| **8766** | MCP streamable HTTP → **`http://localhost:8766/mcp`** |
| **21434** | Ollama primary API (**debug only**); override with **`OLLAMA_PRIMARY_PUBLISH_PORT`** |
| **21435** | Ollama secondary (**debug only**); override with **`OLLAMA_SECONDARY_PUBLISH_PORT`** |

**Why not 11434?** Desktop **Ollama** on macOS usually listens on **`localhost:11434`**. Those bindings conflict with Compose. Between containers, **`mcp-server` still uses `http://ollama-primary:11434`** (internal Docker DNS — unrelated to host ports).
## Run the full stack

```bash
cd mcp-learn
docker compose up --build
```

Startup order:

1. **`ollama-primary`** pulls its tag and becomes healthy (`ollama show "$OLLAMA_MODEL"` succeeds).
2. **`ollama-secondary`** starts **only after** primary is healthy — avoids two huge parallel downloads competing for RAM/disk on Docker Desktop.
3. **`mcp-server`** waits until **both** Ollamas are healthy.
4. **`agent`** runs the **dual LLM** demo: draft via **`ask_primary_llm`**, then critique via **`ask_secondary_llm`**.

### Override models or topic

Use a `.env` file (see [`.env.example`](./.env.example)) or export variables:

```bash
OLLAMA_PRIMARY_MODEL=llama3.2:1b OLLAMA_SECONDARY_MODEL=llama3.2:1b docker compose up --build
```

(Same weights are fine — you still have **two isolated Ollama processes**.)

Custom explanation topic for the demo:

```bash
TOPIC='how embeddings relate to MCP resources' docker compose run --rm agent
```

### Two-model debate (alternating for / against)

The agent alternates **`ask_primary_llm`** (Model A) and **`ask_secondary_llm`** (Model B). Each turn receives the **full transcript** so far—still **only MCP tool calls**, no direct Ollama access from the agent.

```bash
AGENT_MODE=debate \
TOPIC='GraphQL is better than REST for most public APIs.' \
DEBATE_ROUNDS=4 \
docker compose run --rm agent
```

Use **`DEBATE_MOTION=...`** instead of **`TOPIC`** if you want a dedicated string for debates. **`DEBATE_ROUNDS`** defaults to **4** and is clamped between **2** and **12**.

### Arithmetic-only demo (no LLM calls)

```bash
AGENT_MODE=math docker compose run --rm agent
```

## Run locally without Docker

You need **two** Ollama listeners on different ports **or** point both URLs at one daemon with two models:

```bash
# Terminal A — primary on 11434
OLLAMA_MODEL=llama3.2:1b ollama serve

# Terminal B — secondary on 11435 (example)
OLLAMA_HOST=127.0.0.1:11435 OLLAMA_MODEL=qwen2.5:0.5b ollama serve
```

Then configure the MCP server:

```bash
cd server && pip install -r requirements.txt
export MCP_TRANSPORT=streamable-http FASTMCP_HOST=127.0.0.1 FASTMCP_PORT=8765
export OLLAMA_PRIMARY_URL=http://127.0.0.1:11434 OLLAMA_SECONDARY_URL=http://127.0.0.1:11435
python main.py
```

Agent:

```bash
cd agent && pip install -r requirements.txt
export MCP_SERVER_URL=http://127.0.0.1:8765 AGENT_MODE=dual_llm
python main.py
```

## Cursor / IDE MCP (stdio)

For attaching Cursor to **only** the MCP server process (no Compose), see [`cursor-mcp.example.json`](./cursor-mcp.example.json).

When running **stdio**, start Ollama yourself and export **`OLLAMA_PRIMARY_URL`** / **`OLLAMA_SECONDARY_URL`** in the MCP server env block so `ask_*_llm` tools can reach your daemons.

## Project layout

```text
mcp-learn/
  docker-compose.yml
  llm/
    ollama-bootstrap.sh    # pull + wait used by both Ollama services
  cursor-mcp.example.json
  server/
    Dockerfile
    main.py
    requirements.txt
  agent/
    Dockerfile
    main.py
    requirements.txt
```

## Troubleshooting

- **`dependency failed to start` / container `exited (1)`**: run `docker compose logs ollama-primary` (then `ollama-secondary`). Often **`ollama pull` fails** after repeated “pulling manifest” (network/VPN), **disk space**, bad **tag**, or **`ollama serve`** dying (RAM). Bootstrap **retries pulls**, tails **`/tmp/ollama-serve.log`** if the daemon exits early, and uses **`ollama show`** for verification (same as the healthcheck).
- **Compose waits forever on “Waiting”**: models are still downloading — watch `docker compose logs -f ollama-primary` / `ollama-secondary`.
- **`ollama show` / healthcheck fails**: align **`OLLAMA_PRIMARY_MODEL`** / **`OLLAMA_SECONDARY_MODEL`** with a real tag (`docker compose exec ollama-primary ollama list`).
- **Host port collisions**: adjust **`8766`** or set **`OLLAMA_PRIMARY_PUBLISH_PORT`** / **`OLLAMA_SECONDARY_PUBLISH_PORT`** if **21434** / **21435** are busy. **`Bind for 0.0.0.0:11434 failed`** means host Ollama (or another app) already owns **11434** — use these defaults or stop that service.
- **`Unknown AGENT_MODE: 'debate'`** in Docker: rebuild after code changes — **`docker compose build agent`** (add **`--no-cache`** if needed).
- **`streamable_http_client` yields 3 values**: SDK ≥ ~1.26 returns `(read_stream, write_stream, get_session_id_callback)` — see `agent/main.py`.

## Next experiments

1. Replace the agent’s fixed two-step script with an LLM planner that emits structured tool calls.
2. Gate `ask_*_llm` tools with auth headers proxied through FastMCP / your reverse proxy.
3. Swap one Ollama instance for a hosted OpenAI-compatible endpoint — MCP orchestration stays identical.

## License

Educational starter — use freely in your own projects.

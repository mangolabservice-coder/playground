"""
main.py — CLI entry point
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Frameworks used
───────────────
  LangGraph       langgraph  (via graph.py)
                    · build_graph(docs_index, db_index)
                    · AgentState — initial state for each invoke()
                    · app.invoke() — runs one full reasoning cycle

  LangChain       langchain-core
                    · HumanMessage — wraps each user turn

  LlamaIndex      llama-index-core  (via ingest.py)
                    · load_docs_index() — reloads docs VectorStoreIndex
                    · load_db_index()   — reloads DB  VectorStoreIndex

  Rich            rich
                    · Console, Panel, Text — formatted terminal output
                    · console.status()     — "Thinking..." spinner

Role in the system
──────────────────
  Orchestrates the full multi-rag session:
    1. Prerequisite check    — index directories must exist (run ingest.py first)
    2. Dual index load       — both docs_index and db_index loaded from storage/
    3. Graph compile         — LangGraph wires 5 nodes into a runnable app
    4. CLI loop              — reads input, calls app.invoke(), prints answer
    5. Route badge           — shows source (📄 docs / 🗄️ db / 🔀 both / 💡 general)
                               + similarity scores for threshold tuning

Usage
─────
  python db_setup.py    # once — seed the database
  python ingest.py      # once (or when content changes) — build both indexes
  python main.py        # start the agent
"""

import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from langchain_core.messages import HumanMessage
from rich.console import Console
from rich.panel import Panel
from rich.text import Text

load_dotenv()

console = Console()

BASE_DIR       = Path(__file__).parent
DOCS_INDEX_DIR = BASE_DIR / "storage" / "docs_index"
DB_INDEX_DIR   = BASE_DIR / "storage" / "db_index"


def check_prerequisites():
    provider = os.getenv("LLM_PROVIDER", "ollama")
    if provider == "openai" and not os.getenv("OPENAI_API_KEY"):
        console.print("[bold red]Error:[/] LLM_PROVIDER=openai but OPENAI_API_KEY is not set.")
        sys.exit(1)

    missing = []
    if not DOCS_INDEX_DIR.exists() or not any(DOCS_INDEX_DIR.iterdir()):
        missing.append("storage/docs_index/")
    if not DB_INDEX_DIR.exists() or not any(DB_INDEX_DIR.iterdir()):
        missing.append("storage/db_index/")

    if missing:
        console.print(
            "[bold yellow]Indexes not found:[/] " + ", ".join(missing) + "\n"
            "Run [bold]python db_setup.py[/] then [bold]python ingest.py[/] first."
        )
        sys.exit(1)


def print_banner(answer_model: str, docs_embed: str, db_embed: str):
    console.print(Panel(
        Text.assemble(
            ("multi-rag\n",      "bold cyan"),
            ("LlamaIndex",       "green"),  (" + ", "white"),
            ("LangChain",        "yellow"), (" + ", "white"),
            ("LangGraph",        "magenta"),
            ("\n\n", "white"),
            ("Answer LLM:   ",   "dim"), (answer_model,   "green"),  ("\n", "white"),
            ("Docs embed:   ",   "dim"), (docs_embed,     "blue"),   ("\n", "white"),
            ("DB embed:     ",   "dim"), (db_embed,       "blue"),   ("\n\n", "white"),
            ("Sources:  📄 docs   🗄️  database   🔀 both   💡 general\n", "dim"),
            ("Type 'exit' or Ctrl-C to quit.", "dim"),
        ),
        border_style="cyan",
        padding=(1, 4),
    ))


ROUTE_ICONS = {
    "docs":   ("📄", "green",   "docs"),
    "db":     ("🗄️ ", "blue",    "database"),
    "both":   ("🔀", "magenta", "docs + database"),
    "direct": ("💡", "yellow",  "general knowledge"),
}


def run():
    check_prerequisites()

    answer_model = os.getenv("ANSWER_MODEL",     "llama3.2:3b")
    docs_embed   = os.getenv("DOCS_EMBED_MODEL", "nomic-embed-text")
    db_embed     = os.getenv("DB_EMBED_MODEL",   "nomic-embed-text")

    print_banner(answer_model, docs_embed, db_embed)

    from ingest import load_docs_index, load_db_index
    from graph import build_graph, AgentState

    console.print("⏳ Loading docs index...",   end=" ")
    docs_index = load_docs_index()
    console.print("[green]ready[/]")

    console.print("⏳ Loading database index...", end=" ")
    db_index = load_db_index()
    console.print("[green]ready[/]")

    app = build_graph(docs_index, db_index)
    console.print("⚡ Agent graph compiled.\n")

    conversation_history = []

    while True:
        try:
            question = console.input("[bold cyan]You:[/] ").strip()
        except (KeyboardInterrupt, EOFError):
            console.print("\n[dim]Goodbye.[/]")
            break

        if not question:
            continue
        if question.lower() in ("exit", "quit", "q"):
            console.print("[dim]Goodbye.[/]")
            break

        conversation_history.append(HumanMessage(content=question))

        initial_state: AgentState = {
            "messages":    conversation_history,
            "question":    question,
            "route":       "",
            "docs_context": "",
            "db_context":  "",
            "docs_score":  0.0,
            "db_score":    0.0,
            "answer":      "",
        }

        with console.status("[dim]Thinking...[/]"):
            result = app.invoke(initial_state)

        answer     = result["answer"]
        route      = result["route"]
        docs_score = result.get("docs_score", 0.0)
        db_score   = result.get("db_score",   0.0)

        conversation_history = result["messages"]

        icon, color, label = ROUTE_ICONS.get(route, ("❓", "white", route))
        score_hint = f"[dim](docs={docs_score:.2f}  db={db_score:.2f})[/]"

        console.print(f"\n[bold]Agent[/] [{color}]{icon} {label}[/] {score_hint}:")
        console.print(Panel(answer, border_style="dim", padding=(0, 2)))
        console.print()


if __name__ == "__main__":
    run()

"""
main.py — CLI entry point
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Frameworks used
───────────────
  LangGraph       langgraph  (via graph.py)
                    · build_graph()      — compiles the agent graph
                    · AgentState         — initial state passed to graph.invoke()
                    · app.invoke()       — runs one full reasoning cycle

  LangChain       langchain-core
                    · HumanMessage       — wraps each user turn before invoke()

  LlamaIndex      llama-index-core  (via ingest.py)
                    · load_index()       — reloads the persisted VectorStoreIndex
                      from storage/ without re-embedding

  Rich            rich
                    · Console / Panel / Text — formatted terminal output
                    · console.status()   — "Thinking..." spinner

Role in the system
──────────────────
  Orchestrates the full agent session:
    1. Prerequisite check  — verifies index exists and API key is set (if OpenAI)
    2. Index load          — LlamaIndex reads storage/ JSON files into memory
    3. Graph compile       — LangGraph wires nodes and edges into a runnable app
    4. CLI loop            — reads user input, calls app.invoke(), prints answer
    5. History tracking    — accumulates messages across turns for context

  The route badge (📄 from docs / 💡 general knowledge) shows the routing
  decision + similarity score so RELEVANCE_THRESHOLD in graph.py can be tuned.

Usage
─────
  # First time (or when docs/ changes):
  python ingest.py

  # Start the agent:
  python main.py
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

STORAGE_DIR = Path(__file__).parent / "storage"


def check_prerequisites():
    provider = os.getenv("LLM_PROVIDER", "ollama")

    if provider == "openai" and not os.getenv("OPENAI_API_KEY"):
        console.print("[bold red]Error:[/] LLM_PROVIDER=openai but OPENAI_API_KEY is not set.")
        sys.exit(1)

    if not STORAGE_DIR.exists() or not any(STORAGE_DIR.iterdir()):
        console.print(
            "[bold yellow]No index found.[/] "
            "Run [bold]python ingest.py[/] first to index your documents."
        )
        sys.exit(1)


def print_banner():
    console.print(Panel(
        Text.assemble(
            ("Doc-Agent\n",         "bold cyan"),
            ("LlamaIndex",          "green"),  (" + ", "white"),
            ("LangChain",           "yellow"), (" + ", "white"),
            ("LangGraph",           "magenta"),
            ("\n\nAsk questions about your documents.\n"
             "Type 'exit' or Ctrl-C to quit.", "dim"),
        ),
        border_style="cyan",
        padding=(1, 4),
    ))


def run():
    check_prerequisites()
    print_banner()

    # --- LlamaIndex: load the persisted vector index ---
    from ingest import load_index
    console.print("⏳ Loading index...", end=" ")
    index = load_index()
    console.print("[green]ready.[/]")

    # --- LangGraph: compile the agent graph ---
    from graph import build_graph, AgentState
    app = build_graph(index)
    provider = os.getenv("LLM_PROVIDER", "ollama")
    ollama_model = os.getenv("OLLAMA_LLM_MODEL", "llama3.2:1b")
    provider_label = (
        f"[green]Ollama[/] ({ollama_model})" if provider == "ollama"
        else "[blue]OpenAI[/]"
    )
    console.print(f"⚡ Agent graph compiled. Provider: {provider_label}\n")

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

        # --- Build the initial state and invoke the graph ---
        conversation_history.append(HumanMessage(content=question))

        initial_state: AgentState = {
            "messages": conversation_history,
            "question": question,
            "route":    "",
            "context":  "",
            "answer":   "",
        }

        with console.status("[dim]Thinking...[/]"):
            result = app.invoke(initial_state)

        answer    = result["answer"]
        route     = result["route"]
        top_score = result.get("top_score", 0.0)

        # Keep conversation history growing
        conversation_history = result["messages"]

        # Display the answer with routing info + score for threshold tuning
        if route == "docs":
            route_badge = f"[green]📄 from docs[/] [dim](score={top_score:.2f})[/]"
        else:
            route_badge = f"[yellow]💡 general knowledge[/] [dim](score={top_score:.2f})[/]"
        console.print(f"\n[bold]Agent[/] {route_badge}:")
        console.print(Panel(answer, border_style="dim", padding=(0, 2)))
        console.print()


if __name__ == "__main__":
    run()

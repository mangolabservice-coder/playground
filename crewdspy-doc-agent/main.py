"""
main.py — CLI entry point
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Frameworks used
───────────────
  LlamaIndex      llama-index-core  (via ingest.py)
                    · load_index()  — reloads persisted VectorStoreIndex
                    · as_retriever().retrieve() — score-based routing check

  CrewAI          crewai  (via crew.py)
                    · run_doc_crew(question, index) — kicks off the
                      ResearchAgent + WriterAgent pipeline

  DSPy            dspy-ai  (via signatures.py + config.py)
                    · configure_dspy()  — sets global LM (called once)
                    · RAGModule()       — structured answer from crew research
                    · DirectModule()    — structured answer from general knowledge

  Rich            rich
                    · Console, Panel, Text — formatted terminal output

Role in the system
──────────────────
  Orchestrates the full session:

  Per-turn pipeline:
    1. Retrieve top-k chunks from LlamaIndex (same as doc-agent)
    2. Check top similarity score (score-based routing — learned lesson)
    3a. score ≥ threshold:
          → CrewAI crew researches documents (ResearchAgent + WriterAgent)
          → DSPy RAGModule generates the final structured answer
    3b. score < threshold:
          → DSPy DirectModule answers from general knowledge directly

  Why this two-step docs path (crew THEN DSPy)?
    CrewAI gives us autonomous multi-step research — the agent can call
    the search tool multiple times with refined queries, evaluate results,
    and build a richer research summary than a single retrieval call.
    DSPy then takes that richer research and generates a structured,
    Chain-of-Thought answer — better quality than raw crew output alone.

  Framework responsibility map:
    LlamaIndex  → vector storage, embedding, retrieval, score
    CrewAI      → autonomous research, task delegation, orchestration
    DSPy        → structured LLM answer generation with CoT reasoning

Usage
─────
  python ingest.py   # once — build the vector index
  python main.py     # start the agent
"""

import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel
from rich.text import Text

load_dotenv()

console = Console()

STORAGE_DIR        = Path(__file__).parent / "storage"
RELEVANCE_THRESHOLD = float(os.getenv("RELEVANCE_THRESHOLD", "0.62"))


def check_prerequisites():
    provider = os.getenv("LLM_PROVIDER", "ollama")
    if provider == "openai" and not os.getenv("OPENAI_API_KEY"):
        console.print("[bold red]Error:[/] LLM_PROVIDER=openai but OPENAI_API_KEY is not set.")
        sys.exit(1)
    if not STORAGE_DIR.exists() or not any(STORAGE_DIR.iterdir()):
        console.print(
            "[bold yellow]No index found.[/] "
            "Run [bold]python ingest.py[/] first."
        )
        sys.exit(1)


def print_banner():
    model   = os.getenv("OLLAMA_LLM_MODEL", "llama3.2:3b")
    embed   = os.getenv("OLLAMA_EMBED_MODEL", "nomic-embed-text")
    console.print(Panel(
        Text.assemble(
            ("crewdspy-doc-agent\n",  "bold cyan"),
            ("CrewAI",   "green"),  (" + ", "white"),
            ("DSPy",     "yellow"), (" + ", "white"),
            ("LlamaIndex", "magenta"),
            ("\n\n", "white"),
            ("Model:  ", "dim"), (model, "green"), ("\n", "white"),
            ("Embed:  ", "dim"), (embed, "blue"),  ("\n\n", "white"),
            ("📄 docs path  → CrewAI crew researches → DSPy RAGModule answers\n", "dim"),
            ("💡 direct path → DSPy DirectModule answers from general knowledge\n\n", "dim"),
            ("Type 'exit' or Ctrl-C to quit.", "dim"),
        ),
        border_style="cyan",
        padding=(1, 4),
    ))


def run():
    check_prerequisites()

    # ── Configure DSPy global LM (must run before any dspy.Module is used) ──
    from config import configure_dspy
    configure_dspy()

    print_banner()

    # ── Load LlamaIndex index ────────────────────────────────────────────────
    from ingest import load_index
    console.print("⏳ Loading index...", end=" ")
    index = load_index()
    console.print("[green]ready[/]")

    # ── Pre-load DSPy modules ────────────────────────────────────────────────
    from signatures import RAGModule, DirectModule
    rag_module    = RAGModule()
    direct_module = DirectModule()
    console.print("⚡ DSPy modules ready.\n")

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

        # ── Step 1: Score-based routing (LlamaIndex) ─────────────────────────
        # Retrieve the top-k chunks purely for the routing decision.
        # This avoids an unreliable LLM classification call.
        retriever = index.as_retriever(similarity_top_k=5)
        nodes     = retriever.retrieve(question)
        top_score = round(nodes[0].score, 3) if nodes else 0.0

        if top_score >= RELEVANCE_THRESHOLD:
            # ── Step 2a: DOCS PATH — CrewAI research + DSPy answer ───────────
            route_label = f"[green]📄 docs[/] [dim](score={top_score:.2f})[/]"
            console.print(f"\n[dim]Route:[/] {route_label}")

            from crew import run_doc_crew

            with console.status("[dim]🤖 CrewAI crew researching documents...[/]"):
                research_summary = run_doc_crew(question, index)

            with console.status("[dim]✍️  DSPy generating structured answer...[/]"):
                prediction = rag_module(
                    context=research_summary,
                    question=question,
                )
            answer = prediction.answer

        else:
            # ── Step 2b: DIRECT PATH — DSPy only ─────────────────────────────
            route_label = f"[yellow]💡 general knowledge[/] [dim](score={top_score:.2f})[/]"
            console.print(f"\n[dim]Route:[/] {route_label}")

            with console.status("[dim]✍️  DSPy answering from general knowledge...[/]"):
                prediction = direct_module(question=question)
            answer = prediction.answer

        console.print(f"\n[bold]Agent[/] {route_label}:")
        console.print(Panel(answer, border_style="dim", padding=(0, 2)))
        console.print()


if __name__ == "__main__":
    run()

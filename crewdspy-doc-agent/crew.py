"""
crew.py — CrewAI Crew definition
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Frameworks used
───────────────
  CrewAI          crewai
                    · Agent      — an autonomous worker with a role, goal,
                                   backstory, and optional tools
                    · Task       — a unit of work assigned to an agent;
                                   has a description, expected_output, and
                                   optional context (outputs of prior tasks)
                    · Crew       — a team of agents that execute tasks in order
                    · Process    — execution strategy:
                                     sequential = tasks run one after another
                                     hierarchical = a manager LLM delegates
                    · CrewOutput — structured result returned by crew.kickoff()

  tools.py        DocumentSearchTool
                    · LlamaIndex-backed semantic search, given to ResearchAgent

  config.py       get_crewai_llm()
                    · CrewAI-native LLM (Ollama or OpenAI)

What replaces what from doc-agent
──────────────────────────────────
  doc-agent used LangGraph to define the flow explicitly as a graph:
      [route_node] → [retrieve_node] → [generate_node]
  The developer controls every edge and state transition manually.

  crewdspy-doc-agent uses CrewAI instead:
      ResearchAgent (has tools, autonomous) → WriterAgent (uses research output)
  The agents DECIDE how to accomplish their tasks — they can call tools
  multiple times, revise their approach, and delegate if needed.
  The developer defines ROLES and GOALS, not control flow.

  LangGraph = explicit graph (you control every step)
  CrewAI    = role-based delegation (agents control their own steps)

Crew design
───────────
  ResearchAgent
    · Role: "Document Research Specialist"
    · Goal: Search documents and extract the exact information needed
    · Tool: DocumentSearchTool (LlamaIndex)
    · Behavior: Calls the search tool autonomously, may refine queries

  WriterAgent
    · Role: "Technical Answer Writer"
    · Goal: Synthesize research into a clear, accurate answer
    · No tools — relies on the researcher's output
    · Behavior: Reads research summary, writes the final answer

  Task 1 → ResearchAgent: search + extract
  Task 2 → WriterAgent:   synthesize + write (context = Task 1 output)

  NOTE: The final answer is returned from crew.py as a raw string.
  main.py then passes it through a DSPy RAGModule for structured
  ChainOfThought generation — CrewAI orchestrates, DSPy structures.
"""

from crewai import Agent, Crew, Process, Task
from llama_index.core import VectorStoreIndex

from config import CREW_VERBOSE, get_crewai_llm
from tools import DocumentSearchTool


def run_doc_crew(question: str, index: VectorStoreIndex) -> str:
    """
    Kick off the document research crew for a given question.

    Flow:
      1. ResearchAgent searches documents using DocumentSearchTool
      2. WriterAgent receives the research and writes a draft answer
      3. The draft answer string is returned to main.py
      4. main.py passes it through DSPy RAGModule for final generation

    Args:
        question: The user's question.
        index:    The LlamaIndex VectorStoreIndex loaded from storage/.

    Returns:
        The WriterAgent's synthesized answer as a plain string.
    """
    llm          = get_crewai_llm()
    search_tool  = DocumentSearchTool(index=index)

    # ── Agent 1: ResearchAgent ─────────────────────────────────────────────
    # Has access to DocumentSearchTool. Will autonomously decide how many
    # times to call it and with what queries to get good coverage.
    researcher = Agent(
        role="Document Research Specialist",
        goal=(
            "Search the document corpus to find the most relevant passages "
            "that answer the user's question. Extract key facts, quotes, and "
            "supporting details. Be thorough and precise."
        ),
        backstory=(
            "You are an expert at navigating knowledge bases. You know how to "
            "formulate targeted search queries, evaluate relevance, and distill "
            "the most important information from document collections. You never "
            "make up information — you only report what the documents say."
        ),
        tools=[search_tool],
        llm=llm,
        verbose=CREW_VERBOSE,
        allow_delegation=False,
    )

    # ── Agent 2: WriterAgent ───────────────────────────────────────────────
    # No tools — depends entirely on the researcher's output.
    # Writes a clean, well-structured answer from the research summary.
    writer = Agent(
        role="Technical Answer Writer",
        goal=(
            "Take the research findings and write a clear, complete, and "
            "accurate answer to the user's question. Cite specific details "
            "from the research. Do not add information not in the research."
        ),
        backstory=(
            "You are a skilled technical writer who transforms raw research "
            "notes into precise, readable answers. You prioritize accuracy "
            "over completeness — if the research doesn't cover something, you "
            "say so rather than guessing."
        ),
        tools=[],
        llm=llm,
        verbose=CREW_VERBOSE,
        allow_delegation=False,
    )

    # ── Task 1: Research ───────────────────────────────────────────────────
    research_task = Task(
        description=(
            f"Research the following question using the document_search tool:\n\n"
            f"QUESTION: {question}\n\n"
            f"Search for relevant passages, extract key facts, and produce a "
            f"structured research summary with the most important information."
        ),
        expected_output=(
            "A structured research summary containing:\n"
            "- Key facts and figures found in the documents\n"
            "- Relevant quotes or passages\n"
            "- Source file names for each piece of information\n"
            "- A note if important information was not found"
        ),
        agent=researcher,
    )

    # ── Task 2: Write answer ───────────────────────────────────────────────
    # context=[research_task] means CrewAI passes Task 1's output to Task 2
    write_task = Task(
        description=(
            f"Using the research summary provided, write a comprehensive answer to:\n\n"
            f"QUESTION: {question}\n\n"
            f"Write in clear, direct prose. Cite specific details from the research."
        ),
        expected_output=(
            "A complete, well-structured answer to the question that:\n"
            "- Directly addresses what was asked\n"
            "- Uses specific facts from the research\n"
            "- Is honest about gaps if the documents don't fully cover the topic"
        ),
        agent=writer,
        context=[research_task],   # ← CrewAI injects Task 1's output here
    )

    # ── Crew ───────────────────────────────────────────────────────────────
    crew = Crew(
        agents=[researcher, writer],
        tasks=[research_task, write_task],
        process=Process.sequential,   # research → then write, in order
        verbose=CREW_VERBOSE,
    )

    result = crew.kickoff()
    return str(result)

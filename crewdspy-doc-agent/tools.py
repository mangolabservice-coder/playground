"""
tools.py — CrewAI custom tools
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Frameworks used
───────────────
  CrewAI          crewai.tools.BaseTool
                    · A tool is a callable capability that CrewAI agents
                      can choose to invoke during their reasoning loop.
                    · BaseTool requires: name, description, _run(input) -> str
                    · The agent's LLM reads the description to decide WHEN
                      to call the tool and with WHAT input.

  LlamaIndex      llama-index-core
                    · VectorStoreIndex.as_retriever() — semantic search
                    · NodeWithScore — each result has .get_content() and .score

Role in the system
──────────────────
  Tools are the bridge between CrewAI's agent loop and LlamaIndex's retrieval.

  Without tools, a CrewAI agent can only use its LLM knowledge.
  With DocumentSearchTool, the ResearchAgent can call:
      document_search("what are MangóLab's active projects?")
  ...and LlamaIndex returns the most relevant document chunks.

  The tool wraps the LlamaIndex retriever so CrewAI has NO knowledge
  of LlamaIndex internals — it just calls a function with a string
  and gets a string back. This is clean interface design.

  Comparison with doc-agent:
    doc-agent used LangGraph nodes to orchestrate retrieval explicitly.
    crewdspy-doc-agent gives retrieval to CrewAI as a TOOL — the agent
    decides autonomously whether to call it, when, and with what query.
    This is the agentic paradigm: tools replace hard-coded graph edges.
"""

from typing import Any, Type

from crewai.tools import BaseTool
from pydantic import BaseModel, Field


# ── Input schema ─────────────────────────────────────────────────────────────
# CrewAI uses Pydantic models to validate tool inputs.
# The description field guides the agent's query formulation.

class SearchInput(BaseModel):
    query: str = Field(
        description="The search query to find relevant document passages."
    )


# ── DocumentSearchTool ────────────────────────────────────────────────────────

class DocumentSearchTool(BaseTool):
    """
    Semantic search over the indexed document corpus.

    When a CrewAI agent is assigned a research task, it will call this
    tool with a targeted query. LlamaIndex embeds the query with
    nomic-embed-text, computes cosine similarity over all indexed chunks,
    and returns the top-k most relevant passages.

    The agent receives plain text — it never touches the index directly.
    """

    name: str = "document_search"
    description: str = (
        "Search the indexed document corpus for relevant passages. "
        "Use a specific, focused query for best results. "
        "Returns the top matching document chunks with their source file names."
    )
    args_schema: Type[BaseModel] = SearchInput

    # The LlamaIndex index — injected at construction time, excluded from
    # Pydantic serialization since it's not JSON-serializable.
    index: Any = Field(default=None, exclude=True)

    def _run(self, query: str) -> str:
        if self.index is None:
            return "Error: document index not loaded."

        retriever = self.index.as_retriever(similarity_top_k=5)
        nodes = retriever.retrieve(query)

        if not nodes:
            return "No relevant documents found for this query."

        results = []
        for i, node in enumerate(nodes, 1):
            source = node.metadata.get("file_name", "unknown")
            score  = round(node.score, 3) if node.score else "N/A"
            results.append(
                f"[Result {i} | Source: {source} | Score: {score}]\n"
                f"{node.get_content()}"
            )

        return "\n\n---\n\n".join(results)

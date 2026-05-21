"""
graph.py — multi-source stateful agent graph
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Frameworks used
───────────────
  LangGraph       langgraph
                    · StateGraph         — directed graph of reasoning nodes
                    · AgentState         — typed dict flowing through all nodes
                    · add_messages       — appends to message history (memory)
                    · add_conditional_edges — runtime branching by state value

  LangChain       langchain-core
                    · HumanMessage / AIMessage / BaseMessage
                    · ChatOllama / ChatOpenAI  (via config.get_answer_llm())

  LlamaIndex      llama-index-core  (indexes injected from ingest.py)
                    · VectorStoreIndex.as_retriever()
                      Called twice per query — once on docs_index, once on db_index

  config.py       get_answer_llm()
                    · The smart LLM (llama3.2:3b) used for answer generation
                    · The router LLM (llama3.2:1b) is available but routing
                      is score-based to avoid small-model classification errors

Key upgrade over doc-agent
──────────────────────────
  doc-agent had ONE retriever and TWO paths (docs / direct).
  multi-rag has TWO retrievers and FOUR paths:

    "docs"    — question is about document content only
    "db"      — question is about structured DB records only
    "both"    — question spans documents AND database (synthesize)
    "direct"  — general knowledge, neither source is relevant

  Routing logic (score-based, per lesson learned in doc-agent):
    docs_score ≥ T  AND  db_score ≥ T  →  "both"
    docs_score ≥ T  AND  db_score < T  →  "docs"
    docs_score < T  AND  db_score ≥ T  →  "db"
    both scores < T                    →  "direct"

Graph layout
────────────
  [START]
     ↓
  [retrieve_all]  — queries both indexes in parallel, computes scores
     ↓
  [route_decision] ← conditional edge based on score comparison
     ↓         ↓         ↓           ↓
  [generate] [generate] [synthesize] [direct_answer]
  (docs)     (db)       (both)       (general)
     ↓         ↓           ↓              ↓
                        [END]
"""

from __future__ import annotations

from typing import Annotated, Literal
from typing_extensions import TypedDict

from langchain_core.messages import AIMessage, BaseMessage, HumanMessage
from langgraph.graph import END, START, StateGraph
from langgraph.graph.message import add_messages

from llama_index.core import VectorStoreIndex

from config import get_answer_llm

# Tune these thresholds based on the score badges shown in the UI.
# Raise if off-topic questions are hitting the indexes; lower if real
# questions are being missed.
DOCS_THRESHOLD = 0.62
DB_THRESHOLD   = 0.62


# ── State ─────────────────────────────────────────────────────────────────────

class AgentState(TypedDict):
    messages:    Annotated[list[BaseMessage], add_messages]
    question:    str
    route:       str       # "docs" | "db" | "both" | "direct"
    docs_context: str      # retrieved text from docs_index
    db_context:  str       # retrieved text from db_index
    docs_score:  float     # top cosine similarity from docs_index
    db_score:    float     # top cosine similarity from db_index
    answer:      str


# ── Graph builder ─────────────────────────────────────────────────────────────

def build_graph(
    docs_index: VectorStoreIndex,
    db_index: VectorStoreIndex,
) -> "CompiledGraph":
    answer_llm = get_answer_llm()

    # ── Node 1: retrieve_all ──────────────────────────────────────────────────
    # Queries BOTH indexes for the same question and stores their contexts
    # and top similarity scores. The routing decision is made purely from
    # those scores — no LLM classification call.
    def retrieve_all_node(state: AgentState) -> AgentState:
        question = state["question"]

        docs_retriever = docs_index.as_retriever(similarity_top_k=5)
        db_retriever   = db_index.as_retriever(similarity_top_k=5)

        docs_nodes = docs_retriever.retrieve(question)
        db_nodes   = db_retriever.retrieve(question)

        docs_score = round(docs_nodes[0].score, 3) if docs_nodes else 0.0
        db_score   = round(db_nodes[0].score,   3) if db_nodes   else 0.0

        def fmt(nodes):
            if not nodes:
                return ""
            return "\n\n---\n\n".join(
                f"[Source: {n.metadata.get('table', n.metadata.get('file_name', 'unknown'))}]\n"
                f"{n.get_content()}"
                for n in nodes
            )

        # Determine route from scores
        above_docs = docs_score >= DOCS_THRESHOLD
        above_db   = db_score   >= DB_THRESHOLD

        if above_docs and above_db:
            route = "both"
        elif above_docs:
            route = "docs"
        elif above_db:
            route = "db"
        else:
            route = "direct"

        return {
            **state,
            "docs_context": fmt(docs_nodes) if above_docs else "",
            "db_context":   fmt(db_nodes)   if above_db   else "",
            "docs_score":   docs_score,
            "db_score":     db_score,
            "route":        route,
        }

    # ── Node 2: generate_from_docs ────────────────────────────────────────────
    def generate_docs_node(state: AgentState) -> AgentState:
        response = answer_llm.invoke([HumanMessage(content=(
            "You are a helpful assistant. Use the document excerpts below to "
            "answer the question. Be direct and quote from the text when helpful. "
            "Only say you don't know if the answer is genuinely absent.\n\n"
            f"DOCUMENTS:\n{state['docs_context']}\n\n"
            f"QUESTION: {state['question']}\n\nANSWER:"
        ))])
        answer = response.content
        return {**state, "answer": answer,
                "messages": state["messages"] + [AIMessage(content=answer)]}

    # ── Node 3: generate_from_db ──────────────────────────────────────────────
    def generate_db_node(state: AgentState) -> AgentState:
        response = answer_llm.invoke([HumanMessage(content=(
            "You are a helpful assistant. Use the database records below to "
            "answer the question. Summarize or quote the relevant fields directly.\n\n"
            f"DATABASE RECORDS:\n{state['db_context']}\n\n"
            f"QUESTION: {state['question']}\n\nANSWER:"
        ))])
        answer = response.content
        return {**state, "answer": answer,
                "messages": state["messages"] + [AIMessage(content=answer)]}

    # ── Node 4: synthesize_from_both ─────────────────────────────────────────
    # This is the most powerful node — combines document knowledge with
    # structured database records to answer questions that span both sources.
    def synthesize_node(state: AgentState) -> AgentState:
        response = answer_llm.invoke([HumanMessage(content=(
            "You are a helpful assistant with access to two knowledge sources.\n\n"
            "DOCUMENTS (long-form text):\n"
            f"{state['docs_context']}\n\n"
            "DATABASE RECORDS (structured data):\n"
            f"{state['db_context']}\n\n"
            "Using BOTH sources above, provide a comprehensive answer. "
            "Mention which source each piece of information comes from.\n\n"
            f"QUESTION: {state['question']}\n\nANSWER:"
        ))])
        answer = response.content
        return {**state, "answer": answer,
                "messages": state["messages"] + [AIMessage(content=answer)]}

    # ── Node 5: direct_answer ─────────────────────────────────────────────────
    def direct_answer_node(state: AgentState) -> AgentState:
        response = answer_llm.invoke([HumanMessage(content=(
            "You are a helpful assistant. Answer the following question "
            "from your general knowledge.\n\n"
            f"QUESTION: {state['question']}"
        ))])
        answer = response.content
        return {**state, "answer": answer,
                "messages": state["messages"] + [AIMessage(content=answer)]}

    # ── Conditional edge ──────────────────────────────────────────────────────
    def decide_route(state: AgentState) -> Literal[
        "generate_docs", "generate_db", "synthesize", "direct_answer"
    ]:
        return {
            "docs":   "generate_docs",
            "db":     "generate_db",
            "both":   "synthesize",
            "direct": "direct_answer",
        }[state["route"]]

    # ── Assemble ──────────────────────────────────────────────────────────────
    builder = StateGraph(AgentState)

    builder.add_node("retrieve_all",   retrieve_all_node)
    builder.add_node("generate_docs",  generate_docs_node)
    builder.add_node("generate_db",    generate_db_node)
    builder.add_node("synthesize",     synthesize_node)
    builder.add_node("direct_answer",  direct_answer_node)

    builder.add_edge(START, "retrieve_all")
    builder.add_conditional_edges("retrieve_all", decide_route)
    builder.add_edge("generate_docs",  END)
    builder.add_edge("generate_db",    END)
    builder.add_edge("synthesize",     END)
    builder.add_edge("direct_answer",  END)

    return builder.compile()

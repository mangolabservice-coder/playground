"""
graph.py — stateful agent graph
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Frameworks used
───────────────
  LangGraph       langgraph
                    · StateGraph         — defines the agent as a directed graph
                    · AgentState         — typed dict that flows through every node
                    · add_messages       — reducer: new messages are appended,
                                           not replaced (enables conversation memory)
                    · START / END        — graph entry and exit sentinels
                    · add_conditional_edges — routes to different nodes at runtime

  LangChain       langchain-core
                    · HumanMessage       — wraps user text for the LLM
                    · AIMessage          — wraps model responses for history
                    · BaseMessage        — base type for the messages list

                  langchain-ollama / langchain-openai  (via config.py)
                    · ChatOllama / ChatOpenAI — the generation LLM used in
                      generate_node and direct_answer_node

  LlamaIndex      llama-index-core  (index object injected from ingest.py)
                    · VectorStoreIndex.as_retriever() — fetches top-k chunks
                      ranked by cosine similarity for a given query

  config.py       get_langchain_llm()
                    · Returns the active LangChain LLM (Ollama or OpenAI)

Role in the system
──────────────────
  Defines the full agent reasoning loop as a LangGraph graph:

  [START]
     ↓
  [retrieve_and_route]  — embeds the question, retrieves top-5 chunks,
     │                    routes by cosine similarity score:
     │                      score ≥ RELEVANCE_THRESHOLD → docs path
     │                      score <  RELEVANCE_THRESHOLD → general path
     ↓                  ↓
  [generate]      [direct_answer]
  grounded in     from model's
  doc chunks      general knowledge
     ↓                  ↓
  [END]              [END]

Routing is score-based (not LLM-based) because small 1B models are
unreliable classifiers. Cosine similarity is a direct, objective signal.
The top_score is surfaced in the UI so RELEVANCE_THRESHOLD can be tuned.
"""

from __future__ import annotations

from typing import Annotated, Literal
from typing_extensions import TypedDict

from langchain_core.messages import BaseMessage, HumanMessage, AIMessage
from langgraph.graph import StateGraph, START, END
from config import get_langchain_llm
from langgraph.graph.message import add_messages

from llama_index.core import VectorStoreIndex

# Cosine similarity threshold for nomic-embed-text scores (range: 0.0 – 1.0).
# Questions directly about the indexed documents typically score 0.65+.
# Questions that only share keywords (e.g. "capital of Puerto Rico?" when
# "Puerto Rico" appears in the docs) score 0.45–0.58.
# Tune this value by watching the [score=X.XX] badge in responses.
RELEVANCE_THRESHOLD = 0.62


# ---------------------------------------------------------------------------
# 1. State — the shared data structure that flows through every node
# ---------------------------------------------------------------------------

class AgentState(TypedDict):
    # add_messages is a reducer: new messages get appended, not replaced
    messages:   Annotated[list[BaseMessage], add_messages]
    question:   str          # the current user question
    route:      str          # "docs" or "direct" — set by retrieve_and_route
    context:    str          # retrieved text from LlamaIndex (if any)
    answer:     str          # final generated answer
    top_score:  float        # top chunk similarity score (for threshold tuning)


# ---------------------------------------------------------------------------
# 2. Build the graph — returns a compiled LangGraph app
# ---------------------------------------------------------------------------

def build_graph(index: VectorStoreIndex) -> "CompiledGraph":
    llm = get_langchain_llm()

    # ------------------------------------------------------------------
    # Node A: retrieve_and_route
    # Pure score-based routing — no LLM call needed for the decision.
    #
    # Why not use the LLM for routing?
    #   llama3.2:1b is too small to reliably classify routing intent,
    #   even with simple yes/no prompts. Semantic similarity is a direct,
    #   objective signal: high score = docs cover this topic specifically;
    #   low score = only surface keyword overlap.
    #
    # The top_score is stored in state so main.py can display it in the
    # route badge, making it easy to tune RELEVANCE_THRESHOLD over time.
    # ------------------------------------------------------------------
    def retrieve_and_route_node(state: AgentState) -> AgentState:
        question  = state["question"]
        retriever = index.as_retriever(similarity_top_k=5)
        nodes     = retriever.retrieve(question)

        top_score = round(nodes[0].score, 3) if nodes else 0.0

        if nodes and top_score >= RELEVANCE_THRESHOLD:
            context = "\n\n---\n\n".join(
                f"[Source: {node.metadata.get('file_name', 'unknown')}]\n{node.get_content()}"
                for node in nodes
            )
            route = "docs"
        else:
            context = ""
            route   = "direct"

        return {**state, "context": context, "route": route, "top_score": top_score}

    # ------------------------------------------------------------------
    # Node B: generate
    # Produces an answer grounded in the retrieved document chunks.
    # ------------------------------------------------------------------
    def generate_node(state: AgentState) -> AgentState:
        question = state["question"]
        context  = state.get("context", "")

        response = llm.invoke([
            HumanMessage(content=(
                "You are a helpful assistant. Use the document excerpts below to "
                "answer the question. Quote or summarize directly from the text. "
                "If the answer is clearly present, state it. "
                "Only say you don't know if the topic is genuinely absent.\n\n"
                f"DOCUMENT EXCERPTS:\n{context}\n\n"
                f"QUESTION: {question}\n\n"
                "ANSWER:"
            ))
        ])

        answer = response.content
        return {
            **state,
            "answer":   answer,
            "messages": state["messages"] + [AIMessage(content=answer)],
        }

    # ------------------------------------------------------------------
    # Node C: direct_answer
    # Answers from general knowledge — no retrieval context used.
    # ------------------------------------------------------------------
    def direct_answer_node(state: AgentState) -> AgentState:
        question = state["question"]

        response = llm.invoke([
            HumanMessage(content=(
                "You are a helpful assistant. Answer the following question "
                "concisely from your general knowledge.\n\n"
                f"QUESTION: {question}"
            ))
        ])

        answer = response.content
        return {
            **state,
            "answer":   answer,
            "messages": state["messages"] + [AIMessage(content=answer)],
        }

    # ------------------------------------------------------------------
    # Conditional edge: route based on the score decision in state
    # ------------------------------------------------------------------
    def decide_route(state: AgentState) -> Literal["generate", "direct_answer"]:
        return "generate" if state["route"] == "docs" else "direct_answer"

    # ------------------------------------------------------------------
    # Assemble the graph
    # ------------------------------------------------------------------
    builder = StateGraph(AgentState)

    builder.add_node("retrieve_and_route", retrieve_and_route_node)
    builder.add_node("generate",           generate_node)
    builder.add_node("direct_answer",      direct_answer_node)

    builder.add_edge(START, "retrieve_and_route")
    builder.add_conditional_edges("retrieve_and_route", decide_route)
    builder.add_edge("generate",      END)
    builder.add_edge("direct_answer", END)

    return builder.compile()

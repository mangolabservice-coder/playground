"""
config.py — multi-LLM provider abstraction
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Frameworks used
───────────────
  LangChain       langchain-ollama / langchain-openai
                    · ChatOllama / ChatOpenAI
                      Two separate instances: router_llm and answer_llm

  LlamaIndex      llama-index-llms-ollama / llama-index-llms-openai
                  llama-index-embeddings-ollama / llama-index-embeddings-openai
                    · Used by ingest.py for embedding documents and DB rows
                      Two separate embed configs: docs_embed and db_embed

Key upgrade over doc-agent
──────────────────────────
  doc-agent used a SINGLE LLM for everything.
  multi-rag uses TWO LLMs with distinct roles:

    ROUTER_MODEL  (default: llama3.2:1b)
      Fast, cheap. Only used for simple yes/no checks if needed.
      Kept in config for future use — routing is score-based in graph.py.

    ANSWER_MODEL  (default: llama3.2:3b)
      Smarter, slower. Used for all actual answer generation.
      Better at following instructions and synthesizing multi-source context.

  And TWO embedding configurations (same model by default, but independently
  configurable so you can swap to e.g. mxbai-embed-large for the DB):

    DOCS_EMBED_MODEL  (default: nomic-embed-text)
    DB_EMBED_MODEL    (default: nomic-embed-text)

Environment variables
─────────────────────
  LLM_PROVIDER        "ollama" (default) | "openai"
  OLLAMA_HOST         http://localhost:11434  (http://ollama:11434 in Docker)
  ROUTER_MODEL        llama3.2:1b   — fast routing / classification
  ANSWER_MODEL        llama3.2:3b   — answer generation
  DOCS_EMBED_MODEL    nomic-embed-text
  DB_EMBED_MODEL      nomic-embed-text
"""

import os

PROVIDER         = os.getenv("LLM_PROVIDER",       "ollama")
OLLAMA_HOST      = os.getenv("OLLAMA_HOST",         "http://localhost:11434")
ROUTER_MODEL     = os.getenv("ROUTER_MODEL",        "llama3.2:1b")
ANSWER_MODEL     = os.getenv("ANSWER_MODEL",        "llama3.2:3b")
DOCS_EMBED_MODEL = os.getenv("DOCS_EMBED_MODEL",    "nomic-embed-text")
DB_EMBED_MODEL   = os.getenv("DB_EMBED_MODEL",      "nomic-embed-text")


# ── LangChain LLMs ───────────────────────────────────────────────────────────

def get_router_llm():
    """Fast LLM — for classification and quick decisions (llama3.2:1b)."""
    if PROVIDER == "ollama":
        from langchain_ollama import ChatOllama
        return ChatOllama(model=ROUTER_MODEL, base_url=OLLAMA_HOST, temperature=0)
    from langchain_openai import ChatOpenAI
    return ChatOpenAI(model="gpt-4o-mini", temperature=0)


def get_answer_llm():
    """Smart LLM — for answer generation and synthesis (llama3.2:3b)."""
    if PROVIDER == "ollama":
        from langchain_ollama import ChatOllama
        return ChatOllama(model=ANSWER_MODEL, base_url=OLLAMA_HOST, temperature=0)
    from langchain_openai import ChatOpenAI
    return ChatOpenAI(model="gpt-4o", temperature=0)


# ── LlamaIndex embed models ───────────────────────────────────────────────────

def get_docs_embed_model():
    """Embedding model for document chunks (nomic-embed-text by default)."""
    if PROVIDER == "ollama":
        from llama_index.embeddings.ollama import OllamaEmbedding
        return OllamaEmbedding(model_name=DOCS_EMBED_MODEL, base_url=OLLAMA_HOST)
    from llama_index.embeddings.openai import OpenAIEmbedding
    return OpenAIEmbedding(model="text-embedding-3-small")


def get_db_embed_model():
    """Embedding model for database record text (independently configurable)."""
    if PROVIDER == "ollama":
        from llama_index.embeddings.ollama import OllamaEmbedding
        return OllamaEmbedding(model_name=DB_EMBED_MODEL, base_url=OLLAMA_HOST)
    from llama_index.embeddings.openai import OpenAIEmbedding
    return OpenAIEmbedding(model="text-embedding-3-small")

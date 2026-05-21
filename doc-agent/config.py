"""
config.py — provider abstraction
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Frameworks used
───────────────
  LangChain       langchain-ollama / langchain-openai
                    · ChatOllama       — local LLM via Ollama
                    · ChatOpenAI       — cloud LLM via OpenAI API

  LlamaIndex      llama-index-llms-ollama / llama-index-llms-openai
                    · Ollama           — LlamaIndex-native LLM wrapper
                    · OpenAI (Llama)   — LlamaIndex-native LLM wrapper

                  llama-index-embeddings-ollama / llama-index-embeddings-openai
                    · OllamaEmbedding  — embeds text locally (nomic-embed-text)
                    · OpenAIEmbedding  — embeds text via OpenAI API

Role in the system
──────────────────
  Single source of truth for provider configuration.
  All other files call get_langchain_llm() or get_llama_index_models()
  so the active provider (OpenAI vs Ollama) is controlled entirely by
  the LLM_PROVIDER environment variable — no other file needs changing.

Environment variables
─────────────────────
  LLM_PROVIDER        "ollama" (default) | "openai"
  OLLAMA_HOST         URL of the Ollama server  (default: http://localhost:11434)
                      In Docker Compose this must be  http://ollama:11434
  OLLAMA_LLM_MODEL    LLM model to pull/use    (default: llama3.2:1b)
  OLLAMA_EMBED_MODEL  Embedding model          (default: nomic-embed-text)
"""

import os

PROVIDER          = os.getenv("LLM_PROVIDER",       "ollama")
OLLAMA_HOST       = os.getenv("OLLAMA_HOST",         "http://localhost:11434")
OLLAMA_LLM_MODEL  = os.getenv("OLLAMA_LLM_MODEL",   "llama3.2:3b")
OLLAMA_EMBED_MODEL= os.getenv("OLLAMA_EMBED_MODEL",  "nomic-embed-text")


def get_langchain_llm():
    """Returns a LangChain chat model (ChatOllama or ChatOpenAI)."""
    if PROVIDER == "ollama":
        from langchain_ollama import ChatOllama
        return ChatOllama(
            model=OLLAMA_LLM_MODEL,
            base_url=OLLAMA_HOST,
            temperature=0,
        )
    from langchain_openai import ChatOpenAI
    return ChatOpenAI(model="gpt-4o-mini", temperature=0)


def get_llama_index_models():
    """Returns (llm, embed_model) for LlamaIndex Settings."""
    if PROVIDER == "ollama":
        from llama_index.llms.ollama import Ollama
        from llama_index.embeddings.ollama import OllamaEmbedding
        llm = Ollama(
            model=OLLAMA_LLM_MODEL,
            base_url=OLLAMA_HOST,
            request_timeout=120.0,
        )
        embed = OllamaEmbedding(
            model_name=OLLAMA_EMBED_MODEL,
            base_url=OLLAMA_HOST,
        )
        return llm, embed

    from llama_index.llms.openai import OpenAI as LlamaOpenAI
    from llama_index.embeddings.openai import OpenAIEmbedding
    return (
        LlamaOpenAI(model="gpt-4o-mini", temperature=0),
        OpenAIEmbedding(model="text-embedding-3-small"),
    )

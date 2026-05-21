"""
config.py — multi-framework provider abstraction
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Frameworks used
───────────────
  CrewAI          crewai.LLM
                    · Native CrewAI LLM wrapper (uses litellm under the hood)
                    · Supports Ollama via "ollama/<model>" slug

  DSPy            dspy.LM + dspy.configure()
                    · DSPy has its OWN global LM configuration (separate from
                      CrewAI's). Must be called once at startup before any
                      dspy.Predict / dspy.ChainOfThought is invoked.
                    · Also uses litellm, same Ollama endpoint

  LlamaIndex      llama-index-embeddings-ollama / llama-index-embeddings-openai
                    · Embedding model used only during ingestion (ingest.py)

Key difference from doc-agent
──────────────────────────────
  doc-agent had ONE LLM framework (LangChain ChatOllama) for everything.
  crewdspy-doc-agent has TWO independent LLM configurations:

    get_crewai_llm()     → crewai.LLM  used by CrewAI Agent objects
    configure_dspy()     → dspy.LM     used by DSPy Signatures/Modules

  Both point to the same model (OLLAMA_LLM_MODEL), but each framework
  manages its own connection and prompt formatting independently.

Environment variables
─────────────────────
  LLM_PROVIDER        "ollama" (default) | "openai"
  OLLAMA_HOST         http://localhost:11434  (http://ollama:11434 in Docker)
  OLLAMA_LLM_MODEL    llama3.2:3b  — used by both CrewAI and DSPy
  OLLAMA_EMBED_MODEL  nomic-embed-text  — used by LlamaIndex
"""

import os

PROVIDER         = os.getenv("LLM_PROVIDER",       "ollama")
OLLAMA_HOST      = os.getenv("OLLAMA_HOST",         "http://localhost:11434")
OLLAMA_LLM_MODEL = os.getenv("OLLAMA_LLM_MODEL",   "llama3.2:3b")
OLLAMA_EMBED     = os.getenv("OLLAMA_EMBED_MODEL",  "nomic-embed-text")
CREW_VERBOSE     = os.getenv("CREW_VERBOSE",        "true").lower() == "true"


# ── CrewAI LLM ────────────────────────────────────────────────────────────────

def get_crewai_llm():
    """
    Returns a CrewAI-native LLM object.
    CrewAI uses its own LLM class (backed by litellm) rather than LangChain.
    The model slug format is  "ollama/<model>"  for Ollama.
    """
    from crewai import LLM
    if PROVIDER == "ollama":
        return LLM(
            model=f"ollama/{OLLAMA_LLM_MODEL}",
            base_url=OLLAMA_HOST,
        )
    return LLM(model="openai/gpt-4o-mini")


# ── DSPy LM ───────────────────────────────────────────────────────────────────

def configure_dspy():
    """
    Configures DSPy's global language model.

    DSPy maintains its own global LM state (dspy.settings.lm). Every
    dspy.Predict / dspy.ChainOfThought call uses this global LM unless
    overridden locally.

    Must be called ONCE at startup before any DSPy module is used.
    The slug format for Ollama in DSPy 2.x is "ollama_chat/<model>".
    """
    import dspy
    if PROVIDER == "ollama":
        lm = dspy.LM(
            model=f"ollama_chat/{OLLAMA_LLM_MODEL}",
            api_base=OLLAMA_HOST,
            api_key="ollama",       # litellm requires a non-empty key for Ollama
        )
    else:
        lm = dspy.LM("openai/gpt-4o-mini")
    dspy.configure(lm=lm)


# ── LlamaIndex embed model ────────────────────────────────────────────────────

def get_embed_model():
    """Embedding model for LlamaIndex (used only during ingestion)."""
    if PROVIDER == "ollama":
        from llama_index.embeddings.ollama import OllamaEmbedding
        return OllamaEmbedding(model_name=OLLAMA_EMBED, base_url=OLLAMA_HOST)
    from llama_index.embeddings.openai import OpenAIEmbedding
    return OpenAIEmbedding(model="text-embedding-3-small")

# MangóLab AI — Strategic Roadmap 2026

## Executive Summary

MangóLab AI enters 2026 with a clear mandate: move from research prototypes to
production-grade compound AI systems, while simultaneously building the educational
infrastructure to grow the AI/ML talent pipeline in Puerto Rico.

Our three strategic pillars for 2026 are:
1. **Ship compound AI systems** — AMPLIFY reaches production readiness by Q3 2026
2. **Launch community education** — First public workshop series by August 2026
3. **Establish research partnerships** — Formalize collaboration with NASA, UPRM, and NSF

---

## Technical Strategy

### From Single Models to Compound Systems

The paradigm shift in production AI is clear: state-of-the-art results no longer
come from bigger monolithic models but from carefully orchestrated compound systems.
A compound AI system combines:
- A fast router (classification, routing decisions)
- Specialized sub-models (domain experts, code generators, summarizers)
- Retrieval systems (RAG pipelines, vector databases, SQL databases)
- Evaluation layers (LLM-as-judge, RAGAS metrics, human feedback)

MangóLab's multi-rag architecture embodies this philosophy: a 1B router model
and a 3B answer model, each optimized for their specific role.

### Infrastructure Priorities

**Q1-Q2 2026 — Foundation**
- Migrate all projects from Docker Compose to Kubernetes (K3s for local dev)
- Implement MLflow for experiment tracking across all fine-tuning runs
- Deploy Langfuse for LLM observability in AMPLIFY production
- Establish pgvector as the production vector store (replacing FAISS/local indexes)

**Q3 2026 — Scale**
- Implement batch inference pipelines for document processing
- Deploy Qdrant as a dedicated vector database for the community portal
- Launch automated RAGAS evaluation pipeline for all RAG systems

**Q4 2026 — Optimize**
- Fine-tune a domain-specific LLM on MangóLab's internal knowledge base
- Implement streaming responses in all user-facing applications
- Deploy model quantization (AWQ/GGUF) for faster local inference

### Model Selection Philosophy

MangóLab follows a "right-size model" policy:
- **1B models**: routing, classification, yes/no decisions
- **3B-7B models**: general Q&A, summarization, code generation
- **13B-70B models**: complex reasoning, multi-step analysis (cloud only)
- **Proprietary APIs**: only when open-source alternatives are insufficient

---

## Research Agenda

### AMPLIFY v2 — Multi-Agent Extension

AMPLIFY v2 will extend the single-agent architecture to a multi-agent system where
specialized sub-agents collaborate on complex tasks:

- **Retrieval Agent**: Handles all RAG operations across multiple knowledge bases
- **Analysis Agent**: Performs quantitative analysis and data interpretation
- **Synthesis Agent**: Combines outputs from multiple agents into coherent responses
- **Evaluation Agent**: Scores response quality and routes low-confidence answers for human review

### Knowledge Graph Integration

A planned research track for H2 2026 explores integrating LlamaIndex's knowledge
graph capabilities alongside the existing vector search. Knowledge graphs excel at:
- Capturing relationships between entities (person → project → technology)
- Multi-hop reasoning ("which team members work on projects using LangGraph?")
- Reducing hallucination on factual relationship queries

### Continual Learning Pipeline

Static RAG systems degrade as the world changes. MangóLab's continual learning
research explores automatic knowledge base refresh:
1. Document change detection (file hashes, RSS feeds, API polling)
2. Incremental indexing (add new chunks without full re-embedding)
3. Stale chunk detection (flag low-confidence retrieval for human review)
4. Embedding drift detection (monitor cosine similarity distribution over time)

---

## Community Education Plan

### Workshop Series: "AI para Puerto Rico"

**Workshop 1: Intro to ML (No code)**
- Target: High school students, zero background
- Duration: 3 hours
- Topics: What is ML, how recommendation systems work, AI ethics

**Workshop 2: Build your first classifier (Low code)**
- Target: University students, Python basics
- Duration: 4 hours
- Topics: scikit-learn, classification, confusion matrices, precision/recall

**Workshop 3: Build a RAG pipeline**
- Target: CS/Engineering students with Python experience
- Duration: 6 hours (full day)
- Topics: Embeddings, vector search, LlamaIndex, FAISS, LangChain

**Workshop 4: Fine-tune your own LLM**
- Target: Graduate students and practitioners
- Duration: 8 hours
- Topics: LoRA, Unsloth, Hugging Face, evaluation with RAGAS

### Partnership Targets

| Institution | Collaboration Type | Status |
|---|---|---|
| UPRM Mayagüez | Workshop venue + student recruitment | In talks |
| InterAmerican University | Curriculum integration | Planned |
| PR Dept. of Education | K-12 AI literacy program | Planned |
| NASA Ames | Research continuation (AMPLIFY) | Active |
| NSF | Grant application (AI education) | Planned Q3 |

---

## Budget Overview (Estimated)

| Category | Q1-Q2 | Q3-Q4 | Total |
|---|---|---|---|
| Cloud infrastructure | $800 | $1,200 | $2,000 |
| Workshop materials | $500 | $1,500 | $2,000 |
| Research compute (GPU hours) | $1,000 | $2,000 | $3,000 |
| Open source tooling licenses | $0 | $0 | $0 |
| Community events | $300 | $700 | $1,000 |
| **Total** | **$2,600** | **$5,400** | **$8,000** |

All MangóLab tools remain open source under the MIT License. Revenue from
consulting and enterprise workshops funds the community education program.

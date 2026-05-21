"""
signatures.py — DSPy Signatures and Modules
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Frameworks used
───────────────
  DSPy            dspy-ai
                    · dspy.Signature    — declares the INPUT and OUTPUT fields
                                          of an LLM call as a typed class
                    · dspy.InputField   — annotates an input with description
                    · dspy.OutputField  — annotates an output with description
                    · dspy.Module       — composable unit (like a PyTorch Module)
                    · dspy.Predict      — simplest predictor: one LLM call
                    · dspy.ChainOfThought — adds an auto-generated "reasoning"
                                            field before the output (CoT prompt)

What is DSPy? (vs. LangChain manual prompts)
─────────────────────────────────────────────
  doc-agent used LangChain with hand-crafted f-string prompts:
      "Use the document excerpts below to answer the question..."

  crewdspy-doc-agent uses DSPy Signatures instead.
  A Signature is a DECLARATION of what the LLM should do:

    class AnswerFromDocs(dspy.Signature):
        "Answer using retrieved document context."
        context  = dspy.InputField(...)
        question = dspy.InputField(...)
        answer   = dspy.OutputField(...)

  DSPy then GENERATES the actual prompt from this declaration.
  More importantly, DSPy can OPTIMIZE the prompt automatically using
  a teleprompter (MIPRO, BootstrapFewShot) — you provide examples,
  DSPy rewrites the prompt to maximize a metric. No hand-tuning needed.

  ChainOfThought(AnswerFromDocs) automatically adds:
      "Reasoning: Let's think step by step..."
  before the answer field — without you writing the CoT prompt manually.

Role in the system
──────────────────
  signatures.py contains the ANSWER GENERATION layer.
  It is used in two places:

    1. main.py (direct path):
       question → DirectModule.forward(question) → answer
       (no documents, pure general knowledge)

    2. main.py (docs path, after CrewAI research):
       question + research_summary → RAGModule.forward(...) → answer
       (grounded in the researcher agent's extracted context)

  The crew (crew.py) handles orchestration and research.
  DSPy modules handle the final structured answer generation.
  This is the clean separation: CrewAI = WHO does WHAT, DSPy = HOW the answer is formed.
"""

import dspy


# ── Signatures ────────────────────────────────────────────────────────────────
# A Signature is the SPEC of an LLM call.
# The docstring becomes part of the prompt instruction.
# Field descriptions guide the model on what each field means.

class AnswerFromDocs(dspy.Signature):
    """
    Answer a question using research extracted from indexed documents.
    Be specific and cite facts from the provided context.
    """
    context:  str = dspy.InputField(
        desc="Research summary and document excerpts extracted by the researcher agent"
    )
    question: str = dspy.InputField(
        desc="The user's question to answer"
    )
    answer:   str = dspy.OutputField(
        desc="A complete, grounded answer that uses information from the context"
    )


class DirectAnswer(dspy.Signature):
    """
    Answer a question from general knowledge.
    Be concise and accurate.
    """
    question: str = dspy.InputField(
        desc="The user's question"
    )
    answer:   str = dspy.OutputField(
        desc="A clear, concise answer from general knowledge"
    )


# ── Modules ───────────────────────────────────────────────────────────────────
# A Module wraps one or more predictors into a reusable callable.
# dspy.ChainOfThought adds an intermediate "reasoning" step automatically —
# the LLM first writes its reasoning, THEN produces the output field.
# This improves answer quality without any manual CoT prompt engineering.

class RAGModule(dspy.Module):
    """
    Generates an answer grounded in retrieved document context.
    Uses ChainOfThought so the model reasons before answering.

    Called from main.py after the CrewAI researcher agent returns
    a research summary. The crew handles retrieval and extraction;
    this module handles structured answer generation.
    """
    def __init__(self):
        super().__init__()
        self.generate = dspy.ChainOfThought(AnswerFromDocs)

    def forward(self, context: str, question: str) -> dspy.Prediction:
        return self.generate(context=context, question=question)


class DirectModule(dspy.Module):
    """
    Answers from general knowledge — no documents needed.
    Used when the vector similarity score is below the routing threshold,
    meaning the indexed documents don't cover the question.

    Same role as doc-agent's direct_answer_node, but implemented as
    a DSPy module instead of a LangChain prompt template.
    """
    def __init__(self):
        super().__init__()
        self.generate = dspy.ChainOfThought(DirectAnswer)

    def forward(self, question: str) -> dspy.Prediction:
        return self.generate(question=question)

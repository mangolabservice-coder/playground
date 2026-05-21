"""Deterministic orchestration only — no LLM calls."""

from .external_gather import gather_external_context_via_mcp

__all__ = ["gather_external_context_via_mcp"]

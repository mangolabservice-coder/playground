"""Shared MCP orchestration: deterministic facts → three LLMs → saved Markdown artifact."""

from __future__ import annotations

from mcp import ClientSession

from orchestration.deterministic.external_gather import gather_external_context_via_mcp
from orchestration.mcp_utils import tool_result_value


async def run_product_pipeline(
    session: ClientSession,
    user_prompt: str,
    *,
    artifact_slug: str | None,
) -> dict[str, str]:
    """Facts (tools/APIs) → primary → secondary → tertiary LLMs → ``save_deliverable`` via MCP."""
    prompt_clean = user_prompt.strip()
    if not prompt_clean:
        raise ValueError("user_prompt is empty")

    print("\n=== Phase A — deterministic MCP tools (external APIs, no LLM) ===")
    grounding = await gather_external_context_via_mcp(session, prompt_clean)
    print(grounding[:2000] + ("…\n[truncated]" if len(grounding) > 2000 else ""))

    print("\n=== Phase B — MCP → ask_primary_llm (draft using grounding facts) ===")
    r_draft = await session.call_tool(
        "ask_primary_llm",
        arguments={
            "prompt": (
                "You are drafting a deliverable for the user.\n\n"
                f"USER REQUEST:\n{prompt_clean}\n\n"
                "GROUNDING FACTS (from live APIs — treat as authoritative for numbers/names you use):\n"
                f"{grounding}\n\n"
                "Reply in Markdown only (no outer code fences). "
                "Use clear ## and ### headings. Reference relevant grounding facts explicitly "
                "where they improve accuracy (weather snapshot, country profile, FX rate). "
                "Avoid invented URLs or citations beyond what grounding provides. "
                "Prefer English unless the user wrote in another language."
            ),
        },
    )
    draft = str(tool_result_value(r_draft)).strip()
    print(draft[:1200] + ("…\n[truncated print]" if len(draft) > 1200 else ""))

    print("\n=== Phase B — MCP → ask_secondary_llm (expand + stress-test draft) ===")
    r_mid = await session.call_tool(
        "ask_secondary_llm",
        arguments={
            "prompt": (
                "You are the second reviewer model. Improve the Markdown draft below.\n"
                "Goals: tighter structure, fix vague claims against the grounding facts, "
                "add missing practical implications, preserve factual fidelity.\n"
                "Still Markdown only; no outer ``` fences.\n\n"
                "--- GROUNDING ---\n"
                f"{grounding}\n"
                "--- DRAFT ---\n"
                f"{draft}\n"
                "--- END ---"
            ),
        },
    )
    revised = str(tool_result_value(r_mid)).strip()

    print("\n=== Phase B — MCP → ask_tertiary_llm (final synthesis) ===")
    r_final = await session.call_tool(
        "ask_tertiary_llm",
        arguments={
            "prompt": (
                "You are the third synthesizer model. Produce ONE final Markdown document for the user.\n"
                "Merge strengths from prior drafts; resolve contradictions conservatively.\n"
                "Include a short ## Executive summary at the top.\n"
                "Append ## Caveats with brief bullets on uncertainty or limits.\n"
                "Ground quantitative statements in the facts block when applicable.\n"
                "Markdown only; no outer ``` fences.\n\n"
                f"USER REQUEST:\n{prompt_clean}\n\n"
                "--- GROUNDING ---\n"
                f"{grounding}\n"
                "--- REVISED DRAFT ---\n"
                f"{revised}\n"
                "--- END ---"
            ),
        },
    )
    final_md = str(tool_result_value(r_final)).strip()

    print("\n=== Phase C — deterministic MCP → save_deliverable ===")
    slug_arg = (artifact_slug or "").strip()
    r_save = await session.call_tool(
        "save_deliverable",
        arguments={
            "slug": slug_arg,
            "markdown_body": final_md,
            "title_line": prompt_clean[:200],
        },
    )
    save_msg = str(tool_result_value(r_save)).strip()

    print("\n=== Phase C — MCP → dispatch_integration_event (optional webhook) ===")
    r_evt = await session.call_tool(
        "dispatch_integration_event",
        arguments={
            "event_type": "artifact_ready",
            "detail": save_msg[:800],
        },
    )
    integration_msg = str(tool_result_value(r_evt)).strip()

    return {
        "grounding_markdown": grounding,
        "draft_markdown": draft,
        "revised_markdown": revised,
        "final_markdown": final_md,
        "save_message": save_msg,
        "integration_message": integration_msg,
    }

"""Agent client over MCP Streamable HTTP.

``AGENT_MODE=dual_llm`` (Compose default): orchestrates **two** LLMs only through MCP tools
``ask_primary_llm`` and ``ask_secondary_llm`` — no direct HTTP calls to Ollama from here.

``AGENT_MODE=debate``: alternating **for / against** turns between the two models (same MCP tools).

``AGENT_MODE=product``: Phase **A** gathers facts via deterministic MCP tools (weather / country / FX); phase **B** chains three separate LLMs through MCP (primary draft → secondary revise → tertiary synthesize); phase **C** saves Markdown under ``./artifacts`` and records an integration audit/webhook event.

``AGENT_MODE=math``: deterministic arithmetic demo (regex planner).
"""

from __future__ import annotations

import asyncio
import os
import re
import sys
from typing import Any

from mcp import ClientSession
from mcp import types
from mcp.client.streamable_http import streamable_http_client

from orchestration.product_pipeline import run_product_pipeline


def _mcp_endpoint(raw: str) -> str:
    base = raw.strip().rstrip("/")
    if not base.startswith(("http://", "https://")):
        raise SystemExit(f"MCP_SERVER_URL must be http(s): {raw!r}")
    if base.endswith("/mcp"):
        return base
    return base + "/mcp"


def _tool_result_value(result: types.CallToolResult) -> Any:
    """Prefer structured payloads (numbers), fall back to text blocks."""
    sc = getattr(result, "structured_content", None)
    if sc is not None:
        return sc
    if not result.content:
        return None
    block = result.content[0]
    if isinstance(block, types.TextContent):
        return block.text
    return str(block)


def _parse_math_then_greet(task: str) -> tuple[int, int, float, str] | None:
    """Parse '(a + b) * k ... greet Name'. Returns (a,b,k,name) or None."""
    m = re.search(r"\(\s*(\d+)\s*\+\s*(\d+)\s*\)\s*\*\s*([\d.]+)", task)
    if not m:
        return None
    a, b = int(m.group(1)), int(m.group(2))
    k = float(m.group(3))
    gm = re.search(r"greet\s+([A-Za-z][A-Za-z '-]*)", task, re.I)
    name = gm.group(1).strip() if gm else "friend"
    return a, b, k, name


async def _run_dual_llm_via_mcp(session: ClientSession, topic: str) -> None:
    """Two-step workflow; both LLMs are reached only through MCP server tools."""
    print("\n=== Step 1 — Client calls MCP tool: ask_primary_llm (draft) ===")
    r1 = await session.call_tool(
        "ask_primary_llm",
        arguments={
            "prompt": (
                "Reply in English. Be concise (under 120 words). "
                f"Explain for a developer: {topic}"
            ),
        },
    )
    draft = str(_tool_result_value(r1))
    print(draft)

    print("\n=== Step 2 — Client calls MCP tool: ask_secondary_llm (second model) ===")
    r2 = await session.call_tool(
        "ask_secondary_llm",
        arguments={
            "prompt": (
                "Reply in English. Maximum 80 words. Another LLM produced the draft below. "
                "Give ONE concrete caveat or improvement developers should remember "
                "(no generic filler).\n\n---\n"
                f"{draft}\n---"
            ),
        },
    )
    second = str(_tool_result_value(r2))
    print(second)


async def _run_debate_via_mcp(session: ClientSession, motion: str, rounds: int) -> None:
    """Alternate primary (odd turns) vs secondary (even turns) on a single motion."""
    history_parts: list[str] = []

    for turn in range(1, rounds + 1):
        transcript = "\n\n".join(history_parts) if history_parts else "(no prior turns)"

        if turn == 1:
            prompt = (
                f'Debate motion: "{motion}". You are **Model A** (opening). '
                "Argue **in favor** with a clear thesis and two concrete reasons "
                "(max ~130 words). Reply in English."
            )
            tool_name = "ask_primary_llm"
            label = "Model A — opening (FOR)"
        elif turn == 2:
            prompt = (
                f'Debate motion: "{motion}". You are **Model B** (opening). '
                "Model A said:\n\n"
                f"{history_parts[-1]}\n\n"
                "Argue **against** or sharply challenge Model A with alternative framing "
                "(max ~130 words). Reply in English."
            )
            tool_name = "ask_secondary_llm"
            label = "Model B — opening (AGAINST)"
        elif turn % 2 == 1:
            prompt = (
                f'Debate motion: "{motion}". You are **Model A** (rebuttal round {turn}). '
                "Full transcript:\n\n"
                f"{transcript}\n\n"
                "Rebut Model B’s latest points and strengthen your side "
                "(max ~130 words). Reply in English."
            )
            tool_name = "ask_primary_llm"
            label = f"Model A — rebuttal (round {turn})"
        else:
            prompt = (
                f'Debate motion: "{motion}". You are **Model B** (rebuttal round {turn}). '
                "Full transcript:\n\n"
                f"{transcript}\n\n"
                "Counter-rebut Model A and press your strongest objection "
                "(max ~130 words). Reply in English."
            )
            tool_name = "ask_secondary_llm"
            label = f"Model B — rebuttal (round {turn})"

        print(f"\n=== Debate turn {turn}/{rounds} — MCP → {tool_name} ({label}) ===")
        resp = await session.call_tool(tool_name, arguments={"prompt": prompt})
        text = str(_tool_result_value(resp)).strip()
        history_parts.append(f"[Turn {turn}]\n{text}")
        print(text)


async def _run_product_via_mcp(
    session: ClientSession,
    user_prompt: str,
    artifact_slug: str | None,
) -> None:
    """Full pipeline; every LLM call and persistence goes through MCP tools."""
    result = await run_product_pipeline(session, user_prompt, artifact_slug=artifact_slug)
    print("\n=== Product pipeline — complete ===")
    print(result["save_message"])
    print(result.get("integration_message", ""))


async def _run_math_demo(session: ClientSession, task: str) -> None:
    plan = _parse_math_then_greet(task)
    if plan is None:
        print(
            "\n(Math mode) Could not parse DEMO_TASK. Example:\n"
            "  Compute (19 + 23) * 2 using tools, then greet Ada."
        )
        return

    a, b, k, name = plan
    print(f"\nPlan: add({a},{b}) → multiply(sum,{k}) → greet({name!r})")

    r1 = await session.call_tool("add", arguments={"a": a, "b": b})
    s1 = _tool_result_value(r1)
    print(f"  add → {s1!r}")

    r2 = await session.call_tool("multiply", arguments={"a": float(s1), "b": k})
    s2 = _tool_result_value(r2)
    print(f"  multiply → {s2!r}")

    r3 = await session.call_tool("greet", arguments={"name": name})
    s3 = _tool_result_value(r3)
    print(f"  greet → {s3!r}")

    welcome = await session.read_resource("memo://welcome")
    if welcome.contents:
        wc = welcome.contents[0]
        if isinstance(wc, types.TextResourceContents):
            snippet = wc.text[:200] + ("…" if len(wc.text) > 200 else "")
            print(f"\nResource memo://welcome → {snippet!r}")


async def run_agent(base_url: str) -> None:
    url = _mcp_endpoint(base_url)
    mode = os.environ.get("AGENT_MODE", "dual_llm").strip().lower()
    cli_prompt = " ".join(sys.argv[1:]).strip() if len(sys.argv) > 1 else ""
    task = os.environ.get(
        "DEMO_TASK",
        "Compute (19 + 23) * 2 using tools, then greet Ada.",
    ).strip()
    topic = os.environ.get("TOPIC", "").strip() or (
        "what the Model Context Protocol (MCP) is and why tools matter for agents."
    )
    debate_motion = (
        os.environ.get("DEBATE_MOTION", "").strip()
        or os.environ.get("TOPIC", "").strip()
        or "Organizations should prefer small open models plus MCP tools over one giant closed API for internal agents."
    )
    try:
        debate_rounds = int(os.environ.get("DEBATE_ROUNDS", "4"))
    except ValueError:
        debate_rounds = 4
    debate_rounds = max(2, min(debate_rounds, 12))

    user_prompt_product = os.environ.get("USER_PROMPT", "").strip() or cli_prompt
    product_slug_raw = os.environ.get("PRODUCT_SLUG", "").strip()

    _modes = frozenset({"math", "dual_llm", "two_llm", "llm", "debate", "product"})
    if mode not in _modes:
        raise SystemExit(
            f"Unknown AGENT_MODE: {mode!r} (use dual_llm, debate, math, or product)"
        )

    print(f"Connecting MCP client → {url}")
    print(f"AGENT_MODE={mode!r}")
    if mode == "debate":
        print(f"DEBATE_ROUNDS={debate_rounds}")
        print(f"DEBATE_MOTION={debate_motion!r}")
    if mode == "product":
        prev = user_prompt_product[:160]
        suf = "…" if len(user_prompt_product) > 160 else ""
        print(f"USER_PROMPT preview: {prev!r}{suf}")
        if product_slug_raw:
            print(f"PRODUCT_SLUG={product_slug_raw!r}")

    async with streamable_http_client(url) as (read_stream, write_stream, _get_sid):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()

            tools = await session.list_tools()
            print("Tools:", [t.name for t in tools.tools])

            resources = await session.list_resources()
            print("Resources:", [r.uri for r in resources.resources])

            if mode == "math":
                await _run_math_demo(session, task)
            elif mode in ("dual_llm", "two_llm", "llm"):
                await _run_dual_llm_via_mcp(session, topic)
            elif mode == "debate":
                await _run_debate_via_mcp(session, debate_motion, debate_rounds)
            elif mode == "product":
                if not user_prompt_product:
                    raise SystemExit(
                        "product mode requires USER_PROMPT (env) or non-empty argv after script name."
                    )
                slug_opt = product_slug_raw or None
                await _run_product_via_mcp(session, user_prompt_product, slug_opt)
            else:
                raise RuntimeError(f"unreachable AGENT_MODE: {mode!r}")


def main() -> None:
    base = os.environ.get("MCP_SERVER_URL", "http://127.0.0.1:8765").strip()
    asyncio.run(run_agent(base))


if __name__ == "__main__":
    main()

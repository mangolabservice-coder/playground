"""Plan and execute non-LLM MCP tool calls (external APIs, audits).

Separated from LLM orchestration so ``product_pipeline`` stays: facts → models → persist.
"""

from __future__ import annotations

import os
import re
from typing import Any

from mcp import ClientSession

from orchestration.mcp_utils import tool_result_value


def _truthy_env(name: str) -> bool:
    return os.environ.get(name, "").strip().lower() in {"1", "true", "yes", "on"}


def _extract_lat_lon(prompt: str) -> tuple[float, float] | None:
    m = re.search(
        r"(-?\d{1,3}(?:\.\d+)?)\s*,\s*(-?\d{1,3}(?:\.\d+)?)",
        prompt,
    )
    if not m:
        return None
    lat, lon = float(m.group(1)), float(m.group(2))
    if not (-90 <= lat <= 90 and -180 <= lon <= 180):
        return None
    return lat, lon


def _extract_country_hint(prompt: str) -> str | None:
    m = re.search(
        r"\b(?:about|for|country|regarding)\s+([A-Za-z][A-Za-z\s'-]{2,48}?)(?:\.|,|\s{2,}|$)",
        prompt,
        flags=re.I,
    )
    if not m:
        return None
    name = " ".join(m.group(1).split()).strip(" '-")
    return name if len(name) >= 3 else None


def plan_external_tool_calls(user_prompt: str) -> list[tuple[str, dict[str, Any]]]:
    """Return ordered MCP tool invocations for grounding (deterministic planner)."""
    if _truthy_env("SKIP_EXTERNAL_TOOLS"):
        return []

    coords = _extract_lat_lon(user_prompt)
    if coords is None:
        lat, lon = 25.7617, -80.1918
    else:
        lat, lon = coords

    country = _extract_country_hint(user_prompt) or "Germany"

    return [
        ("fetch_weather_snapshot", {"latitude": lat, "longitude": lon}),
        ("fetch_country_snapshot", {"country_name": country}),
        ("fetch_exchange_rate", {"from_currency": "EUR", "to_currency": "USD"}),
    ]


async def gather_external_context_via_mcp(session: ClientSession, user_prompt: str) -> str:
    """Run curated external-data tools via MCP; returns a Markdown block for LLM prompts."""
    calls = plan_external_tool_calls(user_prompt)
    if not calls:
        return "## Grounding facts (external APIs)\n\n_(skipped — set SKIP_EXTERNAL_TOOLS or empty plan)_\n"

    lines = ["## Grounding facts (external APIs via MCP tools)", ""]
    for tool_name, arguments in calls:
        result = await session.call_tool(tool_name, arguments=arguments)
        snippet = str(tool_result_value(result)).strip()
        lines.append(f"### `{tool_name}`")
        lines.append(snippet or "_(empty response)_")
        lines.append("")
    return "\n".join(lines).strip()

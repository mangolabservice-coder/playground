"""Minimal MCP server (FastMCP + streamable HTTP).

Exposes deterministic tools (math, persistence, curated HTTP integrations) plus **three**
Ollama-backed LLM tools so clients orchestrate separate models strictly via MCP.

Run locally:
  pip install -r requirements.txt
  python main.py

Endpoint base: http://127.0.0.1:8765/mcp (see FastMCP ``streamable_http_path``).
"""

from __future__ import annotations

import asyncio
import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote

import httpx

from mcp.server.fastmcp import FastMCP

_host = os.environ.get("FASTMCP_HOST", "127.0.0.1")
_port = int(os.environ.get("FASTMCP_PORT", "8765"))

_primary_base = os.environ.get("OLLAMA_PRIMARY_URL", "http://127.0.0.1:11434").rstrip("/")
_secondary_base = os.environ.get("OLLAMA_SECONDARY_URL", "http://127.0.0.1:11435").rstrip("/")
_tertiary_base = os.environ.get("OLLAMA_TERTIARY_URL", "http://127.0.0.1:11436").rstrip("/")
_primary_model = os.environ.get("OLLAMA_PRIMARY_MODEL", "llama3.2:1b").strip()
_secondary_model = os.environ.get("OLLAMA_SECONDARY_MODEL", "qwen2.5:0.5b").strip()
_tertiary_model = os.environ.get("OLLAMA_TERTIARY_MODEL", "tinyllama").strip()

_http_timeout = float(os.environ.get("EXTERNAL_HTTP_TIMEOUT_SEC", "25"))

_artifacts_dir = Path(os.environ.get("ARTIFACTS_DIR", "./artifacts")).expanduser()
_integration_webhook = os.environ.get("INTEGRATION_WEBHOOK_URL", "").strip()


def _artifact_filename(slug: str, title_line: str) -> str:
    """Build a safe ``*.md`` basename under ARTIFACTS_DIR."""
    s = (slug or "").strip()
    if s:
        base = re.sub(r"[^a-zA-Z0-9._-]+", "-", s)
        base = re.sub(r"-+", "-", base).strip("-_.")[:120] or "deliverable"
    else:
        t = (title_line or "deliverable").strip().lower()
        t = re.sub(r"[^a-z0-9]+", "-", t)
        t = re.sub(r"-+", "-", t).strip("-")[:40] or "deliverable"
        ts = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
        base = f"{t}-{ts}"
    if not base.lower().endswith(".md"):
        base += ".md"
    return base


mcp = FastMCP(
    "mcp-learn-demo",
    instructions=(
        "Educational MCP server: deterministic tools (math, greet, disk artifacts, HTTP lookups), "
        "three separate Ollama LLM tools (primary / secondary / tertiary), and optional outbound "
        "integration via dispatch_integration_event. Compose multi-step workflows with call_tool."
    ),
    host=_host,
    port=_port,
    stateless_http=True,
    json_response=True,
)


async def _ollama_generate(base_url: str, model: str, prompt: str) -> str:
    """POST /api/generate with retries while models pull or cold-start."""
    url = f"{base_url}/api/generate"
    payload = {"model": model, "prompt": prompt.strip(), "stream": False}
    last_err: str | None = None
    async with httpx.AsyncClient(timeout=180.0) as client:
        for attempt in range(6):
            try:
                resp = await client.post(url, json=payload)
                resp.raise_for_status()
                data = resp.json()
                text = (data.get("response") or "").strip()
                if text:
                    return text
                last_err = "empty response from Ollama"
            except Exception as exc:
                last_err = str(exc)
            await asyncio.sleep(5)
    raise RuntimeError(f"Ollama call failed after retries ({model} @ {base_url}): {last_err}")


@mcp.tool()
def add(a: int, b: int) -> int:
    """Return the sum of two integers."""
    return a + b


@mcp.tool()
def multiply(a: float, b: float) -> float:
    """Return the product of two numbers."""
    return float(a * b)


@mcp.tool()
def greet(name: str = "world") -> str:
    """Return a short greeting for the given name."""
    clean = (name or "world").strip() or "world"
    return f"Hello, {clean}! — via MCP tool."


@mcp.tool()
async def fetch_weather_snapshot(latitude: float, longitude: float) -> str:
    """Fetch **current** weather snapshot from Open-Meteo (no API key).

    Returns a short plain-text summary suitable for grounding LLM answers.
    """
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,precipitation,weather_code",
        "timezone": "auto",
    }
    async with httpx.AsyncClient(timeout=_http_timeout, follow_redirects=True) as client:
        resp = await client.get(url, params=params)
        resp.raise_for_status()
        data = resp.json()
    cur = data.get("current") or {}
    temp = cur.get("temperature_2m")
    precip = cur.get("precipitation")
    code = cur.get("weather_code")
    return (
        f"coordinates=({latitude:.4f},{longitude:.4f}) "
        f"temperature_c≈{temp!s} precipitation_mm≈{precip!s} weather_code≈{code!s}"
    )


@mcp.tool()
async def fetch_country_snapshot(country_name: str) -> str:
    """Fetch a compact country profile from REST Countries (public HTTPS API).

    Caps payload — useful factual grounding for geopolitics / travel prompts.
    """
    raw = (country_name or "").strip()
    if not raw:
        raise ValueError("country_name is empty")
    safe = quote(raw)
    url = f"https://restcountries.com/v3.1/name/{safe}?fields=name,capital,population,currencies,languages"
    async with httpx.AsyncClient(timeout=_http_timeout, follow_redirects=True) as client:
        resp = await client.get(url)
        resp.raise_for_status()
        rows = resp.json()
    if not isinstance(rows, list) or not rows:
        return f"No REST Countries hit for query={raw!r}"
    hit = rows[0]
    name = hit.get("name", {}).get("common", raw)
    cap = ", ".join(hit.get("capital") or []) or "(unknown)"
    pop = hit.get("population")
    cur_keys = []
    cc = hit.get("currencies") or {}
    if isinstance(cc, dict):
        cur_keys = list(cc.keys())[:6]
    langs = []
    lg = hit.get("languages") or {}
    if isinstance(lg, dict):
        langs = list(lg.values())[:8]
    return (
        f"name={name} capital={cap} population≈{pop} "
        f"currencies={cur_keys or '(unknown)'} languages={langs or '(unknown)'}"
    )


@mcp.tool()
async def fetch_exchange_rate(from_currency: str, to_currency: str) -> str:
    """Latest ECB-backed FX rate via Frankfurter (no API key).

    ISO 4217 codes, e.g. ``EUR`` → ``USD``.
    """
    a = (from_currency or "").strip().upper()
    b = (to_currency or "").strip().upper()
    if len(a) != 3 or len(b) != 3:
        raise ValueError("from_currency and to_currency must be 3-letter ISO codes")
    url = "https://api.frankfurter.dev/v1/latest"
    params = {"from": a, "to": b}
    async with httpx.AsyncClient(timeout=_http_timeout, follow_redirects=True) as client:
        resp = await client.get(url, params=params)
        resp.raise_for_status()
        data = resp.json()
    rates = data.get("rates") or {}
    rate = rates.get(b)
    base_date = data.get("date") or "(unknown)"
    return f"{a}/{b} rate≈{rate!s} (as_of={base_date})"


@mcp.tool()
async def dispatch_integration_event(event_type: str, detail: str) -> str:
    """Deterministic side-effect hook: append JSONL audit line and optionally POST to webhook.

    Set ``INTEGRATION_WEBHOOK_URL`` on the MCP server to notify Slack-compatible receivers etc.
    """
    body = {
        "event_type": (event_type or "unknown").strip()[:120],
        "detail": (detail or "")[:4000],
        "ts": datetime.now(timezone.utc).isoformat(),
    }

    target_dir = _artifacts_dir.resolve()
    target_dir.mkdir(parents=True, exist_ok=True)
    audit_path = target_dir / "integration_events.jsonl"
    line = json.dumps(body, ensure_ascii=False) + "\n"
    with audit_path.open("a", encoding="utf-8") as fh:
        fh.write(line)

    if not _integration_webhook:
        return f"Recorded audit → {audit_path} (INTEGRATION_WEBHOOK_URL unset)"

    async with httpx.AsyncClient(timeout=_http_timeout, follow_redirects=True) as client:
        resp = await client.post(_integration_webhook, json=body)
        resp.raise_for_status()
    return f"Recorded audit → {audit_path}; webhook POST {_integration_webhook!r} ok ({resp.status_code})"


@mcp.tool()
async def ask_primary_llm(prompt: str) -> str:
    """Send a prompt to LLM #1 (Ollama **primary** container).

    Configure model with ``OLLAMA_PRIMARY_MODEL``.
    """
    return await _ollama_generate(_primary_base, _primary_model, prompt)


@mcp.tool()
async def ask_secondary_llm(prompt: str) -> str:
    """Send a prompt to LLM #2 (Ollama **secondary** container).

    Configure model with ``OLLAMA_SECONDARY_MODEL``.
    """
    return await _ollama_generate(_secondary_base, _secondary_model, prompt)


@mcp.tool()
async def ask_tertiary_llm(prompt: str) -> str:
    """Send a prompt to LLM #3 (Ollama **tertiary** container).

    Configure model with ``OLLAMA_TERTIARY_MODEL``. Typical pattern: final synthesis after primary+secondary.
    """
    return await _ollama_generate(_tertiary_base, _tertiary_model, prompt)


@mcp.tool()
def save_deliverable(markdown_body: str, slug: str = "", title_line: str = "") -> str:
    """Write Markdown to disk under ``ARTIFACTS_DIR`` (Compose: ``/artifacts``).

    Use after the synthesizer LLM pass to produce a durable file the host can open.
    If ``slug`` is empty, the filename is derived from ``title_line`` plus a UTC timestamp.
    """
    md = (markdown_body or "").strip()
    if not md:
        raise ValueError("markdown_body is empty")

    target_dir = _artifacts_dir.resolve()
    target_dir.mkdir(parents=True, exist_ok=True)
    fname = _artifact_filename(slug, title_line)
    path = target_dir / fname
    path.write_text(md + ("\n" if not md.endswith("\n") else ""), encoding="utf-8")
    return str(path)


@mcp.resource("memo://welcome")
def welcome_memo() -> str:
    """Static memo explaining this demo."""
    return (
        "This resource is exposed through MCP. Clients call list_resources / read_resource "
        "instead of invoking Python imports directly. "
        f"LLM tools map to primary ({_primary_model}), secondary ({_secondary_model}), "
        f"tertiary ({_tertiary_model}). External tools include weather (Open-Meteo), "
        "REST Countries, Frankfurter FX, plus dispatch_integration_event."
    )


if __name__ == "__main__":
    transport = os.environ.get("MCP_TRANSPORT", "streamable-http").strip().lower()
    if transport not in ("stdio", "streamable-http", "sse"):
        transport = "streamable-http"
    mcp.run(transport=transport)

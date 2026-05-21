"""
fetch_data.py — Fetch Fluro events, export to CSV, and convert to JSON.

Token handling (in order of priority):
  1. --token <value>   pass token directly on the command line
  2. Cached token in   .fluro_token  (written after a successful browser capture)
  3. Browser capture   via Playwright (opens browser, intercepts API request)
                       Requires:  pip install playwright && playwright install chromium

Usage:
  python fetch_data.py                # auto-capture token if needed, then fetch + export
  python fetch_data.py --token ua-... # use a specific token (also caches it)
  python fetch_data.py --refresh      # force a new browser token capture
  python fetch_data.py --skip-fetch   # skip API fetch, only re-convert existing CSV to JSON
"""

import argparse
import asyncio
import json
import csv
import re
import sys
from pathlib import Path

import requests

# ── CONFIG ────────────────────────────────────────────────────────────────────
GROUP_IDS = [
    "67dadc209234ef0036650796",
    "67dadd39c4eb4600367f5d46",
    "67dae51d97f4be0036e808a0",
    "67db87bf791e9000362c8af2",
    "67dc8352f107d2003596478a",
    "67fbd0b36ab9cd003692a6d7",
    "67fc0563bfd7e7003639fd32",
    "67fc385005987e0036162382",
    "67fc3a35aff5fe0036450086",
    "67fc3f295ae966003682cbe5",
    "67fc3fc00937c6003608f4eb",
    "67fc409a43642d00367be8ad",
    "67fc413bf7fde000362d1288",
    "67fc4db4d3fa310036494458",
    "67fc5483888a3c003610ac96",
    "67fc56d643642d00367bee30",
    "67fc5b1c209d9000363d664c",
    "67fc5ec243642d00367bf0dc",
    "67fc5ff66ab9cd003692e502",
    "67fc60ed888a3c003610af80",
]

BASE_URL  = "https://api.fluro.io/chart/groups"
PARAMS    = {
    "startDate": "2025-01-01T00:00:00.000Z",
    "endDate":   "2026-12-31T23:59:59.000Z",
}
OUTPUT_FILE   = "fluro_events.csv"
JSON_FILE     = "fluro_events.json"
TOKEN_CACHE   = Path(".fluro_token")          # stores the last captured token
SESSION_DIR   = "./browser_session"           # persistent Playwright login session
FLURO_PAGE    = "https://fluro.subsplash.com/people/groups/69e80cdeaf3a70001f3f8088/edit"
TIMEOUT_MS    = 20_000
# ─────────────────────────────────────────────────────────────────────────────


# ── Token capture ─────────────────────────────────────────────────────────────

async def _capture_via_browser() -> str | None:
    """Open a (persistent) browser, navigate to the Fluro page, and intercept
    the first api.fluro.io request that contains a Bearer ua-... token."""
    try:
        from playwright.async_api import async_playwright
    except ImportError:
        print("⚠️  Playwright not installed. Run:  pip install playwright && playwright install chromium")
        return None

    token = None
    token_event = asyncio.Event()

    async with async_playwright() as p:
        print("🌐 Opening browser to capture token...")
        ctx = await p.chromium.launch_persistent_context(
            user_data_dir=SESSION_DIR,
            headless=False,
            args=["--window-size=1280,900"],
        )
        page = ctx.pages[0] if ctx.pages else await ctx.new_page()

        def on_request(request):
            nonlocal token
            if "api.fluro.io" in request.url and not token_event.is_set():
                auth = request.headers.get("authorization", "")
                if auth.lower().startswith("bearer ua-"):
                    token = auth[len("Bearer "):].strip()
                    print(f"✅ Token captured: {token[:35]}...")
                    token_event.set()

        page.on("request", on_request)
        print(f"📡 Navigating to Fluro page...")
        await page.goto(FLURO_PAGE, wait_until="domcontentloaded")

        try:
            await asyncio.wait_for(token_event.wait(), timeout=TIMEOUT_MS / 1000)
        except asyncio.TimeoutError:
            print("⚠️  Timed out. Make sure you are logged in to Fluro in the browser window, then re-run.")

        await ctx.close()

    return token


def get_token(cli_token: str | None = None, force_refresh: bool = False) -> str:
    """Return a valid bearer token using the priority chain described in the module docstring."""

    # 1. Explicit CLI token
    if cli_token:
        TOKEN_CACHE.write_text(cli_token, encoding="utf-8")
        print(f"🔑 Using token from --token flag.")
        return cli_token

    # 2. Cached token (unless --refresh requested)
    if not force_refresh and TOKEN_CACHE.exists():
        cached = TOKEN_CACHE.read_text(encoding="utf-8").strip()
        if cached.startswith("ua-"):
            print(f"🔑 Using cached token: {cached[:35]}...")
            return cached

    # 3. Browser capture
    token = asyncio.run(_capture_via_browser())
    if not token:
        print("❌ Could not obtain a token. Exiting.")
        sys.exit(1)

    TOKEN_CACHE.write_text(token, encoding="utf-8")
    print(f"💾 Token cached in {TOKEN_CACHE}.")
    return token


# ── Fluro API ─────────────────────────────────────────────────────────────────

def fetch_events(group_id: str, token: str) -> dict | None:
    url     = f"{BASE_URL}/{group_id}/simple"
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type":  "application/json",
    }
    response = requests.get(url, headers=headers, params=PARAMS)
    if response.status_code == 401:
        # Token expired — delete cache so next run re-captures
        TOKEN_CACHE.unlink(missing_ok=True)
        print(f"❌ 401 Unauthorized for group {group_id}. Token may be expired.")
        print("   Delete .fluro_token and re-run, or use --refresh.")
        return None
    if response.status_code != 200:
        print(f"❌ Error fetching group {group_id}: {response.status_code} {response.text}")
        return None
    return response.json()


def parse_events(data: dict, group_id: str) -> list[dict]:
    parsed = []
    for event in data.get("events", []):
        parsed.append({
            "groupId":               group_id,
            "eventId":               event["_id"],
            "title":                 event["title"],
            "date":                  event["startDate"],
            "guestExpected":         event.get("stats", {}).get("guestExpected", 0),
            "expectedContactsCount": len(event.get("expectedContacts", [])),
            "checkinsCount":         len(event.get("checkins", [])),
        })
    return parsed


def write_csv(events: list[dict]) -> None:
    fieldnames = ["groupId", "eventId", "title", "date",
                  "guestExpected", "expectedContactsCount", "checkinsCount"]
    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(events)
    print(f"💾 CSV saved: {OUTPUT_FILE}  ({len(events)} events)")


def write_json(source_csv: str = OUTPUT_FILE, dest_json: str = JSON_FILE) -> None:
    """Read the CSV and write a typed JSON file ready for the dashboard."""
    data = []
    with open(source_csv, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            row["guestExpected"]         = int(row.get("guestExpected",         0) or 0)
            row["expectedContactsCount"] = int(row.get("expectedContactsCount", 0) or 0)
            row["checkinsCount"]         = int(row.get("checkinsCount",         0) or 0)
            data.append(row)
    with open(dest_json, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)
    print(f"📄 JSON saved: {dest_json}  ({len(data)} records)")


# ── Entry point ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Fetch Fluro events, save CSV + JSON.")
    parser.add_argument("--token",      metavar="TOKEN", help="Bearer token to use (skips browser capture)")
    parser.add_argument("--refresh",    action="store_true", help="Force a new browser token capture")
    parser.add_argument("--skip-fetch", action="store_true", help="Skip API fetch; re-convert existing CSV to JSON only")
    args = parser.parse_args()

    if args.skip_fetch:
        print("⏩ Skipping API fetch — converting existing CSV to JSON...")
        write_json()
        print("\n✅ Done.")
        sys.exit(0)

    token = get_token(cli_token=args.token, force_refresh=args.refresh)

    print("\n📡 Fetching Fluro events...\n")
    all_results = []

    for gid in GROUP_IDS:
        print(f"➡️  Group {gid} ...")
        data = fetch_events(gid, token)
        if data:
            parsed = parse_events(data, gid)
            all_results.extend(parsed)
            print(f"   ✅  {len(parsed)} events")
        else:
            print(f"   ⚠️  Skipped.")

    print(f"\n📦 Total events fetched: {len(all_results)}\n")

    write_csv(all_results)
    write_json()
    print("\n✅ All done — dashboard is ready to refresh.")

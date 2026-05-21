# -*- coding: utf-8 -*-
"""AnythingLLM HTTP error helpers (same idea as unified hub error parsing)."""

from __future__ import annotations

import json
import urllib.error


def parse_allm_http_error_body(err: urllib.error.HTTPError) -> str:
    """Summarize JSON error body from AnythingLLM (e.g. «No valid api key found»)."""
    try:
        raw = err.read().decode("utf-8", errors="replace")[:4000]
    except Exception:
        return err.reason or str(err)
    try:
        data = json.loads(raw)
        if isinstance(data, dict):
            msg = data.get("error") or data.get("message")
            if msg is not None:
                return str(msg).strip()
    except json.JSONDecodeError:
        pass
    return raw.strip() or (err.reason or str(err))

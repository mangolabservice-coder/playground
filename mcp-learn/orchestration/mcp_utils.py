"""Small helpers shared across orchestration modules."""

from __future__ import annotations

from typing import Any

from mcp import types


def tool_result_value(result: types.CallToolResult) -> Any:
    sc = getattr(result, "structured_content", None)
    if sc is not None:
        return sc
    if not result.content:
        return None
    block = result.content[0]
    if isinstance(block, types.TextContent):
        return block.text
    return str(block)

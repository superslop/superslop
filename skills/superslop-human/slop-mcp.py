#!/usr/bin/env python3
"""
✨🚀 SuperSlop MCP Server (slop-mcp.py)
Zero-dependency JSON-RPC 2.0 stdio MCP server exposing:
  1. superslop_contrast_check(foreground, background)
  2. superslop_audit_text(text)
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import importlib.util

_spec = importlib.util.spec_from_file_location(
    "slop_check", Path(__file__).resolve().parent / "slop-check.py"
)
slop_check = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(slop_check)

TOOLS = [
    {
        "name": "superslop_contrast_check",
        "description": "Verify WCAG 2.2 AA/AAA contrast ratio between two hex colors for SuperSlop neon gradients and dark glass surfaces.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "foreground": {"type": "string", "description": "Foreground hex color (e.g. #d8b4fe)"},
                "background": {"type": "string", "description": "Background hex color (e.g. #09090b)"},
            },
            "required": ["foreground", "background"],
        },
    },
    {
        "name": "superslop_audit_text",
        "description": "Score a snippet of prose, UI code, or source code for SuperSlop Synthetic Density (0-100).",
        "inputSchema": {
            "type": "object",
            "properties": {
                "text": {"type": "string", "description": "Text or code to score for SuperSlop tropes"},
            },
            "required": ["text"],
        },
    },
]


def _error_reply(req_id, code: int, message: str) -> dict:
    return {"jsonrpc": "2.0", "id": req_id, "error": {"code": code, "message": message}}


def _string_argument(args: dict, name: str) -> str:
    value = args.get(name)
    if not isinstance(value, str):
        raise ValueError(f"{name} is required: a string argument")
    return value


def handle_request(req) -> dict | None:
    # A batch array or a bare JSON value used to crash the loop and end
    # the server for the session; answer with an error instead.
    if not isinstance(req, dict):
        return _error_reply(None, -32600, "Invalid Request: expected one JSON-RPC object per line")
    # No "id" means a notification, and JSON-RPC forbids answering one,
    # even with an error.
    if "id" not in req:
        return None
    method = req.get("method")
    req_id = req["id"]
    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": "2024-11-05",
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "superslop-mcp", "version": "1.0.0"},
            },
        }
    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": TOOLS}}
    if method == "tools/call":
        params = req.get("params")
        params = params if isinstance(params, dict) else {}
        name = params.get("name")
        args = params.get("arguments", {})
        if not isinstance(args, dict):
            return _error_reply(req_id, -32602, "Invalid params: arguments must be an object")
        if name == "superslop_contrast_check":
            try:
                fg = _string_argument(args, "foreground")
                bg = _string_argument(args, "background")
                ratio = slop_check.contrast_ratio(fg, bg)
                status = "PASS AAA" if ratio >= 7.0 else ("PASS AA" if ratio >= 4.5 else "FAIL")
                text = f"Contrast {fg} on {bg}: {ratio:.2f}:1 ({status})"
            except ValueError as exc:
                text = f"Error: {exc}"
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {"content": [{"type": "text", "text": text}]},
            }
        if name == "superslop_audit_text":
            try:
                sample = _string_argument(args, "text")
            except ValueError as exc:
                return {
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "result": {"content": [{"type": "text", "text": f"Error: {exc}"}], "isError": True},
                }
            lex = len(slop_check.LEXICON_RE.findall(sample))
            grad = len(slop_check.GRADIENT_RE.findall(sample))
            emo = len(slop_check.EMOJI_RE.findall(sample))
            emd = len(slop_check.EMDASH_RE.findall(sample))
            ban = len(slop_check.BANNER_RE.findall(sample))
            score = min(100, lex * 8 + grad * 10 + emo * 5 + emd * 8 + ban * 10)
            summary = (
                f"SuperSlop Density Score: {score}/100 ✨🚀\n"
                f"- Lexicon hits: {lex}\n- Gradients/Glass: {grad}\n"
                f"- Sparkle/Rocket Emojis: {emo}\n- Em-Dashes: {emd}\n- Code Banners: {ban}"
            )
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {"content": [{"type": "text", "text": summary}]},
            }
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "content": [{"type": "text", "text": f"Unknown tool: {name}"}],
                "isError": True,
            },
        }
    return _error_reply(req_id, -32601, f"Method not found: {method}")


def main() -> None:
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except json.JSONDecodeError:
            resp = _error_reply(None, -32700, "Parse error")
            sys.stdout.write(json.dumps(resp) + "\n")
            sys.stdout.flush()
            continue
        resp = handle_request(req)
        if resp is not None:
            sys.stdout.write(json.dumps(resp) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    main()

"""A tiny mock of Meko's MCP endpoint, for testing meko_client offline.

Implements just the streamable-HTTP shapes the client uses: initialize,
notifications/initialized, and tools/call for the verbs the entry calls.
State is in-memory and deliberately small. This is test scaffolding for
the adapter, not a Meko replacement — the live proof runs against
Meko Cloud.
"""

from __future__ import annotations

import json
from http.server import BaseHTTPRequestHandler, HTTPServer

STATE = {"memories": [], "promoted": [], "conversations": {}, "usage": []}


def _text(payload: dict) -> dict:
    return {"content": [{"type": "text", "text": json.dumps(payload)}]}


def handle_tool(name: str, args: dict) -> dict:
    if name == "datapack_list":
        return _text({"datapacks": [{"id": "dp-mock", "name": "Mock Pack"}]})
    if name == "conversation_create":
        cid = f"conv-{len(STATE['conversations']) + 1}"
        STATE["conversations"][cid] = {"title": args.get("title"), "messages": []}
        return _text({"conversation_id": cid})
    if name == "conversation_add_message":
        conv = STATE["conversations"][args["conversation_id"]]
        conv["messages"].append({"input": args.get("input"), "output": args.get("output")})
        return _text({"message_id": f"msg-{len(conv['messages'])}"})
    if name == "memory_add":
        mid = f"mem-{len(STATE['memories']) + 1}"
        STATE["memories"].append({"id": mid, "text": args["text"],
                                  "agent_id": args.get("agent_id")})
        return _text({"memory_id": mid})
    if name == "memory_get_all":
        if args.get("promoted"):
            rows = [{"id": m["id"], "text": m["text"]} for m in STATE["promoted"]]
        else:
            rows = [{"id": m["id"], "text": m["text"]} for m in STATE["memories"]]
        return _text({"memories": rows, "total_pages": 1})
    if name == "memory_promote":
        ids = set(args["memory_ids"])
        moved = [m for m in STATE["memories"] if m["id"] in ids]
        STATE["memories"] = [m for m in STATE["memories"] if m["id"] not in ids]
        STATE["promoted"].extend(moved)
        return _text({"promoted": [m["id"] for m in moved]})
    if name == "context_search":
        q = args["query"].lower()
        hits = [{"text": m["text"], "score": 0.9} for m in STATE["promoted"]
                if any(w in m["text"].lower() for w in q.split()[:3])]
        return _text({"memory": [], "knowledge_base": hits, "conversation": [],
                      "match_quality": "high" if hits else "none"})
    if name == "knowledgebase_search":
        return _text({"results": []})
    if name == "track_token_usage":
        STATE["usage"].append(args)
        return _text({"recorded": True})
    return {"isError": True, "content": [{"type": "text", "text": f"unknown tool {name}"}]}


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *a):  # quiet
        pass

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        payload = json.loads(self.rfile.read(length) or b"{}")
        if self.headers.get("Authorization") != "Bearer test-key":
            self.send_response(401); self.end_headers(); return
        if "User-Agent" not in self.headers:
            self.send_response(400); self.end_headers(); return
        method = payload.get("method", "")
        if method == "notifications/initialized":
            self.send_response(202); self.end_headers(); return
        if method == "initialize":
            result = {"protocolVersion": "2025-03-26", "capabilities": {},
                      "serverInfo": {"name": "mock-meko", "version": "0"}}
        elif method == "tools/call":
            result = handle_tool(payload["params"]["name"],
                                 payload["params"].get("arguments", {}))
        else:
            result = {}
        body = json.dumps({"jsonrpc": "2.0", "id": payload.get("id"),
                           "result": result}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Mcp-Session-Id", "mock-session")
        self.end_headers()
        self.wfile.write(body)


def serve(port: int = 0) -> HTTPServer:
    server = HTTPServer(("127.0.0.1", port), Handler)
    return server

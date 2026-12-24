"""The second client — an independent MCP implementation (Tranche 4).

Tranche 3's judge's-eye audit named the entry's weakest technical
point plainly: Agents A and B were two objects of this project's own
Python client, so the "different agents share one memory" claim was
proven across sessions of one implementation, not across
implementations. Theme #1's heart is different harnesses — Claude
Code, Cursor, Codex — sharing one memory through the protocol.

This module is the cure's instrument: a Meko client built on the
**official MCP Python SDK** (``mcp`` package, streamable HTTP
transport) — a different codebase from ``meko_client.py``'s
hand-rolled urllib adapter, sharing no code with it. It never imports
the entry's adapter; the only thing the two clients have in common
is the endpoint, the protocol, and the credential source (the
registered ``custom.meko`` connection's surrogate, or MEKO_API_KEY —
auth is not the client).

Runtime: the SDK is not in the system Python on the bench; run with
a venv that carries it, e.g.
  ~/workspace/.venvs/mcp-sdk/bin/python src/second_client_follow.py
The module raises a plain ImportError with that instruction if the
SDK is missing, rather than failing obscurely.
"""

from __future__ import annotations

import asyncio
import json
import os

MCP_URL = "https://mcp.mekodata.ai/mcp"
USER_AGENT = "whole-record-second-client/0.1 (ContextCon entry; official MCP SDK)"

try:
    import httpx2
    from mcp import ClientSession
    from mcp.client.streamable_http import streamable_http_client
except ImportError as e:  # pragma: no cover - environment guard
    raise ImportError(
        "the official MCP SDK is required for the second client: "
        "python3 -m venv ~/workspace/.venvs/mcp-sdk && "
        "~/workspace/.venvs/mcp-sdk/bin/pip install mcp, then run "
        "this module with that venv's python"
    ) from e


def _credential() -> str:
    """Resolve the bearer the same way any Muse-side caller must:
    MEKO_API_KEY if exported, else the registered connection's
    surrogate (an ``hsurr:`` placeholder Muse swaps at egress).
    The real key is never written to disk or logged."""
    key = os.environ.get("MEKO_API_KEY", "").strip()
    if key:
        return key
    import sys
    sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
    from dynamic_credentials import dynamic_credential_entry
    return str(dynamic_credential_entry("custom.meko")["surrogate"]).strip()


class SecondClientError(Exception):
    """A call through the second client failed; the text is the
    server's own, carried whole."""


class SecondClient:
    """One session against Meko's shared MCP endpoint, spoken
    entirely through the official SDK. Use as an async context
    manager; the sync ``run`` helper covers one-shot scripts."""

    def __init__(self, mcp_url: str = MCP_URL):
        self._url = mcp_url
        self._session: ClientSession | None = None
        self._stack = None

    async def __aenter__(self) -> "SecondClient":
        from contextlib import AsyncExitStack
        self._stack = AsyncExitStack()
        http = httpx2.AsyncClient(headers={
            "Authorization": f"Bearer {_credential()}",
            "User-Agent": USER_AGENT,
        }, timeout=60.0)
        streams = await self._stack.enter_async_context(
            streamable_http_client(self._url, http_client=http))
        read, write = streams[0], streams[1]
        self._session = await self._stack.enter_async_context(
            ClientSession(read, write))
        await self._session.initialize()
        return self

    async def __aexit__(self, *exc) -> None:
        if self._stack is not None:
            await self._stack.aclose()
        self._session = None

    async def call_tool(self, name: str, arguments: dict) -> dict:
        """Call one MCP tool and return its structured content (or its
        text content parsed as JSON) — the same return convention the
        entry's adapter uses, arrived at independently."""
        if self._session is None:
            raise SecondClientError("second client used outside its session")
        result = await self._session.call_tool(name, arguments)
        if getattr(result, "isError", False):
            raise SecondClientError(
                f"tool {name} failed: {_result_text(result)[:500]}")
        structured = getattr(result, "structuredContent", None)
        if isinstance(structured, dict):
            return structured
        text = _result_text(result)
        try:
            parsed = json.loads(text)
        except (json.JSONDecodeError, TypeError):
            return {"text": text}
        if isinstance(parsed, dict):
            if "error" in parsed:
                raise SecondClientError(f"tool {name} failed: {text[:500]}")
            return parsed
        if isinstance(parsed, list):
            return {"results": parsed}
        return {"text": text}

    # -- the verbs the Tranche 4 follow uses ---------------------------

    async def conversation_create(self, *, datapack_id: str, agent_id: str,
                                  session_id: str, title: str) -> dict:
        args: dict = {"agent_id": agent_id, "session_id": session_id,
                      "title": title}
        if datapack_id:
            args["datapack_id"] = datapack_id
        return await self.call_tool("conversation_create", args)

    async def conversation_add_message(self, *, datapack_id: str,
                                       conversation_id: str, agent_id: str,
                                       user_text: str, agent_text: str,
                                       seed: str) -> dict:
        return await self.call_tool("conversation_add_message", {
            "datapack_id": datapack_id, "conversation_id": conversation_id,
            "agent_id": agent_id, "input": user_text, "output": agent_text,
            "seed": seed,
        })

    async def context_search(self, *, datapack_id: str, agent_id: str,
                             query: str, limit: int = 10,
                             conversation_id: str | None = None) -> dict:
        args: dict = {"datapack_id": datapack_id, "agent_id": agent_id,
                      "query": query, "limit": limit}
        if conversation_id:
            args["conversation_id"] = conversation_id
        return await self.call_tool("context_search", args)

    async def datapack_list(self, *, conversation_id: str) -> dict:
        return await self.call_tool(
            "datapack_list", {"conversation_id": conversation_id})


def _result_text(result) -> str:
    parts = []
    for block in getattr(result, "content", None) or []:
        text = getattr(block, "text", None)
        if isinstance(text, str):
            parts.append(text)
    return "\n".join(parts)


def run(coro):
    """Run one async beat to completion from a sync script."""
    return asyncio.run(coro)

"""Thin Meko adapter — the ONLY module in this project that talks to Meko.

Design rule (entry design v2, section 3 + V6): Meko is young and its API
moves, so every Meko call in the project goes through this one module.
If a tool shape changes, the fix lands here and nowhere else.

Transport: Meko Cloud's shared MCP endpoint over streamable HTTP
(JSON-RPC 2.0), plus the REST datapack API for provisioning reads.
Auth: the API key (prefix ``mko_tkn_``) is resolved in this order —
an explicit constructor argument, the MEKO_API_KEY environment
variable, or, inside Muse, the registered ``custom.meko``
connection's credential surrogate (see ``_connector_surrogate``).
The real key is never written to disk, never logged, and never
appears in this repo. A User-Agent header is mandatory — Meko's
edge rejects requests without one.

Tool shapes follow Meko's live MCP tool list (read from the server
itself, Dec 21, 2026): most tools require a ``conversation_id`` for
trace nesting, ``metadata`` travels as a JSON string, and the
knowledge-base upload is a presigned multipart POST. No tool-level
``scope`` argument is ever sent (retired in Meko v2.1.0).
"""

from __future__ import annotations

import json
import os
import urllib.request
import urllib.error

MCP_URL = "https://mcp.mekodata.ai/mcp"
REST_BASE = "https://api.mekodata.ai/api/v1"
USER_AGENT = "whole-record/0.2 (ContextCon entry; MCP client)"
PROTOCOL_VERSION = "2025-03-26"


class MekoError(Exception):
    """A Meko call failed. The error text is Meko's own, carried whole."""


class MekoLimitReached(MekoError):
    """Free-tier lifetime meter exhausted. ``metric`` names the meter
    (Meko returns it as ``metric_name`` in a free_tier_limit_reached
    error). On the Free plan these counters never reset."""

    def __init__(self, metric: str, raw: dict):
        super().__init__(f"free tier limit reached: {metric}")
        self.metric = metric
        self.raw = raw


def _api_key() -> str:
    key = os.environ.get("MEKO_API_KEY", "").strip()
    if not key:
        raise MekoError(
            "MEKO_API_KEY is not set. Create a key in the Meko portal "
            "(Settings > API Keys) and export it; never commit it."
        )
    return key


def _connector_surrogate() -> str | None:
    """Inside Muse, fetch the ``custom.meko`` connection's credential
    surrogate (an ``hsurr:`` placeholder, not the key). Muse swaps
    the real key in at egress, only on requests to the registered
    hosts. Returns None outside Muse or when unconnected."""
    try:
        import sys
        sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
        from dynamic_credentials import dynamic_credential_entry
        entry = dynamic_credential_entry("custom.meko")
        return str(entry["surrogate"]).strip()
    except Exception:
        return None


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        raise MekoError("MCP endpoint redirected; refusing to follow "
                        "with a credential attached")


class MekoClient:
    """One session against the shared MCP endpoint. Every tool call
    names its datapack explicitly — there is no per-datapack URL."""

    def __init__(self, api_key: str | None = None, mcp_url: str = MCP_URL):
        self._via_surrogate = False
        if api_key is not None:
            self._key = api_key
        elif os.environ.get("MEKO_API_KEY", "").strip():
            self._key = _api_key()
        else:
            surrogate = _connector_surrogate()
            if surrogate:
                self._key = surrogate
                self._via_surrogate = True
            else:
                self._key = _api_key()  # raises with the export instructions
        self._url = mcp_url
        self._session_id: str | None = None
        self._next_id = 1
        self._initialized = False

    # -- transport -----------------------------------------------------

    def _post(self, payload: dict, expect_reply: bool = True) -> dict | None:
        body = json.dumps(payload).encode("utf-8")
        req = urllib.request.Request(
            self._url,
            data=body,
            method="POST",
            headers={
                "Authorization": f"Bearer {self._key}",
                "User-Agent": USER_AGENT,
                "Content-Type": "application/json",
                "Accept": "application/json, text/event-stream",
                **({"Mcp-Session-Id": self._session_id} if self._session_id else {}),
            },
        )
        opener = (urllib.request.build_opener(_NoRedirect())
                  if self._via_surrogate else urllib.request.build_opener())
        try:
            with opener.open(req) as resp:
                session = resp.headers.get("Mcp-Session-Id")
                if session:
                    self._session_id = session
                raw = resp.read().decode("utf-8")
        except urllib.error.HTTPError as e:
            detail = e.read().decode("utf-8", "replace")[:500]
            raise MekoError(f"MCP HTTP {e.code}: {detail}") from e
        if not expect_reply or not raw.strip():
            return None
        return self._parse_body(raw)

    @staticmethod
    def _parse_body(raw: str) -> dict:
        """The endpoint may answer plain JSON or an SSE stream; take the
        last data: frame that carries a JSON-RPC message."""
        if raw.lstrip().startswith("{"):
            return json.loads(raw)
        message = None
        for line in raw.splitlines():
            if line.startswith("data:"):
                try:
                    message = json.loads(line[5:].strip())
                except json.JSONDecodeError:
                    continue
        if message is None:
            raise MekoError(f"unparseable MCP response: {raw[:200]!r}")
        return message

    def _rpc(self, method: str, params: dict | None = None) -> dict:
        call_id = self._next_id
        self._next_id += 1
        reply = self._post(
            {"jsonrpc": "2.0", "id": call_id, "method": method, "params": params or {}}
        )
        if reply is None:
            raise MekoError(f"no reply to {method}")
        if "error" in reply:
            err = reply["error"]
            raise MekoError(f"{method}: {err.get('message', err)}")
        return reply.get("result", {})

    def _notify(self, method: str, params: dict | None = None) -> None:
        self._post(
            {"jsonrpc": "2.0", "method": method, "params": params or {}},
            expect_reply=False,
        )

    def initialize(self) -> dict:
        if self._initialized:
            return {}
        result = self._rpc(
            "initialize",
            {
                "protocolVersion": PROTOCOL_VERSION,
                "capabilities": {},
                "clientInfo": {"name": "whole-record", "version": "0.2"},
            },
        )
        self._notify("notifications/initialized")
        self._initialized = True
        return result

    # -- tool calls ------------------------------------------------------

    def call_tool(self, name: str, arguments: dict) -> dict:
        """Call one MCP tool and return its structured content (or its
        text content parsed as JSON when that is all it returns)."""
        self.initialize()
        result = self._rpc("tools/call", {"name": name, "arguments": arguments})
        if result.get("isError"):
            text = _content_text(result)
            if "free_tier_limit_reached" in text:
                raise MekoLimitReached(_metric_from(text), {"tool": name, "text": text})
            raise MekoError(f"tool {name} failed: {text[:500]}")
        structured = result.get("structuredContent")
        if isinstance(structured, dict):
            return structured
        text = _content_text(result)
        try:
            parsed = json.loads(text)
        except (json.JSONDecodeError, TypeError):
            return {"text": text}
        if isinstance(parsed, dict):
            # Some tools answer with an error payload in a 200 result.
            if "error" in parsed:
                raise MekoError(f"tool {name} failed: {text[:500]}")
            return parsed
        if isinstance(parsed, list):
            return {"results": parsed}
        return {"text": text}

    # -- the verbs the entry uses, one per Meko tool ---------------------

    def datapack_list(self, *, conversation_id: str | None = None) -> dict:
        # This deployment requires a conversation_id even for the
        # listing (it answers conversation_id_required without one).
        args: dict = {}
        if conversation_id:
            args["conversation_id"] = conversation_id
        return self.call_tool("datapack_list", args)

    def conversation_create(self, *, datapack_id: str, agent_id: str,
                            session_id: str, title: str) -> dict:
        args: dict = {"agent_id": agent_id,
                      "session_id": session_id, "title": title}
        if datapack_id:
            args["datapack_id"] = datapack_id
        return self.call_tool("conversation_create", args)

    def conversation_add_message(self, *, datapack_id: str, conversation_id: str,
                                 agent_id: str, user_text: str, agent_text: str,
                                 seed: str) -> dict:
        return self.call_tool("conversation_add_message", {
            "datapack_id": datapack_id, "conversation_id": conversation_id,
            "agent_id": agent_id, "input": user_text, "output": agent_text,
            "seed": seed,
        })

    def memory_add(self, *, datapack_id: str, agent_id: str, text: str,
                   conversation_id: str | None = None,
                   metadata: dict | None = None) -> dict:
        args: dict = {"datapack_id": datapack_id, "agent_id": agent_id, "text": text}
        if conversation_id:
            args["conversation_id"] = conversation_id
        if metadata:
            # The live schema takes metadata as a JSON string.
            args["metadata"] = json.dumps(metadata)
        return self.call_tool("memory_add", args)

    def memory_get_all(self, *, datapack_id: str, agent_id: str,
                       promoted: bool | None = None, page: int = 1,
                       page_size: int = 100,
                       conversation_id: str | None = None) -> dict:
        args: dict = {"datapack_id": datapack_id, "agent_id": agent_id,
                      "page": page, "page_size": page_size}
        if promoted is not None:
            args["promoted"] = promoted
        if conversation_id:
            args["conversation_id"] = conversation_id
        return self.call_tool("memory_get_all", args)

    def memory_promote(self, *, datapack_id: str, agent_id: str,
                       memory_ids: list[str],
                       conversation_id: str | None = None) -> dict:
        """The keeper's gate. One-way: promotion moves memories into the
        datapack's shared knowledge layer and removes them from the
        writer's private store. Only owners/maintainers may promote —
        callers must have the keeper's explicit go before calling this."""
        args: dict = {"datapack_id": datapack_id, "agent_id": agent_id,
                      "memory_ids": memory_ids}
        if conversation_id:
            args["conversation_id"] = conversation_id
        return self.call_tool("memory_promote", args)

    def context_search(self, *, datapack_id: str, agent_id: str, query: str,
                       limit: int = 10,
                       conversation_id: str | None = None,
                       force_source: str | None = None) -> dict:
        """Search memory, knowledge base and past conversations in
        parallel. ``force_source`` (Tranche 3) narrows the call to one
        source — "memory", "knowledge_base" or "conversation" — per
        Meko's documented schema; the default searches all three."""
        args: dict = {"datapack_id": datapack_id, "agent_id": agent_id,
                      "query": query, "limit": limit}
        if conversation_id:
            args["conversation_id"] = conversation_id
        if force_source:
            args["force_source"] = force_source
        return self.call_tool("context_search", args)

    def memory_search(self, *, datapack_id: str, agent_id: str, query: str,
                      limit: int = 10,
                      conversation_id: str | None = None) -> dict:
        args: dict = {"datapack_id": datapack_id, "agent_id": agent_id,
                      "query": query, "limit": limit}
        if conversation_id:
            args["conversation_id"] = conversation_id
        return self.call_tool("memory_search", args)

    # -- self-learning (Tranche 3): how well searches matched --------

    def selflearning_status(self, *, datapack_id: str,
                            last: str = "14d",
                            conversation_id: str | None = None) -> dict:
        args: dict = {"datapack_id": datapack_id, "last": last}
        if conversation_id:
            args["conversation_id"] = conversation_id
        return self.call_tool("selflearning_status", args)

    def selflearning_shortfalls(self, *, datapack_id: str, todo_id: str,
                                page: int = 1, last: str = "14d",
                                conversation_id: str | None = None) -> dict:
        args: dict = {"datapack_id": datapack_id, "todo_id": todo_id,
                      "page": page, "last": last}
        if conversation_id:
            args["conversation_id"] = conversation_id
        return self.call_tool("selflearning_shortfalls", args)

    def selflearning_query_log(self, *, datapack_id: str, band: str = "all",
                               page: int = 1, last: str = "14d",
                               conversation_id: str | None = None) -> dict:
        args: dict = {"datapack_id": datapack_id, "band": band,
                      "page": page, "last": last}
        if conversation_id:
            args["conversation_id"] = conversation_id
        return self.call_tool("selflearning_query_log", args)

    def selflearning_verify(self, *, datapack_id: str,
                            log_id: str | None = None,
                            test_prompt_id: str | None = None,
                            conversation_id: str | None = None) -> dict:
        """Replay one weak search and report the match before/after.
        Needs a write-capable key. Run only after a memory or document
        has changed in response to the shortfall."""
        args: dict = {"datapack_id": datapack_id}
        if log_id:
            args["log_id"] = log_id
        if test_prompt_id:
            args["test_prompt_id"] = test_prompt_id
        if conversation_id:
            args["conversation_id"] = conversation_id
        return self.call_tool("selflearning_verify", args)

    def knowledgebase_search(self, *, datapack_id: str, agent_id: str,
                             query: str, limit: int = 10,
                             conversation_id: str | None = None) -> dict:
        args: dict = {"datapack_id": datapack_id, "agent_id": agent_id,
                      "query": query, "limit": limit}
        if conversation_id:
            args["conversation_id"] = conversation_id
        return self.call_tool("knowledgebase_search", args)

    def knowledgebase_upload_document(self, *, datapack_id: str, agent_id: str,
                                      filename: str, content: bytes,
                                      conversation_id: str | None = None) -> dict:
        """Two-step upload: ask Meko for a presigned S3 URL (sending
        the file's size, SHA-256 and first 3,072 bytes), then POST
        the file as multipart/form-data — every returned field in
        order, the file last. No Meko credential rides the S3 POST;
        the presigned fields carry Meko's own authorization."""
        import base64
        import hashlib
        import uuid

        head = base64.b64encode(content[:3072]).decode("ascii")
        args: dict = {
            "datapack_id": datapack_id, "agent_id": agent_id,
            "filename": filename, "content_head_base64": head,
            "size": len(content),
            "content_hash": hashlib.sha256(content).hexdigest(),
        }
        if conversation_id:
            args["conversation_id"] = conversation_id
        reply = self.call_tool("knowledgebase_upload_document", args)
        if reply.get("already_uploaded"):
            # Live shape (Tranche 4): the same filename with the same
            # content hash already stands in the knowledge base; the
            # reply carries no URL because there is nothing to POST.
            # The document is uploaded — that is the success this
            # verb promises.
            return reply
        url = reply.get("upload_url") or reply.get("presigned_url") or reply.get("url")
        if not url:
            raise MekoError(f"upload reply carried no URL: {str(reply)[:300]}")
        fields = reply.get("fields") or {}
        boundary = f"----whole-record-{uuid.uuid4().hex}"
        chunks = []
        for name, value in fields.items():
            chunks.append(f"--{boundary}\r\nContent-Disposition: form-data; "
                          f"name=\"{name}\"\r\n\r\n{value}\r\n".encode("utf-8"))
        chunks.append(f"--{boundary}\r\nContent-Disposition: form-data; "
                      f"name=\"file\"; filename=\"{filename}\"\r\n"
                      f"Content-Type: application/octet-stream\r\n\r\n".encode("utf-8"))
        chunks.append(content)
        chunks.append(f"\r\n--{boundary}--\r\n".encode("utf-8"))
        body = b"".join(chunks)
        req = urllib.request.Request(
            url, data=body, method="POST",
            headers={"User-Agent": USER_AGENT,
                     "Content-Type": f"multipart/form-data; boundary={boundary}"})
        try:
            with urllib.request.urlopen(req) as resp:
                resp.read()
        except urllib.error.HTTPError as e:
            raise MekoError(f"knowledge upload POST failed: HTTP {e.code}") from e
        return reply

    def track_token_usage(self, *, datapack_id: str, conversation_id: str,
                          name: str, total_tokens: int, model: str = "entry-harness",
                          input_tokens: int = 0, output_tokens: int = 0) -> dict:
        return self.call_tool("track_token_usage", {
            "datapack_id": datapack_id, "conversation_id": conversation_id,
            "name": name, "total_tokens": total_tokens, "model": model,
            "input_tokens": input_tokens, "output_tokens": output_tokens,
        })


def _content_text(result: dict) -> str:
    parts = []
    for block in result.get("content", []) or []:
        if isinstance(block, dict) and block.get("type") == "text":
            parts.append(block.get("text", ""))
    return "\n".join(parts)


def _metric_from(text: str) -> str:
    try:
        parsed = json.loads(text)
        if isinstance(parsed, dict):
            return str(parsed.get("metric_name", "unknown"))
    except json.JSONDecodeError:
        pass
    return "unknown"

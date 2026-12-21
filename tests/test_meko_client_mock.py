"""Offline tests for the Meko adapter, against the mock endpoint.

Run: python3 -m pytest tests/test_meko_client_mock.py
(or plain: python3 tests/test_meko_client_mock.py)
"""

from __future__ import annotations

import os
import sys
import threading

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
sys.path.insert(0, os.path.dirname(__file__))

import mock_meko  # noqa: E402
from meko_client import MekoClient  # noqa: E402


def _client() -> MekoClient:
    server = mock_meko.serve()
    port = server.server_address[1]
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return MekoClient(api_key="test-key", mcp_url=f"http://127.0.0.1:{port}/mcp")


def test_handshake_and_datapack_list():
    client = _client()
    reply = client.datapack_list()
    assert reply["datapacks"][0]["id"] == "dp-mock"


def test_teach_gate_follow_against_mock():
    client = _client()
    dp = "dp-mock"
    conv = client.conversation_create(datapack_id=dp, agent_id="agent-a",
                                      session_id="s1", title="teach")
    added = client.memory_add(
        datapack_id=dp, agent_id="agent-a",
        text="Pell's home screen always shows the day first; never open on a menu.",
        conversation_id=conv["conversation_id"])
    # Before the gate: nothing in the shared (promoted) layer.
    shared = client.memory_get_all(datapack_id=dp, agent_id="agent-b", promoted=True)
    assert shared["memories"] == []
    # The keeper's gate.
    client.memory_promote(datapack_id=dp, agent_id="agent-a",
                          memory_ids=[added["memory_id"]])
    # After: a cold agent finds it in the shared layer.
    found = client.context_search(datapack_id=dp, agent_id="agent-b",
                                  query="home screen day first")
    assert found["knowledge_base"], "promoted decision not found by cold search"
    # And it has left the writer's private store (promotion is one-way).
    private = client.memory_get_all(datapack_id=dp, agent_id="agent-a")
    assert all(m["id"] != added["memory_id"] for m in private["memories"])


if __name__ == "__main__":
    test_handshake_and_datapack_list()
    test_teach_gate_follow_against_mock()
    print("mock adapter tests: 2 passed")

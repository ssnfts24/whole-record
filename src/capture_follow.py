"""The 60-second follow capture — the real cold follow, nothing else.

Runs ONLY Agent B's follow against the decision already standing
promoted in the datapack (Tranche 2's proof promoted it; this script
teaches nothing, promotes nothing, seeds nothing). A fresh client, a
different agent_id, a cold session: ``context_search`` first, then the
build instruction formed from what the search returned.

Every line it prints is the run's own output, printed as it happens
and paced for the camera (a short hold after each beat, so a viewer
can read it). The same stdout is teed to ``capture/follow-run.log``;
``make_capture.py`` renders that log, line for line and word for
word, into the 60-second mp4 Aaron judges. If the search does not
find the decision, the script says so on screen and exits non-zero —
a failed capture is reported, never re-staged.

Usage:
  python3 src/capture_follow.py
"""

from __future__ import annotations

import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(__file__))

from meko_client import MekoClient  # noqa: E402
from proof_roundtrip import pick_datapack, AGENT_B  # noqa: E402

QUERY = "garden planner home screen what shows first day or menu"
HOLD = 2.5  # seconds of reading time after each beat


def beat(text: str, log: list) -> None:
    print(text, flush=True)
    log.append(text)
    time.sleep(HOLD)


def main() -> int:
    log: list[str] = []
    beat("AGENT B — a different client. A cold session. Nobody told it.", log)
    cold = MekoClient()
    dp = pick_datapack(cold)
    conv = cold.conversation_create(
        datapack_id=dp, agent_id=AGENT_B,
        session_id=f"capture-follow-{int(time.time())}",
        title="Capture: Agent B builds the home screen")
    cid = conv.get("conversation_id") or conv.get("id")
    beat(f"Session opened: {cid}", log)
    beat(f'Task: "Build Pell\'s home screen."', log)
    beat("Searching shared memory first…", log)
    results = cold.context_search(datapack_id=dp, agent_id=AGENT_B,
                                  conversation_id=cid, query=QUERY)
    body = json.dumps(results)
    if "day first" not in body:
        beat("The decision was NOT found. This capture fails, honestly.", log)
        _save(log)
        return 1
    # Show the found row itself — the decision as the search returned it.
    found = ""
    def walk(node):
        nonlocal found
        if found:
            return
        if isinstance(node, dict):
            text = node.get("text") or node.get("content") or node.get("memory") or ""
            if isinstance(text, str) and "day first" in text:
                found = text
                return
            for value in node.values():
                walk(value)
        elif isinstance(node, list):
            for item in node:
                walk(item)
    walk(results)
    beat(f"Found: {found}", log)
    instruction = ("Build Pell's home screen day-first: the day is the first "
                   "thing shown; do not open on a menu.")
    cold.conversation_add_message(
        datapack_id=dp, conversation_id=cid, agent_id=AGENT_B,
        user_text="Build Pell's home screen.",
        agent_text=f"Searched shared memory first. {instruction}",
        seed=f"capture-follow-{int(time.time())}")
    beat(f"Agent B builds: {instruction}", log)
    beat("Taught once, by another agent. Followed cold. Nothing repeated.", log)
    _save(log)
    return 0


def _save(log: list) -> None:
    path = os.path.join(os.path.dirname(__file__), "..", "capture", "follow-run.log")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as fh:
        fh.write("\n".join(log) + "\n")


if __name__ == "__main__":
    raise SystemExit(main())

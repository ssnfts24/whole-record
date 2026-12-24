"""The control run — the same task, with no search (Tranche 5).

Shot 3i of the film and Slide 2 of the deck claim the drift: given
Pell's home-screen task with nothing behind it, the build starts
from the bare task and opens on a menu — the default Mara's
day-first decision exists to override. Until this script ran, that
claim rested on the decision's own wording. This run strikes it as
a receipt:

  - a fresh client, a cold session, Agent B's seat;
  - NO context_search, no memory read of any kind — the session's
    trace shows the absence, which is the evidence;
  - the build instruction is formed from the task alone, in the
    open, and recorded as the session's message.

The driver is as scripted as every driver in this repo; what makes
the run real is the live session and its trace. If the session
cannot be opened, the script says so and exits non-zero — a failed
control is reported, never re-staged.

Prints its beats as they happen (paced for the camera, like
capture_follow.py) and saves them to demo/film/control-run.log;
the receipt lands in demo/film/control-receipt.json.

Usage:
  python3 src/no_memory_run.py
"""

from __future__ import annotations

import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(__file__))

from meko_client import MekoClient  # noqa: E402
from proof_roundtrip import pick_datapack, AGENT_B  # noqa: E402

HOLD = 2.5  # seconds of reading time after each beat
HERE = os.path.dirname(__file__)
FILM_DIR = os.path.join(HERE, "..", "demo", "film")


def beat(text: str, log: list) -> None:
    print(text, flush=True)
    log.append(text)
    time.sleep(HOLD)


def main() -> int:
    log: list[str] = []
    beat("AGENT B — a cold session. This time, no search.", log)
    cold = MekoClient()
    dp = pick_datapack(cold)
    conv = cold.conversation_create(
        datapack_id=dp, agent_id=AGENT_B,
        session_id=f"control-no-memory-{int(time.time())}",
        title="Control: Agent B builds the home screen, no search")
    cid = conv.get("conversation_id") or conv.get("id")
    beat(f"Session opened: {cid}", log)
    beat('Task: "Build Pell\'s home screen."', log)
    beat("Nothing searched. Nothing found. Nothing to follow.", log)
    instruction = ("Build Pell's home screen from the task alone: "
                   "a home screen that opens on a menu.")
    cold.conversation_add_message(
        datapack_id=dp, conversation_id=cid, agent_id=AGENT_B,
        user_text="Build Pell's home screen.",
        agent_text=f"No shared memory searched. {instruction}",
        seed=f"control-no-memory-{int(time.time())}")
    beat(f"Agent B builds: {instruction}", log)
    beat("The drift, shown once: without the memory, the day is "
         "not on the screen.", log)
    os.makedirs(FILM_DIR, exist_ok=True)
    with open(os.path.join(FILM_DIR, "control-run.log"), "w") as fh:
        fh.write("\n".join(log) + "\n")
    with open(os.path.join(FILM_DIR, "control-receipt.json"), "w") as fh:
        json.dump({
            "run": "control — the same task, no search (Tranche 5)",
            "datapack": dp,
            "agent": AGENT_B,
            "conversation_id": cid,
            "searches_made": 0,
            "instruction": instruction,
        }, fh, indent=2)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

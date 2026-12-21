"""The spine, laid into Meko's primitives — shelf-and-junction shape.

The datapack borrows the house map's organization at miniature size
(entry design v2, section V4): the Whole Record's sections and the
library ground are laid out as NAMED SHELVES, and any decision that
bears on two shelves carries a JUNCTION entry — a small memory present
under both shelves' terms, so a search arriving from either side finds
the crossing.

Mapping (design section 2/3):
- record sections  -> memories, tagged with their shelf in metadata
- section texts    -> knowledge-base documents (one per shelf)
- the record whole -> an artifact, carried in shorthand (src/shorthand.py)
- every session    -> a saved conversation
- promotions       -> Meko's governed promotion (memory_promote),
                      recorded in the datapack's traces by Meko itself

Shelf names for the demo datapack:
  shelf:identity shelf:goods shelf:decisions shelf:cards
  shelf:honours  shelf:voice shelf:traces       (the record's sections)
  shelf:project  shelf:garden                   (the demo's two working
                                                 shelves; the day-first
                                                 decision junctions them)
  shelf:farming  shelf:natural-world            (library ground, shelves
                                                 22 and 17 at home)
"""

from __future__ import annotations

import whole_record as wr
import seed_ground

SECTION_SHELVES = {name: f"shelf:{name}" for name in wr.SECTIONS}
LIBRARY_SHELVES = {22: "shelf:farming", 17: "shelf:natural-world"}


def record_memories(rec: dict) -> list[dict]:
    """One Meko memory per record entry, shelf-tagged. Status rides in
    metadata: candidates stay private; only the keeper's promotion
    (memory_promote, in the proof driver) moves one into the shared
    layer — this module never promotes anything itself."""
    out = []
    for section in wr.SECTIONS:
        for entry in rec["sections"][section]:
            out.append({
                "text": entry["text"],
                "agent_id": "agent-a",
                "metadata": {
                    "shelf": SECTION_SHELVES[section],
                    "section": section,
                    "entry_id": entry["id"],
                    "origin": entry["origin"],
                    "status": entry["status"],
                },
            })
    return out


def junction_entry(decision_text: str, shelves: tuple[str, str],
                   origin: str = "agent-a") -> dict:
    """A junction entry: one memory whose metadata names both shelves
    it joins. Agent B's follow beat lands through this: Mara's
    day-first decision lives on the project shelf and the garden shelf
    at once, and the cold agent finds it from the garden side."""
    if len(shelves) != 2 or shelves[0] == shelves[1]:
        raise ValueError("a junction joins exactly two different shelves")
    return {
        "text": decision_text,
        "agent_id": origin,
        "metadata": {
            "shelf": shelves[0],
            "junction_with": shelves[1],
            "section": "decisions",
            "origin": origin,
            "status": "candidate",
        },
    }


def library_documents() -> list[dict]:
    """One knowledge-base document per crossed library item: title,
    body, and the item's own source line, so the ground is checkable
    from inside the datapack too."""
    docs = []
    for item in seed_ground.LIBRARY_ITEMS:
        docs.append({
            "filename": f"{item['id']}.md",
            "shelf": LIBRARY_SHELVES[item["shelf"]],
            "content": (
                f"# {item['title']}\n\n{item['body']}\n\n"
                f"Source: {item['source']}\n"
                f"(Library shelf {item['shelf']}, item {item['id']}.)\n"
            ).encode("utf-8"),
        })
    return docs


def shelf_document(rec: dict) -> bytes:
    """The record's standing text as one knowledge document: the
    recital, section by section. This is also the payload the union
    merge and the round-trip recital carry in shorthand."""
    lines = [f"# Pell's Whole Record — keeper {rec['keeper']}"]
    lines += wr.recite(rec)
    return ("\n".join(lines) + "\n").encode("utf-8")

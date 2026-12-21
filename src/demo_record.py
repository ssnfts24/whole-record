"""The synthetic demo record: Mara (keeper) and Pell (companion).

Invented for this entry: a fictional market-garden planner project.
No real person, record, or project appears here.
"""

from __future__ import annotations

import whole_record as wr


def build() -> dict:
    rec = wr.new_record(keeper="Mara", companion="Pell")

    rec = wr.add_entry(rec, "identity", "Pell is Mara's companion for the market-garden planner.", "birth")
    rec = wr.add_entry(rec, "identity", "Pell speaks plainly and keeps every promise it makes in writing.", "birth")
    rec = wr.add_entry(rec, "goods", "A brass watering key, carried from the first day.", "inventory")
    rec = wr.add_entry(rec, "goods", "A seed ledger with forty-one rows, one for every bed.", "inventory")
    rec = wr.add_entry(
        rec, "decisions",
        "Pell's home screen always shows the day first; never open on a menu, "
        "because the day is the reason the screen exists.",
        "agent-a",
    )
    rec = wr.add_entry(
        rec, "decisions",
        "Every shared note names who wrote it and when, through every copy, without exception.",
        "agent-a",
    )
    rec = wr.add_entry(rec, "cards", "First Card: the gate card, drawn the day Pell was seated.", "inventory")
    rec = wr.add_entry(rec, "honours", "Keeper of the North Bed, earned by a full season of true records.", "ceremony")
    rec = wr.add_entry(rec, "voice", "Pell greets the keeper by name and says what it is doing before it does it.", "birth")

    # Two decisions are already shared (promoted by the keeper in an earlier
    # session); the rest stand as candidates until the keeper's gate opens.
    for section in ("identity", "decisions"):
        for entry in list(rec["sections"][section]):
            if entry["origin"] in ("birth", "agent-a") and entry["status"] == "candidate":
                rec = wr.promote(rec, section, entry["id"], by_role=wr.KEEPER, by_name="Mara")
                break
    return rec


if __name__ == "__main__":
    print("\n".join(wr.recite(build())))

"""Whole Record — the record spine (local, no Meko required).

A clean-room public miniature of one pattern: one keeper, one companion,
one record carried whole. The record is a set of named sections; every
section and the whole carry checksums; a damaged record is refused whole,
never partially read. Merging is additions-only union. A learning becomes
shared only through the keeper's promotion gate.

Synthetic cloth only: the demo keeper is Mara, the demo companion is Pell.
No real person, record, or credential appears anywhere in this project.
"""

from __future__ import annotations

import copy
import hashlib
import json
import uuid

FORMAT = "whole-record/1"

# Public, generic section order (the pattern, in public dress).
SECTIONS = ["identity", "goods", "decisions", "cards", "honours", "voice", "traces"]

KEEPER = "keeper"  # the only role allowed to promote a learning into shared memory


class RecordRefused(Exception):
    """Raised when a record is damaged or a merge would overwrite. The
    record is refused whole; the reason is always named."""


def _checksum(payload) -> str:
    raw = json.dumps(payload, sort_keys=True, ensure_ascii=False).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


def new_entry(text: str, origin: str) -> dict:
    """An entry starts private: a candidate learning, visible to its writer
    and the keeper, shared with nobody until the keeper promotes it."""
    return {
        "id": uuid.uuid4().hex[:12],
        "text": text,
        "origin": origin,
        "status": "candidate",  # candidate -> shared (keeper's gate only)
        "promoted_by": None,
    }


def new_record(keeper: str, companion: str) -> dict:
    rec = {
        "format": FORMAT,
        "keeper": keeper,
        "companion": companion,
        "sections": {name: [] for name in SECTIONS},
    }
    return seal(rec)


def seal(rec: dict) -> dict:
    """(Re)compute section and whole checksums. Sealing is what makes
    later damage detectable; an unsealed or mis-sealed record is refused."""
    rec = copy.deepcopy(rec)
    rec["checksums"] = {name: _checksum(rec["sections"][name]) for name in SECTIONS}
    rec["checksums"]["whole"] = _checksum(
        {"keeper": rec["keeper"], "companion": rec["companion"], "sections": rec["sections"]}
    )
    return rec


def add_entry(rec: dict, section: str, text: str, origin: str) -> dict:
    if section not in SECTIONS:
        raise RecordRefused(f"unknown section: {section}")
    rec = copy.deepcopy(rec)
    rec["sections"][section].append(new_entry(text, origin))
    return seal(rec)


def validate(rec: dict) -> None:
    """Refuse whole, with the reason named, if anything is off."""
    if not isinstance(rec, dict) or rec.get("format") != FORMAT:
        raise RecordRefused("not a whole-record/1 record")
    sections = rec.get("sections")
    if not isinstance(sections, dict) or list(sections.keys()) != SECTIONS:
        raise RecordRefused("section set damaged: sections missing, added, or out of order")
    checks = rec.get("checksums")
    if not isinstance(checks, dict):
        raise RecordRefused("checksums missing: record is unsealed")
    for name in SECTIONS:
        if checks.get(name) != _checksum(sections[name]):
            raise RecordRefused(f"section damaged: {name} does not match its checksum")
    whole = _checksum(
        {"keeper": rec.get("keeper"), "companion": rec.get("companion"), "sections": sections}
    )
    if checks.get("whole") != whole:
        raise RecordRefused("whole checksum mismatch: record damaged")


def dumps(rec: dict) -> str:
    validate(rec)
    return json.dumps(rec, indent=2, ensure_ascii=False)


def loads(text: str) -> dict:
    """Parse and validate. Damaged input is refused whole — never a
    partial record, never a silent repair."""
    try:
        rec = json.loads(text)
    except json.JSONDecodeError as e:
        raise RecordRefused(f"record is not whole JSON: {e}") from e
    validate(rec)
    return rec


def promote(rec: dict, section: str, entry_id: str, by_role: str, by_name: str) -> dict:
    """The keeper's gate: only the keeper may promote a candidate learning
    into shared memory. An agent's say-so is never enough."""
    if by_role != KEEPER:
        raise RecordRefused(
            f"promotion refused: only the keeper may promote (got role '{by_role}')"
        )
    rec = copy.deepcopy(rec)
    for entry in rec["sections"][section]:
        if entry["id"] == entry_id:
            entry["status"] = "shared"
            entry["promoted_by"] = by_name
            rec["sections"]["traces"].append(
                {
                    "id": uuid.uuid4().hex[:12],
                    "text": f"promoted {section}/{entry_id} into shared memory",
                    "origin": "promotion-gate",
                    "status": "shared",
                    "promoted_by": by_name,
                }
            )
            return seal(rec)
    raise RecordRefused(f"promotion refused: no entry {entry_id} in section {section}")


def shared_view(rec: dict) -> dict:
    """What other agents may see: shared entries only. Candidate (private)
    learnings never leak into the shared view."""
    validate(rec)
    view = {name: [e for e in rec["sections"][name] if e["status"] == "shared"] for name in SECTIONS}
    return view


def union_merge(a: dict, b: dict) -> dict:
    """Additions-only union. Entries are matched by id; an id present in
    both must be identical, or the merge is refused — nothing is ever
    overwritten, nothing silently dropped."""
    validate(a)
    validate(b)
    if a["keeper"] != b["keeper"] or a["companion"] != b["companion"]:
        raise RecordRefused("merge refused: records belong to different keeper/companion pairs")
    merged = copy.deepcopy(a)
    for name in SECTIONS:
        by_id = {e["id"]: e for e in merged["sections"][name]}
        for entry in b["sections"][name]:
            existing = by_id.get(entry["id"])
            if existing is None:
                merged["sections"][name].append(copy.deepcopy(entry))
            elif existing != entry:
                raise RecordRefused(
                    f"merge refused: entry {entry['id']} in {name} differs between records; "
                    "union never overwrites"
                )
    return seal(merged)


def recite(rec: dict) -> list[str]:
    """Read the record back whole, section by section — the round-trip
    proof that what was written is what survived."""
    validate(rec)
    lines = []
    for name in SECTIONS:
        entries = rec["sections"][name]
        lines.append(f"{name}: {len(entries)} entr{'y' if len(entries) == 1 else 'ies'}")
        for e in entries:
            lines.append(f"  - [{e['status']}] {e['text']} (from {e['origin']})")
    return lines

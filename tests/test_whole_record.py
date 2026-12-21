"""Battery for the record spine. Each test names the law it proves.

Run:  python3 -m unittest discover -s tests -v   (from the repo root,
with src/ on the path — see run_tests.py)
"""

import copy
import json
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

import demo_record
import shorthand
import whole_record as wr


class TestRoundTrip(unittest.TestCase):
    def test_record_survives_write_read_whole(self):
        rec = demo_record.build()
        again = wr.loads(wr.dumps(rec))
        self.assertEqual(rec, again)
        self.assertEqual(wr.recite(rec), wr.recite(again))


class TestDamagedRefusedWhole(unittest.TestCase):
    def test_cut_mid_write_is_refused(self):
        text = wr.dumps(demo_record.build())
        cut = text[: len(text) // 2]  # a section cut mid-write
        with self.assertRaises(wr.RecordRefused):
            wr.loads(cut)

    def test_tampered_entry_is_refused_with_reason(self):
        rec = demo_record.build()
        bad = copy.deepcopy(rec)
        bad["sections"]["decisions"][0]["text"] = "rewritten in the night"
        with self.assertRaises(wr.RecordRefused) as ctx:
            wr.validate(bad)
        self.assertIn("decisions", str(ctx.exception))

    def test_missing_section_is_refused(self):
        rec = demo_record.build()
        bad = copy.deepcopy(rec)
        del bad["sections"]["honours"]
        with self.assertRaises(wr.RecordRefused):
            wr.validate(bad)


class TestPromotionGate(unittest.TestCase):
    def test_agent_cannot_promote(self):
        rec = demo_record.build()
        candidate = next(
            e for e in rec["sections"]["goods"] if e["status"] == "candidate"
        )
        with self.assertRaises(wr.RecordRefused) as ctx:
            wr.promote(rec, "goods", candidate["id"], by_role="agent", by_name="Agent A")
        self.assertIn("only the keeper", str(ctx.exception))

    def test_keeper_promotes_and_trace_records_it(self):
        rec = demo_record.build()
        candidate = next(
            e for e in rec["sections"]["goods"] if e["status"] == "candidate"
        )
        out = wr.promote(rec, "goods", candidate["id"], by_role=wr.KEEPER, by_name="Mara")
        moved = next(e for e in out["sections"]["goods"] if e["id"] == candidate["id"])
        self.assertEqual(moved["status"], "shared")
        self.assertEqual(moved["promoted_by"], "Mara")
        self.assertTrue(
            any(candidate["id"] in t["text"] for t in out["sections"]["traces"]),
            "the promotion must stand in the traces",
        )

    def test_candidates_never_leak_into_shared_view(self):
        rec = demo_record.build()
        view = wr.shared_view(rec)
        for entries in view.values():
            for e in entries:
                self.assertEqual(e["status"], "shared")


class TestUnionMerge(unittest.TestCase):
    def test_parallel_additions_union_without_loss(self):
        base = demo_record.build()
        a = wr.add_entry(base, "decisions", "Water the north bed before the south, always.", "agent-a")
        b = wr.add_entry(base, "goods", "A second brass key, cut for the potting shed.", "agent-b")
        merged = wr.union_merge(a, b)
        texts = [e["text"] for s in merged["sections"].values() for e in s]
        self.assertIn("Water the north bed before the south, always.", texts)
        self.assertIn("A second brass key, cut for the potting shed.", texts)
        total = sum(len(v) for v in merged["sections"].values())
        self.assertEqual(total, sum(len(v) for v in base["sections"].values()) + 2)

    def test_conflicting_entry_refuses_merge(self):
        base = demo_record.build()
        a = wr.add_entry(base, "goods", "A tin watering can.", "agent-a")
        entry_id = a["sections"]["goods"][-1]["id"]
        b = wr.add_entry(base, "goods", "A tin watering can.", "agent-a")
        b["sections"]["goods"][-1]["id"] = entry_id
        b["sections"]["goods"][-1]["text"] = "A copper watering can."
        b = wr.seal(b)
        with self.assertRaises(wr.RecordRefused) as ctx:
            wr.union_merge(a, b)
        self.assertIn("never overwrites", str(ctx.exception))

    def test_merge_of_strangers_refused(self):
        a = demo_record.build()
        b = wr.new_record(keeper="Someone Else", companion="Not Pell")
        with self.assertRaises(wr.RecordRefused):
            wr.union_merge(a, b)


class TestShorthand(unittest.TestCase):
    def test_shorthand_round_trip_is_byte_exact(self):
        rec = demo_record.build()
        carried = shorthand.encode_record(rec)
        back = shorthand.decode_record(carried)
        self.assertEqual(rec, back)
        self.assertEqual(shorthand.decode(shorthand.encode(wr.dumps(rec))), wr.dumps(rec))

    def test_shorthand_is_smaller(self):
        rec = demo_record.build()
        plain = json.dumps(rec, separators=(",", ":"), ensure_ascii=False)
        carried = shorthand.encode_record(rec)
        self.assertLess(len(carried), len(plain))


if __name__ == "__main__":
    unittest.main()

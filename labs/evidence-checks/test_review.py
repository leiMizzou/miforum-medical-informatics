"""Recheck each evidence boundary as well as the published worked examples."""
import unittest

import review as r


class EvidenceTests(unittest.TestCase):
    def test_another_report_cannot_close_r8(self):
        d = r.fixture("alert-ownership")
        self.assertEqual(r.alerts(d), [("17:03", 1, 0, 0), ("17:04", 2, 0, 0), ("17:05", 2, 1, 0)])
        d["events"].append(["17:02", "R9", "B", "completed"])
        self.assertEqual(r.alerts(d)[-1][-1], 0)

    def test_open_and_accept_are_separate(self):
        d = r.fixture("alert-ownership")
        d["events"][-1][-1] = "opened"
        self.assertEqual(r.alerts(d)[-1], ("17:05", 2, 0, 0))

    def test_addendum_cannot_rewrite_earlier_snapshot(self):
        d = r.fixture("archive-addendum")
        self.assertEqual(r.addendum(d), [(1, 0, r.UNKNOWN), (2, 1, "1/1"), (2, 1, "0/1")])
        d["documents"][-1]["parent"] = "other"
        self.assertEqual(r.addendum(d)[1], (2, 1, "0/1"))

    def test_inventory_does_not_set_a_start_date(self):
        d = r.fixture("award-evidence")
        self.assertEqual(r.procurement(d), [(4, "1/2", "0/2", "0/2"), (5, "1/2", "1/2", "0/2")])
        d["extra"] = ["go_live_date", ["P7-2", "other"]]
        self.assertEqual(r.procurement(d)[1], (5, "1/2", "0/2", "1/2"))

    def test_duplicate_contract_does_not_cover_another_lot(self):
        d = r.fixture("award-evidence")
        d["extra"] = ["contract", ["P7-1"]]
        self.assertEqual(r.procurement(d)[1][1], "1/2")

    def test_cancellation_counts_distinct_children(self):
        d = r.fixture("cancel-in-flight")
        self.assertEqual(r.cancellations(d), [("C7 + C7", 2, "1/3", "T7 + B7"),
                                               ("C7 + T7", 2, "2/3", "B7")])
        d["batches"][1].extend([["S8", "B7", "cancelled"], ["S7", "B7", "sent"]])
        self.assertEqual(r.cancellations(d)[1][2:], ("2/3", "B7"))

    def test_expected_set_is_fixed(self):
        d = r.fixture("export-readability")
        self.assertEqual(r.export(d), [(3, "17/20", "20/20", "85%"), (4, "16/20", "20/20", "80%")])
        d["external_only"].pop()
        self.assertEqual(r.export(d)[1], (3, "16/20", "19/20", "80%"))

    def test_body_must_exist_before_it_is_replaced(self):
        d = r.fixture("export-readability")
        d["replace_body_with_link"] = "D20"
        with self.assertRaises(ValueError):
            r.export(d)

    def test_dictionary_order_is_irrelevant(self):
        d = r.fixture("local-code-collision")
        d["dictionary"].reverse()
        self.assertEqual(r.local_codes(d), [("10/10", 4, 6, 0), ("10/11", 4, 6, 1)])
        d["extra"][0] = "West"
        self.assertEqual(r.local_codes(d)[1], ("11/11", 4, 7, 0))

    def test_ambiguous_code_is_not_last_write_wins(self):
        d = r.fixture("local-code-collision")
        d["dictionary"].append(["East", "007", "B"])
        with self.assertRaises(ValueError):
            r.local_codes(d)

    def test_unknown_source_excluded_from_verified_group(self):
        d = r.fixture("model-review")
        self.assertEqual(r.models(d), [("17/20", "15/17", 2, 0), ("18/21", "15/17", 2, 1)])
        d["extra_unverified_agreements"] = 3
        self.assertEqual(r.models(d)[1], ("20/23", "15/17", 2, 3))

    def test_impossible_source_counts_are_rejected(self):
        d = r.fixture("model-review")
        d["agreements_supported"] = 18
        with self.assertRaises(ValueError):
            r.models(d)

    def test_encounter_pairs_are_stable_when_arrivals_swap(self):
        d = r.fixture("newborn-identifiers")
        self.assertEqual(r.identifiers(d), [("F2", "F1", "0/2"), ("F1", "F2", "2/2")])
        d["returned"].reverse()
        self.assertEqual(r.identifiers(d)[1], ("F1", "F2", "2/2"))

    def test_duplicate_encounter_is_ambiguous(self):
        d = r.fixture("newborn-identifiers")
        d["returned"][0][0] = "E1"
        with self.assertRaises(ValueError):
            r.identifiers(d)

    def test_late_return_does_not_override_the_replacement(self):
        d = r.fixture("order-replacement")
        d["notifications"].reverse()
        self.assertEqual(r.replacements(d), [("B11", "A10", "2/2"), ("B11", r.UNKNOWN, "1/2")])
        d["drop_id_at"] = "09:06"
        self.assertEqual(r.replacements(d)[1], (r.UNKNOWN, "A10", "1/2"))

    def test_clock_uncertainty_and_write_delay_are_independent(self):
        d = r.fixture("partner-handoff")
        self.assertEqual(r.clocks(d), [(4, 118, 122, 30), (6, 116, 122, 30)])
        d["write_b_s"] += 10
        self.assertEqual(r.clocks(d)[0], (4, 118, 122, 40))

    def test_unpaired_clocks(self):
        d = r.fixture("partner-handoff")
        d["ack_id"] = None
        with self.assertRaises(ValueError):
            r.clocks(d)

    def test_impossible_clock_bounds(self):
        d = r.fixture("partner-handoff")
        d["reply_b_s"] += 5
        with self.assertRaises(ValueError):
            r.clocks(d)

    def test_slot_is_scoped_to_order(self):
        d = r.fixture("standing-order")
        self.assertEqual(r.schedule(d), [(3, 1, 0), (3, 2, 1)])
        d["extra"][0] = "P2"
        self.assertEqual(r.schedule(d)[1], (3, 2, 0))

    def test_unit_and_method_are_both_required(self):
        d = r.fixture("unit-equivalence")
        self.assertEqual(r.units(d), [("2000", "2000", "2/3"), ("2000", r.UNKNOWN, "1/3")])
        d["rows"][2][1] = "M"
        self.assertEqual(r.units(d)[1][-1], "2/3")

    def test_every_fixture_has_a_matching_command(self):
        self.assertEqual({p.stem for p in r.DATA.glob("*.json")}, set(r.CASES))
        for name, (_, headers) in r.CASES.items():
            with self.subTest(name=name):
                rows = r.run(name)
                self.assertGreaterEqual(len(rows), 2)
                self.assertTrue(all(len(row) == len(headers.split(" | ")) for row in rows))


if __name__ == "__main__":
    unittest.main()

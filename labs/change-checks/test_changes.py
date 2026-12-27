"""Expected tables plus single-input changes. Run from this folder with unittest."""
import copy
import unittest

from changes import CHECKS, DASH, load, run


class AssignmentTests(unittest.TestCase):
    def setUp(self):
        self.key = "identity-reuse"
        self.data = load(self.key)

    def test_original_date_and_gap(self):
        self.assertEqual(run(self.key, self.data), [["2026-02-27", "1", "A", "0"],
                                                   ["2026-03-01", "0", DASH, "1"], [DASH, "0", DASH, "1"]])

    def test_new_validity_interval(self):
        self.data["orders"] = [["2026-03-02", "B"]]
        self.assertEqual(run(self.key, self.data)[0][1:], ["1", "B", "0"])

    def test_order_contradicts_assignment(self):
        self.data["orders"][0][1] = "B"
        self.assertEqual(run(self.key, self.data)[0][1:], ["1", DASH, "1"])

    def test_ambiguous_number(self):
        self.data["assignments"][2][0] = "H1"
        self.assertEqual(run(self.key, self.data)[0][1:], ["2", DASH, "1"])

    def test_result_predates_order(self):
        self.data["received"] = "2026-02-26"
        with self.assertRaises(ValueError):
            run(self.key, self.data)


class InventoryTests(unittest.TestCase):
    def test_missing_and_duplicate(self):
        key = "identity-unmerge"
        self.assertEqual(run(key, load(key)), [["5 / 5", DASH, "C1"], ["6 / 5", "A2", "C1"],
                                               ["7 / 6", "C1", DASH], ["6 / 6", DASH, DASH]])

    def test_unknown_visit(self):
        key = "identity-unmerge"
        d = load(key)
        d["splits"][0]["pending"] = ["X"]
        with self.assertRaises(ValueError):
            run(key, d)

    def test_counting_does_not_confirm_ownership(self):
        key = "identity-unmerge"
        d = load(key)
        split = d["splits"][-1]
        split["B"].append(split["A"].pop())
        self.assertEqual(run(key, d)[-1], ["6 / 6", DASH, DASH])

    def test_original_ids_must_be_unique(self):
        key = "identity-unmerge"
        d = load(key)
        d["after_merge"].append("B2")
        with self.assertRaises(ValueError):
            run(key, d)

    def test_retired_code_pending_counted_once(self):
        key = "terminology-retirement"
        self.assertEqual(run(key, load(key)), [["3 + 4 + 5", "1", "13"], ["3 + 5 + 5", "0", "13"],
                                               ["4 + 5 + 5", "0", "14"], ["3 + 5 + 5", "1", "14"]])

    def test_drop_pending_record(self):
        key = "terminology-retirement"
        d = load(key)
        d["alternatives"] = [[]]
        self.assertEqual(run(key, d), [["3 + 4 + 5", "0", "12"]])

    def test_invalid_baseline(self):
        key = "terminology-retirement"
        d = load(key)
        d["assigned"]["P1"][0] = "r8"
        with self.assertRaises(ValueError):
            run(key, d)


class DeliveryTests(unittest.TestCase):
    def test_retry_correction_and_no_mapping(self):
        key = "cutover-order"
        self.assertEqual(run(key, load(key)), [["2", "1", "0"], ["2", "2", "0"], ["2", "0", "2"]])

    def test_correction_requires_predecessor(self):
        key = "cutover-order"
        for i, broken in ((0, "X"), (1, "another-result"), (2, 3), (3, None)):
            with self.subTest(field=i):
                d = load(key)
                d["amendment"][i] = broken
                self.assertEqual(run(key, d)[1], ["2", "1", "1"])

    def test_conflicting_version(self):
        key = "cutover-order"
        d = load(key)
        d["replay"][-1] = 1
        self.assertEqual(run(key, d)[0], ["2", "1", "1"])

    def test_ambiguous_crosswalk(self):
        key = "cutover-order"
        d = load(key)
        d["crosswalk"].append(["O71", "N99"])
        self.assertEqual(run(key, d)[0], ["2", "0", "2"])

    def test_acknowledgement_and_actual_state(self):
        key = "interface-sampling"
        self.assertEqual(run(key, load(key)), [["999/1000", "0/1", "0"], ["1000/1000", "0/1", "0"],
                                               ["1000/1000", "0/1", "1"]])

    def test_no_recovery_when_first_succeeds(self):
        key = "interface-sampling"
        d = load(key)
        d["runs"][-1][0][-1] = "revoked"
        self.assertEqual(run(key, d)[-1], ["1000/1000", "1/1", "0"])

    def test_unrelated_order(self):
        key = "interface-sampling"
        d = load(key)
        d["runs"][-1][1][0] = "O02"
        with self.assertRaises(ValueError):
            run(key, d)


class CostTests(unittest.TestCase):
    def test_tie_reversal_and_missing_scope(self):
        key = "subscription-cost"
        self.assertEqual(run(key, load(key)), [["0 / 0", "34", "31", "-3"], ["0 / 3", "34", "34", "0"],
                                               ["0 / 5", "34", "36", "2"], [DASH] * 4])

    def test_equal_drill_surcharge(self):
        key = "subscription-cost"
        d = load(key)
        d["drills"] = [[2, 5, True]]
        self.assertEqual(run(key, d), [["2 / 5", "36", "36", "0"]])

    def test_currency_unit_and_negative_prices(self):
        key = "subscription-cost"
        d = load(key)
        d["drills"] = [[-1, 1, True]]
        with self.assertRaises(ValueError):
            run(key, d)
        d = load(key)
        d["unit"] = "other"
        with self.assertRaises(ValueError):
            run(key, d)

    def test_reproducible_without_mutation(self):
        for name in CHECKS:
            d = load(name)
            original = copy.deepcopy(d)
            self.assertEqual(run(name, d), run(name, d))
            self.assertEqual(original, d)
            d["synthetic"] = False
            with self.assertRaises(ValueError):
                run(name, d)


if __name__ == "__main__":
    unittest.main()

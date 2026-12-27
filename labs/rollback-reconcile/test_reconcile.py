import unittest

from reconcile import reconcile, sample


class ReconciliationTests(unittest.TestCase):
    def setUp(self):
        self.rows = sample()

    def test_equal_totals_hide_one_conflicting_edit(self):
        r = reconcile(self.rows)
        self.assertEqual(r["actions"], {"add": 8, "edit": 3, "cancel": 2})
        self.assertEqual((r["planned_net"], r["applied_net"]), (6, 6))
        self.assertEqual(r["conflicts"], ["E10"])
        self.assertEqual(len(r["outcomes"]), 13)
        self.assertEqual(list(r["outcomes"].values()).count("applied"), 12)

    def test_fix_old_version_in_a_copy(self):
        copy = [e._replace(snapshot="v1") if e.event == "E10" else e for e in self.rows]
        r = reconcile(copy)
        self.assertEqual(r["conflicts"], [])
        self.assertEqual(r["applied_net"], 6)
        self.assertEqual(list(r["outcomes"].values()).count("applied"), 13)
        self.assertEqual(reconcile(self.rows)["conflicts"], ["E10"])

    def test_failed_add_or_cancel_changes_net(self):
        for key, version, net in (("E01", "v0", 5), ("E12", "-", 7)):
            altered = [e._replace(snapshot=version) if e.event == key else e for e in self.rows]
            self.assertEqual(reconcile(altered)["applied_net"], net)
            self.assertEqual(reconcile(altered)["conflicts"], sorted([key, "E10"]))

    def test_missing_edit_hides_in_net_count(self):
        subset = [e for e in self.rows if e.event != "E10"]
        r = reconcile(subset)
        self.assertEqual(r["applied_net"], 6)
        self.assertEqual(r["conflicts"], [])
        self.assertEqual({e.event for e in self.rows} - set(r["outcomes"]), {"E10"})

    def test_distinct_records_are_order_independent(self):
        self.assertEqual(reconcile(self.rows), reconcile(reversed(self.rows)))

    def test_out_of_scope_inputs_fail(self):
        row = self.rows[0]
        for bad in ([], [row, row._replace(record="R")], [row, row._replace(event="X")],
                    [row._replace(action="unknown")], [row._replace(intended_after="-")],
                    [row._replace(snapshot="")], [row._replace(action="edit")]):
            with self.assertRaises(ValueError):
                reconcile(bad)


if __name__ == "__main__":
    unittest.main()

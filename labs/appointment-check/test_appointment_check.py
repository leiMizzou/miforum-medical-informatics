import itertools
from pathlib import Path
import tempfile
import unittest

import appointment_check as lab


class TestAppointmentCheck(unittest.TestCase):
    def setUp(self):
        self.cases = lab.load()

    def test_readback_per_attempt(self):
        self.assertEqual(14, sum(map(len, self.cases.values())))
        self.assertEqual({"A": "slot_only", "B": "pending", "C": "unknown", "D": "confirmed",
                          "E": "cancelled", "F": "review", "G": "confirmed", "H": "review", "I": "review"},
                         {key: lab.assess(rows) for key, rows in self.cases.items()})

    def test_message_order_alone_changes_nothing(self):
        for rows in self.cases.values():
            for order in itertools.permutations(rows):
                self.assertEqual(lab.assess(rows), lab.assess(order))

    def test_revisions_are_numeric_and_local_to_one_appointment(self):
        cancelled, booked = self.cases["E"]
        self.assertEqual("confirmed", lab.assess([dict(booked, revision="10"), cancelled]))
        self.assertEqual("review", lab.assess([dict(booked, appointment="e2", revision="10"), cancelled]))

    def test_replayed_response_is_not_a_second_booking(self):
        rows = self.cases["G"]
        self.assertEqual("confirmed", lab.assess(rows * 3))
        self.assertEqual("review", lab.assess([rows[0], dict(rows[0], site="north")]))

    def test_site_matters_even_when_status_is_booked(self):
        row, = self.cases["F"]
        self.assertEqual("review", lab.assess([row]))
        self.assertEqual("confirmed", lab.assess([dict(row, site="north")]))

    def test_timeout_cannot_cancel_a_booking(self):
        self.assertEqual("unknown", lab.assess(self.cases["C"]))
        self.assertEqual("confirmed", lab.assess(self.cases["D"]))

    def test_bad_data_cannot_confirm(self):
        row = self.cases["G"][0]
        for changes in (dict(appointment=""), dict(revision="0"), dict(revision="-1"),
                        dict(status="arrived"), dict(site=""), dict(requested_site=""),
                        dict(signal="unknown"), dict(revision="2.5")):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                lab.assess([dict(row, **changes)])
        for rows in ([], self.cases["A"] + self.cases["D"], self.cases["H"] + self.cases["G"],
                     self.cases["A"] * 2):
            with self.assertRaises(ValueError):
                lab.assess(rows)

    def test_missing_extra_and_reordered_columns(self):
        header = ",".join(lab.FIELDS) + "\n"
        with tempfile.TemporaryDirectory() as root:
            path = Path(root) / "example.csv"
            for invalid in ("", header, header + "A,timeout,south,,,\n",
                            header + "A,timeout,south,,,,,extra\n", "site,case\n"):
                path.write_text(invalid, encoding="utf-8")
                with self.assertRaises(ValueError):
                    lab.load(path)


if __name__ == "__main__":
    unittest.main()

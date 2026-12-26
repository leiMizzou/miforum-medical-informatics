"""Offline checks for the synthetic paired latency exercise."""

import csv
import io
import unittest

from paired_latency import HEADER, read_csv, score, simulate


class PairedLatency(unittest.TestCase):
    def test_every_overlap_agrees_with_direct_comparison(self):
        for n in range(6):
            with self.subTest(n=n):
                rows = simulate(n)
                direct = sum(first <= 2000 and draft <= 12000 for _, first, draft in rows)
                self.assertEqual(score(rows[::-1]), {
                    "first_on_time": 95, "draft_on_time": 95,
                    "late_on_both": n, "on_time_for_both": 90 + n,
                })
                self.assertEqual(direct, 90 + n)

    def test_inclusive_limits(self):
        rows = [(i, 2000, 12000) for i in range(1, 101)]
        self.assertEqual(score(rows)["on_time_for_both"], 100)
        rows[0] = (1, 2001, 12000)
        rows[1] = (2, 2000, 12001)
        self.assertEqual(score(rows)["on_time_for_both"], 98)

    def test_round_trip(self):
        stream = io.StringIO()
        csv.writer(stream).writerows([HEADER] + simulate(3))
        stream.seek(0)
        self.assertEqual(read_csv(stream), simulate(3))

    def test_bad_inputs_do_not_silently_change_the_denominator(self):
        for bad in (-1, 6, 2.5, True):
            with self.assertRaises(ValueError):
                simulate(bad)
        rows = simulate(3)
        for bad in (rows[1:], rows[1:] + [rows[1]], rows[1:] + [(1, 500, 400)], rows + [(101, 500, 600)]):
            with self.assertRaises(ValueError):
                score(bad)
        for fields in ("1,2000,", "1,2.0,10", "1,-1,8", "1,1000,1050,9", "1,=1,12"):
            with self.assertRaises(ValueError):
                read_csv(io.StringIO(",".join(HEADER) + "\n" + fields + "\n"))


if __name__ == "__main__":
    unittest.main()

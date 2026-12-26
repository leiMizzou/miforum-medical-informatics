"""Offline checks, including the sensitivity exercise in the README."""
import csv
import io
import subprocess
import sys
import unittest
from fractions import Fraction
from pathlib import Path

from score import FIELDS, example, line, read_groups, weighted

HERE = Path(__file__).resolve().parent


def calculate(rows, header=FIELDS):
    stream = io.StringIO()
    writer = csv.writer(stream)
    writer.writerow(header)
    writer.writerows(rows)
    stream.seek(0)
    return read_groups(stream)


class Exercise(unittest.TestCase):
    def setUp(self):
        self.rows = [list(row) for row in example()]

    def test_regenerate(self):
        output = subprocess.check_output([sys.executable, str(HERE / "score.py"), "--export"])
        self.assertEqual(output.decode().splitlines(), (HERE / "example.csv").read_text().splitlines())

    def test_correct_version_defines_group(self):
        groups = calculate(reversed(self.rows))
        self.assertEqual(groups["v1"], {"pass": 87, "marker": 3})
        self.assertEqual(groups["v2"], {"pass": 3, "version": 3, "marker": 2, "abstain": 2})
        output = line("Check", groups["v2"])
        for result in ["3/10 (30.0%)", "8/10 (80.0%)", "3/8 (37.5%)"]:
            self.assertIn(result, output)
        self.assertIn("90/100 (90.0%)", line("All", groups["v1"] + groups["v2"]))

    def test_reweight(self):
        groups = calculate(self.rows)
        for percent, expected in [(0, Fraction(87, 90)), (10, Fraction(90, 100)),
                                  (20, Fraction(5, 6)), (50, Fraction(19, 30)),
                                  (100, Fraction(3, 10))]:
            with self.subTest(percent=percent):
                self.assertEqual(weighted(groups, percent), expected)
        for percent in (-1, 101):
            with self.assertRaises(ValueError):
                weighted(groups, percent)

    def test_change_case_94(self):
        self.assertEqual(self.rows[93], [94, "v2", "B", "answer", "v1", "B"])
        self.rows[93][4] = "v2"
        groups = calculate(self.rows)
        self.assertEqual(groups["v2"]["pass"], 4)
        self.assertIn("4/8 (50.0%)", line("Amended", groups["v2"]))
        self.assertIn("91/100", line("All", groups["v1"] + groups["v2"]))
        self.assertEqual(weighted(groups, 50), Fraction(41, 60))

    def test_double_mismatch_counts_once(self):
        self.rows[93][5] = "A"
        self.assertEqual(calculate(self.rows)["v2"], calculate(example())["v2"])

    def test_no_answers(self):
        counts = calculate(self.rows[:1] + self.rows[-2:])["v2"]
        output = line("Amended", counts)
        self.assertIn("passed 0/2 (0.0%)", output)
        self.assertIn("coverage 0/2 (0.0%)", output)
        self.assertIn("not defined", output)

    def test_reject_malformed_rows(self):
        for i, value in [(0, "02"), (0, "0"), (0, "1.5"), (0, ""), (1, "v3"), (2, ""),
                         (3, "abstain"), (3, "skip"), (4, ""), (5, "C")]:
            with self.subTest(i=i, value=value), self.assertRaises(ValueError):
                row = self.rows[0].copy()
                row[i] = value
                calculate([row] + self.rows[1:])
        for rows in [[], self.rows[:90], self.rows[90:], self.rows + [[101]],
                     self.rows + [[101, "v1", "A", "answer", "v1", "A", "x"]]]:
            with self.assertRaises(ValueError):
                calculate(rows)
        with self.assertRaises(ValueError):
            calculate(self.rows, FIELDS[::-1])


if __name__ == "__main__":
    unittest.main()

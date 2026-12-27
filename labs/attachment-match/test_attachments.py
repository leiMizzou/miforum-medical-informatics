import tempfile
import unittest
from pathlib import Path

from attachments import Counts, HERE, STAGES, check, load, results

A = ("R08", "A08")
B = ("R19", "A19")


class AttachmentMatch(unittest.TestCase):
    def setUp(self):
        self.expected = load(HERE / "manifest.csv", ("source",))
        self.actual = load(HERE / "observed.csv", STAGES)

    def test_separate_missing_and_empty(self):
        self.assertEqual(results()["received"], Counts(30, 28, 28, 28, (A,), (B,), ()))

    def test_repair(self):
        self.assertEqual(results()["repaired"], Counts(30, 30, 30, 30, (), (), ()))

    def test_swapping_the_same_size_changes_linkage(self):
        self.assertNotEqual(self.expected[A]["source"], self.expected[B]["source"])
        self.assertEqual(self.expected[A]["source"], self.actual[B]["swapped"])
        self.assertEqual(self.expected[B]["source"], self.actual[A]["swapped"])
        self.assertEqual(results()["swapped"], Counts(30, 30, 30, 28, (), (), (A, B)))

    def test_order_is_irrelevant(self):
        reversed_rows = dict(reversed(list(self.actual.items())))
        for stage, item in results().items():
            self.assertEqual(check(self.expected, reversed_rows, stage), item)

    def test_dropped_row_does_not_reduce_the_denominator(self):
        del self.actual[A]
        item = check(self.expected, self.actual, "repaired")
        self.assertEqual((item.total, item.matched, item.missing), (30, 29, (A,)))

    def test_count_utf8_bytes(self):
        self.expected[A]["source"] = "中文"
        self.actual[A]["repaired"] = "DOC-08"
        self.assertEqual(check(self.expected, self.actual, "repaired").equal_size, 30)
        self.actual[A]["repaired"] = "xx"
        self.assertEqual(check(self.expected, self.actual, "repaired").equal_size, 29)

    def test_check_both_keys(self):
        for key in (("R08", "A19"), ("R19", "A08")):
            actual = {**self.actual, key: self.actual[A]}
            with self.assertRaises(ValueError):
                check(self.expected, actual, "received")

    def test_duplicate_and_malformed_input(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "bad.csv"
            for line in ("R08,A08,other", " ,A08,x", "R99,A99", "R03,A03,x,extra"):
                path.write_text("record,attachment,source\nR08,A08,DOC-08\n" + line + "\n",
                                encoding="utf-8")
                with self.subTest(line=line), self.assertRaises(ValueError):
                    load(path, ("source",))

    def test_no_usable_reference(self):
        for row in ({}, {A: {"source": "-"}}, {A: {"source": ""}}):
            with self.assertRaises(ValueError):
                check(row, {}, "repaired")
        with self.assertRaises(ValueError):
            check(self.expected, self.actual, "missing-stage")


if __name__ == "__main__":
    unittest.main()

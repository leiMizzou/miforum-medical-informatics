import tempfile
import unittest
from pathlib import Path

from archive_manifest import Result, cases, compare


class TestManifest(unittest.TestCase):
    def test_six_cases(self):
        c2 = (("C", 2),)
        self.assertEqual({key: compare(rows) for key, rows in cases().items()}, {
            "missing": Result(2, 2, 2, c2, ()),
            "old": Result(3, 2, 2, c2, ()),
            "duplicate": Result(3, 2, 2, c2, ()),
            "unreadable": Result(3, 3, 2, (), c2),
            "complete": Result(3, 3, 3, (), ()),
            "retained": Result(4, 3, 3, (), ()),
        })

    def test_one_copy_opens(self):
        rows = cases()["unreadable"] + [("C", 2, True)]
        self.assertEqual(compare(reversed(rows)), Result(4, 3, 3, (), ()))

    def test_unrelated_and_empty(self):
        self.assertEqual(compare([]), Result(0, 0, 0, (("A", 1), ("B", 1), ("C", 2)), ()))
        self.assertEqual(compare([("X", 1, True)]), compare([("C", 1, False)]))

    def test_csv_export(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "sample.csv"
            header = "scenario,document,version,readable\r\n"
            path.write_bytes((header + "duplicate,A,1,1\r\n").encode("utf-8-sig"))
            self.assertEqual(cases(path), {"duplicate": [("A", 1, True)]})
            for malformed in ("", header, header + "old,C,1,2", header + "old,C,0,1",
                              header + "old,C,1", header + "old,C,1,1,1", header + "old,C,one,1"):
                with self.subTest(csv=malformed), self.assertRaises(ValueError):
                    path.write_text(malformed, encoding="utf-8")
                    cases(path)


if __name__ == "__main__":
    unittest.main()

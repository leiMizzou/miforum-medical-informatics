"""Self-contained checks for the two-message exercise."""
from pathlib import Path
import tempfile
import unittest

from receipts import load, summarize

SOURCE = Path(__file__).with_name("responses.csv")


class TwoMessages(unittest.TestCase):
    def test_three_independent_scenarios(self):
        cases = load(SOURCE)
        expected = {"A": ("1/2", "1/2", "unknown"),
                    "B": ("2/2", "2/2", "unknown"),
                    "C": ("2/2", "1/2", "unknown")}
        self.assertEqual({k: summarize(v.values()) for k, v in cases.items()}, expected)
        self.assertEqual([v["09:12"] for v in cases.values()],
                         [("M1", "ok"), ("M2", "ok"), ("M2", "fatal-error")])

    def test_repeated_responses_count_once(self):
        self.assertEqual(summarize([("M1", "ok")] * 7), ("1/2", "1/2", "unknown"))

    def test_processing_error_is_a_response(self):
        for code in ("fatal-error", "transient-error"):
            self.assertEqual(summarize([("M2", code)]), ("1/2", "0/2", "unknown"))

    def test_no_reading_evidence(self):
        for pairs in ([], [("M1", "ok")], [("M1", "ok"), ("M2", "ok")]):
            self.assertEqual(summarize(pairs)[-1], "unknown")

    def test_unrecognized_input_is_rejected(self):
        for pair in (("M3", "ok"), ("M1", ""), ("M1", "read")):
            with self.assertRaises(ValueError):
                summarize([pair])

    def test_only_the_second_response_varies(self):
        s = SOURCE.read_text(encoding="utf-8")
        with tempfile.TemporaryDirectory() as directory:
            f = Path(directory) / "example.csv"
            for text in (s.replace("M1", "M2", 1), s.replace("A,09:12", "A,09:02"),
                         s.replace("C,09:12", "D,09:12"), s.replace("M1,ok", "M1,ok,extra"),
                         s.replace("fatal-error", "oops"), s.rsplit("C,09:12", 1)[0]):
                f.write_text(text, encoding="utf-8")
                with self.assertRaises(ValueError):
                    load(f)


if __name__ == "__main__":
    unittest.main()

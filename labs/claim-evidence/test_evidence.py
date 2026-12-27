import unittest

from evidence import claims, note, sample


class EvidenceTest(unittest.TestCase):
    def setUp(self):
        self.rows = sample()

    def edit(self, key, **kw):
        return [e._replace(**kw) if e.id == key else e for e in self.rows]

    def test_original_and_reversed(self):
        self.assertEqual(claims(self.rows), (["B"], []))
        self.assertEqual(claims(reversed(self.rows)), (["B"], []))

    def test_same_document_but_wrong_version(self):
        self.assertEqual(claims(self.edit("C", document="R17", version="V1")), (["B"], []))

    def test_right_version_explicit_confirmation(self):
        self.assertEqual(claims(self.edit("C", document="R17")), (["B"], ["C"]))

    def test_transport_and_early_receipts(self):
        for kwargs in ({"kind": "transport_receipt"}, {"at": "14:19"}):
            self.assertEqual(claims(self.edit("C", document="R17", **kwargs)), (["B"], []))

    def test_timestamp_is_part_of_the_first_claim(self):
        self.assertEqual(claims(self.edit("B", at="14:22")), ([], []))

    def test_repeated_citations_do_not_create_more_claims(self):
        rows = self.rows + (self.rows[1]._replace(id="B2"),)
        self.assertEqual(sum(map(bool, claims(rows))), 1)

    def test_later_save_does_not_move_signing_event(self):
        self.assertEqual(note(self.rows), "V2")
        self.assertEqual(note(reversed(self.rows)), "V2")
        self.assertEqual(note([e for e in self.rows if e.id != "N3"]), "V2")

    def test_missing_foreign_or_ambiguous_target_stays_unresolved(self):
        for rows in (self.edit("N2", document="OTHER"), self.edit("S1", version="V4"),
                     self.edit("N2", at="09:10"), self.edit("N3", version="V2"),
                     [e for e in self.rows if e.id != "S1"]):
            self.assertIsNone(note(rows))

    def test_bad_input_fails_explicitly(self):
        for rows in (self.rows * 2, self.edit("C", at="24:00"), self.edit("C", version=""),
                     self.edit("A", kind="unknown")):
            with self.assertRaises(ValueError):
                claims(rows)


if __name__ == "__main__":
    unittest.main()

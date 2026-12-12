"""Seven small medical informatics experiments. Python 3.8+, standard library only.

Run 'python3 knowledge_lab.py' or 'python3 knowledge_lab.py report-delivery'.
All inputs are invented. The rules are local to these examples. No network,
patient data, database, clinical decisions or real-world permissions are used.
"""
import argparse
import hashlib
import unittest
from collections import Counter

BASE = "https://beta.miforum.net.cn/medical-informatics/knowledge/"


def identifiers(rows):
    """Count occurrences within an issuing namespace. Do not infer people."""
    return Counter((issuer, value) for issuer, value in rows)


def orders(events):
    """Preserve an authorization and a completion independently of assignment."""
    roles = {}
    for action, actor in events:
        roles[action] = actor
    return tuple(roles.get(k, "?") for k in ("entry", "request", "assign", "complete"))


def archive_gap(signed, manifest):
    """Which signed (document, version) pairs are absent from this batch?"""
    return sorted(set(signed) - set(manifest))


def term_candidates(text, context):
    """An exact local alias in a known context. Unknown contexts need review."""
    local_terms = {"心电图检查": "test-7", "ECG examination": "test-7"}
    if context == "catalog":
        return local_terms.get(text, "review")
    return "review"


def worklist(events):
    """Replay in order. The same request cannot create a second pending task."""
    active = set()
    counts = []
    for action, request_id in events:
        if action == "submit":
            active.add(request_id)
        elif action == "cancel":
            active.discard(request_id)
        else:
            raise ValueError(action)
        counts.append(len(active))
    return counts


def attachment_changes(before, after):
    """Compare the actual bytes linked to each (report, version), including gaps."""
    def manifest(rows):
        result = {}
        for key, payload in rows:
            if key in result:
                raise ValueError("duplicate report version")
            result[key] = hashlib.sha256(payload).digest()
        return result

    left, right = manifest(before), manifest(after)
    return sorted(k for k in left.keys() | right.keys() if left.get(k) != right.get(k))


def delivery(messages, events):
    """Each message belongs to one revision. Preserve only observed events."""
    evidence = {version: set() for version in messages.values()}
    for message, event in events:
        if message not in messages:
            raise ValueError("unknown message")
        if event not in {"sent", "received", "viewed", "followed-up"}:
            raise ValueError("unknown event")
        evidence[messages[message]].add(event)
    return evidence


def patient_identity():
    rows = [("A", "0007"), ("B", "0007"), ("A", "0007")]
    print("Number-only keys:", len({n for _, n in rows}))
    print("Namespaced keys and counts:", sorted(identifiers(rows).items()))


def clinical_orders():
    events = [("entry", "clerk"), ("request", "requester"), ("assign", "team-A"),
              ("assign", "team-B")]
    print("Entry / requester / assigned / actual:", orders(events))
    print("After completion:", orders(events + [("complete", "team-C")]))


def record_archive():
    signed = [("A", 1), ("B", 1), ("C", 2)]
    batch = [("A", 1), ("B", 1), ("C", 1)]
    print("Signed / archived counts:", len(signed), len(batch))
    print("Missing signed versions:", archive_gap(signed, batch))


def clinical_terminology():
    for text, scope in [("心电图检查", "catalog"), ("ECG examination", "catalog"),
                        ("ECG", "report title")]:
        print(text, scope, "->", term_candidates(text, scope))


def his_integration():
    events = [("submit", "A17"), ("submit", "A17"), ("cancel", "A17")]
    print("Pending after initial request, retry, cancellation:", worklist(events))


def data_portability():
    old = [(("R", 1), b"first"), (("R", 2), b"corrected"), (("S", 1), b"other")]
    broken = [(("R", 1), b"corrected"), old[1], old[2]]
    print("Before / after counts:", len(old), len(broken))
    print("Wrong or missing links:", attachment_changes(old, broken))


def report_delivery():
    messages = {"m1": "v1", "m2": "v2"}
    events = [("m1", "sent"), ("m2", "sent"), ("m1", "received"), ("m1", "received")]
    rows = delivery(messages, events)
    print("Any receipt:", any("received" in seen for seen in rows.values()))
    for version, seen in sorted(rows.items()):
        print(version, "observed:", sorted(seen),
              "viewed:", "yes" if "viewed" in seen else "unknown")


CASES = {
    "patient-identity": patient_identity,
    "clinical-orders": clinical_orders,
    "record-archive": record_archive,
    "clinical-terminology": clinical_terminology,
    "his-integration": his_integration,
    "data-portability": data_portability,
    "report-delivery": report_delivery,
}


class LabTests(unittest.TestCase):
    def test_identifiers(self):
        self.assertEqual(identifiers([("A", "0007"), ("B", "0007"), ("A", "0007"), ("A", "7")]),
                         {("A", "0007"): 2, ("B", "0007"): 1, ("A", "7"): 1})

    def test_orders(self):
        events = [("request", "q"), ("assign", "a"), ("assign", "b")]
        self.assertEqual(orders(events), ("?", "q", "b", "?"))
        self.assertEqual(orders(events + [("complete", "c")]), ("?", "q", "b", "c"))

    def test_archive(self):
        self.assertEqual(archive_gap([("C", 2)], [("C", 1)]), [("C", 2)])
        self.assertEqual(archive_gap([("C", 2)], [("C", 1), ("C", 2)]), [])

    def test_terms(self):
        self.assertEqual(term_candidates("心电图检查", "catalog"), "test-7")
        self.assertEqual(term_candidates("ECG examination", "catalog"), "test-7")
        self.assertEqual(term_candidates("ECG examination", "report title"), "review")
        self.assertEqual(term_candidates("ECG", "catalog"), "review")

    def test_retry(self):
        self.assertEqual(worklist([("submit", "A17")] * 2 + [("cancel", "A17")]), [1, 1, 0])
        self.assertEqual(worklist([("submit", "A"), ("submit", "B"), ("cancel", "A")]), [1, 2, 1])

    def test_attachments(self):
        old = [(("R", 1), b"old"), (("R", 2), b"new")]
        self.assertEqual(attachment_changes(old, old[::-1]), [])
        self.assertEqual(attachment_changes(old, old[1:]), [("R", 1)])
        self.assertEqual(attachment_changes(old, [(("R", 1), b"new"), old[1]]), [("R", 1)])
        with self.assertRaises(ValueError):
            attachment_changes(old, old + old)

    def test_delayed_receipt(self):
        messages = {"m1": "v1", "m2": "v2"}
        events = [("m2", "sent"), ("m1", "received"), ("m1", "received")]
        self.assertEqual(delivery(messages, events), {"v1": {"received"}, "v2": {"sent"}})
        self.assertEqual(delivery(messages, events + [("m2", "received")])["v2"], {"sent", "received"})
        with self.assertRaises(ValueError):
            delivery(messages, [("unknown", "received")])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", nargs="?", choices=[*CASES, "all"], default="all")
    args = parser.parse_args()
    for key, demo in CASES.items():
        if args.case in (key, "all"):
            print("\n" + key, BASE + key)
            demo()

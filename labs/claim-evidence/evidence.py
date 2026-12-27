"""Check two claims and follow one version reference in a fictional, single-day log."""
from collections import namedtuple
import csv
from pathlib import Path
import re


Event = namedtuple("Event", "id kind document version at")
KINDS = {"draft", "corrected", "recipient_confirmed", "sent",
         "transport_receipt", "saved", "signing_event"}


def sample():
    with Path(__file__).with_name("events.csv").open(encoding="utf-8", newline="") as f:
        rows = csv.reader(f)
        if tuple(next(rows, ())) != Event._fields:
            raise ValueError("Unexpected columns")
        return tuple(Event(*row) for row in rows)


def group(events, document):
    seen = set()
    selected = []
    for e in events:
        if e.id in seen or not all(v and v.strip() == v for v in e):
            raise ValueError("Use unique event IDs and nonempty fields")
        seen.add(e.id)
        if e.kind not in KINDS or not re.fullmatch(r"(?:[01]\d|2[0-3]):[0-5]\d", e.at):
            raise ValueError("Use a known event type and a 24-hour time")
        if e.document == document:
            selected.append(e)
    return selected


def claims(events):
    """Which IDs support R17 V2 at 14:20 and confirmation of that version?"""
    rows = [e for e in group(events, "R17") if e.version == "V2"]
    corrected = sorted(e.id for e in rows if e.kind == "corrected" and e.at == "14:20")
    confirmed = sorted(e.id for e in rows
                       if e.kind == "recipient_confirmed" and e.at >= "14:20")
    return corrected, confirmed


def note(events):
    """Look up the target of S1, even after a later save. Never verify a signature."""
    rows = group(events, "NOTE")
    saved = [e for e in rows if e.kind == "saved"]
    links = [e for e in rows if e.id == "S1" and e.kind == "signing_event"]
    if not saved or not links:
        return None
    link = links[0]
    matches = [e for e in saved if e.version == link.version]
    if len(matches) != 1 or matches[0].at > link.at:
        return None
    return link.version


def show(events):
    proof = claims(events)
    score = sum(bool(ids) for ids in proof)
    print("Evidence:", " / ".join(",".join(ids) or "-" for ids in proof), f"({score}/2)")


if __name__ == "__main__":
    original = sample()
    show(original)
    for version in ("V1", "V2"):
        changed = [e._replace(document="R17", version=version) if e.id == "C" else e
                   for e in original]
        show(changed)
    print("S1 ->", note(original) or "unresolved")

"""Count outcomes for independent, fictional changes. No connection to a live system."""
import csv
from collections import Counter
from pathlib import Path
from typing import NamedTuple


COLUMNS = ("event", "action", "record", "expected_before", "intended_after", "snapshot")
DELTAS = {"add": 1, "edit": 0, "cancel": -1}


class Event(NamedTuple):
    event: str
    action: str
    record: str
    expected_before: str
    intended_after: str
    snapshot: str


def sample():
    with Path(__file__).with_name("example.csv").open(encoding="utf-8", newline="") as stream:
        reader = csv.reader(stream)
        if tuple(next(reader, ())) != COLUMNS:
            raise ValueError("Unexpected columns")
        return [Event(*row) for row in reader]


def reconcile(events):
    """One change per record. '-' denotes an absent row. Do not silently overwrite conflicts."""
    seen = set()
    outcomes = {}
    counts = Counter()
    planned = applied = 0
    for row in events:
        if not all(v and v == v.strip() for v in row) or row.action not in DELTAS:
            raise ValueError("Missing value or unknown action")
        if row.record in seen or row.event in outcomes:
            raise ValueError("Use distinct events and distinct records in this exercise")
        before = row.expected_before
        after = row.intended_after
        if ((before == "-") != (row.action == "add") or
                (after == "-") != (row.action == "cancel") or before == after):
            raise ValueError("Invalid version transition")
        seen.add(row.record)
        counts[row.action] += 1
        planned += DELTAS[row.action]
        if row.snapshot != before:
            outcomes[row.event] = "conflict"
            continue
        outcomes[row.event] = "applied"
        applied += DELTAS[row.action]
    if not outcomes:
        raise ValueError("Provide at least one event")
    return dict(actions=dict(counts), planned_net=planned, applied_net=applied,
                outcomes=outcomes, conflicts=sorted(k for k, v in outcomes.items() if v == "conflict"))


if __name__ == "__main__":
    result = reconcile(sample())
    states = result["outcomes"]
    print("net: expected {:+d}, simulated {:+d}".format(result["planned_net"], result["applied_net"]))
    print("applied: {}/{}".format(sum(s == "applied" for s in states.values()), len(states)))
    print("unresolved: {}".format(", ".join(result["conflicts"]) or "none"))

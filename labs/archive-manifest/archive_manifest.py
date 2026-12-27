"""Compare six synthetic manifests. Python 3.8+, no packages or network."""
import csv
from pathlib import Path
from typing import NamedTuple


SIGNED = frozenset({("A", 1), ("B", 1), ("C", 2)})
SAMPLE = Path(__file__).with_name("manifest.csv")
FIELDS = ("scenario", "document", "version", "readable")


class Result(NamedTuple):
    rows: int
    matches: int
    readable: int
    missing: tuple
    unavailable: tuple


def compare(entries, signed=SIGNED):
    """Count raw entries once, then compare unique (document, version) pairs."""
    entries = list(entries)
    signed = set(signed)
    found = {(doc, rev) for doc, rev, _ in entries}
    opened = {(doc, rev) for doc, rev, ok in entries if ok}
    return Result(len(entries), len(signed & found), len(signed & opened),
                  tuple(sorted(signed - found)), tuple(sorted((signed & found) - opened)))


def cases(path=SAMPLE):
    """Read the teaching CSV or a single case exported from the interactive guide."""
    groups = {}
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream)
        if tuple(next(reader, ())) != FIELDS:
            raise ValueError("Unexpected CSV header")
        for number, row in enumerate(reader, 2):
            if len(row) != len(FIELDS):
                raise ValueError(f"Expected four columns at row {number}")
            name, doc, rev, flag = row
            if not name or not doc or not rev.isdecimal() or int(rev) < 1 or flag not in ("0", "1"):
                raise ValueError(f"Invalid sample row {number}")
            groups.setdefault(name, []).append((doc, int(rev), flag == "1"))
    if not groups:
        raise ValueError("No sample data")
    return groups


def labels(pairs):
    return ", ".join(f"{doc}{rev}" for doc, rev in pairs) or "-"


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 2:
        raise SystemExit("Usage: python3 archive_manifest.py [path-to-teaching-csv]")
    print("scenario      rows  matched  readable  missing  unavailable")
    for name, entries in cases(Path(sys.argv[1]) if len(sys.argv) == 2 else SAMPLE).items():
        result = compare(entries)
        print(f"{name:12}  {result.rows:4}  {result.matches:5}/{len(SIGNED)}"
              f"  {result.readable:6}/{len(SIGNED)}  {labels(result.missing):7}  "
              f"{labels(result.unavailable)}")

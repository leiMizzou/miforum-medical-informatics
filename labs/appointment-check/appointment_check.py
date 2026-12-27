"""Read a synthetic snapshot export. No network, writes, retries or actual appointment handling."""
import argparse
from collections import Counter, defaultdict
import csv
from pathlib import Path
import re


FIELDS = ("case", "signal", "requested_site", "appointment", "site", "revision", "status")
STATES = {"booked": "confirmed", "pending": "pending", "cancelled": "cancelled"}
SITES = {"north", "south"}
EXAMPLE = Path(__file__).with_name("snapshots.csv")


def load(path=EXAMPLE):
    groups = defaultdict(list)
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        if tuple(reader.fieldnames or ()) != FIELDS:
            raise ValueError("Expected the seven columns from snapshots.csv in order")
        for row in reader:
            if None in row or None in row.values() or not re.fullmatch("[A-Z]", row["case"]):
                raise ValueError("Invalid columns or case key on line %d" % reader.line_num)
            groups[row["case"]].append(row)
    if not groups:
        raise ValueError("No cases to check")
    return dict(groups)


def assess(rows):
    """Evaluate one attempt as a whole. Arrival order never establishes the latest version."""
    if not rows or len({(r["case"], r["signal"], r["requested_site"]) for r in rows}) != 1:
        raise ValueError("An attempt must have one case, signal and requested site")
    request = rows[0]
    if request["signal"] not in {"slot_displayed", "request_id", "timeout", "reminder"}:
        raise ValueError("Unknown screen signal")
    if request["requested_site"] not in SITES:
        raise ValueError("Unknown requested site")

    snapshots = set()
    for row in rows:
        key, site, version, status = (row[k] for k in FIELDS[3:])
        if not any((key, site, version, status)):
            if len(rows) != 1:
                raise ValueError("A missing readback is represented by one row only")
            return "slot_only" if request["signal"] == "slot_displayed" else "unknown"
        if (not re.fullmatch("[a-z][0-9]+", key) or site not in SITES
                or not re.fullmatch("[1-9][0-9]{0,8}", version) or status not in STATES):
            raise ValueError("Incomplete or unsupported snapshot")
        snapshots.add((key, site, int(version), status))

    if len({item[0] for item in snapshots}) != 1:
        return "review"
    last = max(item[2] for item in snapshots)
    newest = [item for item in snapshots if item[2] == last]
    if len(newest) != 1 or newest[0][1] != request["requested_site"]:
        return "review"
    return STATES[newest[0][3]]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", metavar="A", help="Show only one letter from the example")
    parser.add_argument("--reverse", action="store_true", help="Reverse the rows within each case before checking")
    args = parser.parse_args()
    try:
        cases = load()
        if args.case is not None:
            if args.case not in cases:
                parser.error("Unknown case")
            cases = {args.case: cases[args.case]}
        results = {k: assess(rows[::-1] if args.reverse else rows) for k, rows in sorted(cases.items())}
    except (OSError, csv.Error, ValueError) as exc:
        parser.error(str(exc))
    for key, outcome in results.items():
        print(key, outcome, sep="  ")
    counts = Counter(results.values())
    print(f"Confirmed cases = {counts['confirmed']}/{len(results)}. Review = {counts['review']}.")


if __name__ == "__main__":
    main()

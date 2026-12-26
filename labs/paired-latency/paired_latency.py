"""One click, two deadlines. This exercise uses synthetic data only, in milliseconds."""

import argparse
import csv
import re
import sys

HEADER = ("click_id", "first_char_ms", "draft_ms")
FIRST_MS, DRAFT_MS = 2_000, 12_000
N = 100


def simulate(overlap):
    """Change only which requests miss both targets. Return 100 paired trials."""
    if type(overlap) is not int or not 0 <= overlap <= 5:
        raise ValueError("Expected an integer between 0 and 5.")
    return [
        (i, 2500 if i <= 5 else 2000, 13000 if 6 - overlap <= i <= 10 - overlap else 12000)
        for i in range(1, N + 1)
    ]


def read_csv(stream):
    """Read only the three integer columns of this exercise, never discard a bad row."""
    reader = csv.reader(stream, strict=True)
    if tuple(next(reader, ())) != HEADER:
        raise ValueError("Expected click_id,first_char_ms,draft_ms.")
    rows = []
    for fields in reader:
        if len(rows) == N or len(fields) != 3 or any(not re.fullmatch(r"[0-9]{1,9}", v) for v in fields):
            raise ValueError("Expected 100 rows of three non-negative integers.")
        rows.append(tuple(map(int, fields)))
    return rows


def score(rows):
    """Count a click as passing only when that very click meets both targets."""
    if len(rows) != N or {i for i, _, _ in rows} != set(range(1, N + 1)):
        raise ValueError("Use each click_id from 1 to 100 exactly once.")
    if any(not 0 <= first <= draft for _, first, draft in rows):
        raise ValueError("Expected 0 <= first_char_ms <= draft_ms.")
    slow_first = {i for i, first, _ in rows if first > FIRST_MS}
    slow_draft = {i for i, _, draft in rows if draft > DRAFT_MS}
    return {
        "first_on_time": N - len(slow_first),
        "draft_on_time": N - len(slow_draft),
        "late_on_both": len(slow_first & slow_draft),
        "on_time_for_both": N - len(slow_first | slow_draft),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--overlap", type=int, choices=range(6), help="how many clicks miss both deadlines (default 3)")
    source.add_argument("--csv", metavar="PATH", help="check a CSV downloaded from the exercise")
    parser.add_argument("--export", action="store_true", help="write the simulated CSV to standard output")
    args = parser.parse_args()
    if args.csv is not None and args.export:
        parser.error("Choose either --csv or --export.")
    try:
        if args.csv is not None:
            with open(args.csv, newline="", encoding="utf-8-sig") as stream:
                rows = read_csv(stream)
        else:
            rows = simulate(3 if args.overlap is None else args.overlap)
        counts = score(rows)
    except (ValueError, OSError, csv.Error) as error:
        parser.error("Cannot read the exercise. Check the path, header, IDs and times. " +
                     (str(error) if type(error) is ValueError else ""))
    if args.export:
        writer = csv.writer(sys.stdout, lineterminator="\n")
        writer.writerow(HEADER)
        writer.writerows(rows)
    else:
        for name, count in counts.items():
            print(f"{name} = {count} / {N}")
        result = "PASS" if counts["on_time_for_both"] >= 95 else "BELOW TARGET"
        print(f"Joint target (at least 95 of 100) = {result}")


if __name__ == "__main__":
    main()

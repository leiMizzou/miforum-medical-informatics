"""Reproduce a synthetic MiForum exercise. Python 3.8+ and the standard library only."""
import argparse
import csv
import sys
from collections import Counter
from fractions import Fraction
from pathlib import Path

FIELDS = ("case_id", "reference_version", "reference_marker", "response",
          "cited_version", "copied_marker")
VERSIONS = ("v1", "v2")
MARKERS = ("A", "B")


def example():
    """One possible set of rows for the published counts. No patient data."""
    for n in range(1, 101):
        version = "v1" if n <= 90 else "v2"
        marker = "A" if n % 2 else "B"
        if n >= 99:
            yield (n, version, marker, "abstain", "", "")
        else:
            wrong = n in (88, 89, 90, 97, 98)
            copied = ("B" if marker == "A" else "A") if wrong else marker
            cited = "v1" if 94 <= n <= 96 else version
            yield (n, version, marker, "answer", cited, copied)


def outcome(reference, expected, response, cited, copied):
    if reference not in VERSIONS or expected not in MARKERS:
        raise ValueError("Invalid reference")
    if response == "abstain" and not cited and not copied:
        return "abstain"
    if response != "answer" or cited not in VERSIONS or copied not in MARKERS:
        raise ValueError("Invalid response or missing fields")
    if cited != reference:
        return "version"
    return "pass" if copied == expected else "marker"


def read_groups(stream):
    reader = csv.reader(stream, strict=True)
    if tuple(next(reader, ())) != FIELDS:
        raise ValueError("Expected the six example columns in order")
    groups = {v: Counter() for v in VERSIONS}
    seen = set()
    for row in reader:
        if len(row) != len(FIELDS):
            raise ValueError("Wrong column count on line %s" % reader.line_num)
        key, reference, expected, response, cited, copied = row
        if not (key.isascii() and key.isdigit()) or int(key) < 1 or int(key) in seen:
            raise ValueError("Missing, invalid or repeated case ID on line %s" % reader.line_num)
        seen.add(int(key))
        verdict = outcome(reference, expected, response, cited, copied)
        # A stale citation must stay in the amended group.
        groups[reference][verdict] += 1
    if not all(groups.values()):
        raise ValueError("Both groups must have observations")
    return groups


def rate(n, d):
    return f"{n}/{d} ({100*n/d:.1f}%)" if d else "not defined (0 answers)"


def line(title, counts):
    n = sum(counts.values())
    answered = n - counts["abstain"]
    return (f'{title} | passed {rate(counts["pass"], n)}, coverage {rate(answered, n)}, '
            f'passed among answers {rate(counts["pass"], answered)}, '
            f'version mismatch {counts["version"]}, other marker mismatch {counts["marker"]}, '
            f'abstained {counts["abstain"]}')


def weighted(groups, amended_percent):
    """Keep within-group rates fixed and change just the group mix."""
    if not 0 <= amended_percent <= 100:
        raise ValueError("Choose a percentage from 0 to 100")
    ordinary, amended = (Fraction(groups[v]["pass"], sum(groups[v].values())) for v in VERSIONS)
    return ((100 - amended_percent) * ordinary + amended_percent * amended) / 100


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--export", action="store_true", help="print the synthetic CSV and exit")
    parser.add_argument("--csv", type=Path, default=Path(__file__).with_name("example.csv"))
    parser.add_argument("--amended-percent", type=int, default=50, help="hypothetical amended share, 0–100")
    args = parser.parse_args()
    if args.export:
        writer = csv.writer(sys.stdout, lineterminator="\n")
        writer.writerow(FIELDS)
        writer.writerows(example())
        return
    try:
        with args.csv.open(encoding="utf-8-sig", newline="") as stream:
            groups = read_groups(stream)
        estimate = weighted(groups, args.amended_percent)
    except (ValueError, OSError, csv.Error) as exc:
        parser.error(str(exc))
    print(line("Ordinary", groups["v1"]))
    print(line("Amended", groups["v2"]))
    print(line("All", groups["v1"] + groups["v2"]))
    print(f"With {args.amended_percent}% amended | {100 * float(estimate):.1f}% (hypothetical)")


if __name__ == "__main__":
    main()

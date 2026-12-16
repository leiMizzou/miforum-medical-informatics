"""Compare synthetic report versions. Python 3.8+, standard library only."""
import csv
from pathlib import Path


def check(latest, supplied, cited):
    """Test the input before attributing a mismatch to the summary."""
    if not all(v and v.strip() for v in (latest, supplied, cited)):
        raise ValueError("Each version is required")
    if supplied != latest:
        return "stale-input"
    if cited != supplied:
        return "check-citation"
    return "match"


def main():
    path = Path(__file__).with_name("report-version-lab.csv")
    with path.open(encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.DictReader(stream))
    if not rows:
        raise ValueError("No exercises found")
    failures = 0
    for n, row in enumerate(rows, 1):
        result = check(row["latest"], row["input"], row["cited"])
        print(n, row["time"], result)
        if row["expected"] != result:
            print("  Expected", row["expected"])
            failures += 1
    if failures:
        raise SystemExit(f"{failures} unexpected result(s)")
    print("Version checks passed. Review the text separately.")


if __name__ == "__main__":
    main()

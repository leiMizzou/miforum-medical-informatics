"""Resolve local relative Observation references in the synthetic learning file."""
import argparse
import json
from pathlib import Path


def check(resources):
    reports = [r for r in resources if r["resourceType"] == "DiagnosticReport"]
    if len(reports) != 1:
        raise ValueError("Expected exactly one DiagnosticReport")
    observations = {}
    for row in resources:
        if row["resourceType"] == "Observation":
            ref = "Observation/" + row["id"]
            if ref in observations:
                raise ValueError("Duplicate resource " + ref)
            observations[ref] = row

    complete = True
    for item in reports[0]["result"]:
        ref = item["reference"]
        if ref not in observations:
            print("MISSING", ref)
            complete = False
        else:
            print(ref, "->", observations[ref]["valueString"])
    return complete


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        resources = json.loads(args.file.read_text(encoding="utf-8"))
        complete = check(resources)
    except (OSError, ValueError, KeyError, TypeError) as err:
        parser.exit(2, f"Invalid exercise file: {err}\n")
    raise SystemExit(0 if complete else 1)

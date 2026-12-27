"""A two-message exercise. Only synthetic responses, no patient records."""
import csv
from pathlib import Path

SENT = {"M1": "R1", "M2": "R2"}
CODES = {"ok", "fatal-error", "transient-error"}
FIELDS = ["scenario", "time", "identifier", "code"]


def summarize(pairs):
    """Score the distinct outbound IDs, within one independent run."""
    answered = set()
    succeeded = set()
    for key, code in pairs:
        if key not in SENT or code not in CODES:
            raise ValueError("Unknown outbound ID or response code")
        answered.add(key)
        if code == "ok":
            succeeded.add(key)
    return (f"{len(answered)}/{len(SENT)}", f"{len(succeeded)}/{len(SENT)}", "unknown")


def load(path):
    """Validate this fixed, two-event experiment before comparing scenarios."""
    cases = {k: {} for k in "ABC"}
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != FIELDS:
            raise ValueError("Unexpected CSV header")
        for row in reader:
            key, time = row["scenario"], row["time"]
            if (None in row or key not in cases or time not in {"09:02", "09:12"}
                    or time in cases[key]):
                raise ValueError("Extra field, unknown case or invalid time slot")
            cases[key][time] = (row["identifier"], row["code"])
    for responses in cases.values():
        if responses.get("09:02") != ("M1", "ok") or "09:12" not in responses:
            raise ValueError("Keep the first response fixed and provide both responses")
        summarize(responses.values())
    return cases


def main():
    cases = load(Path(__file__).with_name("responses.csv"))
    print("case | 09:12 response | answered | successful | R2 read")
    for label, events in cases.items():
        print(" | ".join((label, " ".join(events["09:12"]), *summarize(events.values()))))


if __name__ == "__main__":
    main()

"""Check small fictional attachment payloads against a source inventory. Python 3.8+."""
import csv
from pathlib import Path
from typing import NamedTuple

HERE = Path(__file__).resolve().parent
STAGES = ("received", "repaired", "swapped")
MISSING = "-"


class Counts(NamedTuple):
    total: int
    nonempty: int
    equal_size: int
    matched: int
    missing: tuple
    empty: tuple
    wrong: tuple


def load(path, fields):
    """Use stable keys. A repeated key must never overwrite its first occurrence."""
    rows = {}
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f, strict=True)
        if reader.fieldnames != ["record", "attachment", *fields]:
            raise ValueError("Unexpected header")
        for row in reader:
            if None in row or None in row.values():
                raise ValueError("Wrong number of columns")
            key = row["record"], row["attachment"]
            if not all(s and s.strip() == s for s in key) or key in rows:
                raise ValueError("Blank, padded or repeated key")
            rows[key] = {field: row[field] for field in fields}
    return rows


def check(expected, observed, stage):
    """The text in a payload cell is the entire simulated file, encoded as UTF-8."""
    if not expected or stage not in STAGES:
        raise ValueError("Need a source inventory and a known stage")
    if observed.keys() - expected.keys():
        raise ValueError("Unexpected record and attachment pair")
    missing, empty, wrong = [], [], []
    nonempty = equal_size = matched = 0
    for key, row in sorted(expected.items()):
        original = row["source"]
        if original in ("", MISSING):
            raise ValueError("Source content required")
        data = observed[key][stage] if key in observed else MISSING
        if data == MISSING:
            missing.append(key)
        elif data == "":
            empty.append(key)
        else:
            nonempty += 1
            equal_size += len(data.encode("utf-8")) == len(original.encode("utf-8"))
            if data == original:
                matched += 1
            else:
                wrong.append(key)
    return Counts(len(expected), nonempty, equal_size, matched,
                  tuple(missing), tuple(empty), tuple(wrong))


def results():
    expected = load(HERE / "manifest.csv", ("source",))
    actual = load(HERE / "observed.csv", STAGES)
    return {stage: check(expected, actual, stage) for stage in STAGES}


if __name__ == "__main__":
    print("stage | nonempty | same size | matched | exceptions")
    for label, item in results().items():
        failed = []
        for cause in ("missing", "empty", "wrong"):
            for record, attachment in getattr(item, cause):
                failed.append(f"{record}/{attachment} {cause}")
        ratios = [f"{n}/{item.total}" for n in (item.nonempty, item.equal_size, item.matched)]
        print(" | ".join([label, *ratios, ", ".join(failed) or "-"]))

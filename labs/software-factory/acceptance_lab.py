"""Three synthetic acceptance exercises. Python 3.8+, standard library only.
Run with python3 acceptance_lab.py. No input files, writes or network access.
"""
from unicodedata import normalize


def locations():
    # Same fixture key throughout one test. Old and new tests are isolated.
    old = {"id": "demo", "place": "南楼"}
    new = {"id": "demo", "location": "南楼"}

    def reopen(row):
        return row.get("location", "")

    def export(row):
        return row.get("place", "")

    return reopen(new), export(old), export(new), reopen(old)


def compatible_location(row):
    # The exercise declares both fields synonyms. Never choose on a conflict.
    values = {row[key] for key in ("place", "location") if key in row}
    if len(values) != 1 or not all(values):
        return "review"
    return values.pop()


# These expectations come from the stated exercise contract.
CASES = (
    ("basic", "甲乙", True),
    ("too long", "甲乙丙", False),
    ("precomposed", "\u00e9乙", True),
    ("supplementary", "甲\U00020bb7", True),
    ("decomposed", "e\u0301乙", True),
)


def mismatches(rule, cases):
    return [key for key, text, expected in cases if rule(text) != expected]


def legacy(text):
    return len(text.encode("utf-16-le")) // 2 <= 2


def candidate(text):
    return len(normalize("NFC", text)) <= 2


def handoff(expected, observation):
    # The service in this exercise associates one unique key with each write.
    # A match still leaves the reopen and export checks to do.
    if observation is None or observation.get("operation") != expected["operation"]:
        return "unknown"
    if observation != expected:
        return "review"
    return "check_reopen_and_export"


def check(label, actual, expected):
    if actual != expected:
        raise AssertionError((label, actual, expected))
    print(label, actual)


def main():
    check("01 reopen(new), export(old), export(new), reopen(old)",
          locations(), ("南楼", "南楼", "", ""))
    rows = ({"place": "南楼"}, {"location": "南楼"},
            {"place": "南楼", "location": "北楼"}, {})
    check("01 compatible", [compatible_location(row) for row in rows],
          ["南楼", "南楼", "review", "review"])
    check("02 legacy 3/3", mismatches(legacy, CASES[:3]), [])
    check("02 legacy 3/5", mismatches(legacy, CASES), ["supplementary", "decomposed"])
    check("02 candidate 5/5", mismatches(candidate, CASES), [])
    wanted = {"operation": "example-2", "id": "demo", "location": "南楼"}
    observed = (None, dict(wanted, operation="example-1"),
                dict(wanted, location="北楼"), wanted.copy())
    check("03 no result, earlier write, conflict, match",
          [handoff(wanted, item) for item in observed],
          ["unknown", "unknown", "review", "check_reopen_and_export"])


if __name__ == "__main__":
    main()

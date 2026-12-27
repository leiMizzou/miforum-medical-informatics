"""Small, independent exercises in interpreting synthetic hospital IT records.

Run python3 review.py [case-name] next to the data directory. Each output
row is one observation, not an additional patient, order or report.
"""
import argparse
from collections import Counter
from decimal import Decimal
import json
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data"
UNKNOWN = "—"


def fraction(n, total):
    return f"{n}/{total}" if total else UNKNOWN


def alerts(d):
    rows = []
    for cutoff in d["cutoffs"]:
        counts = Counter()
        for at, report, shift, event in d["events"]:
            if report != d["report"] or at > cutoff:
                continue
            if event == "accepted" and at < d["shift_start"]:
                continue
            counts[shift, event] += 1
        rows.append((cutoff, counts["A", "opened"], counts["B", "accepted"],
                     sum(n for (_, kind), n in counts.items() if kind == "completed")))
    return rows


def addendum(d):
    def snapshot(when, drop=None):
        docs = [row for row in d["documents"] if row["written"] <= when]
        originals = {doc["id"] for doc in docs if doc["type"] == "original"}
        notes = [doc for doc in docs if doc["type"] == "addendum"]
        linked = sum(x["id"] != drop and x.get("parent") in originals for x in notes)
        return len(docs), len(notes), fraction(linked, len(notes))

    first, later = d["snapshots"]
    return [snapshot(first), snapshot(later), snapshot(later, d["remove_parent_from"])]


def procurement(d):
    lots = set(d["lots"])

    def counts(docs):
        def coverage(kind):
            seen = {lot for label, ids in docs if label == kind for lot in ids}
            return fraction(len(seen & lots), len(lots))

        return len(docs), coverage("contract"), coverage("inventory"), coverage("go_live_date")

    return [counts(d["documents"]), counts(d["documents"] + [d["extra"]])]


def cancellations(d):
    expected = set(d["tasks"])
    rows = []
    for batch in d["batches"]:
        seen = [task for order, task, state in batch
                if order == d["order"] and state == "cancelled" and task in expected]
        proven = set(seen)
        pending = [task for task in d["tasks"] if task not in proven]
        rows.append((" + ".join(seen) or UNKNOWN, len(batch),
                     fraction(len(proven), len(expected)), " + ".join(pending) or UNKNOWN))
    return rows


def export(d):
    # Presence of an embedded body is our deliberately narrow offline test.
    expected = set(d["expected"])
    bodies = set(d["embedded"]) & expected
    links = set(d["external_only"]) & expected
    moved = d["replace_body_with_link"]
    if not expected or bodies & links or moved not in bodies:
        raise ValueError("Need distinct body/link groups and a body to replace")

    def examine(local, remote):
        n = len(expected)
        return (len(remote), fraction(len(local), n), fraction(len(local | remote), n),
                f"{100 * len(local) / n:g}%")

    return [examine(bodies, links), examine(bodies - {moved}, links | {moved})]


def local_codes(d):
    dictionary = {(site, code): label for site, code, label in d["dictionary"]}
    if len(dictionary) != len(d["dictionary"]):
        raise ValueError("More than one definition in a code system")

    def classify(reports):
        counts = Counter()
        for site, code, n in reports:
            target = dictionary.get((site, code)) if site else None
            counts[target] += n
        total = sum(counts.values())
        return fraction(total - counts[None], total), counts["A"], counts["B"], counts[None]

    return [classify(d["reports"]), classify(d["reports"] + [d["extra"]])]


def models(d):
    agree = d["agree_yes"] + d["agree_no"]
    total = agree + d["disagree"]
    checked, supported = d["agreements_checked"], d["agreements_supported"]
    if not 0 <= supported <= checked <= agree <= total or d["extra_unverified_agreements"] < 0:
        raise ValueError("Source counts and agreement counts do not reconcile")
    # The extra item has no source. It affects agreement but not verified accuracy.
    return [(fraction(agree + extra, total + extra), fraction(supported, checked),
             checked - supported, agree + extra - checked)
            for extra in (0, d["extra_unverified_agreements"])]


def identifiers(d):
    # Temporary and final identifiers are distinct. Only the encounter is shared.
    temp = d["temporary"]
    arrivals = d["returned"]
    index = {}
    for encounter, final in [*arrivals, d["contact_only"]]:
        if not encounter:
            continue
        if encounter in index:
            raise ValueError("Ambiguous final identifier")
        index[encounter] = final
    if len(temp) != 2 or len(arrivals) != len(temp):
        raise ValueError("This two-row example needs two complete arrivals")

    def score(pairs):
        matches = sum(encounter == key and value == index.get(key)
                      for (encounter, _), (key, value) in zip(temp, pairs))
        return pairs[0][1], pairs[1][1], fraction(matches, len(temp))

    keyed = [(key, index.get(key, UNKNOWN)) for key, _ in temp]
    return [score(arrivals), score(keyed)]


def replacements(d):
    valid = {d["original"], d["replacement"]}
    notifications = sorted(d["notifications"])
    if len(notifications) != 2:
        raise ValueError("Expected the 09:06 and 09:07 notifications")

    def matched(remove_at=None):
        targets = [key if at != remove_at and key in valid else UNKNOWN
                   for at, key, _ in notifications]
        pending = targets.count(UNKNOWN)
        return (*targets, fraction(len(targets) - pending, len(targets)))

    return [matched(), matched(d["drop_id_at"])]


def clocks(d):
    # One transaction, constant offset. Both one-way transit times are nonnegative.
    if not d["send_id"] or d["send_id"] != d["ack_id"]:
        raise ValueError("Cannot pair the acknowledgement with the send")
    start, received, replied = d["send_s"], d["receive_b_s"], d["reply_b_s"]
    elapsed = d["write_b_s"] - received
    if received > replied or elapsed < 0:
        raise ValueError("B events out of order")
    rows = []
    for end in d["ack_s"]:
        lower, upper = replied - end, received - start
        if lower > upper:
            raise ValueError("Inconsistent timing")
        rows.append((end - start, lower, upper, elapsed))
    return rows


def schedule(d):
    slots = set(d["planned"])

    def inspect(tasks):
        pending = [(order, slot) for order, slot, state in tasks if state == "pending"]
        if any(slot not in slots for _, slot in pending):
            raise ValueError("Unexpected time in schedule")
        return len(slots), len(pending), len(pending) - len(set(pending))

    return [inspect(d["tasks"]), inspect(d["tasks"] + [d["extra"]])]


def units(d):
    # These two mass concentrations are the whole conversion table for this lab.
    factors = {"g/L": 1000, "mg/L": 1}

    def compare(drop=None):
        values = []
        for index, (item, method, value, unit) in enumerate(d["rows"], 1):
            if (index == drop or not method or method != d["required_method"]
                    or item != d["item"] or unit not in factors):
                values.append(UNKNOWN)
            else:
                values.append(str(Decimal(str(value)) * factors[unit]))
        return values[0], values[1], fraction(len(values) - values.count(UNKNOWN), len(values))

    return [compare(), compare(d["remove_unit_from_row"])]


# The language-specific captions for these same rows are in the three guides.
CASES = {
    "alert-ownership": (alerts, "cutoff | A opens | B accepts | completions"),
    "archive-addendum": (addendum, "documents | addenda | linked"),
    "award-evidence": (procurement, "documents | contract | inventory | start date"),
    "cancel-in-flight": (cancellations, "confirmed IDs | messages | covered | pending"),
    "export-readability": (export, "links only | offline | online | offline %"),
    "local-code-collision": (local_codes, "mapped | A | B | unresolved"),
    "model-review": (models, "agree | supported | shared errors | unverified"),
    "newborn-identifiers": (identifiers, "T1 | T2 | correct"),
    "order-replacement": (replacements, "09:06 | 09:07 | matched"),
    "partner-handoff": (clocks, "round trip | min offset | max offset | B write delay (seconds)"),
    "standing-order": (schedule, "planned slots | pending rows | extra rows"),
    "unit-equivalence": (units, "row 1 mg/L | row 2 mg/L | comparable"),
}


def fixture(name):
    if name not in CASES:
        raise KeyError(name)
    return json.loads((DATA / (name + ".json")).read_text(encoding="utf-8"))


def run(name):
    compute, _ = CASES[name]
    return [[str(value) for value in row] for row in compute(fixture(name))]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", nargs="?", choices=sorted(CASES))
    selected = parser.parse_args().case
    for key in [selected] if selected else sorted(CASES):
        print(f"[{key}]")
        print(CASES[key][1])
        for row in run(key):
            print(" | ".join(row))
        print()

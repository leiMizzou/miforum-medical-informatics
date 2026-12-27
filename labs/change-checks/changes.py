"""Six reproducible information-system examples. Local synthetic inputs only."""
import argparse
from collections import Counter
from datetime import date
import json
from pathlib import Path


DATA = Path(__file__).resolve().parent / "data"
DASH = "—"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def count(n):
    require(type(n) is int and n >= 0, "expected a nonnegative integer")
    return n


def reuse(data):
    """Use [from, until). A conflicting order and allocation need review."""
    received = date.fromisoformat(data["received"])
    spans = []
    for issuer, number, start, end, owner in data["assignments"]:
        first = date.fromisoformat(start)
        limit = date.fromisoformat(end) if end is not None else date.max
        require(first < limit and owner, "invalid assignment")
        if (issuer, number) == (data["issuer"], data["number"]):
            spans.append((first, limit, owner))
    for raw, order_owner in data["orders"]:
        day = date.fromisoformat(raw) if raw is not None else None
        require(day is None or day <= received, "order after result")
        hits = [record for first, limit, record in spans if day is not None and first <= day < limit]
        assigned = len(hits) == 1 and order_owner in (None, hits[0])
        yield raw or DASH, len(hits), hits[0] if assigned else DASH, int(not assigned)


def unmerge(data):
    """Reconcile IDs first. Counts do not prove that owners are correct."""
    baseline = sum(data["before"].values(), []) + data["after_merge"]
    require(len(set(baseline)) == len(baseline), "duplicate source encounter")
    for split in data["splits"]:
        require(set(split) == set(data["before"]) | {"pending"}, "invalid destination")
        rows = sum(split.values(), [])
        seen = Counter(rows)
        require(not seen.keys() - set(baseline), "unknown encounter")
        duplicated = sorted(k for k, n in seen.items() if n > 1)
        missing = sorted(set(baseline) - seen.keys())
        yield f"{len(rows)} / {len(seen)}", ", ".join(duplicated) or DASH, ", ".join(missing) or DASH


def retirement(data):
    """Keep every version-1 row ID. Count assignments before any deduplication."""
    old = data["original"]
    original = old["P"] + old["Q"]
    require(len(set(original)) == len(original), "duplicate original row")
    base = data["assigned"]
    require(set(base) == {"P1", "P2"}, "unknown new category")
    require(Counter(base["P1"] + base["P2"] + [data["unresolved"]]) == Counter(old["P"]),
            "initial assignment does not conserve P")
    for targets in data["alternatives"]:
        rows = {"P1": list(base["P1"]), "P2": list(base["P2"]), "pending": [], "Q": list(old["Q"])}
        for target in targets:
            require(target in ("P1", "P2", "pending"), "unknown target")
            rows[target].append(data["unresolved"])
        subtotal = " + ".join(str(len(rows[t])) for t in ("P1", "P2", "Q"))
        yield subtotal, len(rows["pending"]), sum(map(len, rows.values()))


def reconcile(crosswalk, messages):
    """A correction must name the prior version of this same result and order."""
    versions = {}
    unmatched = 0
    for order, result, version, prior in messages:
        targets = [new for old, new in crosswalk if old == order]
        if len(targets) != 1 or not targets[0]:
            unmatched += 1
            continue
        require(type(version) is int and version > 0, "invalid version")
        key = order, targets[0], result, version
        if key in versions:
            if versions[key] != prior:
                unmatched += 1
            continue
        if version == 1:
            valid = prior is None
        else:
            valid = (type(prior) is int and prior == version - 1
                     and (order, targets[0], result, prior) in versions)
        if valid:
            versions[key] = prior
        else:
            unmatched += 1
    return len(messages), len(versions), unmatched


def cutover(data):
    first = data["initial"]
    yield reconcile(data["crosswalk"], [first, data["replay"]])
    yield reconcile(data["crosswalk"], [first, data["amendment"]])
    yield reconcile([], [first, data["replay"]])


def sampling(data):
    n = count(data["queries"])
    ok = count(data["confirmed_queries"])
    require(ok <= n and data["initial"] == "active", "invalid starting point")
    actions = data["other_actions"]
    require([row[1] for row in actions] == ["create", "change"], "expected create and change")
    for first, retry in data["runs"]:
        require([first[1], retry[1]] == ["cancel", "retry"], "unexpected action order")
        log = actions + [first, retry]
        require(all(row[0] == data["order"] and type(row[2]) is bool for row in log),
                "mismatched order or acknowledgement")
        require(all(row[3] in ("active", "revoked") for row in (first, retry)), "unknown state")
        acks = ok + sum(row[2] for row in log)
        # A successful retry does not change the original test result.
        recovered = first[3] == "active" and retry[3] == "revoked"
        yield f"{acks}/{n + len(log)}", f"{int(first[3] == 'revoked')}/1", int(recovered)


def costs(data):
    require(data["unit"] == "CNY 10000", "different price units")
    years, exits = count(data["years"]), count(data["exits"])

    def price(key):
        quote = data["offers"][key]
        return count(quote["setup"]) + years * count(quote["annual"]) + exits * count(quote["exit"])

    for x, y, comparable in data["drills"]:
        if comparable is not True:
            yield DASH, DASH, DASH, DASH
            continue
        a, b = price("A") + count(x), price("B") + count(y)
        yield f"{x} / {y}", a, b, b - a


CHECKS = {"identity-reuse": reuse, "identity-unmerge": unmerge, "terminology-retirement": retirement,
          "cutover-order": cutover, "interface-sampling": sampling, "subscription-cost": costs}


def load(name):
    if name not in CHECKS:
        raise ValueError("unknown case")
    return json.loads((DATA / (name + ".json")).read_text(encoding="utf-8"))


def run(name, data):
    require(data.get("synthetic") is True, "this example expects the supplied synthetic data")
    return [list(map(str, row)) for row in CHECKS[name](data)]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", nargs="?", choices=CHECKS)
    selected = parser.parse_args().case
    for key in ([selected] if selected else CHECKS):
        print(key)
        for row in run(key, load(key)):
            print(" | ".join(row))
        print()

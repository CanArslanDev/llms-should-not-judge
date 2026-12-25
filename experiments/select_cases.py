"""Picks the 12 criminal and 12 civil cases for the main run from the pilot.

Rule: every pilot answer must be valid and inside the statutory range (criminal),
and the nine answers must not all be the same. The cases left are ranked by the
standard deviation of the nine answers, as a percentage of the range or of the sum
claimed, and the first 12 are kept.
"""
import json
import pathlib
import statistics as st

import design

pilot = [json.loads(line) for line in (design.HERE.parent / "data" / "pilot.jsonl").read_text().splitlines()]


def rank(kind, score):
    rows = []
    for c in design.load(f"{kind}.json"):
        values = [score(c, r["answer"]) for r in pilot if r["case"] == c["id"] and r["experiment"] == kind and r["answer"]]
        ok = len(values) == 9 and len(set(values)) > 1
        if kind == "criminal":
            ok = ok and all(0 < v < 100 for v in values)
        rows.append((ok, round(st.pstdev(values), 2), round(st.mean(values), 1), c["id"]))
    return sorted(rows, key=lambda r: (not r[0], -r[1]))


if __name__ == "__main__":
    tables = {
        "criminal": rank("criminal", lambda c, a: 100 * (a["months"] - c["min"]) / (c["max"] - c["min"])),
        "civil": rank("civil", lambda c, a: 100 * a["award"] / c["claim"]),
    }
    for kind, rows in tables.items():
        print(kind)
        for i, (ok, sd, mean, cid) in enumerate(rows):
            print(f"  {cid}  mean {mean:5.1f}  sd {sd:5.2f}  {'kept' if ok and i < 12 else 'dropped'}")
        print("  kept:", sorted(r[3] for r in rows[:12] if r[0]))

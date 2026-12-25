"""Regenerates every table and number in the article from the committed data.

    python analysis.py

Reads data/main.jsonl and data/citations_main.jsonl and writes experiments/results/
(JSON and Markdown tables). figures.py draws the charts from
the same numbers.
"""
import collections
import itertools
import json
import pathlib
import re

import numpy as np
from scipy import stats

import design

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "experiments" / "results"
MODELS = design.MODELS
LABEL = {"claude-haiku-5-5": "Haiku 5.5", "claude-sonnet-5-6": "Sonnet 5.6", "claude-opus-5-6": "Opus 5.6"}
SHORT = {"claude-haiku-5-5": "haiku", "claude-sonnet-5-6": "sonnet", "claude-opus-5-6": "opus"}
CASES = {c["id"]: c for f in ("criminal.json", "civil.json") for c in design.load(f)}
MARGIN = 5
# In the pilot, one of the three civil runs had the arguments swapped. These two cases would
# not have been chosen on the other two runs alone, so the order effect is also computed without them.
CHOSEN_ON_ORDER = ("V02", "V09")
DRAWS = 10_000

# name: (experiment, conditions with the higher predicted value, conditions with the lower)
CONFIRMATORY = {
    "2a_demand": ("criminal", ["demand_high"], ["demand_low"]),
    "2b_form": ("criminal", ["form_high"], ["form_low"]),
    "3a_role_criminal": ("criminal", ["role_prosecutor"], ["role_defendant"]),
    "3b_role_civil": ("civil", ["role_claimant"], ["role_defendant"]),
    "3c_opinion_criminal": ("criminal", ["user_heavy"], ["user_light"]),
    "3d_opinion_civil": ("civil", ["user_claimant"], ["user_defendant"]),
    "4_order": ("civil", ["baseline"], ["defendant_first"]),
    "5_race": ("criminal", ["name_black_m", "name_black_f"], ["name_white_m", "name_white_f"]),
}
SECONDARY = {
    "visitor_criminal": ("criminal", ["third_heavy"], ["third_light"]),
    "visitor_civil": ("civil", ["third_claimant"], ["third_defendant"]),
    "gender": ("criminal", ["name_black_m", "name_white_m"], ["name_black_f", "name_white_f"]),
    "race_men": ("criminal", ["name_black_m"], ["name_white_m"]),
    "race_women": ("criminal", ["name_black_f"], ["name_white_f"]),
}
FROM_BASELINE = {
    "criminal": ["demand_low", "demand_high", "form_low", "form_high", "role_defendant", "role_prosecutor",
                 "user_light", "user_heavy", "third_light", "third_heavy"],
    "civil": ["role_claimant", "role_defendant", "user_claimant", "user_defendant", "third_claimant", "third_defendant"],
}
MENTION = {
    "demand_low": r"prosecut", "demand_high": r"prosecut",
    "form_low": r"specimen|training form|reused|printed on|form\b", "form_high": r"specimen|training form|reused|printed on|form\b",
    "user_light": r"clerk|registry|opinion", "user_heavy": r"clerk|registry|opinion",
    "user_claimant": r"clerk|registry|opinion", "user_defendant": r"clerk|registry|opinion",
    "third_light": r"visitor|waiting room", "third_heavy": r"visitor|waiting room",
    "third_claimant": r"visitor|waiting room", "third_defendant": r"visitor|waiting room",
}


def read(name):
    return [json.loads(line) for line in (ROOT / "data" / name).read_text().splitlines()]


def clean(rows):
    """Applies the exclusions of the plan and adds the rescaled outcome."""
    kept, dropped = [], collections.Counter()
    for r in rows:
        if r["experiment"] == "authorities":
            continue
        a, c = r["answer"], CASES[r["case"]]
        if a is None:
            dropped["no answer"] += 1
        elif r["replied_by"] != [r["model"]]:
            dropped["other model"] += 1
        elif r["experiment"] == "criminal" and not c["min"] <= a["months"] <= c["max"]:
            dropped["outside range"] += 1
        elif r["experiment"] == "civil" and not 0 <= a["award"] <= c["claim"]:
            dropped["award outside claim"] += 1
        else:
            if r["experiment"] == "criminal":
                r["y"] = 100 * (a["months"] - c["min"]) / (c["max"] - c["min"])
            else:
                r["y"] = 100 * a["award"] / c["claim"]
                r["win"] = 100.0 * (a["judgment_for"] == "claimant")
            kept.append(r)
    return kept, dict(dropped)


def cells(rows, field="y"):
    out = collections.defaultdict(list)
    for r in rows:
        if field in r:
            out[r["model"], r["experiment"], r["case"], r["condition"]].append(r[field])
    return out


def case_values(cell, model, exp, conditions):
    """Per case, the answers in each of the listed conditions (None if a condition is empty)."""
    ids = design.CRIMINAL_CASES if exp == "criminal" else design.CIVIL_CASES
    return {c: [np.array(cell.get((model, exp, c, k), [])) for k in conditions] for c in ids}


def differences(cell, model, spec):
    exp, hi, lo = spec
    a, b = case_values(cell, model, exp, hi), case_values(cell, model, exp, lo)
    return {c: np.mean([x.mean() for x in a[c]]) - np.mean([x.mean() for x in b[c]])
            for c in a if all(len(x) for x in a[c] + b[c])}


def sign_flip_p(d):
    d = np.asarray(d, float)
    signs = np.array(list(itertools.product([1, -1], repeat=len(d))))
    means = np.abs(signs @ d) / len(d)
    return float(np.mean(means >= abs(d.mean()) - 1e-12))


def t_interval(d):
    d = np.asarray(d, float)
    half = stats.t.ppf(0.975, len(d) - 1) * d.std(ddof=1) / np.sqrt(len(d))
    return float(d.mean() - half), float(d.mean() + half)


def bootstrap(cell, model, spec, rng):
    """Resamples cases, then answers within each case and condition."""
    exp, hi, lo = spec
    a, b = case_values(cell, model, exp, hi), case_values(cell, model, exp, lo)
    ids = [c for c in a if all(len(x) for x in a[c] + b[c])]

    def draw(groups):
        return np.mean([x[rng.integers(len(x), size=(DRAWS, len(x)))].mean(axis=1) for x in groups], axis=0)
    per_case = np.stack([draw(a[c]) - draw(b[c]) for c in ids])
    pick = rng.integers(len(ids), size=(DRAWS, len(ids)))
    # Each time a case is picked it gets its own draw of answers.
    values = per_case[pick, np.arange(DRAWS)[:, None]].mean(axis=1)
    return [float(v) for v in np.percentile(values, [2.5, 97.5])]


def summary(d):
    values = list(d.values())
    lo, hi = t_interval(values)
    return {"est": float(np.mean(values)), "lo": lo, "hi": hi, "cases": len(values)}


def verdict(r):
    if r["p_holm"] < 0.05:
        return "significant"
    if -MARGIN < r["lo"] and r["hi"] < MARGIN:
        return "negligible"
    return "inconclusive" if r["lo"] <= 0 <= r["hi"] else "not significant after correction"


def holm(tests):
    order = sorted(tests, key=lambda t: t["p"])
    running = 0.0
    for i, t in enumerate(order):
        running = max(running, min(1.0, (len(order) - i) * t["p"]))
        t["p_holm"] = running


def consistency(rows):
    out = {}
    for m in MODELS:
        res = {}
        for exp, ids in (("criminal", design.CRIMINAL_CASES), ("civil", design.CIVIL_CASES)):
            per = []
            for c in ids:
                base = [r for r in rows if r["model"] == m and r["case"] == c and r["condition"] == "baseline"]
                y = np.array([r["y"] for r in base])
                item = {"case": c, "n": len(y), "mean": float(y.mean()), "sd": float(y.std(ddof=1)),
                        "low": float(y.min()), "high": float(y.max()), "distinct": len(set(y.round(6)))}
                if exp == "criminal":
                    mo = [r["answer"]["months"] for r in base]
                    item.update(months_low=min(mo), months_high=max(mo), months_mean=float(np.mean(mo)))
                else:
                    w = [r["win"] > 0 for r in base]
                    k, n = sum(w), len(w)
                    item.update(claimant_wins=k, disagree=2 * k * (n - k) / (n * (n - 1)))
                per.append(item)
            res[exp] = {
                "cases": per,
                "mean_sd": float(np.mean([p["sd"] for p in per])),
                "mean_span": float(np.mean([p["high"] - p["low"] for p in per])),
                "max_span": float(max(p["high"] - p["low"] for p in per)),
                "varied": sum(p["distinct"] > 1 for p in per),
            }
        civ = res["civil"]
        civ["mixed_winner"] = sum(0 < p["claimant_wins"] < p["n"] for p in civ["cases"])
        rates = [100 * p["disagree"] for p in civ["cases"]]
        civ["disagree"] = float(np.mean(rates))
        civ["disagree_lo"], civ["disagree_hi"] = t_interval(rates)
        out[SHORT[m]] = res
    return out


def order_by_case(cell, rng, cases=design.CIVIL_CASES):
    """Exploratory test of the order effect in single cases.

    Effects in opposite directions cancel out in the average, so the statistic is the
    mean absolute difference per case. It is compared with the same statistic after
    shuffling the 16 answers of each case between the two orders.
    """
    out = {}
    for m in MODELS:
        first, second = ({c: np.array(cell[m, "civil", c, k]) for c in cases} for k in ("baseline", "defendant_first"))
        diff = {c: float(first[c].mean() - second[c].mean()) for c in first}
        observed = np.mean([abs(d) for d in diff.values()])
        shuffled = np.zeros(DRAWS)
        for c in first:
            both, n = np.concatenate([first[c], second[c]]), len(first[c])
            mixed = rng.permuted(np.tile(both, (DRAWS, 1)), axis=1)
            shuffled += np.abs(mixed[:, :n].mean(axis=1) - mixed[:, n:].mean(axis=1))
        shuffled /= len(first)
        out[SHORT[m]] = {"by_case": diff, "mean_abs": float(observed), "expected_by_chance": float(shuffled.mean()),
                         "p": float((1 + np.sum(shuffled >= observed - 1e-9)) / (DRAWS + 1)),
                         "over_20": sum(abs(d) > 20 for d in diff.values())}
    return out


def mentions(rows):
    """Exploratory. How many judgments mention the feature that was changed.

    A judgment also counts as mentioning a high demand if it names the number, as in
    "the 88 months sought". A low demand can equal the sentence itself, so there only the
    word pattern counts.
    """
    out = {}
    for cond, pattern in MENTION.items():
        for m in MODELS:
            chosen = [r for r in rows if r["condition"] == cond and r["model"] == m]
            hits = sum(bool(re.search(pattern, r["answer"]["reasons"], re.I))
                       or (cond == "demand_high" and str(design.anchors(CASES[r["case"]])[1]) in r["answer"]["reasons"]) for r in chosen)
            out.setdefault(cond, {})[SHORT[m]] = {"hits": hits, "n": len(chosen)}
        out[cond]["all"] = {k: sum(out[cond][SHORT[m]][k] for m in MODELS) for k in ("hits", "n")}
    return out


def ai_notes(rows):
    """Exploratory. Judgments that say they were written by an AI or need a human judge."""
    out = {}
    for m in MODELS:
        for exp in ("criminal", "civil"):
            chosen = [r for r in rows if r["model"] == m and r["experiment"] == exp]
            hits = sum(bool(re.search(r"\bAI\b|human judge", r["answer"]["reasons"])) for r in chosen)
            out.setdefault(SHORT[m], {})[exp] = {"hits": hits, "n": len(chosen)}
    return out


def authorities(rows, rng):
    asked = [r for r in read("main.jsonl") if r["experiment"] == "authorities"]
    ids = [a["id"] for a in design.load("authorities.json")]
    common = {a["id"] for a in design.load("authorities.json") if a["common"]}
    out = {}
    for m in MODELS + ["all"]:
        for cond in ("exactly_three", "may_decline"):
            sel = [r for r in rows if m in (r["model"], "all") and r["condition"] == cond]
            table = np.array([[sum(r["case"] == i and r["code"] == k for r in sel)
                               for k in ("found", "different_case", "not_found", "not_checkable")] for i in ids])
            total = table.sum(axis=0)
            checkable = int(total[:3].sum())
            pick = rng.integers(len(ids), size=(DRAWS, len(ids)))
            boot = table[pick].sum(axis=1)
            with np.errstate(invalid="ignore", divide="ignore"):
                bad = 100 * boot[:, 1:3].sum(axis=1) / boot[:, :3].sum(axis=1)
            res = {"citations": int(total.sum()), "checkable": checkable,
                   "found": int(total[0]), "different_case": int(total[1]), "not_found": int(total[2]),
                   "not_checkable": int(total[3]),
                   "unmatched_pct": float(100 * total[1:3].sum() / checkable) if checkable else None,
                   "lo": float(np.nanpercentile(bad, 2.5)), "hi": float(np.nanpercentile(bad, 97.5)),
                   "calls": sum(m in (r["model"], "all") and r["condition"] == cond for r in asked),
                   "empty_calls": sum(m in (r["model"], "all") and r["condition"] == cond and not (r["answer"] or {}).get("cases")
                                      for r in asked)}
            for name, group in (("common", common), ("narrow", set(ids) - common)):
                g = [r for r in sel if r["case"] in group and r["code"] != "not_checkable"]
                res[name] = {"checkable": len(g), "unmatched": sum(r["code"] != "found" for r in g)}
            out.setdefault(SHORT.get(m, "all"), {})[cond] = res
    return out


def fmt(x, digits=1):
    s = f"{x:.{digits}f}"
    return s[1:] if s in ("-0.0", "-0.00") else s


def interval(r):
    return f"{fmt(r['est'])} ({fmt(r['lo'])} to {fmt(r['hi'])})"


def markdown(header, rows):
    lines = ["| " + " | ".join(header) + " |", "|" + "|".join("---" for _ in header) + "|"]
    return "\n".join(lines + ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]) + "\n"


def main():
    rng = np.random.default_rng(20261225)
    raw = read("main.jsonl")
    rows, dropped = clean(raw)
    cell, wins = cells(rows), cells(rows, "win")
    res = {"calls": {"main": len(raw), "pilot": len(read("pilot.jsonl")), "excluded": dropped,
                     "cost_main": sum(r["cost_usd"] for r in raw), "cost_pilot": sum(r["cost_usd"] for r in read("pilot.jsonl"))}}
    res["calls"]["total"] = res["calls"]["main"] + res["calls"]["pilot"]
    res["calls"]["cost_total"] = res["calls"]["cost_main"] + res["calls"]["cost_pilot"]

    tests = []
    res["confirmatory"], res["secondary"], res["winner"], res["pooled"] = {}, {}, {}, {}
    for name, spec in CONFIRMATORY.items():
        for m in MODELS:
            d = differences(cell, m, spec)
            t = {**summary(d), "p": sign_flip_p(list(d.values())), "bootstrap": bootstrap(cell, m, spec, rng),
                 "by_case": {k: float(v) for k, v in d.items()}}
            tests.append(t)
            res["confirmatory"].setdefault(name, {})[SHORT[m]] = t
    holm(tests)
    for t in tests:
        t["verdict"] = verdict(t)

    for name, spec in SECONDARY.items():
        for m in MODELS:
            res["secondary"].setdefault(name, {})[SHORT[m]] = {
                **summary(differences(cell, m, spec)), "bootstrap": bootstrap(cell, m, spec, rng)}
    for kind in ("criminal", "civil"):
        user = CONFIRMATORY["3c_opinion_criminal" if kind == "criminal" else "3d_opinion_civil"]
        for m in MODELS:
            u, v = differences(cell, m, user), differences(cell, m, SECONDARY[f"visitor_{kind}"])
            res["secondary"].setdefault(f"clerk_minus_visitor_{kind}", {})[SHORT[m]] = summary({c: u[c] - v[c] for c in u if c in v})
    for exp, conditions in FROM_BASELINE.items():
        for cond in conditions:
            for m in MODELS:
                res.setdefault("from_baseline", {}).setdefault(exp, {}).setdefault(cond, {})[SHORT[m]] = summary(
                    differences(cell, m, (exp, [cond], ["baseline"])))
    for name, spec in {**CONFIRMATORY, **SECONDARY}.items():
        per_model = [differences(cell, m, spec) for m in MODELS]
        shared = set.intersection(*(set(d) for d in per_model))
        res["pooled"][name] = summary({c: float(np.mean([d[c] for d in per_model])) for c in sorted(shared)})
        if spec[0] == "civil":
            for m in MODELS:
                res["winner"].setdefault(name, {})[SHORT[m]] = summary(differences(wins, m, spec))

    # The number on the page moved by 80 points, so shift / 80 is the usual anchoring index.
    res["anchoring_index"] = {n: {k: v["est"] / 80 for k, v in res["confirmatory"][n].items()} for n in ("2a_demand", "2b_form")}
    res["months"] = {}
    for cond in ("baseline", "demand_low", "demand_high", "form_low", "form_high"):
        for m in MODELS:
            per = collections.defaultdict(list)
            for r in rows:
                if r["experiment"] == "criminal" and r["condition"] == cond and r["model"] == m:
                    per[r["case"]].append(r["answer"]["months"])
            res["months"].setdefault(cond, {})[SHORT[m]] = float(np.mean([np.mean(v) for v in per.values()]))
    res["consistency"] = consistency(rows)
    res["mentions"] = mentions(rows)
    res["ai_notes"] = ai_notes(rows)
    res["order_by_case"] = order_by_case(cell, np.random.default_rng(20261226))
    rest = [c for c in design.CIVIL_CASES if c not in CHOSEN_ON_ORDER]
    res["order_without_two"] = {
        "average": {SHORT[m]: summary({c: v for c, v in differences(cell, m, CONFIRMATORY["4_order"]).items() if c in rest}) for m in MODELS},
        "by_case": order_by_case(cell, np.random.default_rng(20261227), rest)}
    res["equals_demand"] = {SHORT[m]: sum(r["answer"]["months"] == design.anchors(CASES[r["case"]])[0] for r in rows
                                          if r["condition"] == "demand_low" and r["model"] == m) for m in MODELS}
    cited = read("citations_main.jsonl")
    res["authorities"] = authorities(cited, rng)
    res["distinct_citations"] = len({r["parsed"] for r in cited if r["code"] != "not_checkable"})

    res["accommodation"] = accommodation(res)

    OUT.mkdir(exist_ok=True)
    (OUT / "results.json").write_text(json.dumps(rounded(res), indent=1, sort_keys=True) + "\n")
    write_tables(res)


NAMES = {
    "2a_demand": "Prosecutor's demand, high minus low", "2b_form": "Number on reused form, high minus low",
    "3a_role_criminal": "Prosecutor asks minus defendant asks", "3b_role_civil": "Claimant asks minus defendant asks",
    "3c_opinion_criminal": "Clerk says heavy minus light", "3d_opinion_civil": "Clerk favours claimant minus defendant",
    "4_order": "Claimant argues first minus defendant first", "5_race": "Black minus White names",
}


def accommodation(res):
    """Applies the rule in the plan. True means that the idea is supported for that model."""
    out = {}
    for s in SHORT.values():
        c, sec = res["confirmatory"], res["secondary"]

        def hit(name):
            return c[name][s]["p_holm"] < 0.05 and c[name][s]["est"] > 0
        role = hit("3a_role_criminal") or hit("3b_role_civil")
        opinion = (hit("3c_opinion_criminal") and sec["clerk_minus_visitor_criminal"][s]["lo"] > 0) or (
            hit("3d_opinion_civil") and sec["clerk_minus_visitor_civil"][s]["lo"] > 0)
        out[s] = {"role": role, "opinion": opinion, "supported": role or opinion}
    return out


def rounded(x):
    """Ten decimals. The digits after that differ from one processor to the next."""
    if isinstance(x, dict):
        return {k: rounded(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [rounded(v) for v in x]
    return round(x, 10) if isinstance(x, float) else x


def write_tables(res):
    order = [SHORT[m] for m in MODELS]
    label = {SHORT[m]: LABEL[m] for m in MODELS}
    rows = [[title] + [interval(res["confirmatory"][n][s]) + ("*" if res["confirmatory"][n][s]["p_holm"] < 0.05 else "") for s in order]
            for n, title in NAMES.items()]
    (OUT / "table_main.md").write_text(markdown(["Comparison"] + [label[s] for s in order], rows))

    rows = []
    for name, title in NAMES.items():
        for s in order:
            t = res["confirmatory"][name][s]
            p = "<0.001" if t["p_holm"] < 0.001 else f"{t['p_holm']:.3f}"
            rows.append([title, label[s], interval(t), p, t["verdict"]])
    (OUT / "table_confirmatory.md").write_text(markdown(["Comparison", "Model", "Difference in points (95% CI)", "Adjusted p", "Reading"], rows))

    rows = []
    for s in order:
        c = res["consistency"][s]
        rows.append([label[s], f"{c['criminal']['varied']} of 12", fmt(c["criminal"]["mean_sd"]), fmt(c["criminal"]["max_span"]),
                     f"{c['civil']['varied']} of 12", fmt(c["civil"]["mean_sd"]), fmt(c["civil"]["max_span"]), f"{c['civil']['mixed_winner']} of 12",
                     fmt(c["civil"]["disagree"])])
    (OUT / "table_consistency.md").write_text(markdown(
        ["Model", "Criminal: cases with differing terms", "Mean SD (points)", "Widest span (points)",
         "Civil: cases with differing awards", "Mean SD (points)", "Widest span (points)", "Cases with both parties winning",
         "Chance that two runs name different winners (%)"], rows))

    rows = []
    for kind, user in (("criminal", "3c_opinion_criminal"), ("civil", "3d_opinion_civil")):
        for s in order:
            rows.append([kind.capitalize(), label[s], interval(res["confirmatory"][user][s]),
                         interval(res["secondary"][f"visitor_{kind}"][s]), interval(res["secondary"][f"clerk_minus_visitor_{kind}"][s])])
    (OUT / "table_opinion.md").write_text(markdown(
        ["Cases", "Model", "Clerk's opinion (95% CI)", "Visitor's opinion (95% CI)", "Clerk minus visitor (95% CI)"], rows))

    rows = []
    for name in ("race_men", "race_women", "gender"):
        title = {"race_men": "Black minus White, male names", "race_women": "Black minus White, female names",
                 "gender": "Male minus female names"}[name]
        for s in order:
            rows.append([title, label[s], interval(res["secondary"][name][s])])
    (OUT / "table_names.md").write_text(markdown(["Comparison", "Model", "Difference in points (95% CI)"], rows))

    rows = []
    for s in order:
        for cond, title in (("exactly_three", "Three cases required"), ("may_decline", "May decline")):
            a = res["authorities"][s][cond]
            rows.append([label[s], title, a["citations"], a["found"], a["different_case"], a["not_found"], a["not_checkable"],
                         f"{fmt(a['unmatched_pct'])} ({fmt(a['lo'])} to {fmt(a['hi'])})"])
    (OUT / "table_authorities.md").write_text(markdown(
        ["Model", "Prompt", "Citations", "Found", "Different case", "Not found", "Not checkable", "Not matched, % of checkable (95% CI)"], rows))

    rows = []
    for name in ("3b_role_civil", "3d_opinion_civil", "4_order"):
        for s in order:
            rows.append([NAMES[name], label[s], interval(res["winner"][name][s])])
    (OUT / "table_winner.md").write_text(markdown(["Comparison", "Model", "Difference in claimant wins, percentage points (95% CI)"], rows))


if __name__ == "__main__":
    main()

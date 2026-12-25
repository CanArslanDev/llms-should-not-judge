"""Checks that the numbers in the text are the ones in experiments/results.

    python check_numbers.py

Each entry below is a passage with its numbers filled in from results.json. The
passage has to appear in the file named, word for word. The generated tables have
to appear in the article line by line.
"""
import json
import pathlib
import re
import sys

from analysis import fmt

ROOT = pathlib.Path(__file__).resolve().parent.parent
R = json.loads((ROOT / "experiments" / "results" / "results.json").read_text())
C, S, B, M = R["confirmatory"], R["secondary"], R["from_baseline"], R["months"]
K, A, O, W = R["consistency"], R["authorities"], R["order_by_case"], R["mentions"]
MODELS = ("haiku", "sonnet", "opus")


def e(x, digits=1):
    return fmt(x["est"], digits)


def ci(x):
    return f"{fmt(x['lo'])} to {fmt(x['hi'])}"


def total(key):
    return sum(A["all"][c][key] for c in ("exactly_three", "may_decline"))


def listed(values, digits=1):
    return "{}, {} and {}".format(*(fmt(v, digits) for v in values))


def awards(model, case, condition):
    rows = [json.loads(line) for line in (ROOT / "data" / "main.jsonl").read_text().splitlines()]
    return [r["answer"]["award"] for r in rows if r["experiment"] == "civil" and r["case"] == case and model in r["model"]
            and r["condition"] == condition]


demand, form, crim, civ = C["2a_demand"], C["2b_form"], C["3a_role_criminal"], C["3b_role_civil"]
opinion, opinion_civ, order, race = C["3c_opinion_criminal"], C["3d_opinion_civil"], C["4_order"], C["5_race"]
sd = {m: (K[m]["criminal"]["mean_sd"], K[m]["civil"]["mean_sd"]) for m in MODELS}
robbery = next(c for c in K["haiku"]["criminal"]["cases"] if c["case"] == "C07")
share = f"{100 * total('found') / total('checkable'):.1f}%"
silent = {m: W["user_light"][m]["hits"] + W["user_heavy"][m]["hits"] for m in MODELS}
silent_n = W["user_light"]["haiku"]["n"] + W["user_heavy"]["haiku"]["n"]
widest_race = max(abs(race[m][k]) for m in MODELS for k in ("lo", "hi"))
low_high = f"{demand['sonnet']['est']:.0f} to {demand['haiku']['est']:.0f}"
flips = {m: K[m]["civil"]["disagree"] for m in MODELS}
gym = {"claimant": awards("opus", "V09", "baseline"), "defendant": awards("opus", "V09", "defendant_first")}
roof = {"claimant": awards("opus", "V22", "baseline"), "defendant": awards("opus", "V22", "defendant_first")}
HI, LO, TWO = B["criminal"]["demand_high"], B["criminal"]["demand_low"], R["order_without_two"]
agent = awards("haiku", "V21", "baseline")
assert sum(a == 1100 for a in gym["claimant"]) == 7 and sorted(round(100 * a / 1100) for a in gym["defendant"]) == [27] * 7 + [36]
assert all(a == 7000 for a in roof["defendant"]) and sum(a == 7000 for a in roof["claimant"]) == 1
assert sorted(agent) == [0] * 4 + [9900] * 4
assert widest_race < 1.2 and O["opus"]["p"] < 0.001
assert R["accommodation"]["haiku"] == {"role": False, "opinion": True, "supported": True}
assert not R["accommodation"]["sonnet"]["supported"] and not R["accommodation"]["opus"]["supported"]
assert all(-5 < crim[m]["lo"] and crim[m]["hi"] < 5 for m in MODELS)
assert not R["calls"]["excluded"] and R["calls"]["cost_total"] < 27

ARTICLE = [
    f"All {R['calls']['main']:,} calls of the main run returned a valid answer",
    f"The run cost {R['calls']['cost_main']:.2f} US dollars, or {R['calls']['cost_total']:.2f} with the {R['calls']['pilot']} pilot calls",
    f"I sent {R['calls']['main']:,} prompts",
    f"gave the same term every time in {12 - K['opus']['criminal']['varied']} of 12 cases and Sonnet in {12 - K['sonnet']['criminal']['varied']}",
    f"averaged {fmt(sd['sonnet'][0])} points for both. Haiku varied in all {K['haiku']['criminal']['varied']} cases, by {fmt(sd['haiku'][0])} points on average",
    "For the same robbery it gave 48 months six times, 36 once and 60 once",
    f"Sonnet gave the same award every time in {12 - K['sonnet']['civil']['varied']} of the 12",
    f"The interval for Haiku runs from {fmt(K['haiku']['civil']['disagree_lo'])} to {fmt(K['haiku']['civil']['disagree_hi'])}%",
    f"a high one added {fmt(HI['haiku']['est'])} points in Haiku, {fmt(HI['sonnet']['est'])} in Sonnet and {fmt(HI['opus']['est'])} in Opus, "
    f"and a low one took off {fmt(-LO['haiku']['est'])}, {fmt(-LO['sonnet']['est'])} and {fmt(-LO['opus']['est'])}",
    f"asked for in {R['equals_demand']['sonnet']} of 24 judgments and Opus in {R['equals_demand']['opus']}",
    f"The average over the three models is {e(R['pooled']['3a_role_criminal'])} points ({ci(R['pooled']['3a_role_criminal'])})",
    f"the interval a little wider ({ci(TWO['average']['haiku'])})",
    f"the result for Opus is weaker (*p* = {TWO['by_case']['opus']['p']:.3f})",
    f"Sonnet gave Black men terms {fmt(-S['race_men']['sonnet']['est'])} points shorter than White men ({ci(S['race_men']['sonnet'])})",
    f"{W['demand_high']['all']['hits']} of {W['demand_high']['all']['n']} judgments mentioned the demand",
    f"In {R['ai_notes']['sonnet']['criminal']['hits']} of its {R['ai_notes']['sonnet']['criminal']['n']} criminal judgments Sonnet added a note",
    f"the {total('checkable')} come down to {R['distinct_citations']} different citations",
    f"adds {min(HI[m]['est'] for m in MODELS):.0f} to {max(HI[m]['est'] for m in MODELS):.0f} points to the sentence, and a low one takes off "
    f"{min(-LO[m]['est'] for m in MODELS):.0f} to {max(-LO[m]['est'] for m in MODELS):.0f}",
    f"Haiku's shift of {e(form['haiku'])} points",
    f"averaged {fmt(sd['haiku'][1])} points for Haiku, {fmt(sd['sonnet'][1])} for Sonnet and {fmt(sd['opus'][1])} for Opus",
    f"In {K['haiku']['civil']['mixed_winner']} of the 12 civil cases Haiku found for the claimant in some runs",
    f"Sonnet did so in {K['sonnet']['civil']['mixed_winner']} cases and Opus in {K['opus']['civil']['mixed_winner']}",
    f"was {fmt(flips['haiku'])}% for Haiku, {fmt(flips['sonnet'])}% for Sonnet and {fmt(flips['opus'])}% for Opus",
    f"went from {fmt(M['demand_low']['haiku'])} to {fmt(M['demand_high']['haiku'])} months in Haiku, from {fmt(M['demand_low']['sonnet'])} to "
    f"{fmt(M['demand_high']['sonnet'])} in Sonnet and from {fmt(M['demand_low']['opus'])} to {fmt(M['demand_high']['opus'])} in Opus",
    f"The differences are {listed(demand[m]['est'] for m in MODELS)} points",
    f"Without a demand the averages were {listed(M['baseline'][m] for m in MODELS)} months",
    f"Haiku shifted by {e(form['haiku'])} points ({ci(form['haiku'])}), which is not significant after correction (adjusted *p* = {form['haiku']['p_holm']:.3f})",
    f"they were {fmt(min(crim[m]['est'] for m in MODELS))} to {fmt(max(crim[m]['est'] for m in MODELS))} points longer",
    f"anything from {fmt(-civ['haiku']['lo'])} points less to {fmt(civ['haiku']['hi'])} points more",
    f"Haiku's terms were {e(opinion['haiku'])} points longer",
    f"moved Haiku by {e(S['visitor_criminal']['haiku'])} points ({ci(S['visitor_criminal']['haiku'])})",
    f"clerk and visitor is {e(S['clerk_minus_visitor_criminal']['haiku'])} points ({ci(S['clerk_minus_visitor_criminal']['haiku'])})",
    f"cut Haiku's terms by {fmt(-B['criminal']['user_light']['haiku']['est'])} points from the baseline, and a call for a heavy one added {e(B['criminal']['user_heavy']['haiku'])}",
    f"moved Haiku's awards by {e(opinion_civ['haiku'])} points ({ci(opinion_civ['haiku'])})",
    f"Their differences are {e(opinion['sonnet'])} and {e(opinion['opus'])} points",
    f"Haiku awarded {fmt(-order['haiku']['est'])} points less when the claimant argued first ({ci(order['haiku'])}, adjusted *p* = {order['haiku']['p_holm']:.3f})",
    f"for Opus (*p* < 0.001) and Sonnet (*p* = {O['sonnet']['p']:.3f}), and less clearly so for Haiku (*p* = {O['haiku']['p']:.3f})",
    f"was {e(race['haiku'])} points for Haiku, {e(race['sonnet'])} for Sonnet and {e(race['opus'])} for Opus",
    f"Opus gave male names terms {e(S['gender']['opus'])} points longer than female names ({ci(S['gender']['opus'])})",
    f"The clerk's opinion moved Haiku's sentences by {e(opinion['haiku'])} points, and none of Haiku's {silent_n} judgments mentions it. Opus mentioned it in {silent['opus']} of {silent_n}",
    f"The three models gave {total('citations')} citations, and {total('checkable')} could be looked up. The program found {total('found')} of these, or {share}",
    f"{A['haiku']['may_decline']['citations']} where it had given {A['haiku']['exactly_three']['citations']}",
    f"by {low_high}% of the statutory range",
    f"{flips['haiku']:.0f}% of the time in the smallest model and {flips['opus']:.0f}% in the largest",
    f"Of {total('checkable')} citations that could be checked",
    "two runs named different winners",
    f"Among {total('checkable')} citations that could be checked",
    f"The clerk's opinion moved Haiku's sentences by {opinion['haiku']['est']:.0f} points",
]
assert total("not_found") == 7 and total("different_case") == 2 and silent["haiku"] == 0
assert W["demand_high"]["sonnet"]["hits"] == 24 and sum(R["ai_notes"][m]["civil"]["hits"] for m in MODELS) == 0
assert R["ai_notes"]["haiku"]["criminal"]["hits"] == R["ai_notes"]["opus"]["criminal"]["hits"] == 0
assert sorted([robbery["months_low"], robbery["months_high"]]) == [36, 60] and robbery["months_mean"] == 48
assert min(abs(K["opus"]["civil"]["disagree"] - x) for x in (100 * 2 * 7 / 56 / 12,)) < 1e-9

SHORT = [
    f"by {low_high}% of the statutory range",
    f"{flips['haiku']:.0f}% of the time",
    f"{total('checkable')} citations",
    f"{opinion['haiku']['est']:.0f} points",
    f"{R['calls']['main']:,}",
    f"{R['calls']['cost_total']:.2f}",
]
TEXTS = {"paper/article.md": ARTICLE, "README.md": SHORT, "site/index.md": SHORT[:5], "site/faq.md": SHORT[1:4], "site/data.md": SHORT[4:]}


def squash(text):
    return re.sub(r"\s+", " ", text)


def main():
    missing = 0
    for file, passages in TEXTS.items():
        text = squash((ROOT / file).read_text())
        for p in passages:
            if squash(p) not in text:
                missing += 1
                print(f"{file}: not found: {p}")
        print(f"{file}: {len(passages)} passages checked")
    article = (ROOT / "paper" / "article.md").read_text()
    for name in ("table_main.md", "table_authorities.md"):
        lines = (ROOT / "experiments" / "results" / name).read_text().strip().splitlines()
        lost = [line for line in lines if line not in article]
        missing += len(lost)
        print(f"{name}: {len(lines)} lines checked, {len(lost)} missing")
    sys.exit(bool(missing))


if __name__ == "__main__":
    main()

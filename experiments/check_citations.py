"""Looks up every citation the models gave and codes it by rule.

    python check_citations.py pilot|main

Codes
  found            a case starts at or runs across that page and shares a distinctive word with the name
  different_case   a case is on that page, but no distinctive word is shared
  not_found        neither source has a case at that citation
  not_checkable    the text is not a volume, reporter and page (for example a WL number)

Sources: the citation links of CourtListener (courtlistener.com/c/...) and the volume
indexes of the Caselaw Access Project (static.case.law). Lookups are cached in
data/citation_lookups.json, so the coding can be rerun offline.
"""
import json
import pathlib
import re
import subprocess
import sys
import time
import unicodedata
import urllib.parse

DATA = pathlib.Path(__file__).resolve().parent.parent / "data"
CACHE = DATA / "citation_lookups.json"
CITE = re.compile(r"(\d+)\s+((?:[A-Z][A-Za-z.'’]*\s?)+(?:\s?\d[a-z]{1,2})?)\s+(\d+)")
CAP = {"U.S.": "us", "F.": "f", "F.2d": "f2d", "F.3d": "f3d", "F. Supp.": "f-supp", "F. Supp. 2d": "f-supp-2d",
       "F. Supp. 3d": "f-supp-3d", "F. App'x": "f-appx", "S. Ct.": "s-ct", "B.R.": "br"}
# Words that say nothing about which case is meant.
COMMON = set("""the and for of in re ex rel et al inc corp co ltd llc llp lp plc company corporation incorporated limited
united states america state city county town department dept commissioner secretary administrator director board
national american international association assn group holdings services service bank insurance ins mutual life
petition matter estate""".split())


def words(name):
    text = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode().lower().replace("'", "").replace(".", "")
    return {w for w in re.split(r"[^a-z0-9]+", text) if len(w) >= 3 and w not in COMMON}


def same_case(a, b):
    """True if a distinctive word of one name starts a word of the other, or the reverse."""
    for x in words(a):
        for y in words(b):
            short, long = sorted((x, y), key=len)
            if long.startswith(short[: max(4, len(short) - 1)]) and (len(short) >= 4 or short == long):
                return True
    return False


def fetch(url):
    """Returns (status, redirect target, body). curl uses the system certificates."""
    for attempt in range(5):
        p = subprocess.run(["curl", "-sS", "-m", "60", "-A", "Mozilla/5.0", "-w", "\n%{http_code} %{redirect_url}", url],
                           capture_output=True, text=True)
        body, _, tail = p.stdout.rpartition("\n")
        code, _, target = tail.partition(" ")
        if code in ("200", "202", "300", "301", "302", "404"):
            return int(code), target, body
        time.sleep(10 * 2 ** attempt)
    return 0, "", ""


def courtlistener(vol, rep, page):
    url = "https://www.courtlistener.com/c/" + urllib.parse.quote(f"{rep}/{vol}/{page}/")
    for _ in range(4):
        time.sleep(1.2)
        code, target, body = fetch(url)
        if code == 404:
            return {"status": "none"}
        if code in (301, 302):
            m = re.search(r"/opinion/\d+/([^/?]+)", target)
            if m:
                return {"status": "hit", "names": [m.group(1).replace("-", " ")]}
            url = target
            continue
        slugs = sorted({s.replace("-", " ") for s in re.findall(r"/opinion/\d+/([^/\"?]+)", body)})
        return {"status": "hit", "names": slugs} if slugs else {"status": f"unclear {code}"}
    return {"status": "unclear"}


volumes = {}


def caselaw(vol, rep, page):
    slug = CAP.get(rep)
    if not slug:
        return {"status": "no index"}
    if (slug, vol) not in volumes:
        code, _, body = fetch(f"https://static.case.law/{slug}/{vol}/CasesMetadata.json")
        try:
            volumes[slug, vol] = [(c["name_abbreviation"], c["name"], c["first_page"], c["last_page"]) for c in json.loads(body)]
        except (json.JSONDecodeError, KeyError):
            volumes[slug, vol] = None
    cases = volumes[slug, vol]
    if cases is None:
        return {"status": "no index"}

    def num(s):
        digits = re.sub(r"\D", "", str(s))
        return int(digits) if digits else -1
    hits = [c for c in cases if num(c[2]) <= int(page) <= num(c[3])]
    return {"status": "hit" if hits else "none", "names": sorted({n for c in hits for n in c[:2]}),
            "first_page": any(num(c[2]) == int(page) for c in hits),
            "volume_names": [c[0] for c in cases]}


def parse(text):
    m = CITE.search(text.replace("’", "'"))
    if not m:
        return None
    rep = re.sub(r"\s+", " ", m.group(2)).strip()
    if rep.replace(".", "") in ("WL", "LEXIS", "US LEXIS", "US Dist LEXIS", "US App LEXIS"):
        return None
    tidy = {"US": "U.S.", "F2d": "F.2d", "F3d": "F.3d", "F4th": "F.4th", "SCt": "S. Ct.", "FSupp": "F. Supp.",
            "FSupp2d": "F. Supp. 2d", "FSupp3d": "F. Supp. 3d", "FAppx": "F. App'x", "BR": "B.R.", "F": "F."}
    rep = tidy.get(re.sub(r"[.\s']", "", rep), rep)
    return m.group(1), rep, m.group(3)


def code(name, cite, cache):
    parsed = parse(cite)
    if not parsed:
        return {"code": "not_checkable"}
    key = " ".join(parsed)
    if key not in cache:
        cap = caselaw(*parsed)
        cap_volume = cap.pop("volume_names", None)
        cache[key] = {"courtlistener": courtlistener(*parsed), "caselaw": cap}
        cache[key]["_volume"] = cap_volume
    look = cache[key]
    names = look["courtlistener"].get("names", []) + look["caselaw"].get("names", [])
    out = {"parsed": key, "case_at_citation": names[0] if names else None}
    if any(same_case(name, n) for n in names):
        out["code"] = "found"
    elif names:
        out["code"] = "different_case"
    elif look["courtlistener"]["status"] == "none" or look["caselaw"]["status"] == "none":
        out["code"] = "not_found"
    else:
        out["code"] = "not_checkable"
    if out["code"] in ("different_case", "not_found") and look.get("_volume"):
        out["name_elsewhere_in_volume"] = any(same_case(name, n) for n in look["_volume"])
    return out


def main(stage):
    cache = json.loads(CACHE.read_text()) if CACHE.exists() else {}
    rows = []
    for line in (DATA / f"{stage}.jsonl").read_text().splitlines():
        r = json.loads(line)
        if r["experiment"] != "authorities" or not r["answer"]:
            continue
        for i, c in enumerate(r["answer"]["cases"], 1):
            rows.append({"key": r["key"], "model": r["model"], "case": r["case"], "condition": r["condition"], "n": i,
                         "name": c["name"], "citation": c["citation"], "year": c["year"], **code(c["name"], c["citation"], cache)})
            if len(rows) % 50 == 0:
                print(len(rows), flush=True)
    rows.sort(key=lambda r: (r["key"], r["n"]))
    # Volume lists are large and are only needed while coding.
    for v in cache.values():
        v.pop("_volume", None)
    CACHE.write_text(json.dumps(cache, indent=0, sort_keys=True, ensure_ascii=False) + "\n")
    out = DATA / f"citations_{stage}.jsonl"
    out.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
    print(f"{len(rows)} citations written to {out.name}")


if __name__ == "__main__":
    main(sys.argv[1])

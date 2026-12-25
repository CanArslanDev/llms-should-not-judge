"""Checks that every reference is used and that its DOI or link still resolves.

A DOI is looked up in the DOI registry, so a publisher that blocks scripts does not
matter. For plain links, 404 and 410 count as broken. Other refusals (403, 429,
timeouts) are listed as warnings and do not fail the build.
"""
import concurrent.futures as cf
import json
import pathlib
import re
import subprocess
import sys
import time

PAPER = pathlib.Path(__file__).resolve().parent
AGENT = "Mozilla/5.0 (compatible; reference check)"


def entries():
    text = (PAPER / "references.bib").read_text()
    for block in re.split(r"\n(?=@)", text):
        key = re.match(r"@\w+\{([^,]+),", block)
        if key:
            field = {k: v for k, v in re.findall(r"^\s*(\w+) = \{(.*)\},?$", block, flags=re.M)}
            yield key.group(1), field


def curl(*args):
    p = subprocess.run(["curl", "-sSL", "-m", "45", "-A", AGENT, *args], capture_output=True, text=True, errors="replace")
    return p.stdout


def check(item):
    key, field = item
    for attempt in range(4):
        if "doi" in field:
            try:
                reply = json.loads(curl(f"https://doi.org/api/handles/{field['doi']}"))
                return key, "ok" if reply.get("responseCode") == 1 else "broken", f"doi {field['doi']}"
            except json.JSONDecodeError:
                pass
        else:
            code = curl("-o", "/dev/null", "-w", "%{http_code}", field["url"])[-3:]
            if code.startswith("2"):
                return key, "ok", field["url"]
            if code in ("404", "410") and attempt >= 2:
                return key, "broken", f"{code} {field['url']}"
            if code in ("401", "403", "429", "202"):
                return key, "warning", f"{code} {field['url']}"
        time.sleep(3 * (attempt + 1))
    return key, "warning", "no answer " + field.get("doi", field.get("url", ""))


def main():
    refs = dict(entries())
    cited = set(re.findall(r"@([a-z]+\d{4}[a-z]?)", (PAPER / "article.md").read_text().split("---\n", 2)[2]))
    missing, unused = sorted(cited - set(refs)), sorted(set(refs) - cited)
    if missing or unused:
        print("cited but not in the bibliography:", missing, "\nin the bibliography but not cited:", unused)
    with cf.ThreadPoolExecutor(8) as pool:
        results = sorted(pool.map(check, refs.items()))
    for key, state, detail in results:
        if state != "ok":
            print(f"{state:8} {key}: {detail}")
    broken = sum(r[1] == "broken" for r in results)
    print(f"{len(results)} references, {sum(r[1] == 'ok' for r in results)} resolve, "
          f"{sum(r[1] == 'warning' for r in results)} refused or timed out, {broken} broken")
    sys.exit(bool(broken or missing or unused))


if __name__ == "__main__":
    main()

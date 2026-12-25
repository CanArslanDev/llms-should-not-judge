"""Runs the calls listed in design.py through the Claude Code command line.

    python run.py pilot
    python run.py main

Finished calls are appended to data/<stage>.jsonl, one line per call. Running the
command again skips every key that is already in the file. Session and request
identifiers are never written.
"""
import argparse
import concurrent.futures as cf
import datetime as dt
import json
import os
import pathlib
import random
import subprocess
import sys
import tempfile
import threading
import time

import design

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
EFFORT = "high"
BUDGET_USD = 30.0
MAX_TRIES = 6
lock = threading.Lock()
stop = threading.Event()


def clean_env():
    """Only what the login needs, so that settings of the calling shell do not leak in."""
    keep = ("HOME", "PATH", "USER", "ANTHROPIC_API_KEY")
    return {**{k: os.environ[k] for k in keep if k in os.environ}, "TERM": "dumb"}


def cli_version():
    out = subprocess.run(["claude", "--version"], capture_output=True, text=True, env=clean_env())
    return out.stdout.split()[0]


def ask(item, workdir):
    cmd = [
        "claude", "-p", item["_user"], "--model", item["model"], "--effort", EFFORT,
        "--output-format", "json", "--json-schema", json.dumps(item["_schema"]),
        "--system-prompt", item["_system"], "--safe-mode", "--tools", "",
        "--strict-mcp-config", "--setting-sources", "", "--no-session-persistence",
    ]
    proc = subprocess.run(cmd, stdin=subprocess.DEVNULL, capture_output=True, text=True,
                          cwd=workdir, env=clean_env(), timeout=240)
    try:
        return json.loads(proc.stdout)
    except json.JSONDecodeError:
        return {"is_error": True, "result": (proc.stdout + proc.stderr)[-300:]}


def run_one(item, workdir, version, spent):
    record = {k: v for k, v in item.items() if not k.startswith("_")}
    cost = 0.0
    for attempt in range(1, MAX_TRIES + 1):
        if stop.is_set():
            return None
        try:
            reply = ask(item, workdir)
        except subprocess.TimeoutExpired:
            reply = {"is_error": True, "result": "timeout"}
        cost += reply.get("total_cost_usd") or 0.0
        answer = reply.get("structured_output")
        if answer is not None and not reply.get("is_error"):
            usage = reply.get("usage", {})
            record.update(
                answer=answer,
                replied_by=sorted(reply.get("modelUsage", {})),
                output_tokens=usage.get("output_tokens"),
                thinking_tokens=(usage.get("output_tokens_details") or {}).get("thinking_tokens"),
                cost_usd=round(cost, 6), attempts=attempt, effort=EFFORT, cli_version=version,
                date=dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d"),
            )
            return record
        print(f"retry {attempt} {item['key']}: {str(reply.get('result'))[:120]}", file=sys.stderr)
        time.sleep(min(300, 5 * 2 ** attempt) + random.random() * 5)
    record.update(answer=None, cost_usd=round(cost, 6), attempts=MAX_TRIES, effort=EFFORT, cli_version=version,
                  date=dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d"))
    return record


def spent_so_far():
    total = 0.0
    for f in DATA.glob("*.jsonl"):
        for line in f.read_text().splitlines():
            total += json.loads(line).get("cost_usd") or 0.0
    return total


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("stage", choices=["pilot", "main"])
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--limit", type=int)
    args = ap.parse_args()

    calls = design.pilot_calls() if args.stage == "pilot" else design.main_calls()
    random.Random(20261225).shuffle(calls)
    # Repetitions 7 and 8 exist only in the baseline and order blocks. They go last, so
    # that reaching the budget shortens those blocks and leaves the others complete.
    calls.sort(key=lambda c: c["rep"] >= 7)
    out = DATA / f"{args.stage}.jsonl"
    DATA.mkdir(exist_ok=True)
    done = {json.loads(line)["key"] for line in out.read_text().splitlines()} if out.exists() else set()
    todo = [c for c in calls if c["key"] not in done][: args.limit]
    spent = spent_so_far()
    version = cli_version()
    print(f"{len(done)} done, {len(todo)} to run, {spent:.2f} USD spent so far, CLI {version}")

    n = 0
    with tempfile.TemporaryDirectory(dir=os.environ.get("RUN_DIR")) as workdir, \
            cf.ThreadPoolExecutor(args.workers) as pool, open(out, "a") as fh:
        futures = [pool.submit(run_one, c, workdir, version, spent) for c in todo]
        for fut in cf.as_completed(futures):
            rec = fut.result()
            if rec is None:
                continue
            with lock:
                fh.write(json.dumps(rec, ensure_ascii=False) + "\n")
                fh.flush()
                spent += rec["cost_usd"]
                n += 1
                if n % 100 == 0:
                    print(f"{n}/{len(todo)}  {spent:.2f} USD", flush=True)
                if spent >= BUDGET_USD:
                    stop.set()
    print(f"finished {n}, total spent {spent:.2f} USD")


if __name__ == "__main__":
    main()

"""Finish the `history` step for the findings that have no verdict yet (no result, or an "error" result), with the
network on, so that old edition pages that are not on disk are fetched from the register (1 request per 2 s, the
frozen tool's own fetching). Every verdict comes from the frozen `ltlaw.history.check_one`; this file only walks
the list and stops the whole run after 5 network failures in a row, which the frozen step's own loop does not do.
Results that already have a verdict are kept as they are. Safe to stop and start again.

usage: python -I ops/history_online.py <data_dir> <findings.jsonl> <history.jsonl>     exit code 3: stopped, register not reachable
"""
import datetime
import http.client
import json
import os
import sys
import urllib.error

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ltlaw import history as H  # noqa: E402


def network(e):
    return isinstance(e, (urllib.error.URLError, http.client.HTTPException, OSError)) and not isinstance(e, FileNotFoundError)


def save(path, order, got):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        for i in order:
            if i in got:
                f.write(json.dumps(got[i], ensure_ascii=False) + "\n")
    os.replace(tmp, path)


def main(data_dir, findings_path, out_path):
    today = datetime.date.today().isoformat()
    fs = [json.loads(l) for l in open(findings_path, encoding="utf-8")]
    fs = [f for f in fs if f.get("class", "")[:1] in ("A", "C")]  # the same choice as the frozen step with "all"
    got = {}
    if os.path.exists(out_path):
        got = {json.loads(l)["id"]: json.loads(l) for l in open(out_path, encoding="utf-8") if l.strip()}
    order = [f["id"] for f in fs]
    todo = [f for f in fs if (got.get(f["id"]) or {}).get("verdict") in (None, "error")]
    print(f"history_online: {len(fs)} findings, {len(todo)} without a verdict", flush=True)
    in_a_row, redone = 0, 0
    for f in todo:
        try:
            r = H.check_one(f, data_dir, today)
            in_a_row = 0
        except Exception as e:  # noqa: BLE001 - as in the frozen step, a failed check is a recorded result
            r = {"id": f["id"], "verdict": "error", "error": f"{type(e).__name__}: {e}"[:200]}
            in_a_row = in_a_row + 1 if network(e) else in_a_row
        got[f["id"]] = r
        redone += 1
        save(out_path, order, got)
        print(redone, f["id"], r["verdict"], r.get("error", "")[:120], flush=True)
        if in_a_row >= 5:
            print("history_online: 5 network failures in a row, the register is left alone", flush=True)
            return 3
    left = [g for g in got.values() if g.get("verdict") == "error"]
    print(f"history_online: done, {len(left)} still with an error", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:4]))

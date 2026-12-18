"""Findings "the cited provision does not exist": does it exist in an edition that takes effect later? Offline.
  python -I ops/future_targets.py <triage.jsonl> <out.json> [<today>]"""
import json
import os
import sys

os.environ["LTLAW_OFFLINE"] = "1"
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, ".")
from ltlaw import flatcheck, history, store  # noqa: E402


def main(src, out, today="2026-12-15"):
    res, skipped, seen, cache = {}, 0, 0, {}
    for t in (json.loads(x) for x in open(src, encoding="utf-8")):
        if t["class"] not in ("A2", "C2") or t.get("status") != "missing" or not t.get("tgt") and not t.get("target"):
            continue
        seen += 1
        d, g = t.get("target_doc") or t["doc"], t.get("tgt") or {}
        try:
            later = [e for e in history.editions(d, "data") if e["from"] > today]
        except FileNotFoundError:
            skipped += 1
            continue
        for e in later:
            p = store.page("data", "editions", history.fname(d), e["id"] + ".html")
            if not store.has(p):
                skipped += 1
                continue
            if (d, e["id"]) not in cache:
                cache[(d, e["id"])] = flatcheck.read(store.text(p, "replace"), d)["units"]
            art = g.get("art") or (t["target"].split(" ")[0])
            hit = [u for u in cache[(d, e["id"])] if u["art"] == art and (not g.get("seg") or u["seg"] == g["seg"]) and u["kind"] != "sub"
                   and (not g.get("part") or u["part"] == g["part"]) and (not g.get("point") or u["point"] == g["point"]) and u["repealed"] is None]
            if hit:
                res[t["id"]] = dict(from_=e["from"], group=t["group"], ai=t.get("ai"), law=t["law"][20:80], at=t["at"], target=t["target"], text=(hit[0]["heading"] or hit[0]["text"])[:120])
                break
    json.dump(res, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("looked at", seen, "| exists later:", len(res), "| laws or editions not stored:", skipped)
    for k, v in res.items():
        print(k, v)


if __name__ == "__main__":
    main(*sys.argv[1:4])

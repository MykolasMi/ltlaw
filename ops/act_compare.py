"""Act sample read twice: short cards (first reading) against whole sections.
  python -I ops/act_compare.py <run with sample_cards.json and readers/> <context dir> [<out.json>]"""
import collections
import glob
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.path[:0] = ["ops"]
import context_collect as C  # noqa: E402

run, d = sys.argv[1], sys.argv[2]
S = {c["id"]: c for c in json.load(open(os.path.join(run, "sample_cards.json"), encoding="utf-8"))["cards"]}
by_card = {c["card"]: i for i, c in S.items()}
old = collections.defaultdict(dict)
for r in ("haiku-1", "sonnet-1"):
    for p in glob.glob(os.path.join(run, "readers", r, "*.jsonl")):
        for l in open(p, encoding="utf-8"):
            if l.strip():
                v = json.loads(l)
                if v.get("card") in by_card:
                    old[by_card[v["card"]]][r[:-2]] = C.verdict(v)
new = {}
for p in glob.glob(os.path.join(d, "haiku", "*.jsonl")):
    for v in C.lines(p)[0]:
        new[v["id"]] = dict(v, verdict=C.verdict(v))
print("read now", len(new), "of", len(S), dict(collections.Counter(v["verdict"] for v in new.values())))
for r in ("haiku", "sonnet"):
    print(f"first {r} -> now:", dict(collections.Counter((old[i].get(r), v["verdict"]) for i, v in new.items())))
print("by stratum:")
for s in dict.fromkeys(c["stratum"] for c in S.values()):
    ids = [i for i in new if S[i]["stratum"] == s]
    print(f"  {s:5}", {k: sum(1 for i in ids if new[i]["verdict"] == k) for k in ("error", "not an error", "open")},
          "| first:", {r: sum(1 for i in ids if old[i].get(r) == "error") for r in ("haiku", "sonnet")}, "errors of", len(ids))
if len(sys.argv) > 3:
    json.dump({i: dict(v, stratum=S[i]["stratum"], first=old[i]) for i, v in new.items()}, open(sys.argv[3], "w", encoding="utf-8"), ensure_ascii=False, indent=0)
MAIN = ("V1", "V1b", "V2", "V3", "L-m")
print("\nmain strata, both first readers 'error', now not:")
for i, v in new.items():
    if S[i]["stratum"] in MAIN and set(old[i].values()) == {"error"} and v["verdict"] != "error":
        print(" ", i, S[i]["card"], v["verdict"], "|", (S[i]["act_title"] or "")[:70], "|", S[i]["target"], "|", v["why"][:200])

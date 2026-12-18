"""Cards for Haiku's impact rating of the reports nobody has checked in the law text (not small, not ruled out), and for a blind test on errors whose level is already set.
python -I ops/impact_cards.py      writes E:/ltlaw/impact/cal-N.md (test), rate-NNN.md, and out/v12/impact/{order,calibration,skipped}.json"""
import json
import os
import random
import re
import sys

sys.argv = ["deep_cards.py", "1", "0", "1"]  # deep_cards reads its arguments on import; an empty batch
sys.path[:0] = [".", "ops"]
import deep_cards as D  # noqa: E402

R, W = D.R, D.W
OUT, BIG = "out/v12/impact", "E:/ltlaw/impact"
os.makedirs(OUT, exist_ok=True)
os.makedirs(BIG, exist_ok=True)
EXAMPLES = {"d229b111a424", "01c2eaeac81f", "9d62095f57ef", "4c1f5a374b44", "122f198799d0", "71da8d87ed10", "385a9446bf7a"}
REPLACED = {"TAR.0C2D1F38F3A7"} | {x for x in json.load(open(f"{OUT}/replaced.json"))} if os.path.exists(f"{OUT}/replaced.json") else {"TAR.0C2D1F38F3A7"}

sort = {}
for n in range(1, 74):
    for x in json.load(open(f"out/v12/deep/haiku/sort-result-{n:03}.json", encoding="utf-8")):
        sort[x["id"]] = x["verdict"]
known = {f[1] for f in W.F} | set(W.SAME) | set(W.ON_PAGE) | set(W.HAND)
done = {x["id"] for k in (1, 2, 3, 4) for x in json.load(open(f"out/v12/deep/result-1-{k}.json", encoding="utf-8"))}
todo = [i for i, v in sort.items() if v != "no"] + [i for i, r in R.items() if r["second"] == "open" and not r["small"] and i not in known and i not in done]


def old(i):
    t = R[i]["law"]
    y = [int(v) for v in re.findall(r"\b(19\d\d|20[0-2]\d)\b", t)]
    return R[i]["doc"] in REPLACED or ("biudžet" in t.lower() and bool(y) and max(y) < 2026)


skipped = sorted(i for i in todo if old(i))
todo = sorted(set(todo) - set(skipped))
random.Random(20261218).shuffle(todo)
rnd, cal = random.Random(7), []
for lv, n in ((1, 9), (2, 31), (3, 30), (4, 30)):
    c = sorted(f[1] for f in W.F if f[0] == lv and f[1] in R and f[1] not in EXAMPLES and not R[f[1]]["small"] and not old(f[1]))
    cal += [(i, lv) for i in rnd.sample(c, min(n, len(c)))]
rnd.shuffle(cal)
json.dump(dict(cal), open(f"{OUT}/calibration.json", "w"), indent=0)
json.dump(todo, open(f"{OUT}/order.json", "w"), indent=0)
json.dump(skipped, open(f"{OUT}/skipped.json", "w"), indent=0)


def write(name, ids):
    t = "\n\n".join(D.card(i) for i in ids) + "\n"
    heads = re.findall(r"(?m)^### ([0-9a-f]{12})$", t)
    assert heads == list(ids), name
    open(f"{BIG}/{name}.md", "w", encoding="utf-8").write(t)
    return len(t)


ids = [i for i, _ in cal]
print("test", len(ids), [write(f"cal-{k + 1}", ids[k::4]) for k in range(4)])
z = [write(f"rate-{k // 30 + 1:03}", todo[k:k + 30]) for k in range(0, len(todo), 30)]
print("to rate", len(todo), "files", len(z), "largest", max(z), "total", sum(z), "| skipped, old laws", len(skipped))

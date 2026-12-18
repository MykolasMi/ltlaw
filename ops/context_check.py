"""Are the answer files of these batches complete?  python -I ops/context_check.py <dir> <reader> <first> <last>"""
import json
import os
import sys

d, reader, a, b = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
index = json.load(open(os.path.join(d, "index.json"), encoding="utf-8"))
for n in range(a, b + 1):
    name = f"batch-{n:02d}"
    want = {i for i, x in index.items() if x == name}
    if not want:
        continue
    p = os.path.join(d, reader, name + ".jsonl")
    if not os.path.exists(p):
        print(name, "NO FILE")
        continue
    got, bad = [], 0
    for l in open(p, encoding="utf-8"):
        if l.strip():
            try:
                got.append(json.loads(l)["id"])
            except (json.JSONDecodeError, KeyError, TypeError):
                bad += 1
    ok = set(got) == want and len(got) == len(want) and not bad
    print(name, "ok" if ok else f"INCOMPLETE: missing {sorted(want - set(got))}, unknown {sorted(set(got) - want)}, unreadable lines {bad}")

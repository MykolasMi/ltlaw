"""Are the answer files of these batches complete, and is there room on the disks?
  python -I ops/readers_check.py laws100|laws-rest|laws-again|candidates <first> <last>      prints only what is missing; "STOP" means: launch nothing more"""
import json
import os
import shutil
import sys

kind, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "out", "v12", kind)
index = json.load(open(os.path.join(root, "index.json"), encoding="utf-8"))
todo = []
FIRST = "0001" if kind == "laws-again" else "01"
for n in range(a, b + 1):
    name = f"batch-{n:0{4 if kind == 'laws-again' else 2}d}"
    p = os.path.join(root, "haiku", name + ".jsonl")
    want = None if kind == "laws100" else set(index.get(name, {})) if kind in ("laws-rest", "laws-again") else {i for i, x in index.items() if x == name}
    if (kind == "laws100" and name not in index) or want == set():
        continue
    got, bad = [], 0
    if os.path.exists(p):
        for l in open(p, encoding="utf-8"):
            if l.strip():
                try:
                    g = json.loads(l)
                    got.append(g["law"] if kind in ("laws-rest", "laws-again") and g["kind"] else g["id"] if want is not None else g["kind"])
                except (json.JSONDecodeError, KeyError, TypeError):
                    bad += 1
    if not got or bad or (want is not None and set(got) != want):
        todo.append(name[6:] + ("" if not got and not bad else f" (unreadable lines: {bad}" + (f", missing: {len(want - set(got))}" if want is not None else "") + ")"))
free = shutil.disk_usage("C:/").free / 2**20
print("to do or to repeat:", ", ".join(todo) if todo else "nothing, all complete")
print("batch files reachable:", os.path.exists(f"E:/ltlaw/readers/{kind}/batch-{FIRST}.md"), "| free on C:", round(free), "MB")
if free < 220 or not os.path.exists(f"E:/ltlaw/readers/{kind}/batch-{FIRST}.md"):
    print("STOP")

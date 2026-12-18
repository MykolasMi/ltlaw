"""The new reports of the second search with both readings, strongest first.   python -I ops/again_list.py <kinds, comma> <sure, comma> <verdicts, comma> [skip ids file]"""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.path[:0] = [".", "ops"]
import law_verdicts as V  # noqa: E402

kinds, sure, verdicts = (a.split(",") for a in sys.argv[1:4])
seen = set(open(sys.argv[4], encoding="utf-8").read().split()) if len(sys.argv) > 4 and os.path.exists(sys.argv[4]) else set()
R = V.load()
out = [r for r in R.values() if r["src"].startswith("again-") and r["kind"] in kinds and r["sure"] in sure and str(r.get("second")) in verdicts and r["id"] not in seen]
out.sort(key=lambda r: (r["law"], r["at"] or 0))
for r in out:
    s = " SMALL" if r.get("small") else ""
    print(f"{r['id']} {r['law'].replace('Lietuvos Respublikos ', '')[:70]} | {r['art']} | {r['kind']}/{r['sure']}/{r.get('second')}{s}{' near ' + ','.join(r['near'][:3]) if r.get('near') else ''}\n  Q: {r['quote'][:230]}\n  A: {(r.get('against') or '')[:230]}\n  1: {r['why'][:260]}\n  2: {(r.get('second_why') or '')[:220]}")
print(len(out))
if len(sys.argv) > 4:
    open(sys.argv[4], "a", encoding="utf-8").write("\n".join(r["id"] for r in out) + "\n")

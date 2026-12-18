"""Both readings of every report from the whole-law reading, in one file.   python -I ops/law_verdicts.py -> out/v12/law-verdicts.json"""
import collections
import glob
import json
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.path[:0] = [".", "ops"]
import context_collect as C  # noqa: E402


def load():
    R = json.load(open("out/v12/law-reports.json", encoding="utf-8"))
    for p in sorted(glob.glob("out/v12/law-second/haiku/*.jsonl")):
        for x in C.lines(p)[0]:
            if x.get("id") in R:
                R[x["id"]].update(second=C.verdict(x), second_why=x.get("why") or "", second_more=x.get("more") or "", second_other=x.get("other") or "",
                                  small="small" in (x.get("why") or "").lower())
    return R


if __name__ == "__main__":
    R = load()
    json.dump(R, open("out/v12/law-verdicts.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    t = collections.defaultdict(collections.Counter)
    for r in R.values():
        t[r["kind"]][r.get("second")] += 1
    print(len(R), dict(collections.Counter(r.get("second") for r in R.values())))
    for k, c in t.items():
        print(" ", k, dict(c), "| error, not small, first reader high or medium:", sum(1 for r in R.values() if r["kind"] == k and r.get("second") == "error" and not r["small"] and r["sure"] != "low"))

"""One reader's answers on a set of law cards, counted per class and tier (ltlaw.verify needs two readers).

    python -I ops/one_reader.py <out_dir> <reader>        e.g. out/main-01-verify haiku
Checks every card has exactly one valid answer; writes <out_dir>/verdicts/<reader>-summary.json. Changes no rule.
"""
import collections
import glob
import json
import os
import sys

VALS = ("yes", "no", "unclear")


def main(out, who):
    sample = {}
    for line in open(f"{out}/sample.jsonl", encoding="utf-8"):
        r = json.loads(line)
        sample[r["id"]] = r
    batches = json.load(open(f"{out}/cards/index.json", encoding="utf-8"))["batches"]
    got, bad = {}, []
    for b, ids in batches.items():
        p = f"{out}/verdicts/{who}/{b}.json"
        if not os.path.exists(p):
            bad.append((b, "no file"))
            continue
        for a in json.load(open(p, encoding="utf-8")):
            i = str(a.get("id"))
            if i not in ids or i in got or a.get("fact") not in VALS or a.get("defect") not in VALS:
                bad.append((b, i))
            else:
                got[i] = a
    missing = sorted(set(sample) - set(got))
    tab = collections.defaultdict(collections.Counter)
    for i, a in got.items():
        t = tab[sample[i]["class"], sample[i]["tier"]]
        t["n"] += 1
        t["fact_" + a["fact"]] += 1
        t["defect_" + a["defect"]] += 1
        t["both"] += a["fact"] == "yes" and a["defect"] == "yes"
    print(f"{who}: answered {len(got)} of {len(sample)}; missing {len(missing)} {missing[:5]}; bad {bad[:5]}")
    print("class tier         n | fact y/n/? | defect y/n/? | both yes")
    for (c, tier), t in sorted(tab.items()):
        print(f"{c:<5} {tier:<10}{t['n']:>4} | {t['fact_yes']:>2}/{t['fact_no']:>2}/{t['fact_unclear']:>2} | "
              f"{t['defect_yes']:>2}/{t['defect_no']:>2}/{t['defect_unclear']:>2} | {t['both']}")
    json.dump({"reader": who, "answered": len(got), "missing": missing, "bad": bad,
               "table": {f"{c} {t}": dict(v) for (c, t), v in sorted(tab.items())}},
              open(f"{out}/verdicts/{who}-summary.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return sample, got


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sample, got = main(sys.argv[1], sys.argv[2])
    for tier in ("strong", "candidate"):
        print(f"\n-- {tier}")
        for i, a in sorted(got.items(), key=lambda x: (sample[x[0]]["class"], x[0])):
            s = sample[i]
            if s["tier"] == tier:
                print(f"{s['class']:<4}{i} {a['fact']:<7} {a['defect']:<7} {s['law'][21:75]:<54} | {a['why'][:120]}")

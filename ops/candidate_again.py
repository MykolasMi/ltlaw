"""Which answers about candidates need a second reading: open ones, and "no" for a reason that does not hold (a publication note taken for an
old edition, the word-for-word note taken for a contradiction).   python -I ops/candidate_again.py  -> out/v12/candidates-again.json"""
import collections
import glob
import json
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.path[:0] = [".", "ops"]
import context_collect as C  # noqa: E402

BAD = re.compile(r"Žin|publicat|label|mismatch|not shown|card shows|edition text", re.I)


def answers(d="out/v12/candidates"):
    M = json.load(open(d + "/meta.json", encoding="utf-8"))
    return M, {x["id"]: x for p in sorted(glob.glob(d + "/haiku/*.jsonl")) for x in C.lines(p)[0] if x.get("id") in M}


if __name__ == "__main__":
    M, V = answers()
    why = collections.Counter()
    out = []
    for i, x in V.items():
        v = C.verdict(x)
        r = "open" if v == "open" else "the tool is said to be wrong" if x["fact"] == "no" else "doubtful reason" if v == "not an error" and BAD.search((x.get("why") or "") + " " + (x.get("more") or "")) else None
        if r:
            why[r] += 1
            out.append(i)
    print("answers", len(V), "of", len(M), dict(collections.Counter(C.verdict(x) for x in V.values())), "| again:", len(out), dict(why))
    json.dump(out, open("out/v12/candidates-again.json", "w", encoding="utf-8"), indent=0)

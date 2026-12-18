"""Answers of the readers who saw whole articles: complete? do the quoted words really stand in the text? how do they compare with the
first reading and with the places read by hand?   python -I ops/context_collect.py <dir> <reader> <triage.jsonl> [<out.json>]"""
import collections
import glob
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, ".")
from ltlaw import cards as K  # noqa: E402

# read by hand in the whole text of the law (LOG 3.38-3.39): True - an error, False - not an error
BY_HAND = {"a751ea687536": False, "08533da0cb30": True, "cf984a71580d": True, "b301eae8cc2f": True, "bd25b47dd4e5": True, "fa7d8be63a41": True, "3c0a9a4c69e9": True,
           "fc90014e4212": True, "fc6b97847ea0": True, "92374b9b0f8f": True, "260bd3b436f2": True, "dde4fe59868a": True, "080f9f57457f": True, "0187a15a180c": True,
           "962e0a85f24e": True, "0c6d5871af18": True, "fc2f1f175965": True, "86b8d3173804": True, "ad28d5ef453c": True}


def verdict(v):
    """error | not an error | open. fact "no" means that the tool misread the law, whatever the reader says of the defect."""
    if v.get("fact") == "no" or v.get("defect") == "no":
        return "not an error"
    return "error" if v.get("defect") == "yes" and v.get("fact") == "yes" else "open"


def lines(p):
    out, bad = [], 0
    for l in open(p, encoding="utf-8"):
        l = l.strip()
        if not l or l.startswith("```"):
            continue
        try:
            out.append(json.loads(l))
        except json.JSONDecodeError:
            bad += 1
    return out, bad


def main(d, reader, triage, out=None):
    T = {t["id"]: t for t in (json.loads(x) for x in open(triage, encoding="utf-8"))}
    index = json.load(open(os.path.join(d, "index.json"), encoding="utf-8"))
    V, noq = {}, []
    for p in sorted(glob.glob(os.path.join(d, reader, "*.jsonl"))):
        name = os.path.basename(p)[:-6]
        want = [i for i, b in index.items() if b == name]
        got, bad = lines(p)
        src = open(os.path.join(d, "batches", name + ".md"), encoding="utf-8").read()
        flat = K.squash(re.sub(r"\[\[|\]\]|¶\d+", "", src))
        ids = [g.get("id") for g in got]
        if bad or set(ids) != set(want) or len(ids) != len(set(ids)):
            print("!", name, "unreadable lines", bad, "missing", sorted(set(want) - set(ids)), "unknown", sorted(set(ids) - set(want), key=str))
        for g in got:
            if g.get("id") in want:
                q = K.squash(re.sub(r"\[\[|\]\]|¶\d+", "", g.get("quote") or ""))
                g["quote_ok"] = bool(q) and all(x in flat for x in [K.squash(y) for y in re.split(r"\.\.\.|…|\[…\]", g.get("quote") or "")] if x)
                if g.get("defect") == "yes" and not g["quote_ok"]:
                    noq.append(g["id"])
                V[g["id"]] = g
    if out:
        json.dump(V, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print("answers", len(V), "| defect", dict(collections.Counter(v.get("defect") for v in V.values())), "| 'yes' without words of the law:", len(noq))
    known = {i: (BY_HAND.get(i) if i in BY_HAND else False) for i in V if i in BY_HAND or T[i].get("fixed")}
    tab = collections.Counter((known[i], verdict(V[i])) for i in known)
    print("read by hand:", {f"{'error' if k else 'not an error'} -> reader: {v}": n for (k, v), n in sorted(tab.items(), key=str)})
    print("all:", dict(collections.Counter(verdict(v) for v in V.values())))
    for i in known:
        old = T[i].get("ai") or {}
        if verdict(V[i]) != ("error" if known[i] else "not an error"):
            print("   differs", i, T[i]["class"], "by hand:", known[i], "| now:", V[i].get("defect"), "| first reading:", old, "|", V[i].get("why"))
    both = collections.Counter(((T[i].get("ai") or {}).get(reader) or "-", V[i].get("defect")) for i in V)
    print("first reading -> now:", {f"{a}->{b}": n for (a, b), n in sorted(both.items(), key=lambda x: -x[1])})
    return V


if __name__ == "__main__":
    main(*sys.argv[1:5])

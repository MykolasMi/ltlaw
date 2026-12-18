"""Collect the answers of the full-context readers for one act sample.

Usage: python -I ops/act_collect.py <run with sample_cards.json and readers-context/> <out json>
Prints the verdicts per stratum and every card of the main types that was not called an error: those are read by hand, never dropped."""
import collections
import glob
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import context_collect as C  # noqa: E402

MAIN = ("V1", "V1b", "V1bo", "V2", "V3", "L-m", "L-mo")


def stratum(card):
    return re.sub(r"^K-|-\d+$", "", card)


def main(run, out):
    cards = {c["id"]: c for c in json.load(open(os.path.join(run, "sample_cards.json"), encoding="utf-8"))["cards"]}
    got = {}
    for p in sorted(glob.glob(os.path.join(run, "readers-context", "haiku", "*.jsonl"))):
        for g in C.lines(p)[0]:
            if g["id"] in cards:
                got[g["id"]] = dict(g, verdict=C.verdict(g), card=cards[g["id"]]["card"])
    tab = collections.defaultdict(collections.Counter)
    for v in got.values():
        tab[stratum(v["card"])][v["verdict"]] += 1
    print("read", len(got), "of", len(cards), dict(collections.Counter(v["verdict"] for v in got.values())))
    for t, c in sorted(tab.items()):
        print(f"  {t:5}", dict(c))
    for k, v in sorted(got.items(), key=lambda x: x[1]["card"]):
        if stratum(v["card"]) in MAIN and v["verdict"] != "error":
            c = cards[k]
            print(f"\n{v['card']} {v['verdict']} | {str(c.get('law'))[20:75]} {c.get('target') or c.get('repealed_from') or ''} | {str(c.get('act_title') or c.get('act'))[:90]} | {str(v.get('why'))[:260]}")
    if len(got) == len(cards):
        json.dump(got, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
        print("\nwritten", out)
    else:
        print("\nnot complete, nothing written")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main(sys.argv[1], sys.argv[2])

"""Seeded-error experiment: repeal a cited live unit on purpose and see whether the checker notices.

usage: python -I run.py mutate <data_dir> <dev|test|all> <out.json> [per_law=5] [seed=1]

What it measures: of the internal references the grammar reads ("šio įstatymo N straipsnyje", "šio straipsnio M dalyje"),
how many would be reported - as strong, as candidate, or not at all - if their target lost force tomorrow.
What it does NOT measure: references the grammar never sees, and references to other laws.
The target is found by a direct lookup that does not use the checker's own resolver.
No real finding of any law is read or printed, so the experiment is safe to run on the held-out split.
"""
import collections
import csv
import json
import os
import random
import sys

from . import check as C
from . import flatcheck
from . import refs as R
from . import store
from .fetch import fname


def candidates(law):
    """(citing unit, reference, target unit, level) for simple internal references with an explicit number."""
    arts = collections.defaultdict(list)
    parts = collections.defaultdict(list)
    heads = {}
    for u in law["units"]:
        if u["kind"] == "article":
            arts[u["seg"], u["num"]].append(u)
            heads[u["seg"], u["art"]] = u["heading"]
        elif u["kind"] == "part" and not u["implicit"]:
            parts[u["seg"], u["art"], u["num"]].append(u)
    for u in law["units"]:
        if not u["text"] or u["repealed"] is not None or u["kind"] == "article":
            continue
        for r in R.extract(u["text"], heads.get((u["seg"], u["art"]), "")):
            if r["kind"] == "self" and r["art"] and r["art"]["nums"]:
                t = arts.get((u["seg"], r["art"]["nums"][0]), [])
                if len(t) == 1 and t[0]["repealed"] is None and t[0]["num"] != u["art"]:
                    yield u, r, t[0], "article"
            elif r["kind"] == "this_art" and r["part"] and r["part"]["nums"] and not r["part"].get("word"):
                t = parts.get((u["seg"], u["art"], r["part"]["nums"][0]), [])
                if len(t) == 1 and t[0]["repealed"] is None and t[0]["num"] != u.get("part"):
                    yield u, r, t[0], "part"


def main(data_dir, split, out_path, per_law="5", seed="1"):
    per_law = int(per_law)
    corpus = [r for r in csv.DictReader(open(f"{data_dir}/corpus.csv", encoding="utf-8", newline="")) if split in ("all", r["split"])]
    titles = C.Titles(f"{data_dir}/titles.csv")
    res = {"seeded": collections.Counter(), "strong": collections.Counter(), "candidate": collections.Counter(),
           "missed": collections.Counter(), "weak": collections.Counter(), "missed_outcome": collections.Counter()}
    laws = 0
    for row in corpus:
        p = store.page(data_dir, "raw", fname(row["doc_id"]) + ".html")
        if not store.has(p):
            continue
        law = flatcheck.read(store.text(p), row["doc_id"])
        meta = {"doc_id": row["doc_id"], "title": row["title"], "priimtas": row["priimtas"], "flags": C.law_flags(law, row["title"])}
        cand = list(candidates(law))
        if not cand:
            continue
        laws += 1
        rng = random.Random(f"{seed}|{row['doc_id']}")
        for u, r, t, level in rng.sample(cand, min(per_law, len(cand))):
            t["repealed"] = "2099-01-01"
            try:
                outcome, fs = C.check_ref(r, law, u, meta, lambda d: None, titles)
            finally:
                t["repealed"] = None
            hit = [f for f in fs if f["status"].startswith("repealed") and f["level"] == level
                   and (f["tgt"] or {}).get("art") == t["art"] and (level == "article" or f["tgt"].get("part") == t["num"])]
            res["seeded"][level] += 1
            if not hit:
                res["missed"][level] += 1
                res["missed_outcome"][outcome] += 1
            else:
                res[hit[0]["tier"]][level] += 1
                for w in hit[0]["weak"]:
                    res["weak"][w] += 1
    out = {k: dict(v) for k, v in res.items()}
    out.update(split=split, per_law=per_law, seed=seed, laws_with_candidates=laws)
    json.dump(out, open(out_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    n = sum(res["seeded"].values())
    print(f"seeded {n} in {laws} laws: strong {sum(res['strong'].values())}, candidate {sum(res['candidate'].values())}, "
          f"missed {sum(res['missed'].values())}")
    print("weak:", dict(res["weak"].most_common(8)), "| missed:", dict(res["missed_outcome"]))


if __name__ == "__main__":
    main(*sys.argv[1:6])

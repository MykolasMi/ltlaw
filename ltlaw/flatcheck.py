"""How well does the reading without a block tree (parse.parse_flat) agree with the register's block tree?

usage: python -I run.py flatcheck <data_dir> <dev|test|all> <out.json> [quick]

Every law of the split whose page has the block tree is read twice: as it is, and with the tree hidden
(the block ids renamed, nothing else touched). The first reading is the answer, the second is measured:
articles, parts and points found, missed and invented, and whether the whole text of an article landed in
the same units. Each rule of the flat reading (parse.OPT) is also measured alone and left out, unless
"quick" is given. The list of articles on which the two readings disagree is written out: some of them
are faults of the tree reading, not of the flat one, so the list is worth reading.

The rules were made on the dev split only. Nothing here looks at findings.
"""
import collections
import csv
import json
import os
import re
import sys

from . import parse as P
from . import store
from .fetch import fname

KEYS = tuple(P.OPT)
HIDE_RE = re.compile(r'''id=(["']?)part_''')


def hide_tree(page_text):
    return HIDE_RE.sub(r"id=\1xpart_", page_text)


def shape(law):
    """(articles, parts by article, points by article, squeezed text by article)"""
    arts, parts, points = set(), collections.defaultdict(set), collections.defaultdict(set)
    text = collections.defaultdict(str)
    for u in law["units"]:
        k = (u["seg"], u["art"])
        if u["kind"] == "article":
            arts.add(k)
        elif u["kind"] == "part":
            parts[k].add(u["part"])
        elif u["kind"] == "point":
            points[k].add((u["part"], u["point"]))
        text[k] += u["text"]
    return arts, parts, points, {k: re.sub(r"\s+", "", v) for k, v in text.items()}


def read(page_text, doc=""):
    """The law as the reference check reads it: parse(), and on a page with a block tree also the set of articles
    whose parts or points come out differently when the same page is read without the tree
    (law["readings_differ"]). The register's blocks are sometimes nested wrongly - a part outside its article,
    or inside the part before it - and then the tree reading loses a unit that is plainly in the text."""
    law = P.parse(page_text, doc)
    law["readings_differ"] = frozenset()
    if not law["flat_page"]:
        _, differ = compare(law, P.parse(hide_tree(page_text), doc))
        law["readings_differ"] = frozenset((d["seg"], d["art"]) for d in differ)
    return law


def compare(tree, flat):
    ta, tp, tq, tt = shape(tree)
    fa, fp, fq, ft = shape(flat)
    c = collections.Counter(laws=1, articles_tree=len(ta), articles_flat=len(fa), articles_both=len(ta & fa))
    differ = [{"seg": k[0], "art": k[1], "only": "tree" if k in ta else "flat"} for k in sorted(ta ^ fa, key=str)]
    for k in sorted(ta & fa, key=lambda k: (k[0], P.num_key(k[1]))):
        same_parts, same_points = tp[k] == fp[k], tq[k] == fq[k]
        same = same_parts and same_points and tt.get(k, "") == ft.get(k, "")
        c["parts_tree"] += len(tp[k]); c["parts_found"] += len(tp[k] & fp[k])
        c["parts_missed"] += len(tp[k] - fp[k]); c["parts_invented"] += len(fp[k] - tp[k])
        c["points_tree"] += len(tq[k]); c["points_found"] += len(tq[k] & fq[k])
        c["points_missed"] += len(tq[k] - fq[k]); c["points_invented"] += len(fq[k] - tq[k])
        c["articles_same_parts"] += same_parts; c["articles_same_points"] += same_points; c["articles_same"] += same
        if not (same_parts and same_points):
            differ.append({"seg": k[0], "art": k[1],
                           "parts_only_tree": sorted(tp[k] - fp[k], key=str), "parts_only_flat": sorted(fp[k] - tp[k], key=str),
                           "points_only_tree": sorted(map(list, tq[k] - fq[k]), key=str), "points_only_flat": sorted(map(list, fq[k] - tq[k]), key=str)})
    differ.sort(key=lambda d: (d["seg"], P.num_key(d["art"])))
    c["laws_same_structure"] = int(ta == fa and not differ)
    c["laws_same"] = int(ta == fa and c["articles_same"] == len(ta))
    return dict(c), differ


def variants(quick):
    on = {k: True for k in KEYS}
    out = [("all rules", on)]
    if not quick:
        out.append(("no rule", {k: False for k in KEYS}))
        out += [("only " + k, {x: x == k for x in KEYS}) for k in KEYS]
        out += [("all but " + k, {x: x != k for x in KEYS}) for k in KEYS]
    return out


def one(data_dir, doc, quick):
    p = store.page(data_dir, "raw", fname(doc) + ".html")
    if not store.has(p):
        return doc, "no_page", None
    t = store.text(p, "replace")
    P.OPT.update({k: True for k in KEYS})
    tree = P.parse(t, doc)
    if tree["flat_page"]:
        return doc, "no_tree", None
    if not tree["structure_ok"]:
        return doc, "tree_structure_not_ok", None
    hidden, res = hide_tree(t), {}
    try:
        for name, opt in variants(quick):
            P.OPT.update(opt)
            # the tree is read with every rule on: it is the answer the variants are held against
            res[name] = compare(tree, P.parse(hidden, doc))
    finally:
        P.OPT.update({k: True for k in KEYS})
    return doc, "measured", res


def main(data_dir, split, out_path, quick=""):
    quick = quick == "quick"
    docs = [r["doc_id"] for r in csv.DictReader(open(os.path.join(data_dir, "corpus.csv"), encoding="utf-8", newline=""))
            if split == "all" or r["split"] == split]
    names = [n for n, _ in variants(quick)]
    tot = {n: collections.Counter() for n in names}
    state, differ = collections.Counter(), {}
    for i, d in enumerate(docs):
        doc, st, res = one(data_dir, d, quick)
        state[st] += 1
        if i % 50 == 49:
            print(f"  {i + 1} of {len(docs)} laws", file=sys.stderr, flush=True)
        if res is None:
            continue
        for n in names:
            tot[n].update(res[n][0])
        if res["all rules"][1]:
            differ[doc] = res["all rules"][1]
    out = {"split": split, "laws": dict(state), "rules": list(KEYS), "totals": {n: dict(tot[n]) for n in names},
           "articles_that_differ": dict(sorted(differ.items()))}
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    cols = ("parts_found", "parts_missed", "parts_invented", "points_found", "points_missed", "points_invented", "articles_same", "laws_same")
    a = tot["all rules"]
    print(f"{split}: {dict(state)}")
    print(f"articles {a['articles_both']} of {a['articles_tree']}; parts in the tree {a['parts_tree']}; points {a['points_tree']}")
    print("rules".ljust(22) + " ".join(c.rjust(15) for c in cols))
    for n in names:
        print(n.ljust(22) + " ".join(str(tot[n][c]).rjust(15) for c in cols))
    print(f"articles on which the readings disagree: {sum(map(len, differ.values()))} in {len(differ)} laws -> {out_path}")


if __name__ == "__main__":
    main(*sys.argv[1:5])

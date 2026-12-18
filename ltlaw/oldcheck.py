"""How well a real old page without a block tree is read: held against a later edition of the same law that has a tree.

flatcheck.py hides the tree of a page that has one; that measures the rules, but on pages of today. Here the page is a
real old one. For a law that has editions of both kinds, the last edition without a tree is read as it is and compared,
article by article, with the first later edition that has a tree. An article is compared only if the later edition names
no amending act under it that the old page does not mention anywhere (otherwise the article was amended in between and
the two texts need not agree). What is left over is listed, not explained away: an old page also prints wordings that
were not yet in force, and then the later edition is not the same text.

    python -I run.py oldcheck <data_dir> <dev|test|all> <out.json>

Only the structure is read; nothing is checked and no finding is made.
"""
import collections
import csv
import json
import re
import sys

from . import flatcheck as FC
from . import parse as P
from . import store
from .consol import digest
from .corpus import chosen
from .fetch import fname


def _page(data_dir, doc, eid):
    return store.text(store.page(data_dir, "editions", fname(doc), eid + ".html"), "replace")


def pairs(data_dir, doc):
    """(edition without a tree, first later edition with one), for every stored edition without a tree"""
    eds = []
    for e in store.read_json(f"{data_dir}/editions/{fname(doc)}/index.json") or []:
        p = store.page(data_dir, "editions", fname(doc), e["id"] + ".html")
        if store.has(p):
            eds.append(dict(e, tree='id="part_' in store.text(p, "replace")))
    eds.sort(key=lambda e: e["from"])
    out = []
    for f in eds:
        later = [t for t in eds if t["tree"] and t["from"] > f["from"]]
        if not f["tree"] and later:
            out.append((f, later[0]))
    return out


def one(data_dir, doc, f, t, cache):
    if t["id"] not in cache:
        cache.clear()
        law = P.parse(_page(data_dir, doc, t["id"]), doc)
        cache[t["id"]] = (law, FC.shape(law), digest(law))
    tl, (ta, tp, tq, tx), tdig = cache[t["id"]]
    raw = _page(data_dir, doc, f["id"])
    fl = P.parse(raw, doc)
    fa, fp, fq, fx = FC.shape(fl)
    seen = re.sub(r"\s+", "", re.sub(r"<[^>]+>", " ", raw))
    c = collections.Counter(structure_ok=int(fl["structure_ok"]))
    differ = []
    for k in sorted(ta | fa, key=lambda k: (k[0], P.num_key(k[1]))):
        amended = any(re.sub(r"\s+", "", a) not in seen for a in tdig.get(k, {"acts": ()})["acts"])
        if k not in ta or k not in fa:
            c["only_later" if k in ta else "only_old", "amended" if amended else "no_new_act"] += 1
            if not amended:
                differ.append({"seg": k[0], "art": k[1], "only": "later" if k in ta else "old"})
            continue
        if amended:
            c["amended_in_between"] += 1
            continue
        same = tp[k] == fp[k] and tq[k] == fq[k]
        same_text = tx.get(k, "") == fx.get(k, "")
        c["articles"] += 1
        c["same_structure"] += same
        c["same_text"] += same_text
        c["same_both"] += same and same_text
        c["parts"] += len(tp[k]); c["parts_missed"] += len(tp[k] - fp[k]); c["parts_invented"] += len(fp[k] - tp[k])
        c["points"] += len(tq[k]); c["points_missed"] += len(tq[k] - fq[k]); c["points_invented"] += len(fq[k] - tq[k])
        if not same:
            differ.append({"seg": k[0], "art": k[1], "same_text": same_text,
                           "parts_only_later": sorted(tp[k] - fp[k], key=str), "parts_only_old": sorted(fp[k] - tp[k], key=str),
                           "points_only_later": sorted(map(list, tq[k] - fq[k]), key=str), "points_only_old": sorted(map(list, fq[k] - tq[k]), key=str)})
    return {"doc": doc, "old": f["id"], "old_from": f["from"], "later": t["id"], "later_from": t["from"],
            "counts": {(k if isinstance(k, str) else "/".join(k)): v for k, v in c.items()}, "differ": differ}


def total(rows):
    c = collections.Counter(pairs=len(rows))
    for r in rows:
        c.update(r["counts"])
    return dict(c)


def main(data_dir, split, out_path):
    corpus = chosen(list(csv.DictReader(open(f"{data_dir}/corpus.csv", encoding="utf-8", newline=""))), split)
    rows = []
    for n, r in enumerate(corpus):
        cache = {}
        for f, t in pairs(data_dir, r["doc_id"]):
            rows.append(one(data_dir, r["doc_id"], f, t, cache))
        if n % 50 == 49:
            print(f"{n + 1}/{len(corpus)} laws", file=sys.stderr, flush=True)
    last = {}
    for r in rows:
        if r["doc"] not in last or r["old_from"] > last[r["doc"]]["old_from"]:
            last[r["doc"]] = r
    out = {"split": split, "laws_with_both_kinds": len(last), "last_old_page_of_each_law": total(list(last.values())),
           "every_old_page": total(rows), "pairs": rows}
    json.dump(out, open(out_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for name in ("last_old_page_of_each_law", "every_old_page"):
        t = out[name]
        print(f"{name}: {t['pairs']} pages; articles compared {t.get('articles', 0)}, same structure {t.get('same_structure', 0)}, "
              f"same text too {t.get('same_both', 0)}; parts {t.get('parts', 0)} (missed {t.get('parts_missed', 0)}, invented {t.get('parts_invented', 0)}); "
              f"points {t.get('points', 0)} (missed {t.get('points_missed', 0)}, invented {t.get('points_invented', 0)})")


if __name__ == "__main__":
    main(*sys.argv[1:4])

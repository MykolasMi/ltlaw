"""Cards for the check of reports that two AI readers call errors and nobody has looked at in the text: whole articles, the quoted words marked with [[ ]].
python -I ops/deep_cards.py <batch no.> <size> <files>   batch 1 = the first <size> of one fixed random order (seed 20261217), batch 2 = the next ones, ...
Writes out/v12/deep/cards-<batch>-<k>.md and out/v12/deep/pool.json (the whole order). Out of the pool: small ones, numbered ones, duplicates, places already judged."""
import json
import os
import random
import sys

os.environ["LTLAW_OFFLINE"] = "1"
sys.stdout.reconfigure(encoding="utf-8")
sys.path[:0] = [".", "ops"]
import fulltext as FT  # noqa: E402
import law_verdicts as V  # noqa: E402
import whole_law_findings as W  # noqa: E402

CAP, OUT = 9000, "out/v12/deep"
batch, size, files = map(int, sys.argv[1:4])
R = V.load()
known = {f[1] for f in W.F} | set(W.SAME) | set(W.ON_PAGE) | set(W.HAND)
pool = sorted(i for i, r in R.items() if r["second"] == "error" and not r.get("small") and i not in known)
if os.path.exists(f"{OUT}/pool.json"):
    order = json.load(open(f"{OUT}/pool.json", encoding="utf-8"))
else:
    order = list(pool)
    random.Random(20261217).shuffle(order)
    json.dump(order, open(f"{OUT}/pool.json", "w", encoding="utf-8"))
ids = order[(batch - 1) * size: batch * size]


def block(doc, quote, art=""):
    """-> (block number, the article with the quote marked; a very long one cut around the quote)"""
    i, m = FT.locate(doc, quote, art)
    if i is None:
        return None, "(quote not found by the script; search the law with fulltext.raw)"
    b, (k, a, z) = FT.law(doc)[i], m[0][:3]
    L = list(b[2])
    L[k] = L[k][:a] + "[[" + L[k][a:z] + "]]" + L[k][z:]
    lo = hi = k
    n = len(L[k])
    while n < CAP and (lo > 0 or hi < len(L) - 1):
        if lo > 0:
            lo -= 1
            n += len(L[lo])
        if hi < len(L) - 1:
            hi += 1
            n += len(L[hi])
    t = "\n".join(L[lo:hi + 1])
    return i, f"{b[1]}\n" + ("(… earlier lines cut)\n" if lo else "") + t + ("\n(… later lines cut)" if hi < len(L) - 1 else "")


def card(i):
    r = R[i]
    k1, t1 = block(r["doc"], r["quote"], "")
    out = [f"### {i}", f"LAW: {r['law']} (doc {r['doc']})", f"PLACE: {r['art']} | kind: {r['kind']} | first reader sure: {r['sure']}"]
    for key in ("what", "why", "problem", "note", "claim"):
        if r.get(key):
            out.append(f"FIRST READER ({key}): {r[key]}")
    out += [f"SECOND READER: {r.get('second_why') or '-'}", f"ARTICLE WITH THE QUOTE:\n{t1}"]
    if r.get("against"):
        k2, t2 = block(r["doc"], r["against"], "")
        out.append("SECOND PLACE: in the same article: [[" + r["against"] + "]]" if k2 is not None and k2 == k1 else f"SECOND PLACE:\n{t2}")
    return "\n".join(out)


if __name__ == "__main__":
    part = -(-len(ids) // files)
    total = 0
    for f in range(files):
        mine = ids[f * part:(f + 1) * part]
        t = "\n\n".join(card(i) for i in mine)
        total += len(t)
        open(f"{OUT}/cards-{batch}-{f + 1}.md", "w", encoding="utf-8").write(t)
        print(f"cards-{batch}-{f + 1}.md", len(mine), "reports", len(t), "characters", t.count("not found by the script"), "not found")
    print("pool now", len(pool), "| order", len(order), "| average characters per report", total // max(1, len(ids)))

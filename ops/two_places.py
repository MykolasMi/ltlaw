"""Both places of a report in the law's own words, for checking by hand.   python -I ops/two_places.py <id>[:width] ... ; extra places: <id>=art/part/point,art/part"""
import os
import re
import sys

os.environ["LTLAW_OFFLINE"] = "1"
sys.stdout.reconfigure(encoding="utf-8")
sys.path[:0] = [".", "ops"]
import fulltext as FT  # noqa: E402
import law_verdicts as V  # noqa: E402
import show_place as S  # noqa: E402

R = V.load()


def words(doc, q, art="", w=230):
    i, m = FT.locate(doc, q, art)
    if i is None:
        return "NOT FOUND"
    b = FT.law(doc)[i]
    k, a, z = m[0][0], m[0][1], m[0][2]
    l = b[2][k]
    return f"({b[1][:60]}) …{l[max(0, a - w):a]}[[{l[a:z]}]]{l[z:z + w]}…"


for arg in sys.argv[1:]:
    arg, _, places = arg.partition("=")
    i, _, w = arg.partition(":")
    r, w = R[i], int(w or 230)
    print(f"## {i} {r['law'].replace('Lietuvos Respublikos ', '')[:60]} | {r['art']}")
    if w:
        print("  Q", words(r["doc"], r["quote"], "", w))
        if r.get("against"):
            print("  A", words(r["doc"], r["against"], "", w))
    if places:
        S.show(r["doc"], places.split(","), 520)

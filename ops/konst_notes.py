"""Register notes saying that the Constitutional Court found the text contrary to the Constitution, in all laws in force.
  python -I ops/konst_notes.py -> out/v12/konst.json
A note may stay after the text was repaired, so each one is compared with today's text by hand (ops/whole_law_findings.py, type KT)."""
import csv
import json
import os
import re
import sys

os.environ["LTLAW_OFFLINE"] = "1"
sys.path[:0] = [".", "ops"]
import context_cards as X  # noqa: E402
import law_parts as L  # noqa: E402

NOTE = re.compile(r"[*\s]*(TAR pastaba|Pastaba|\d*\.?\s*Pripažinti)")
ART = re.compile(r"\d+(\.\d+)?(\^\d+)? straipsnis")


def notes():
    out = []
    for r in csv.DictReader(open("data/corpus.csv", encoding="utf-8")):
        ls = L.clean(X.raw(r["doc_id"]))
        for i, l in enumerate(ls):
            if re.search(r"prieštara(uja|vo|ujanči\w+) ", l) and "Konstitucij" in l and NOTE.match(l):
                art = next((x for x in ls[i::-1] if ART.match(x)), "?")
                out.append(dict(doc=r["doc_id"], law=r["title"], art=art, note=l))
    return out


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    N = notes()
    json.dump(N, open("out/v12/konst.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print(len(N), "notes in", len({n["doc"] for n in N}), "laws")

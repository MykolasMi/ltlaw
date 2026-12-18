"""Repealed-law cards with the proof they lacked: the register's own record of the cited law. Launches no reader.

    python -I ops/l_cards.py <run_dir> <copy_dir> [N]

Takes the first N cards of stratum L-m from <run_dir>/sample_cards.json (the order fixed before the run), adds the register record
(status, in force from, no longer in force from) and every other law of the same title in force on the copy day, and writes
<run_dir>/reread-L/readers/batches/batch-01.md in the form ops/readers2.py collects (collect <run_dir>/reread-L <reader>).
"""
import json
import os
import re
import sqlite3
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import flatlaw as F  # noqa: E402
import readers2 as R  # noqa: E402
import vertical_sample as VS  # noqa: E402

KINDS = ("Įstatymas", "Konstitucija", "Kodeksas", "Statutas", "Konstitucinis įstatymas")
EXTRA = """Additional rule for these cards: "Registro įrašas" is the official register's own record of the cited law (status and dates).
Take it as proof of whether the law is in force. If another law of the same title is in force today, it is listed; then ask whether
the sentence can be read as meaning that newer law, and say so in the note.

---

"""


def norm(t):
    return re.sub(r"\s+", " ", re.sub(r"^\s*Lietuvos Respublikos\s+", "", t or "", flags=re.I)).strip().lower()


def main(run, copy, n=20):
    today = F.pin_today(copy)
    db = sqlite3.connect("file:" + os.path.join(copy, "index.sqlite").replace("\\", "/") + "?mode=ro", uri=True)
    laws = db.execute("select dokumento_id, pavadinimas, galioj_busena, priimtas, isigalioja, negalioja, nuoroda from dok where rusis in (%s)"
                      % ",".join("?" * len(KINDS)), KINDS).fetchall()
    by_id = {r[0]: r for r in laws}
    cards = [c for c in json.load(open(os.path.join(run, "sample_cards.json"), encoding="utf-8"))["cards"]
             if c["stratum"] == "L-m" and c["rank"] <= n]
    body, index = [], {}
    for c in cards:
        r = by_id[c["law_doc"]]
        same = [x for x in laws if x[0] != r[0] and norm(x[1]) == norm(r[1]) and (x[4] or "9") <= today and not (x[5] and x[5] <= today)]
        add = (f"**Registro įrašas apie cituojamą įstatymą** ({r[6]}): {r[1]}; būsena – {r[2]}; priimtas {r[3]}; įsigaliojo {r[4]}; "
               f"nebegalioja nuo {r[5]}.\n\n**Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien:** "
               + ("; ".join(f"{x[1]}, priimtas {x[3]}, įsigaliojo {x[4]} ({x[6]})" for x in same) or "registre nerasta") + ".\n\n")
        text = "## " + VS.markdown([c]).split("\n## ", 1)[1]
        assert text.count("`fact`:") == 1
        body.append(text.replace("`fact`:", add + "`fact`:"))
        index[c["card"]] = "batch-01"
        print(c["card"], "|", r[1][:62], "|", r[2], r[5], "| same title in force:", len(same))
    out = os.path.join(run, "reread-L", "readers", "batches")
    os.makedirs(out, exist_ok=True)
    rules = R.RULES.rsplit("---", 1)[0] + EXTRA
    with open(os.path.join(out, "batch-01.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write(rules + "\n".join(body))
    json.dump({"n": n, "seed": VS.SEED, "cards": index}, open(os.path.join(out, "index.json"), "w", encoding="utf-8"), indent=1)
    print("cards", len(cards), "->", os.path.join(out, "batch-01.md"), os.path.getsize(os.path.join(out, "batch-01.md")), "bytes")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main(sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 20)

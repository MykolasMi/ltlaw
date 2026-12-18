"""Build the list of laws to check and split it into a tuning set and a held-out set.

usage: python -I -m ltlaw.corpus <meta.csv> <hits_smoke.json|-> <outdir>

corpus.csv : in-force base laws (no amending / ratifying acts), with split = dev | test
titles.csv : every law-level act ever registered (in force or not), for resolving references by title

The split is a pure function of the document id (SHA-256), so it cannot be nudged.
Laws whose findings were already looked at during exploration are forced into dev.
"""
import csv
import hashlib
import json
import sys

TYPES = {"Įstatymas", "Konstitucinis įstatymas", "Kodeksas", "Konstitucija", "Statutas"}
AMEND = ("pakeitimo", "papildymo", "pripažinimo netekus", "ratifikavimo", "denonsavimo",
         "įgyvendinimo įstatymo", "įsigaliojimo įstatymo")
DEV_SHARE = 3  # 1 law in 3 goes to dev
# read by hand during exploration (before any protocol existed), so they can never be test laws
KNOWN = {"TAR.2B866DFF7D43", "TAR.DE0B1FF26D01", "422c8b5042b811e6a8ae9e1795984391", "TAR.D16A5CA14164",
         "TAR.67B5099C5848", "TAR.D790096B17EE", "TAR.C54AFFAA7622", "f6d686707e7011e6b969d7ae07280e89",
         "TAR.B4FA4C56B8D5", "TAR.5368B592234C", "TAR.15C705E93776", "TAR.AB7AFE2F35B2", "TAR.EBB4FD337ADE"}


def chosen(rows, role):
    """The rows of corpus.csv that a run takes: "dev", "all", "test" (the held-out half without the laws already spent
    in a pilot test: those never return to it), or a named pilot set ("pilot:fin-test" or just "fin-test")."""
    if role == "all":
        return list(rows)
    if role == "dev":
        return [r for r in rows if r["split"] == "dev"]
    if role == "test":
        return [r for r in rows if r["split"] == "test" and not (r.get("pilot") or "").endswith("-test")]
    name = role[6:] if role.startswith("pilot:") else role
    return [r for r in rows if r.get("pilot") == name]


def split_of(doc_id):
    return "dev" if int(hashlib.sha256(doc_id.encode()).hexdigest(), 16) % DEV_SHARE == 0 else "test"


def main(meta_csv, seen_json, outdir):
    csv.field_size_limit(10 ** 9)
    seen = set(KNOWN)
    if seen_json != "-":
        hits = json.load(open(seen_json, encoding="utf-8"))
        seen |= {h["doc"] for h in hits}
    corpus, titles = [], []
    for r in csv.DictReader(open(meta_csv, encoding="utf-8", newline="")):
        if not r["dok_grupe"].startswith("valstyb") or r["rusis"] not in TYPES:
            continue
        low = r["pavadinimas"].lower()
        if any(a in low for a in AMEND):
            continue
        titles.append([r["dokumento_id"], r["rusis"], r["galioj_busena"], r["priimtas"][:10], r["isigalioja"][:10],
                       r["negalioja"][:10], r["atv_dok_nr"], r["pavadinimas"]])
        if r["galioj_busena"] == "galioja":
            forced = r["dokumento_id"] in seen
            corpus.append([r["dokumento_id"], r["rusis"], r["priimtas"][:10], r["atv_dok_nr"],
                           "dev" if forced else split_of(r["dokumento_id"]), int(forced), r["pavadinimas"]])
    corpus.sort()
    titles.sort()
    with open(f"{outdir}/corpus.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["doc_id", "rusis", "priimtas", "nr", "split", "forced_dev", "title"])
        w.writerows(corpus)
    with open(f"{outdir}/titles.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["doc_id", "rusis", "busena", "priimtas", "isigalioja", "negalioja", "nr", "title"])
        w.writerows(titles)
    n_dev = sum(1 for c in corpus if c[4] == "dev")
    print(f"corpus {len(corpus)} laws: dev {n_dev} (forced {sum(c[5] for c in corpus)}), test {len(corpus) - n_dev}; titles {len(titles)}")


if __name__ == "__main__":
    main(*sys.argv[1:4])

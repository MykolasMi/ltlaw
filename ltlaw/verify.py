"""Put the verifiers' answers together.

Each verifier reads the same cards on its own and writes <out_dir>/verdicts/<name>/<batch>.json:
a list of {"id", "fact": yes|no|unclear, "defect": yes|no|unclear, "why"}.

usage: python -I run.py verify merge <out_dir> <A> <B>          agreement, and the cards the two disagree on
       python -I run.py verify final <out_dir> <A> <B> [<C>]    majority label per finding, table per class
"""
import collections
import glob
import json
import os
import re
import sys

VALS = ("yes", "no", "unclear")


def load(out_dir, who):
    out = {}
    for p in sorted(glob.glob(f"{out_dir}/verdicts/{who}/*.json")):
        for r in json.load(open(p, encoding="utf-8")):
            v = {k: (str(r.get(k, "unclear")).strip().lower() if str(r.get(k, "")).strip().lower() in VALS else "unclear") for k in ("fact", "defect")}
            out[str(r["id"]).strip()] = dict(v, why=str(r.get("why", ""))[:200], src=os.path.basename(p))
    return out


def cards(out_dir):
    out = {}
    for p in sorted(glob.glob(f"{out_dir}/cards/*.md")):
        if os.path.basename(p).startswith("adjudication"):
            continue
        text = open(p, encoding="utf-8").read()
        head = text.split("### ")[0]
        for chunk in text.split("### ")[1:]:
            m = re.match(r"(\w+) · (\w+)", chunk)
            out[m.group(1)] = {"class": m.group(2), "text": "### " + chunk.strip(), "how": head.split("\n")[2], "batch": os.path.basename(p)[:-3]}
    return out


def kappa(pairs):
    n = len(pairs)
    if not n:
        return None
    po = sum(a == b for a, b in pairs) / n
    ca, cb = collections.Counter(a for a, _ in pairs), collections.Counter(b for _, b in pairs)
    pe = sum(ca[v] * cb[v] for v in VALS) / (n * n)
    return round((po - pe) / (1 - pe), 2) if pe < 1 else 1.0


def merge(out_dir, a, b):
    A, B, C = load(out_dir, a), load(out_dir, b), cards(out_dir)
    ids = sorted(C)
    missing = {a: [i for i in ids if i not in A], b: [i for i in ids if i not in B]}
    both = [i for i in ids if i in A and i in B]
    dis = [i for i in both if A[i]["fact"] != B[i]["fact"] or A[i]["defect"] != B[i]["defect"]]
    rep = {"cards": len(ids), "judged_by_both": len(both), "missing": {k: len(v) for k, v in missing.items()},
           "agree_fact": sum(A[i]["fact"] == B[i]["fact"] for i in both), "agree_defect": sum(A[i]["defect"] == B[i]["defect"] for i in both),
           "kappa_fact": kappa([(A[i]["fact"], B[i]["fact"]) for i in both]), "kappa_defect": kappa([(A[i]["defect"], B[i]["defect"]) for i in both]),
           "disagreements": len(dis)}
    body, last = ["# Kortelės: adjudication", "", "Du tikrintojai dėl šių kortelių nesutarė. Jų atsakymų nematai. Vertink savarankiškai, tik pagal kortelės tekstą.",
                  "fact: yes | no | unclear. defect: yes | no | unclear. why: iki 20 žodžių. Prieš kiekvieną klasių grupę pateikta jos taisyklė.", ""], None
    for i in sorted(dis + missing[a] + missing[b], key=lambda i: (C[i]["batch"], i)):
        if C[i]["how"] != last:
            last = C[i]["how"]
            body += ["## Taisyklė", last, ""]
        body += [C[i]["text"], ""]
    open(f"{out_dir}/cards/adjudication.md", "w", encoding="utf-8").write("\n".join(body))
    json.dump(dict(rep, ids=dis), open(f"{out_dir}/verdicts/merge.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(rep)


def final(out_dir, a, b, c=None):
    A, B, C = load(out_dir, a), load(out_dir, b), cards(out_dir)
    T = load(out_dir, c) if c else {}
    rows, table = [], collections.defaultdict(collections.Counter)
    for i in sorted(C):
        reissued = C[i]["batch"].startswith("recheck")  # votes on the earlier, faulty card are void
        live = lambda x: i in x and (not reissued or x[i]["src"].startswith("recheck"))  # noqa: E731
        votes = [x[i] for x in (A, B, T) if live(x)]
        lab = {}
        for k in ("fact", "defect"):
            cnt = collections.Counter(v[k] for v in votes).most_common()
            lab[k] = cnt[0][0] if cnt and (len(cnt) == 1 or cnt[0][1] > cnt[1][1]) else "unclear"
        kl = C[i]["class"]
        table[kl]["n"] += 1
        table[kl]["fact_" + lab["fact"]] += 1
        table[kl]["defect_" + lab["defect"]] += 1
        table[kl]["adjudicated"] += live(T)
        rows.append({"id": i, "class": kl, "fact": lab["fact"], "defect": lab["defect"],
                     "votes": {n: ({k: v for k, v in x[i].items() if k != "src"} if live(x) else None) for n, x in ((a, A), (b, B), (c, T)) if n},
                     "adjudicated": live(T), "reissued": reissued})
    json.dump({"verifiers": [a, b, c], "per_class": {k: dict(v) for k, v in sorted(table.items())}, "findings": rows},
              open(f"{out_dir}/verification.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    NAMES = {"A1": "nuoroda į netekusį galios vienetą (tas pats įstatymas)", "A2": "nuoroda į neesantį vienetą (tas pats įstatymas)",
             "C1": "nuoroda į netekusį galios vienetą (kitas įstatymas)", "C2": "nuoroda į neesantį vienetą (kitas įstatymas)",
             "B": "nuoroda į nebegaliojantį įstatymą", "B2": "paminėtas nebegaliojantis įstatymas", "D": "tekstas senesnis už dabartinį to pavadinimo aktą",
             "G1": "pasikartojantis numeris", "E1": "neįmanoma data", "S1": "pasenęs nutarimo teisinis pagrindas", "S2": "nuoroda veda nebe į tą tekstą",
             "S3a": "suvestinė redakcija pasikeitė be keičiančio akto", "S4a": "sąvokos nėra nurodytame įstatyme", "S4b": "sąvokos nėra nurodytoje dalyje",
             "S5": "nebeveikianti institucija", "S6a": "vienetas nurodo pats save", "S6b": "abipusis nukreipimas"}
    md = ["# Bandomojo etapo tikrinimo ataskaita", "",
          f"Tikrintojai: {a}, {b}" + (f"; ginčytinas korteles sprendė {c}" if c else "") + ". Žymos – DI tikrintojų, ne teisininko. „Faktas“ – ar įrankio teiginys apie tekstą teisingas; „trūkumas“ – ar tai taisytina.", "",
          "| Klasė | Ką reiškia | Radinių | Faktas: taip / ne / neaišku | Trūkumas: taip / ne / neaišku | Spręsta trečio |", "|---|---|---|---|---|---|"]
    for k, v in sorted(table.items()):
        md.append(f"| {k} | {NAMES.get(k, '')} | {v['n']} | {v['fact_yes']} / {v['fact_no']} / {v['fact_unclear']} | {v['defect_yes']} / {v['defect_no']} / {v['defect_unclear']} | {v['adjudicated']} |")
    for title, want in (("Tikrintojų patvirtinti trūkumai", "yes"), ("Neaiškūs (teisininkui)", "unclear"), ("Atmesti", "no")):
        md += ["", f"## {title}", ""]
        for r in sorted((r for r in rows if r["defect"] == want), key=lambda r: (r["class"], r["id"])):
            t = C[r["id"]]["text"].split("\n")
            akt = next((x[7:] for x in t if x.startswith("Aktas: ")), "")
            cl = next((x[10:] for x in t if x.startswith("Teiginys: ")), "")
            src = next((x[10:] for x in t if x.startswith("Šaltinis: ")), "")
            why = "; ".join(f"{n}: {v['why']}" for n, v in r["votes"].items() if v and v.get("why"))
            md.append(f"- **{r['class']}** `{r['id']}` {akt} — {cl}" + (f"  \n  Tikrintojai: {why[:420]}" if want != "no" else "") + (f"  \n  {src}" if want == "yes" else ""))
    open(f"{out_dir}/pilot_report.md", "w", encoding="utf-8").write("\n".join(md) + "\n")
    for k, v in sorted(table.items()):
        print(k.ljust(4), "n", str(v["n"]).rjust(3), "| faktas taip/ne/?", v["fact_yes"], v["fact_no"], v["fact_unclear"],
              "| trūkumas taip/ne/?", v["defect_yes"], v["defect_no"], v["defect_unclear"], "| ginčyta", v["adjudicated"])


if __name__ == "__main__":
    {"merge": merge, "final": final}[sys.argv[1]](*sys.argv[2:])

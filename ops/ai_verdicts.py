"""What the AI readers said about every candidate on the page, joined to its card (act + type of finding).
Later readings replace earlier ones only where the place was read again on purpose (ops/candidate_again.py); both answers are kept.
  python -I ops/ai_verdicts.py   -> out/v12/candidate-verdicts.json"""
import collections
import glob
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.path[:0] = [".", "ops"]
import candidate_again as G  # noqa: E402
import context_collect as C  # noqa: E402
import radiniai_vertical as RV  # noqa: E402

RUNS = ("v3-dev", "v3-test1", "v3-test2")
# reasons for "not an error" in the readers' English words -> the Lithuanian words on the page; the reader's own words stay next to them
WHY = (("sąmoningai cituojama ankstesnė įstatymo redakcija", r"deliberat|(names|cites|refers to) the (earlier|old|pre-|19|20)\S* ?(edition|redaction|version)|earlier edition|explicitly (names|cites)"),
       ("pavyzdys, šablonas arba kito akto pavadinimas, ne tikra nuoroda", r"model|example|sample|quoted|title of|bill title|form title|fragment of the act's title|'Pvz"),
       ("vienkartinis aktas, jau įvykdytas", r"one-off|one-time|already carried out|individual (act|decision)|completed|one-year"),
       ("kalbama apie praeitį arba pereinamąjį laiką", r"\bpast\b|historical|transitional|describes|at the time|report(s|ed)?\b|speaks of|then-"),
       ("įrankis klydo", r"tool|claim (is|does)|does not match"))


def reason(x):
    for lt, pat in WHY:
        if re.search(pat, x.get("why") or "", re.I):
            return lt
    return "kita priežastis"


def main():
    read = {}
    for r in RUNS:
        for p in sorted(glob.glob(f"out/{r}/act-context-readings*.json")):
            read.update(json.load(open(p, encoding="utf-8")))
    _, first = G.answers()
    read.update(first)
    again = G.answers("out/v12/candidates-again")[1] if os.path.exists("out/v12/candidates-again/meta.json") else {}
    place, n = {}, collections.Counter()
    for r in RUNS:
        for l in open(f"E:/ltlaw/runs/{r}/findings.jsonl", encoding="utf-8"):
            f = json.loads(l)
            if f["id"] in read and RV.ptype(f):
                place[f["id"]] = (f["doc"], RV.ptype(f)[0], f.get("target_doc"), f.get("target"))
    out = collections.defaultdict(dict)
    for i, (doc, t, td, tg) in place.items():
        x, y = read[i], again.get(i)
        v, was = C.verdict(y or x), C.verdict(x) if y else None
        if was == "error" and v != "error" or y and x["fact"] == "no" and v == "not an error" and y["fact"] != "no":
            v = "open"  # the two readings disagree: a person decides
        z = y or x
        if v == "not an error" and t == "V1b" and re.search(r"as of adoption|correct (then|when|at)|never-amended (guidance|concept|programme|rules|procedure)", z.get("why") or "", re.I) and not re.search(r"one-off|one-time|carried out", z.get("why") or "", re.I):
            v = "open"  # rules still in force that were right when signed: the readers do not agree whether that needs correcting - a lawyer decides
            n["right when signed, rules still in force -> open"] += 1
        out[f"{doc}|{t}"][f"{td}|{tg}"] = dict(id=i, verdict=v, why=z.get("why") or "", reason=reason(z) if v == "not an error" else None, other=z.get("other") or x.get("other") or "", readings=2 if y else 1)
        n[v] += 1
        if y:
            n[f"read again: {was} -> {v}"] += 1
    json.dump(out, open("out/v12/candidate-verdicts.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    acts = collections.Counter("error" if any(p["verdict"] == "error" for p in v.values()) else "open" if any(p["verdict"] == "open" for p in v.values()) else "not an error" for v in out.values())
    print("places", sum(map(len, out.values())), dict(n)); print("cards (act + type)", len(out), dict(acts))
    print("reasons", dict(collections.Counter(p["reason"] for v in out.values() for p in v.values() if p["reason"])))
    print("other mistakes noted", sum(bool(p["other"]) for v in out.values() for p in v.values()))


if __name__ == "__main__":
    main()

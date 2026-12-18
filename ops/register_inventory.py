"""Inventory of the local copy of the register open data (made by ops/fetch_register.py).

Usage:  python -I ops/register_inventory.py <copy_dir> <out_dir>

Reads only shards listed in each table's manifest.jsonl, so it can run on a partial copy.
Counts acts by status, group, kind and issuer, marks amending acts by a title heuristic,
and joins consolidated editions and annexes to acts. Writes inventory.json and inventory.md.
Outside the frozen tool; changes none of its rules.
"""
import collections
import gzip
import json
import os
import re
import sys

AMEND = re.compile(r"pakeitim|papildym|netekusi\w* galios|galiojimo sustabdym|išdėstym\w* nauja redakcija", re.I)


def rows(copy, table):
    d = os.path.join(copy, table)
    man = os.path.join(d, "manifest.jsonl")
    if not os.path.exists(man):
        return
    with open(man, encoding="utf-8") as f:
        files = [json.loads(ln)["file"] for ln in f if ln.strip()]
    for name in files:
        with gzip.open(os.path.join(d, name), "rt", encoding="utf-8") as g:
            for ln in g:
                yield json.loads(ln)


def top(counter, n=40):
    return [[k if not isinstance(k, tuple) else list(k), v] for k, v in counter.most_common(n)]


def main():
    copy, out = sys.argv[1], sys.argv[2]
    sys.stdout.reconfigure(encoding="utf-8")
    os.makedirs(out, exist_ok=True)
    C = collections.Counter
    n = 0
    status, group_f, kind_f, gk_f, issuer_f, pobudis, dok_busena = C(), C(), C(), C(), C(), C(), C()
    base_group, base_kind, decade_f = C(), C(), C()
    text_bytes = text_bytes_f = empty = 0
    in_force = set()      # ids of acts in force
    base_force = set()    # ... that are not amending acts by title
    for r in rows(copy, "Dokumentas"):
        n += 1
        st = r.get("galioj_busena")
        status[st] += 1
        pobudis[r.get("pobudis")] += 1
        dok_busena[r.get("dok_busena")] += 1
        t = len((r.get("tekstas_lt") or "").encode("utf-8"))
        text_bytes += t
        empty += t == 0
        if st != "galioja":
            continue
        text_bytes_f += t
        g, k = r.get("dok_grupe"), r.get("rusis")
        in_force.add(r["dokumento_id"])
        group_f[g] += 1
        kind_f[k] += 1
        gk_f[(g, k)] += 1
        issuer_f[r.get("priemusi_inst")] += 1
        decade_f[(r.get("priimtas") or "????")[:3] + "0"] += 1
        if not AMEND.search(r.get("pavadinimas") or ""):
            base_force.add(r["dokumento_id"])
            base_group[g] += 1
            base_kind[(g, k)] += 1
    res = {"copy": copy, "Dokumentas": {
        "rows": n, "status": top(status), "text_bytes": text_bytes, "empty_text": empty,
        "pobudis": top(pobudis), "dok_busena": top(dok_busena),
        "in_force": {"rows": len(in_force), "text_bytes": text_bytes_f, "by_group": top(group_f), "by_kind": top(kind_f),
                     "by_group_kind": top(gk_f, 60), "by_issuer_top": top(issuer_f, 40), "by_decade": sorted(decade_f.items()),
                     "not_amending_by_title": {"rows": len(base_force), "by_group": top(base_group),
                                               "by_group_kind": top(base_kind, 60)}}}}
    # consolidated editions
    ed = C()
    cur = set()
    sn = sbytes = 0
    for r in rows(copy, "Suvestine"):
        sn += 1
        ed[r["dokumento_id"]] += 1
        sbytes += len((r.get("tekstas_lt") or "").encode("utf-8"))
        if not r.get("galioja_iki"):
            cur.add(r["dokumento_id"])
    if sn:
        hist = C()
        for d, c in ed.items():
            hist["1" if c == 1 else "2-5" if c <= 5 else "6-20" if c <= 20 else "21+"] += 1
        res["Suvestine"] = {"rows": sn, "text_bytes": sbytes, "acts_with_editions": len(ed),
                            "acts_with_open_ended_edition": len(cur), "editions_per_act": sorted(hist.items()),
                            "in_force_acts_with_editions": len(in_force & set(ed)),
                            "in_force_not_amending_with_editions": len(base_force & set(ed)),
                            "most_editions": top(ed, 10)}
    # annexes
    pn = pbytes = pempty = 0
    ext, pdocs = C(), set()
    for r in rows(copy, "Priedas"):
        pn += 1
        t = len((r.get("priedo_tekstas") or "").encode("utf-8"))
        pbytes += t
        pempty += t < 50
        ext[(r.get("failo_pletinys") or "").lower()] += 1
        pdocs.add(r["dokumento_id"])
    if pn:
        res["Priedas"] = {"rows": pn, "text_bytes": pbytes, "nearly_empty_text": pempty, "acts_with_annexes": len(pdocs),
                          "in_force_acts_with_annexes": len(in_force & pdocs), "by_extension": top(ext, 15)}
    with open(os.path.join(out, "inventory.json"), "w", encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=1)
    D = res["Dokumentas"]
    F = D["in_force"]
    B = F["not_amending_by_title"]
    L = [f"# Registro kopijos inventorius\n\nKopija: `{copy}`\n",
         f"Aktų: **{D['rows']}**, teksto {D['text_bytes'] / 2 ** 30:.2f} GB, be teksto {D['empty_text']}.\n",
         "| Būsena | Aktų |\n|---|---|"] + [f"| {k} | {v} |" for k, v in D["status"]]
    L += [f"\nGalioja: **{F['rows']}**; iš jų pagal pavadinimą ne keitimo aktai: **{B['rows']}**.\n",
          "| Grupė | Galioja | Iš jų ne keitimo |\n|---|---|---|"]
    bg = dict((k, v) for k, v in B["by_group"])
    L += [f"| {k} | {v} | {bg.get(k, 0)} |" for k, v in F["by_group"]]
    L += ["\n| Grupė | Rūšis | Galioja | Iš jų ne keitimo |\n|---|---|---|---|"]
    bk = dict((tuple(k), v) for k, v in B["by_group_kind"])
    L += [f"| {k[0]} | {k[1]} | {v} | {bk.get(tuple(k), 0)} |" for k, v in F["by_group_kind"][:30]]
    if "Suvestine" in res:
        S = res["Suvestine"]
        L += [f"\nSuvestinių redakcijų: **{S['rows']}** ({S['text_bytes'] / 2 ** 30:.2f} GB), aktų su redakcijomis {S['acts_with_editions']}, "
              f"iš jų galiojančių {S['in_force_acts_with_editions']} (ne keitimo – {S['in_force_not_amending_with_editions']}).",
              "Redakcijų vienam aktui: " + ", ".join(f"{k}: {v}" for k, v in S["editions_per_act"]) + "."]
    if "Priedas" in res:
        P = res["Priedas"]
        L += [f"\nPriedų: **{P['rows']}** ({P['text_bytes'] / 2 ** 30:.2f} GB), beveik tuščių {P['nearly_empty_text']}, "
              f"aktų su priedais {P['acts_with_annexes']} (galiojančių {P['in_force_acts_with_annexes']})."]
    with open(os.path.join(out, "inventory.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()

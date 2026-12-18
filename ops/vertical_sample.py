"""Sample for readers from a vertical_run.py output folder, in an order fixed before the run (PROTOCOL-2.md, section 8).

    python -I ops/vertical_sample.py <run_dir> <copy_dir> [N] [N_ASIDE]

Every flagged place gets a stratum from its type. Inside a stratum the acts stand in the order of
SHA-256("<SEED>|<stratum>|<doc id>"); an act gives one place, the one with the smallest SHA-256("<SEED>|<place id>").
The order depends on nothing but the seed and the ids, so the sample can be enlarged later by taking more of the same order.

Writes <run_dir>/sample_order.jsonl (the whole order), sample_cards.json and sample_cards.md (the first N acts of
each main stratum and the first N_ASIDE of each set-aside stratum, with the law text then and now). Defaults: 20 and 10.
"""
import collections
import hashlib
import json
import os
import re
import sqlite3
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import flatlaw as F  # noqa: E402
import radiniai_vertical as RV  # noqa: E402
import vertical_report as VR  # noqa: E402

SEED = "20261215"


class NR:  # next_rules imports this module, so it is loaded when first used
    @staticmethod
    def in_title(f):
        import next_rules
        return next_rules.in_title(f)


MAIN = ("V1", "V1b", "V2", "V3", "L-m")
ASIDE = ("V1bo", "L-mo", "L-1", "P", "T", "V4", "A", "H", "Xn", "Xo")
NAMES = {
    "V1": "gyva nuoroda prižiūrimame akte į nuostatą, kurios įstatyme nebėra",
    "V1b": "nuoroda niekada nekeistų taisyklių (aprašo, nuostatų) tekste į nuostatą, kurios įstatyme nebėra",
    "V1bo": "nuoroda kito niekada nekeisto akto tekste į nuostatą, kurios įstatyme nebėra",
    "T": "atidėta: nuoroda yra kito akto pavadinime",
    "V2": "nuostatos nebebuvo jau akto priėmimo dieną",
    "V3": "supainiotas vienetas: nurodyta dalis, nors straipsnis turi tik punktus",
    "L-m": "prižiūrimų taisyklių (aprašo, nuostatų) tekste – įstatymas, kuris nebegalioja",
    "L-mo": "kito prižiūrimo akto tekste – įstatymas, kuris nebegalioja",
    "L-1": "niekada nekeisto akto tekste – įstatymas, kuris nebegalioja",
    "P": "akto tekste – ankstesnis to paties pavadinimo įstatymas",
    "V4": "pagrindas, kuris priėmimo dieną buvo, o vėliau dingo (tik statistika)",
    "A": "atidėta: keičiančio įstatymo ar projekto pavadinimas",
    "H": "atidėta: aktas pats nurodo ankstesnę redakciją",
    "Xn": "atidėta: prižiūrimame akte galbūt turėtas omenyje naujesnis įstatymas",
    "Xo": "atidėta: nepavyko pastatyti ant laiko ašies",
}


def stratum(f, t):
    maintained = (f.get("n_editions") or 0) >= 2
    if t.startswith("V1b"):
        return "V1b"
    for k in ("V1", "V2", "V3"):
        if t.startswith(k + " "):
            return k
    if t.startswith("V4 "):
        return "V4"
    if t.startswith("L "):
        return ("L-m" if maintained else "L-1") if f["place"] == "body" else None
    if t.startswith("P "):
        return "P" if f["place"] == "body" else None
    if t.startswith("A ") or t.startswith("H "):
        return t[0]
    if t.startswith("X newer"):
        return "Xn"
    if t.startswith("X "):
        return "Xo"
    return None  # S, V4b, and L / P in the legal basis: counted only


def kind(f, t):
    """The stratum with the splits of version 3: rules apart from other acts, references inside the title of another act apart."""
    s = stratum(f, t)
    if s in ("V1", "V1b", "V2", "V3") and NR.in_title(f) == "title":
        return "T"
    if s in ("V1b", "L-m") and not f.get("norm_title"):
        return {"V1b": "V1bo", "L-m": "L-mo"}[s]
    return s


def h(*parts):
    return hashlib.sha256("|".join((SEED,) + parts).encode()).hexdigest()


def order(run):
    best = {}
    with open(os.path.join(run, "findings.jsonl"), encoding="utf-8") as fh:
        for line in fh:
            f = json.loads(line)
            s = kind(f, VR.vtype(f))
            if not s:
                continue
            k = (s, f["doc"])
            if k not in best or h(f["id"]) < h(best[k]["id"]):
                best[k] = f
    by = collections.defaultdict(list)
    for (s, doc), f in best.items():
        by[s].append((h(s, doc), f))
    return {s: [f for _, f in sorted(v, key=lambda x: x[0])] for s, v in by.items()}


def address(ref):
    """Article, part and point named in the words of a reference ('281 straipsnio 3 dalį'); for showing text only."""
    got = [re.search(r"(\d+)\s*" + w, ref or "") for w in ("straipsn", "dal", "punkt")]
    return [m.group(1) if m else None for m in got]


REG = {}


def register(doc):
    """The register's own record of a law that is no longer in force, and laws of the same title that are in force."""
    import l_cards as LC
    laws = REG.setdefault("laws", REG["db"].execute(
        "select dokumento_id, pavadinimas, galioj_busena, priimtas, isigalioja, negalioja, nuoroda from dok where rusis in (%s)"
        % ",".join("?" * len(LC.KINDS)), LC.KINDS).fetchall())
    r = next((x for x in laws if x[0] == doc), None)
    if r is None:
        return None
    same = [x for x in laws if x[0] != doc and LC.norm(x[1]) == LC.norm(r[1]) and (x[4] or "9") <= F.TODAY and not (x[5] and x[5] <= F.TODAY)]
    return (f"{r[1]}; būsena – {r[2]}; priimtas {r[3]}; įsigaliojo {r[4]}; nebegalioja nuo {r[5]} ({r[6]}). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: "
            + ("; ".join(f"priimtas {x[3]}, įsigaliojo {x[4]} ({x[6]})" for x in same) or "registre nerasta") + ".")


def card(laws, urls, s, rank, f):
    q, r = f.get("quote") or "", f.get("ref") or ""
    i = q.find(r) if r else -1
    lo, hi = (max(0, i - 700), i + len(r) + 500) if i >= 0 else (0, 1200)
    text = q[lo:hi] if i < 0 else q[lo:i] + "[[" + r + "]]" + q[i + len(r):hi]
    t = f.get("tgt") or {}
    try:
        if f["status"] == "law_not_in_force":
            ev = {"register": register(f["target_doc"])}
        elif f["status"] == "predecessor":  # what stands at that address in the law that has the title today
            art, part, point = address(f.get("ref"))
            e = laws.at(f["target_doc"], F.TODAY) if art else None
            got = RV.look(e, art, part, point) if e else None
            ev = {"now": dict(got, since=e["from"], kind=e["kind"], url=urls.of(f["target_doc"], e))} if got else {}
        else:
            ev = RV.evidence(laws, urls, f)
    except Exception as e:  # one unreadable law must not stop the sample
        ev = {"error": type(e).__name__}
    return {"card": f"K-{s}-{rank:03d}", "stratum": s, "rank": rank, "id": f["id"], "doc": f["doc"], "url": f["url"],
            "act": f"{f.get('issuer') or ''}, {f.get('adopted') or ''} {(f.get('act_kind') or '').lower()} Nr. {f.get('act_nr') or ''}",
            "act_title": f.get("act_title"), "n_editions": f.get("n_editions") or 0, "edition_from": f.get("edition_from"),
            "law": f.get("target_law"), "law_doc": f.get("target_doc"), "target": f.get("target"), "status": f.get("status"),
            "place": f.get("place"), "then": f.get("then"), "hint": f.get("hint"), "gone_since": f.get("gone_since"),
            "repealed_from": f.get("repealed_from"), "law_adopted": VR.law_adopted(f.get("target_doc")),
            "weak_law": f["status"] not in ("law_not_in_force", "predecessor") and not f.get("law_flat_reliable"),
            "sentence": ("… " if lo else "") + text + (" …" if hi < len(q) else ""), "ev": ev}


LABEL = (("then", "Įstatyme akto priėmimo dieną"), ("before", "Paskutinė redakcija iki priėmimo, kurioje nuostata buvo"),
         ("last", "Paskutinė redakcija, kurioje nuostata buvo"), ("now", "Įstatyme dabar"))


def markdown(cards):
    out = ["# Kortelės skaitytojams", "",
           "Kiekvienai kortelei du klausimai (PROTOCOL-2.md, 8 skyrius): `fact` – ar įrankio teiginys apie tekstus teisingas; "
           "`defect` – ar tai taisytina nuoroda. Atsakymai: `yes`, `no`, `unclear`. Cituojama vieta sakinyje pažymėta [[taip]].", ""]
    for c in cards:
        ed = (f"dabartinė redakcija nuo {c['edition_from']}, redakcijų {c['n_editions']}" if c["n_editions"] >= 2 and c["edition_from"]
              else "nuo priėmimo nekeistas")
        out += [f"## {c['card']}", "", f"**Įrankio teiginys:** {NAMES[c['stratum']]}.",
                f"**Aktas:** {c['act']} – {c['act_title'] or ''} ({ed}). {c['url']}",
                f"**Cituojama:** {c['law'] or '?'}" + (f", {c['target']}" if c.get("target") else "")
                + (f"; įstatymas nebegalioja nuo {c['repealed_from']}" if c["status"] == "law_not_in_force" and c.get("repealed_from") else "")
                + (f"; įstatymas tokiu pavadinimu priimtas {c['law_adopted']}" if c["status"] == "predecessor" and c.get("law_adopted") else "")
                + (f"; nuostatos nėra nuo {c['gone_since']}" if c.get("gone_since") else "")
                + ("; įstatymo struktūra skaitoma netiksliai" if c["weak_law"] else "") + ".",
                "", "**Akte parašyta:**", "", "> " + c["sentence"].replace("\n", " "), ""]
        for key, label in LABEL:
            e = (c["ev"] or {}).get(key)
            if e:
                src = ("redakcija nuo " + e["since"]) if e.get("kind") == "suvestine" else "priimtas tekstas"
                out += [f"**{label}** ({src}, {e['url']}):", "", "> " + e["text"].replace("\n", " "), ""]
        if (c["ev"] or {}).get("register"):
            out += [f"**Registro įrašas apie cituojamą įstatymą:** {c['ev']['register']}", ""]
        out += ["`fact`:   `defect`:   pastaba:", ""]
    return "\n".join(out)


def main(run, copy, n=20, n_aside=10):
    F.pin_today(copy)
    REG["db"] = sqlite3.connect("file:" + os.path.join(copy, "index.sqlite").replace("\\", "/") + "?mode=ro", uri=True)
    by = order(run)
    with open(os.path.join(run, "sample_order.jsonl"), "w", encoding="utf-8") as fh:
        for s in MAIN + ASIDE:
            for rank, f in enumerate(by.get(s, []), 1):
                fh.write(json.dumps({"stratum": s, "rank": rank, "doc": f["doc"], "id": f["id"]}) + "\n")
    laws, urls = F.Laws(copy, keep=4), RV.Urls(copy)
    picked = [(s, rank, f) for s in MAIN + ASIDE for rank, f in enumerate(by.get(s, [])[:n if s in MAIN else n_aside], 1)]
    cards = {}
    for s, rank, f in sorted(picked, key=lambda x: x[2].get("target_doc") or ""):  # one law at a time
        cards[(s, rank)] = card(laws, urls, s, rank, f)
    cards = [cards[(s, rank)] for s, rank, _ in picked]
    with open(os.path.join(run, "sample_cards.json"), "w", encoding="utf-8") as fh:
        json.dump({"seed": SEED, "n": n, "n_aside": n_aside, "cards": cards}, fh, ensure_ascii=False, indent=1)
    with open(os.path.join(run, "sample_cards.md"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(markdown(cards))
    print("acts per stratum:", {s: len(by.get(s, [])) for s in MAIN + ASIDE})
    print("cards:", len(cards), "seed", SEED)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main(sys.argv[1], sys.argv[2], *[int(x) for x in sys.argv[3:5]])

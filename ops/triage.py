"""Sorts every finding into a group. Nothing is ever deleted: the number of findings in equals the number out.

    python -I ops/triage.py laws <out.jsonl> <new_dir>=<old_dir>[+<old_dir>] ... [--verdicts <dir> ...]
    python -I ops/triage.py acts <run_dir> [<summary.json>]

Groups
  radinys        the sign is of a kind that readers confirmed; shown first
  perziureti     may be an error, a person has to look (this is the default for everything without a named reason)
  silpna         may be an error, but of a kind that readers almost never confirmed; looked at last
  teisininkui    one legal question decides them all: is a legal basis that disappeared after adoption a defect?
  tiketina_ne    probably not an error, always with the reason in words; stays on the list

Rules come from the cards two readers judged (docs/LOG.md 3.35-3.37). Readers' answers on a finding itself go before the rules,
except that a mistake of the tool that has been traced stays a mistake whatever the readers said.
"""
import collections
import hashlib
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT, os.path.join(ROOT, "ops")]
import next_rules as NR  # noqa: E402
import vertical_report as VR  # noqa: E402
import vertical_sample as VS  # noqa: E402

GROUPS = ("radinys", "perziureti", "silpna", "teisininkui", "tiketina_ne")
PAST_CTX = {"ctx_entry", "ctx_final", "ctx_repeal", "ctx_transitional"}
TRANSITIONAL_LAW = re.compile(r"įsigaliojimo\s+ir\s+(?:įgyvendinimo|taikymo)|įgyvendinimo\s+(?:konstitucinis\s+)?įstatym|laikinas", re.I)
ONE_YEAR = re.compile(r"\b(20[0-2]\d)\s+m(?:etais|etų|\.)", re.I)
NOW_YEAR = 2026
# a person ("Dėl A. Pavardenio"), an appointment or dismissal, an election, a registration, one building or one body closed: done once, nothing to maintain
ONE_OFF = re.compile(r"^\W*Dėl\s+(?:\w+\s+)?[A-ZĄČĘĖĮŠŲŪŽ]\.\s*(?:[A-ZĄČĘĖĮŠŲŪŽ]\.\s*)?[A-ZĄČĘĖĮŠŲŪŽ][a-ząčęėįšųūž]{2,}|atleidim|paskyrim|\bskyrimo\b|rinkim\w+\s+(?:paskelbim|paskyrim)"
                     r"|įregistravim|išregistravim|reorganizavim|likvidavim|įgaliojimų\s+nutr|atstovavim|apdovanojim|perdavim|pardavim|atitaisym|atšaukim", re.I)


def past_year(f):
    """The law or the sentence is about one past year only (2022 indexing): the year stands in the title, or no later year in the sentence."""
    ys = [int(y) for y in ONE_YEAR.findall(f.get("law") or "")]
    if ys and max(ys) < NOW_YEAR:
        return max(ys)
    ys = [int(y) for y in ONE_YEAR.findall(f.get("quote") or "")]
    return max(ys) if len(ys) >= 2 and max(ys) < NOW_YEAR - 1 else None


def law_group(f):
    c, e = f["class"], f.get("evidence") or {}
    weak = set(f.get("weak") or e.get("weak") or [])
    if c in ("A1", "A2", "C1", "C2"):
        if weak & {"ctx_entry", "ctx_final", "ctx_repeal"}:
            return "tiketina_ne", "baigiamoji, pereinamoji arba keičianti nuostata"
        if past_year(f):
            return "tiketina_ne", f"kalba tik apie praėjusį laiką ({past_year(f)} m.)"
        if f["tier"] == "strong" or (c == "A1" and weak <= {"inherited_designator", "citing_structure"}):
            return "radinys", "nuostatos nėra"
        return "perziureti", "nuostata nerasta, bet skaitymas netikslus: " + ", ".join(sorted(weak))
    if c in ("B", "B1", "B2", "D"):
        if weak & PAST_CTX or TRANSITIONAL_LAW.search(f.get("law") or ""):
            return "tiketina_ne", "senas įstatymas minimas sąmoningai (pereinamoji ar baigiamoji nuostata)"
        return "perziureti", "minimas nebegaliojantis ar ankstesnis įstatymas"
    if c == "S1":
        return "teisininkui", "akto pagrindas dingo po priėmimo"
    if c in ("S2", "S4b", "S3a", "G1"):
        return ("silpna" if f["tier"] == "info" else "perziureti"), {"S2": "cituojamas tekstas persikėlė kitur", "S4b": "sąvokos nurodytoje vietoje nėra",
                                                                    "S3a": "tekstas pakito be nurodyto akto", "G1": "tas pats numeris du kartus"}[c]
    if c == "S4a":
        if "defined_outside_terms_article" in weak:
            return "tiketina_ne", "sąvoka apibrėžta kitoje to įstatymo vietoje: " + " ".join((e.get("defined_elsewhere") or ["", ""])[1:])
        return "perziureti", "sąvokos nurodytame įstatyme nerasta"
    return "silpna", "silpnas požymis: šios rūšies skaitytojai beveik nepatvirtino (" + c + ")"


def verdicts(dirs):
    out = collections.defaultdict(dict)
    for d in dirs:
        for who in ("haiku", "sonnet"):
            p = os.path.join(d, who)
            for fn in sorted(os.listdir(p)) if os.path.isdir(p) else []:
                if fn.endswith(".json"):
                    for a in json.load(open(os.path.join(p, fn), encoding="utf-8")):
                        out[a["id"]][who] = a["defect"]
    return out


TRACED = "sąvoka apibrėžta kitoje to įstatymo vietoje"


def with_readers(g, why, v):
    h, s = v.get("haiku"), v.get("sonnet")
    if h == s == "yes" and not why.startswith(TRACED):
        return (g if g == "teisininkui" else "radinys"), why + "; abu DI skaitytojai: taip"
    if h == s == "no":
        return "tiketina_ne", why + "; abu DI skaitytojai: ne"
    if why.startswith(TRACED):  # the place was found after the readers read: their "unclear" meant that the card did not show it
        return ("perziureti", why + "; bent vienas DI skaitytojas: taip") if "yes" in (h, s) else (g, why)
    if h and s and g in ("tiketina_ne", "silpna"):  # a doubt is a reason to look, never a reason to put aside
        return "perziureti", why + "; DI skaitytojai nesutaria"
    return g, why


def extra(path):
    """Results of the side checks (ops/extra_checks.py): dates and numbers of cited acts, passed terms, repeated words. They carry no id."""
    seen, out = set(), []
    for line in open(path, encoding="utf-8") if os.path.exists(path) else []:
        f = json.loads(line)
        f["id"] = "x" + hashlib.sha1(json.dumps([f.get(k) for k in ("class", "doc", "art", "quote", "limit", "cited", "num")], ensure_ascii=False).encode()).hexdigest()[:11]
        if f["id"] in seen:
            continue
        seen.add(f["id"])
        f.update(tier="candidate", law=f.get("title") or "", at={"seg": 0, "art": f.get("art"), "part": None, "point": None},
                 claim=f.get("claim") or {"T": f"terminas {f.get('limit')} ankstesnis už priėmimo datą {f.get('adopted')}", "K": "cituojamo akto data ar numeris nesutampa",
                                          "E": "pasikartojantis žodis ar neįmanoma data"}[f["class"][0]])
        out.append(dict(f, group="silpna" if f["class"] == "T1i" else "perziureti",
                        reason="terminas praėjęs, bet pareigos sakinyje nėra" if f["class"] == "T1i" else f["claim"], ai=None, run="extra-01"))
    return out


def load(d):
    rows = []
    for n in ("findings.jsonl", "serious.jsonl"):
        p = os.path.join(d, n)
        rows += [json.loads(x) for x in open(p, encoding="utf-8")] if os.path.exists(p) else []
    return rows


def laws(out, pairs, vdirs):
    import compare_runs as CR
    v, rows, n_old, n_new, seen = verdicts(vdirs), [], 0, 0, set()
    for pair in pairs:
        new_dir, old_dirs = pair.split("=")
        new, old = load(new_dir), [f for d in old_dirs.split("+") for f in load(d)]
        r = CR.compare(old, new)
        back = {b["id"]: a["id"] for a, b in r["same_place_new_id"]}
        n_old, n_new = n_old + len(old), n_new + len(new)
        for f in new:
            g, why = with_readers(*law_group(f), v.get(f["id"]) or v.get(back.get(f["id"]), {}))
            rows.append(dict(f, group=g, reason=why, old_id=back.get(f["id"]), ai=v.get(f["id"]) or v.get(back.get(f["id"])), run=new_dir))
        for f in r["lost"]:
            rows.append(dict(f, group="tiketina_ne", reason="įrankio klaida, rasta ir ištaisyta: nuostata įstatyme yra", ai=v.get(f["id"]), run=old_dirs, fixed=True))
        for d in old_dirs.split("+"):  # changes between consolidated editions: that check was not touched, its findings are carried over
            p = os.path.join(d, "consol.jsonl")
            for f in [json.loads(x) for x in open(p, encoding="utf-8")] if os.path.exists(p) else []:
                g, why = with_readers(*law_group(f), v.get(f["id"], {}))
                rows.append(dict(f, group=g, reason=why, ai=v.get(f["id"]), run=d))
        have = {x["id"] for x in rows} | {x["old_id"] for x in rows if x.get("old_id")}
        missing = [f["id"] for f in old if f["id"] not in have]
        assert not missing, ("a finding has vanished", missing[:5])
    rows += extra(os.path.join(ROOT, "out", "extra-01", "extra_all.jsonl"))
    uniq = {}
    for f in rows:  # the same resolution of the Bank of Lithuania was read in two runs
        uniq.setdefault(f["id"], f)
    assert all(uniq[f["id"]]["doc"] == f["doc"] for f in rows)
    rows = list(uniq.values())
    with open(out, "w", encoding="utf-8") as fh:
        for f in rows:
            fh.write(json.dumps(f, ensure_ascii=False) + "\n")
    tab = collections.defaultdict(collections.Counter)
    for f in rows:
        tab[f["class"]][f["group"]] += 1
    print(f"old findings {n_old}, new {n_new}, on the list {len(rows)} (every old finding is on it)")
    show(tab)
    json.dump({"old": n_old, "new": n_new, "listed": len(rows), "table": tab, "reasons": collections.Counter(f["group"] + " | " + re.sub(r":.*|\(.*", "", f["reason"]) for f in rows)},
              open(out.replace(".jsonl", "-summary.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def act_group(f):
    t = VR.vtype(f)
    s, rule, maintained = VS.kind(f, t), bool(f.get("norm_title")), (f.get("n_editions") or 0) >= 2
    if NR.in_title(f) == "title":
        return s, "tiketina_ne", "nuoroda yra kito akto pavadinime „Dėl …“"
    if t.startswith("A "):
        return s, "tiketina_ne", "keičiančio įstatymo ar jo projekto pavadinimas"
    if t.startswith("H "):
        return s, "tiketina_ne", "aktas pats nurodo ankstesnę redakciją"
    if t.startswith("X newer"):
        return s, "silpna", "prižiūrimame akte greičiausiai turėtas omenyje naujasis įstatymas"
    if f.get("first_part_unnumbered"):
        return s, "perziureti", "pirmoji straipsnio dalis nenumeruota, skaitymas netikslus"
    if s in ("V1", "V2", "V3"):
        return s, "radinys", VS.NAMES[s]
    if s == "L-m":
        return s, "radinys", VS.NAMES[s]
    if s in ("V1b", "V1bo", "L-mo"):
        return s, "perziureti", VS.NAMES[s]
    if t.startswith("V4"):
        return s, "teisininkui", "pagrindas dingo po priėmimo"
    if t.startswith(("L ", "P ")) and f["place"] != "body":
        return s, "teisininkui", "įstatymas, kuriuo aktas pagrįstas, nebegalioja arba pakeistas kitu"
    if t.startswith(("L ", "P ")):
        if rule or (maintained and t.startswith("P ")):
            return s, "perziureti", VS.NAMES.get(s, t)
        if ONE_OFF.search(f.get("act_title") or ""):
            return s, "tiketina_ne", "vienkartinis, jau įvykdytas aktas (matyti iš pavadinimo)"
        return s, "silpna", VS.NAMES.get(s, t)
    if t.startswith("X "):
        return s, "perziureti", "nepavyko patikrinti laiko ašyje"
    return s, "perziureti", t


def show(tab):
    print("  " + "kind".ljust(9) + "".join(g.rjust(13) for g in GROUPS))
    for c in sorted(tab, key=str):
        print("  " + str(c).ljust(9) + "".join(str(tab[c].get(g, 0)).rjust(13) for g in GROUPS))
    print("  " + "all".ljust(9) + "".join(str(sum(t.get(g, 0) for t in tab.values())).rjust(13) for g in GROUPS))


def acts(run, summary=None):
    tab, acts_, reasons, n = collections.defaultdict(collections.Counter), collections.defaultdict(set), collections.Counter(), 0
    with open(os.path.join(run, "triage.jsonl"), "w", encoding="utf-8") as out:
        for line in open(os.path.join(run, "findings.jsonl"), encoding="utf-8"):
            f = json.loads(line)
            s, g, why = act_group(f)
            n += 1
            tab[s or "kita"][g] += 1
            acts_[(s or "kita", g)].add(f["doc"])
            reasons[g + " | " + why] += 1
            out.write(json.dumps({"doc": f["doc"], "id": f["id"], "kind": s, "group": g, "reason": why}, ensure_ascii=False) + "\n")
    dropped = sum(1 for _ in open(os.path.join(run, "dropped.jsonl"), encoding="utf-8"))
    assert n == sum(sum(t.values()) for t in tab.values())
    print(f"places {n}, all listed; set aside by the run itself because the plain text of the law has the provision: {dropped} (dropped.jsonl)")
    show(tab)
    if summary:
        json.dump({"places": n, "dropped": dropped, "places_by_kind": tab, "acts_by_kind": {k: {g: len(acts_[(k, g)]) for g in GROUPS if acts_[(k, g)]} for k in tab},
                   "reasons": reasons}, open(summary, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if sys.argv[1] == "laws":
        rest = sys.argv[3:]
        k = rest.index("--verdicts") if "--verdicts" in rest else len(rest)
        laws(sys.argv[2], rest[:k], rest[k + 1:])
    else:
        acts(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)

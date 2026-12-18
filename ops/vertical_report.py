"""Summary of a vertical_run.py output folder (not part of the frozen tool).

    python -I ops/vertical_report.py <run_dir> [<summary.json>] [<copy_dir>]

Reads findings.jsonl and acts.jsonl, sorts the places into working types and
prints counts by type, issuer level, law and year. Changes no rule of the check.

Working types (LOG 3.29):
  V1  live reference in a maintained act (>= 2 editions), outside the legal basis,
      to a law provision that is gone now
  V2  provision already gone on the day the act was adopted
  V3  unit mix-up (part cited where the article has only points)
  V4  legal basis that went stale after adoption (statistic)
  V1b the same in an act that was never amended; V4b a basis provision that appeared only after adoption
  L   the law named is not in force; P the law named is an earlier law of the same title
  X   could not be placed on the time axis / known reader limits / current edition of the act not read
  S   Seimas resolutions (session work programmes list draft laws; not sub-statutory rule-making)
  A   the place names an amending law or its draft ("... 5 straipsnio pakeitimo įstatymas"), it is not a reference
  H   the act itself says it means an earlier edition ("redakcija iki 2023 m. ...", "galiojusio ...")
Places in laws where the flat-text reader disagreed with the round-1 tree anywhere
are typed the same way and counted separately ("weak law").
"""
import collections
import csv
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import flatlaw  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")


AMEND = re.compile(r"\b(pakeitimo|papildymo|pripažinimo\s+netekusi\w*\s+galios)\b[^.;]{0,80}?\b(įstatym|projekt)", re.I)
AMEND_ANY = re.compile(r"(straipsni\w+|dali\w+|punkt\w+|skyri\w+|skirsni\w+|pried\w+)[^.;]{0,120}?" + AMEND.pattern, re.I)


LEAD = re.compile(r"(?:[\s\d,–\-()^]|straipsni\w+|dali\w+|punkt\w+|pried\w+|skyri\w+|skirsni\w+|pavadinim\w+|ir\b|bei\b|kodekso|įstatymo"
                  r"|\w+ojo\b|\w+osios\b)*?(?:pakeitimo|papildymo|pripažinimo\s+netekusi\w*\s+galios)\b", re.I)


def amending_title(f):
    """The cited provision is part of the title of an amending law (or its draft), not a reference to the provision."""
    q, r = f.get("quote") or "", f.get("ref") or ""
    i = q.find(r) if r else -1
    if i >= 0:  # between the cited unit and "pakeitimo" only more units may stand
        tail = q[i + len(r): i + len(r) + 300]
        m = LEAD.match(tail)
        return bool(m) and bool(re.search(r"įstatym|projekt", tail[m.end(): m.end() + 90], re.I))
    return bool(AMEND_ANY.search(q))


OLD_ED = re.compile(r"redakcij\w*\s*(?:,\s*)?(?:galiojusi\w*\s*)?iki\b|\bgaliojusi\w*|\biki\s+\d{4}\s*m\.[^.;]{0,60}redakcij"
                    r"|\(\s*\d{4}\s*m\.[^)]{0,60}redakcij\w*\s*\)|\d{4}\s*m\.[^.;()]{0,40}\bredakcij", re.I)


def old_edition(f):
    """The act says in words that it cites an earlier edition of the law."""
    q, r = f.get("quote") or "", f.get("ref") or ""
    i = q.find(r) if r else -1
    win = q[max(0, i - 260): i + len(r) + 160] if i >= 0 else q[:600]
    return bool(OLD_ED.search(win))


def level(f):
    iss = (f.get("issuer") or "").lower()
    if iss.strip() == "lietuvos respublikos seimas":
        return "0 Seimas"
    if f.get("group") == "valstybės":
        if "vyriausybė" in iss and "kanceliar" not in iss:
            return "1 Vyriausybė"
        if "ministr" in iss or "ministerij" in iss:
            return "2 ministerijos"
        if "lietuvos bankas" in iss:
            return "3 Lietuvos bankas"
        return "4 kitos valstybės institucijos"
    if "taryba" in iss:
        return "5 savivaldybių tarybos"
    if "meras" in iss or "mero" in iss:
        return "6 merai"
    if "administracij" in iss:
        return "7 savivaldybių administracijos"
    return "8 kita savivaldybių"


LAW_ADOPTED = {}


def law_adopted(doc):
    if not LAW_ADOPTED:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "..", "data", "titles.csv"), encoding="utf-8") as fh:
            for r in csv.DictReader(fh):
                LAW_ADOPTED[r["doc_id"]] = (r.get("priimtas") or "")[:10]
    return LAW_ADOPTED.get(doc, "")


def vtype(f):
    st = f["status"]
    if (f.get("issuer") or "").strip() == "Lietuvos Respublikos Seimas":
        return "S Seimas resolution"
    if amending_title(f):
        return "A title of an amending law"
    if st not in ("law_not_in_force", "predecessor") and old_edition(f):
        return "H earlier edition named in the act"
    if (f.get("n_editions") or 0) >= 1 and not f.get("edition_from"):
        # the act has consolidated editions but none in force could be read: the text read is the register's first
        # record, which may be the adopted text or a later copy, so nothing can be said about the act as it stands
        return "X current edition of the act not read"
    if st == "law_not_in_force":
        return "L law not in force"
    if st == "predecessor":
        # the frozen tool dates the citing text by the act's adoption; a consolidated text is as old as its edition
        ed = f.get("edition_from") or ""
        if ed and law_adopted(f.get("target_doc")) <= ed:
            return "X newer law may be meant (maintained act)"
        return "P predecessor law"
    then = f.get("then")
    hint = f.get("hint")
    if f.get("recheck") in ("inline", "first", "unnumbered"):  # version 3.1, ops/recheck.py: the provision is in that edition after all
        return "X provision found on second look"
    if hint == "unit_mixup":
        return "V3 unit mix-up"
    if hint == "unnumbered_parts":
        return "X unnumbered parts (old law)"
    if f.get("then_sane") is False:
        return "X edition not reliably read"
    last = f.get("law_last_edition_from") or ""
    if then == "no_text_for_day":
        return "X no law text for the day"
    if then in ("no_edition", None):
        if last and f.get("adopted") and last < f["adopted"][:4]:
            return "X edition history gap"
        return "X never found in any edition"
    if then == "before_only":
        return "V2 gone before adoption"
    maintained = (f.get("n_editions") or 0) >= 2
    if f["place"] == "body" and maintained:
        return "V1 live reference, maintained act"
    if f["place"] == "body":
        return "V1b body reference, act never amended"
    if then in ("on_day", "before_and_after"):
        return "V4 basis stale later"
    return "V4b basis, provision appeared after adoption"


def lost_on(ix, f):
    """For a provision that was already gone on the adoption day: the day it was lost."""
    t = f.get("tgt") or {}
    doc, day = f.get("target_doc"), f.get("adopted")
    if not (ix and doc and day and t.get("art")):
        return None
    eds = ix.editions(doc)
    v = ix.vec(doc, flatlaw.flat(t["art"]), flatlaw.flat(t["part"]) if t.get("part") else None,
               flatlaw.flat(t["point"]) if t.get("point") else None)
    had = [eds[j][1] for j in range(len(eds)) if v[j] == "e" and (eds[j][1] or "") <= day]
    if not had:
        return None
    gone = [eds[j][1] for j in range(len(eds)) if v[j] != "e" and max(had) < (eds[j][1] or "") <= day]
    return min(gone) if gone else None


def days(a, b):
    import datetime
    return (datetime.date.fromisoformat(b[:10]) - datetime.date.fromisoformat(a[:10])).days


def main(run, out=None, copy=None):
    ix = flatlaw.Index(copy) if copy else None
    if copy:
        flatlaw.pin_today(copy)
    acts = {}
    with open(os.path.join(run, "acts.jsonl"), encoding="utf-8") as fh:
        for line in fh:
            a = json.loads(line)
            acts[a["doc"]] = a
    n_types = collections.Counter()
    acts_by_type = collections.defaultdict(set)
    by_level = collections.defaultdict(collections.Counter)
    acts_level = collections.defaultdict(lambda: collections.defaultdict(set))
    laws = collections.defaultdict(collections.Counter)
    gone_year = collections.defaultdict(collections.Counter)
    gap = collections.Counter()
    norm = collections.defaultdict(collections.Counter)
    cross = collections.defaultdict(collections.Counter)
    per_act = collections.defaultdict(collections.Counter)
    extra = collections.defaultdict(lambda: collections.defaultdict(set))
    weak = collections.Counter()
    with open(os.path.join(run, "findings.jsonl"), encoding="utf-8") as fh:
        for line in fh:
            f = json.loads(line)
            t = vtype(f)
            lv = level(f)
            n_types[t] += 1
            acts_by_type[t].add(f["doc"])
            by_level[t][lv] += 1
            acts_level[t][lv].add(f["doc"])
            laws[t][(f.get("target_law") or "?").replace("Lietuvos Respublikos ", "")] += 1
            norm[t]["normative title" if f.get("norm_title") else "other title"] += 1
            if f.get("gone_since"):
                gone_year[t][f["gone_since"][:4]] += 1
            cross[t][f["place"] + ("/maintained" if (f.get("n_editions") or 0) >= 2 else "/one text")] += 1
            per_act[t][f["doc"]] += 1
            g = f.get("gone_since")
            if g:
                extra[t]["gone over a year ago"].add((f["doc"], f["id"])) if g < "2025-12-15" else None
                if f.get("edition_from") and f["edition_from"] > g:
                    extra[t]["act amended after the loss, reference kept"].add((f["doc"], f["id"]))
            if f["status"] not in ("law_not_in_force", "predecessor") and not f.get("law_flat_reliable"):
                weak[t] += 1
            if t.startswith("V2"):
                lost = lost_on(ix, f)
                if lost:
                    d = days(lost, f["adopted"])
                    gap["up to 30 days" if d <= 30 else "31-180 days" if d <= 180 else "181-365 days"
                        if d <= 365 else "1-5 years" if d <= 1826 else "over 5 years"] += 1
                    gone_year[t][lost[:4]] += 1
                else:
                    gap["unknown"] += 1

    pop = collections.Counter()
    pop_lv = collections.Counter()
    cite_lv = collections.Counter()
    flag_lv = collections.Counter()
    maintained = 0
    for a in acts.values():
        lv = level(a)
        pop_lv[lv] += 1
        if a["refs"]:
            cite_lv[lv] += 1
        if a["flagged"]:
            flag_lv[lv] += 1
        if (a.get("n_editions") or 0) >= 2:
            maintained += 1
    pop["acts"] = len(acts)
    pop["acts citing a named law"] = sum(cite_lv.values())
    pop["acts with a flagged place"] = sum(flag_lv.values())
    pop["maintained acts (>= 2 editions)"] = maintained

    print("POPULATION")
    for k, v in pop.items():
        print(f"  {v:>7}  {k}")
    print("\nBY ISSUER LEVEL   acts / cite a law / flagged")
    for lv in sorted(pop_lv):
        print(f"  {lv:<32} {pop_lv[lv]:>6} {cite_lv[lv]:>6} {flag_lv[lv]:>6}")
    print("\nTYPES   places / acts / of them places in a weak law")
    for t in sorted(n_types):
        print(f"  {t:<44} {n_types[t]:>6} {len(acts_by_type[t]):>6} {weak[t]:>6}")
    for t in sorted(n_types):
        print(f"\n== {t}: {n_types[t]} places in {len(acts_by_type[t])} acts")
        print("  by level (places / acts): " + "; ".join(
            f"{lv[2:]} {by_level[t][lv]}/{len(acts_level[t][lv])}" for lv in sorted(by_level[t])))
        top = per_act[t].most_common(3)
        print(f"  most places in one act: {', '.join(str(v) for _, v in top)}; acts with one place: {sum(1 for v in per_act[t].values() if v == 1)}")
        for k, v in extra[t].items():
            print(f"  {k}: {len(v)} places in {len({d for d, _ in v})} acts")
        print("  place: " + "; ".join(f"{k} {v}" for k, v in cross[t].most_common()))
        print("  title: " + "; ".join(f"{k} {v}" for k, v in norm[t].most_common()))
        print("  laws: " + "; ".join(f"{k[:60]} {v}" for k, v in laws[t].most_common(8)))
        if gone_year[t]:
            print("  gone since: " + "; ".join(f"{k} {v}" for k, v in sorted(gone_year[t].items(), key=lambda x: -x[1])[:10]))
    print("\nV2 gap between loss and adoption: " + "; ".join(f"{k} {v}" for k, v in gap.most_common()))

    if out:
        summary = {
            "run": os.path.basename(os.path.normpath(run)),
            "population": dict(pop),
            "by_level": {lv: {"acts": pop_lv[lv], "cite": cite_lv[lv], "flagged": flag_lv[lv]} for lv in sorted(pop_lv)},
            "types": {t: {"places": n_types[t], "acts": len(acts_by_type[t]), "places_weak_law": weak[t],
                          "extra": {k: [len(v), len({d for d, _ in v})] for k, v in extra[t].items()},
                          "place": dict(cross[t]),
                          "by_level": {lv: [by_level[t][lv], len(acts_level[t][lv])] for lv in sorted(by_level[t])},
                          "laws_top": laws[t].most_common(15),
                          "gone_since": dict(gone_year[t])} for t in sorted(n_types)},
            "v2_gap": dict(gap),
        }
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as fh:
            json.dump(summary, fh, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(*sys.argv[1:4])

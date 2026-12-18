"""Decide, for every reference, whether its target exists and is in force. Pure functions over parsed laws.

Statuses of one target:  ok | repealed | repealed_section | missing | skipped(<reason>)
A finding is 'strong' only if nothing about it had to be guessed; otherwise it is a 'candidate'
with the reasons listed in finding["weak"]. Nothing is dropped silently: see tally().
"""
import csv
import datetime
import hashlib
import re

from .parse import num_key
from . import refs as R

# Date on which the CODE itself (not its approval law) entered into force. Curated by hand from the
# approval / entry-into-force laws; listed in PROTOCOL.md for the lawyer to confirm.
CODE_EFFECTIVE = {"civilinio kodekso": "2001-07-01", "civilinio proceso kodekso": "2003-01-01",
                  "baudžiamojo kodekso": "2003-05-01", "baudžiamojo proceso kodekso": "2003-05-01",
                  "bausmių vykdymo kodekso": "2003-05-01", "administracinių nusižengimų kodekso": "2017-01-01",
                  "darbo kodekso": "2017-07-01"}
MONTHS = {"sausio": 1, "vasario": 2, "kovo": 3, "balandžio": 4, "gegužės": 5, "birželio": 6, "liepos": 7,
          "rugpjūčio": 8, "rugsėjo": 9, "spalio": 10, "lapkričio": 11, "gruodžio": 12}
DATE_RE = re.compile(r"(\d{4})\s*m\.\s*(" + "|".join(MONTHS) + r")\s+(\d{1,2})\s*d\.")
REPEAT_RE = re.compile(r"(?<![\w-])([^\W\d_]{2,})\s+\1(?![\w-])")


SPENT_TITLE_RE = re.compile(r"amnestij|\d{4}\s*(?:[–-]\s*\d{4}\s*)?met\w+\s.*biudžet|rodiklių patvirtinimo", re.I)


def law_flags(law, title):
    """Reasons why a whole law is not a normal live text: one-off acts and partial texts."""
    flags = []
    if SPENT_TITLE_RE.search(title):
        flags.append("citing_law_spent")
    from .parse import numbering_anomalies
    an = [a for a in numbering_anomalies(law) if a["type"] == "order" or (a["type"] == "gap" and not a["explained"])]
    arts0 = [u for u in law["units"] if u["kind"] == "article" and u["seg"] == 0]
    if len(an) >= 3 or (arts0 and arts0[0]["num"] != "1"):
        flags.append("citing_law_irregular")
    return flags


def norm_title(s):
    s = re.sub(r"[„“”\"']", "", s.lower())
    s = re.sub(r"\s+", " ", s).strip(" .,;:")
    return re.sub(r"^lietuvos respublikos ", "", s)


class Titles:
    """Genitive title -> register entries, built from every law-level act ever registered."""

    def __init__(self, titles_csv):
        self.idx = {}
        for r in csv.DictReader(open(titles_csv, encoding="utf-8", newline="")):
            first = norm_title(r["title"].split(". ")[0])
            gen = re.sub(r"įstatymas$", "įstatymo", re.sub(r"kodeksas$", "kodekso", re.sub(r"statutas$", "statuto", first)))
            if gen == first:
                continue
            e = {"doc": r["doc_id"], "busena": r["busena"], "priimtas": r["priimtas"], "isigalioja": r["isigalioja"],
                 "negalioja": r["negalioja"], "title": r["title"], "code": False}
            self.idx.setdefault(gen, []).append(e)
            m = re.match(r"^(.*?kodekso) patvirtinimo", first)
            if m:
                self.idx.setdefault(m.group(1), []).append(dict(e, code=True))

    def lookup(self, candidates):
        for c in candidates:
            k = norm_title(c)
            if k in self.idx:
                return k, self.idx[k]
        return None, []


def seg_noun(law, seg, title):
    first = norm_title(title.split(". ")[0])
    s = law["segments"][seg] if seg < len(law["segments"]) else None
    if first.endswith("statutas"):
        return "statut"
    if first.endswith("kodeksas") or (s and s["root_lead"].upper().startswith("PATVIRTINT") and "kodekso patvirtinimo" in first):
        return "kodeks"
    return "įstatym"


def build_index(law):
    """seg -> {article num -> unit}; unit i -> children."""
    if "_idx" in law:
        return law["_idx"]
    arts, kids = {}, {}
    for u in law["units"]:
        if u["kind"] == "article":
            cur = arts.setdefault(u["seg"], {}).get(u["num"])
            if cur is None or (cur["repealed"] is not None and u["repealed"] is None):
                arts[u["seg"]][u["num"]] = u  # a number printed twice: the live article wins, the duplicate is reported as class G
        elif u["parent"] is not None:
            kids.setdefault(u["parent"], []).append(u)
    law["_idx"] = (arts, kids)
    return law["_idx"]


def art_status(law, seg, num):
    arts, _ = build_index(law)
    a = arts.get(seg, {}).get(num)
    if a is not None:
        return ("repealed" if a["repealed"] is not None else "ok"), a
    if re.search(r"[a-z]$", num):
        return "skipped(letter)", None
    k = num_key(num)
    seq = [num_key(x) for x in arts.get(seg, {})]
    if not seq:
        return "skipped(no_articles)", None
    for rs in law["repealed_sections"]:
        if rs["seg"] == seg and rs["after"] and num_key(rs["after"]) < k and (rs["before"] is None or k < num_key(rs["before"])):
            return "repealed_section", rs
    return "missing", None


def child_status(law, host, kind, num):
    """Part of an article or point of a part/article."""
    _, kids = build_index(law)
    ch = [c for c in kids.get(host["i"], []) if c["kind"] == kind]
    if not ch:
        return ("missing_none" if kind == "point" else "missing"), None
    if all(c["implicit"] for c in ch):
        if not num.isdigit():
            return "skipped(implicit)", None
        return ("ok" if int(num) <= len(ch) else "missing_implicit"), None
    same = [c for c in ch if c["num"] == num and not c["implicit"]]
    if same:
        # the page may print a number twice (a repealed placeholder next to a live unit): the live one wins,
        # the duplicate itself is reported separately as class G1
        live = [c for c in same if c["repealed"] is None]
        return ("ok", live[0]) if live else ("repealed", same[0])
    return ("missing_mixed" if any(c["implicit"] for c in ch) else "missing"), None


def seen_in_text(law, host, kind, num):
    """Second, structure-free look: is '<num>.' or '<num>)' printed at the start of a line anywhere under the host?
    If it is, the unit exists on the page and only the block structure hid it -> the finding must not be 'strong'."""
    _, kids = build_index(law)
    pat = re.compile(r"^\s*" + re.escape(num) + (r"\.(?!\d)" if kind == "part" else r"\)"))
    stack = [host]
    while stack:
        u = stack.pop()
        for k, line in enumerate((u["text"] or "").split("\n")):
            if pat.match(line) and not (k == 0 and u["kind"] == kind and u["num"] == num and not u["implicit"]):
                return True
        stack += kids.get(u["i"], [])
    return False


def unit_changed(law, u, fallback):
    """Latest date on which the citing text was adopted or amended, as far as the editorial notes say."""
    dates, cur = [], u
    while cur is not None:
        for n in cur["notes"]:
            if "naikin" not in n["label"].lower():
                dates += [a["date"] for a in n["acts"]]
        cur = law["units"][cur["parent"]] if cur["parent"] is not None else None
    return max(dates) if dates else (law.get("new_wording") or fallback or "")


def repeal_info(t):
    if not t or "notes" not in t:
        return (t or {}).get("date", "") if isinstance(t, dict) else "", None
    for n in t["notes"]:
        if "naikin" in n["label"].lower() and n["acts"]:
            return t["repealed"] or "", n["acts"][-1]
    return t["repealed"] or "", None


def own_article(law, unit):
    """The article a unit stands in. A page may print several versions of one article; the unit belongs to its own version."""
    cur = unit
    while cur is not None and cur["kind"] != "article":
        cur = law["units"][cur["parent"]] if cur["parent"] is not None else None
    return cur


def other_versions(law, art):
    """Further live articles printed under the same number (versions that take effect on different days)."""
    return [u for u in law["units"] if u["kind"] == "article" and u["seg"] == art["seg"] and u["num"] == art["num"]
            and u["i"] != art["i"] and u["repealed"] is None]


def in_other_version(law, art, part, point=None):
    for v in other_versions(law, art):
        host, st = v, "ok"
        if part is not None:
            st, t = child_status(law, v, "part", part)
            host = t
        if st == "ok" and point is not None:
            st = child_status(law, host, "point", point)[0] if host is not None else "unknown"
        if st == "ok":
            return True
    return False


def _targets(group):
    if group is None:
        return []
    return [(n, False) for n in group["nums"]] + [(x, True) for r in group["ranges"] for x in r]


def check_ref(r, law, unit, meta, get_law, titles, resolved=None):
    """-> (outcome_kind, findings). outcome_kind feeds the tally of what was and was not checked.
    If `resolved` is a list and the reference names exactly one existing unit, that unit is appended to it
    (the deeper checks - moved targets, definitions, circular references - start from there)."""
    weak = []
    if r["alpha"]:
        return "skipped_letter", []
    if "amend_title" in r["ctx"]:
        return "skipped_amend_title", []
    kind = r["kind"]
    tlaw, tseg, tdoc, ttitle = law, unit["seg"], meta["doc_id"], meta["title"]
    if kind == "self":
        if r["payload"] != seg_noun(law, unit["seg"], meta["title"]):
            return "self_noun_mismatch", []
        if r["art"] is None and r.get("ctx_art") is None:
            return "self_no_article", []
    elif kind == "this_art":
        if r["art"] is not None:
            return "this_art_odd", []
    elif kind == "this_part":
        if r["top"] != 2 or unit.get("part") is None:
            return "this_part_odd", []
    elif kind == "title":
        key, ents = titles.lookup(r["payload"] or [])
        if not ents:
            return "title_unresolved", []
        live = [e for e in ents if e["busena"] == "galioja"]
        if not live:
            newest = max(ents, key=lambda e: e["negalioja"] or "")
            f = _finding(r, law, unit, meta, "law", key, "law_not_in_force", ["law_level"] + ["ctx_" + c for c in r["ctx"]] + meta.get("flags", []), newest["doc"], newest["title"],
                         {"repealed_from": newest["negalioja"], "repeal_act": None})
            return "title_law_not_in_force", [f]
        if len({e["doc"] for e in live}) > 1:
            return "title_ambiguous", []
        e = live[0]
        changed = unit_changed(law, unit, meta["priimtas"])
        effective = CODE_EFFECTIVE.get(key) if e["code"] else None
        if changed and e["priimtas"] and changed < e["priimtas"] and e["doc"] != meta["doc_id"]:
            # the citing text is older than the law that now carries this title: it was written about a predecessor
            f = _finding(r, law, unit, meta, "law", key, "predecessor", ["needs_lawyer"] + ["ctx_" + c for c in r["ctx"]] + meta.get("flags", []),
                         e["doc"], e["title"], {"repealed_from": effective or e["isigalioja"] or e["priimtas"], "repeal_act": None}, klass="D")
            return "title_older_than_target", [f]
        # written after the code was adopted but before it took effect: may mean either code -> never 'strong'
        if effective and changed and changed < effective:
            weak.append("predecessor_window")
        if r["art"] is None:
            return "title_no_article", []
        tlaw = get_law(e["doc"])
        if tlaw is None:
            return "title_target_unavailable", []
        tdoc, ttitle = e["doc"], e["title"]
        if not tlaw["segments"]:
            return "title_target_no_structure", []
        if len(tlaw["segments"]) == 1:
            tseg = 0
        elif e["code"]:
            pat = [s["idx"] for s in tlaw["segments"] if s["root_lead"].upper().startswith("PATVIRTINT")]
            tseg = pat[0] if pat else max(tlaw["segments"], key=lambda s: sum(1 for u in tlaw["units"] if u["kind"] == "article" and u["seg"] == s["idx"]))["idx"]
        else:
            tseg = 0
            weak.append("target_multi_segment")
        if not tlaw.get("structure_ok") or tlaw.get("flat_page"):
            weak.append("target_structure")
    else:
        return kind, []  # const / foreign / abbrev / anaphor / bare: counted, never checked
    if r["inherited"]:
        weak.append("inherited_designator")
    if r["ctx"]:
        weak += ["ctx_" + c for c in r["ctx"]]
    if not law.get("structure_ok") or law.get("flat_page"):
        weak.append("citing_structure")
    if (unit["seg"], unit["art"]) in law.get("readings_differ", ()):
        weak.append("citing_readings_differ")
    differ = tlaw.get("readings_differ", ())  # articles that come out differently when read without the block tree
    weak += meta.get("flags", [])
    findings = []
    # --- article level
    art_group = r["art"] or r.get("ctx_art")
    if art_group is not None:
        tg = _targets(art_group)
        single_art = None
        for num, is_range in tg:
            st, t = art_status(tlaw, tseg, num)
            if st in ("repealed", "repealed_section", "missing"):
                w = weak + (["range_endpoint"] if is_range else []) + (["inherited_article"] if r["art"] is None else [])
                w = w + (["target_readings_differ"] if (tseg, num) in differ else [])
                if r["art"] is None:
                    continue  # the article was already judged where it was written
                f = _finding(r, law, unit, meta, "article", num, st, w, tdoc, ttitle, _rep(t), tgt={"seg": tseg, "art": num})
                if st == "missing":
                    _hint(f, lost_superscript(num, lambda c: art_status(tlaw, tseg, c)[0] in ("ok", "repealed")))
                findings.append(f)
            elif st == "ok" and len(tg) == 1:
                single_art = t
        host_art = single_art
    else:
        arts, _ = build_index(law)
        host_art = own_article(law, unit) or arts.get(unit["seg"], {}).get(unit["art"])
    if host_art is None or host_art["repealed"] is not None:
        return "checked", findings
    if (host_art["seg"], host_art["num"]) in differ:
        weak = weak + ["target_readings_differ"]
    # --- part level
    host_part = None
    part_group = r["part"] or r.get("ctx_part")
    if kind == "this_part":
        _, kids = build_index(law)
        host_part = next((c for c in kids.get(host_art["i"], []) if c["kind"] == "part" and c["num"] == unit["part"]), None)
    elif part_group is not None:
        tg = _targets(part_group)
        for num, is_range in tg:
            st, t = child_status(tlaw, host_art, "part", num)
            if r["part"] is not None and st.startswith(("repealed", "missing")):
                w = weak + (["range_endpoint"] if is_range else []) + (["word_ordinal"] if r["part"].get("word") else [])
                if st != "repealed" and st != "missing":
                    w = w + [st]
                if st.startswith("missing") and seen_in_text(tlaw, host_art, "part", num):
                    w = w + ["target_seen_in_text"]
                if in_other_version(tlaw, host_art, num):
                    w = w + ["target_in_other_version"]
                f = _finding(r, law, unit, meta, "part", f"{host_art['num']} str. {num} d.", st.split("_")[0], w, tdoc, ttitle, _rep(t),
                             tgt={"seg": host_art["seg"], "art": host_art["num"], "part": num})
                if st.startswith("missing"):
                    _hint(f, lost_superscript(num, lambda c: child_status(tlaw, host_art, "part", c)[0] in ("ok", "repealed")))
                findings.append(f)
            elif st == "ok" and len(tg) == 1 and t is not None:
                host_part = t
    # --- point level
    point_one = None
    if r["point"] is not None:
        _, kids = build_index(tlaw)
        if host_part is None and part_group is None and kind != "this_part":
            parts = [c for c in kids.get(host_art["i"], []) if c["kind"] == "part"]
            host = host_art if not parts else (parts[0] if len(parts) == 1 else None)
        else:
            host = host_part
        if host is not None and host["repealed"] is None:
            for num, is_range in _targets(r["point"]):
                st, t = child_status(tlaw, host, "point", num)
                if st == "ok" and t is not None and len(_targets(r["point"])) == 1:
                    point_one = t
                if st.startswith(("repealed", "missing")):
                    w = weak + (["range_endpoint"] if is_range else [])
                    if st not in ("repealed", "missing"):
                        w = w + [st]
                    if st.startswith("missing") and seen_in_text(tlaw, host, "point", num):
                        w = w + ["target_seen_in_text"]
                    if in_other_version(tlaw, host_art, host["num"] if host["kind"] == "part" else None, num):
                        w = w + ["target_in_other_version"]
                    where = f"{host_art['num']} str." + (f" {host['num']} d." if host["kind"] == "part" else "")
                    findings.append(_finding(r, law, unit, meta, "point", f"{where} {num} p.", st.split("_")[0], w, tdoc, ttitle, _rep(t),
                                             tgt={"seg": host_art["seg"], "art": host_art["num"],
                                                  "part": host["num"] if host["kind"] == "part" else None, "point": num}))
    if findings and kind == "this_part" and r.get("antecedent"):
        # "this part" read as the part named just before in the same sentence: if every unit is there, nothing is broken
        q = dict(r["antecedent"], point=r["point"], alpha=r["alpha"], ctx=r["ctx"], end=r["end"], raw=r["raw"])
        out, again = check_ref(q, law, unit, meta, get_law, titles)
        if out == "checked" and not again:
            return "this_part_means_part_named_before", []
        for f in findings:
            f["weak"] = sorted(set(f["weak"]) | {"this_part_ambiguous"})
            f["tier"] = "candidate" if f["tier"] == "strong" else f["tier"]
    if resolved is not None and not findings:
        deep = point_one if r["point"] is not None else host_part if (part_group is not None or kind == "this_part") else host_art
        if deep is not None and deep["repealed"] is None:
            resolved.append({"doc": tdoc, "title": ttitle, "law": tlaw, "art": host_art, "unit": deep, "weak": list(weak)})
    return "checked", findings


def _hint(f, like):
    """'152' is not there but '15^2' is: most likely the register's text lost a superscript. That is a misprint in the
    citing text, not a reference to a unit that does not exist, so the finding is kept but is not strong."""
    f["hint_lost_superscript"] = like
    if like:
        f["weak"] = sorted(set(f["weak"]) | {"maybe_lost_superscript"})
        f["tier"] = "candidate"


def lost_superscript(num, exists):
    """'21' is not there but '2^1' is: the superscript was probably lost in print."""
    if not num.isdigit():
        return None
    for k in range(1, len(num)):
        cand = f"{num[:k]}^{num[k:]}"
        if not num[k:].startswith("0") and exists(cand):
            return cand
    return None


def _rep(t):
    if t is None:
        return {"repealed_from": "", "repeal_act": None}
    if "lead" in t:  # repealed section
        return {"repealed_from": t.get("date", ""), "repeal_act": None, "section": t["lead"]}
    frm, act = repeal_info(t)
    return {"repealed_from": frm, "repeal_act": act}


def _finding(r, law, unit, meta, level, num, status, weak, tdoc, ttitle, rep, klass=None, tgt=None):
    changed = unit_changed(law, unit, meta["priimtas"])
    act = rep.get("repeal_act")
    ref_date = (act or {}).get("date") or rep.get("repealed_from") or ""
    timing = "unknown" if not (changed and ref_date) else ("citing_text_newer" if changed >= ref_date else "citing_text_older")
    internal = tdoc == meta["doc_id"]
    klass = klass or ("B" if status == "law_not_in_force" else ("A" if internal else "C")) + ("1" if status.startswith("repealed") else "2" if status == "missing" else "")
    if "predecessor_window" in weak:
        klass = "D"
    fid = hashlib.sha1(f"{meta['doc_id']}|{unit['i']}|{r['start']}|{r['raw']}|{level}|{num}".encode()).hexdigest()[:12]
    return {"id": fid, "class": klass, "tier": "candidate" if weak else "strong", "weak": sorted(set(weak)),
            "doc": meta["doc_id"], "law": meta["title"],
            "at": {"seg": unit["seg"], "art": unit["art"], "part": unit.get("part"), "point": unit.get("point")},
            "ref": r["raw"], "designator": r["kind"], "level": level, "target": num, "tgt": tgt, "status": status,
            "target_doc": tdoc, "target_law": ttitle, "repealed_from": rep.get("repealed_from", ""), "repeal_act": act,
            "section": rep.get("section"), "citing_changed": changed, "timing": timing, "quote": r["quote"]}


def structure_findings(law, meta):
    """Class G: numbering that cannot be right as printed (duplicate numbers, holes without a placeholder)."""
    from .parse import numbering_anomalies
    out = []
    for a in numbering_anomalies(law):
        if a["type"] == "gap" and a["explained"]:
            continue
        if "citing_law_irregular" in meta.get("flags", []):
            continue  # a partial text: its numbering says nothing
        # a hole in the numbering is only informative; the same number printed twice cannot be right
        f = {"class": "G1" if a["type"] == "duplicate" else "G2", "tier": "candidate" if a["type"] == "duplicate" else "info",
             "doc": meta["doc_id"], "law": meta["title"], "level": "article", **a}
        if a["type"] == "duplicate":  # is one of the two copies only the mark "neteko galios"? then nothing is in force twice
            f["copy_is_only_a_repeal_mark"] = any(law["units"][i]["repealed"] is not None for i in a["units"])
        out.append(f)
    _, kids = build_index(law)
    for host_i, ch in kids.items():
        for kind in ("part", "point"):
            nums = [c["num"] for c in ch if c["kind"] == kind and not c["implicit"] and not c["flat"]]
            dups = sorted({n for n in nums if nums.count(n) > 1})
            ints = [int(n) for n in nums if n.isdigit()]
            holes = [str(x) for x in range(min(ints), max(ints)) if x not in ints] if ints else []
            host = law["units"][host_i]
            if dups or holes:
                out.append({"class": "G1" if dups else "G2", "tier": "candidate" if dups else "info", "doc": meta["doc_id"], "law": meta["title"], "level": kind,
                            "type": "duplicate" if dups else "gap", "host": {"art": host["art"], "part": host.get("part")},
                            "duplicates": dups, "missing": holes})
                if dups:
                    out[-1]["copy_is_only_a_repeal_mark"] = sorted(
                        {c["num"] for c in ch if c["kind"] == kind and c["num"] in dups and c["repealed"] is not None})
    return out


def text_findings(law, meta):
    """Class E: dates that do not exist and immediately repeated words."""
    out = []
    for u in law["units"]:
        for m in DATE_RE.finditer(u["text"]):
            try:
                datetime.date(int(m.group(1)), MONTHS[m.group(2)], int(m.group(3)))
            except ValueError:
                out.append({"class": "E1", "tier": "strong", "doc": meta["doc_id"], "law": meta["title"],
                            "at": {"art": u["art"], "part": u.get("part"), "point": u.get("point")}, "text": m.group(0),
                            "quote": u["text"][max(0, m.start() - 120):m.end() + 60]})
        for m in REPEAT_RE.finditer(u["text"]):
            # dev run 06: all 13 hits read by eye were correct Lithuanian ("pajamų mokestį mokestį išskaičiuojantis asmuo",
            # "su su turtu susietų žetonų emitentu") or flattened tables -> kept only as information, never reported
            out.append({"class": "E2", "tier": "info", "doc": meta["doc_id"], "law": meta["title"],
                        "at": {"art": u["art"], "part": u.get("part"), "point": u.get("point")}, "text": m.group(0),
                        "quote": u["text"][max(0, m.start() - 100):m.end() + 60]})
    return out

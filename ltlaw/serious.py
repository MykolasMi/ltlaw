"""Deeper checks. They start from a reference that resolved to an existing unit, or from the text itself.

S1   the legal basis named in the preamble of a secondary act is repealed, missing, or a predecessor law
S2   the reference still resolves, but the text it was written about now sits under a different number
S4   "as defined in law X [art. N part M]": law X (or that unit) does not define the term
B2   a law is named without any article, and no law of that title is in force
S5   a duty or power is given to an institution that has adopted no registered act for years
S6a  a unit refers to itself by number;   S6b  two units delegate to each other

Every S finding is a candidate: the machine establishes facts about the official text,
a reader (AI verifiers, then a lawyer) judges what they mean.

usage: python -I run.py serious <data_dir> <pilot role, e.g. fin-dev> <out_dir> [secondary split: dev|test]
"""
import collections
import csv
import datetime
import difflib
import hashlib
import json
import os
import re
import sys

from lxml import html as LH

from . import check as C
from . import flatcheck
from . import history as H
from . import parse as P
from . import refs as R
from . import resume
from . import store
from .corpus import chosen
from .fetch import fname

URL = "https://www.e-tar.lt/portal/lt/legalAct/{}/asr"
FLOOR = "2015-01-01"  # S2 compares "then" with "now" no further back than this (older editions have no block structure)


def addr(u):
    s = f"{u['art']} str."
    if u["kind"] == "part":
        s += f" {u['num']} d."
    elif u["kind"] in ("point", "sub"):
        s += (f" {u['part']} d." if u.get("part") else "") + f" {u.get('point') or u['num']} p."
    return s


def once(findings):
    """The same claim about the same sentence is one finding however often the sentence repeats it (a law named twice,
    a reference written three times): the first is kept and says how many times it was met."""
    seen = {}
    for f in findings:
        if f["id"] in seen:
            seen[f["id"]]["times"] = seen[f["id"]].get("times", 1) + 1
        else:
            seen[f["id"]] = f
    return list(seen.values())


def adict(u):
    return {"seg": u["seg"], "art": u["art"], "part": u["num"] if u["kind"] == "part" else u.get("part"),
            "point": u["num"] if u["kind"] in ("point", "sub") else None}


def mk(klass, meta, unit, claim, quote, **ev):
    at = {"seg": unit.get("seg", 0), "art": unit.get("art"), "part": unit.get("part"), "point": unit.get("point")}
    # the sentence is part of the identity: two findings in sub-points of one point share an address and a claim
    key = json.dumps([klass, meta["doc_id"], at, claim, (quote or "")[:200]], ensure_ascii=False, sort_keys=True)
    return {"id": hashlib.sha1(key.encode()).hexdigest()[:12], "class": klass, "tier": "candidate", "doc": meta["doc_id"],
            "law": meta["title"], "at": at, "claim": claim, "quote": (quote or "")[:600], "evidence": ev, "url": URL.format(meta["doc_id"])}


def walk(law, meta, get_law, titles):
    """Every reference of every live unit, checked exactly as the base run does, plus the unit it resolves to."""
    heads = {u["i"]: u["heading"] for u in law["units"] if u["kind"] == "article"}
    for u in law["units"]:
        cur = u
        while cur["kind"] != "article" and cur["parent"] is not None:
            cur = law["units"][cur["parent"]]
        if not u["text"] or u["repealed"] is not None:
            continue
        for r in R.extract(u["text"], heads.get(cur["i"], "")):
            res = []
            outcome, fs = C.check_ref(r, law, u, meta, get_law, titles, resolved=res)
            yield u, r, outcome, fs, (res[0] if res else None), heads.get(cur["i"], "")


# ---------------------------------------------------------------- S6: self-reference and mutual delegation

DELEG_RE = re.compile(r"nustatyt\w*\s+(?:tvarka|atvej\w+|sąlyg\w+|termin\w+|reikalavim\w+)|kaip\s+(?:nustatyta|nurodyta)|"
                      r"nurodyt\w+\s+(?:atvej\w+|tvarka)|vadovaujantis|mutatis", re.I)


def unit_heads(law):
    hd = {(u["seg"], u["num"]): u["heading"] or "" for u in law["units"] if u["kind"] == "article"}
    return {u["i"]: hd.get((u["seg"], u["art"]), "") for u in law["units"]}


def part_of(law, u):
    cur = u
    while cur is not None and cur["kind"] not in ("part", "article"):
        cur = law["units"][cur["parent"]] if cur["parent"] is not None else None
    return cur if cur is not None and cur["kind"] == "part" else None


def s6_self(law, meta, walked):
    out = []
    for u, r, outcome, fs, res, _ in walked:
        if res is None or r["inherited"] or res["doc"] != meta["doc_id"]:
            continue
        t = res["unit"]
        own_part = part_of(law, u)
        same = t["i"] == u["i"] and t["seg"] == u["seg"] and t["kind"] == u["kind"]
        encl = (not same and r["point"] is None and own_part is not None and t["kind"] == "part"
                and t["i"] == own_part["i"] and t["seg"] == own_part["seg"])
        if same or encl:
            out.append(mk("S6a", meta, u, f"{addr(u)} nurodo pats save: „{r['raw']}“ veda į {addr(t)}"
                          + (" (į dalį, kurioje pats yra)" if encl else ""), r["quote"], ref=r["raw"], target=addr(t), target_at=adict(t), target_doc=meta["doc_id"],
                          via="enclosing_part" if encl else "itself", weak=["ctx_" + c for c in r["ctx"]]))
    return out


def edge(law, meta, u, r, res):
    t = res["unit"]
    p = part_of(law, u)
    tp = t["num"] if t["kind"] == "part" else t.get("part") if t["kind"] != "article" else None
    return {"src": (meta["doc_id"], u["seg"], u["art"], p["num"] if p else None), "tgt": (res["doc"], t["seg"], t["art"], tp),
            "quote": r["quote"], "ref": r["raw"], "unit": u, "meta": meta, "tgt_addr": addr(t)}


def s6_cycles(edges):
    by_art = collections.defaultdict(list)
    for e in edges:
        by_art[e["src"][:3]].append(e)
    out, seen = [], set()
    for e1 in edges:
        for e2 in by_art.get(e1["tgt"][:3], []):
            if e1["tgt"][3] is not None and e2["src"][3] != e1["tgt"][3]:
                continue
            if e2["tgt"][:3] != e1["src"][:3] or (e2["tgt"][3] is not None and e2["tgt"][3] != e1["src"][3]):
                continue
            if e1["src"] == e2["src"]:
                continue
            key = frozenset([e1["src"], e2["src"]])
            if key in seen:
                continue
            seen.add(key)
            a, b = addr(e1["unit"]), addr(e2["unit"])
            out.append(mk("S6b", e1["meta"], e1["unit"],
                          f"Abipusis nukreipimas: {a} siunčia į {e1['tgt_addr']}, o {b} ({e2['meta']['title'][20:70]}) siunčia atgal į {e2['tgt_addr']}",
                          e1["quote"], ref=e1["ref"], other_doc=e2["meta"]["doc_id"], other_at=b, other_quote=e2["quote"][:500], other_ref=e2["ref"],
                          other_adict=adict(e2["unit"])))
    return out


# ---------------------------------------------------------------- S4: definitions;  B2: a law named without an article

DEF_RE = re.compile(r"kaip\s+(?:(?:ji|jis|jie|jos|tai|ši\s+sąvoka|šios\s+sąvokos)\s+)?(?:yra\s+)?(?:apibrėžt\w+|apibrėžiam\w+)\s+", re.I)
FOREIGN_DEF_RE = re.compile(r"^(?:\d{4}\s*m\.|reglament|direktyv|deleguot|įgyvendinimo\s+regl|konvencij|europos|sutart|tarptautin|sprendim)", re.I)
HEAD_RE = re.compile(r"^\s*\d+(?:\^\d+)?[.)]\s*(.{2,170}?)\s+[–—-]\s")
WORD_RE = re.compile(r"[^\W\d_]+(?:-[^\W\d_]+)*")
LOC_RE = re.compile(r"(.{0,230}?)\b(įstatyme|kodekse)\b", re.S)
MENTION_RE = re.compile(r"\b(įstatym|kodeks)(as|o|ui|ą|u|e)\b(?!\s*\(?\d)")
NOT_A_TITLE_RE = re.compile(r"\b(?:ši\w*|šį|to|tame|tuo|tas|kit\w+|special\w+|atitinkam\w+|toki\w+|pat\w+|vien\w+|bet\s+kuri\w+)\s*$", re.I)
TOLIAU_RE = re.compile(r"\s*\(toliau\s*[–—-]\s*([^)]{2,90})\)")
DATED_RE = re.compile(r"\b(?:19|20)\d{2}\s*m\.")
TRANSIT_RE = re.compile(r"neteko|netenka|netekus|galiojus|pripažin\w+\s+netekus|iki\s+šio\s+įstatymo\s+įsigaliojimo|įsigaliojus", re.I)


def same_word(a, b):
    a, b = a.lower(), b.lower()
    n = min(len(a), len(b))
    if n < 4:
        return a == b
    k = max(4, n - 4)
    return a[:k] == b[:k]


def words(s):
    return WORD_RE.findall(re.sub(r"\([^)]*\)|„|“|\"", " ", s))


def contains(phrase, head):
    """Do the words of a defined term occur in the phrase, in order (other words may stand between them)?"""
    i = 0
    for w in phrase:
        if i < len(head) and same_word(w, head[i]):
            i += 1
    return bool(head) and i == len(head)


def alts_of(head):
    return [a for a in (words(x) for x in re.split(r"\s+arba\s+|\s+ar\s+|,\s+|;\s+", head)) if 0 < len(a) <= 9]


_heads = {}


def heads_of(law, doc):
    """Defined terms of a law: every 'N. Term – ...' in an article whose heading speaks of terms or definitions."""
    if doc in _heads:
        return _heads[doc]
    out, art = [], None
    for u in law["units"]:
        if u["kind"] == "article":
            art = u
            continue
        if art is None or u["repealed"] is not None or not u["text"] or u["kind"] not in ("part", "point"):
            continue
        if not re.search(r"sąvok|apibrėž", (art["heading"] or "").lower()):
            continue
        m = HEAD_RE.match(TOLIAU_RE.sub(r" arba \1 ", u["text"][:400]))
        if m and alts_of(m.group(1)):
            out.append((u, alts_of(m.group(1)), m.group(1)))
    _heads[doc] = out
    return out


def term_phrase(text, pos):
    mh = HEAD_RE.match(text)
    if mh and mh.end() >= pos - 3:  # "N. Term – kaip ji apibrėžta ..."
        return words(mh.group(1))
    return words(text[:pos].rstrip(" ,;")[-170:])[-8:]


def term_uses(law, phrase):
    ws = [w for w in phrase if len(w) > 2][-2:]
    if not ws:
        return 0, None
    rx = re.compile(r"\s+".join(re.escape(w[:max(4, len(w) - 3)]) + r"\w*" for w in ws), re.I)
    hits = [u for u in law["units"] if u["text"] and u["repealed"] is None and rx.search(u["text"])]
    return len(hits), (addr(hits[0]) if hits else None)


FILLER_RE = re.compile(r"^(?:sąvok\w*|suprantam\w*|taip|šiame|įstatyme|kodekse|kuri\w*|yra|būti|būtų|gali|tik|turi|privalo|skiriam\w*|siūlom\w*|"
                       r"garantuoti|siekti|stebi|dėl|už|kiekvien\w*|toliau|arba|juos|jos|jis|šių|tokių|asmenys|nuostat\w*|atitik\w*|narys|nari\w+)$", re.I)
QUOTED_TERM_RE = re.compile(r"[„\"]([^“”\"]{3,90})[“”\"][^.;„]{0,40}$")


def core_term(text, pos, phrase):
    """The term itself: the quoted words if it stands in quotes, else the last one or two words that carry meaning."""
    m = QUOTED_TERM_RE.search(text[max(0, pos - 150):pos])
    ws = words(m.group(1)) if m else [w for w in phrase if len(w) > 3 and not FILLER_RE.match(w)]
    return ws[-2:] if not m else ws[-3:]


def stem_of(w):
    w = w.lower()
    return w[:max(4, len(w) - 4)] if len(w) > 6 else w[:max(3, len(w) - 2)]


def defined_elsewhere(law, core):
    """A law may define a term outside its article on terms: in an article headed by it, or in words such as "... laikomas".
    -> ('heading' | 'sentence', address) or None. The finding is kept; this only says where a reader should look."""
    if not core:
        return None
    rx = re.compile(r"\b" + r"\s+".join(re.escape(stem_of(w)) + r"\w*" for w in core), re.I)
    after = re.compile(r"^[^.;]{0,90}?(?:\s[–—]\s|\blaikom\w+|\bnelaikom\w+|\bsuprantam\w+|\bapibrėž\w+|\byra\b)", re.I)
    for u in law["units"]:
        if u["kind"] == "article" and u["repealed"] is None and rx.search(u["heading"] or ""):
            return "heading", addr(u)
    for u in law["units"]:
        if u["text"] and u["repealed"] is None:
            for m in rx.finditer(u["text"]):
                if after.match(u["text"][m.end():]) or re.search(r"\b(?:ne)?laikom\w+\s+(?:\w+\s+){0,3}$", u["text"][max(0, m.start() - 60):m.start()], re.I):
                    return "sentence", addr(u)
    return None


def resolve_title(pre, head_gen, titles):
    start = max(pre.rfind(". "), pre.rfind("; "), pre.rfind("\n"), len(pre) - 260, 0)
    win = pre[start:]
    return titles.lookup([win[c.start():] + head_gen for c in R.CAP_RE.finditer(win)][::-1])


def s4_definitions(law, meta, walked, get_law, titles, tally):
    by_unit = collections.defaultdict(list)
    for u, r, outcome, fs, res, _ in walked:
        by_unit[u["i"]].append((r, res))
    out = []
    for u in law["units"]:
        if not u["text"] or u["repealed"] is not None:
            continue
        ms = list(DEF_RE.finditer(u["text"]))
        for k, m in enumerate(ms):
            tally["S4_phrases"] += 1
            stop = ms[k + 1].start() if k + 1 < len(ms) else len(u["text"])
            after = u["text"][m.end(): min(stop, m.end() + 420)]
            if FOREIGN_DEF_RE.match(after) or R.FOREIGN_RE.search(after[:160]):
                tally["S4_foreign"] += 1
                continue
            phrase = term_phrase(u["text"], m.start())
            term = " ".join(phrase[-5:])
            quote = u["text"][max(0, m.start() - 200): m.end() + 260]
            chain = next(((r, res) for r, res in by_unit[u["i"]] if m.end() <= r["start"] <= m.end() + 240 and r["start"] < stop
                          and not re.search(r"įstatyme|kodekse", u["text"][m.end(): r["start"]])), None)
            if chain and chain[0]["kind"] in ("title", "self", "this_art"):
                r, res = chain
                if res is None or res["unit"]["kind"] == "article":
                    tally["S4_address_unresolved"] += 1
                    continue
                t = res["unit"]
                hm = HEAD_RE.match(t["text"] or "")
                head = hm.group(1) if hm else ""
                if any(contains(phrase, a) for a in alts_of(head)):
                    tally["S4_address_ok"] += 1
                    continue
                up, p = [], t  # the part a cited point belongs to: "N. Term - ...: 1) ...; 2) ..." defines the term in the part
                while p.get("parent") is not None:
                    p = res["law"]["units"][p["parent"]]
                    if p["kind"] == "article":
                        break
                    up.append(p)
                if any(contains(phrase, a) for x in up for a in alts_of((HEAD_RE.match(x["text"] or "") or [None, ""])[1])):
                    tally["S4_address_ok_term_defined_in_the_unit_above"] += 1
                    continue
                key = [w for w in phrase[-4:] if len(w) > 3]
                tw = WORD_RE.findall(re.sub(r"„|“|\"", " ", " ".join(x["text"] or "" for x in [t] + up)))  # with what stands in brackets: terms are defined there too
                if key and sum(any(same_word(w, x) for x in tw) for w in key) * 2 >= len(key):
                    tally["S4_address_ok_term_in_target_text"] += 1
                    continue
                where = [(x, h) for x, al, h in heads_of(res["law"], res["doc"]) if any(contains(phrase, a) for a in al)]
                tally["S4_address_mismatch"] += 1
                claim = f"Sąvokos „{term}“ nuoroda veda į {res['title'][20:80]} {addr(t)}, kur šios sąvokos nėra"
                if where:
                    claim += f"; ji apibrėžta {addr(where[0][0])} („{where[0][1][:60]}“)"
                out.append(mk("S4b", meta, u, claim, quote, ref=r["raw"], target_doc=res["doc"], target_law=res["title"], target=addr(t), target_at=adict(t),
                              target_text=(t["text"] or "")[:300], term=term, defined_at=addr(where[0][0]) if where else None))
                continue
            targets, generic = [], any(w.lower().startswith("sąvok") for w in phrase[-4:])
            for lm in LOC_RE.finditer(after):
                if re.search(r"\.\s+[A-ZĄČĘĖĮŠŲŪŽ]", lm.group(1)):
                    break  # ran into the next sentence
                tally["S4_law_mentions"] += 1
                if re.search(r"\bšiame\s*$", lm.group(1)):
                    targets.append((meta["doc_id"], meta["title"], law))
                    continue
                key, ents = resolve_title(lm.group(1), "įstatymo" if lm.group(2) == "įstatyme" else "kodekso", titles)
                live = [e for e in ents if e["busena"] == "galioja"]
                if not live or len({e["doc"] for e in live}) > 1:
                    tally["S4_title_unresolved" if not ents else "S4_law_not_in_force_see_B2" if not live else "S4_title_ambiguous"] += 1
                    targets.append(None)
                    continue
                targets.append((live[0]["doc"], live[0]["title"], get_law(live[0]["doc"])))
            if generic:
                tally["S4_generic_clause"] += 1
                continue
            if not targets or any(t is None or t[2] is None or not heads_of(t[2], t[0]) for t in targets):
                tally["S4_no_checkable_target"] += 1
                continue
            if any(contains(phrase, a) for t in targets for _, al, _ in heads_of(t[2], t[0]) for a in al):
                tally["S4_law_ok"] += 1
                continue
            uses = [term_uses(t[2], phrase) for t in targets]
            core = core_term(u["text"], m.start(), phrase)
            other = next((x for x in (defined_elsewhere(t[2], core) for t in targets) if x), None)
            core_uses = [term_uses(t[2], core) for t in targets]
            tally["S4_law_no_such_term"] += 1
            tally["S4_law_defines_it_outside_the_terms_article"] += other is not None
            out.append(mk("S4a", meta, u, f"Sąvoka „{term}“ apibrėžiama pagal {'; '.join(t[1][20:90] for t in targets)}, bet tarp ten apibrėžtų sąvokų tokios nerasta",
                          quote, target_doc=targets[0][0], target_law=targets[0][1], term=term, definitions_in_target=len(heads_of(targets[0][2], targets[0][0])),
                          term_used_in_target=uses[0][0], term_first_used_at=uses[0][1], core=" ".join(core), core_used_in_target=max(n for n, _ in core_uses),
                          defined_elsewhere=list(other) if other else None,
                          weak=(["term_used_in_target"] if any(n for n, _ in uses) else []) + (["defined_outside_terms_article"] if other else [])))
    return out


def b2_mentions(law, meta, titles, heads_by_unit, tally):
    """A law named without any article: is a law of that title in force at all?"""
    out = []
    for u in law["units"]:
        if not u["text"] or u["repealed"] is not None or u["kind"] == "article":
            continue
        for m in MENTION_RE.finditer(u["text"]):
            pre = u["text"][:m.start()]
            if NOT_A_TITLE_RE.search(pre[-40:]):
                continue
            key, ents = resolve_title(pre, "įstatymo" if m.group(1) == "įstatym" else "kodekso", titles)
            if not ents:
                tally["B2_unresolved"] += 1
                continue
            tally["B2_resolved"] += 1
            if any(e["busena"] == "galioja" for e in ents):
                continue
            newest = max(ents, key=lambda e: e["negalioja"] or "")
            a = max(pre.rfind(". "), pre.rfind("; "), 0)
            sent = u["text"][a: m.end() + 200]
            weak = (["ctx_final"] if R.FINAL_HEAD_RE.search(heads_by_unit.get(u["i"], "") or "") else []) + \
                   (["ctx_transitional"] if TRANSIT_RE.search(sent) else []) + (["ctx_dated"] if DATED_RE.search(sent) else []) + meta.get("flags", [])
            tally["B2_not_in_force"] += 1
            out.append(mk("B2", meta, u, f"Minimas įstatymas, kuris nebegalioja nuo {newest['negalioja']}: {newest['title'][:110]}",
                          u["text"][max(0, m.start() - 260): m.end() + 160], target_doc=newest["doc"], target_law=newest["title"],
                          repealed_from=newest["negalioja"], title_key=key, weak=weak))
    return out


# ---------------------------------------------------------------- S5: institutions that went silent

def _stems(name):
    core = re.sub(r"^Lietuvos Respublikos\s+", "", re.sub(r"\s+", " ", name).strip())
    return core, [w[:-2] if len(w) > 5 else w[:-1] if len(w) > 3 else w for w in core.split()]


def load_institutions(path, silent_before="2021-01-01", min_acts=10):
    """Adopting institutions with no registered act since `silent_before`. A candidate list, not a list of abolished bodies."""
    agg = {}
    for row in csv.DictReader(open(path, encoding="utf-8", newline="")):
        for name in row["institution"].split("\n"):
            name = re.sub(r"\s+", " ", name).strip()
            if name:
                a = agg.setdefault(name, [0, "9999", "0000"])
                a[0] += int(row["acts"])
                a[1], a[2] = min(a[1], row["first_act"]), max(a[2], row["last_act"])
    active = {tuple(x.lower() for x in _stems(n)[1][:2]) for n, a in agg.items() if a[2] >= silent_before}
    out, dropped = [], 0
    for name, (n, first, last) in agg.items():
        core, st = _stems(name)
        if n < min_acts or last >= silent_before or len(st) < 2 or re.search(r"savivaldyb|rajono|miesto|apskrit|seniūn", core, re.I):
            continue
        if tuple(x.lower() for x in st[:2]) in active:  # a body or an older name of an institution that still adopts acts
            dropped += 1
            continue
        rx = [re.escape(x) + r"\w{0,6}" for x in st]
        rx[0] = "[" + re.escape(st[0][0].upper()) + "]" + re.escape(st[0][1:]) + r"\w{0,6}"
        out.append({"name": name, "acts": n, "first_act": first, "last_act": last, "re": re.compile(r"(?<![\w])" + r"\s+".join(rx) + r"(?![\w])")})
    return out, dropped


def s5_institutions(law, meta, insts, heads_by_unit):
    out = []
    for u in law["units"]:
        if not u["text"] or u["repealed"] is not None or u["kind"] == "article":
            continue
        for ins in insts:
            m = ins["re"].search(u["text"])
            if m:
                weak = (["ctx_final"] if R.FINAL_HEAD_RE.search(heads_by_unit.get(u["i"], "") or "") else []) + \
                       (["ctx_dated"] if DATED_RE.search(u["text"]) else []) + (["ctx_transitional"] if TRANSIT_RE.search(u["text"]) else []) + meta.get("flags", [])
                out.append(mk("S5", meta, u, f"Minima institucija „{ins['name']}“, kuri paskutinį teisės aktą registre priėmė {ins['last_act']}",
                              u["text"][max(0, m.start() - 220): m.end() + 220], institution=ins["name"], matched=m.group(0),
                              acts=ins["acts"], first_act=ins["first_act"], last_act=ins["last_act"], weak=weak))
    return out


# ---------------------------------------------------------------- S2: the text the reference was written about has moved

def norm(t):
    return re.sub(r"\s+", " ", re.sub(r"^\s*\d+(?:\^\d+)?[.)]\s*", "", t or "")).strip().lower()[:500]


def utext(u):
    return (u["heading"] or "") if u["kind"] == "article" else (u["text"] or "")


def find_unit(law, seg, t):
    if not law["segments"]:
        return None
    seg = min(seg, len(law["segments"]) - 1)
    st, a = C.art_status(law, seg, t["art"])
    if st != "ok":
        return None
    if t["kind"] == "article":
        return a
    host, pn = a, (t["num"] if t["kind"] == "part" else t.get("part"))
    if pn:
        st, p = C.child_status(law, a, "part", pn)
        if st != "ok" or p is None:
            return None
        host = p
    if t["kind"] == "part":
        return host
    st, pt = C.child_status(law, host, "point", t["num"])
    return pt if st == "ok" else None


AMOUNT_RE = re.compile(r"(\d+(?:[ \u00a0]\d{3})*(?:[.,]\d+)?)\s*(tūkst\w*|mln\w*|milijon\w*|mlrd\w*|milijard\w*|eur\w*|lit(?:ų|ai|us)\b|procent\w*|proc\.|%|"
                       r"(?:darbo\s+|kalendorin\w+\s+)?dien\w*|mėnes\w*|met(?:ų|ai|us|ams|ais)\b|valand\w*|kart(?:ų|us|ai)\b)", re.I)


def amounts(text):
    """Sums and terms a provision states: {(number, unit stem)}. Article, part and point numbers and dates are not amounts."""
    out = set()
    for m in AMOUNT_RE.finditer(text or ""):
        unit = re.sub(r"^(darbo|kalendorin\w+)\s+", "", m.group(2).lower())
        out.add((re.sub(r"[ \u00a0]", "", m.group(1)).replace(",", "."), unit[:3]))
    return out


def has_editions(doc, data_dir):
    return os.path.exists(f"{data_dir}/editions/{fname(doc)}/index.json")


def s2_moved(law, meta, walked, data_dir, today, tally):
    if not has_editions(meta["doc_id"], data_dir):
        tally["S2_citing_law_without_editions"] += 1
        return []
    cit_eds = [e for e in H.editions(meta["doc_id"], data_dir) if e["from"] <= today]
    by_d = collections.defaultdict(list)
    for u, r, outcome, fs, res, _ in walked:
        if res is None:
            continue
        if r["inherited"] or r["ctx"] or res["weak"]:
            tally["S2_skipped_not_plain"] += 1
        elif not has_editions(res["doc"], data_dir):
            tally["S2_target_outside_pilot"] += 1
        else:
            d = max(C.unit_changed(law, u, meta["priimtas"]) or FLOOR, FLOOR)
            by_d[d].append({"u": u, "r": r, "res": res, "e": None})
    # since when has the reference stood in the citing law as it reads today? (never earlier than FLOOR)
    for d, group in sorted(by_d.items()):
        todo = list(group)
        for e in [x for x in cit_eds if x["from"] <= d][-1:] + [x for x in cit_eds if x["from"] > d]:
            if not todo:
                break
            try:
                el = H.edition_law(meta["doc_id"], e["id"], data_dir)
            except FileNotFoundError:
                tally["S2_citing_edition_not_on_disk"] += 1
                continue
            for it in list(todo):
                if H.ref_present(el, {"art": it["u"]["art"]}, it["r"]["raw"], it["r"]["kind"]):
                    it["e"] = max(e["from"], FLOOR)
                    todo.remove(it)
    groups = collections.defaultdict(list)
    for it in [x for g in by_d.values() for x in g]:
        tally["S2_refs_considered"] += 1
        if it["e"] is None:
            tally["S2_reference_not_traced"] += 1
            continue
        eds = [e for e in H.editions(it["res"]["doc"], data_dir) if e["from"] <= it["e"]]
        if not eds:
            tally["S2_target_has_no_edition_then"] += 1
        elif eds[-1]["from"] >= (it["res"]["law"].get("version_from") or "9999"):
            tally["S2_target_edition_unchanged"] += 1
        else:
            groups[it["res"]["doc"], eds[-1]["id"], eds[-1]["from"]].append(it)
    out = []
    for (tdoc, eid, efrom), group in sorted(groups.items()):
        try:
            then = H.edition_law(tdoc, eid, data_dir)
        except FileNotFoundError:
            tally["S2_target_edition_not_on_disk"] += len(group)
            continue
        for it in group:
            t = it["res"]["unit"]
            t_then = find_unit(then, t["seg"], t)
            if t_then is None:
                tally["S2_target_absent_then"] += 1
                continue
            a, b = norm(utext(t_then)), norm(utext(t))
            if len(a) < 12 or len(b) < 12:
                tally["S2_too_short"] += 1
                continue
            if difflib.SequenceMatcher(None, a, b).ratio() >= 0.6:
                tally["S2_same"] += 1
                continue
            best, best_u = 0.0, None
            for c in it["res"]["law"]["units"]:
                if c["kind"] != t["kind"] or c["repealed"] is not None or c["seg"] != t["seg"] or c["i"] == t["i"]:
                    continue
                sm = difflib.SequenceMatcher(None, a, norm(utext(c)))
                if sm.quick_ratio() >= 0.85 and sm.ratio() > best:
                    best, best_u = sm.ratio(), c
            if best < 0.85:
                tally["S2_rewritten_in_place"] += 1
                continue
            u, r = it["u"], it["r"]
            am_then, am_moved = amounts(utext(t_then)), amounts(utext(best_u))
            differ = bool(am_then and am_moved and am_then != am_moved)
            tally["S2_moved_amounts_differ" if differ else "S2_moved"] += 1
            out.append(mk("S2", meta, u,
                          f"Nuoroda „{r['raw']}“ veda į {it['res']['title'][20:80]} {addr(t)}, bet tekstas, kuris ten buvo {efrom} redakcijoje, dabar yra {addr(best_u)}",
                          r["quote"], ref=r["raw"], target_doc=tdoc, target_law=it["res"]["title"], target=addr(t), moved_to=addr(best_u),
                          as_of=efrom, then_edition=eid, target_at=adict(t), moved_at=adict(best_u), reference_since=it["e"], similarity=round(best, 2),
                          text_then=utext(t_then)[:400], text_now=utext(t)[:400], text_moved=utext(best_u)[:400]))
            if differ:  # same wording, another sum or term: not the provision the reference was written about. Kept, but not reported
                out[-1]["tier"] = "info"
                out[-1]["evidence"].update(weak=["amounts_differ"], amounts_then=sorted(map(" ".join, am_then)), amounts_moved=sorted(map(" ".join, am_moved)),
                                           amounts_now=sorted(map(" ".join, amounts(utext(t)))))
        if len(H._parsed) > 30:
            H._parsed.clear()
    return out


# ---------------------------------------------------------------- S1: legal basis of secondary acts

STOP_RE = re.compile(r"n\s*u\s*t\s*a\s*r\s*i\s*a|n\s*u\s*s\s*p\s*r\s*e\s*n\s*d\s*ž\s*i\s*a|į\s*s\s*a\s*k\s*a\s*u|n\s*u\s*s\s*t\s*a\s*t\s*[ao]\s*u?|t\s*v\s*i\s*r\s*t\s*i\s*n\s*u", re.I)


def preamble(html_text):
    """-> (text before the operative word, found?, date of the last amendment of the preamble or None)"""
    d = LH.fromstring(html_text)
    P._fix_sups(d)
    ps = [t for t in (P._ptext(p) for p in list(d.body.iter("p"))[:80]) if t]
    out = []
    for i, t in enumerate(ps):
        m = STOP_RE.search(t)
        if m:
            out.append(t[:m.start()])
            dates = []
            for j, x in enumerate(ps[i + 1: i + 8]):
                if x.lower().startswith("preambulės pakeitim"):
                    for y in ps[i + 2 + j: i + 8 + j]:
                        md = re.match(r"^Nr\.\s*\S+,\s*(\d{4}-\d{2}-\d{2})", y)
                        if not md:
                            break
                        dates.append(md.group(1))
            return "\n".join(out[-3:]), True, (max(dates) if dates else None)
        if re.match(r"^1\.\s", t):
            break
        out.append(t)
    return "\n".join(out[-3:]), False, None


def s1_basis(rows, data_dir, get_law, titles, tally):
    out = []
    for row in rows:
        p = store.page(data_dir, "secondary", fname(row["dokumento_id"]) + ".html")
        if not store.has(p):
            tally["S1_not_downloaded"] += 1
            continue
        tally["S1_acts"] += 1
        pre, clean, changed = preamble(store.text(p))
        tally["S1_preamble_found"] += clean
        tally["S1_preamble_amended"] += changed is not None
        if not clean:
            continue
        meta = {"doc_id": row["dokumento_id"], "title": f"{row['priemusi_inst'].splitlines()[0]} {row['priimtas']} {row['rusis'].lower()} Nr. {row['atv_dok_nr']}: {row['pavadinimas'][:140]}",
                "priimtas": changed or row["priimtas"], "flags": []}
        unit = {"i": 0, "kind": "part", "seg": 0, "art": "preambulė", "part": None, "point": None, "parent": None, "notes": [],
                "text": pre, "repealed": None, "implicit": False, "num": None}
        pseudo = {"units": [unit], "segments": [{"idx": 0}], "structure_ok": True, "flat_page": False}
        for r in R.extract(pre):
            tally["S1_refs"] += 1
            outcome, fs = C.check_ref(r, pseudo, unit, meta, get_law, titles)
            tally["S1_outcome_" + outcome] += 1
            for f in fs:
                f["base_class"], f["class"], f["basis_date"] = f["class"], "S1", meta["priimtas"]
                f["claim"] = {"repealed": "Teisinis pagrindas – nuostata, kuri neteko galios", "repealed_section": "Teisinis pagrindas – nuostata netekusiame galios skirsnyje",
                              "missing": "Teisinis pagrindas – nuostata, kurios dabartinėje redakcijoje nėra", "law_not_in_force": "Teisinis pagrindas – įstatymas, kuris nebegalioja",
                              "predecessor": "Teisinis pagrindas – ankstesnis to paties pavadinimo įstatymas"}.get(f["status"], f["status"])
                f["url"] = URL.format(f["doc"])
                out.append(f)
    return out


YEAR_ACT_RE = re.compile(r"\b(?:19|20)\d{2}\s*(?:[–-]\s*(?:19|20)\d{2}\s*)?met(?:ams|ų|ais)\b", re.I)


def s1_weak(f):
    """Why a stale legal basis is not a strong finding, on top of the reasons of the reference check itself.

    basis_not_seen_then      the provision was not seen in the law's text of the day the preamble was written (it was absent,
                             or that edition is missing or unreadable) and no later repeal shows that it existed: the name of
                             the law may have been resolved to the wrong act, or the number misread
    citing_act_for_one_year  the act was made for one year or period (yearly fees and the like): its basis is of that time"""
    w = []
    if f["status"] in ("repealed", "repealed_section", "missing"):
        gone_later = f["status"].startswith("repealed") and (f.get("repealed_from") or "") > f["basis_date"]
        if f.get("then") not in ("existed_then", "in_force_soon_after") and not gone_later:
            w.append("basis_not_seen_then")
    if YEAR_ACT_RE.search(f["law"].split(": ", 1)[-1]):
        w.append("citing_act_for_one_year")
    return w


def s1_then(f, data_dir):
    """Did the provision named as the legal basis exist when the preamble was written? (reads the law's edition of that day)"""
    if f["status"] not in ("repealed", "repealed_section", "missing") or not f.get("tgt"):
        return None
    try:
        alle = H.editions(f["target_doc"], data_dir)
        eds = [e for e in alle if e["from"] <= f["basis_date"]]
        if not eds:
            return "no_edition_then"
        law = H.edition_law(f["target_doc"], eds[-1]["id"], data_dir)
        st = H.target_state(law, f["tgt"])
        if st == "alive":
            return "existed_then"
        # adopted but not yet in force on that day? look at the next two editions
        for e in [e for e in alle if e["from"] > f["basis_date"]][:2]:
            if H.target_state(H.edition_law(f["target_doc"], e["id"], data_dir), f["tgt"]) == "alive":
                return "in_force_soon_after"
        if law["flat_page"] or not law["structure_ok"]:
            return "unreadable_then"  # an old page without block structure: absence of a part or point proves nothing
        return {"repealed": "repealed_then", "absent": "absent_then"}.get(st, st)
    except Exception as e:  # noqa: BLE001
        return "error:" + type(e).__name__


# ---------------------------------------------------------------- run

def main(data_dir, role, out_dir, sec_split=None):
    os.makedirs(out_dir, exist_ok=True)
    log = resume.Log(f"{out_dir}/serious_progress.jsonl", {"role": role})  # law by law, so that a cut run goes on where it stopped
    today = log.today
    corpus = list(csv.DictReader(open(f"{data_dir}/corpus.csv", encoding="utf-8", newline="")))
    titles = C.Titles(f"{data_dir}/titles.csv")
    cache = {}

    def get_law(doc):
        if doc not in cache:
            p = store.page(data_dir, "raw", fname(doc) + ".html")
            cache[doc] = flatcheck.read(store.text(p), doc) if store.has(p) else None
        return cache[doc]

    insts, dropped = load_institutions(f"{data_dir}/institutions_activity.csv")

    def one(row):
        tally, findings, edges = collections.Counter(), [], []
        law = get_law(row["doc_id"])
        meta = {"doc_id": row["doc_id"], "title": row["title"], "priimtas": row["priimtas"], "flags": C.law_flags(law, row["title"])}
        walked = list(walk(law, meta, get_law, titles))
        tally["laws"] += 1
        tally["refs"] += len(walked)
        tally["refs_resolved_to_one_unit"] += sum(1 for w in walked if w[4] is not None)
        heads_by_unit = unit_heads(law)
        for u, r, outcome, fs, res, head in walked:
            if res is not None and not r["inherited"] and DELEG_RE.search(r["quote"] or ""):
                edges.append(edge(law, meta, u, r, res))
        findings += s6_self(law, meta, walked)
        findings += s4_definitions(law, meta, walked, get_law, titles, tally)
        findings += s5_institutions(law, meta, insts, heads_by_unit)
        findings += b2_mentions(law, meta, titles, heads_by_unit, tally)
        findings += s2_moved(law, meta, walked, data_dir, today, tally)
        H._parsed.clear()
        return {"findings": findings, "edges": edges, "tally": dict(tally)}

    tally, findings, edges = collections.Counter(), [], []
    todo = chosen(corpus, role)
    for n, row in enumerate(todo):
        got = log.done.get(row["doc_id"]) or log.put(row["doc_id"], one(row))
        findings += got["findings"]
        edges += [dict(e, src=tuple(e["src"]), tgt=tuple(e["tgt"])) for e in got["edges"]]
        tally.update(got["tally"])
        if n % 25 == 24:
            print(f"{n + 1}/{len(todo)} laws", file=sys.stderr, flush=True)
    tally["S5_institutions_on_list"], tally["S5_dropped_active_namesake"] = len(insts), dropped
    tally["laws_taken_from_an_earlier_start"] = log.resumed
    tally["S6_delegating_edges"] = len(edges)
    findings += s6_cycles(edges)
    if sec_split:
        rows = [r for r in csv.DictReader(open(f"{data_dir}/secondary.csv", encoding="utf-8", newline="")) if r["split"] == sec_split]
        s1 = s1_basis(rows, data_dir, get_law, titles, tally)
        for f in s1:
            f["then"] = s1_then(f, data_dir)
            tally["S1_then_" + str(f["then"])] += 1
            more = s1_weak(f)
            if more:
                f["weak"], f["tier"] = sorted(set(f.get("weak") or []) | set(more)), "candidate"
        findings += s1
    findings = once(findings)
    findings.sort(key=lambda f: (f["class"], f["doc"], json.dumps(f["at"], sort_keys=True), f["id"]))
    with open(f"{out_dir}/serious.jsonl", "w", encoding="utf-8") as fo:
        for f in findings:
            fo.write(json.dumps(f, ensure_ascii=False) + "\n")
    by = collections.Counter(f["class"] + "/" + f["tier"] for f in findings)
    json.dump({"role": role, "secondary_split": sec_split, "tally": dict(tally), "findings_by_class_tier": dict(by)},
              open(f"{out_dir}/serious_metrics.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(dict(by))
    print({k: v for k, v in sorted(tally.items())})


if __name__ == "__main__":
    main(*sys.argv[1:5])

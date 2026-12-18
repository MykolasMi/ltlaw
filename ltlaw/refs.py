"""Find references to articles / parts / points in the text of one structural unit.

A reference is a chain of numbered groups in descending order, e.g.
    [šio įstatymo] 46 straipsnio 1 dalies 1, 2 ir 4 punktuose
plus the designator in front of it, which says WHOSE article it is:
    self      šio įstatymo / šio kodekso / šio statuto
    this_art  šio straipsnio        this_part  šios dalies
    title     <Law title in genitive> (resolved later against the register's titles)
    const     Konstitucijos         foreign   EU and international acts
    abbrev    Įstatymo / Kodekso (a defined short name)      anaphor   to paties / minėto ...
    bare      nothing recognisable in front
Only self / this_* / title are ever checked. Everything else is counted, never guessed.
"""
import re

NUM = r"\d+(?:\.\d+)?(?:\^\d+)?[a-z]?"
JOIN = r"(?:\s*,\s*(?:ir\s+|arba\s+|bei\s+)?|\s+(?:ir(?:\s+\(ar(?:ba)?\))?|arba|bei|ar)\s+|\s*[–—-]\s*)"
LIST = rf"{NUM}(?:{JOIN}{NUM})*"
ART_W = r"straipsn(?:is|io|iui|į|iu|yje|iai|ių|iams|ius|iais|iuose)"
PART_W = r"dal(?:is|ies|iai|į|imi|yje|ys|ių|ims|imis|yse)"
POINT_W = r"punkt(?:as|o|ui|ą|u|e|ai|ų|ams|us|ais|uose)"
ORD = {"pirm": 1, "antr": 2, "treči": 3, "ketvirt": 4, "penkt": 5, "šešt": 6, "septint": 7, "aštunt": 8, "devint": 9, "dešimt": 10}
ORD_W = r"(?:pirm|antr|treči|ketvirt|penkt|šešt|septint|aštunt|devint|dešimt)(?:oji|osios|ajai|ąją|ąja|ojoje|oje|a|os|ai|ą)"
GROUP_RE = re.compile(rf"(?<![\w^./])(?:(?P<list>{LIST})|(?P<ord>{ORD_W}))\s+(?P<w>{ART_W}|{PART_W}|{POINT_W})\b", re.I)
LEVEL = {"s": 0, "d": 1, "p": 2}
CONNECT_RE = re.compile(r"^\s*(?:,|;)?\s*(?:ir|arba|bei|ar|taip pat|o taip pat)?\s*$", re.I)

SELF_RE = re.compile(r"\bši(?:o|ame|am|uo)\s+(konstitucinio\s+įstatymo|įstatym\w+|kodeks\w+|statut\w+)\s*$", re.I)
THIS_ART_RE = re.compile(r"\bšio\s+straipsnio\s*$", re.I)
THIS_PART_RE = re.compile(r"\bšios\s+dalies\s*$", re.I)
ANAPHOR_RE = re.compile(r"\b(?:to paties|tos pačios|minėt\w+|nurodyt\w+|to|tos|toki\w+)\s+(?:įstatymo|kodekso|statuto|straipsnio|dalies)\s*$", re.I)
TAIL_NOISE_RE = re.compile(r"(?:\s*\([^()]{0,160}\)|\s*Nr\.\s*[IVXLC]+-\d+\S*|\s*,)\s*$")
TITLE_HEAD_RE = re.compile(r"(konstitucinio\s+įstatymo|įstatymo|kodekso|statuto)\s*$")
CONST_RE = re.compile(r"\bKonstitucijos\s*$")
ABBREV_RE = re.compile(r"\b(Įstatymo|Kodekso|Statuto)\s*$")
FOREIGN_RE = re.compile(
    r"(?:\b(?:reglament\w+|direktyv\w+|sprendim\w+|konvencij\w+|sutart\w+|protokol\w+|chartij\w+|susitarim\w+|"
    r"rekomendacij\w+|pakt\w+|statut\w+)\b[^.;]{0,200}$)|(?:\d+/\d+(?:/[A-Z]{2,4})?\s*$)|(?:\((?:ES|EB|EEB|ES, Euratomas)\)\s*(?:Nr\.\s*)?[\d/]+\s*$)",
    re.I)
CAP_RE = re.compile(r"(?<![\w])[A-ZĄČĘĖĮŠŲŪŽ]")

DATED_RE = re.compile(r"redakcij|galiojus|iki šio (?:įstatymo|kodekso) įsigaliojimo", re.I)
REPEAL_CTX_RE = re.compile(r"neten?ka\w* galios|netekus\w* galios|neteko galios|pripažin\w+ netekus|\bpakeisti\b|\bpapildyti\b|išdėstyti|išbraukti|laikyti atitinkamai", re.I)
ENTRY_CTX_RE = re.compile(r"įsigalioj|taikom\w* nuo|galioja iki|pradedam\w* taikyti|netaikom\w* iki", re.I)
# headings of final / transitional articles; 'taikymas' and 'įgyvendinimas' count only when said of the act itself
# (dev run 06: the bare words also matched substantive headings such as "Skyriaus nuostatų taikymas")
FINAL_HEAD_RE = re.compile(r"įsigaliojim|baigiamosios|pereinam|neteku|netekę|netenka|"
                           r"(?:įstatymo|kodekso|statuto)\s+(?:nuostatų\s+)?(?:taikymas|įgyvendinimas)", re.I)
AMEND_TITLE_RE = re.compile(r"^\s*(?:pakeitimo|papildymo|pripažinimo\s+netekus)", re.I)


def _expand(lst):
    """'1, 2 ir 4–6' -> ([nums], [(start, end)]) ; ranges are kept as endpoints, not enumerated."""
    toks = re.findall(rf"{NUM}|[–—-]", lst)
    nums, ranges = [], []
    i = 0
    while i < len(toks):
        if toks[i] in "–—-":
            i += 1
            continue
        if i + 2 < len(toks) and toks[i + 1] in "–—-":
            ranges.append((toks[i], toks[i + 2]))
            i += 3
        else:
            nums.append(toks[i])
            i += 1
    return nums, ranges


def _sentence(text, a, b):
    s = max(text.rfind(". ", 0, a), text.rfind("; ", 0, a), text.rfind("\n", 0, a)) + 1
    ends = [x for x in (text.find(". ", b), text.find("; ", b), text.find("\n", b)) if x != -1]
    return text[s:(min(ends) + 1) if ends else len(text)].strip()


def designator(pre):
    """Classify what stands in front of a chain. Returns (kind, payload)."""
    pre = pre.rstrip()
    for _ in range(3):
        cut = TAIL_NOISE_RE.sub("", pre)
        if cut == pre:
            break
        pre = cut.rstrip()
    m = THIS_ART_RE.search(pre)
    if m:
        return "this_art", None
    if THIS_PART_RE.search(pre):
        return "this_part", None
    m = SELF_RE.search(pre)
    if m:
        w = m.group(1).lower()
        return "self", ("kodeks" if w.startswith("kodeks") else "statut" if w.startswith("statut") else "įstatym")
    if ANAPHOR_RE.search(pre):
        return "anaphor", None
    if CONST_RE.search(pre):
        return "const", None
    m = TITLE_HEAD_RE.search(pre)
    if m and not ABBREV_RE.search(pre):
        sent_start = max(pre.rfind(". "), pre.rfind("; "), pre.rfind("\n"), len(pre) - 260, 0)
        window = pre[sent_start:]
        cands = [window[c.start():] for c in CAP_RE.finditer(window)]
        return "title", cands[::-1]  # nearest capital letter first
    if ABBREV_RE.search(pre):
        return "abbrev", None
    if FOREIGN_RE.search(pre[-220:]):
        return "foreign", None
    return "bare", None


def extract(text, heading=""):
    """All reference chains in one unit's text. Each: dict(start, end, raw, kind, payload, art, part, point, ctx, quote)."""
    groups = []
    for m in GROUP_RE.finditer(text):
        w = m.group("w").lower()
        lvl = LEVEL["s" if w.startswith("s") else "d" if w.startswith("d") else "p"]
        if m.group("ord"):
            stem = next(k for k in ORD if m.group("ord").lower().startswith(k))
            if lvl != 1:
                continue
            nums, ranges, alpha = [str(ORD[stem])], [], False
            word = True
        else:
            nums, ranges = _expand(m.group("list"))
            alpha = any(re.search(r"[a-z]$", n) for n in nums + [x for r in ranges for x in r])
            word = False
        groups.append({"s": m.start(), "e": m.end(), "lvl": lvl, "nums": nums, "ranges": ranges, "alpha": alpha, "word": word})
    chains, cur = [], []
    for g in groups:
        if cur and g["lvl"] > cur[-1]["lvl"] and not text[cur[-1]["e"]:g["s"]].strip():
            cur.append(g)
        else:
            if cur:
                chains.append(cur)
            cur = [g]
    if cur:
        chains.append(cur)
    out, prev = [], None
    for ch in chains:
        a, b = ch[0]["s"], ch[-1]["e"]
        if ch[0]["word"] and len(ch) == 1:
            kind0, _ = designator(text[max(0, a - 300):a])
            if kind0 != "this_art":  # "pirmojoje dalyje" on its own is ordinary prose
                continue
        kind, payload = designator(text[max(0, a - 300):a])
        inherited = False
        if kind in ("bare", "foreign") and prev is not None and CONNECT_RE.match(text[prev["end"]:a]):
            kind, payload, inherited = prev["kind"], prev["payload"], True
        lv = {g["lvl"]: g for g in ch}
        r = {"start": a, "end": b, "raw": text[a:b], "kind": kind, "payload": payload, "inherited": inherited,
             "art": lv.get(0), "part": lv.get(1), "point": lv.get(2), "ctx_art": None, "ctx_part": None,
             "alpha": any(g["alpha"] for g in ch), "top": ch[0]["lvl"]}
        if inherited and prev is not None and ch[0]["lvl"] > 0:
            # ", 3 dalyje" after "46 straipsnio 1 dalies 2 punkte": same article (and part, for a bare point)
            r["ctx_art"] = prev["art"] or prev.get("ctx_art")
            if ch[0]["lvl"] == 2:
                r["ctx_part"] = prev["part"] or prev.get("ctx_part")
        sent = _sentence(text, a, b)
        after = text[b:b + 90]
        ctx = []
        if DATED_RE.search(after) or DATED_RE.search(text[max(0, a - 60):a]):
            ctx.append("dated")
        if REPEAL_CTX_RE.search(sent):
            ctx.append("repeal")
        if ENTRY_CTX_RE.search(sent):
            ctx.append("entry")
        if FINAL_HEAD_RE.search(heading or ""):
            ctx.append("final")
        if AMEND_TITLE_RE.match(text[b:b + 40]):
            ctx.append("amend_title")  # "... 5 ir 6 straipsnių pakeitimo įstatymas" is the NAME of an amending law
        r["ctx"] = ctx
        r["quote"] = sent[:700]
        # "27 straipsnio 1 dalyje, isskyrus sios dalies 6 punkta": "this part" may be the part just named, not the citing one
        r["antecedent"] = next((q for q in reversed(out) if q["part"] is not None and q["quote"] == r["quote"]), None) if kind == "this_part" else None
        out.append(r)
        prev = r
    return out


def residue(text):
    """Structural words that carry a number-like token the grammar did not take (roman numerals, letters, etc.)."""
    taken = [(m.start(), m.end()) for m in GROUP_RE.finditer(text)]
    n = 0
    for m in re.finditer(rf"(\S+)\s+(?:{ART_W}|{PART_W}|{POINT_W})\b", text, re.I):
        tok = m.group(1)
        if any(s <= m.start(1) < e or s < m.end() <= e for s, e in taken):
            continue
        if re.search(r"\d", tok) or re.fullmatch(r"[IVXLC]+|[a-z]\)?", tok):
            n += 1
    return n

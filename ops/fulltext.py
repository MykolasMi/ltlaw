"""Whole articles for the findings page: the article with the mistake, the wrong words marked; the other place (cited or contradicting); and,
where something was repealed or moved, the text as it stood before. A long article shows the paragraphs that matter and opens on a click.
Used by ops/make_radiniai.py; nothing is fetched, only stored pages and the register copy are read."""
import collections
import functools
import html
import os
import re
import sys

os.environ["LTLAW_OFFLINE"] = "1"
sys.path[:0] = [".", "ops"]
import context_cards as X  # noqa: E402
import law_parts as L  # noqa: E402
from ltlaw import history  # noqa: E402

SHORT, LONG, SIDE = 2400, 15000, 5000  # an article up to SHORT letters is open at once; of one over LONG only SIDE letters around the place are kept
NUMBER = re.compile(r"^[\d\s .,+–-]*\d[\d\s .,–-]*$")
ROW = re.compile(r"^\d+(\.\d+)*\.$")
PART, POINT = re.compile(r"^(\d+(?:\^\d+)?)\.\s?\S"), re.compile(r"^(\d+(?:\^\d+)?|[a-zž])\)")
esc = lambda s: html.escape(s or "", quote=False)


def tidy(s):
    """Superscripts as printed; a caret with nothing after it is a leftover of the conversion."""
    return re.sub(r"\^(?!\d)", "", re.sub(r"\^(\d+)\^?", r"<sup>\1</sup>", esc(s)))


HEADING = re.compile(rf"^({L.NUM})\^?\s*straipsnis\b")  # also "34^11^ straipsnis", a heading the conversion spoiled


raw = functools.lru_cache(maxsize=None)(X.raw)
open_edition = functools.lru_cache(maxsize=400)(X.edition)


@functools.lru_cache(maxsize=None)
def law(doc):
    """[(article number, heading, lines)] of today's text."""
    ls, out = raw(doc), [["", "", []]]
    for l in L.clean(ls) if ls else []:
        m = HEADING.match(l.strip())
        if m:
            out.append([m.group(1), l.strip(), []])
        out[-1][2].append(l)
    return [(a, t, join(b)) for a, t, b in out] if ls else []


PIECE = r"(?:Straipsni[oų]|Dalies|Punkt[oų]|Papunkč(?:io|ių)|Skyriaus|Skirsnio|Pried[oų]|Priedėlio|Preambulės|Formos|Šio įstatymo|Įstatymo)"
NOTE = re.compile(rf"^(?:{PIECE}\s+)?(?:(?:dalies|punkto|papunkčio|numeracijos|pavadinimo)\s+)*(?:pakeitima[is]|naikinima[is]|papildyma[is]):?$", re.I)
DAY = r"\d{4}[- ]\d\d[- ]\d\d"
INLINE = re.compile(rf"\s*{PIECE}(?:\s+(?:dalies|punkto|papunkčio|numeracijos|pavadinimo))*\s+(?:pakeitima[is]|naikinima[is]|papildyma[is]):(?:\s*Nr\.\s\S+?,\s{DAY},\s(?:Žin\.[^()]{{0,80}}\({DAY}\)(?:[;,]\sŽin\.[^()]{{0,80}}\({DAY}\))*(?:,\si\. k\. \S+)?|.{{0,120}}?i\. k\. \S+))+\s*")


def join(ls):
    """In tables every cell is a line: a figure goes to the line of its name. The heading of the next chapter is not part of the article."""
    ls = [l.strip() for l in ls]
    ls = [l for l in ls if l and not NOTE.match(l)]
    if ls and X.ANY_HEAD.match(ls[0]):
        while len(ls) > 2 and len(ls[-1]) < 160 and ls[-1] == ls[-1].upper() and re.search(r"[A-ZĄČĘĖĮŠŲŪŽ]{4}", ls[-1]):
            ls.pop()
    out = []
    for l in ls:
        if out and NUMBER.match(l) and not ROW.match(l) and len(l) < 24 and not X.ANY_HEAD.match(out[-1]):
            out[-1] += " | " + l
        else:
            out.append(l)
    return out


def flat(s):
    """(letters and digits only, position of each in s)"""
    c = [(x.lower(), i) for i, x in enumerate(s) if x.isalnum()]
    c = [(y, i) for x, i in c for y in x]
    return "".join(x for x, _ in c), [i for _, i in c]


def pieces(phrase):
    return [p for p in (flat(q)[0] for q in re.split(r"\.\.\.|…|\[…\]| / ", phrase or "")) if len(p) > 1]


def marks(lines, phrase, inside=None):
    """[(line, from, to)] of the words in these lines; words may run over several lines. [] when they are not all there."""
    rows = [i for i in range(len(lines)) if inside is None or i in inside]
    text, where = "", []
    for i in rows:
        f, pos = flat(lines[i])
        text += f
        where += [(i, p) for p in pos]
    out, start = [], 0
    for p in pieces(phrase):
        k = text.find(p, start)
        k = text.find(p) if k < 0 else k
        if k < 0:
            return []
        start = k + len(p)
        for i in sorted({where[j][0] for j in range(k, start)}):
            ps = [where[j][1] for j in range(k, start) if where[j][0] == i]
            out.append((i, min(ps), max(ps) + 1))
    return out


@functools.lru_cache(maxsize=None)
def flats(doc):
    return ["".join(flat(l)[0] for l in b[2]) for b in law(doc)]


def locate(doc, phrase, art=""):
    """(block, marks) where the words stand; the article named in the address first."""
    B = law(doc)
    order = sorted(range(len(B)), key=lambda i: (B[i][0] != art, i)) if art else range(len(B))
    need = pieces(phrase)
    texts = flats(doc) if need else []
    for i in order:
        if need and all(p in texts[i] for p in need):
            return i, marks(B[i][2], phrase)
    return None, []


def dated(lines, phrase):
    """A cited act written short in the finding ("2012 m. gruodžio 22 d. reglamentas Nr. 528/2012"): its date and number in one line."""
    m = re.match(r"(\d{4}) m\. (\w+) (\d+) d\..*?(\d+/\d+)", phrase or "")
    if not m:
        return []
    rx = re.compile(rf"({m[1]}\s*m\.\s*{m[2]}\s*{m[3]}\s*d\.)[^;]{{0,160}}?({re.escape(m[4])})")
    return [s for i, l in enumerate(lines) for g in rx.finditer(l) for s in ((i, *g.span(1)), (i, *g.span(2)))]


def doubles(lines, only=None):
    """The numbers that stand twice: parts of the article, or points of one part."""
    seen, out, part = {}, [], 0
    for i, l in enumerate(lines[1:], 1):
        a, b = PART.match(l), POINT.match(l)
        if a:
            part = i
        if a or b:
            seen.setdefault((0, a[1]) if a else (part, b[1] + ")"), []).append((i, 0, len((a or b)[1]) + 1))
    for (p, k), v in seen.items():
        if len(v) > 1 and (not only or k.strip(")") in only):
            out += v
    return out


ANNEX = re.compile(r"^\d+(\.\d+)*\.$")
ISSUER = re.compile(r"(Seimas|Vyriausybė|Teismas|Prezidentas|Taryba|ministras|ministerija|Aukščiausioji)\b[^.]{0,60},\s*\S+$", re.I)
SKIP = re.compile(r"^(TAR pastaba|Pastaba\.|\d{2,4}[-.]\d\d[-.]\d\d,\s*Žin|Žin\.|Lietuvos Respublikos (Konstitucinis Teismas|Seimas|Vyriausybė),.{0,60}$)")
SIGNED = re.compile(r"^(Skelbiu šį|Skelbiu šią|RESPUBLIKOS PREZIDENT|[A-ZĄČĘĖĮŠŲŪŽ ]{12,}$|_{5,})")


def annex_at(lines):
    """Where the list of amending acts, printed after the last article, begins (len(lines) when there is none)."""
    return next((i for i in range(1, len(lines)) if SIGNED.match(lines[i].strip()) or i < len(lines) - 1
                 and ANNEX.match(lines[i]) and len(lines[i + 1]) < 140 and ISSUER.search(lines[i + 1])), len(lines))


def counted(lines):
    """[[line, ...] for each paragraph] of an article whose law does not number its paragraphs; None when the law numbers them,
    when there is only one paragraph, or when the block is not an article. Points, lines that go on in small letters,
    register notes and the list of amending acts are not paragraphs."""
    if not lines or not HEADING.match(lines[0].strip()):
        return None
    end = annex_at(lines)
    if any(PART.match(lines[i]) and not SKIP.match(lines[i]) for i in range(1, end)):
        return None
    out = []
    for i in range(1, end):
        l = lines[i]
        if SKIP.match(l) or not re.search(r"[^\W\d_]", l):
            continue
        if out and (POINT.match(l) or l[:1].islower() or l[:1] in "|–-"):
            out[-1].append(i)
            continue
        out.append([i])
    return out if len(out) >= 2 else None


def part_lines(lines, part, point=""):
    c = counted(lines) if part else None
    if c is not None:
        if not re.fullmatch(r"\d+", part) or not 0 < int(part) <= len(c):
            return []
        r = (c[int(part) - 1][0], c[int(part) - 1][-1] + 1)
    else:
        r = X.part_range(lines, part) if part else (1, len(lines))
    if not r:
        return []
    if point:
        a = next((i for i in range(*r) if re.match(rf"^{re.escape(point)}\)", lines[i])), None)
        return [] if a is None else list(range(a, next((j for j in range(a + 1, r[1]) if POINT.match(lines[j]) or PART.match(lines[j])), r[1])))
    return list(range(*r))


def paint(s, spans):
    out, at = "", 0
    for a, b, *c in sorted(spans):
        if a < at:
            continue
        out += tidy(s[at:a]) + (f'<mark class="{c[0]}">' if c and c[0] else "<mark>") + tidy(s[a:b]) + "</mark>"
        at = b
    return out + tidy(s[at:])


CNOTE = '<p class="cnote">Šiame įstatyme straipsnio dalys nesunumeruotos. Numerius kairėje pridėjome mes, kad būtų lengviau rasti.</p>'


def view(lines, hits=(), spans=(), labels=None, fold=False, after=None):
    """The paragraphs: those that matter open, the others behind a button.
    labels {line: words} name what a marked line is; fold keeps even a short article folded to the marked lines;
    after {line: html} adds a row after a line (the place where a cited part would be). Paragraphs the law does not number get counted numbers."""
    labels, after = labels or {}, after or {}
    hits = {h for h in hits if h < len(lines)} | {s[0] for s in spans} | set(labels) | set(after)
    cnt = counted(lines)
    cnum = {p[0]: k + 1 for k, p in enumerate(cnt)} if cnt else {}
    cut = ""
    if sum(map(len, lines)) > LONG and hits:  # an annex or a very long article
        lo, hi = min(hits), max(hits)
        if sum(map(len, lines[lo:hi + 1])) > LONG:
            hi = lo
        a, n = lo, 0
        while a > 0 and n < SIDE:
            a -= 1; n += len(lines[a])
        b, n = hi + 1, 0
        while b < len(lines) and n < SIDE:
            n += len(lines[b]); b += 1
        cut = "Straipsnis ar priedas labai ilgas: čia tik jo dalis aplink šią vietą."
    else:
        a, b = 0, len(lines)
        if sum(map(len, lines)) > LONG * 2:
            n = 0
            for b in range(len(lines)):
                n += len(lines[b])
                if n > LONG:
                    break
            cut = "Tekstas labai ilgas: čia tik jo pradžia."
    rng = list(range(a, b))
    size = sum(len(lines[i]) for i in rng)
    near = set(rng)
    if size > SHORT or fold:
        near = {a} if a == 0 else set()
        for h in hits:
            near |= {h - 1, h, h + 1}
            if POINT.match(lines[h]):  # a point is read together with the words that open the list
                k = next((j for j in range(h, -1, -1) if not POINT.match(lines[j]) and j < h), None)
                near |= {k} if k is not None else set()
        if not hits:
            n = 0
            for i in rng:
                n += len(lines[i])
                if n > SHORT and i > a:
                    break
                near.add(i)
    by = {}
    for i, *x in spans:
        by.setdefault(i, []).append(tuple(x))
    out, far = [], 0

    def gap():
        nonlocal far
        if far:
            out.append(f'<button class="gap" type="button">··· dar {far} {"pastraipa" if far % 10 == 1 and far % 100 != 11 else "pastraipų" if far % 10 == 0 or 10 < far % 100 < 20 else "pastraipos"}, rodyti visą straipsnį</button>')
        far = 0
    if cnum and (a != 0 or not X.ANY_HEAD.match(lines[0])):
        out.append(CNOTE)
    for i in rng:
        c = ["h"] if i == 0 and X.ANY_HEAD.match(lines[0]) else []
        c += ["hit"] if i in hits else []
        c += ["cnr"] if i in cnum else []
        if i not in near:
            c.append("far"); far += 1
        else:
            gap()
        pre = (f'<span class="cn" title="Numerį pridėjome mes">{cnum[i]}</span>' if i in cnum else "") + (f'<span class="lb">{labels[i]}</span>' if i in labels else "")
        out.append(f'<p{" class=" + chr(34) + " ".join(c) + chr(34) if c else ""}>{pre}{paint(lines[i], by.get(i, ()))}</p>')
        if i == 0 and cnum and "h" in c:
            out.append(CNOTE)
        if i in after:
            gap()
            out.append(after[i])
    gap()
    if cut:
        out.append(f'<p class="cut">{cut}</p>')
    flags = ("<!--R2-->" if cnum else "") + ("<!--R1-->" if after else "") + ("<!--R3-->" if labels else "")
    return f'<div class="art">{"".join(out)}</div>{flags}'


def nkey(n):
    return [int(x) for x in re.findall(r"\d+", n or "")] or [0]


def listed(ns):
    ns = [tidy(n) for n in ns]
    return ns[0] if len(ns) == 1 else ", ".join(ns[:-1]) + " ir " + ns[-1]


def units(lines):
    """[(number, first line, last line + 1)] of the parts of an article: its own numbers, or counted ones."""
    c, end = counted(lines), annex_at(lines)
    if c:
        return [(str(k + 1), p[0], (c[k + 1][0] if k + 1 < len(c) else end)) for k, p in enumerate(c)]
    starts = [(PART.match(lines[i])[1], i) for i in range(1, end) if PART.match(lines[i])]
    return [(n, i, starts[k + 1][1] if k + 1 < len(starts) else end) for k, (n, i) in enumerate(starts)]


def ending(lines, art, missing):
    """Rows that show where a cited part or point that does not exist would stand. missing: [(part, point)].
    -> (lines to show, {line: html of the row after it})"""
    show, after = set(), {}
    ps = units(lines)
    end = annex_at(lines)
    gone_parts = sorted({p for p, q in missing if p and not part_lines(lines, p)}, key=nkey)
    gone_points = collections.defaultdict(list)
    for p, q in missing:
        if q and p not in gone_parts and not part_lines(lines, p, q):
            gone_points[p].append(q)

    def row(i, text):
        if text not in after.get(i, ""):
            after[i] = after.get(i, "") + f'<p class="hit none end">{text}</p>'

    def piece(a, b):  # a part to show: whole when short, else its first and last lines
        k = list(range(a, b))
        show.update(k if len(k) <= 4 and sum(len(lines[i]) for i in k) < 1500 else (k[0], k[-1]))
        return k[-1]

    by_prev = collections.defaultdict(list)
    for m in gone_parts:
        lo = [u for u in ps if nkey(u[0]) < nkey(m)]
        by_prev[max(lo, key=lambda u: nkey(u[0])) if lo else None].append(m)
    for prev, ms in by_prev.items():
        many = len(ms) > 1
        tail = f"{listed(ms)} dal{'ių' if many else 'ies'} nėra."
        if not ps:
            last = max((i for i in range(1, end) if not SKIP.match(lines[i])), default=0)
            show.add(last)
            row(last, f"Čia {tidy(art)} straipsnis baigiasi. Jis į dalis neskirstomas – {tail}")
        elif prev is None:
            row(0, f"{tidy(art)} straipsnis prasideda {tidy(ps[0][0])} dalimi. {tail}")
        else:
            last = piece(prev[1], prev[2])
            nxt = [u for u in ps if nkey(u[0]) > nkey(ms[-1])]
            row(last, f"Čia {tidy(art)} straipsnis baigiasi. {tail}" if not nxt else f"Po {tidy(prev[0])} dalies eina {tidy(nxt[0][0])} dalis. {tail}")
    for p, qs in gone_points.items():
        k = part_lines(lines, p) if p else list(range(1, end))
        pts = [(POINT.match(lines[i])[1], i) for i in k if POINT.match(lines[i])]
        qs = sorted(set(qs), key=nkey)
        tail = f"{listed(qs)} punkt{'ų' if len(qs) > 1 else 'o'} nėra."
        whose = f"{tidy(art)} straipsnio {tidy(p)} dal" if p else f"{tidy(art)} straipsn"
        if not pts:
            last = k[-1] if k else 0
            show.update({k[0], last} if k else {0})
            row(last, f"Čia baigiasi {whose}{'is' if p else 'is'}. {'Ji' if p else 'Jis'} punktų neturi – {tail}")
            continue
        lo = [t for t in pts if nkey(t[0]) < nkey(qs[0])]
        hi = [t for t in pts if nkey(t[0]) > nkey(qs[-1])]
        show.add(k[0])
        if lo:
            i = lo[-1][1]
            j = next((t[1] for t in pts if t[1] > i), k[-1] + 1)
            last = piece(i, j)
        else:
            last = k[0]
        row(last, f"Čia baigiasi {whose}{'ies' if p else 'io'} punktų sąrašas. {tail}" if not hi else
            f"Po {tidy(lo[-1][0])} punkto eina {tidy(hi[0][0])} punktas. {tail}" if lo else f"Punktai prasideda {tidy(hi[0][0])} punktu. {tail}")
    return show, after


def panel(kind, title, body, note=""):
    return f'<section class="txt {kind}"><h5>{title}{f"<span>{note}</span>" if note else ""}</h5>{body}</section>'


def wrap(ps):
    """Two texts stand side by side, where the screen is wide enough."""
    left = [p for p in ps if 'class="txt here"' in p[:30]]
    right = [p for p in ps if p not in left]
    return f'<div class="texts n{1 + bool(left and right)}">' + "".join(f'<div class="col">{"".join(c)}</div>' for c in (left, right) if c) + "</div>" if ps else ""


def missing_article(doc, art, lines=None):
    """The neighbours of an article that is not there."""
    heads = [(HEADING.match(l.strip()).group(1), l.strip()) for l in lines if HEADING.match(l.strip())] if lines else [(a, t) for a, t, _ in law(doc) if a]
    key = lambda n: [int(x) for x in re.findall(r"\d+", n)]
    lo = [h for h in heads if key(h[0]) < key(art)]
    hi = [h for h in heads if key(h[0]) > key(art)]
    o = f"<p>{tidy(max(lo, key=lambda h: key(h[0]))[1])}</p>" if lo else ""
    o += f'<p class="hit none">— {tidy(art)} straipsnio čia nėra —</p>'
    return f'<div class="art">{o}' + (f"<p>{tidy(min(hi, key=lambda h: key(h[0]))[1])}</p>" if hi else "") + "</div>"


def alive(lines, part="", point=""):
    """Does the place have text of its own in this edition?"""
    if not lines:
        return False
    k = part_lines(lines, part, point) if part or point else list(range(1, len(lines)))
    t = " ".join(lines[i] for i in k)
    return len(re.sub(r"\W", "", t)) > 12 and not re.search(r"^\W*(\d+(\^\d+)?[.)]\s*)?neteko galios", t, re.I)


def before(doc, at, limit=None):
    """(date, lines) - the last stored edition in which the place still had its text."""
    try:
        es = history.editions(doc, "data")
    except (FileNotFoundError, KeyError, ValueError):
        return None, None
    for e in reversed(es):
        if limit and e["from"] >= limit:
            continue
        ls = open_edition(doc, e["id"])
        if not ls:
            continue
        b, _ = X.pick(ls, at["art"])
        if b and alive(join(b), at.get("part") or "", at.get("point") or ""):
            return e["from"], join(b)
    return None, None


# ---------------------------------------------------------------- the texts of one finding
AGAINST = {"PR": "Su kuo nesutampa", "SK": "Su kuo nesutampa", "SV": "Kaip pavadinta kitur", "ND": "Nurodyta ar palyginama vieta", "K": "Nurodyta ar palyginama vieta"}
OWN = re.compile(rf"ši(?:o|ame|uo) ([Įį]statym|[Kk]odeks|[Ss]tatut)\w*\s+({L.NUM})\s*straipsni\w*(?:\s+(\d+(?:\^\d+)?)\s*dal\w+)?(?:\s+(\d+(?:\^\d+)?)\s*punkt)?")
SAME_ART = re.compile(r"šio straipsnio\s+(\d+(?:\^\d+)?)\s*dal\w+(?:\s+(\d+(?:\^\d+)?)\s*punkt)?")


def spec(o):
    """One "other place" of ops/whole_law_findings.py -> (label, article, part, point, phrase)."""
    label, pl = o if isinstance(o, tuple) else ("", o)
    pl, _, phrase = ("~" + pl if label else pl).partition("~")
    return (label, *(pl.split("/") + ["", ""])[:3], phrase)


def block_of(doc, art, near=None):
    """Number of the block with this article; of several (a code inside the law that approves it) the one closest to the citing place."""
    k = [i for i, b in enumerate(law(doc)) if b[0] == art]
    return min(k, key=lambda i: abs(i - near) if near is not None else -len(law(doc)[i][2])) if k else None


NUM_ = r"\d+(?:\^\d+)?"
RANGE_ = rf"{NUM_}(?:\s*[–-]\s*{NUM_})?"
LIST_ = rf"{RANGE_}(?:(?:,\s*|\s+ir\s+|\s+arba\s+){RANGE_})*"
ART_ = r"\d+(?:\.\d+)?(?:\^\d+)?"
REF_A = re.compile(rf"(?P<a>{ART_})\s+straipsni\w*(?:\s+(?P<p>{LIST_})\s+dal\w*)?(?:\s+(?P<q>{LIST_})\s+punkt\w*)?")
REF_P = re.compile(rf"(?P<p>{LIST_})\s+dal(?:is|ys|ies|ių|yje|yse|imi|imis|į|ims)\b(?:\s+(?P<q>{LIST_})\s+punkt\w*)?")
REF_Q = re.compile(rf"(?P<q>{LIST_})\s+punkt\w*")
REF_BARE = re.compile(rf"(?:[Tt]urėj\w* būti|[Tt]urėtų būti|[Tt]uri būti)\s+(?P<p>{LIST_})(?=[\s.,;)]|$)")
FOREIGN = re.compile(r"(?<!šio )(?<!Šio )\b\w*(įstatymo|kodekso|reglamento|direktyvos|statuto|Konstitucijos|nutarimo|taisyklių|aprašo|įsakymo|sutarties)\s*$")
COUNT_CUE = re.compile(r"(\byra|\bturi|\btik|\biš|\bnuo|\biki|\bliko)\s+(tik\s+)?$")
SHOULD_CUE = re.compile(r"(turėj\w* būti|turi būti|turėtų būti|\byra\b|išvardyt|aprašyt|kalbama|dabar|esanči|nustatyt|reglamentuoj|skirt)[^.;]{0,40}$", re.I)
POINTS_CUE = re.compile(r"(nurod\w*|remiasi|mini\w*|cituoj\w*|atsiremia|pagal|kaip|į)[^.;]{0,25}$", re.I)
HERE_WORD = {"PR": "Viena taisyklė", "SK": "Viena taisyklė", "KT": "Ši vieta minima Konstitucinio Teismo nutarime"}


def expand(lst):
    out = []
    for x in re.split(r",\s*|\s+ir\s+|\s+arba\s+", lst or ""):
        m = re.fullmatch(rf"(\d+)\s*[–-]\s*(\d+)", x.strip())
        if m and int(m[2]) - int(m[1]) <= 12:
            out += [str(n) for n in range(int(m[1]), int(m[2]) + 1)]
        elif x.strip():
            out.append(x.strip())
    return out


def place_refs(place):
    """'122^6 str. 7, 9 ir 13 d.' -> [(art, part, point)]"""
    out = []
    for m in re.finditer(rf"(?P<a>{ART_}(?:(?:,\s*|\s+ir\s+){ART_})*)\s+str\.(?:\s+(?P<p>{LIST_})\s+d\.)?(?:\s+(?P<q>{LIST_})\s+p\.)?", place or ""):
        for a in expand(m["a"]):
            for p in expand(m["p"]) or [""]:
                for q in expand(m["q"]) or [""]:
                    out.append((a, p, q))
    return out


def text_refs(text, art0, bare_points=False):
    """Places of the same law named in a sentence: [(art, part, point, position)]. Only what can be read without guessing:
    "N straipsnio X dalis", "šio straipsnio X dalis", and a bare "X dalis" while no other article has been named before it
    (then it can only be the entry's own article). Places of another law, and counts ("yra tik 3 dalys"), are left out."""
    out, taken, hits, other = [], [], [], False
    for rx in (REF_A, REF_P, REF_Q, REF_BARE):
        for m in rx.finditer(text or ""):
            if any(a <= m.start() < b for a, b in taken):
                continue
            taken.append(m.span())
            hits.append((m.start(), rx, m))
    for pos, rx, m in sorted(hits, key=lambda t: t[0]):
        before = text[max(0, pos - 60):pos]
        if rx is REF_A:
            if FOREIGN.search(before) or m["a"] != art0:
                other = True
            if FOREIGN.search(before):
                continue
            art = m["a"]
        else:
            if COUNT_CUE.search(before):
                continue
            if re.search(r"šio straipsnio\s*$", before, re.I):
                art = art0
            elif other or (rx is REF_Q and not bare_points):
                continue
            else:
                art = art0
        ps = expand(m.groupdict().get("p")) or [""]
        qs = expand(m.groupdict().get("q")) or [""]
        if rx is REF_A and ps == [""] and qs == [""]:
            continue  # a whole article named in passing
        out += [(art, p, q, pos) for p in ps for q in qs]
    return out


def named(e, art0):
    """[(art, part, point, role)] for every place of this law the entry names: in its place and, where it can be read
    without guessing, in its explanation. Roles: here (the place), cited (named in the quoted words), should
    ("turėjo būti ..."), other (the second rule of a clash), named (only mentioned)."""
    cls = e.get("cls") or ""
    here = [(a, p, q) for a, p, q in place_refs(e.get("place"))]
    out = [(a, p, q, "here") for a, p, q in here]
    flat_points = bool(here) and not any(p for _, p, _ in here)
    quoted = {(a, p, q) for a, p, q, _ in text_refs(e.get("quote") or "", art0, flat_points)}
    what = e.get("what") or ""
    refs = text_refs(what, art0, flat_points)
    size = collections.Counter(pos for *_, pos in refs)
    for a, p, q, pos in refs:
        if REF_BARE.match(what, pos) and (size[pos] != len(here) or len(here) < 2):
            continue  # "turėjo būti 2–4" without a unit is read as parts only when it lines up with the parts of the place
        sent = re.split(r"[.;]\s", what[max(0, pos - 70):pos])[-1]
        if re.match(r"(turėj\w*|turėtų|turi) būti", what[pos:], re.I) or re.search(r"(turėj\w*|turėtų|turi) būti\W*$", sent, re.I):
            role = "should"
        elif cls in ("PR", "SK"):
            role = "other"
        elif (a, p, q) in quoted or re.search(r"\bnurodo\w*\s*$", sent):
            role = "cited"
        else:
            role = "named"
        if (a, p, q) in here and role in ("other", "named"):
            continue
        out.append((a, p, q, role))
    seen, res = set(), []
    for t in out:
        if t not in seen:
            seen.add(t); res.append(t)
    return res


def role_words(role, cls):
    return {"here": HERE_WORD.get(cls, "Čia klaida"), "cited": "Į šią vietą nurodoma", "should": "Turėjo būti nurodyta ši vieta",
            "other": "Kita taisyklė" if cls in ("PR", "SK") else "Minima paaiškinime", "named": "Minima paaiškinime"}[role]


def by_hand(e, others, against, ed=""):
    """Panels of a finding from ops/whole_law_findings.py. -> (html, labels of the other places that are now shown)"""
    doc, art = e["doc"], (re.match(r"([\d.^]+) str", e["place"]) or ["", ""])[1]
    here, m = locate(doc, e["quote"], art) if e["quote"] else (block_of(doc, art), [])
    B = law(doc)
    if here is None:
        here = next((i for i, b in enumerate(B) if dated(b[2], e["quote"])), None)
        m = dated(B[here][2], e["quote"]) if here is not None else []
    if here is None:  # words that run over a chapter heading: the lines of the page around them
        ls = [l.strip() for l in raw(doc) or [] if l.strip()]
        ms = marks(ls, e["quote"]) if e["quote"] else []
        if not ms:
            return "", []
        a = max(0, ms[0][0] - 4)
        ls = ls[a:ms[-1][0] + 5]
        return wrap([panel("here", "Čia yra klaida", view(ls, (), [(i - a, x, y) for i, x, y in ms]), tidy(e["place"]) + (f" · {esc(ed)}" if ed else ""))]), []
    if not m and (e["cls"] == "G1" or re.search(r"du kartus|dvi \d+ dal|yra dvi", e.get("what") or "")):
        m = doubles(B[here][2], re.findall(r"[\d^]+(?= (?:dal|punkt))", e.get("what") or "")) or doubles(B[here][2])
    spans, hits = {here: [(*x, "") for x in m]}, {here: set()}
    if not m and art:
        hits[here] |= set(part_lines(B[here][2], (re.search(r"str\. ([\d^]+) d", e["place"]) or ["", ""])[1]))
    labels, names = {here: [e["place"]] if e["place"] else []}, []
    want = [spec(o) for o in others]
    if not want and against and locate(doc, against)[0] is not None and flat(against)[0] != flat(e["quote"])[0]:
        want = [("", "", "", "", against)]
    if not want and e["cls"] in ("ND", "PR"):
        want = [("", x[2], x[3] or "", x[4] or "", "") for x in OWN.finditer(e["quote"])] + [("", B[here][0], x[1], x[2] or "", "") for x in SAME_ART.finditer(e["quote"])]
    for label, a, p, q, phrase in want:
        if a:
            i = block_of(doc, a, here)
            if i is None:
                continue
            k = part_lines(B[i][2], p, q) if p or q else []
            ms = marks(B[i][2], phrase, set(k) or None) if phrase else marks(B[i][2], against, set(k) or None) if against else []
        else:
            i, ms = locate(doc, phrase or against)
            k = []
            if i is None:
                continue
        name = label or (f"{a} str." + (f" {p} d." if p else "") + (f" {q} p." if q else "") if a else f"{B[i][0]} str." if B[i][0] else "")
        hits.setdefault(i, set()).update(k)
        spans.setdefault(i, []).extend((*x, "o") for x in ms)
        labels.setdefault(i, [])
        if name and name not in labels[i] and i != here:
            labels[i].append(name)
        names.append(name)
    tags, gone, added = places_named(e, B, here, hits, spans, labels, names, doc)
    out = []
    for i in sorted(hits, key=lambda i: i != here):
        ok = [s for s in spans.get(i, []) if s[3] != "o" or not any(t[3] == "" and t[0] == s[0] and t[1] < s[2] and s[1] < t[2] for t in spans[i])]
        first = i == here
        show, after = ending(B[i][2], B[i][0], gone[i]) if gone.get(i) else (set(), {})
        out.append(panel("here" if first else "there", "Čia yra klaida" if first else AGAINST.get(e["cls"], "Kita vieta"),
                         view(B[i][2], hits[i] | show, ok, labels=tags.get(i), after=after, fold=bool(after)),
                         "; ".join(tidy(x) for x in labels[i]) + (f" · {esc(ed)}" if ed and first else "")))
    return wrap(out) + ("<!--R3-->" if added else ""), names


def places_named(e, B, here, hits, spans, labels, names, doc):
    """Every place of this law that the entry names is shown and, when there are several, labelled in words.
    -> ({block: {line: label}}, {block: [(part, point) that do not exist]})"""
    if not place_refs(e.get("place")) or e.get("cls") == "G1" or re.search(r"du kartus|dvi \d+|du \d+|yra dvi|yra du", e.get("what") or ""):
        return {}, {}, False  # no article in the place (an annex, an act of points), or a number printed twice: nothing to add
    refs = [r for r in named(e, B[here][0]) if r[1] or r[2]]  # a whole article named: its heading is always shown
    tags, gone, rows, added = {}, collections.defaultdict(list), {}, False
    for a, p, q, role in refs:
        i = here if a == B[here][0] else block_of(doc, a, here)
        if i is None:
            continue
        k = part_lines(B[i][2], p, q)
        if not k:
            added = True
            if (p, q) not in gone[i]:
                gone[i].append((p, q))
            hits.setdefault(i, set()); labels.setdefault(i, [])
            continue
        rows[a, p, q] = (i, k[0])
        new_panel = i not in hits
        hits.setdefault(i, set())
        labels.setdefault(i, [])
        if not (set(k) & (hits[i] | {x[0] for x in spans.get(i, [])})):
            hits[i].update(k if len(k) <= 6 else k[:1])
            added = True
            nm = f"{a} str." + (f" {p} d." if p else "") + (f" {q} p." if q else "")
            if i != here and nm not in labels[i] and (new_panel or labels[i]):
                labels[i].append(nm)
            names.append(nm)
    if len({r[:3] for r in refs}) < 2 or not added:  # labels only where a named place was hidden or unmarked
        return tags, gone, added
    cls = e.get("cls") or ""
    by_role = collections.defaultdict(list)
    for a, p, q, role in refs:
        if (a, p, q) in rows:
            by_role[role].append((a, p, q))
    H, C, S = by_role["here"], by_role["cited"], by_role["should"]
    pair = len(H) > 1 and len(H) == len(C) and (not S or len(S) == len(H))
    d = lambda t: (f"{t[1]} d." if t[1] else "") + (f" {t[2]} p." if t[2] else "") if t[0] == H[0][0] else f"{t[0]} str." + (f" {t[1]} d." if t[1] else "")
    for a, p, q, role in refs:
        if (a, p, q) not in rows:
            continue
        i, line = rows[a, p, q]
        w = role_words(role, cls)
        if pair and role in ("here", "cited", "should"):
            L = {"here": H, "cited": C, "should": S}[role]
            j = L.index((a, p, q))
            w = (f"Klaida: nurodo {d(C[j])}" + (f", turėtų – {d(S[j])}" if S else "")) if role == "here" else \
                f"Į ją nurodo {d(H[j])}" if role == "cited" else f"Ją turėjo nurodyti {d(H[j])}"
        t = tags.setdefault(i, {})
        t[line] = (t[line] + " · " + w) if line in t and w not in t[line] else t.get(line, w)
    return tags, gone, added


def by_tool(xs, place, name, ed, what=""):
    """Panels of findings of the tool: the citing articles with the reference marked, the cited place today, and the text it had before."""
    cite, cited, then, seen = {}, {}, [], set()
    for x in xs:
        at = x.get("at") or (x.get("host") if isinstance(x.get("host"), dict) else {}) or {}
        ls, ev = raw(x["doc"]), x.get("evidence") or {}
        if not ls:
            continue
        art = at.get("art") or (str(x["num"]) if x.get("num") else "")
        ref = x.get("ref") or ev.get("ref") or ""
        if art and art != "preambulė":
            b, _ = X.pick(ls, art, x.get("quote") or "")
        else:
            q = X.squash(x.get("quote") or "")[:50]
            i = next((i for i, l in enumerate(ls) if q and q in X.squash(l)), None)
            b = ls[max(0, i - 3):i + 6] if i is not None else None
        if not b:
            continue
        b = join(b)
        c = cite.setdefault((x["doc"], b[0]), [b, set(), [], [], name(x)])
        i = X.line_of(b, x.get("quote") or "", ref, at.get("part"), at.get("point")) if x["class"] != "G1" else None
        if i is not None:
            c[1].add(i)
            c[2] += [(*m, "") for m in marks(b, ref, {i})] if ref else [(*m, "") for m in marks(b, x.get("quote") or "", {i})]
        if place(x) and place(x) not in c[3]:
            c[3].append(place(x))
        t, td = x.get("tgt") or ev.get("target_at") or {}, x.get("target_doc") or ev.get("target_doc")
        if x["class"] in ("B", "B2", "D", "G1", "G2", "E1", "E2") or not t.get("art") or not td:
            continue
        key = (td, t["art"], t.get("part") or "", t.get("point") or "")
        if key in seen:
            continue
        seen.add(key)
        tl = raw(td)
        if not tl:
            continue
        tb, _ = X.pick(tl, t["art"])
        title = "" if td == x["doc"] else X.K.shown_title(x.get("target_law") or ev.get("target_law") or "", t)[:110]
        title = re.sub(r"^Lietuvos Respublikos ", "", title)
        adr = f"{t['art']} str." + (f" {t['part']} d." if t.get("part") else "") + (f" {t['point']} p." if t.get("point") else "")
        old_adr = adr
        if tb is None:
            cited[key] = panel("there", "Nurodyta vieta šiandien", missing_article(td, t["art"], tl), tidy("; ".join(filter(None, (title[:1].upper() + title[1:], adr)))))
        else:
            tb = join(tb)
            k = part_lines(tb, t.get("part") or "", t.get("point") or "") if t.get("part") or t.get("point") else [0]
            own = cite.get((td, tb[0]))
            gone = "" if k else f'<p class="cut none">{"Tokio punkto" if t.get("point") and part_lines(tb, t.get("part") or "") else "Tokios dalies"} čia nėra: {tidy(adr)}</p>'
            mv = ev.get("moved_at") or {}
            if mv.get("art") == t["art"]:  # moved inside the article: show where the text stands now
                k = k + part_lines(tb, mv.get("part") or "", mv.get("point") or "")
                adr += " (čia dabar kitas tekstas); tas tekstas dabar – " + mv["art"] + " str." + (f" {mv['part']} d." if mv.get("part") else "") + (f" {mv['point']} p." if mv.get("point") else "")
            elif mv.get("art"):
                mb, _ = X.pick(tl, mv["art"])
                if mb:
                    mb = join(mb)
                    then.append(panel("there", "Kur tas tekstas yra dabar", view(mb, part_lines(mb, mv.get("part") or "", mv.get("point") or "") if mv.get("part") or mv.get("point") else [0]),
                                      tidy(mv["art"] + " str." + (f" {mv['part']} d." if mv.get("part") else "") + (f" {mv['point']} p." if mv.get("point") else ""))))
            if own and k:
                own[1] |= {i for i in k if len(k) < 30}
            if own and not gone:
                pass
            else:
                cited.setdefault((td, t["art"], "", ""), [tb, set(), [], title, "", []])
                c2 = cited[(td, t["art"], "", "")]
                c2[1] |= set(k); c2[2].append(adr)
                if gone:
                    c2[5].append((t.get("part") or "", t.get("point") or ""))
        if len(then) < 3:
            if ev.get("then_edition"):
                ol = open_edition(td, ev["then_edition"])
                ob = X.pick(ol, t["art"])[0] if ol else None
                day, ob = (ev.get("as_of"), join(ob)) if ob else (None, None)
            else:
                day, ob = before(td, t, (x.get("repealed_from") or ev.get("repealed_from") or None))
            if ob:
                k = part_lines(ob, t.get("part") or "", t.get("point") or "") if t.get("part") or t.get("point") else []
                then.append(panel("then", "Kas ten buvo anksčiau", view(ob, k), tidy(old_adr) + f" · redakcija nuo {esc(day)}"))
    more = False
    if what and cite:  # parts of the same law named in the explanation are shown too
        doc0 = next(iter(cite))[0]
        art0 = next(iter(cite.values()))[0][0].split(" ")[0]
        for a, p, q, _ in text_refs(what, art0):
            if not (p or q):
                continue
            for (d, _), (b, h, s, pl, n) in cite.items():
                if b[0].split(" ")[0] == a:
                    k = part_lines(b, p, q)
                    if k and not set(k) & (h | {x[0] for x in s}):
                        h.update(k if len(k) <= 6 else k[:1]); more = True
            for c in cited.values():
                if not isinstance(c, str) and c[0][0].split(" ")[0] == a and next((kk for kk, v in cited.items() if v is c))[0] == doc0:
                    k = part_lines(c[0], p, q)
                    if k and not set(k) & c[1]:
                        c[1].update(k if len(k) <= 6 else k[:1]); more = True
    out = [panel("here", "Čia yra klaida", view(b, h, s), "; ".join(filter(None, [esc(n[:90]) if len(cite) > 1 or not pl else "", "; ".join(tidy(p) for p in pl), esc(ed(d))])))
           for (d, _), (b, h, s, pl, n) in list(cite.items())[:3]]
    for c in list(cited.values())[:3]:
        if not isinstance(c, str) and c[5]:
            show, after = ending(c[0], c[0][0].split(" ")[0] if HEADING.match(c[0][0]) else "", c[5])
            body = view(c[0], c[1] | show, after=after, fold=True)
        else:
            body = "" if isinstance(c, str) else view(c[0], c[1])
        out.append(c if isinstance(c, str) else panel("there", "Nurodyta vieta šiandien", body, tidy("; ".join(filter(None, (c[3][:1].upper() + c[3][1:], ", ".join(c[2])))))))
    return wrap(out + then) + ("<!--R3-->" if more else "")


# ---------------------------------------------------------------- the long lists: texts kept apart, loaded when an entry is opened
KINDS = {"contradiction": "PR", "ref": "ND", "term": "SV", "numbering": "G1"}


def by_report(r, ed=""):
    """Panels of one report of the AI readers: the article with the words and the other place the reader quoted."""
    return by_hand(dict(doc=r["doc"], place=r.get("art") or "", quote=r.get("quote") or "", cls=KINDS.get(r["kind"], "TX"), what=""), (), r.get("against") or "", ed)[0]


def unfold(text):
    """The register copy keeps an article as one line: cut before its parts and points."""
    head, _, body = INLINE.sub("\n", text).partition("\n")
    body = re.sub(r"(?<=[.;:])\s+(?=\d{1,2}(?:\^?\d{1,2})?[.)]\s?[A-ZĄČĘĖĮŠŲŪŽa-ząčęėįšųūž„])", "\n", body)
    return [l.strip() for l in [head] + body.split("\n") if l.strip()]


def by_candidate(c):
    """Panels of a candidate of a lower-level act (ops/cand_texts.py)."""
    lines, spans = [], []
    for l in c["act"].split("\n"):
        l = l.strip()
        while "[[" in l and "]]" in l:
            a = l.index("[[")
            b = l.index("]]", a) if "]]" in l[a:] else len(l)
            l = l[:a] + l[a + 2:b] + l[b + 2:]
            spans.append((len(lines), a, b - 2, ""))
        if l.replace("[[", "").replace("]]", ""):
            lines.append(l.replace("[[", "").replace("]]", ""))
    out, seen = [panel("here", "Akte parašyta", view(lines, (), spans))], {}
    for kk, label, since, text, part, point in c["laws"]:
        if text in seen:  # word for word the same: one panel, both dates
            seen[text][2].append(f"{label.lower()} (redakcija nuo {since})")
            continue
        seen[text] = [kk, label, [f"redakcija nuo {since}"]]
    for text, (kk, label, notes) in seen.items():
        _, _, _, _, part, point = next(x for x in c["laws"] if x[3] == text)
        ls = unfold(text)
        out.append(panel("there" if kk == "now" else "then", label, view(ls, part_lines(ls, part, point) if part or point else [0]), "; tas pats tekstas – ".join(notes)))
    return wrap(out)

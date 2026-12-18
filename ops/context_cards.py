"""Reader cards with whole articles (after the Code of Administrative Offences card, LOG 3.40).

ltlaw/cards.py (frozen) showed one line found by its first 60 letters, the first hit in the whole law. Here the citing article
is taken by its address, the quote must stand in it, and the whole article is shown; so is the whole article it points to,
and for moved text (S2) also the cited place and the citing provision as they stood when the reference was already there.
Places from one article share one card group, so the text is sent once.

  python -I ops/context_cards.py build <triage.jsonl> <out_dir> [<group>,<group>...]
"""
import collections
import glob
import hashlib
import json
import os
import re
import sys

os.environ["LTLAW_OFFLINE"] = "1"
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, ".")
from ltlaw import cards as K, history, store  # noqa: E402

SEED = "context-2026-12-16"
FULL, HOST, SHORT = 7000, 4500, 170  # an article up to FULL letters is shown whole; of a longer one, the cited part whole and the rest by its first SHORT letters
BATCH = 60000
SKIP = re.compile(r"^(Straipsnio|Straipsnių|Skyriaus|Skirsnio|Papildyta|Pakeistas|Pakeista|TAR pastaba|Nr\. [IVX]+-?\d|Dalies|Punkto|Įstatymo) ?(pakeitimai|dali|punkt|straipsn|numeracij|pavadinim|.*paskelbta|.*Žin\.)", re.I)
CLS = {"A1": "the cited place of the same law has been repealed", "A2": "the cited place does not exist in the same law", "C1": "the cited place of another law has been repealed",
       "C2": "the cited place does not exist in the other law", "B": "a law that is no longer in force is cited", "B2": "a law that is no longer in force is cited",
       "D": "the reference is older than the law that has this title today", "G1": "two units in force carry the same number", "G2": "a number is skipped",
       "S2": "the text that was cited has moved to another number, and something else stands at the cited number", "S4a": "a term is said to be defined in a law that does not define it",
       "S4b": "the term is defined at another place than the one cited", "S5": "an institution that no longer exists is named", "S6a": "the provision refers to itself",
       "S6b": "two provisions refer to each other in a circle", "S3a": "the text of the article changed but the notes name no amending act for it", "E1": "impossible date", "E2": "the same word twice",
       "K1": "the date or number of a cited act does not agree with the register", "K2": "the date of a cited EU act differs from other citations", "K3": "the number of a cited act differs",
       "K4": "the number of a cited EU act is written the wrong way", "T1": "a time limit had passed before the law was adopted", "T1i": "a time limit has passed", "E1x": "impossible date", "E2x": "the same word twice"}
RULES = """# Reader instructions

A tool looked for formal errors in Lithuanian laws. Below are articles of laws; under each, one or more places ("### id") where
the tool thinks something is wrong. You decide whether it is right. The tool is often wrong. Use only the text given here; no web, no other files.

How the text is given: the citing article comes first, whole (of a very long article, the part in question is whole and the other lines
are shortened, marked […]). The line in question is marked ">>>" and the reference [[like this]]. Then comes the article that is cited,
whole, as it stands today. For moved text you also get both places as they stood in the older edition. "Neteko galios" = repealed.
Paragraphs may be unnumbered: then "the third part" is the third paragraph. We have put a counter (¶1, ¶2 ...) in front of such paragraphs;
the counter is ours, not the law's, and can be off by one where a paragraph is split.

READ THE WHOLE ARTICLE BEFORE YOU ANSWER. In particular:
- Is the reference one item of a list that goes through parts 1, 2, 3, 4 ... in order? Then compare every item with the part it names: if the
  other items fit today's numbering, this one fits too.
- Does what stands at the cited place today make sense in the citing sentence? If yes, the reference may be right even if the numbering changed.
- Was the citing provision itself rewritten after the numbering changed? Then its author probably used the new numbers.
- Is the old or repealed law named on purpose (past periods, transition, "until", "adopted under", a title of an act)?

For every place answer:
fact   - yes / no / unclear: is what the tool says about the text true?
defect - yes / no / unclear: is it an error that should be corrected in the law?
quote  - the words of the law (at most 15, copied exactly, in Lithuanian) that decided it. No quote, no "yes".
why    - at most 25 words in English.
more   - what text you would still need to be sure, or "" if nothing.
Say "unclear" when the text does not settle it. A wrong "yes" and a wrong "no" are equally bad.

Output: one JSON object per line, one line per place, in order, nothing else in the file:
{"id": "0123456789ab", "fact": "yes", "defect": "no", "quote": "...", "why": "...", "more": ""}

---
"""


def squash(s):
    return K.squash(s)


def clean(block):
    return [l for i, l in enumerate(block) if i == 0 or not SKIP.match(l) or "eteko galios" in l]


ANY_HEAD = re.compile(r"^\S{1,12}\s*straipsnis\b", re.I)


def around(lines, quote):
    """The article a sentence stands in, when its heading cannot be read by number: the only line with the sentence, heading to heading."""
    q = squash(quote)
    hits = [i for i, l in enumerate(lines) if len(q) > 40 and q[:160] in squash(l)]
    if len(hits) != 1:
        return None
    a = next((j for j in range(hits[0], -1, -1) if ANY_HEAD.match(lines[j])), None)
    if a is None:
        return None
    return lines[a:next((j for j in range(hits[0] + 1, len(lines)) if ANY_HEAD.match(lines[j])), len(lines))]


def pick(lines, art, quote=""):
    """The article by its number; of several with one number (a code inside the law that approves it), the one that holds the quote."""
    bl = K.blocks(lines, art) if lines and art else []
    if not bl:
        b = around(lines, quote) if lines else None
        return (clean(b), True) if b else (None, False)
    q = squash(quote)
    for n in (160, 60, 35):
        good = [b for b in bl if q and q[:n] in squash(" ".join(b))]
        if good:
            return clean(max(good, key=len)), True
    return clean(max(bl, key=len)), False


def part_range(block, part):
    a = next((i for i, l in enumerate(block) if i and part and re.match(rf"^{re.escape(part)}\.\s?\S", l)), None)
    if a is None:
        if part and part.isdigit() and not any(re.match(r"^1\.\s?\S", l) for l in block[1:]):  # unnumbered paragraphs: the n-th
            free = [i for i, l in enumerate(block) if i and not re.match(r"^\d+(\^\d+)?[.)]", l)]
            if int(part) <= len(free):
                i = free[int(part) - 1]
                return i, next((j for j in free if j > i), len(block))
        return None
    return a, next((j for j in range(a + 1, len(block)) if K.PART_RE.match(block[j])), len(block))


def show(block, parts=(), marks=(), full=FULL):
    """Whole article; a long one with the named parts and marked lines whole and the rest shortened."""
    whole = sum(map(len, block)) <= full
    keep = set()
    for p in parts:
        r = part_range(block, p)
        if r:
            keep |= set(range(*r))
    if sum(len(block[i]) for i in keep) > HOST:
        keep = set(sorted(keep)[:1])
    keep |= {i for i, _ in marks}
    ref = collections.defaultdict(list)
    for i, r in marks:
        ref[i].append(r)
    out, n = [], 0
    bare = not any(re.match(r"^1\.\s?\S", l) for l in block[1:])
    for i, l in enumerate(block):
        s = l if whole or i in keep or i == 0 else K.cut(l, SHORT)
        if bare and i and not re.match(r"^\d+(\^\d+)?[.)]", l):
            n += 1
            s = f"¶{n} " + s
        for r in dict.fromkeys(ref.get(i, [])):
            if r and r in s:
                s = s.replace(r, "[[" + r + "]]", 1)
        out.append((">>> " if i in ref else "") + s)
    return "\n".join(out), whole


def line_of(block, quote, ref, part, point):
    q = squash(quote)
    r = part_range(block, part) or (0, len(block))
    inside = [i for i in range(*r) if len(squash(block[i])) > 3]
    for n in (160, 60, 35, 20):
        for rng in (inside, range(len(block))):
            for i in rng:
                if q[:n] and q[:n] in squash(block[i]):
                    return i
    for i in inside:
        if ref and ref in block[i]:
            return i
    if point:
        for i in inside:
            if re.match(rf"^{re.escape(point)}\)", block[i]):
                return i
    return r[0] if r[0] else None


def raw(doc):
    p = K.path_of("data", doc) or store.page("data", "acts", doc.replace(".", "_") + ".html")  # the latter: an amending act
    return K.lines_of(p) if store.has(p) else None


def edition(doc, eid):
    p = store.page("data", "editions", history.fname(doc), eid + ".html")
    return K.lines_of(p) if store.has(p) else None


def own_edition(doc, day):
    try:
        e = [x for x in history.editions(doc, "data") if x["from"] <= day]
    except FileNotFoundError:
        return None, None
    return (e[-1]["from"], edition(doc, e[-1]["id"])) if e else (None, None)


def addr(a):
    return "" if not a else f"{a.get('art')} str." + (f" {a['part']} d." if a.get("part") else "") + (f" {a['point']} p." if a.get("point") else "")


def target_text(doc, at, title, label):
    ls = raw(doc) if doc else None
    if not ls or not at or not at.get("art"):
        return None
    b, _ = pick(ls, at["art"])
    if b is None:
        return f"{label} ({title}): there is no heading „{at['art']} straipsnis“ in the law today.\n" + K.target_view(ls, at)
    return f"{label} ({title}), {at['art']} straipsnis today:\n{show(b, [at.get('part')])[0]}"


def place_lines(f):
    """The lines under "### id": the claim and the texts that belong to this place only."""
    ev = f.get("evidence") or {}
    claim = f.get("claim") or ((f"„{f.get('ref')}“ → " if f.get("ref") else "") + f"{(f.get('target_law') or '')[:110]} {f.get('target') or ''}".strip()) or ""
    if f.get("run") == "extra-01":
        claim += " | " + ", ".join(f"{k}: {str(f[k])[:160]}" for k in ("cited", "register", "number", "number_year", "key", "issuer", "dates", "limit", "adopted", "word", "date_text") if f.get(k))
    if f["class"] == "G1":
        claim = f"level: {f.get('level')}; number(s) printed twice: {f.get('duplicates') or f.get('num')}"
    out = [f"### {f['id']}", f"Tool says: {CLS.get(f['class'], f['class'])}.", f"Details: {claim}"]
    ref = f.get("ref") or ev.get("ref")
    if ref:
        out.append(f"Reference: „{ref}“" + (f" at {addr(f.get('at'))}" if f.get("at") else ""))
    rf = f.get("repealed_from") or ev.get("repealed_from")
    if f["class"] in ("B", "B2", "D") and rf:
        out.append(("Register: the cited law is not in force since " if f.get("status") != "predecessor" and f["class"] != "D" else "Register: the law that has this title today is in force since ") + str(rf) + ".")
    if f["class"] == "S5" and ev:
        out.append(f"Register: „{ev.get('institution')}“ adopted {ev.get('acts')} acts, the first {ev.get('first_act')}, the last {ev.get('last_act')}.")
    if f["class"] == "S4a" and ev.get("defined_elsewhere"):
        out.append(f"A possible definition in the cited law: {ev['defined_elsewhere']}")
    if f["class"] == "S3a":
        out += [f"Edition from {ev['edition_before']['from']}: {K.cut(ev['text_before'], 900)}", f"Edition from {ev['edition_after']['from']}: {K.cut(ev['text_after'], 900)}"]
    if f["class"] == "S6b":
        out.append(f"The other provision ({ev.get('other_at')}): {K.cut(ev.get('other_quote') or '', 900)}")
    return out


def group_key(f):
    ev = f.get("evidence") or {}
    t = f.get("tgt") or ev.get("target_at") or {}
    at = f.get("at") or (f.get("host") if isinstance(f.get("host"), dict) else {}) or {}
    return f["doc"], at.get("seg"), at.get("art") or str(f.get("num")), f.get("target_doc") or ev.get("target_doc"), t.get("art"), ev.get("then_edition")


def group_text(key, fs):
    doc, _, art, tdoc, tart, then = key
    ls, out, problems = raw(doc), [], []
    law = K.shown_title(fs[0]["law"], fs[0].get("at"))
    if not ls:
        return None, ["page of the law not stored"]
    if art == "preambulė":
        i = next((i for i, l in enumerate(ls) if squash(fs[0].get("quote"))[:50] in squash(l)), None)
        block, found = (ls[max(0, i - 3):i + 6], True) if i is not None else ([fs[0].get("quote") or ""], False)
    else:
        block, found = pick(ls, art, fs[0].get("quote") or "")
        if block is None:
            block = [fs[0].get("quote") or ""]
    marks = []
    for f in fs:
        at = f.get("at") or {}
        ref = f.get("ref") or (f.get("evidence") or {}).get("ref")
        i = line_of(block, f.get("quote") or "", ref, at.get("part"), at.get("point")) if f["class"] != "G1" else None
        if i is not None:
            marks.append((i, ref))
        elif f["class"] not in ("G1", "G2"):
            problems.append(f["id"] + ": the line was not found in its article")
    if not found and fs[0].get("quote"):
        problems.append(fs[0]["id"] + ": the quote was not found in its article")
    same = [((f.get("tgt") or (f.get("evidence") or {}).get("target_at") or {}), f) for f in fs]
    own_parts = {t.get("part") for t, f in same if t.get("art") == art and (tdoc or doc) == doc}
    txt, whole = show(block, ({(f.get("at") or {}).get("part") for f in fs} | own_parts) - {None}, marks)
    out.append(f"## {law[:160]}\nCiting article, {'whole' if whole else 'long: the part in question whole, the rest shortened'}:\n{txt}")
    f0, ev = fs[0], fs[0].get("evidence") or {}
    ta = f0.get("tgt") or ev.get("target_at")
    if ta and ta.get("art") and f0["class"] not in ("B", "B2", "D"):
        title = K.shown_title(f0.get("target_law") or ev.get("target_law") or law, ta)[:120]
        if tdoc == doc and ta["art"] == art and (ta.get("seg") == (f0.get("at") or {}).get("seg")):
            out.append("Cited place: in the same article, shown above.")
        else:
            t = target_text(tdoc or doc, ta, title, "Cited law")
            if t:
                out.append(t)
    if f0["class"] == "S2":
        el = edition(tdoc, then)
        for f in fs:
            e = f["evidence"]
            if el:
                b, _ = pick(el, e["target_at"]["art"])
                if b:
                    out.append(f"OLDER EDITION ({e['as_of']}) of the cited article:\n" + show(b, [e["target_at"].get("part")], full=3500)[0])
            if e["moved_at"]["art"] not in (art if tdoc == doc else None, ta["art"]):
                out.append(target_text(tdoc, e["moved_at"], "where the old text stands now", "Cited law"))
            day, ol = own_edition(doc, e["as_of"])
            if ol and f.get("at"):
                b, _ = pick(ol, f["at"]["art"], f.get("quote") or "")
                i = line_of(b, f.get("quote") or "", None, None, None) if b else None
                r = None
                if i:  # the part the same sentence stood in then, whatever its number was
                    a0 = next((j for j in range(i, 0, -1) if K.PART_RE.match(b[j])), i)
                    r = (a0, next((j for j in range(a0 + 1, len(b)) if K.PART_RE.match(b[j])), len(b)))
                if b and r:
                    out.append(f"OLDER EDITION ({day}) of the citing provision ({addr(f['at'])}):\n" + K.cut("\n".join(b[r[0]:r[1]] if r else b[1:]), 3500))
    return "\n\n".join(dict.fromkeys(x for x in out if x)), problems


def h(s):
    return hashlib.sha256(f"{SEED}|{s}".encode()).hexdigest()


def build(rows, out):
    os.makedirs(os.path.join(out, "batches"), exist_ok=True)
    groups = collections.defaultdict(list)
    for f in rows:
        groups[group_key(f)].append(f)
    made, problems = [], []
    for key in sorted(groups, key=str):  # one law at a time
        for k in range(0, len(groups[key]), 8):
            fs = groups[key][k:k + 8]
            text, pr = group_text(key, fs)
            problems += pr
            if text is None:
                continue
            made.append((h(fs[0]["id"]), text + "\n\n" + "\n\n".join("\n".join(place_lines(f)) for f in fs) + "\n", [f["id"] for f in fs]))
    made.sort()
    batches, cur, size = [], [], 0
    for m in made:
        if cur and size + len(m[1]) > BATCH:
            batches.append(cur)
            cur, size = [], 0
        cur.append(m)
        size += len(m[1])
    if cur:
        batches.append(cur)
    index = {}
    for old in glob.glob(os.path.join(out, "batches", "*.md")):
        os.remove(old)
    for n, b in enumerate(batches, 1):
        name = f"batch-{n:02d}"
        with open(os.path.join(out, "batches", name + ".md"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(RULES + "\n" + "\n---\n\n".join(m[1] for m in b))
        for m in b:
            for i in m[2]:
                index[i] = name
    json.dump(index, open(os.path.join(out, "index.json"), "w", encoding="utf-8"), indent=0)
    total = sum(len(m[1]) for m in made)
    print("places", len(index), "in", len(made), "groups,", len(batches), "batches,", total, "letters | problems", len(problems))
    for p in problems[:40]:
        print("  !", p)
    return index


if __name__ == "__main__":
    rows = [json.loads(x) for x in open(sys.argv[2], encoding="utf-8")]
    if len(sys.argv) > 4:
        rows = [r for r in rows if r["group"] in sys.argv[4].split(",")]
    build(rows, sys.argv[3])

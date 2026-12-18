"""Reports of the readers of whole laws (ops/law_parts.py): collected, looked up in the text, compared with what the tool already had, and
made into cards for a second, independent reading with the whole article and the whole cited articles. Nothing is dropped here.
Reports of the second search (ops/law_again.py) that repeat a known one (the same words and the same problem) are noted on the known report
("again"); every other one is a new report ("near": known reports about the same words or the same article, when there are any).
  python -I ops/law_reports.py <folder for batches>      -> out/v12/law-reports.json, out/v12/law-second/{index,PROMPT,haiku}"""
import collections
import glob
import hashlib
import json
import os
import re
import sys

os.environ["LTLAW_OFFLINE"] = "1"
sys.stdout.reconfigure(encoding="utf-8")
sys.path[:0] = [".", "ops"]
import context_cards as X  # noqa: E402
import law_parts as L  # noqa: E402

SRC, REST, AGAIN, OUT, SIZE, MOST, WHOLE, EXTRA = "out/v12/laws100", "out/v12/laws-rest", "out/v12/laws-again", "out/v12/law-second", 55000, 10, 16000, 14000
RULES = """# Reader instructions

Below are cards. Each repeats one report about a possible mistake in a Lithuanian law in force. The report was written by another reader, who may
be wrong: in the address, in what the cited place says, or in calling it a mistake. Under the report stand the whole article where the words are
(they are marked [[like this]]) and the articles of the same law that the report or the words point to. Read them before you answer.

fact - is what the report says about the texts true (the words stand there, and the other place says, or lacks, what the report claims)?
       yes | no | unclear
defect - is it a mistake that a legislator should correct (a broken or misdirected reference, a contradiction, a missing or wrong word, a wrong
       number, a term used in two ways, a duty nobody can carry out, an expired date that reads as still to come)? A small mistake (a letter, a
       case ending, a missing bracket) is still a mistake: answer "yes" and say "small" in "why". Answer "no" only when the text is right as it
       stands, and say why. If it depends on something the card does not show, answer "unclear" and name it in "more".
       yes | no | unclear
Notes: the official page sometimes prints a superscript number flat ("291" for 29^1): not a defect. Lines that only give numbers of amending laws
were left out. Correct Lithuanian such as "asmens asmens kodas" (a person's personal code) is not a doubled word. Cards about one article stand
together; an article already printed in an earlier card of this file is not printed again.

Output: one JSON object per line, in the order of the cards, nothing else in the file. "id" is the code after "### ".
{"id": "...", "fact": "yes", "defect": "yes", "quote": "the decisive words, copied exactly from the card", "why": "at most 30 words in English", "more": "what text you would still need, or empty", "other": "other mistakes noticed, or empty"}

---

"""
flat = lambda s: re.sub(r"[^\w^]+", "", re.sub(r"\[\[|\]\]", "", s or "").lower())


def find(quote, B):
    """Index of the article block that has the words (all pieces of a quote with an ellipsis), or None."""
    ps = [flat(p) for p in re.split(r"\.\.\.|…|\[…\]", quote or "") if len(flat(p)) > 2]
    if not ps:
        return None
    for need in (ps, ps[:1], [ps[0][:60]]):
        for i, (_, _, _, f) in enumerate(B):
            if all(p in f for p in need):
                return i
    return None


def window(text, quote):
    """The article with the words marked; a long one is cut around them."""
    words = re.findall(r"[\w^]+", re.split(r"\.\.\.|…", quote or "")[0])
    m = re.search(r"[^\w^]+".join(map(re.escape, words)), text, re.I) if words else None
    if not m:
        return text[:WHOLE] + (" […]" if len(text) > WHOLE else "")
    lo, hi = (0, len(text)) if len(text) <= WHOLE else (max(0, m.start() - WHOLE // 2), min(len(text), m.end() + WHOLE // 2))
    head = text[:300] + "\n[…]\n" if lo > 300 else text[:lo]
    return head + text[lo:m.start()] + "[[" + m.group(0) + "]]" + text[m.end():hi] + (" […]" if hi < len(text) else "")


words = lambda s: {w[:6] for w in re.findall(r"\w{4,}", (s or "").lower())}
like = lambda a, b: len(a & b) / max(1, min(len(a), len(b)))
places = lambda r: {m for s in (r.get("art"),) for m in re.findall(L.NUM, s or "")[:1]}


def touch(a, b):
    """Do two reports stand on the same words? 2 - the quotes are one (or one holds the other), 1 - they overlap, 0 - no."""
    best = 0
    for x in (a.get("quote"), a.get("against")):
        for y in (b.get("quote"), b.get("against")):
            f, g = flat(x), flat(y)
            if min(len(f), len(g)) < 8:
                best = max(best, 2 * (f == g and len(f) > 3))
            elif f in g or g in f:
                best = 2
            elif like(words(x), words(y)) >= 0.7 and min(len(words(x)), len(words(y))) >= 3:
                best = max(best, 1)
    return best


def repeats(g, at, mine):
    """(the known report that says the same, known reports that are only near)"""
    same, near = None, []
    for k in mine:
        t = touch(g, k)
        place = (at is not None and at == k.get("at")) or bool(places(g) & places(k))
        if t and place and (k["kind"] == g.get("kind") or like(words(g.get("why")), words(k["why"])) >= 0.34):
            same = same or k
        elif t or (place and k["kind"] == g.get("kind")):
            near.append(k["id"])
    return same, near


def main(where):
    I = json.load(open(SRC + "/index.json", encoding="utf-8"))
    old = json.load(open("out/v11/whole-laws/index.json", encoding="utf-8"))
    files = [(p, I[os.path.basename(p)[:-6]]) for p in sorted(glob.glob(SRC + "/haiku/*.jsonl"))]
    files += [(p, dict(old[os.path.basename(p)[:-6]], part=1, parts=1)) for p in sorted(glob.glob("out/v11/whole-laws/haiku/*.jsonl"))]
    rest = json.load(open(REST + "/index.json", encoding="utf-8")) if os.path.exists(REST + "/index.json") else {}
    files += [(p, rest[os.path.basename(p)[:-6]]) for p in sorted(glob.glob(REST + "/haiku/*.jsonl"))]  # several laws in a file: {"L1": {...}, ...}
    again = json.load(open(AGAIN + "/index.json", encoding="utf-8")) if os.path.exists(AGAIN + "/index.json") else {}
    files += [(p, again[os.path.basename(p)[:-6]]) for p in sorted(glob.glob(AGAIN + "/haiku/*.jsonl"))]
    mine = collections.defaultdict(list)  # law -> reports so far
    known = collections.defaultdict(list)
    for x in open("out/v11/triage-laws.jsonl", encoding="utf-8"):
        t = json.loads(x)
        known[t["doc"]].append((t["id"], t.get("class"), flat(t.get("quote") or t.get("text") or ""), flat(t.get("ref") or "")))
    blocks, R, n = {}, {}, collections.Counter()
    for p, entry in files:
        for x in open(p, encoding="utf-8"):
            try:
                g = json.loads(x)
            except json.JSONDecodeError:
                n["unreadable line"] += bool(x.strip())
                continue
            v = entry if "doc" in entry else entry.get(g.get("law")) or (next(iter(entry.values())) if len(entry) == 1 else None)
            if v is None:
                n["law code not known"] += 1
                print("law code not known:", os.path.basename(p), str(g)[:200])
                continue
            d = v["doc"]
            if d not in blocks:
                blocks[d] = [(a, t, "\n".join(ls), flat("\n".join(ls))) for a, t, ls in L.blocks(L.clean(X.raw(d)))]
            if g.get("kind") == "none" or not (g.get("quote") or g.get("why")):
                n["parts with nothing found"] += g.get("kind") == "none"
                continue
            i = hashlib.sha256(f"{d}|{flat(g.get('quote'))}|{g.get('art')}".encode()).hexdigest()[:12]
            second, near = "laws-again" in p.replace("\\", "/"), []
            n["reports of the second search" if second else "reports"] += 1
            at = find(g.get("quote"), blocks[d])
            if second:
                old = [k for k in mine[d] if not k["src"].startswith("again-")]
                same, near = (R[i], []) if i in R and R[i] in old else repeats(g, at, old)
                if same:
                    same.setdefault("again", []).append({k: g.get(k) for k in ("art", "kind", "quote", "why", "sure")} | {"src": os.path.basename(p)[:-6]})
                    n["second search: repeats a known report"] += 1
                    continue
            if i in R:
                n["same words reported twice"] += 1
                continue
            q = flat(g.get("quote"))
            same = [k[0] for k in known[d] if len(q) > 12 and k[2] and (q in k[2] or (k[3] and len(k[3]) > 8 and k[3] in q))]
            R[i] = dict(g, id=i, doc=d, law=v["law"].split(",")[6] if v["law"].count(",") > 5 else v["law"], src=("again-" if second else "rest-" if entry is not v else "") + os.path.basename(p)[:-6], at=at, in_tool=same, **({"near": near} if near else {}))
            mine[d].append(R[i])
            n["second search: new report"] += second
            n["words not found in the law"] += at is None
            n["tool had flagged the same words"] += bool(same)
    if where == "dry":
        print(dict(n), "| distinct", len(R), "| known ones found again", sum("again" in r for r in R.values()))
        return R
    json.dump(R, open("out/v12/law-reports.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print(dict(n), "| distinct", len(R), "| laws", len({r['doc'] for r in R.values()}))
    print("by kind", dict(collections.Counter(r["kind"] for r in R.values())), "| sure", dict(collections.Counter(r["sure"] for r in R.values())))

    os.makedirs(where, exist_ok=True)
    os.makedirs(OUT + "/haiku", exist_ok=True)
    st, index, total = dict(n=0, out=[], size=0, shown={}), {}, 0

    def flush():
        if st["out"]:
            open(os.path.join(where, f"batch-{st['n']:02d}.md"), "w", encoding="utf-8", newline="\n").write(RULES + "\n\n".join(st["out"]) + "\n")

    def render(r, shown):
        B, new = blocks[r["doc"]], {}
        o = [f"### {r['id']}", f"**Law:** {r['law']}", f"**Report:** place: {r['art']}; kind: {r['kind']}. {r['why']}", f"**Words:** „{r['quote']}“"]
        if r.get("against"):
            o.append(f"**Other place, as quoted by the report:** „{r['against']}“")
        o.append("")
        byn = {b[0]: k for k, b in enumerate(B) if b[0]}
        main_ = r["at"] if r["at"] is not None else byn.get((re.findall(L.NUM, r["art"] or "") or [""])[0])
        want = [main_] if main_ is not None else []
        ag = find(r.get("against"), B)
        others = ([ag] if ag is not None else []) + [byn[x] for s in (r["art"], r["quote"], r["against"], r["why"]) for m in re.finditer(rf"({L.NUM})\s*(?:straipsn|str\b)|(?:[Aa]rt(?:icles?|s)?\.?)\s*({L.NUM})", s or "")
                                                     for x in m.groups() if x in byn]
        room = EXTRA
        for k in dict.fromkeys(want + others):
            a, t, text, _ = B[k]
            first = k == main_
            if not first and (k in shown or k in new):
                o.append(f"({t or 'Preambulė'} – see card {shown.get(k) or new.get(k)})\n")
                continue
            if not first and len(text) > room:
                w = window(text, r.get("against") if k == ag else "")
                text = w if len(w) <= room else w[:room] + " […]"
                if room < 1500:
                    o.append(f"({t} – not shown, too long)\n")
                    continue
            elif first and k in shown and len(text) > 2500:
                o.append(f"**Article with the words:** {t or 'the opening of the law'} – printed in card {shown[k]}; the words stand there.\n")
                continue
            elif first:
                text = window(text, r["quote"])
            if not first:
                room -= len(text)
            o += ["**Article with the words:**" if first and r["at"] is not None else "**Article named in the report (the words were not found in the law):**" if first else "**Article pointed to:**", text, ""]
            if len(B[k][2]) <= (WHOLE if first else EXTRA):
                new[k] = r["id"]
        if main_ is None:
            o.append("(The words were not found in the law, and the report names no article that exists.)\n")
        return "\n".join(o), new

    if os.path.exists(OUT + "/index.json"):  # cards already given to readers keep their files; later reports get new ones
        index = json.load(open(OUT + "/index.json", encoding="utf-8"))
        st["n"] = max(int(v[6:]) for v in index.values())
        print("already in files:", len(index), "up to file", st["n"])
    fresh = {i: r for i, r in R.items() if i not in index}
    order = sorted(fresh.values(), key=lambda r: (r["doc"], r["at"] if r["at"] is not None else 10**6, r["id"]))
    last = None
    for r in order:
        text, new = render(r, st["shown"])
        if not st["out"] or len(st["out"]) >= MOST or st["size"] + len(text) > SIZE or (last != r["doc"] and st["size"] > SIZE * 0.6):
            flush()
            st.update(n=st["n"] + 1, out=[], size=0, shown={})
            text, new = render(r, {})
        elif last != r["doc"]:
            st["shown"] = {}
            text, new = render(r, {})
        st["out"].append(text); st["size"] += len(text); st["shown"].update({k: v for k, v in new.items() if k not in st["shown"]}); total += len(text)
        index[r["id"]] = f"batch-{st['n']:02d}"
        last = r["doc"]
    flush()
    json.dump(index, open(OUT + "/index.json", "w", encoding="utf-8"), indent=0)
    p = open("out/v12/candidates/PROMPT.md", encoding="utf-8").read().replace("readers/candidates/", "readers/law-second/").replace("v12/candidates/", "v12/law-second/")
    open(OUT + "/PROMPT.md", "w", encoding="utf-8", newline="\n").write(p)
    print("cards", len(fresh), "batches", st["n"], "letters", total)


if __name__ == "__main__":
    main(sys.argv[1])

"""Reader cards for sub-statutory acts with context: the opening of the act, the whole surrounding section, the whole cited article on
the day of adoption / last edition that had the provision / today. Not frozen: it only shows texts; which places are read is decided by
the frozen sample (ops/vertical_sample.py).
  python -I ops/act_context.py <run with sample_cards.json> <register copy> <out dir> [<findings.jsonl>]"""
import collections
import gzip
import hashlib
import json
import os
import re
import sqlite3
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.path[:0] = [".", "ops"]
import flatlaw as F  # noqa: E402
import radiniai_vertical as RV  # noqa: E402
import vertical_sample as VS  # noqa: E402

AROUND, OPENING, WHOLE, ARTICLE, BATCH = 3500, 1200, 8000, 30000, 60000
RULES = open("ops/readers2.py", encoding="utf-8").read().split('RULES = """', 1)[1].split("Output: one JSON object", 1)[0]
for a, b in (("- the sentence from the act; the reference is marked [[like this]].",
              "- the text of the act around the reference (the whole act when it is short); the reference is marked [[like this]]. \"Akto pradžia\" - its opening."),
             ("- Law text at that address:", "- The WHOLE cited article of the law, where it exists, in the editions that matter:"),
             ("Below are cards, each about", "Below are cards with the surrounding text, each about"),
             ("fact - is the tool's claim", "Read the surrounding text before you answer: what \"this part\", \"this law\" or a short name refers to is often said earlier.\n\nfact - is the tool's claim")):
    assert RULES.count(a) == 1, a
    RULES = RULES.replace(a, b)
RULES += """The exact date on which a provision disappeared need not be proven by the card: if the provision is absent from the edition shown for today
(for K-V2 cards: for the day of adoption), the claim is true. An article may be marked "Neteko galios" (repealed): then it is not there.
When the claim is that the provision was already missing on the day of adoption, or that a part is named where the article has only points,
the mistake was there when the act was signed: answer defect "yes" even if the act is a one-off decision already carried out, and say "one-off" in "why".
Never answer "no" because the mistake is small or its meaning can be guessed; say so in "why".
In "other" report any OTHER broken reference, wrong number, contradiction or drafting mistake you notice in the text shown (place and copied words).

Output: one JSON object per line, in the order of the cards, nothing else in the file. "id" is the code after "### ".
{"id": "...", "fact": "yes", "defect": "no", "quote": "the decisive words, copied exactly from the card", "why": "at most 30 words in English", "more": "what text you would still need, or empty", "other": "other mistakes noticed, or empty"}

---

"""


def act_text(db, copy, doc):
    r = db.execute("select shard, line from suv where dokumento_id=? and galioja_iki is null and text_len > 50 order by galioja_nuo desc", (doc,)).fetchone()
    table = "Suvestine"
    if not r:
        r, table = db.execute("select shard, line from dok where dokumento_id=?", (doc,)).fetchone(), "Dokumentas"
    with gzip.open(os.path.join(copy, table, r[0]), "rt", encoding="utf-8") as g:
        for i, ln in enumerate(g):
            if i == r[1]:
                return json.loads(ln).get("tekstas_lt") or ""
    return ""


def around(text, quote, ref):
    """Text of the act around the reference. The quote has its white space squeezed, so it is found by its words."""
    k = quote.find(ref) if ref else -1
    for lo, hi in ((max(0, k - 160), k + len(ref) + 40), (max(0, k - 40), k + len(ref)), (0, 80)):
        words = quote[lo:hi].split()
        if k < 0 and lo:
            continue
        words = words[1:] if lo and len(words) > 3 else words
        m = re.search(r"\s*".join(re.escape(w) for w in words), text)
        if m:
            break
    else:
        return None
    a, b = m.span()
    r = re.search(r"\s*".join(re.escape(w) for w in ref.split()), text[a:b + 60]) if ref else None
    if r:
        all_r = list(re.finditer(r"\s*".join(re.escape(w) for w in ref.split()), text[a:b + 60]))
        a, b = a + all_r[-1].start(), a + all_r[-1].end()
    lo, hi = (0, len(text)) if len(text) <= WHOLE else (max(0, a - AROUND), min(len(text), b + AROUND))
    body = text[lo:a] + "[[" + text[a:b] + "]]" + text[b:hi]
    tidy = lambda s: re.sub(r"[ \t\xa0]+", " ", re.sub(r"\s*\n\s*", "\n", s)).strip()
    return ("" if not lo else "Akto pradžia: " + tidy(text[:OPENING]) + " …\n\n…") + tidy(body) + ("" if hi == len(text) else " …")


def article(e, art, part):
    arts = [a for a in F.articles(e["text"]) if a[0] == F.flat(art)]
    if not arts:
        nums = list(dict.fromkeys(a[0] for a in F.articles(e["text"])))
        return f"{art} straipsnio šioje redakcijoje nėra. Visi šios redakcijos straipsnių numeriai: " + ", ".join(nums)
    num, title, a, b = arts[-1]
    t = re.sub(r"\s+", " ", e["text"][a:b]).strip()
    if len(t) > ARTICLE:
        m = next((m for m in F.PART.finditer(e["text"][a:b]) if F.flat(m.group(1)) == F.flat(part or "")), None)
        k = len(re.sub(r"\s+", " ", e["text"][a:a + m.start()])) if m else 0
        lo = max(0, k - 800)
        t = (t[:300] + " […] " if lo > 300 else t[:lo]) + t[lo:lo + ARTICLE] + " […]"
    return f"{art} straipsnis. {re.sub(chr(92) + 's+', ' ', title or '')}\n{t}"


def stems(t):
    return {w[:6] for w in re.findall(r"\w{4,}", t.lower()) if w[:6] not in ("lietuv", "respub", "įstaty", "patvir", "įsigal", "taikym", "kodeks")}


def in_force_now(title, cache=[]):
    """Laws in force whose title shares words with a repealed law: without this a reader cannot tell an outdated name from a valid reference."""
    if not cache:
        cache.extend((p, stems(p)) for p, in VS.REG["db"].execute(
            "select pavadinimas from dok where galioj_busena='galioja' and rusis in ('Įstatymas','Kodeksas','Konstitucinis įstatymas','Statutas')")
            if p and not re.search(r"pakeitim|papildym|pripažinimo netek", p, re.I))
    a = stems(title)
    best = sorted(((len(a & b) / len(a | b), p) for p, b in cache if a & b), reverse=True)[:3]
    best = [p for k, p in best if k >= 0.3]
    return "; ".join(f"„{p}“" for p in best) if best else "nerasta"


def main(run, copy, out, src=None, only=None):
    F.pin_today(copy)
    db = sqlite3.connect("file:" + os.path.join(copy, "index.sqlite").replace("\\", "/") + "?mode=ro", uri=True)
    VS.REG["db"] = db
    S = {c["id"]: c for c in json.load(open(os.path.join(run, "sample_cards.json"), encoding="utf-8"))["cards"]}
    if only:  # a list of ids: read again only these
        S = {i: S[i] for i in json.load(open(only, encoding="utf-8"))}
    full = {}
    for x in open(src or os.path.join(run, "findings.jsonl"), encoding="utf-8"):
        f = json.loads(x)
        if f["id"] in S:
            full[f["id"]] = f
    laws, cards, bad = F.Laws(copy, keep=4), {}, collections.Counter()
    bad["not in findings"] = len(S) - len(full)
    for i, f in sorted(full.items(), key=lambda kv: kv[1].get("target_doc") or ""):
        c = S[i]
        head = VS.markdown([c]).split("\n\n", 2)[2].split("**Akte parašyta:**")[0].split("\n", 2)[2].strip()
        txt = around(act_text(db, copy, f["doc"]), f.get("quote") or "", f.get("ref") or "")
        if not txt:
            bad["reference not found in the act's text"] += 1
            txt = c["sentence"]
        o = [f"### {i}", head.split("`fact`")[0].strip(), "", "**Akte parašyta:**", txt, ""]
        t = f.get("tgt") or {}
        shown = {}
        for key, label in VS.LABEL:
            ev = (c["ev"] or {}).get(key)
            if not (isinstance(ev, dict) and ev.get("since")):
                continue
            art = t.get("art") or VS.address(f.get("ref"))[0]
            e = next((e for e in laws.editions(f["target_doc"]) if e["from"] == ev["since"] and e["kind"] == ev.get("kind")), None)
            body = article(e, art, t.get("part")) if e and art else ev["text"]
            if e and art and "nėra" in ev["text"]:
                body += f"\n(Įrankio išvada apie šį tekstą: {ev['text'][:200]})"
            same = shown.get(body)
            shown.setdefault(body, label)
            o += [f"**{label}** (redakcija nuo {ev['since']}):", f"tas pats tekstas kaip „{same}“" if same else body, ""]
        if f["status"] == "law_not_in_force" and not (c["ev"] or {}).get("register"):  # cards of the first sample had no register record
            c["ev"] = dict(c["ev"] or {}, register=VS.register(f["target_doc"]))
        if (c["ev"] or {}).get("register"):
            o += ["**Registro įrašas apie cituojamą įstatymą:** " + c["ev"]["register"], ""]
            o += ["**Panašaus pavadinimo įstatymai, galiojantys 2026-12-15 (pagal registrą; panašus pavadinimas dar nereiškia, kad tai perėmėjas):** " + in_force_now(f.get("target_law") or ""), ""]
        if (c["ev"] or {}).get("error"):
            bad["law text error"] += 1
        cards[i] = "\n".join(o)
    order = sorted(cards, key=lambda i: hashlib.sha256(("act-context|" + i).encode()).hexdigest())
    batches, size = [[]], 0
    for i in order:
        if batches[-1] and size + len(cards[i]) > BATCH:
            batches.append([]); size = 0
        batches[-1].append(i); size += len(cards[i])
    os.makedirs(os.path.join(out, "batches"), exist_ok=True)
    for r in ("haiku", "sonnet"):
        os.makedirs(os.path.join(out, r), exist_ok=True)
    index = {}
    for n, b in enumerate(batches, 1):
        name = f"batch-{n:02d}"
        open(os.path.join(out, "batches", name + ".md"), "w", encoding="utf-8", newline="\n").write(RULES + "\n\n".join(cards[i] for i in b) + "\n")
        index.update({i: name for i in b})
    json.dump(index, open(os.path.join(out, "index.json"), "w", encoding="utf-8"), indent=0)
    p = open("out/v11/readers-context/PROMPT.md", encoding="utf-8").read()
    p = re.sub(r"(?m)^Folder: .*$", "Folder: " + os.path.abspath(out).replace("\\", "/"), p)
    open(os.path.join(out, "PROMPT.md"), "w", encoding="utf-8", newline="\n").write(p)
    print("cards", len(cards), "in", len(batches), "batches,", sum(map(len, cards.values())), "letters; problems", dict(bad))


if __name__ == "__main__":
    main(*sys.argv[1:6])

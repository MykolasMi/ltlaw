"""Smoke-test detector (NOT the real pipeline): parse articles of consolidated law texts,
find internal and by-title external references, flag ones whose target article is gone or repealed.
usage: detect.py <datadir> <texts.jsonl> [n_examples]
"""
import sys, os, re, json, csv, random, collections
sys.stdout.reconfigure(encoding="utf-8")
csv.field_size_limit(10**9)
D, TEXTS = sys.argv[1], sys.argv[2]
NEX = int(sys.argv[3]) if len(sys.argv) > 3 else 25
C = collections.Counter

ART_HDR = re.compile(r"^[ \t ]*(\d+)(?:\((\d+)\))?[ \t ]+straipsnis\.?[ \t ]*(.*)$", re.M)
EDITORIAL = re.compile(r"^(?:Straipsnio|Skirsnio|Skyriaus|Papildyta|Pakeistas|Pakeista|Priedo|Nr\. |TAR pastaba|Punkto|Dalies|KEISTA|Įstatymas paskelbtas|Nauja redakcija|Suvestinė redakcija|Kodekso|Statuto)", re.I)
GONE = re.compile(r"^\W*neteko galios", re.I)


def parse(text):
    """-> list of blocks; each block is a run of articles with increasing numbers (an act or an appended code)."""
    hs = list(ART_HDR.finditer(text))
    arts = []
    for i, m in enumerate(hs):
        num = (int(m.group(1)), int(m.group(2) or 0))
        body = text[m.end(): hs[i + 1].start() if i + 1 < len(hs) else len(text)]
        title = m.group(3).strip()
        repealed = bool(GONE.match(title)) or (title == "" and bool(GONE.match(body.strip())))
        arts.append({"num": num, "title": title, "start": m.start(), "body": body, "repealed": repealed})
    blocks, cur = [], []
    for a in arts:
        if cur and a["num"] <= cur[-1]["num"] and a["num"][0] <= 2:  # numbering restarts -> new block
            blocks.append(cur)
            cur = []
        cur.append(a)
    if cur:
        blocks.append(cur)
    return blocks


def body_lines(body):
    """drop editorial lines (amendment notes)"""
    out = []
    for ln in body.split("\n"):
        s = ln.strip()
        if not s or EDITORIAL.match(s):
            continue
        out.append(s)
    return "\n".join(out)


NUM = r"\d+(?:\(\d+\))?"
LIST = rf"{NUM}(?:\s*(?:,|ir|arba|–|-)\s*{NUM})*"
STR = r"straipsn(?:is|io|yje|iu|į|iui|iai|iuose|ių|iais|iams|ius)"
INTERNAL = re.compile(rf"\b[Šš](?:io|iame|iuo|į)\s+(įstatym|kodeks|statut)\w*\s+({LIST})\s+{STR}")
# external by title: "<Capitalised genitive words> įstatymo|kodekso N straipsn.."
EXTERNAL = re.compile(rf"((?:Lietuvos Respublikos\s+)?[A-ZĄČĘĖĮŠŲŪŽ][\w\-–, ]{{2,140}}?\s(?:įstatym|kodeks)(?:o|e|u|ą))\s+({LIST})\s+{STR}")


def nums(s):
    out = []
    parts = re.split(r"\s*(,|ir|arba|–|-)\s*", s)
    toks = parts[::2]
    seps = parts[1::2]
    for i, t in enumerate(toks):
        m = re.match(r"(\d+)(?:\((\d+)\))?", t)
        if not m:
            continue
        n = (int(m.group(1)), int(m.group(2) or 0))
        if i > 0 and seps[i - 1] in ("–", "-") and out:
            lo = out[-1]
            if lo[1] == 0 and n[1] == 0 and 0 < n[0] - lo[0] < 400:
                out.extend((k, 0) for k in range(lo[0] + 1, n[0]))
        out.append(n)
    return out


def norm_title(t):
    t = re.sub(r"\s+", " ", t.strip().lower())
    t = re.sub(r"^lietuvos respublikos ", "", t)
    t = re.sub(r"(įstatym|kodeks)(as|o|e|u|ą)$", r"\1", t)
    return t


docs = [json.loads(l) for l in open(TEXTS, encoding="utf-8")]
print("texts:", len(docs), dict(C(d["source"] for d in docs)))

# ---- parse everything
parsed = {}
stats = C()
for d in docs:
    blocks = parse(d["text"])
    parsed[d["dokumento_id"]] = blocks
    stats["docs"] += 1
    stats["docs_with_articles"] += bool(blocks)
    stats["docs_multi_block"] += len(blocks) > 1
    for b in blocks:
        stats["articles"] += len(b)
        stats["articles_repealed"] += sum(a["repealed"] for a in b)
print("parse:", dict(stats))
nr = sum(1 for d in docs if re.search(r"^Nauja redakcija nuo", d["text"][:3000], re.M))
print("laws whose header says 'Nauja redakcija' (fully re-enacted, renumbered):", nr)

# ---- title index over the fetched in-force laws (main block = the block with most articles)
title_idx = collections.defaultdict(list)
for d in docs:
    title_idx[norm_title(d["pavadinimas"])].append(d["dokumento_id"])
    m = re.match(r"(?i)lietuvos respublikos (.+? kodeks)o patvirtinimo", d["pavadinimas"])
    if m:  # code approved by a law: the code is appended to it
        title_idx[m.group(1).lower()].append(d["dokumento_id"])
print("distinct titles:", len(title_idx), " ambiguous titles:", sum(1 for v in title_idx.values() if len(v) > 1))


def lookup(blocks, n, prefer_code=False):
    """-> 'ok' | 'repealed' | 'missing'"""
    if not blocks:
        return "noparse"
    b = max(blocks, key=len) if (prefer_code or len(blocks) == 1) else blocks[0]
    for a in b:
        if a["num"] == n:
            return "repealed" if a["repealed"] else "ok"
    return "missing"


hits = []
tot = C()
for d in docs:
    blocks = parsed[d["dokumento_id"]]
    for bi, b in enumerate(blocks):
        is_code_block = len(blocks) > 1 and b is max(blocks, key=len)
        for a in b:
            if a["repealed"]:
                continue
            txt = body_lines(a["body"])
            for m in INTERNAL.finditer(txt):
                # 'šio įstatymo' inside the approval-law block points to that block; 'šio kodekso' to the code block
                kind = m.group(1).lower()
                target_block = b
                for n in nums(m.group(2)):
                    tot["internal_refs"] += 1
                    st = "missing"
                    for x in target_block:
                        if x["num"] == n:
                            st = "repealed" if x["repealed"] else "ok"
                    tot["internal_" + st] += 1
                    if st != "ok":
                        hits.append(("internal_" + st, d, a, n, txt[max(0, m.start() - 200): m.end() + 120], None))
            for m in EXTERNAL.finditer(txt):
                raw = m.group(1)
                if re.search(r"(?i)\b(šio|šiame|šiuo|šį)\s+(įstatym|kodeks)\w*$", raw):
                    continue
                key = norm_title(raw)
                # try progressively shorter suffixes of the captured title (regex may over-capture to the left)
                words = key.split(" ")
                cand = None
                for k in range(len(words)):
                    sub = " ".join(words[k:])
                    if sub in title_idx:
                        cand = sub
                        break
                for n in nums(m.group(2)):
                    tot["external_refs"] += 1
                    if not cand:
                        tot["external_unresolved"] += 1
                        continue
                    ids = title_idx[cand]
                    if len(ids) > 1:
                        tot["external_ambiguous"] += 1
                        continue
                    if ids[0] == d["dokumento_id"]:
                        tot["external_self"] += 1
                        continue
                    st = lookup(parsed[ids[0]], n, prefer_code="kodeks" in cand)
                    tot["external_" + st] += 1
                    if st in ("repealed", "missing"):
                        hits.append(("external_" + st, d, a, n, txt[max(0, m.start() - 200): m.end() + 120], cand))

print("\nreference totals:", json.dumps(dict(tot), ensure_ascii=False, indent=1))
kinds = C(h[0] for h in hits)
print("raw candidate hits by kind:", dict(kinds))
print("distinct citing laws with >=1 hit:", len({h[1]["dokumento_id"] for h in hits}))

json.dump([{"kind": h[0], "doc": h[1]["dokumento_id"], "law": h[1]["pavadinimas"], "version": h[1]["suvestines_id"], "source": h[1]["source"],
            "citing_art": h[2]["num"], "target_art": h[3], "target_law": h[5], "ctx": h[4]} for h in hits],
          open(os.path.join(D, "hits_smoke.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

random.seed(11)
for kind in sorted(kinds):
    ex = [h for h in hits if h[0] == kind]
    random.shuffle(ex)
    print(f"\n================ {kind}: {len(ex)} — {min(NEX, len(ex))} random examples")
    for h in ex[:NEX]:
        _, d, a, n, ctx, cand = h
        tn = f"{n[0]}" + (f"({n[1]})" if n[1] else "")
        print(f"\n- [{d['source']}] {d['pavadinimas'][:90]} | art. {a['num'][0]} -> {'[' + cand + '] ' if cand else ''}art. {tn}")
        print("   ", re.sub(r"\s+", " ", ctx))

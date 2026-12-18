"""All laws that were not yet read start to finish, for readers without any hint from the tool. Same cutting as ops/law_parts.py; short laws
stand together in one file, each whole, with a code (L1, L2 ...) that the reader repeats in every answer.
  python -I ops/law_rest.py <folder for batches>      -> out/v12/laws-rest/{index.json,PROMPT.md,haiku/}"""
import collections
import csv
import json
import os
import re
import sys

os.environ["LTLAW_OFFLINE"] = "1"
sys.path[:0] = [".", "ops"]
import context_cards as X  # noqa: E402
import law_parts as L  # noqa: E402

ROOT = "out/v12/laws-rest"


def sub1(s, a, b):
    assert s.count(a) == 1, a
    return s.replace(a, b)


RULES = sub1(L.RULES, "Below is the text of one Lithuanian law in force, or one part of a long law", "Below are the texts of one or more Lithuanian laws in force, or one part of a long law. Each law starts with\na line \"# L1 | title\"; the laws have nothing to do with each other, and \"this law\" always means the law it stands in. The text is given")
RULES = sub1(RULES, "That is not a defect. Never leave out", "That is not a defect. A caret with nothing after it (\"36^\") is left over from converting the page and is not a defect either.\n"
             "Read every law with the same care, the last one like the first. Never leave out")
RULES = sub1(RULES, '{"art": "12 str. 3 d. 2 p.", "kind"', '{"law": "L1", "art": "12 str. 3 d. 2 p.", "kind"')
RULES = sub1(RULES, 'If you find nothing, write one line: {"art": "", "kind": "none"', 'For every law in which you find nothing, write one line: {"law": "L1", "art": "", "kind": "none"')


def parts_of(title, ls):
    """[(text for the reader without rules, first article, last article, letters)] for one law."""
    B = L.blocks(ls)
    parts, now = [[]], 0
    for b in (p for b in B for p in L.pieces(b)):
        if parts[-1] and now + L.size(b) > L.PART:
            parts.append([]); now = 0
        parts[-1].append(b); now += L.size(b)
    if len(parts) > 1 and sum(map(L.size, parts[-1])) < L.PART * 0.15:
        tail = parts.pop(); parts[-1] += tail
    byn, key, out = {b[0]: b for b in B if b[0]}, [b[0] for b in B], []
    toc = "\n".join(b[1] for b in B if b[0])
    if len(toc) > L.TOC:
        toc = "Straipsnių numeriai: " + ", ".join(b[0] for b in B if b[0])
    for j, p in enumerate(parts, 1):
        body, here, o = "\n".join(l for b in p for l in b[2]), [b[0] for b in p if b[0]], []
        if len(parts) > 1:
            cited = collections.Counter(x for m in L.CITED.finditer(body) for x in re.findall(L.NUM, m.group(1)) if x in byn and x not in here)
            shown, named, room = [], [], L.ELSEWHERE
            for x in sorted(cited, key=lambda x: L.size(byn[x])):
                if L.size(byn[x]) <= room:
                    shown.append(x); room -= L.size(byn[x])
                else:
                    named.append(x)
            shown.sort(key=key.index)
            o += [f"Dalis {j} iš {len(parts)}: straipsniai {here[0] if here else '–'}–{here[-1] if here else '–'}.", "## Visi įstatymo straipsniai\n" + toc]
            if shown:
                o.append("## Cituojami straipsniai iš kitų dalių (pagalbinis tekstas, jame klaidų ieškoti nereikia)\n" + "\n".join("\n".join(byn[x][2]) for x in shown))
            if named:
                o.append("Cituojami, bet čia neparodyti (per ilgi): " + "; ".join(byn[x][1][:80] for x in sorted(named, key=key.index)[:40]))
            o.append("## TEKSTAS, KURĮ REIKIA PERSKAITYTI")
        out.append(("\n\n".join(o + [body]), here[0] if here else "", here[-1] if here else "", len(body), j, len(parts)))
    return out


def main(where):
    T = {r["doc_id"]: r["title"] for r in csv.DictReader(open("data/corpus.csv", encoding="utf-8"))}
    read = {v["doc"] for f in ("out/v11/whole-laws/index.json", "out/v12/laws100/index.json") for v in json.load(open(f, encoding="utf-8")).values()}
    big, small, missing = [], [], []
    for d in sorted((d for d in T if d not in read), key=lambda d: (T[d].lower(), d)):
        ls = L.clean(X.raw(d) or [])
        if not ls:
            missing.append(d); continue
        ps = [dict(doc=d, law=T[d], text=t, first=a, last=z, letters=n, part=j, parts=k) for t, a, z, n, j, k in parts_of(T[d], ls)]
        (big if len(ps) > 1 or ps[0]["letters"] > L.PART * 0.7 else small).extend(ps)
    files = [[p] for p in big]
    for p in small:  # first file with room; at most 10 laws together
        f = next((f for f in files[len(big):] if len(f) < 10 and sum(x["letters"] for x in f) + p["letters"] <= L.PART), None)
        if f is None:
            files.append(f := [])
        f.append(p)
    os.makedirs(where, exist_ok=True)
    os.makedirs(ROOT + "/haiku", exist_ok=True)
    index, total = {}, 0
    for k, f in enumerate(files, 1):
        name = f"batch-{k:02d}"
        text = RULES + "\n\n".join(f"# L{i} | {p['law']}\n\n{p.pop('text')}" for i, p in enumerate(f, 1)) + "\n"
        open(os.path.join(where, name + ".md"), "w", encoding="utf-8", newline="\n").write(text)
        total += len(text)
        index[name] = {f"L{i}": p for i, p in enumerate(f, 1)}
    json.dump(index, open(ROOT + "/index.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    p = open("out/v12/laws100/PROMPT.md", encoding="utf-8").read()
    assert p.count("laws100") == 2
    open(ROOT + "/PROMPT.md", "w", encoding="utf-8", newline="\n").write(p.replace("laws100", "laws-rest").replace(
        "   One line per defect;", "   At least one line for every law in the file (kind \"none\" when you found nothing in it). One line per defect;"))
    print("laws", len({p["doc"] for f in files for p in f}), "| no text:", missing, "| files", len(files), "of them with several laws", len(files) - len(big), "| letters", total,
          "| law text", sum(p["letters"] for f in files for p in f), "| longest file", max(os.path.getsize(os.path.join(where, f"batch-{i:02d}.md")) for i in range(1, len(files) + 1)))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main(sys.argv[1])

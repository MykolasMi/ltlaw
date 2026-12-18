"""The 100 laws that flagged lower-level acts point to most, whole, for readers without any hint from the tool. Long laws are cut at
article boundaries; each part also shows the list of all articles and the full text of the articles it cites elsewhere in the law.
  python -I ops/law_parts.py <folder for batches> <folder for answers> [<number of laws>]"""
import collections
import csv
import json
import os
import re
import sys

os.environ["LTLAW_OFFLINE"] = "1"
sys.stdout.reconfigure(encoding="utf-8")
sys.path[:0] = [".", "ops"]
import context_cards as X  # noqa: E402
import whole_laws as W  # noqa: E402

PART, ELSEWHERE, TOC = 48000, 22000, 9000
NUM = r"\d+(?:\.\d+)?(?:\^\d+)?"
HEAD = re.compile(rf"^({NUM})\s*straipsnis\b")
CITED = re.compile(rf"((?:{NUM}\s*(?:,|ir|ar|arba|bei|–|-)\s*)*{NUM})\s*straipsni")
a = "Below is the complete text of one Lithuanian law in force"
assert W.RULES.count(a) == 1
RULES = W.RULES.replace(a, "Below is the text of one Lithuanian law in force, or one part of a long law").replace(
    "Read it from the first line to the last,", "Amendment notes that only give numbers and dates of amending laws are left out.\nRead it from the first line to the last,").replace(
    "Output: one JSON object per line", """When the law is long you see one part of it. Two helps stand before the part: the list of all articles of the law, and the full text of the articles
of this law that the part cites and that stand elsewhere. If you would need still another article to be sure, report the defect anyway, with
"sure": "low", and name the article in "why". The official page sometimes prints a superscript number flat: point "291)" after "29)" is 29^1, and "29^1" and "291"
then mean the same place. That is not a defect. Never leave out something doubtful: report it with "low".

Output: one JSON object per line""")
assert "Two helps stand" in RULES and "Amendment notes" in RULES


def clean(ls):
    """Drops only the lines that give numbers of amending laws; notes that something is repealed stay."""
    end = max((i for i, l in enumerate(ls) if re.fullmatch(r"Pakeitimai:", l.strip())), default=None)
    if end and end > len(ls) * 0.3 and any(re.match(r"1\.", l.strip()) for l in ls[end + 1:end + 4]) and not any(HEAD.match(l) for l in ls[end:]):
        ls = ls[:end]
    out = []
    for l in ls:
        if re.match(r"Nr\.\s*\S+,\s*\d{4}-\d\d-\d\d", l.strip()):
            while out and re.search(r"(pakeitim|papildym|numeracij|redakcij|pakeist|papildyt)\w*[^.]{0,60}:$", out[-1].strip(), re.I) and len(out[-1]) < 110:
                out.pop()
            continue
        out.append(l)
    return out


def blocks(ls):
    """[(article number or '', title line, lines)]"""
    out = [["", "", []]]
    for l in ls:
        m = HEAD.match(l.strip())
        if m:
            out.append([m.group(1), l.strip(), []])
        out[-1][2].append(l)
    return out


def size(b):
    return sum(len(l) + 1 for l in b[2])


def pieces(b):
    """An article longer than a part is cut between lines."""
    if size(b) <= PART:
        return [b]
    out, n = [[b[0], b[1], []]], 0
    for l in b[2]:
        if n + len(l) > PART and out[-1][2]:
            out.append([b[0], b[1] + " (tęsinys)", []]); n = 0
        out[-1][2].append(l); n += len(l) + 1
    return out


def main(where, answers, n=100):
    C = collections.defaultdict(set)
    for r in ("v3-dev", "v3-test1", "v3-test2"):
        for x in open(f"E:/ltlaw/runs/{r}/findings.jsonl", encoding="utf-8"):
            f = json.loads(x)
            C[f.get("target_doc")].add(f["doc"])
    T = {r["doc_id"]: r["title"] for r in csv.DictReader(open("data/corpus.csv", encoding="utf-8"))}
    read = {v["doc"] for v in json.load(open("out/v11/whole-laws/index.json", encoding="utf-8")).values()}
    top = [d for d in sorted(T, key=lambda d: (-len(C.get(d, ())), d))][:int(n)]
    print("already read whole:", [T[d][:60] for d in top if d in read])
    os.makedirs(where, exist_ok=True)
    os.makedirs(os.path.join(answers, "haiku"), exist_ok=True)
    index, k, total, dropped = {}, 0, 0, 0
    for rank, d in enumerate(top, 1):
        if d in read:
            continue
        raw = X.raw(d)
        ls = clean(raw)
        dropped += sum(map(len, raw)) - sum(map(len, ls))
        B = blocks(ls)
        parts, size_now = [[]], 0
        for b in (p for b in B for p in pieces(b)):
            if parts[-1] and size_now + size(b) > PART:
                parts.append([]); size_now = 0
            parts[-1].append(b); size_now += size(b)
        if len(parts) > 1 and sum(map(size, parts[-1])) < PART * 0.15:  # a short tail goes with the part before it
            tail = parts.pop()
            parts[-1] += tail
        byn = {b[0]: b for b in B if b[0]}
        toc = "\n".join(b[1] for b in B if b[0])
        if len(toc) > TOC:
            toc = "Straipsnių numeriai: " + ", ".join(b[0] for b in B if b[0])
        for j, p in enumerate(parts, 1):
            k += 1
            name = f"batch-{k:02d}"
            body = "\n".join(l for b in p for l in b[2])
            o = [RULES + f"# {T[d]}"]
            here = [b[0] for b in p if b[0]]
            if len(parts) > 1:
                inside = set(here)
                cited = collections.Counter(x for m in CITED.finditer(body) for x in re.findall(NUM, m.group(1)) if x in byn and x not in inside)
                shown, named, room = [], [], ELSEWHERE
                for x in sorted(cited, key=lambda x: size(byn[x])):
                    if size(byn[x]) <= room:
                        shown.append(x); room -= size(byn[x])
                    else:
                        named.append(x)
                key = [b[0] for b in B]
                shown.sort(key=key.index)
                o.append(f"Dalis {j} iš {len(parts)}: straipsniai {here[0] if here else '–'}–{here[-1] if here else '–'}.")
                o.append("## Visi įstatymo straipsniai\n" + toc)
                if shown:
                    o.append("## Cituojami straipsniai iš kitų dalių (pagalbinis tekstas, jame klaidų ieškoti nereikia)\n" + "\n".join("\n".join(byn[x][2]) for x in shown))
                if named:
                    o.append("Cituojami, bet čia neparodyti (per ilgi): " + "; ".join(byn[x][1][:80] for x in sorted(named, key=key.index)[:40]) + (f" ir dar {len(named) - 40}" if len(named) > 40 else ""))
                o.append("## TEKSTAS, KURĮ REIKIA PERSKAITYTI")
            text = "\n\n".join(o) + "\n\n" + body + "\n"
            open(os.path.join(where, name + ".md"), "w", encoding="utf-8", newline="\n").write(text)
            total += len(text)
            index[name] = dict(doc=d, law=T[d], rank=rank, part=j, parts=len(parts), first=here[0] if here else "", last=here[-1] if here else "", letters=len(body))
    json.dump(index, open(os.path.join(answers, "index.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print("laws", len({v['doc'] for v in index.values()}), "batches", k, "letters", total, "law text", sum(v["letters"] for v in index.values()), "amendment notes left out", dropped)
    print("longest batch", max(os.path.getsize(os.path.join(where, f"batch-{i:02d}.md")) for i in range(1, k + 1)))


if __name__ == "__main__":
    main(*sys.argv[1:4])

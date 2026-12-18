"""Second look at every "the provision is not there" finding in sub-statutory acts, in the same edition the tool used:
  inline   - the part or point is in the article, but printed inside a line ("... . 6. Naujos kainos ..."), so the line-based reader missed it;
  first    - part 1 is cited and the article's first paragraph has no number while part 2 exists (part 1 is that paragraph);
  unnumbered - the article has no numbered parts, but at least as many unnumbered paragraphs as the part cited, and the cited point stands in
             that paragraph: "4 straipsnio 2 dalies 3 punktas" is point 3 of the second paragraph;
  in_title - the reference stands inside the quoted title of another act („Dėl ... įstatymo 141 straipsnio įgyvendinimo“).
Nothing is removed: the finding gets a mark and a reason.
The mark is written into findings.jsonl (key "recheck"), where vertical_report.vtype reads it; the list goes to <run dir>/recheck.json.
  python -I ops/recheck.py <run dir> <register copy>      after "merge", before the report"""
import collections
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.path[:0] = [".", "ops"]
import flatlaw as F  # noqa: E402
import vertical_report as VR  # noqa: E402
import vertical_sample as VS  # noqa: E402

UP = "A-ZĄČĘĖĮŠŲŪŽ„"
OPEN_TITLE = re.compile(r"[„“\"]\s*D[ėe]l\s[^“”\"]*$", re.I)


def in_title(quote, ref):
    k = quote.find(ref) if ref else -1
    if k < 0:
        return False
    return bool(OPEN_TITLE.search(quote[:k])) and bool(re.search(r"[“”\"]", quote[k + len(ref):]) or len(quote) - k > 200)


def block_of(e, art):
    arts = [a for a in F.articles(e["text"]) if a[0] == F.flat(art)]
    if not arts:
        return None
    b = e["text"][arts[-1][2]:arts[-1][3]]
    end = re.search(r"\n\s*Pakeitimai:|\n\s*Skelbta:? |\n\s*LIETUVOS RESPUBLIKOS PREZIDENT|\n\s*Skelbiu šį", b)  # the list of amending acts after the last article
    return b[:end.start()] if end else b


def part_marks(block):
    """(number, position) of every part, at the start of a line or after the end of a sentence, in ascending order only."""
    out, last = [], 0
    for m in re.finditer(r"(?:(?<=\n)|(?<=[.;:)\xa0])|^)\s*(\d{1,2})\.\s+(?=[" + UP + r"])", block):
        n = int(m.group(1))
        if last < n <= last + 3:
            out.append((n, m.start(1))); last = n
    return out


NOTE = re.compile(r"(Straipsni|Papildyta|Nr\.|TAR|Žin|Įstatymo|Punkto|Dalies|Neteko|Pakeitim|Skyri|Redakcija)")


def paragraphs(block):
    """Unnumbered paragraphs of an article, each with the points that follow it. Amendment notes, headings and points start no paragraph."""
    out = []
    for l in re.split(r"\n+", block):
        l = re.sub(r"[\s\xa0]+", " ", l).strip()
        if len(l) > 14 and re.match("[" + UP + "]", l) and not NOTE.match(l) and re.search(r"[.:;]$", l):
            out.append(l)
        elif out:
            out[-1] += "\n" + l
    return out


def look(e, art, part, point):
    """None: really not there, else the reason why it is there."""
    b = block_of(e, art)
    if b is None or part is None and point is None:
        return None
    marks = part_marks(b)
    nums = [n for n, _ in marks]
    if not (part or "1").isdigit():
        return None
    p, why = int(part) if part else None, None
    if p and p > 1 and not nums:
        ps = paragraphs(b)
        if len(ps) < p:
            return None
        return "unnumbered" if point is None or re.search(r"(?m)^" + re.escape(str(point)) + r"\)\s*(?!neteko)", ps[p - 1], re.I) else None
    if p is None:
        seg = b
    elif p in nums:
        i = nums.index(p)
        seg = b[marks[i][1]:marks[i + 1][1] if i + 1 < len(marks) else len(b)]
        if len([1 for m in F.PART.finditer(b) if m.group(1) == str(p)]) == 0:
            why = "inline"
    elif p == 1 and nums and nums[0] == 2 and len(b[:marks[0][1]].strip()) > 60:
        seg, why = b[:marks[0][1]], "first"
    else:
        return None
    gone = re.compile(r"\s*(\d{1,2}[.)])?\s*neteko galios", re.I)  # printed, but as repealed: the tool is right
    if gone.match(seg):
        return None
    if point is None:
        return why
    q = re.search(r"(?<![\d.])" + re.escape(str(point)) + r"\)\s*\S", seg) if str(point).isdigit() else None
    return (why or "inline") if q and not gone.match(seg[q.start():]) else None


def main(run, copy):
    F.pin_today(copy)
    laws, res, total = F.Laws(copy, keep=4), {}, collections.Counter()
    rows, every = [], []
    for x in open(os.path.join(run, "findings.jsonl"), encoding="utf-8"):
        f = json.loads(x)
        f.pop("recheck", None)  # a repeated run must see the types as they were before the mark
        every.append(f)
        s = VS.kind(f, VR.vtype(f))
        if s in ("V1", "V1b", "V1bo", "V2", "V3") and f.get("tgt"):
            rows.append((s, f))
    for s, f in sorted(rows, key=lambda r: r[1]["target_doc"] or ""):
        total[s] += 1
        t = f["tgt"]
        e = laws.at(f["target_doc"], f["adopted"] if s in ("V2", "V3") else F.TODAY)
        why = look(e, t["art"], t.get("part"), t.get("point")) if e and t.get("art") else None
        if not why and in_title(f.get("quote") or "", f.get("ref") or ""):
            why = "in_title"
        if why:
            f["recheck"] = why
            res[f["id"]] = dict(type=s, why=why, law=f["target_law"], target=f["target"], act=f.get("act_title"), doc=f["doc"], edition=e and e["from"])
    tab = collections.Counter((r["type"], r["why"]) for r in res.values())
    for s in total:
        print(f"{s:5} {total[s]:5}  ", {w: tab[(s, w)] for w in ("inline", "first", "unnumbered", "in_title") if tab[(s, w)]})
    p = os.path.join(run, "findings.jsonl")
    with open(p + ".tmp", "w", encoding="utf-8") as fh:
        for f in every:
            fh.write(json.dumps(f, ensure_ascii=False) + "\n")
    os.replace(p + ".tmp", p)
    with open(os.path.join(run, "recheck.json"), "w", encoding="utf-8") as fh:
        json.dump(res, fh, ensure_ascii=False, indent=0)
    return res


if __name__ == "__main__":
    main(*sys.argv[1:3])

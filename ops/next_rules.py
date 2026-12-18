"""What two narrower rules would change, counted on the parts already read (dev and test1). Changes no frozen rule or count.

    python -I ops/next_rules.py <out.json> <run_dir> [<run_dir> ...]

1. in_title: the reference stands inside the quoted title of another act („Dėl ... 14 straipsnio 3 dalies įgyvendinimo“), so it is
   part of a name, not a reference made by this act. Quoted text that does not begin with "Dėl" is NOT counted here: an act that
   gives a new wording („5. Vadovaujantis ... straipsniu ...“) quotes real references.
2. norm_title (already stored by the run): the title of the citing act names rules, a procedure, a description and the like.
"""
import collections
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vertical_report as VR  # noqa: E402
import vertical_sample as VS  # noqa: E402

OPEN, CLOSE = "„«", "“”»"
TITLE = re.compile(r"\s*Dėl\b")


def in_title(f):
    """'title' | 'quoted' (inside other quoted text) | 'cut' (a quotation closes after it, its start is not in the sentence) | None"""
    q, r = f.get("quote") or "", f.get("ref") or ""
    i = q.find(r) if r else -1
    if i < 0:
        return None
    stack = []
    for k, ch in enumerate(q[:i]):
        if ch in OPEN:
            stack.append(k)
        elif ch in CLOSE and stack:
            stack.pop()
        elif ch == '"':
            if stack and q[stack[-1]] == '"':
                stack.pop()
            else:
                stack.append(k)
    if stack:
        return "title" if any(TITLE.match(q[k + 1: k + 12]) for k in stack) else "quoted"
    for ch in q[i + len(r):]:
        if ch in OPEN:
            break
        if ch in CLOSE:
            return "cut"
    return None


def main(out, runs):
    res, examples = {}, collections.defaultdict(list)
    for run in runs:
        tab = collections.defaultdict(lambda: collections.defaultdict(set))
        for no, line in enumerate(open(os.path.join(run, "findings.jsonl"), encoding="utf-8")):
            f = json.loads(line)
            s = VS.stratum(f, VR.vtype(f))
            if not s:
                continue
            t, n = in_title(f), bool(f.get("norm_title"))
            key = (f["doc"], no)  # ids repeat when one act has the same words twice
            tab[s]["all"].add(key)
            if t:
                tab[s][t].add(key)
                examples[(s, t)].append(f)
            if t != "title":
                tab[s]["kept"].add(key)
                tab[s]["kept, rule title" if n else "kept, other title"].add(key)
        name = os.path.basename(os.path.normpath(run))
        res[name] = {s: {k: {"places": len(v), "acts": len({d for d, _ in v})} for k, v in tab[s].items()} for s in tab}
        print(name)
        cols = ("all", "title", "quoted", "cut", "kept", "kept, rule title", "kept, other title")
        print("  " + "stratum".ljust(8) + "".join(c.rjust(19) for c in cols) + "   (places/acts)")
        for s in VS.MAIN + VS.ASIDE:
            if s in tab:
                print("  " + s.ljust(8) + "".join(f"{len(tab[s][c])}/{len({d for d, _ in tab[s][c]})}".rjust(19) for c in cols))
    json.dump(res, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return examples


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    ex = main(sys.argv[1], sys.argv[2:])
    for (s, t), v in sorted(ex.items()):
        if s in ("V1", "V1b", "V2", "V3"):
            v.sort(key=lambda f: VS.h(f["id"]))
            print(f"\n== {s} {t} ({len(v)})")
            for f in v[:5]:
                i = f["quote"].find(f["ref"])
                print("   ...", f["quote"][max(0, i - 130): i].replace("\n", " ") + "[[" + f["ref"] + "]]" + f["quote"][i + len(f["ref"]): i + len(f["ref"]) + 90])

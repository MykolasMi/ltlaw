"""Did each card the AI readers saw show the sentence of the finding, or a look-alike from another place of the law?

ltlaw/cards.py looked for the first 60 letters of the quote and took the first hit in the whole law, without comparing the
article. Here the stored cards (what was really shown) are compared with the finding: the text after the shared beginning,
and the article the shown line stands in.   python -I ops/audit_cards.py <out.json>"""
import collections
import glob
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, ".")
from ltlaw import cards as K  # noqa: E402

RUNS = {"out/dev-08-verify": ["out/dev-08-verify/sample.jsonl"], "out/main-01-verify": ["out/main-01-verify/sample.jsonl"],
        "out/pilot-01": ["out/pilot-01/findings.jsonl", "out/pilot-01/serious.jsonl", "out/pilot-01/consol.jsonl"]}


def shown(block):
    m = re.search(r"Sakinys oficialiame puslapyje \(antrasis skaitytuvas\):\n«(.*?)»\n", block + "\n", flags=re.S)
    return m.group(1) if m else None


def verdicts(d):
    out = collections.defaultdict(dict)
    for r in ("haiku", "sonnet"):
        for p in glob.glob(f"{d}/verdicts/{r}/*.json"):
            x = json.load(open(p, encoding="utf-8"))
            for v in x if isinstance(x, list) else x.get("verdicts") or x.get("cards") or []:
                out[v["id"]][r] = (v.get("fact"), v.get("defect"))
    return out


def same_text(quote, ctx):
    """How the shown text goes on after the 60 letters it was found by."""
    q, c = K.squash(quote), K.squash(ctx.replace("[…]", ""))
    i = c.find(q[:60])
    if i < 0:
        return "found by a shorter line"
    n = min(len(q), len(c) - i)
    return "same" if q[:n] == c[i:i + n] else "different"


def article_at(lines, i):
    for j in range(i, -1, -1):
        m = K.ART_RE.match(lines[j])
        if m:
            return m.group(1)
    return None


def main(out):
    rows = []
    for d, files in RUNS.items():
        F = {}
        for p in files:
            for f in (json.loads(x) for x in open(p, encoding="utf-8")) if os.path.exists(p) else []:
                F[f["id"]] = f
        V = verdicts(d)
        for p in sorted(glob.glob(f"{d}/cards/*.md")):
            if os.path.basename(p) in ("adjudication.md", "recheck-01.md"):
                continue
            for b in re.split(r"(?m)^(?=### )", open(p, encoding="utf-8").read())[1:]:
                i = b[4:].split(" ")[0]
                f = F.get(i)
                if f is None:
                    rows.append(dict(id=i, run=d, state="finding not found"))
                    continue
                ctx = shown(b)
                q = f.get("quote") or ""
                r = dict(id=i, run=d, cls=f["class"], ai=V.get(i), law=f["law"][:90])
                at = f.get("at") or {}
                if ctx is None:
                    r["state"] = "no sentence on the card"
                else:
                    pth = K.path_of("data", f["doc"])
                    lines = K.lines_of(pth) if pth else None
                    key = K.squash(q)[:60]
                    hits = [k for k, l in enumerate(lines or []) if key in K.squash(l)]
                    r["hits"], r["art"] = len(hits), at.get("art")
                    r["shown_art"] = article_at(lines, hits[0]) if hits else None
                    s = same_text(q, ctx)
                    if at.get("art") in (None, "preambulė") or r["shown_art"] is None:
                        r["state"] = s
                    elif r["shown_art"] != at["art"]:
                        r["state"] = "other article, " + s
                    else:
                        r["state"] = "right article, " + s
                rows.append(r)
    json.dump(rows, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("cards", len(rows))
    for k, v in collections.Counter((r["state"]) for r in rows).most_common():
        print(f"{v:5} {k}")
    print("\nshown from another place:")
    for r in rows:
        if "different" in r["state"] or "other article" in r["state"]:
            print(r["id"], r["cls"], r["run"][4:], r["state"], "| finding in", r.get("art"), "shown", r.get("shown_art"), "|", r["ai"], "|", r["law"][20:80])


if __name__ == "__main__":
    main(sys.argv[1])

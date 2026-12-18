"""Fourth round: the weak signals, read with the whole article; the reader also reports other mistakes. Added text as in
the second round.   python -I ops/context_run4.py <register copy>
Second round: the places the first round left open, with the text the reader said was missing - the full list of article numbers of the
cited law, the register's own record of a repealed law and of laws with the same title, the articles with definitions, and for "this part"
the article named just before.   python -I ops/context_run2.py <register copy>"""
import collections
import json
import os
import re
import sqlite3
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.path[:0] = [".", "ops"]
import context_cards as X  # noqa: E402
import context_collect as C  # noqa: E402
import flatlaw as F  # noqa: E402
import vertical_sample as VS  # noqa: E402
from ltlaw import cards as K  # noqa: E402

copy = sys.argv[1]
F.pin_today(copy)
VS.REG["db"] = sqlite3.connect("file:" + os.path.join(copy, "index.sqlite").replace("\\", "/") + "?mode=ro", uri=True)
T = {t["id"]: t for t in (json.loads(x) for x in open("out/v11/triage-laws.jsonl", encoding="utf-8"))}
V = json.load(open("out/v11/readers-context/haiku-merged.json", encoding="utf-8"))
OPEN = [i for i, t in T.items() if i not in V and t["group"] == "silpna"]
first = X.place_lines
tally = collections.Counter()


def heads(doc):
    ls = X.raw(doc) or []
    return list(dict.fromkeys(m.group(1) for l in ls for m in [K.ART_RE.match(l)] if m))


def more(f):
    out, ev = first(f), f.get("evidence") or {}
    t, tdoc = f.get("tgt") or ev.get("target_at") or {}, f.get("target_doc") or ev.get("target_doc") or (f["doc"] if f["class"][0] == "A" else None)
    if f["class"] in ("B", "B2", "D") and tdoc:
        r = VS.register(tdoc)
        if r:
            out.append("OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): " + r)
            tally["register"] += 1
    elif t.get("art") and tdoc:
        h = heads(tdoc)
        if h and t["art"] not in h:
            out.append(f"COMPLETE list of the article numbers printed on the official page of the cited law ({len(h)}), read to the end; {t['art']} is not among them: " + ", ".join(h))
            tally["list of articles"] += 1
        if f.get("status") == "repealed" or f["class"] in ("A1", "C1"):
            out.append(f"The official page marks {f.get('target')} as repealed from {f.get('repealed_from') or '?'}.")
            tally["repeal mark"] += 1
    if f["class"] == "S4a" and tdoc:
        ls = X.raw(tdoc) or []
        term = K.squash((ev.get("core") or ev.get("term") or "")[:9])
        hit = [K.cut(l, 600) for l in ls if term and term in K.squash(l) and re.search(r"\s[–-]\s|suprantam|laikom", l)][:6]
        out.append("Every line of the cited law that uses the term in a defining sentence: " + (" | ".join(hit) or "none found in the whole law"))
        tally["definitions"] += 1
    m = re.search(r"(\d+(?:\^\d+)?)\s*straipsnio[^.;]{0,200}$", (f.get("quote") or "").split(f.get("ref") or "\0")[0]) if f["class"] in ("A2", "A1") else None
    if m and m.group(1) not in (t.get("art"), (f.get("at") or {}).get("art")):  # the article named before in the same sentence
        b, _ = X.pick(X.raw(f["doc"]), m.group(1))
        if b:
            out.append(f"Article {m.group(1)} of the same law, named earlier in the sentence:\n" + X.show(b, full=6000)[0])
            tally["article named before"] += 1
    out.append("Adopted / register number of the citing law: " + str(F.Index(copy).title(f["doc"]) if hasattr(F.Index, "title") else f["law"])[:200])
    return out


X.place_lines = more
X.RULES = X.RULES.replace('"more": "', '"other": "any OTHER broken reference, wrong number, contradiction or drafting mistake you notice in the text shown: article, copied words, what is wrong; empty if none", "more": "', 1)
assert '"other"' in X.RULES
X.SEED = "context-round-4"
idx = X.build([T[i] for i in OPEN], "out/v11/readers-context4")
os.makedirs("out/v11/readers-context4/haiku", exist_ok=True)
s = open("out/v11/readers-context/PROMPT.md", encoding="utf-8").read().replace("/readers-context\n", "/readers-context4\n")
open("out/v11/readers-context4/PROMPT.md", "w", encoding="utf-8", newline="\n").write(s)
print("open", len(OPEN), collections.Counter(T[i]["class"] for i in OPEN), "| added:", dict(tally))

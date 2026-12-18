"""Cards for a check of Claude's own sentences: every finding from the 796 laws with the whole article it quotes and the other places, for AI readers (Haiku).
  python -I ops/wording_cards.py <folder> <parts>"""
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.path[:0] = [".", "ops"]
import whole_law_findings as W  # noqa: E402

CAP = 7000


def article(doc, quote):
    """The article with the quote; when it is long, the words around the quote."""
    q = re.compile(r"[^\w^]+".join(map(re.escape, re.findall(r"[\w^]+", quote)[:14])), re.I)
    out = []
    for b in W.L.blocks(W.L.clean(W.X.raw(doc))):
        t = "\n".join(b[2])
        m = q.search(t)
        if m:
            lo, hi = max(0, m.start() - CAP // 2), m.end() + CAP // 2
            out.append((f"[block of article {b[0]}]\n" + ("[cut] … " if lo else "") + t[lo:hi] + (" … [cut]" if hi < len(t) else "")))
    return "\n\n--- the same words stand here too ---\n".join(out[:2])


def main(folder, parts):
    new = {f[1] for f in W.RF.F} | {g[1] for g in W.RC.G}
    cards = []
    for e in W.entries():
        if e["ref"] in new:
            other = "\n".join(f"  [{a}] {t[:3000]}" for a, t in e["texts"])
            cards.append(f"=== CARD {e['ref']}\nLAW: {e['law']}\nPLACE: {e['place']}\nQUOTE: {e['quote']}\nCLAIM: {e['what']}\nEFFECT: {e['why']}\nOTHER PLACES:\n{other or '  (none)'}\nTEXT:\n{article(e['doc'], e['quote'])}\n")
    os.makedirs(folder, exist_ok=True)
    size = sum(map(len, cards)) / parts
    k, got = 1, []
    for c in cards:
        got.append(c)
        if sum(map(len, got)) >= size and k < parts:
            open(f"{folder}/cards-{k:02}.txt", "w", encoding="utf-8").write("\n".join(got)); k, got = k + 1, []
    open(f"{folder}/cards-{k:02}.txt", "w", encoding="utf-8").write("\n".join(got))
    print(len(cards), "cards in", k, "files;", sum("TEXT:\n\n" in c or c.rstrip().endswith("TEXT:") for c in cards), "without their article")


main(sys.argv[1], int(sys.argv[2]))

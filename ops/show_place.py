"""Text of places in a law, for checking by hand:  python -I ops/show_place.py <report id | doc art[/part[/point]]> ..."""
import json
import os
import re
import sys

os.environ["LTLAW_OFFLINE"] = "1"
sys.stdout.reconfigure(encoding="utf-8")
sys.path[:0] = [".", "ops"]
import context_cards as X  # noqa: E402
import law_parts as L  # noqa: E402


def part(lines, p, q=None, width=420):
    body = lines[1:]
    if p:
        i = next((k for k, l in enumerate(body) if re.match(rf"{re.escape(p)}\.\s", l.strip())), None)
        if i is None:
            return f"NO PART {p}; parts: " + ", ".join(m.group(1) for l in body for m in [re.match(r"(\d+(?:\^\d+)?)\.\s", l.strip())] if m)
        j = next((k for k in range(i + 1, len(body)) if re.match(r"\d+(?:\^\d+)?\.\s", body[k].strip())), len(body))
        body = body[i:j]
    if q:
        hit = [l for l in body if re.match(rf"{re.escape(q)}\)\s", l.strip())]
        return body[0][:160] + " … " + hit[0][:width] if hit else f"NO POINT {q}; points: " + ", ".join(m.group(1) for l in body for m in [re.match(r"(\d+(?:\^\d+)?)\)", l.strip())] if m)
    return " / ".join(body)[:width]


def show(doc, places, width=420):
    B = {b[0]: b for b in L.blocks(L.clean(X.raw(doc)))}
    for pl in places:
        a, p, q = (pl.split("/") + ["", ""])[:3]
        print(f"   [{pl}]", (B[a][1][:90] + " :: " + part(B[a][2], p, q, width)) if a in B else "NO ARTICLE")


if __name__ == "__main__":
    R = json.load(open("out/v12/law-verdicts.json", encoding="utf-8"))
    for arg in open(sys.argv[1], encoding="utf-8").read().split("\n") if os.path.exists(sys.argv[1]) else [" ".join(sys.argv[1:])]:
        w = arg.split()
        if w:
            doc = R[w[0]]["doc"] if w[0] in R else w[0]
            print(w[0], (R[w[0]]["law"][22:70] + " | " + R[w[0]]["art"] + " | " + R[w[0]]["quote"][:80]) if w[0] in R else "")
            show(doc, w[1:])

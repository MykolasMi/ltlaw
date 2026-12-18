"""For the hand check: the words of a report in their context, the places they cite and the words of the other place, all straight from the law.
  python -I ops/rest_view.py <kinds> <sures> <from> <to> [<width>]      or      python -I ops/rest_view.py <report id> ..."""
import os
import re
import sys

os.environ["LTLAW_OFFLINE"] = "1"
sys.stdout.reconfigure(encoding="utf-8")
sys.path[:0] = [".", "ops"]
import context_cards as X  # noqa: E402
import law_parts as L  # noqa: E402
import law_verdicts as V  # noqa: E402
import rest_list as RL  # noqa: E402
import show_place as S  # noqa: E402

N = L.NUM
HTML = open("out/site/radiniai-full.html", encoding="utf-8").read()
PAGE = re.findall(r'<span class="num">(\d+)</span> <a [^>]+>([^<]+)</a>(?: <span class="plc">(.*?)</span>)?', HTML)
cache = {}


def law(d):
    if d not in cache:
        cache[d] = {b[0]: b for b in L.blocks(L.clean(X.raw(d)))}
    return cache[d]


def near(d, words, w, art=""):
    """Words in their context; the article named in the report is searched first."""
    ws = re.findall(r"[\w^]+", re.split(r"\.\.\.|…", words or "")[0])[:14]
    if not ws:
        return ""
    p = re.compile(r"[^\w^]+".join(map(re.escape, ws)), re.I)
    B = law(d)
    for a in ([art] if art in B else []) + list(B):
        t = " / ".join(B[a][2])
        m = p.search(t)
        if m:
            return f"[{a}] …" + t[max(0, m.start() - w):m.start()] + "⟦" + m.group(0) + "⟧" + t[m.end():m.end() + w] + "…"
    return "NOT FOUND: " + words[:80]


def cited(text, art):
    out = []
    for m in re.finditer(rf"(?:(šio straipsnio)|({N}) straipsnio)\s+((?:{N}(?:,| ir| ar| arba| bei|–|-)?\s*)+)dal\w+(?:\s+((?:{N}(?:,| ir| ar| arba| bei|–|-)?\s*)+)punkt)?|({N}) straipsn(?!io \d)", text):
        a = art if m.group(1) else m.group(2) or m.group(5)
        for p in re.findall(N, m.group(3) or "") or [""]:
            for q in (re.findall(N, m.group(4) or "") or [""])[:6]:
                out.append(f"{a}/{p}/{q}".rstrip("/"))
    return list(dict.fromkeys(out))[:8]


def view(r, w=170):
    art = (re.findall(N, r["art"] or "") or [""])[0]
    have = [n for n, t, p in PAGE if t.strip()[:40].lower() in r["law"].lower() and re.match(rf"{re.escape(art)}\b", re.sub(r"<sup>(.*?)</sup>", r"^\1", p or ""))]
    print(f"\n{r['id']} [{r['law'][:90]}] {r['art']}" + (f"  ** ON PAGE No. {', '.join(have)}" if have else "") + ("  (tool)" if r["in_tool"] else ""))
    print("  why:", r["why"][:260])
    q = near(r["doc"], r["quote"], w, art)
    print("  Q", q)
    if r["against"]:
        print("  A", near(r["doc"], r["against"], w // 2))
    here = re.match(r"\[(.*?)\]", q)
    for pl in cited(r["quote"], here.group(1) if here else art):
        a, p, pt = (pl.split("/") + ["", ""])[:3]
        B = law(r["doc"])
        print(f"   [{pl}]", (B[a][1][:70] + " :: " + S.part(B[a][2], p, pt, 190)) if a in B else "NO ARTICLE")


if __name__ == "__main__":
    if re.fullmatch(r"[0-9a-f]{12}", sys.argv[1]):
        R = V.load()
        for i in sys.argv[1:]:
            view(R[i], 400)
    else:
        rows = RL.rows(sys.argv[1].split(","), sys.argv[2].split(","))[int(sys.argv[3]):int(sys.argv[4])]
        for r in rows:
            view(r, int(sys.argv[5]) if len(sys.argv) > 5 else 170)

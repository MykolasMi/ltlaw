"""Cards for the findings page from a vertical_run.py output folder (not part of the frozen tool).

    python -I ops/radiniai_vertical.py <run_dir> <copy_dir>      -> <run_dir>/page_items.json

One card = one act and one kind of finding. For the first places of a card the law text is quoted
from the stored editions: what stood at the cited address on the day the act was adopted (or the
last edition that had it) and what stands there now, each with the e-tar address of that edition.
Changes no rule of the check; types come from vertical_report.vtype.
"""
import collections
import json
import os
import re
import sqlite3
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import branches as B  # noqa: E402
import flatlaw as F  # noqa: E402
import vertical_report as VR  # noqa: E402

KIND = {"1": "Vyriausybės nutarimai", "2": "Ministrų įsakymai", "3": "Kitų valstybės institucijų aktai",
        "4": "Kitų valstybės institucijų aktai", "5": "Savivaldybių tarybų sprendimai",
        "6": "Savivaldybių merų ir administracijų aktai", "7": "Savivaldybių merų ir administracijų aktai",
        "8": "Savivaldybių merų ir administracijų aktai"}
FULL = 3      # places per card that get law text
LISTED = 40   # further places per card that are only named


def ptype(f):
    """-> (card type, impact level) or None if the place is not listed on the page."""
    t = VR.vtype(f)
    maintained = (f.get("n_editions") or 0) >= 2
    if t.startswith("V1 "):
        return "V1", 2
    if t.startswith("V2"):
        return "V2", 2 if f.get("norm_title") else 3
    if t.startswith("V3"):
        return "V3", 4
    if t.startswith("V1b"):
        return "V1b", 3
    if t.startswith("L ") and f["place"] == "body":
        return "L", 2 if maintained else 3
    if t.startswith("P ") and f["place"] == "body":
        return "P", 3
    return None


def squeeze(s, n):
    s = re.sub(r"\s+", " ", s).strip()
    return s if len(s) <= n else s[:n].rsplit(" ", 1)[0] + " …"


def look(e, art, part, point):
    """What stands at art/part/point in edition e -> {state, text}."""
    if e is None:
        return None
    text = e["text"]
    arts = [a for a in F.articles(text) if a[0] == F.flat(art)]
    if not arts:
        return {"state": "no_article", "text": f"{art} straipsnio šioje redakcijoje nėra."}
    num, title, a, b = arts[-1]
    block = text[a:b]
    head = f"{art} straipsnis. {squeeze(title, 90)}"
    if F.GONE.match(title) or (not title and F.GONE.match(block.strip()[:60])):
        return {"state": "repealed", "text": head if title else f"{art} straipsnis. {squeeze(block, 90)}"}
    parts = list(F.PART.finditer(block))
    n_points = len(list(F.POINT.finditer(block)))
    if part is None and point is None:
        return {"state": "exists", "text": head}
    pblock, plabel = block, ""
    if part is not None:
        hit = [i for i, m in enumerate(parts) if F.flat(m.group(1)) == F.flat(part)]
        if not hit:
            if not parts and F.flat(part) == "1":
                pblock = block
            else:
                shape = (f"straipsnis turi tik punktus ({n_points}), dalių nėra" if not parts and n_points
                         else "straipsnis dalimis nesuskirstytas" if not parts else f"straipsnyje dalių – {len(parts)}")
                return {"state": "no_part", "text": f"{head} – {shape}; {part} dalies nėra."}
        else:
            i = hit[0]
            pblock = block[parts[i].start(): parts[i + 1].start() if i + 1 < len(parts) else len(block)]
            plabel = f"{part} dalis"
            if F.GONE.match(parts[i].group(2)):
                return {"state": "repealed", "text": f"{head} – {squeeze(pblock, 130)}"}
            if point is None:
                return {"state": "exists", "text": f"{head} – {squeeze(pblock, 260)}"}
    pts = list(F.POINT.finditer(pblock))
    hit = [m for m in pts if F.flat(m.group(1)) == F.flat(point)]
    if not hit:
        where = f"{part} dalyje" if plabel else "straipsnyje"
        return {"state": "no_point", "text": f"{head} – {where} punktų – {len(pts)}; {point} punkto nėra."}
    j = pts.index(hit[0])
    ptext = pblock[hit[0].start(): pts[j + 1].start() if j + 1 < len(pts) else len(pblock)]
    if F.GONE.match(hit[0].group(2)):
        return {"state": "repealed", "text": f"{head} – {squeeze(ptext, 130)}"}
    return {"state": "exists", "text": f"{head} – {squeeze(ptext, 260)}"}


class Urls:
    def __init__(self, copy):
        self.db = sqlite3.connect(os.path.join(copy, "index.sqlite"))
        self.memo = {}

    def of(self, doc, e):
        if e is None:
            return None
        if e["kind"] != "suvestine":
            return f"https://e-tar.lt/portal/lt/legalAct/{doc}"
        if doc not in self.memo:
            self.memo[doc] = {(a or "")[:10]: u for a, u in
                              self.db.execute("select galioja_nuo, nuoroda from suv where dokumento_id = ?", (doc,))}
        return self.memo[doc].get(e["from"]) or f"https://e-tar.lt/portal/lt/legalAct/{doc}/asr"


def evidence(laws, urls, f):
    """Law text for one place: then (adoption day), before (last edition that had it, for V2), now."""
    t = f.get("tgt") or {}
    doc = f.get("target_doc")
    if not (doc and t.get("art")):
        return {}
    a = (t["art"], t.get("part"), t.get("point"))
    out = {}

    def put(name, e):
        got = look(e, *a)
        if got:
            got.update(since=e["from"], kind=e["kind"], url=urls.of(doc, e))
            out[name] = got

    day = f.get("adopted") or ""
    then = laws.at(doc, day) if day else None
    put("then", then)
    if f.get("then") in ("before_only", "before_and_after"):
        had = [e for e in laws.editions(doc) if e["from"] and e["from"] <= day
               and not (e["kind"] == "pirminis" and F.original_is_copy(e["text"])) and laws._st(e, *a) == "exists"]
        if had:
            put("before", had[-1])
    if f.get("then") in ("after_only", "before_and_after", "no_text_for_day") or (out.get("then") or {}).get("state") != "exists":
        # show the last edition that had the provision, if any, so the reader sees what was meant
        had = [e for e in laws.editions(doc) if e["kind"] == "suvestine" and e["from"] and laws._st(e, *a) == "exists"]
        if had and "before" not in out:
            put("last", had[-1])
    put("now", laws.at(doc, F.TODAY))
    return out


def main(run, copy):
    import triage as T  # here, because triage reads the sample module, which reads this one
    F.pin_today(copy)
    cards, aside = collections.OrderedDict(), collections.Counter()
    listed = collections.OrderedDict()  # version 3.1: every set-aside act is also listed, with its reason
    with open(os.path.join(run, "findings.jsonl"), encoding="utf-8") as fh:
        for line in fh:
            f = json.loads(line)
            pt = ptype(f)
            if not pt:
                continue
            _, f["_group"], f["_why"] = T.act_group(f)
            if f["_group"] == "tiketina_ne":  # stays in triage.jsonl with its reason, and is counted on the page
                aside[f["_why"]] += 1
                a = listed.setdefault((f["doc"], pt[0]), {"type": pt[0], "doc": f["doc"], "url": f["url"], "issuer": f.get("issuer"), "nr": f.get("act_nr"),
                                                          "title": f.get("act_title"), "date": f.get("adopted"), "why": f["_why"], "refs": []})
                r = {"ref": f.get("ref"), "law": f.get("target_law"), "target": f.get("target"), "quote": squeeze(f.get("quote") or "", 300)}
                if r not in a["refs"]:
                    a["refs"].append(r)
                continue
            key = (f["doc"], pt[0])
            c = cards.get(key)
            if c is None:
                c = cards[key] = {"type": pt[0], "level": pt[1], "doc": f["doc"], "url": f["url"], "issuer": f.get("issuer"),
                                  "act_kind": f.get("act_kind"), "nr": f.get("act_nr"), "title": f.get("act_title"),
                                  "date": f.get("adopted"), "n_editions": f.get("n_editions") or 0,
                                  "edition_from": f.get("edition_from"), "kind": KIND[VR.level(f)[0]], "norm": bool(f.get("norm_title")),
                                  "places": []}
            c["level"] = min(c["level"], pt[1])
            c["places"].append(f)
    # law text, one law at a time
    laws, urls = F.Laws(copy, keep=4), Urls(copy)
    want = []
    for c in cards.values():
        seen, uniq = set(), []
        for f in c["places"]:
            k = (f.get("target_doc"), f.get("target"))
            if k not in seen:
                seen.add(k)
                uniq.append(f)
        c["n_places"], c["n_targets"] = len(c["places"]), len(uniq)
        c["group"], c["why"] = min(((f["_group"], f["_why"]) for f in c["places"]), key=lambda x: T.GROUPS.index(x[0]))
        c["places"] = uniq
        for f in uniq[:FULL]:
            want.append((f.get("target_doc") or "", c, f))
    want.sort(key=lambda w: w[0])
    for k, (doc, c, f) in enumerate(want):
        try:
            f["_ev"] = evidence(laws, urls, f) if c["type"] in ("V1", "V1b", "V2", "V3") else {}
        except Exception as e:  # one unreadable law must not stop the page
            f["_ev"] = {"error": type(e).__name__}
        if k % 500 == 499:
            print(k + 1, "of", len(want), flush=True)
    out = []
    for c in cards.values():
        ps = c.pop("places")
        laws_here = collections.Counter(p.get("target_law") or "" for p in ps)
        law = laws_here.most_common(1)[0][0]
        c["branch"], c["sub"] = B.branch(law)
        c["law"] = law
        gone = [p["gone_since"] for p in ps if p.get("gone_since")]
        c["gone_since"] = min(gone) if gone else None
        c["after_loss"] = bool(c["edition_from"] and gone and c["edition_from"] > min(gone))
        c["weak"] = any(not p.get("law_flat_reliable") for p in ps) if c["type"] in ("V1", "V1b", "V2", "V3") else False
        c["full"] = []
        for p in ps[:FULL]:
            q, r = p.get("quote") or "", p.get("ref") or ""
            i = q.find(r) if r else -1
            if i < 0:
                pre, mid, post = squeeze(q, 380), "", ""
            else:
                lo, hi = max(0, i - 200), i + len(r) + 170
                pre, mid, post = ("… " if lo else "") + q[lo:i], r, q[i + len(r):hi] + (" …" if hi < len(q) else "")
            c["full"].append({"target": p.get("target"), "law": p.get("target_law"), "law_doc": p.get("target_doc"),
                              "status": p.get("status"), "then": p.get("then"), "hint": p.get("hint"),
                              "gone_since": p.get("gone_since"), "repealed_from": p.get("repealed_from"),
                              "law_adopted": VR.law_adopted(p.get("target_doc")) if c["type"] == "P" else None,
                              "place": p.get("place"), "pre": pre, "ref": mid, "post": post, "ev": p.get("_ev") or {}})
        c["more"] = [f"{(p.get('target_law') or '').replace('Lietuvos Respublikos ', '')} {p.get('target') or ''}".strip()
                     for p in ps[FULL:FULL + LISTED]]
        out.append(c)
    with open(os.path.join(run, "page_items.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False)
    with open(os.path.join(run, "set_aside.json"), "w", encoding="utf-8") as fh:
        json.dump(list(listed.values()), fh, ensure_ascii=False, indent=0)
    print("set aside and listed:", len(listed), "acts,", sum(len(a["refs"]) for a in listed.values()), "references")
    n = collections.Counter((c["level"], c["type"]) for c in out)
    print("cards", len(out), dict(sorted(n.items())), "| by group", dict(collections.Counter(c["group"] for c in out)), "| set aside", dict(aside))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main(sys.argv[1], sys.argv[2])

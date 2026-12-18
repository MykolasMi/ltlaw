"""S2 ("the cited text moved"): was the citing provision itself re-enacted when, or after, the target moved?

If so, whoever wrote it had the new numbering in front of them, and the reference may be right as it stands (found on
the Code of Administrative Offences, art. 420(6): a list "for part 1 ..., for part 2 ..." that was rewritten together
with the renumbering; the tool and both readers had called it an error). Nothing is dropped: the answer is a note for the
person who reviews. Offline: reads stored editions only.
  python -I ops/s2_reenacted.py <triage.jsonl> <out.json>"""
import difflib
import json
import os
import re
import sys

os.environ["LTLAW_OFFLINE"] = "1"
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, ".")
from ltlaw import flatcheck, history, store  # noqa: E402

_u = {}


def units(doc, eid):
    if (doc, eid) not in _u:
        p = store.page("data", "editions", history.fname(doc), f"{eid}.html")
        _u[(doc, eid)] = flatcheck.read(store.text(p, "replace"), doc)["units"] if store.has(p) else None
    return _u[(doc, eid)]


def words(s):
    return re.findall(r"\w+", (s or "").lower())


def text_at(us, at, whole_part=False):
    """Text at an address; whole_part: the part (or, without parts, the article) with everything under it."""
    if us is None:
        return None
    k = [u for u in us if u["art"] == at["art"] and u["seg"] == at["seg"]]
    if at.get("part"):
        k = [u for u in k if u["part"] == at["part"]]
    if at.get("point") and not whole_part:
        k = [u for u in k if u["point"] == at["point"]]
    return " ".join((u["heading"] or "") + " " + (u["text"] or "") for u in k if u["kind"] != "sub")


def alike(a, b):
    a, b = words(a), words(b)
    return difflib.SequenceMatcher(None, a, b, autojunk=False).ratio() if a and b else 0.0


def look(t):
    e, at = t["evidence"], t["at"]
    tdoc = e["target_doc"]
    eds = [x for x in history.editions(tdoc, "data") if x["from"] >= e["as_of"]]
    moved = None
    for x in eds:
        us = units(tdoc, x["id"])
        if us is None:
            continue
        if alike(text_at(us, e["moved_at"]), e["text_moved"]) > 0.8 and alike(text_at(us, e["target_at"])[:len(e["text_then"]) + 80], e["text_then"]) < 0.8:
            moved = x
            break
    if not moved:
        return dict(state="the edition of the move was not found")
    own = history.editions(t["doc"], "data")
    before = [x for x in own if x["from"] < moved["from"]]
    if not before:
        return dict(state="no own edition before the move", moved_from=moved["from"])
    old = text_at(units(t["doc"], before[-1]["id"]), at, True)
    if old is None:
        return dict(state="own edition not stored", moved_from=moved["from"])
    changed = []
    for x in [x for x in own if x["from"] >= moved["from"]]:
        new = text_at(units(t["doc"], x["id"]), at, True)
        if new is None:
            continue
        if words(new) != words(old):
            changed.append(x["from"])
            old = new
    return dict(state="re-enacted" if changed else "untouched", moved_from=moved["from"], changed=changed, same_law=tdoc == t["doc"])


def main(src, out):
    res = {}
    for t in (json.loads(x) for x in open(src, encoding="utf-8")):
        if t["class"] == "S2":
            try:
                res[t["id"]] = look(t)
            except (FileNotFoundError, KeyError, TypeError) as ex:
                res[t["id"]] = dict(state=f"could not be read: {type(ex).__name__}")
            res[t["id"]].update(group=t["group"], ai=t.get("ai"), law=t["law"][20:80], at=t["at"])
    json.dump(res, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    import collections
    print(collections.Counter((r["group"], r["state"]) for r in res.values()))
    for i, r in res.items():
        if r["group"] == "radinys" or "yes" in ((r.get("ai") or {}).values()):
            print(i, r["group"], r["state"], r.get("moved_from"), r.get("changed"), r.get("ai"), r["law"], "/".join(str(r["at"].get(k)) for k in ("art", "part", "point")))


if __name__ == "__main__":
    main(*sys.argv[1:3])

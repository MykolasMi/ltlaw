"""S3: is the consolidated text what was adopted?

S3a  an article reads differently in two consecutive consolidated editions, its notes name no new amending act,
     and the new wording is not found in any act the notes do name
S3b  origin of a finding: the sentence is looked up in the amending acts named in the notes and in the original text

usage: python -I run.py consol undeclared <data_dir> <pilot role> <out_dir>
       python -I run.py consol origin <data_dir> <out_dir> <findings.jsonl> [more.jsonl ...]
"""
import collections
import csv
import datetime
import difflib
import hashlib
import json
import os
import re
import sys

from lxml import html as LH

from . import history as H
from . import parse as P
from . import resume
from . import store
from .corpus import chosen
from .fetch import BASE, _get, fname

FLOOR = "2015-01-01"
ACT_RE = re.compile(r"Nr\.\s*([A-Z0-9]+-\d+[A-Z0-9()-]*)")
URL = "https://www.e-tar.lt/portal/lt/legalAct/{}"
_acts = {}


def squash(s):
    return re.sub(r"[\W_]+", "", (s or "").lower())


_failed = [0]  # downloads of adopted acts that failed in a row
_asked = collections.Counter()  # what became of the acts this start asked the server for
_no_text = set()  # acts linked under an id the register serves no text for; never asked for
_bad = set()  # acts whose download failed in this start; not asked for twice


class NotServed(FileNotFoundError):
    """The page links the act under an id of the Seimas database (TAIS.n). The register answers 404 for its text
    and shows an empty page for it, so no request is made; the act stays unread and the finding says so."""


def act_text(doc, data_dir):
    """Adopted (original) text of an act, letters and digits only. Cached on disk."""
    if doc not in _acts:
        os.makedirs(f"{data_dir}/acts", exist_ok=True)
        p = store.page(data_dir, "acts", fname(doc) + ".html")
        if not store.has(p):
            if doc.startswith("TAIS."):
                _no_text.add(doc)
                raise NotServed(p)
            if os.environ.get("LTLAW_NO_ACTS") or _failed[0] >= 5 or doc in _bad:  # after 5 failures in a row the server is left alone
                raise FileNotFoundError(p)
            try:
                raw = _get(f"{BASE}/rs/legalact/{doc}/")
            except Exception as e:
                _failed[0] += 1
                _bad.add(doc)
                _asked[f"failed_{getattr(e, 'code', None) or type(e).__name__}"] += 1
                raise
            _failed[0] = 0
            _asked["fetched"] += 1
            store.save(p, raw)
            store.write_json(f"{data_dir}/acts/{fname(doc)}.json",
                             {"doc": doc, "sha256": hashlib.sha256(raw).hexdigest(), "fetched_at": datetime.datetime.now().isoformat(timespec="seconds")})
        d = LH.fromstring(store.text(p, "replace"))
        _acts[doc] = squash(d.text_content())
    return _acts[doc]


# the pages link an act as .../legalAct.html?documentId=<id>; .../legalAct/<id> is the portal's other address for the same thing
LINK_RE = re.compile(r'<a[^>]+href="[^"]*(?:legalAct/|documentId=)([A-Za-z0-9.]{12,})[^"]*"[^>]*>(.*?)</a>', re.S)


def page_links(doc, eid, data_dir):
    """Every act linked anywhere on the edition page (chapter-level and law-level notes included)."""
    raw = store.text(store.page(data_dir, "editions", fname(doc), f"{eid}.html"), "replace")
    return {d: re.sub(r"<[^>]+>|\s+", " ", t).strip()[:40] for d, t in LINK_RE.findall(raw) if d != doc}


def digest(law):
    arts = {}
    for u in law["units"]:
        a = arts.setdefault((u["seg"], u["art"]), {"words": [], "acts": set(), "docs": {}})
        a["words"] += ((u["heading"] or "") if u["kind"] == "article" else (u["text"] or "")).split()
        for n in u["notes"]:
            a["acts"] |= set(ACT_RE.findall(n["label"])) | {x["nr"] for x in n["acts"] if x.get("nr")}
            for x in n["acts"]:
                if x.get("doc"):
                    a["docs"][x["doc"]] = (x.get("date") or "", x.get("nr") or "")
    return arts


def changed_chunk(old, new):
    """The longest run of new words, with a little context, and the same place in the old text."""
    sm = difflib.SequenceMatcher(None, old, new, autojunk=False)
    ops = [o for o in sm.get_opcodes() if o[0] != "equal"]
    if not ops:
        return None
    tag, i1, i2, j1, j2 = max(ops, key=lambda o: (o[4] - o[3]) + (o[2] - o[1]))
    return {"old": " ".join(old[max(0, i1 - 8): i2 + 8]), "new": " ".join(new[max(0, j1 - 8): j2 + 8]),
            "needle": squash(" ".join(new[max(0, j1 - 3): j2 + 3])), "ops": len(ops)}


def undeclared(data_dir, role, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    log = resume.Log(f"{out_dir}/consol_progress.jsonl", {"role": role})  # law by law, so that a cut run goes on where it stopped
    today = log.today
    corpus = chosen(list(csv.DictReader(open(f"{data_dir}/corpus.csv", encoding="utf-8", newline=""))), role)

    def one(row):
        tally, out = collections.Counter(), []
        doc = row["doc_id"]
        try:
            eds = [e for e in H.editions(doc, data_dir) if FLOOR <= e["from"] <= today]
        except FileNotFoundError:
            tally["laws_without_edition_list"] += 1
            return {"findings": out, "tally": dict(tally)}
        prev = None
        for e in eds:
            try:
                law = H.edition_law(doc, e["id"], data_dir)
            except FileNotFoundError:
                tally["editions_not_on_disk"] += 1
                prev = None
                continue
            cur = digest(law) if law["segments"] and not law["flat_page"] else None
            wording = law.get("new_wording")
            links = page_links(doc, e["id"], data_dir)
            H._parsed.clear()
            if cur is None:
                tally["editions_unreadable"] += 1
                prev = None
                continue
            tally["editions"] += 1
            if prev is not None and prev[2] != wording:
                tally["pairs_skipped_whole_law_reenacted"] += 1  # a new wording of the whole law resets numbering and notes
            elif prev is not None:
                tally["edition_pairs"] += 1
                for key in sorted(set(prev[1]) & set(cur), key=str):
                    a, b = prev[1][key], cur[key]
                    tally["articles_compared"] += 1
                    if squash(" ".join(a["words"])) == squash(" ".join(b["words"])):
                        continue
                    tally["articles_changed"] += 1
                    if b["acts"] - a["acts"]:
                        tally["articles_changed_with_new_act"] += 1
                        continue
                    ch = changed_chunk(a["words"], b["words"])
                    if ch is None or len(ch["needle"]) < 12:
                        tally["articles_changed_trivially"] += 1
                        continue
                    named = sorted(b["docs"].items(), key=lambda kv: kv[1], reverse=True)[:6]
                    named += [(d, ("", nr)) for d, nr in links.items() if d not in prev[3] and d not in b["docs"]][:8]  # acts new on the page
                    hit, unread = None, 0
                    for d, (dt, nr) in named:
                        try:
                            if ch["needle"] in act_text(d, data_dir):
                                hit = nr
                                break
                        except Exception:  # noqa: BLE001  (act not on disk and no network, or server error)
                            unread += 1
                    if hit:
                        tally["explained_by_named_act"] += 1
                        continue
                    tally["S3a"] += 1
                    fid = hashlib.sha1(json.dumps(["S3a", doc, key, e["id"]]).encode()).hexdigest()[:12]
                    out.append({"id": fid, "class": "S3a", "tier": "candidate", "doc": doc, "law": row["title"],
                                "at": {"seg": key[0], "art": key[1], "part": None, "point": None},
                                "claim": f"{key[1]} str. tekstas redakcijoje nuo {e['from']} skiriasi nuo ankstesnės ({prev[0]['from']}), bet pastabose nenurodytas joks naujas keičiantis aktas",
                                "quote": ch["new"][:600],
                                "evidence": {"edition_before": prev[0], "edition_after": e, "text_before": ch["old"][:600], "text_after": ch["new"][:600],
                                             "changed_places": ch["ops"], "acts_named": sorted(b["acts"])[-8:], "acts_checked": [nr for _, (_, nr) in named],
                                             "weak": ([] if named else ["no_linked_act_to_check"]) + (["named_acts_not_read"] if unread else [])},
                                "url": URL.format(doc) + "/" + e["id"]})
            prev = (e, cur, wording, links)
        tally["laws"] += 1
        return {"findings": out, "tally": dict(tally)}

    tally, out = collections.Counter(), []
    for n, row in enumerate(corpus):
        got = log.done.get(row["doc_id"]) or log.put(row["doc_id"], one(row))
        out += got["findings"]
        tally.update(got["tally"])
        if n % 25 == 24:
            print(f"{n + 1}/{len(corpus)} laws", file=sys.stderr, flush=True)
    tally["laws_taken_from_an_earlier_start"] = log.resumed
    with open(f"{out_dir}/consol.jsonl", "w", encoding="utf-8") as fo:
        for f in out:
            fo.write(json.dumps(f, ensure_ascii=False) + "\n")
    json.dump({"role": role, "tally": dict(tally), "acts": acts_report()}, open(f"{out_dir}/consol_metrics.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("acts:", acts_report(), file=sys.stderr)
    print(dict(sorted(tally.items())))


def acts_report():
    """What became of the adopted acts in this start (laws taken from an earlier start asked for none)."""
    return dict(_asked, linked_under_an_id_the_register_serves_no_text_for=len(_no_text), stopped_after_5_failures_in_a_row=_failed[0] >= 5)


def origin_one(f, law, data_dir):
    at = f["at"]
    us = [u for u in law["units"] if u["seg"] == at.get("seg", 0) and u["art"] == at["art"]]
    cand = [u for u in us if (u.get("part") or None) == (at.get("part") or None) and (u.get("point") or None) == (at.get("point") or None)] or us
    ref = f.get("ref") or (f.get("evidence") or {}).get("ref") or ""
    q = f.get("quote") or ""
    i = q.find(ref) if ref else -1
    needle = squash(q[max(0, i - 45): i + len(ref) + 45] if i >= 0 else q[:110])
    if len(needle) < 20 or not cand:
        return {"origin": "not_traceable"}
    docs, any_note, cur = {}, False, cand[0]
    while cur is not None:
        for n in cur["notes"]:
            any_note = True
            for x in n["acts"]:
                if x.get("doc"):
                    docs[x["doc"]] = (x.get("date") or "", x.get("nr") or "")
        cur = law["units"][cur["parent"]] if cur["parent"] is not None else None
    try:
        for d, (dt, nr) in sorted(docs.items(), key=lambda kv: kv[1], reverse=True)[:5]:
            if needle in act_text(d, data_dir):
                return {"origin": "in_amending_act", "act": nr, "act_date": dt, "act_doc": d}
        if needle in act_text(f["doc"], data_dir):
            return {"origin": "in_original_text"}
    except Exception as e:  # noqa: BLE001
        return {"origin": "acts_unavailable", "error": type(e).__name__}
    if law.get("new_wording"):
        return {"origin": "whole_law_reenacted_not_traced"}  # the act that re-enacted the whole law is not linked from the unit
    if not any_note:
        return {"origin": "not_in_original_text", "checked": 0}
    return {"origin": "not_in_linked_acts" if docs else "no_linked_act", "checked": len(docs)}


def origin(data_dir, out_dir, *paths):
    """For every finding inside a law: where does the sentence come from? Appends to <out_dir>/origin.jsonl."""
    cache, tally, n = {}, collections.Counter(), 0
    with open(f"{out_dir}/origin.jsonl", "w", encoding="utf-8") as fo:
        for p in paths:
            for line in open(p, encoding="utf-8"):
                f = json.loads(line)
                if f["class"] in ("S1", "S3a", "G1", "G2", "E1", "E2") or f.get("tier") == "info" or (f.get("at") or {}).get("art") in (None, "preambulė"):
                    continue
                if f["doc"] not in cache:
                    rp = store.page(data_dir, "raw", fname(f["doc"]) + ".html")
                    cache[f["doc"]] = P.parse(store.text(rp), f["doc"]) if store.has(rp) else None
                try:
                    o = origin_one(f, cache[f["doc"]], data_dir) if cache[f["doc"]] else {"origin": "law_not_local"}
                except Exception as e:  # noqa: BLE001
                    o = {"origin": "error", "error": type(e).__name__ + ": " + str(e)[:80]}
                tally[o["origin"]] += 1
                n += 1
                fo.write(json.dumps(dict(o, id=f["id"], **{"class": f["class"]}), ensure_ascii=False) + "\n")
    print(n, dict(tally))
    print("acts:", acts_report(), file=sys.stderr)


if __name__ == "__main__":
    {"undeclared": undeclared, "origin": origin}[sys.argv[1]](*sys.argv[2:])

"""History check: follow a finding through the earlier and later official editions of the laws involved.

usage: python -I run.py history <data_dir> <findings.jsonl> <out.jsonl> [strong|all]

For every finding it answers, from the official text of each edition (never from the current one alone):
  repealed target  -> was the reference already in the citing text the day before the repeal?
                      yes: broke_later      no: born_broken (first appears on/after the repeal date)
  missing target   -> did the target ever exist in an edition of the target law?
                      future edition: not_yet_in_force     earlier edition: removed_without_placeholder
                      none of the editions read: never_existed
Editions are cached with their SHA-256 like every other download.
"""
import datetime
import json
import os
import re
import sys
import urllib.error

from . import check as C
from . import refs as R
from . import store
from .fetch import BASE, _get, fname
from .parse import parse

MAX_SCAN = 100  # editions of a target law read per finding, newest first (in practice: all of them)


def editions(doc, data_dir):
    d = f"{data_dir}/editions/{fname(doc)}"
    os.makedirs(d, exist_ok=True)
    p = f"{d}/index.json"
    have = store.read_json(p)  # a list cut off by a shutdown counts as not there and is asked for again
    if have is not None:
        return have
    if os.environ.get("LTLAW_OFFLINE"):
        raise FileNotFoundError(p)
    page = _get(f"{BASE}/portal/lt/legalActEditions/{doc}").decode("utf-8", "replace")
    # some other page must not be recorded as "no editions"; the heading is the only sure sign: the page of a law
    # that was never consolidated does not carry the document id at all
    if "Suvestinių redakcijų sąrašas" not in page:
        raise ValueError(f"edition list of {doc}: the answer ({len(page)} characters) is not that page")
    rows = re.findall(r'<a href="/portal/lt/legalAct/' + re.escape(doc) + r'/([A-Za-z0-9_]+)"[^>]*>(.*?)</a>', page, flags=re.S)
    out = []
    for eid, t in rows:
        m = re.search(r"Suvestinė nuo (\d{4}-\d{2}-\d{2})", re.sub(r"<[^>]+>", "", t))
        if m and eid != "asr":
            out.append({"id": eid, "from": m.group(1)})
    out.sort(key=lambda e: e["from"])
    store.write_json(p, out)
    return out


_parsed = {}


def fetch_edition(doc, eid, data_dir):
    """Make sure the page of one edition is in the page store (download it if it is not); returns its path."""
    p = store.page(data_dir, "editions", fname(doc), f"{eid}.html")
    if not store.has(p):
        if os.environ.get("LTLAW_OFFLINE"):
            raise FileNotFoundError(p)
        try:
            raw = _get(f"{BASE}/rs/actualedition/{doc}/{eid}/")
        except urllib.error.HTTPError as e:
            if e.code != 404:
                raise
            from . import office  # no page for this edition: the register may offer it as a file only (office.py)
            office.edition_from_file(doc, eid, data_dir)
            return p
        if b"</html>" not in raw[-300:].lower():  # a cut-off or substituted answer is not an edition: keep nothing
            raise ValueError(f"edition {doc}/{eid}: the answer ({len(raw)} bytes) is not a whole page")
        # the site's own notice (maintenance, an error) is a whole page too; every edition is a Word export and carries these marks
        if b"MsoNormal" not in raw and b"WordSection" not in raw:
            raise ValueError(f"edition {doc}/{eid}: the answer ({len(raw)} bytes) is not the text of an edition")
        store.save(p, raw)
        store.note_sha(data_dir, fname(doc), eid, raw)
    return p


def edition_law(doc, eid, data_dir):
    if (doc, eid) not in _parsed:
        p = fetch_edition(doc, eid, data_dir)
        _parsed[(doc, eid)] = parse(store.text(p, "replace"), doc)
        if len(_parsed) > 40:
            _parsed.pop(next(iter(_parsed)))
    return _parsed[(doc, eid)]


def target_state(law, tgt):
    """alive | repealed | absent, for the target address in one edition."""
    if not law["segments"]:
        return "unreadable"
    seg = min(tgt["seg"], len(law["segments"]) - 1)
    st, a = C.art_status(law, seg, tgt["art"])
    if st != "ok":
        return "repealed" if st.startswith("repealed") else "absent"
    host = a
    if tgt.get("part"):
        st, p = C.child_status(law, a, "part", tgt["part"])
        if st != "ok":
            return "repealed" if st == "repealed" else "absent"
        host = p or a
    if tgt.get("point"):
        st, _ = C.child_status(law, host, "point", tgt["point"])
        if st != "ok":
            return "repealed" if st == "repealed" else "absent"
    return "alive"


def ref_present(law, at, ref, designator):
    """Is the same reference (same wording, same kind of designator) in the same article of this edition?"""
    for u in law["units"]:
        if u["art"] != at["art"] or not u["text"] or ref not in u["text"]:
            continue
        if any(x["raw"] == ref and x["kind"] == designator for x in R.extract(u["text"])):
            return True
    return False


def day_before(d):
    return (datetime.date.fromisoformat(d) - datetime.timedelta(days=1)).isoformat()


def check_one(f, data_dir, today):
    res = {"id": f["id"]}
    cit = editions(f["doc"], data_dir)
    if not cit:
        return dict(res, verdict="no_editions")
    repeal_date = f.get("repealed_from") or ""
    tgt, tdoc = f.get("tgt"), f["target_doc"]
    for e in [e for e in cit if e["from"] > today]:
        # an edition already published but not yet in force no longer has the reference: the legislator has fixed it
        if not ref_present(edition_law(f["doc"], e["id"], data_dir), f["at"], f["ref"], f["designator"]):
            res["reference_gone_from"] = e["from"]
            break
    if f["status"] == "missing" and tgt:
        ted = editions(tdoc, data_dir)
        last_seen = None
        future = [e for e in ted if e["from"] > today]
        for e in future:
            if target_state(edition_law(tdoc, e["id"], data_dir), tgt) == "alive":
                return dict(res, verdict="not_yet_in_force", in_force_from=e["from"])
        past = [e for e in ted if e["from"] <= today][::-1]
        for k, e in enumerate(past[1:MAX_SCAN + 1]):
            st = target_state(edition_law(tdoc, e["id"], data_dir), tgt)
            if st in ("alive", "repealed"):
                last_seen = (e, st, past[k]["from"])  # past[k] is the edition right after e
                break
        if last_seen is None:
            return dict(res, verdict="never_existed", editions_read=min(len(past) - 1, MAX_SCAN), editions_total=len(ted))
        repeal_date = last_seen[2]
        res.update(target_last_seen=last_seen[0]["from"], target_state_then=last_seen[1], removed_on=repeal_date)
    if not repeal_date:
        return dict(res, verdict="no_date")
    before = [e for e in cit if e["from"] < repeal_date]
    if before:
        prev = edition_law(f["doc"], before[-1]["id"], data_dir)
        if ref_present(prev, f["at"], f["ref"], f["designator"]):
            return dict(res, verdict="broke_later" if f["status"] != "missing" else "removed_without_placeholder",
                        broken_since=repeal_date, citing_edition_before=before[-1]["from"])
    for e in [e for e in cit if e["from"] >= repeal_date]:
        if ref_present(edition_law(f["doc"], e["id"], data_dir), f["at"], f["ref"], f["designator"]):
            return dict(res, verdict="born_broken", reference_first_seen=e["from"], target_gone_since=repeal_date)
    return dict(res, verdict="reference_not_traced", target_gone_since=repeal_date)


def main(data_dir, findings_path, out_path, which="strong"):
    today = datetime.date.today().isoformat()
    done = {}
    if os.path.exists(out_path):
        done = {json.loads(l)["id"]: json.loads(l) for l in open(out_path, encoding="utf-8")}
    fs = [json.loads(l) for l in open(findings_path, encoding="utf-8")]
    fs = [f for f in fs if f.get("class", "")[:1] in ("A", "C") and (which == "all" or f["tier"] == "strong")]
    with open(out_path, "a", encoding="utf-8") as out:
        for f in fs:
            if f["id"] in done:
                continue
            try:
                r = check_one(f, data_dir, today)
            except Exception as e:  # noqa: BLE001 - a failed history check is itself a recorded result
                r = {"id": f["id"], "verdict": "error", "error": f"{type(e).__name__}: {e}"[:200]}
            out.write(json.dumps(r, ensure_ascii=False) + "\n")
            out.flush()
    print("history checked:", len(fs))


if __name__ == "__main__":
    main(*sys.argv[1:5])

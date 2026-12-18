"""Probe: do acts below the level of a law point at law provisions that no longer exist?

Usage:  python -I ops/vertical_probe.py <copy_dir> <out_dir> [n_shards]

A feasibility probe, not a protocol run. It takes the acts found in the first n_shards shards of
the register copy (shards are in random-id order, so this is a random sample), keeps those in force,
not amending by title, issued by state institutions or municipalities, in the DEV half
(SHA-256(doc id) mod 2 == 0; the other half is left unread for a later protocol run), and reads
their current text: the open-ended consolidated edition when there is one, else the original text.

References to named laws are extracted and checked with the frozen tool's own functions
(ltlaw.refs.extract, ltlaw.check.check_ref) against the law trees of round 1, read-only.
Known limits: flat text (superscripts lost), one paragraph at a time (no carry-over of a law
named in an earlier paragraph), only laws of the round-1 corpus can be checked.
"""
import collections
import gzip
import hashlib
import json
import os
import re
import sqlite3
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ltlaw import check as C, flatcheck, refs as R, serious as S, store  # noqa: E402
from ltlaw.fetch import fname  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import flatlaw  # noqa: E402

BASIS = re.compile(r"^\W{0,12}(?:Vadovaudam|Įgyvendindam|Atsižvelgdam|Remdam|Vykdydam|Pagal\s+Lietuvos)", re.I)
NORM_TITLE = re.compile(r"patvirtinim|nuostat|taisykl|apraš|tvark|reglament|metodik|įkain|tarif|sąraš|form", re.I)

GROUPS = ("valstybės institucijų ir įstaigų teisės aktai", "savivaldybių teisės aktai")
LAW_KINDS = ("Įstatymas", "Konstitucija", "Kodeksas", "Statutas", "Konstitucinis įstatymas")
MENTION = re.compile(r"įstatym|kodeks|konstitucij|statut", re.I)


def dev(doc_id):
    return int(hashlib.sha256(doc_id.encode()).hexdigest(), 16) % 2 == 0


def read_lines(path, wanted):
    """wanted: {line_no: key} -> yields (key, row)"""
    with gzip.open(path, "rt", encoding="utf-8") as g:
        for i, ln in enumerate(g):
            if i in wanted:
                yield wanted[i], json.loads(ln)


def main():
    copy, out = sys.argv[1], sys.argv[2]
    n_shards = int(sys.argv[3]) if len(sys.argv) > 3 else 20
    sys.stdout.reconfigure(encoding="utf-8")
    os.makedirs(out, exist_ok=True)
    t0 = time.time()
    db = sqlite3.connect(os.path.join(copy, "index.sqlite"))
    shards = [f"part-{i:05d}.jsonl.gz" for i in range(n_shards)]
    q = ",".join("?" * len(shards))
    acts = {}
    for row in db.execute(f"""select dokumento_id, pavadinimas, rusis, dok_grupe, priemusi_inst, priimtas, atv_dok_nr, shard, line
                              from dok where shard in ({q}) and galioj_busena='galioja' and amending=0""", shards):
        d = dict(zip(("id", "title", "kind", "group", "issuer", "adopted", "nr", "shard", "line"), row))
        if d["group"] in GROUPS and d["kind"] not in LAW_KINDS and dev(d["id"]):
            acts[d["id"]] = d
    print("sampled acts:", len(acts), flush=True)
    # current text: open-ended consolidated edition if any
    by_shard = collections.defaultdict(dict)
    db.execute("create temp table want(id primary key)")
    db.executemany("insert into want values (?)", [(i,) for i in acts])
    for doc, shard, line, since in db.execute("""select dokumento_id, shard, line, galioja_nuo from suv
                                                where galioja_iki is null and text_len > 50 and dokumento_id in (select id from want)"""):
        by_shard[shard][line] = doc
        acts[doc]["edition_from"] = (since or "")[:10]
    texts = {}
    for shard, wanted in by_shard.items():
        for doc, r in read_lines(os.path.join(copy, "Suvestine", shard), wanted):
            texts[doc] = r.get("tekstas_lt") or ""
    print("with a current consolidated edition:", len(texts), f"({time.time() - t0:.0f} s)", flush=True)
    by_shard = collections.defaultdict(dict)
    for doc, d in acts.items():
        if doc not in texts:
            by_shard[d["shard"]][d["line"]] = doc
    for shard, wanted in by_shard.items():
        for doc, r in read_lines(os.path.join(copy, "Dokumentas", shard), wanted):
            texts[doc] = r.get("tekstas_lt") or ""
    print("texts read:", len(texts), f"({time.time() - t0:.0f} s)", flush=True)

    titles = C.Titles("data/titles.csv")
    cache = {}

    def get_law(doc):
        if doc not in cache:
            p = store.page("data", "raw", fname(doc) + ".html")
            cache[doc] = flatcheck.read(store.text(p), doc) if store.has(p) else None
        return cache[doc]

    tally = collections.Counter()
    laws = flatlaw.Laws(copy, keep=40)
    vp = os.path.join(os.path.dirname(out.rstrip("/\\")), "flatlaw_validation.json")
    clean = json.load(open(vp, encoding="utf-8")).get("disagreements_per_law", {}) if os.path.exists(vp) else {}
    out_f = open(os.path.join(out, "findings.jsonl"), "w", encoding="utf-8")
    drop_f = open(os.path.join(out, "dropped.jsonl"), "w", encoding="utf-8")
    acts_with_ref, acts_with_finding = set(), set()
    for n, (doc, d) in enumerate(acts.items()):
        text = texts.get(doc, "")
        tally["acts"] += 1
        tally["acts_" + d["group"].split()[0]] += 1
        if len(text) < 50:
            tally["acts_no_text"] += 1
            continue
        m = S.STOP_RE.search(text[:6000])
        cut = m.start() if m else 0
        tally["preamble_found"] += bool(m)
        meta = {"doc_id": doc, "title": f"{(d['issuer'] or '').splitlines()[0]} {d['adopted']} {(d['kind'] or '').lower()} Nr. {d['nr']}: {(d['title'] or '')[:140]}",
                "priimtas": d["adopted"], "flags": []}
        pos = 0
        for para in text.split("\n"):
            start, pos = pos, pos + len(para) + 1
            if len(para) < 25 or not MENTION.search(para):
                continue
            unit = {"i": 0, "kind": "part", "seg": 0, "art": "tekstas", "part": None, "point": None, "parent": None, "notes": [],
                    "text": para, "repealed": None, "implicit": False, "num": None}
            pseudo = {"units": [unit], "segments": [{"idx": 0}], "structure_ok": True, "flat_page": False}
            try:
                found = R.extract(para)
            except Exception:
                tally["extract_error"] += 1
                continue
            for r in found:
                if r["kind"] != "title":
                    continue
                tally["refs_to_named_law"] += 1
                acts_with_ref.add(doc)
                try:
                    outcome, fs = C.check_ref(r, pseudo, unit, meta, get_law, titles)
                except Exception as e:
                    tally["check_error_" + type(e).__name__] += 1
                    continue
                tally["outcome_" + outcome] += 1
                for f in fs:
                    place = "basis" if (start < cut or (start < 6000 and BASIS.match(para))) else "body"
                    t = f.get("tgt") or {}
                    now, tl = None, {}
                    if f.get("status") in ("missing", "repealed", "repealed_section") and t.get("art") and f.get("target_doc"):
                        a = (f["target_doc"], t["art"], t.get("part"), t.get("point"))
                        now, _, _ = laws.status_at(a[0], flatlaw.TODAY, *a[1:])
                        if now == "exists":  # the flat text of the law has it: a lost superscript or a reading difference
                            tally["dropped_exists_in_flat_text_now"] += 1
                            f.update(doc=doc, adopted=d["adopted"], url=f"https://www.e-tar.lt/portal/lt/legalAct/{doc}/asr")
                            drop_f.write(json.dumps(f, ensure_ascii=False) + "\n")
                            continue
                        tl = laws.timeline(a[0], d["adopted"] or "", *a[1:])
                    then = tl.get("then")
                    living = "edition_from" in d
                    f.update(place=place, group=d["group"], issuer=d["issuer"], act_kind=d["kind"], adopted=d["adopted"],
                             living=living, norm_title=bool(NORM_TITLE.search(d["title"] or "")),
                             text_source="suvestine" if living else "pirminis", edition_from=d.get("edition_from"),
                             flat_now=now, then=then, then_text=tl.get("text"), then_text_from=tl.get("text_from"),
                             then_sane=tl.get("sane"), then_shape=tl.get("shape"), status_on_day=tl.get("status_on_day"),
                             gone_since=tl.get("gone_since"), law_sane_share=tl.get("sane_share"),
                             law_flat_reliable=clean.get(f.get("target_doc")) == 0,
                             url=f"https://www.e-tar.lt/portal/lt/legalAct/{doc}/asr")
                    tally[f"finding_{f.get('status')}_{place}"] += 1
                    if then:
                        tally[f"then_{then}_{place}_{'living' if living else 'never_amended'}"] += 1
                    tally["finding_class_" + str(f.get("class"))] += 1
                    acts_with_finding.add(doc)
                    out_f.write(json.dumps(f, ensure_ascii=False) + "\n")
        if n % 500 == 499:
            print(n + 1, "acts,", tally["refs_to_named_law"], "refs,", len(acts_with_finding), "acts with a finding,",
                  len(cache), "laws loaded", f"({time.time() - t0:.0f} s)", flush=True)
    out_f.close()
    drop_f.close()
    tally["acts_with_ref_to_named_law"] = len(acts_with_ref)
    tally["acts_with_finding"] = len(acts_with_finding)
    res = {"copy": copy, "n_shards": n_shards, "seconds": round(time.time() - t0), "tally": dict(sorted(tally.items()))}
    with open(os.path.join(out, "tally.json"), "w", encoding="utf-8") as f:
        json.dump(res, f, ensure_ascii=False, indent=1)
    for k, v in sorted(tally.items()):
        print(f"{v:8d}  {k}")


if __name__ == "__main__":
    main()

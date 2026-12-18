"""Do acts below the level of a law point at law provisions that are not there,
and were those provisions there on the day the act was adopted?

Usage:
    python -I ops/vertical_run.py run <copy_dir> <out_dir> [--part dev|test1] [--no-seimas] [--max-units N]
    python -I ops/vertical_run.py merge <out_dir> [<copy_dir>]

Population: acts of the register copy that are in force, not amending by title, issued by state
institutions or municipalities, not of law level, in one part of the split by SHA-256(doc id):
dev (mod 2 == 0, the tuning half), test1 (mod 4 == 1, the protocol run of PROTOCOL-2.md) or
test2 (mod 4 == 3, kept unread; this script refuses it). The default is dev. A test1 run leaves out
acts of the Seimas and starts only if ops/freeze2.py finds the frozen files unchanged.
Current text = the open-ended consolidated edition when there is one, else the original text.

References to named laws are extracted and checked with the frozen tool's own functions
(ltlaw.refs.extract, ltlaw.check.check_ref) against the round-1 law trees, read-only. Every flagged
place is then looked up in the index of law provisions over all stored editions (ops/flatlaw.py index).

Safe to kill: one work unit = one shard of the copy; a finished unit leaves parts/<unit>.json (written
last) next to its .findings / .dropped / .acts files, and is skipped on the next start. A file named
STOP in <out_dir> stops the run after the current unit.

Outside the round-1 frozen tool; changes none of its rules.
"""
import collections
import functools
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

GROUPS = ("valstybės institucijų ir įstaigų teisės aktai", "savivaldybių teisės aktai")
LAW_KINDS = ("Įstatymas", "Konstitucija", "Kodeksas", "Statutas", "Konstitucinis įstatymas")
MENTION = re.compile(r"įstatym|kodeks|konstitucij|statut", re.I)
BASIS = re.compile(r"^\W{0,12}(?:Vadovaudam|Įgyvendindam|Atsižvelgdam|Remdam|Vykdydam|Pagal\s+Lietuvos)", re.I)
BODY_BASIS = re.compile(r"parengt\w*\s+(?:vadovaujantis|pagal|įgyvendinant)|^\W{0,12}[\d.]*\s*Vadovaujantis", re.I)
NORM_TITLE = re.compile(r"patvirtinim|nuostat|taisykl|apraš|tvark|reglament|metodik|įkain|tarif|sąraš|form", re.I)
SOFT = re.compile(r"[ \t ]*\r\n?[ \t ]*")
FLAGGED = ("missing", "repealed", "repealed_section")


PARTS = ("dev", "test1", "test2")  # test2 is the reserve: read once, and only by a frozen version
SEIMAS = "Lietuvos Respublikos Seimas"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def part_of(doc_id):
    h = int(hashlib.sha256(doc_id.encode()).hexdigest(), 16)
    return "dev" if h % 2 == 0 else "test1" if h % 4 == 1 else "test2"


def first_issuer(s):
    return (s or "").splitlines()[0][:80] if s else None


def unwrap(text):
    """Older texts wrap lines with CR LF inside a paragraph; join them, unless CR LF is the only paragraph break."""
    if "\r" not in text:
        return text
    joined = SOFT.sub(" ", text)
    return joined if joined.count("\n") * 2000 >= len(joined) else text.replace("\r", "")


@functools.lru_cache(maxsize=80)
def get_law(doc):
    p = store.page("data", "raw", fname(doc) + ".html")
    return flatcheck.read(store.text(p), doc) if store.has(p) else None


def check_act(doc, d, text, ix, titles, reliable, out):
    """Appends to out['findings'], out['dropped'], out['acts']; counts in out['tally']."""
    tally = out["tally"]
    tally["acts"] += 1
    tally["acts_" + d["group"].split()[0]] += 1
    row = {"doc": doc, "group": d["group"].split()[0], "kind": d["kind"], "issuer": first_issuer(d["issuer"]),
           "adopted": d["adopted"], "n_editions": d.get("n_editions", 0), "edition_from": d.get("edition_from"),
           "chars": len(text), "refs": 0, "checked": 0, "flagged": 0, "dropped": 0}
    out["acts"].append(row)
    if len(text) < 50:
        tally["acts_no_text"] += 1
        return
    text = unwrap(text)
    m = S.STOP_RE.search(text[:6000])
    cut = m.start() if m else 0
    tally["operative_word_found"] += bool(m)
    meta = {"doc_id": doc, "priimtas": d["adopted"], "flags": [],
            "title": f"{row['issuer'] or ''} {d['adopted']} {(d['kind'] or '').lower()} Nr. {d['nr']}: {(d['title'] or '')[:140]}"}
    url = f"https://www.e-tar.lt/portal/lt/legalAct/{doc}/asr"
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
            row["refs"] += 1
            try:
                outcome, fs = C.check_ref(r, pseudo, unit, meta, get_law, titles)
            except Exception as e:
                tally["check_error_" + type(e).__name__] += 1
                continue
            tally["outcome_" + outcome] += 1
            row["checked"] += outcome == "checked"
            for f in fs:
                if start < cut or (start < 6000 and BASIS.match(para)):
                    place = "basis"
                elif BODY_BASIS.search(para[:220]):
                    place = "body_basis"
                else:
                    place = "body"
                t = f.get("tgt") or {}
                now, tl = None, {}
                f.update(doc=doc, adopted=d["adopted"], url=url)
                if f.get("status") in FLAGGED and t.get("art") and f.get("target_doc"):
                    a = (f["target_doc"], t["art"], t.get("part"), t.get("point"))
                    now = ix.status_at(a[0], flatlaw.TODAY, *a[1:])
                    if now == "exists":  # the flat text of the law has it: a lost superscript or a reading difference
                        tally["dropped_exists_in_flat_text_now"] += 1
                        row["dropped"] += 1
                        out["dropped"].append(f)
                        continue
                    tl = ix.timeline(a[0], d["adopted"] or "", *a[1:])
                    if a[2] is not None and flatlaw.flat(a[2]) == "1":
                        f["first_part_unnumbered"] = any(ix.first_unnumbered(a[0], ix.at(a[0], day), a[1])
                                                         for day in (flatlaw.TODAY, d["adopted"] or ""))
                f.update(place=place, group=row["group"], issuer=row["issuer"], act_kind=d["kind"], act_title=(d["title"] or "")[:200],
                         act_nr=d["nr"], n_editions=row["n_editions"], edition_from=row["edition_from"],
                         norm_title=bool(NORM_TITLE.search(d["title"] or "")), flat_now=now, then=tl.get("then"), hint=tl.get("hint"),
                         then_text=tl.get("text"), then_text_from=tl.get("text_from"), then_sane=tl.get("sane"),
                         then_shape=tl.get("shape"), status_on_day=tl.get("status_on_day"), gone_since=tl.get("gone_since"),
                         law_editions=tl.get("editions"), law_last_edition_from=tl.get("last_edition_from"),
                         law_flat_reliable=reliable.get(f.get("target_doc")) == 0)
                row["flagged"] += 1
                tally[f"finding_{f.get('status')}_{place}"] += 1
                if tl.get("then"):
                    tally[f"then_{tl['then']}_{place}_{'amended' if row['n_editions'] >= 2 else 'one_text'}"] += 1
                out["findings"].append(f)
    tally["acts_with_ref_to_named_law"] += row["refs"] > 0
    tally["acts_with_flag"] += row["flagged"] > 0
    tally["refs_to_named_law"] += row["refs"]


def plan(copy, part="dev", seimas=True):
    assert part in PARTS, part
    db = sqlite3.connect(os.path.join(copy, "index.sqlite"))
    acts = {}
    for row in db.execute("""select dokumento_id, pavadinimas, rusis, dok_grupe, priemusi_inst, priimtas, atv_dok_nr, shard, line
                             from dok where galioj_busena='galioja' and amending=0"""):
        d = dict(zip(("id", "title", "kind", "group", "issuer", "adopted", "nr", "shard", "line"), row))
        if d["group"] in GROUPS and d["kind"] not in LAW_KINDS and part_of(d["id"]) == part:
            if not seimas and (first_issuer(d["issuer"]) or "").strip() == SEIMAS:
                continue
            d["adopted"] = (d["adopted"] or "")[:10]
            acts[d["id"]] = d
    for doc, n in db.execute("select dokumento_id, count(*) from suv group by dokumento_id"):
        if doc in acts:
            acts[doc]["n_editions"] = n
    cur = {}
    for doc, shard, line, since in db.execute("select dokumento_id, shard, line, galioja_nuo from suv where galioja_iki is null and text_len > 50"):
        if doc in acts and (doc not in cur or (since or "") > cur[doc][2]):
            cur[doc] = (shard, line, since or "")
    units = collections.defaultdict(dict)
    for doc, d in acts.items():
        if doc in cur:
            d["edition_from"] = cur[doc][2][:10]
            units[("Suvestine", cur[doc][0])][cur[doc][1]] = doc
        else:
            units[("Dokumentas", d["shard"])][d["line"]] = doc
    return acts, dict(sorted(units.items(), key=lambda kv: (kv[0][0] != "Suvestine", kv[0][1])))


def write(path, rows):
    with open(path + ".tmp", "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    os.replace(path + ".tmp", path)


def run(copy, out, max_units=None, part="dev", seimas=True):
    frozen = None
    if part != "dev":
        seimas = False
        import freeze3
        frozen = freeze3.check(copy)  # stops the program if a frozen file has changed
    parts = os.path.join(out, "parts")
    os.makedirs(parts, exist_ok=True)
    man = os.path.join(out, "run.json")
    this = {"part": part, "seimas": seimas, "frozen": frozen}
    if os.path.exists(man):
        old = json.load(open(man, encoding="utf-8"))
        if {k: old.get(k) for k in this} != this:
            sys.exit(f"{out} holds another run: {old}")
    else:
        with open(man, "w", encoding="utf-8") as f:
            json.dump(dict(this, copy=os.path.basename(os.path.normpath(copy)), started=time.strftime("%Y-%m-%dT%H:%M:%S"),
                           python=sys.version.split()[0]), f, ensure_ascii=False, indent=1)
    for fn in os.listdir(parts):
        if fn.endswith(".tmp"):
            os.remove(os.path.join(parts, fn))
    t0 = time.time()
    flatlaw.pin_today(copy)
    acts, units = plan(copy, part, seimas)
    todo = [(k, v) for k, v in units.items() if not os.path.exists(os.path.join(parts, f"{k[0][0]}-{k[1][:10]}.json"))]
    print(f"acts {len(acts)}; units {len(units)}, to do {len(todo)}; plan {time.time() - t0:.0f} s", flush=True)
    ix = flatlaw.Index(copy)
    titles = C.Titles("data/titles.csv")
    vp = os.path.join(ROOT, "out", "register-01", "flatlaw_validation.json")
    if not os.path.exists(vp):
        sys.exit("no " + vp)
    reliable = json.load(open(vp, encoding="utf-8")).get("disagreements_per_law", {}) if os.path.exists(vp) else {}
    t1, n_acts = time.time(), 0
    for k, ((table, shard), wanted) in enumerate(todo):
        if os.path.exists(os.path.join(out, "STOP")) or (max_units is not None and k >= max_units):
            print("stopped before unit", k + 1, flush=True)
            break
        res = {"findings": [], "dropped": [], "acts": [], "tally": collections.Counter()}
        with gzip.open(os.path.join(copy, table, shard), "rt", encoding="utf-8") as g:
            for i, ln in enumerate(g):
                if i in wanted:
                    doc = wanted[i]
                    try:
                        check_act(doc, acts[doc], json.loads(ln).get("tekstas_lt") or "", ix, titles, reliable, res)
                    except Exception as e:  # one bad act must not stop the run
                        res["tally"]["act_error_" + type(e).__name__] += 1
        base = os.path.join(parts, f"{table[0]}-{shard[:10]}")
        for name in ("findings", "dropped", "acts"):
            write(f"{base}.{name}.jsonl", res[name])
        with open(base + ".json.tmp", "w", encoding="utf-8") as f:
            json.dump({"unit": [table, shard], "acts": len(wanted), "tally": dict(res["tally"])}, f, ensure_ascii=False)
        os.replace(base + ".json.tmp", base + ".json")
        n_acts += len(wanted)
        if k % 10 == 9 or k + 1 == len(todo):
            el = time.time() - t1
            left = sum(len(v) for _, v in todo[k + 1:])
            print(f"unit {k + 1}/{len(todo)}  acts {n_acts}  {el:.0f} s  about {left * el / max(1, n_acts) / 60:.0f} min left", flush=True)
    print(f"done in {time.time() - t0:.0f} s", flush=True)


def retime(ix, f):
    """Put the finding on the law's time axis again (after the edition index was corrected)."""
    t = f.get("tgt") or {}
    if not (f.get("status") in FLAGGED and t.get("art") and f.get("target_doc")):
        return
    tl = ix.timeline(f["target_doc"], f.get("adopted") or "", t["art"], t.get("part"), t.get("point"))
    f.update(then=tl.get("then"), hint=tl.get("hint"), then_text=tl.get("text"), then_text_from=tl.get("text_from"),
             then_sane=tl.get("sane"), then_shape=tl.get("shape"), status_on_day=tl.get("status_on_day"),
             gone_since=tl.get("gone_since"), first_seen=tl.get("first_seen"), law_editions=tl.get("editions"),
             law_last_edition_from=tl.get("last_edition_from"))


def merge(out, copy=None):
    parts = os.path.join(out, "parts")
    tally, units, n = collections.Counter(), 0, 0
    ix = flatlaw.Index(copy) if copy else None
    if copy:
        flatlaw.pin_today(copy)
    files = {name: open(os.path.join(out, name + ".jsonl"), "w", encoding="utf-8") for name in ("findings", "dropped", "acts")}
    for fn in sorted(os.listdir(parts)):
        if not fn.endswith(".json"):
            continue
        j = json.load(open(os.path.join(parts, fn), encoding="utf-8"))
        tally.update(j["tally"])
        units += 1
        n += j["acts"]
        for name, f in files.items():
            with open(os.path.join(parts, fn[:-5] + f".{name}.jsonl"), encoding="utf-8") as g:
                if ix and name == "findings":
                    for ln in g:
                        d = json.loads(ln)
                        retime(ix, d)
                        f.write(json.dumps(d, ensure_ascii=False) + "\n")
                        if d.get("then"):
                            tally[f"retimed_{d['then']}_{d['place']}_{'amended' if (d.get('n_editions') or 0) >= 2 else 'one_text'}"] += 1
                else:
                    f.write(g.read())
    for f in files.values():
        f.close()
    with open(os.path.join(out, "tally.json"), "w", encoding="utf-8") as f:
        json.dump({"units": units, "acts_planned_in_units": n, "tally": dict(sorted(tally.items()))}, f, ensure_ascii=False, indent=1)
    print("units", units, "acts", n)
    for k, v in sorted(tally.items()):
        print(f"{v:8d}  {k}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if sys.argv[1] == "run":
        mx = int(sys.argv[sys.argv.index("--max-units") + 1]) if "--max-units" in sys.argv else None
        pt = sys.argv[sys.argv.index("--part") + 1] if "--part" in sys.argv else "dev"
        if pt not in PARTS:
            sys.exit("part must be one of " + ", ".join(PARTS))
        run(sys.argv[2], sys.argv[3], mx, pt, "--no-seimas" not in sys.argv)
    elif sys.argv[1] == "merge":
        merge(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)

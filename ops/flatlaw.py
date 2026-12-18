"""Does a provision exist in the flat text of a law, in the edition valid on a given day?

Works on the register open-data copy (ops/fetch_register.py), where texts are plain and
superscripts are lost ("140^8 straipsnis" is printed "1408 straipsnis", sometimes "140(8)").
Numbers are therefore compared in a flattened form on both sides.

Commands:
    python -I ops/flatlaw.py store <copy_dir>             write <copy_dir>/laws/<doc>.jsonl.gz: all editions of every law in data/titles.csv
    python -I ops/flatlaw.py validate <copy_dir> <out>    compare with the round-1 law trees (frozen tool, read-only)
    python -I ops/flatlaw.py index <copy_dir>             write <copy_dir>/laws.sqlite: every provision x every stored text (resumable)
    python -I ops/flatlaw.py editions <copy_dir>          how many stored texts pass the heading sanity check

Outside the frozen tool; changes none of its rules.
"""
import collections
import csv
import gzip
import json
import os
import random
import re
import sqlite3
import sys
import time

WS = r"[ \t ]"
NUM = r"\d+(?:\.\d+)?(?:\(\d+\))?"
HDR = re.compile(rf"^{WS}*({NUM}){WS}+straipsnis\b[. \t ]*(.*)$", re.M)
PART = re.compile(rf"^{WS}*(\d+(?:\(\d+\))?)\.{WS}+(\S.*)$", re.M)
POINT = re.compile(rf"^{WS}*(\d+(?:\(\d+\))?)\){WS}*(\S.*)$", re.M)
GONE = re.compile(r"^\W*(?:neteko|netenka)\s+galios", re.I)
TODAY = time.strftime("%Y-%m-%d")


def pin_today(copy):
    """'Now' is the day of the register copy (its folder name carries the date), not the day a script happens to run."""
    global TODAY
    m = re.search(r"\d{4}-\d{2}-\d{2}", os.path.basename(os.path.normpath(copy)))
    if m:
        TODAY = m.group(0)
    return TODAY


HEADLIKE = re.compile(r"\bstraipsnis\.[ \t\u00a0]+[A-ZĄČĘĖĮŠŲŪŽ]")


def norm(text):
    """Older editions wrap lines with CR LF inside a paragraph ('17\r\nstraipsnis. ...'); join them."""
    if "\r" not in text:
        return text
    joined = re.sub(r"[ \t\u00a0]*\r\n?[ \t\u00a0]*", " ", text)
    plain = text.replace("\r", "")
    return joined if len(HDR.findall(joined)) >= len(HDR.findall(plain)) else plain


def sane(text, arts):
    """Were nearly all heading-like places ('N straipsnis. Title') recognised as article headings?"""
    return len(arts) >= 1 and len(arts) >= 0.9 * len(HEADLIKE.findall(text))


def shape(text, art, arts):
    """-> (parts, points) counted in the article, or None if the article is not there."""
    for num, _, a, b in arts:
        if num == flat(art):
            return len(PART.findall(text[a:b])), len(POINT.findall(text[a:b]))
    return None


NOTE = re.compile(r"^[ \t\u00a0]*(?:(?:Straipsnio|Punkto|Dalies|Skyriaus|Skirsnio|Įstatymo|Kodekso|Priedo|Preambulės)"
                  r"[^\n]{0,40}(?:pakeitimai|pakeitimas|redakcija)|Papildyta[^\n]{0,40}|Neteko galios nuo \d{4}-\d\d-\d\d|Pakeitimai)"
                  r"\s*:?\s*$", re.M)


def original_is_copy(text):
    """For many laws the register gives the present consolidated text in place of the text as adopted.
    Such a text carries amendment notes; it may answer for today, not for the day of adoption."""
    return bool(NOTE.search(text))


def flat(n):
    """'140^8' -> '1408', '101(1)' -> '1011', '3.276' stays."""
    return re.sub(r"[\^()]", "", str(n))


def articles(text):
    hs = list(HDR.finditer(text))
    return [(flat(m.group(1)), m.group(2).strip(), m.end(), hs[i + 1].start() if i + 1 < len(hs) else len(text))
            for i, m in enumerate(hs)]


def _best(states):
    for s in ("exists", "repealed"):
        if s in states:
            return s
    return "missing"


def _lines(rx, block, num):
    ms = list(rx.finditer(block))
    return ms, [i for i, m in enumerate(ms) if flat(m.group(1)) == num]


def status(text, art, part=None, point=None, arts=None):
    """-> 'exists' | 'repealed' | 'missing' for the provision in this text."""
    arts = articles(text) if arts is None else arts
    out = []
    for num, title, a, b in arts:
        if num != flat(art):
            continue
        block = text[a:b]
        if GONE.match(title) or (not title and GONE.match(block.strip()[:60])):
            out.append("repealed")
            continue
        if part is None and point is None:
            out.append("exists")
            continue
        parts, hit = _lines(PART, block, flat(part) if part is not None else "1")
        if part is not None:
            if not parts:
                if flat(part) != "1":
                    out.append("missing")
                    continue
                pblock = block
            elif not hit:
                out.append("missing")
                continue
            else:
                i = hit[0]
                if GONE.match(parts[i].group(2)):
                    out.append("repealed")
                    continue
                pblock = block[parts[i].start(): parts[i + 1].start() if i + 1 < len(parts) else len(block)]
        else:
            pblock = block
        if point is None:
            out.append("exists")
            continue
        points, hit = _lines(POINT, pblock, flat(point))
        if not hit:
            out.append("missing")
        elif GONE.match(points[hit[0]].group(2)):
            out.append("repealed")
        else:
            out.append("exists")
    return _best(out)


def units(text, arts=None):
    """All provisions of a text -> {(art, part, point): 'e' | 'r'} (exists / repealed), in the same sense as status():
    (art, None, None) the article; (art, p, None) a numbered part; (art, p, q) a point inside that part;
    (art, None, q) a point anywhere in the article; an article without numbered parts also answers as part '1'."""
    arts = articles(text) if arts is None else arts
    out = {}

    def put(key, st):
        if out.get(key) != "e":
            out[key] = st

    for num, title, a, b in arts:
        block = text[a:b]
        if GONE.match(title) or (not title and GONE.match(block.strip()[:60])):
            put((num, None, None), "r")
            continue
        put((num, None, None), "e")
        for m in POINT.finditer(block):
            put((num, None, flat(m.group(1))), "r" if GONE.match(m.group(2)) else "e")
        parts = list(PART.finditer(block))
        if not parts:
            put((num, "1", None), "e")
            for m in POINT.finditer(block):
                put((num, "1", flat(m.group(1))), "r" if GONE.match(m.group(2)) else "e")
            continue
        for i, m in enumerate(parts):
            p = flat(m.group(1))
            if GONE.match(m.group(2)):
                put((num, p, None), "r")
                continue
            put((num, p, None), "e")
            seg = block[m.start(): parts[i + 1].start() if i + 1 < len(parts) else len(block)]
            for q in POINT.finditer(seg):
                put((num, p, flat(q.group(1))), "r" if GONE.match(q.group(2)) else "e")
    return out


def build_index(copy):
    """<copy>/laws.sqlite: for every provision that ever existed in a law, one status letter per stored text
    ('e' exists, 'r' repealed, 'm' missing), in the order of table ed. Resumable: one law per transaction."""
    laws = Laws(copy, keep=1)
    db = sqlite3.connect(os.path.join(copy, "laws.sqlite"))
    db.executescript("""create table if not exists ed(doc text, idx int, kind text, d_from text, d_to text, sane int, n_arts int,
                                                      primary key (doc, idx));
                        create table if not exists prov(doc text, art text, part text, point text, vec text,
                                                        primary key (doc, art, part, point)) without rowid;
                        create table if not exists done(doc text primary key);""")
    have = {r[0] for r in db.execute("select doc from done")}
    t0 = time.time()
    files = sorted(os.listdir(laws.dir))
    for k, fn in enumerate(files):
        stem = fn[:-len(".jsonl.gz")]
        doc = stem.replace("_", ".") if stem.startswith("TAR_") else stem
        if doc in have:
            continue
        eds = laws.editions(doc)
        vec = collections.defaultdict(lambda: ["m"] * len(eds))
        rows = []
        for i, e in enumerate(eds):
            arts = articles(e["text"])
            rows.append((doc, i, e["kind"], e["from"], e["to"], int(sane(e["text"], arts)), len(arts)))
            for key, st in units(e["text"], arts).items():
                vec[key][i] = st
        with db:
            db.execute("delete from ed where doc = ?", (doc,))
            db.execute("delete from prov where doc = ?", (doc,))
            db.executemany("insert into ed values (?,?,?,?,?,?,?)", rows)
            db.executemany("insert into prov values (?,?,?,?,?)",
                           [(doc, a, p or "", q or "", "".join(v)) for (a, p, q), v in vec.items()])
            db.execute("insert into done values (?)", (doc,))
        if k % 50 == 49:
            print(k + 1, "of", len(files), f"{time.time() - t0:.0f} s", flush=True)
    print("laws", db.execute("select count(*) from done").fetchone()[0], "texts", db.execute("select count(*) from ed").fetchone()[0],
          "provisions", db.execute("select count(*) from prov").fetchone()[0], f"{time.time() - t0:.0f} s")


def mark_originals(copy):
    """Table copy_orig in <copy>/laws.sqlite: laws whose stored original text is a copy of a consolidated text."""
    laws = Laws(copy, keep=1)
    db = sqlite3.connect(os.path.join(copy, "laws.sqlite"))
    rows = []
    for doc, in db.execute("select doc from done").fetchall():
        for e in laws.editions(doc):
            if e["kind"] == "pirminis" and original_is_copy(e["text"]):
                rows.append((doc,))
                break
    with db:
        db.execute("create table if not exists copy_orig(doc text primary key)")
        db.execute("delete from copy_orig")
        db.executemany("insert into copy_orig values (?)", rows)
    print("laws", db.execute("select count(*) from done").fetchone()[0], "original text is a consolidated copy:", len(rows))


class Index:
    """Lookups in <copy>/laws.sqlite (made by `index`); no law text is read."""

    WORD = {"e": "exists", "r": "repealed", "m": "missing"}

    def __init__(self, copy):
        self.db = sqlite3.connect(os.path.join(copy, "laws.sqlite"))
        self.eds = {}
        self.memo = {}
        has = self.db.execute("select 1 from sqlite_master where name = 'copy_orig'").fetchone()
        self.copy_orig = {r[0] for r in self.db.execute("select doc from copy_orig")} if has else set()

    def editions(self, doc):
        if doc not in self.eds:
            self.eds[doc] = self.db.execute("select kind, d_from, d_to, sane from ed where doc = ? order by idx", (doc,)).fetchall()
        return self.eds[doc]

    def vec(self, doc, art, part=None, point=None):
        key = (doc, flat(art), flat(part) if part is not None else "", flat(point) if point is not None else "")
        if key not in self.memo:
            if len(self.memo) > 200000:
                self.memo.clear()
            r = self.db.execute("select vec from prov where doc = ? and art = ? and part = ? and point = ?", key).fetchone()
            self.memo[key] = r[0] if r else "m" * len(self.editions(doc))
        return self.memo[key]

    def at(self, doc, day):
        """Index of the text valid on `day`: the latest consolidated edition started by then, else the original text.
        An original that is a consolidated copy answers for today only; None if there is no text for the day."""
        best = None
        for i, (kind, d_from, _, _) in enumerate(self.editions(doc)):
            if kind == "suvestine" and d_from and d_from <= day:
                best = i
        if best is None:
            for i, (kind, d_from, _, _) in enumerate(self.editions(doc)):
                if kind == "pirminis" and d_from <= day and (doc not in self.copy_orig or day >= TODAY):
                    return i
        return best

    def status_at(self, doc, day, art, part=None, point=None):
        i = self.at(doc, day)
        return None if i is None else self.WORD[self.vec(doc, art, part, point)[i]]

    def shape(self, doc, i, art):
        """-> [numbered parts, points] that exist in the article in text i, or None if the article is not there."""
        rows = self.db.execute("select part, point, vec from prov where doc = ? and art = ?", (doc, flat(art))).fetchall()
        here = [(p, q) for p, q, v in rows if v[i] != "m"]
        if ("", "") not in here:
            return None
        implicit = not any(p and not q and p != "1" for p, q in here) and len({q for p, q in here if p == "1" and q}) == len({q for p, q in here if not p and q})
        parts = {p for p, q in here if p and not q}
        return [0 if implicit and parts == {"1"} else len(parts), len({q for p, q in here if not p and q})]

    def first_unnumbered(self, doc, i, art):
        """Text i has numbered parts in the article but no part 1: its first paragraph stands without a number and IS part 1."""
        if i is None:
            return False
        rows = self.db.execute("select part, vec from prov where doc = ? and art = ? and point = ''", (doc, flat(art))).fetchall()
        here = {p for p, v in rows if v[i] != "m"}
        return "" in here and len(here) > 1 and "1" not in here

    def timeline(self, doc, day, art, part=None, point=None):
        """then: on_day | before_and_after | after_only | before_only | no_edition | no_text_for_day"""
        i = self.at(doc, day)
        eds, v = self.editions(doc), self.vec(doc, art, part, point)
        real = [not (e[0] == "pirminis" and doc in self.copy_orig) for e in eds]
        if i is None:
            res = {"then": "no_text_for_day", "editions": len(eds), "last_edition_from": max([(e[1] or "") for e in eds] or [""])}
            later = [e[1] for j, e in enumerate(eds) if e[0] == "suvestine" and v[j] == "e"]
            if later:  # the law's history starts later than the day; the provision is in a later edition
                res["first_seen"] = min(later)
            return res
        res = {"text": eds[i][0], "text_from": eds[i][1], "sane": bool(eds[i][3]), "status_on_day": self.WORD[v[i]],
               "editions": len(eds), "last_edition_from": max((e[1] or "") for e in eds)}
        if v[i] == "e":
            res["then"] = "on_day"
        else:
            before = any(v[j] == "e" and real[j] and eds[j][1] <= day for j in range(len(eds)) if j != i)
            after = any(v[j] == "e" and eds[j][0] == "suvestine" and eds[j][1] > day for j in range(len(eds)))
            res["then"] = ("before_and_after" if before and after else "after_only" if after else
                           "before_only" if before else "no_edition")
            res["shape"] = self.shape(doc, i, art)
            if part is not None and point is None and res["shape"] and self.vec(doc, art, None, part)[i] == "e":
                res["hint"] = "unit_mixup" if res["shape"][0] == 0 else "point_with_that_number_exists"
            elif part is not None and res["shape"] == [0, 0]:
                res["hint"] = "unnumbered_parts"
        if res["then"] in ("on_day", "before_and_after", "after_only"):
            gone = None
            for j, e in enumerate(eds):
                if e[0] != "suvestine":
                    continue
                if v[j] == "e":
                    gone = None
                elif gone is None:
                    gone = e[1]
            res["gone_since"] = gone
        return res


class Laws:
    """Editions of laws from <copy>/laws/<doc>.jsonl.gz (made by `store`)."""

    def __init__(self, copy, keep=24):
        self.dir = os.path.join(copy, "laws")
        self.keep = keep
        self.cache = collections.OrderedDict()

    def editions(self, doc):
        """-> list of dicts {from, to, text, arts}, oldest first; the original text comes first with from = adoption date."""
        if doc in self.cache:
            self.cache.move_to_end(doc)
            return self.cache[doc]
        p = os.path.join(self.dir, doc.replace(".", "_") + ".jsonl.gz")
        eds = []
        if os.path.exists(p):
            with gzip.open(p, "rt", encoding="utf-8") as g:
                eds = [json.loads(ln) for ln in g]
            for e in eds:
                e["text"] = norm(e["text"])
        self.cache[doc] = eds
        if len(self.cache) > self.keep:
            self.cache.popitem(last=False)
        return eds

    def at(self, doc, day):
        """Text valid on `day` (YYYY-MM-DD): the latest consolidated edition that started by then,
        else the original text; None if the law did not exist yet."""
        eds = self.editions(doc)
        suv = [e for e in eds if e["kind"] == "suvestine" and e["from"] and e["from"] <= day]
        if suv:
            return suv[-1]
        orig = [e for e in eds if e["kind"] == "pirminis" and e["from"] <= day
                and (day >= TODAY or not original_is_copy(e["text"]))]
        return orig[0] if orig else None

    def _st(self, e, art, part, point):
        if "arts" not in e:
            e["arts"] = articles(e["text"])
            e["sane"] = sane(e["text"], e["arts"])
        return status(e["text"], art, part, point, e["arts"])

    def status_at(self, doc, day, art, part=None, point=None):
        """-> (status, start of the text used, kind of that text) for the text valid on `day`."""
        e = self.at(doc, day)
        if e is None:
            return None, None, None
        return self._st(e, art, part, point), e["from"], e["kind"]

    def timeline(self, doc, day, art, part=None, point=None):
        """Where the provision exists on the law's own time axis, relative to `day`.
        then: on_day | before_and_after | after_only | before_only | no_edition | no_text_for_day"""
        cur = self.at(doc, day)
        if cur is None:
            return {"then": "no_text_for_day"}
        st = self._st(cur, art, part, point)
        res = {"text": cur["kind"], "text_from": cur["from"], "sane": cur["sane"], "status_on_day": st,
               "shape": shape(cur["text"], art, cur["arts"])}
        eds = self.editions(doc)
        if st == "exists":
            res["then"] = "on_day"
        else:
            before = any(e is not cur and e["from"] <= day and self._st(e, art, part, point) == "exists" for e in eds)
            after = any(e["kind"] == "suvestine" and e["from"] > day and self._st(e, art, part, point) == "exists" for e in eds)
            res["then"] = ("before_and_after" if before and after else "after_only" if after else
                           "before_only" if before else "no_edition")
        if res["then"] in ("on_day", "before_and_after", "after_only"):
            res["gone_since"] = self.gone_since(doc, art, part, point)
        res["sane_share"] = round(sum(1 for e in eds if e.get("sane", True)) / max(1, len(eds)), 2)
        return res

    def gone_since(self, doc, art, part=None, point=None):
        """First day from which the provision is not 'exists' and stays so until the last edition; None if it exists at the end."""
        day = None
        for e in self.editions(doc):
            if e["kind"] != "suvestine":
                continue
            if self._st(e, art, part, point) == "exists":
                day = None
            elif day is None:
                day = e["from"]
        return day


def editions_report(copy):
    """How many stored texts pass the heading sanity check."""
    laws = Laws(copy, keep=2)
    C = collections.Counter()
    for fn in sorted(os.listdir(laws.dir)):
        doc = fn[:-len(".jsonl.gz")].replace("_", ".") if fn.startswith("TAR_") else fn[:-len(".jsonl.gz")]
        for e in laws.editions(doc):
            arts = articles(e["text"])
            ok = sane(e["text"], arts)
            C[f"{e['kind']}_{'ok' if ok else 'not_ok'}"] += 1
            C[f"{(e['from'] or '????')[:3]}0s_{'ok' if ok else 'not_ok'}"] += 1
            C["no_articles"] += not arts
    for k, v in sorted(C.items()):
        print(f"{v:7d}  {k}")


def store(copy):
    ids = {r["doc_id"] for r in csv.DictReader(open("data/titles.csv", encoding="utf-8-sig"))}
    db = sqlite3.connect(os.path.join(copy, "index.sqlite"))
    db.execute("create temp table w(id primary key)")
    db.executemany("insert into w values (?)", [(i,) for i in ids])
    out = os.path.join(copy, "laws")
    os.makedirs(out, exist_ok=True)
    acc = collections.defaultdict(list)
    t0 = time.time()

    def take(table, sql, make):
        by = collections.defaultdict(dict)
        for row in db.execute(sql):
            by[row[0]][row[1]] = row[2:]
        for shard in sorted(by):
            with gzip.open(os.path.join(copy, table, shard), "rt", encoding="utf-8") as g:
                for i, ln in enumerate(g):
                    if i in by[shard]:
                        e = make(json.loads(ln), by[shard][i])
                        if e:
                            acc[e.pop("doc")].append(e)
        print(table, "read", f"{time.time() - t0:.0f} s", flush=True)

    take("Dokumentas", "select shard, line, dokumento_id, priimtas, isigalioja from dok where dokumento_id in (select id from w)",
         lambda r, m: {"doc": m[0], "kind": "pirminis", "from": (m[1] or "")[:10], "to": None, "text": r.get("tekstas_lt") or ""})
    take("Suvestine", "select shard, line, dokumento_id, galioja_nuo, galioja_iki from suv where text_len > 50 and dokumento_id in (select id from w)",
         lambda r, m: {"doc": m[0], "kind": "suvestine", "from": (m[1] or "")[:10], "to": (m[2] or "")[:10] or None,
                       "text": r.get("tekstas_lt") or ""})
    n = 0
    for doc, eds in acc.items():
        eds.sort(key=lambda e: (e["kind"] != "pirminis", e["from"]))
        with gzip.open(os.path.join(out, doc.replace(".", "_") + ".jsonl.gz"), "wt", encoding="utf-8") as g:
            for e in eds:
                g.write(json.dumps(e, ensure_ascii=False) + "\n")
        n += len(eds)
    print("laws", len(acc), "texts", n, f"{time.time() - t0:.0f} s")


def validate(copy, out):
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from ltlaw import flatcheck, store as S
    from ltlaw.fetch import fname
    laws = Laws(copy, keep=4)
    rnd = random.Random(1)
    C = collections.Counter
    tally, misses, per_law = C(), [], []
    rows = list(csv.DictReader(open("data/corpus.csv", encoding="utf-8-sig")))
    t0 = time.time()
    for k, row in enumerate(rows):
        doc = row["doc_id"]
        p = S.page("data", "raw", fname(doc) + ".html")
        if not S.has(p):
            tally["no_tree"] += 1
            continue
        tree = flatcheck.read(S.text(p), doc)
        day = tree.get("version_from") or TODAY
        e = laws.at(doc, TODAY) or (laws.editions(doc) or [None])[-1]
        if e is None:
            tally["no_flat_text"] += 1
            continue
        tally["laws"] += 1
        tally["same_edition_start"] += (e["from"] == day) if e["kind"] == "suvestine" else 0
        arts = articles(e["text"])
        have = units(e["text"], arts)

        def status(_text, art, part=None, point=None, arts=None):  # same answer as the index gives
            st = have.get((flat(art), flat(part) if part is not None else None, flat(point) if point is not None else None))
            return {"e": "exists", "r": "repealed", None: "missing"}[st]
        bad = 0
        segs = {u["seg"] for u in tree["units"]}
        for u in tree["units"]:
            if u["kind"] not in ("article", "part", "point") or u.get("implicit"):
                continue
            want = "repealed" if u.get("repealed") else "exists"
            got = status(e["text"], u["art"], u.get("part"), u.get("point"), arts)
            tally[f"{u['kind']}_{want}_as_{got}"] += 1
            if got != want:
                bad += 1
                if len(misses) < 400:
                    misses.append({"doc": doc, "law": row["title"][:70], "kind": u["kind"], "seg": u["seg"], "art": u["art"],
                                   "part": u.get("part"), "point": u.get("point"), "want": want, "got": got, "segments": len(segs)})
        # negative controls: provisions that the tree does not have
        have_a = {flat(u["art"]) for u in tree["units"]}
        nums = [int(a) for a in have_a if a.isdigit()]
        if nums:
            for _ in range(3):
                fake = str(max(nums) + rnd.randint(3, 40))
                tally["fake_article_as_" + status(e["text"], fake, arts=arts)] += 1
        us = [u for u in tree["units"] if u["kind"] == "part" and not u.get("implicit") and str(u["part"]).isdigit()]
        for u in rnd.sample(us, min(3, len(us))):
            mx = max(int(x["part"]) for x in us if x["art"] == u["art"] and x["seg"] == u["seg"] and str(x["part"]).isdigit())
            tally["fake_part_as_" + status(e["text"], u["art"], str(mx + rnd.randint(2, 9)), arts=arts)] += 1
        per_law.append((bad, doc, row["title"][:60]))
        if k % 100 == 99:
            print(k + 1, "laws", f"{time.time() - t0:.0f} s", flush=True)
    os.makedirs(out, exist_ok=True)
    per_law.sort(reverse=True)
    res = {"tally": dict(sorted(tally.items())), "worst_laws": per_law[:25], "laws_with_no_disagreement": sum(1 for b, _, _ in per_law if b == 0),
           "disagreements_per_law": {d: b for b, d, _ in per_law}}
    json.dump(res, open(os.path.join(out, "flatlaw_validation.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    with open(os.path.join(out, "flatlaw_misses.jsonl"), "w", encoding="utf-8") as f:
        for m in misses:
            f.write(json.dumps(m, ensure_ascii=False) + "\n")
    for kk, v in sorted(tally.items()):
        print(f"{v:8d}  {kk}")
    print("laws with no disagreement:", res["laws_with_no_disagreement"], "of", len(per_law))
    print("worst:", per_law[:8])


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if sys.argv[1] == "store":
        store(sys.argv[2])
    elif sys.argv[1] == "validate":
        validate(sys.argv[2], sys.argv[3])
    elif sys.argv[1] == "index":
        build_index(sys.argv[2])
    elif sys.argv[1] == "originals":
        mark_originals(sys.argv[2])
    elif sys.argv[1] == "editions":
        editions_report(sys.argv[2])

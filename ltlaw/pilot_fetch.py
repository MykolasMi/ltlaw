"""Download what the pilot still needs, gently: one request per 2 seconds, stop after 5 failures in a row.

  then      editions of the laws named as legal basis, as they stood when each preamble was written (for S1)
  editions  consolidated editions since 2015 (and the last one before) of a named set of laws, smallest histories
            first, up to a page budget; the set "all" is every law of the corpus, codes and the Constitution first,
            then the most amended. Pages are only stored, not read: no check runs and no finding is produced.
            Can be stopped at any moment (also by switching the computer off) and started again: what is on disk
            is not asked for again, and a file cut off in the middle of a write is rebuilt.
  secondary resolutions of one half that are not on disk yet

usage: python -I run.py pilot_fetch <data_dir> <then|editions|secondary> <arg>
       then <serious.jsonl> | editions <role|all>:<page budget> | secondary <dev|test>
"""
import csv
import json
import os
import re
import sys
import time

from . import fetch
from . import history as H
from . import store
from .fetch import fname

SINCE = "2015-01-01"


class Gentle:
    def __init__(self, data_dir):
        fetch.DELAY = 2.0
        self.log = open(f"{data_dir}/pilot_fetch.log", "a", encoding="utf-8")
        self.bad = 0

    def say(self, *a):
        self.log.write(time.strftime("%Y-%m-%d %H:%M:%S") + "\t" + "\t".join(str(x) for x in a) + "\n")
        self.log.flush()

    def do(self, what, fn):
        try:
            r = fn()
            self.bad = 0
            return r
        except Exception as e:  # noqa: BLE001
            self.bad += 1
            self.say("fail", what, type(e).__name__, str(e)[:80])
            if self.bad >= 5:
                self.say("STOP: 5 failures in a row, not pressing the server")
                sys.exit(2)
            time.sleep(10)
            return None


def then(g, data_dir, path):
    need = set()
    for line in open(path, encoding="utf-8"):
        f = json.loads(line)
        if f["class"] == "S1" and f.get("tgt") and f["status"] in ("repealed", "repealed_section", "missing"):
            eds = g.do("index " + f["target_doc"], lambda: H.editions(f["target_doc"], data_dir)) or []
            for e in [e for e in eds if e["from"] <= f["basis_date"]][-1:] + [e for e in eds if e["from"] > f["basis_date"]][:2]:
                need.add((f["target_doc"], e["id"]))
    for i, (doc, eid) in enumerate(sorted(need), 1):
        g.do(f"edition {doc}/{eid}", lambda: H.edition_law(doc, eid, data_dir))
        H._parsed.clear()
    g.say("then DONE", len(need))


def first_rank(title):
    """0 for a code or the Constitution itself, 1 for every other law (order of the set "all")."""
    return 0 if re.search("kodeks", title, re.I) or title.strip() == "Lietuvos Respublikos Konstitucija" else 1


def editions(g, data_dir, arg):
    role, budget = arg.split(":")
    rows = list(csv.DictReader(open(f"{data_dir}/corpus.csv", encoding="utf-8", newline="")))
    laws = rows if role == "all" else [r for r in rows if r.get("pilot") == role]
    plan, no_list = [], []
    for r in laws:
        eds = g.do("index " + r["doc_id"], lambda: H.editions(r["doc_id"], data_dir))
        if eds is None:
            no_list.append(r["doc_id"])
            continue
        old = [e for e in eds if e["from"] < SINCE][-1:]
        plan.append((r["doc_id"], old + [e for e in eds if e["from"] >= SINCE], first_rank(r["title"])))
    if role == "all":
        plan.sort(key=lambda p: (p[2], -len(p[1]), p[0]))
    else:
        plan.sort(key=lambda p: (len(p[1]), p[0]))

    def missing(doc, eds):
        return [e for e in eds if not store.has(store.page(data_dir, "editions", fname(doc), e["id"] + ".html"))]

    g.say("editions plan", role, len(plan), "laws", sum(len(e) for _, e, _ in plan), "pages needed",
          sum(len(missing(d, e)) for d, e, _ in plan), "to download", len(no_list), "laws without an edition list")
    left, chosen, incomplete = int(budget), [], []
    for doc, eds, _ in plan:
        todo = missing(doc, eds)
        if not eds or len(todo) > left:
            continue
        for e in todo:
            g.do(f"edition {doc}/{e['id']}", lambda: H.fetch_edition(doc, e["id"], data_dir))
        left -= len(todo)
        (incomplete if missing(doc, eds) else chosen).append(doc)
        g.say("editions", doc, len(eds), "left", left)
    # a page stored just before a shutdown may have no hash recorded yet
    g.say("hashes recorded for stored pages that had none", store.hashes(data_dir))
    store.write_json(f"{data_dir}/pilot_editions_{role}.json",
                     {"role": role, "budget": int(budget), "laws_with_full_edition_history": chosen, "laws_with_pages_missing": incomplete,
                      "laws_without_edition_list": no_list, "histories": {d: len(e) for d, e, _ in plan}}, indent=1)
    g.say("editions DONE", len(chosen), "laws", len(incomplete), "with pages missing", len(no_list), "without an edition list")


def secondary(g, data_dir, split):
    rows = [r for r in csv.DictReader(open(f"{data_dir}/secondary.csv", encoding="utf-8", newline="")) if r["split"] == split]
    for r in rows:
        if not store.has(store.page(data_dir, "secondary", fname(r["dokumento_id"]) + ".html")):
            g.do("act " + r["dokumento_id"], lambda: fetch.fetch_law(r["dokumento_id"], data_dir, "secondary"))
    g.say("secondary DONE", split)


if __name__ == "__main__":
    {"then": then, "editions": editions, "secondary": secondary}[sys.argv[2]](Gentle(sys.argv[1]), sys.argv[1], sys.argv[3])

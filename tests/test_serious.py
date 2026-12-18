"""Regression tests for the deeper checks, on real official pages (skipped when a page is not on disk)."""
import collections
import csv
import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ltlaw import cards as K  # noqa: E402
from ltlaw import check as C  # noqa: E402
from ltlaw import consol as N  # noqa: E402
from ltlaw import parse as P  # noqa: E402
from ltlaw import serious as S  # noqa: E402
from ltlaw import store  # noqa: E402
from ltlaw.fetch import fname  # noqa: E402

DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
TITLES = C.Titles(f"{DATA}/titles.csv")
CORPUS = {r["doc_id"]: r for r in csv.DictReader(open(f"{DATA}/corpus.csv", encoding="utf-8", newline=""))}
_cache = {}


def get_law(doc):
    if doc not in _cache:
        p = store.page(DATA, "raw", fname(doc) + ".html")
        _cache[doc] = P.parse(store.text(p), doc) if store.has(p) else None
    return _cache[doc]


def by_title(gen):
    k, ents = TITLES.lookup([gen])
    return next(e["doc"] for e in ents if e["busena"] == "galioja")


def setup(gen):
    doc = by_title(gen)
    law = get_law(doc)
    if law is None:
        pytest.skip("page not on disk")
    meta = {"doc_id": doc, "title": CORPUS[doc]["title"], "priimtas": CORPUS[doc]["priimtas"], "flags": []}
    return doc, law, meta, list(S.walk(law, meta, get_law, TITLES))


def test_term_words_may_be_separated():
    assert S.contains(S.words("pelno nesiekiančiuose apmokestinamuosiuose vienetuose"), S.words("Pelno nesiekiantis vienetas"))
    assert not S.contains(S.words("perdavimo sistemos operatoriams"), S.words("Skirstomųjų tinklų operatorius"))


def test_short_name_in_brackets_is_a_defined_term():
    doc = by_title("elektros energetikos įstatymo")
    heads = S.heads_of(get_law(doc), doc)
    assert any(S.contains(S.words("perdavimo sistemos operatoriams"), a) for _, alts, _ in heads for a in alts)


def test_named_law_that_is_not_in_force():
    doc, law, meta, walked = setup("su nekilnojamuoju turtu susijusio kredito įstatymo")
    fs = S.b2_mentions(law, meta, TITLES, S.unit_heads(law), collections.Counter())
    assert any(f["at"]["art"] == "31" and "konsoliduotosios atskaitomybės" in f["evidence"]["target_law"] and not f["evidence"]["weak"] for f in fs)


def test_repeal_list_is_never_a_plain_finding():
    doc, law, meta, walked = setup("bankų įstatymo")
    fs = [f for f in S.b2_mentions(law, meta, TITLES, S.unit_heads(law), collections.Counter()) if f["at"]["art"] == "97"]
    assert fs and all(f["evidence"]["weak"] for f in fs)


def test_board_of_a_living_institution_is_not_on_the_silent_list():
    insts, dropped = S.load_institutions(f"{DATA}/institutions_activity.csv")
    names = {i["name"] for i in insts}
    assert "Lietuvos banko valdyba" not in names and dropped > 0
    assert any("ertybinių popierių komisija" in n for n in names)


def test_unit_that_refers_to_itself():
    doc, law, meta, walked = setup("finansinio tvarumo įstatymo")
    assert any(f["at"]["art"] == "59" and f["at"]["part"] == "4" for f in S.s6_self(law, meta, walked))


def test_reference_whose_target_text_moved():
    doc = by_title("finansinių priemonių rinkų įstatymo")
    if not os.path.exists(f"{DATA}/editions/{fname(doc)}/index.json"):
        pytest.skip("editions not on disk")
    os.environ["LTLAW_OFFLINE"] = "1"
    doc, law, meta, walked = setup("finansinių priemonių rinkų įstatymo")
    fs = S.s2_moved(law, meta, walked, DATA, "2026-12-11", collections.Counter())
    # same wording, another sum (730 -> 150 thousand): not the provision the reference was written about; kept, not reported
    look = [f for f in fs if f["at"]["art"] == "104" and f["evidence"]["target"] == "14 str. 2 d." and f["evidence"]["moved_to"] == "14 str. 4 d."]
    assert look and all(f["tier"] == "info" and f["evidence"]["weak"] == ["amounts_differ"] for f in look)
    # a point that did move (the statement of positions: point 3 -> point 4) stays a finding
    assert any(f["at"]["art"] == "76" and f["evidence"]["target"] == "76 str. 1 d. 3 p." and f["tier"] == "candidate" for f in fs)


def test_preamble_of_a_resolution_and_its_stale_basis():
    rows = [r for r in csv.DictReader(open(f"{DATA}/secondary.csv", encoding="utf-8", newline="")) if r["atv_dok_nr"] == "03-2" and r["priimtas"] == "2016-01-14"]
    page = store.page(DATA, "secondary", fname(rows[0]["dokumento_id"]) + ".html") if rows else None
    if not rows or not store.has(page):
        pytest.skip("resolution not on disk")
    pre, found, changed = S.preamble(store.text(page))
    assert found and "42 straipsnio 3 dalies 1 punktu" in pre and "nutaria" not in pre.replace(" ", "")
    fs = S.s1_basis(rows, DATA, get_law, TITLES, collections.Counter())
    assert any(f["class"] == "S1" and f["status"] == "missing" and f["tgt"]["art"] == "42" and f["tgt"]["part"] == "3" for f in fs)


def test_second_reader_sees_what_is_and_is_not_there():
    doc = by_title("lietuvos banko įstatymo")
    lines = K.lines_of(store.page(DATA, "raw", fname(doc) + ".html"))
    assert "NĖRA" not in K.target_view(lines, {"art": "42", "part": "4", "point": "1"})
    assert "NĖRA" in K.target_view(lines, {"art": "42", "part": "3", "point": "1"})
    assert "antraštės puslapyje NĖRA" in K.target_view(lines, {"art": "999", "part": None, "point": None})


def test_changed_chunk_reports_the_new_words():
    ch = N.changed_chunk("a b c d e f g h".split(), "a b c X Y Z d e f g h".split())
    assert "X Y Z" in ch["new"] and ch["ops"] == 1 and "xyz" in ch["needle"]

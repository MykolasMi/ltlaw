"""Regression suite: every trap met during exploration is pinned here on the real official page.

run:  python -I -m pytest tests -q        (needs data/raw from `python -I run.py download data dev`)

The fixtures are the downloaded e-tar pages themselves (their SHA-256 is in data/raw/<id>.json),
so a test that fails after a re-download means the official text changed, not the code.
"""
import csv
import os
import sys

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from ltlaw import check as C  # noqa: E402
from ltlaw import refs as R  # noqa: E402
from ltlaw import store  # noqa: E402
from ltlaw.fetch import fname  # noqa: E402
from ltlaw.parse import numbering_anomalies, parse  # noqa: E402

DATA = os.path.join(ROOT, "data")
CORPUS = {r["doc_id"]: r for r in csv.DictReader(open(os.path.join(DATA, "corpus.csv"), encoding="utf-8", newline=""))}
_cache = {}


def law(doc):
    if doc not in _cache:
        p = store.page(DATA, "raw", fname(doc) + ".html")
        if not store.has(p):
            pytest.skip(f"{doc} not downloaded")
        _cache[doc] = parse(store.text(p), doc)
    return _cache[doc]


@pytest.fixture(scope="module")
def titles():
    return C.Titles(os.path.join(DATA, "titles.csv"))


def findings(doc, titles):
    lw, meta = law(doc), CORPUS[doc]
    m = {"doc_id": doc, "title": meta["title"], "priimtas": meta["priimtas"], "flags": C.law_flags(lw, meta["title"])}
    heads, out = {}, []
    for u in lw["units"]:
        if u["kind"] == "article":
            heads[u["art"], u["seg"]] = u["heading"]
        if u["text"] and u["repealed"] is None:
            for ref in R.extract(u["text"], heads.get((u["art"], u["seg"]), "")):
                out += C.check_ref(ref, lw, u, m, target_law, titles)[1]
    return out, m


def target_law(doc):
    return law(doc) if store.has(store.page(DATA, "raw", fname(doc) + ".html")) else None


KU, BK, UZ, KAS, ANT, VTA, MAI, AKC, ABT = ("TAR.DE0B1FF26D01", "TAR.2B866DFF7D43", "422c8b5042b811e6a8ae9e1795984391",
                                            "TAR.15C705E93776", "TAR.D16A5CA14164", "TAR.D790096B17EE", "TAR.3EB34933E485",
                                            "TAR.B9E1D301256F", "TAR.67B5099C5848")


def test_known_true_case_credit_unions(titles):
    fs, _ = findings(KU, titles)
    hit = [f for f in fs if f["class"] == "A1" and f["target"] == "53" and f["at"]["art"] == "78"]
    assert hit and hit[0]["tier"] == "strong" and hit[0]["repealed_from"] == "2023-01-01"


def test_known_true_case_criminal_code_range(titles):
    fs, _ = findings(BK, titles)
    hit = [f for f in fs if f["class"] == "A1" and f["target"] == "94" and f["at"]["art"] == "81"]
    assert hit and "range_endpoint" in hit[0]["weak"]  # a range end is reported, but never as 'strong'


def test_superscript_is_not_flattened(titles):
    """Open data prints article 5^1 as '51'; the official page keeps the superscript."""
    lw = law(UZ)
    arts = {u["num"]: u for u in lw["units"] if u["kind"] == "article"}
    assert "5^1" in arts and arts["5^1"]["repealed"] is None and arts["51"]["repealed"] is not None
    fs, _ = findings(UZ, titles)
    assert not [f for f in fs if f["target"] == "51" and f["tier"] == "strong"]


def test_code_inside_approval_law_is_its_own_sequence():
    lw = law(BK)
    assert len(lw["segments"]) == 2 and lw["segments"][1]["root_lead"].startswith("PATVIRTINTAS")
    assert lw["structure_ok"]


def test_repealed_section_explains_missing_articles():
    lw = law(KAS)
    gaps = [a for a in numbering_anomalies(lw) if a["type"] == "gap"]
    assert gaps and all(g["explained"] for g in gaps)
    assert C.art_status(lw, 0, "73")[0] == "repealed_section"


def test_old_page_without_blocks_and_split_heading():
    lw = law(ANT)
    assert lw["flat_page"] and [u["num"] for u in lw["units"] if u["kind"] == "article"] == ["1", "2", "3", "4", "5", "6"]


def test_duplicate_article_number_is_reported():
    lw = law(VTA)
    assert [a for a in numbering_anomalies(lw) if a["type"] == "duplicate" and a["num"] == "48"]


def test_gap_without_placeholder_is_reported():
    lw = law(ABT)
    assert [a for a in numbering_anomalies(lw) if a["type"] == "gap" and a["missing"] == ["123"] and not a["explained"]]


def test_names_of_amending_laws_are_not_references(titles):
    fs, _ = findings(MAI, titles)
    assert not [f for f in fs if f["at"]["art"] == "170" and f["tier"] == "strong"]


def test_parts_kept_as_paragraphs_of_one_block():
    lw = law(AKC)
    a = next(u for u in lw["units"] if u["kind"] == "article" and u["num"] == "19")
    assert len([u for u in lw["units"] if u["parent"] == a["i"] and u["kind"] == "part"]) >= 7


# ---------- grammar, on sentences taken from the official texts ----------

def chains(s):
    return R.extract(s)


def test_chain_with_inherited_designator():
    s = ("naudotis Finansinio tvarumo įstatymo 46 straipsnio 1 dalies 1, 2, 4 ir 21 punktuose, 3 dalyje, 51 ir 52 straipsniuose "
         "nurodytomis teisėmis ir turi šio įstatymo 53 straipsnyje nustatytas garantijas")
    c = chains(s)
    assert [x["kind"] for x in c] == ["title", "title", "title", "self"]
    assert c[0]["art"]["nums"] == ["46"] and c[0]["part"]["nums"] == ["1"] and c[0]["point"]["nums"] == ["1", "2", "4", "21"]
    assert c[1]["inherited"] and c[1]["ctx_art"]["nums"] == ["46"] and c[1]["part"]["nums"] == ["3"]
    assert c[2]["art"]["nums"] == ["51", "52"] and c[3]["art"]["nums"] == ["53"] and not c[3]["inherited"]


def test_range_is_kept_as_endpoints():
    c = chains("Šio kodekso 90–94 straipsnių nuostatos taikomos")
    assert c[0]["kind"] == "self" and c[0]["art"]["ranges"] == [("90", "94")] and c[0]["art"]["nums"] == []


def test_relative_references():
    c = chains("Šio straipsnio 2 dalies 2, 3 punktuose ir 3 dalies 3, 5 punktuose nurodytas paslaugas")
    assert c[0]["kind"] == "this_art" and c[0]["part"]["nums"] == ["2"] and c[0]["point"]["nums"] == ["2", "3"]
    assert c[1]["kind"] == "this_art" and c[1]["inherited"] and c[1]["part"]["nums"] == ["3"]


def test_foreign_and_constitution_are_never_checked():
    assert chains("kaip nustatyta Reglamento (ES) Nr. 575/2013 92 straipsnio 1 dalyje")[0]["kind"] == "foreign"
    assert chains("pagal Direktyvos 2014/41/ES 2 straipsnio c punktą")[0]["kind"] == "foreign"
    c = chains("paskelbti Konstitucijos 58 straipsnio antrojoje dalyje nustatytais atvejais")
    assert c[0]["kind"] == "const" and c[0]["part"]["nums"] == ["2"] and c[0]["part"]["word"]


def test_eu_article_with_letter_is_skipped():
    assert chains("Reglamento (ES) Nr. 648/2012 72a straipsnyje nurodytą")[0]["alpha"]


def test_title_of_amending_law_context():
    c = chains("Lietuvos Respublikos mokesčių administravimo įstatymo 25, 39 ir 56 straipsnių pakeitimo įstatymas (Žin., 1996)")
    assert "amend_title" in c[0]["ctx"]


def test_superscript_numbers_in_lists():
    c = chains("Šio Įstatymo 7, 34^1, 34^2 ir 34^40 straipsniuose nurodytos procedūros")
    assert c[0]["kind"] == "self" and c[0]["art"]["nums"] == ["7", "34^1", "34^2", "34^40"]


def test_ordinary_prose_is_not_a_reference():
    assert chains("Šį lakštą sudaro trys dalys. Pirmojoje dalyje pateikiama informacija") == []
    assert chains("neatliktosios arešto bausmės dalies atleidžiami") == []


def test_lost_superscript_hint():
    assert C.lost_superscript("21", lambda c: c == "2^1") == "2^1"
    assert C.lost_superscript("21", lambda c: False) is None


def test_seeded_error_is_found(titles):
    """Mutation: repeal an article that the law itself cites; the checker must report it."""
    import copy
    lw = copy.deepcopy(law(KU))
    lw.pop("_idx", None)
    cited = [r["art"]["nums"][0] for u in lw["units"] if u["text"] for r in R.extract(u["text"])
             if r["kind"] == "self" and r["art"] and len(r["art"]["nums"]) == 1 and not r["ctx"]]
    alive = {u["num"]: u for u in lw["units"] if u["kind"] == "article" and u["repealed"] is None}
    num = next(n for n in cited if n in alive)
    alive[num]["repealed"] = "2099-01-01"
    meta = CORPUS[KU]
    m = {"doc_id": KU, "title": meta["title"], "priimtas": meta["priimtas"], "flags": []}
    out = []
    for u in lw["units"]:
        if u["text"] and u["repealed"] is None:
            for ref in R.extract(u["text"]):
                out += C.check_ref(ref, lw, u, m, lambda d: None, titles)[1]
    assert [f for f in out if f["class"] == "A1" and f["target"] == num]


def test_live_unit_wins_over_repealed_placeholder_with_same_number():
    """Bankų įstatymas, 2 str.: '10. Neteko galios nuo 2015-05-01' and a live part 10 are both printed."""
    lw = law("TAR.B6B636C7384A")
    a = next(u for u in lw["units"] if u["kind"] == "article" and u["num"] == "2")
    st, u = C.child_status(lw, a, "part", "10")
    assert st == "ok" and u["repealed"] is None


def test_final_heading_rule_is_narrow():
    assert R.FINAL_HEAD_RE.search("Įstatymo įsigaliojimas ir taikymas")
    assert R.FINAL_HEAD_RE.search("Baigiamosios nuostatos")
    assert not R.FINAL_HEAD_RE.search("Skyriaus nuostatų taikymas")
    assert not R.FINAL_HEAD_RE.search("Žemės ūkio, maisto ūkio ir kaimo plėtros politikos įgyvendinimas")

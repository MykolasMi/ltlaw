"""The sorting of findings (ops/triage.py): nothing is deleted, doubt always means review.

run:  python -I -m pytest tests -q
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT, os.path.join(ROOT, "ops")]

import triage as T  # noqa: E402


def act(**kw):
    f = {"id": "x", "doc": "d", "status": "repealed", "place": "body", "issuer": "Kauno miesto savivaldybės taryba", "group": "savivaldybių", "n_editions": 0,
         "edition_from": None, "then": "on_day", "hint": None, "then_sane": True, "adopted": "2015-01-01", "law_last_edition_from": "2026-01-01",
         "norm_title": True, "act_title": "Dėl tvarkos aprašo patvirtinimo", "quote": "pagal įstatymo 5 straipsnį", "ref": "5 straipsnį", "law_flat_reliable": True}
    f.update(kw)
    return T.act_group(f)


def test_live_reference_in_rules_is_a_finding():
    assert act(n_editions=3, edition_from="2024-01-01")[:2] == ("V1", "radinys")


def test_never_amended_acts_stay_for_review():
    assert act()[:2] == ("V1b", "perziureti")
    assert act(norm_title=False, act_title="Dėl leidimo")[:2] == ("V1bo", "perziureti")


def test_reference_in_the_title_of_another_act():
    assert act(quote="vykdydamas įsakymą „Dėl įstatymo 5 straipsnio įgyvendinimo“", ref="5 straipsnio")[1] == "tiketina_ne"


def test_unnumbered_first_part_is_reviewed_not_dropped():
    assert act(first_part_unnumbered=True)[1] == "perziureti"


def test_only_a_title_that_shows_a_one_off_act_sets_aside():
    law = dict(status="law_not_in_force", norm_title=False)
    assert act(act_title="Dėl A. Pavardenio", **law)[1] == "tiketina_ne"
    assert act(act_title="Dėl mokesčio dydžio", **law)[1] == "silpna"
    assert act(status="law_not_in_force")[1] == "perziureti"


def law(c, tier="candidate", weak=(), **kw):
    return dict({"class": c, "tier": tier, "weak": list(weak), "law": "Lietuvos Respublikos miškų įstatymas", "quote": "", "evidence": {}}, **kw)


def test_laws():
    assert T.law_group(law("A2", "strong"))[0] == "radinys"
    assert T.law_group(law("A2", weak=["missing_none"]))[0] == "perziureti"
    assert T.law_group(law("A1", weak=["ctx_final"]))[0] == "tiketina_ne"
    assert T.law_group(law("S1", "strong"))[0] == "teisininkui"
    assert T.law_group(law("S5"))[0] == "silpna"


def test_a_traced_definition_needs_a_reader_who_says_yes():
    why = T.TRACED + ": 5 str."
    assert T.with_readers("tiketina_ne", why, {"haiku": "unclear", "sonnet": "no"})[0] == "tiketina_ne"
    assert T.with_readers("tiketina_ne", why, {"haiku": "unclear", "sonnet": "yes"})[0] == "perziureti"
    assert T.with_readers("tiketina_ne", why, {"haiku": "yes", "sonnet": "yes"})[0] == "perziureti"


def test_readers_doubt_means_review():
    assert T.with_readers("tiketina_ne", "", {"haiku": "yes", "sonnet": "no"})[0] == "perziureti"
    assert T.with_readers("silpna", "", {"haiku": "unclear", "sonnet": "no"})[0] == "perziureti"
    assert T.with_readers("radinys", "", {"haiku": "no", "sonnet": "no"})[0] == "tiketina_ne"
    assert T.with_readers("perziureti", "", {"haiku": "yes", "sonnet": "yes"})[0] == "radinys"
    assert T.with_readers("radinys", "", {"haiku": "yes", "sonnet": "no"})[0] == "radinys"

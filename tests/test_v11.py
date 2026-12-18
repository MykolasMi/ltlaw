"""Rule version 1.1: every mistake the two readers exposed (docs/LOG.md 3.37 D) is pinned on the real page it came from.

run:  python -I -m pytest tests -q
"""
import os
import sys

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "tests"))

from test_traps import findings, law, titles  # noqa: E402,F401
from ltlaw import check as C  # noqa: E402
from ltlaw.parse import POINT_RE  # noqa: E402

LOSIMAI, ANK, STATYBA = "TAR.E5509883EBB4", "4ebe66c0262311e5bf92d6af3f6a2e8b", "TAR.F31E79DEC55D"


def unit(lw, art, part=None, point=None, seg=0):
    return [u for u in lw["units"] if u["seg"] == seg and u["art"] == art and u["part"] == part and u["point"] == point and u["kind"] != "sub"]


def test_point_nested_in_the_block_of_the_point_before_is_a_point_of_the_part():
    lw = law(LOSIMAI)
    p = unit(lw, "6", "1", "3^2")[0]
    assert lw["units"][p["parent"]]["kind"] == "part"


def test_gambling_law_point_is_not_reported_missing(titles):  # noqa: F811
    fs, _ = findings(LOSIMAI, titles)
    assert not [f for f in fs if f["target"].endswith("3^2 p.")]


def test_dot_before_the_number_of_a_point():
    assert POINT_RE.match(".4) tekstas").group(1) == "4"
    assert not POINT_RE.match("..4) tekstas")


def test_reference_inside_one_version_of_an_article_looks_at_that_version(titles):  # noqa: F811
    lw = law(ANK)
    versions = [u for u in lw["units"] if u["kind"] == "article" and u["seg"] == 1 and u["num"] == "256"]
    assert len(versions) == 3
    fs, _ = findings(ANK, titles)
    assert not [f for f in fs if f["target"] == "256 str. 7 d."]


def test_this_part_may_be_the_part_named_just_before(titles):  # noqa: F811
    fs, _ = findings(STATYBA, titles)
    assert not [f for f in fs if f["designator"] == "this_part" and f["at"]["art"] == "27^2" and f["level"] == "point"]

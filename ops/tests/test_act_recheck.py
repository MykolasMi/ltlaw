import os
import sys

OPS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.dirname(OPS), OPS]
import recheck as K


def law(body):
    return {"text": "13 straipsnis. Kitas\n1. Pirma dalis apie kita.\n14 straipsnis. Kainos\n" + body + "\n15 straipsnis. Toliau\n1. Tekstas.\n"}


GLUED = "1. Reguliuojamos šios kainos:\n1) perdavimo;\n2) laikymo. 2. Kainas nustato Komisija. 3. Naujos kainos įsigalioja vėliau.\n4. Kita dalis."


def test_part_inside_a_line():
    assert K.look(law(GLUED), "14", "3", None) == "inline"
    assert K.look(law(GLUED), "14", "4", None) is None  # at the start of a line: the line reader sees it
    assert K.look(law(GLUED), "14", "6", None) is None


def test_first_paragraph_without_number():
    b = "Žemė iš šio įstatymo 2 straipsnyje nurodytų piliečių išperkama valstybės, jeigu ji:\n1) yra miestuose;\n3) užimta keliais.\n2. Antra dalis."
    assert K.look(law(b), "14", "1", None) == "first"
    assert K.look(law(b), "14", "1", "3") == "first"
    assert K.look(law(b), "14", "1", "9") is None


def test_repealed_is_not_there():
    b = "1. Dalis. 2. Meras:\n1) organizuoja;\n3) Neteko galios nuo 2024-06-20\n4) teikia.\n3. Trečia."
    assert K.look(law(b), "14", "2", "3") is None
    assert K.look(law(b), "14", "2", "4") == "inline"
    assert K.look(law("1. Dalis. 2. Neteko galios nuo 2020-01-01. 3. Trečia."), "14", "2", None) is None


def test_list_of_amending_acts_is_not_an_article():
    e = {"text": "14 straipsnis. Pabaiga\n1. Dalis.\n2. Kita.\nPakeitimai:\n1.\nLietuvos Respublikos Seimas, Įstatymas\n5. Lietuvos Respublikos Seimas, Įstatymas Nr. IX-680"}
    assert K.look(e, "14", "5", None) is None


def test_unnumbered_paragraphs_count_as_parts():
    b = ("Teisę gauti pensiją turi:\n1) dalyviai;\n2) pareigūnai.\nTeisę gauti pirmojo laipsnio pensiją turi:\n1) kariai;\n"
         "Straipsnio punkto pakeitimai:\nNr. XIII-429, 2017-06-08\n3) asmenys, kuriems paskirta premija.\nPensija skiriama sukakus amžių.")
    assert K.look(law(b), "14", "2", "3") == "unnumbered"
    assert K.look(law(b), "14", "2", "2") is None
    assert K.look(law(b), "14", "3", None) == "unnumbered"
    assert K.look(law(b), "14", "28", None) is None


def test_points_only_is_still_a_mix_up():
    b = "Savivaldybių funkcijos:\n1) biudžetas;\n2) mokesčiai;\n3) turtas;"
    assert K.look(law(b), "14", "2", None) is None


def test_the_mark_comes_before_every_other_type():
    import vertical_report as VR
    f = dict(status="missing", issuer="Taryba", hint="unit_mixup", then="no_edition", act_title="", quote="", ref="", n_editions=0)
    assert VR.vtype(f).startswith("V3")
    for mark in ("inline", "first", "unnumbered"):
        assert VR.vtype(dict(f, recheck=mark)).startswith("X provision")
    assert VR.vtype(dict(f, recheck="in_title")).startswith("V3")

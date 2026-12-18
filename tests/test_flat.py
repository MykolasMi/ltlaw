"""The reading of a page that has no block tree: one small made-up page for each rule (parse.OPT).

The rules were made on the dev split by holding this reading against the register's block tree
(ltlaw/flatcheck.py); these tests only pin down what each rule does.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from ltlaw import flatcheck  # noqa: E402
from ltlaw import parse as P  # noqa: E402


def page(*blocks):
    return "<html><body><div class='WordSection1'>" + "".join(b if b.startswith("<") else f"<p>{b}</p>" for b in blocks) + "</div></body></html>"


def units(law, kind):
    return [(u["art"], u["part"], u["point"]) for u in law["units"] if u["kind"] == kind]


def parts(law, art):
    return [u for u in law["units"] if u["kind"] == "part" and u["art"] == art]


def test_heading_kept_in_a_heading_or_pre_tag_is_an_article():
    law = P.parse(page("1 straipsnis. Pirmas", "1. Tekstas.", "<h3>2 straipsnis. Antras</h3>", "1. Tekstas.",
                       "<pre>3 straipsnis. Trečias</pre>", "<pre>Tekstas be numerio.</pre>"))
    assert law["flat_page"] and [a for a, _, _ in units(law, "article")] == ["1", "2", "3"]
    assert law["structure_ok"] and [u["text"] for u in parts(law, "3")] == ["Tekstas be numerio."]


def test_chapter_heading_and_its_title_are_no_parts_of_the_article_before():
    law = P.parse(page("1 straipsnis. Pirmas", "1. Viena.", "2. Dvi.", "II SKYRIUS", "BENDROSIOS NUOSTATOS",
                       "2 straipsnis. Antras", "Tekstas.", "Antrasis skirsnis", "Skirsnio pavadinimas", "3 straipsnis. Trečias", "Tekstas."))
    assert units(law, "part") == [("1", "1", None), ("1", "2", None), ("2", "1", None), ("3", "1", None)]


def test_title_in_capitals_alone_ends_the_article():
    law = P.parse(page("1 straipsnis. Pirmas", "Tekstas.", "DVIDEŠIMT PIRMASIS SKIRSNIS", "Pavadinimas", "2 straipsnis. Antras", "Tekstas."))
    assert units(law, "part") == [("1", "1", None), ("2", "1", None)]


def test_placeholder_of_a_repealed_part_in_italics_stays_a_part():
    law = P.parse(page("1 straipsnis. Pirmas", "1. Viena.", "<p><i>2. Neteko galios nuo 2020-01-01</i></p>",
                       "<p><i>Straipsnio dalies pakeitimai:</i></p>", "3. Trys."))
    ps = parts(law, "1")
    assert [(u["part"], u["repealed"]) for u in ps] == [("1", None), ("2", "2020-01-01"), ("3", None)]
    assert [n["label"] for n in law["units"][0]["notes"]] == ["Straipsnio dalies pakeitimai:"]


def test_in_an_article_with_numbered_parts_a_paragraph_without_a_number_is_no_part():
    law = P.parse(page("1 straipsnis. Pirmas", "Įžanginiai straipsnio žodžiai.", "1. Viena:", "1) punktas;", "2) punktas.",
                       "Dalies tęsinys po punktų.", "2. Dvi.", "Antros dalies antra pastraipa."))
    assert units(law, "part") == [("1", "1", None), ("1", "2", None)]
    assert units(law, "point") == [("1", "1", "1"), ("1", "1", "2")]
    assert law["units"][0]["text"] == "Įžanginiai straipsnio žodžiai."
    assert parts(law, "1")[1]["text"] == "2. Dvi.\nAntros dalies antra pastraipa."
    assert law["anomalies"]["continued_paragraphs"] == 3


def test_in_an_article_without_numbers_every_paragraph_is_a_part_and_placeholders_do_not_swallow_the_next():
    law = P.parse(page("1 straipsnis. Pirmas", "Pirma dalis.", "Antra dalis.", "<p><i>3. Neteko galios nuo 2024-01-01</i></p>", "Kita dalis."))
    assert [(u["part"], u["implicit"], u["repealed"]) for u in parts(law, "1")] == [
        ("1", True, None), ("2", True, None), ("3", False, "2024-01-01"), ("3", True, None)]


def test_sentence_that_runs_on_in_a_new_paragraph_is_no_new_part():
    flat = P.parse(page("1 straipsnis. Pirmas", "Tas, kas padarė veiką,", "baudžiamas bauda.", "Kita dalis:", "a) pirmas;", "b) antras.",
                        "2 straipsnis. Ilgas pavadinimas, kuris", "tęsiasi kitoje eilutėje", "Tekstas."))
    assert units(flat, "part") == [("1", "1", None), ("1", "2", None), ("2", "1", None)]
    assert parts(flat, "1")[0]["text"] == "Tas, kas padarė veiką,\nbaudžiamas bauda."
    assert flat["units"][-2]["text"] == "tęsiasi kitoje eilutėje"  # the heading that runs on is kept with the article
    # the register's tree sometimes gives the sanction a block of its own: it is no second part there either
    tree = P.parse("<html><body><div id='part_1'><p>1 straipsnis. Pirmas</p><div id='part_2'><p>Tas, kas padarė veiką,</p></div>"
                   "<div id='part_3'><p>baudžiamas bauda.</p></div><div id='part_4'><p>Kita dalis.</p></div></div></body></html>")
    assert not tree["flat_page"] and units(tree, "part") == [("1", "1", None), ("1", "2", None)]
    assert tree["anomalies"]["lower_start_joined"] == 1 and [u["kind"] for u in tree["units"]] == ["article", "part", "sub", "part"]


def test_page_that_breaks_every_line_into_a_paragraph():
    law = P.parse(page("6 straipsnis. Amnestija netaikoma:", "1) už nusikaltimus, padarytus laisvės atėmimo vietose;",
                       "2) už valstybės išdavimą (Baudžiamojo kodekso 62", "straipsnis); kenkimą", "(Baudžiamojo kodekso 67 straipsnis); banditizmą (Baudžiamojo",
                       "kodekso 75 straipsnis);", "3) asmenims, kuriems jau buvo", "Taikyta amnestija."))
    assert units(law, "part") == [] and units(law, "point") == [("6", None, "1"), ("6", None, "2"), ("6", None, "3")]
    second = [u for u in law["units"] if u["point"] == "2"][0]["text"]
    assert "kodekso 62\nstraipsnis" in second and "(Baudžiamojo\nkodekso 75 straipsnis);" in second
    assert [u for u in law["units"] if u["point"] == "3"][0]["text"].endswith("buvo\nTaikyta amnestija.")


def test_cells_of_a_table_are_no_parts():
    law = P.parse(page("1 straipsnis. Pirmas", "1. Dydžiai nurodyti lentelėje.", "<table><tr><td><p>IŠ VISO</p></td><td><p>Šimtas eurų.</p></td></tr></table>", "2. Dvi."))
    assert units(law, "part") == [("1", "1", None), ("1", "2", None)] and law["anomalies"]["table_paragraphs_left_out"] == 2


def test_signature_ends_the_law_but_a_part_may_begin_with_the_same_words():
    law = P.parse(page("31 straipsnis. Kontrolė", "Respublikos Prezidentas ir Vyriausybė nepaprastosios padėties kontrolę vykdo per savo įgaliotus atstovus, "
                       "kurie turi teisę lankytis teritorijoje, kurioje įvesta nepaprastoji padėtis.", "Antra dalis.",
                       "Respublikos Prezidentas Vardas Pavardė", "Vilnius"))
    assert len(parts(law, "31")) == 2


def test_editorial_remarks_that_are_not_in_italics_are_notes():
    law = P.parse(page("1 straipsnis. Pirmas", "Vienintelė dalis.", "Straipsnio pakeitimai:", "{#19951221AA1153 ;} Nr. 1-1153, 95.12.21, Žin., 1996, Nr. 4-89 (96.01.12)",
                       "Nr. VIII-350, 97.07.02, Žin., 1997, Nr. 67-1657 (97.07.16)", "2 straipsnis. Antras", "Nr. 5 forma tvirtinama atskirai."))
    assert len(parts(law, "1")) == 1 and len(law["units"][0]["notes"]) == 3 and law["anomalies"]["plain_notes"] == 3
    assert [u["text"] for u in parts(law, "2")] == ["Nr. 5 forma tvirtinama atskirai."]  # such a line is a remark only under its label


def test_each_rule_can_be_switched_off_and_then_the_old_reading_comes_back():
    html = page("1 straipsnis. Pirmas", "1. Viena.", "Tęsinys.", "II SKYRIUS", "PAVADINIMAS", "2 straipsnis. Antras", "Tekstas.")
    try:
        P.OPT.update({k: False for k in P.OPT})
        assert len(parts(P.parse(html), "1")) == 4
    finally:
        P.OPT.update({k: True for k in P.OPT})
    assert len(parts(P.parse(html), "1")) == 1


def test_the_two_readings_are_compared_article_by_article():
    tree_page = ("<html><body><div id='part_1'><p>1 straipsnis. Pirmas</p><div id='part_2'><p>1. Viena:</p><div id='part_3'><p>1) punktas;</p></div>"
                 "<div id='part_4'><p>2) punktas.</p></div></div><div id='part_5'><p>2. Dvi.</p></div></div>"
                 "<div id='part_6'><p>2 straipsnis. Antras</p><div id='part_7'><p>Tekstas vienas.</p><p>Tekstas du.</p></div></div></body></html>")
    tree, flat = P.parse(tree_page), P.parse(flatcheck.hide_tree(tree_page))
    assert not tree["flat_page"] and flat["flat_page"]
    c, differ = flatcheck.compare(tree, flat)
    # article 2 has one part of two paragraphs and no numbers: without the tree this cannot be seen, and the comparison says so
    assert c["articles_both"] == 2 and c["parts_tree"] == 3 and c["parts_found"] == 3 and c["parts_invented"] == 1 and c["points_found"] == 2
    assert [d["art"] for d in differ] == ["2"] and differ[0]["parts_only_flat"] == ["2"] and c["laws_same"] == 0


def test_part_that_the_register_put_outside_its_article_is_not_reported_as_firmly_missing():
    """As in a real page of the dev split: the block of part 3 lies beside the article, not inside it, so the tree
    reading does not have it. Read without the tree, it is there - the finding stays, but only as a candidate."""
    from ltlaw import check as C
    from ltlaw import refs as R
    tree_page = ("<html><body><div id='part_0'><p>Įstatymas</p>"
                 "<div id='part_1'><p>1 straipsnis. Pirmas</p><div id='part_2'><p>1. Šio straipsnio 2 ir 3 dalyse nustatyta tvarka taikoma visiems.</p></div>"
                 "<div id='part_3'><p>2. Dvi.</p></div></div><div id='part_4'><p>3. Trys.</p></div>"
                 "<div id='part_5'><p>2 straipsnis. Antras</p><div id='part_6'><p>1. Šio straipsnio 5 dalyje nustatyta tvarka netaikoma.</p></div></div>"
                 "</div></body></html>")
    law = flatcheck.read(tree_page, "X")
    assert [u["part"] for u in parts(law, "1")] == ["1", "2"] and law["readings_differ"] == {(0, "1")}
    meta = {"doc_id": "X", "title": "Lietuvos Respublikos bandymo įstatymas", "priimtas": "2020-01-01", "flags": []}

    class NoTitles:
        def lookup(self, candidates):
            return None, []

    out = []
    for u in law["units"]:
        if u["kind"] == "part":
            for ref in R.extract(u["text"]):
                out += C.check_ref(ref, law, u, meta, lambda d: None, NoTitles())[1]
    by_part = {f["tgt"]["art"] + "/" + f["tgt"]["part"]: f for f in out}
    assert set(by_part) == {"1/3", "2/5"}
    assert by_part["1/3"]["tier"] == "candidate" and {"citing_readings_differ", "target_readings_differ"} <= set(by_part["1/3"]["weak"])
    assert by_part["2/5"]["tier"] == "strong"  # where both readings agree nothing changes


# --- rules found on real old pages, by holding the last page without a tree against the next edition that has one (docs/LOG.md 3.17)

def test_label_of_a_second_wording_is_a_note_and_both_wordings_stay():
    law = P.parse(page("1 straipsnis. Pirmas", "1. Viena.", "2 dalies redakcija iki 2014-12-31:", "2. Dvi, kaip buvo.",
                       "2 dalies redakcija nuo 2015-01-01:", "2. Dvi, kaip bus.", "Straipsnis papildomas 3 dalimi nuo 2015 m. sausio 1 d.:", "3. Trys.",
                       "2 straipsnis. Antras", "Vienintelė dalis.", "Straipsnio redakcija nuo 2015-01-01:", "Vienintelė dalis, kaip bus."))
    assert [u["part"] for u in parts(law, "1")] == ["1", "2", "2", "3"] and law["anomalies"]["wording_labels"] == 4
    assert all("redakcija" not in u["text"] and "papildomas" not in u["text"] for u in law["units"])
    assert len(parts(law, "2")) == 2  # in an article without numbers the label is no third part


def test_sentence_of_the_law_that_ends_with_a_date_is_no_label():
    law = P.parse(page("1 straipsnis. Pirmas", "Šis įstatymas įsigalioja nuo 2015 m. sausio 1 d.", "Nauja tvarka papildomai taikoma nuo 2015 m. sausio 1 d."))
    assert len(parts(law, "1")) == 2 and "wording_labels" not in law["anomalies"]


def test_asterisk_before_a_number_is_a_mark_of_the_editors():
    law = P.parse(page("1 straipsnis. Pirmas", "1. Viena.", "*2. Dvi.", "*1) punktas;", "*Pastaba: 2 dalis įsigalioja vėliau.",
                       "*1^1 straipsnis. Įterptas", "Tekstas.", "* žvaigždute pažymėta išnaša."))
    assert [a for a, _, _ in units(law, "article")] == ["1", "1^1"] and [u["part"] for u in parts(law, "1")] == ["1", "2"]
    assert units(law, "point") == [("1", "2", "1")] and law["anomalies"]["asterisk_numbers"] == 3 and law["structure_ok"]


def test_remark_of_the_editors_is_no_part_of_its_own():
    law = P.parse(page("1 straipsnis. Pirmas", "Vienintelė dalis.", "Pastaba. Šis straipsnis galioja iki 2014 m. gruodžio 31 d."))
    assert len(parts(law, "1")) == 1 and "Pastaba." in parts(law, "1")[0]["text"]


def test_remark_under_an_article_not_in_italics_is_a_note_with_a_block_tree_too():
    tree_page = ("<html><body><div id='part_0'><p>Įstatymas</p><div id='part_1'><p>1 straipsnis. Pirmas</p><p>Vienintelė dalis.</p>"
                 "<p>Straipsnio pakeitimai:</p><p>Nr. XII-864, 2014-05-08, paskelbta TAR 2014-05-20, i. k. 2014-05555</p></div>"
                 "<div id='part_2'><p>2 straipsnis. Antras</p><div id='part_3'><p>1. Viena.</p></div>"
                 "<div id='part_4'><p>Straipsnio pakeitimai:</p><p>Nr. XII-864, 2014-05-08, paskelbta TAR 2014-05-20, i. k. 2014-05555</p></div></div>"
                 "<div id='part_5'><p>3 straipsnis. Trečias</p><div id='part_6'><p>Vienintelė dalis.</p></div>"
                 "<div id='part_7'><p><i>Straipsnio pakeitimai:</i></p></div>"
                 "<div id='part_8'><p>Nr. XII-864, 2014-05-08, paskelbta TAR 2014-05-20, i. k. 2014-05555</p></div></div>"
                 "<div id='part_9'><p>4 straipsnis. Ketvirtas</p><div id='part_10'><p>Nr. 5 forma tvirtinama atskirai.</p></div></div>"
                 "</div></body></html>")
    law = P.parse(tree_page)
    assert not law["flat_page"] and len(parts(law, "1")) == 1 and [u["part"] for u in parts(law, "2")] == ["1"]
    assert len(parts(law, "3")) == 1 and len(parts(law, "4")) == 1  # a line "Nr. ..." is a remark only right under its label
    arts = [u for u in law["units"] if u["kind"] == "article"]
    assert [len(a["notes"]) for a in arts] == [1, 1, 2, 0] and flatcheck.read(tree_page)["readings_differ"] == frozenset()


def test_duplicate_number_says_whether_one_copy_is_only_a_repeal_mark():
    from ltlaw import check as C
    tree_page = ("<html><body><div id='part_0'><p>Įstatymas</p><div id='part_1'><p>1 straipsnis. Pirmas</p>"
                 "<div id='part_2'><p>1. Viena.</p></div><div id='part_3'><p>2. Neteko galios nuo 2020-01-01.</p></div>"
                 "<div id='part_4'><p>2. Dvi.</p></div><div id='part_5'><p>3. Trys.</p></div><div id='part_6'><p>3. Trys dar kartą.</p></div>"
                 "</div></div></body></html>")
    fs = C.structure_findings(P.parse(tree_page), {"doc_id": "X", "title": "Įstatymas", "flags": []})
    g1 = [f for f in fs if f["class"] == "G1"]
    assert len(g1) == 1 and g1[0]["duplicates"] == ["2", "3"] and g1[0]["copy_is_only_a_repeal_mark"] == ["2"]

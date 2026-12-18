"""The review page: order of seriousness and reading of a card."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ltlaw import review  # noqa: E402


def test_levels_run_from_silent_change_to_harmless():
    order = [review.level(c, f) for c, f in [("S3a", {}), ("S2", {}), ("C2", {}), ("G1", {}), ("S4a", {}), ("B2", {}),
                                               ("S1", {"then": "absent_then", "status": "missing"}), ("S1", {"status": "repealed"}),
                                               ("S1", {"status": "missing", "then": "existed_then"}), ("S5", {}), ("S6b", {})]]
    assert order == list(range(len(review.LEVELS)))


def test_card_is_read_into_parts():
    c = review.parse(["Aktas: Bandomasis įstatymas — 5 str. 2 d.", "Teiginys: nurodyto vieneto nėra", "Sakinys oficialiame puslapyje:",
                      "«2. Taikoma šio įstatymo 9 straipsnio", "3 dalis.»", "Nuoroda: „9 straipsnio 3 dalis“", "Nurodyta vieta dabar:",
                      "«9 straipsnis.", "Dalies „3.“ čia NĖRA.»", "Papildomai: abejonė", "Šaltinis: https://www.e-tar.lt/x"])
    assert (c["act"], c["place"], c["claim"]) == ("Bandomasis įstatymas", "5 str. 2 d.", "nurodyto vieneto nėra")
    assert c["ref"] == "9 straipsnio 3 dalis" and c["url"].endswith("/x") and c["extra"] == "abejonė"
    assert [lab for lab, _ in c["blocks"]] == ["Sakinys oficialiame puslapyje", "Nurodyta vieta dabar"]
    assert c["blocks"][0][1] == ["2. Taikoma šio įstatymo 9 straipsnio", "3 dalis."]


def test_reference_is_marked_and_text_is_escaped():
    h = review.block_html("Sakinys oficialiame puslapyje", ["Pagal <b> 75^2 straipsnio 3 dalį."], "75^2 straipsnio 3 dalį")
    assert "<mark>75<sup>2</sup> straipsnio 3 dalį</mark>" in h and "&lt;b&gt;" in h

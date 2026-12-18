"""Fixes made after the pilot: sums in moved text, article numbers of the codes in the second reader, re-issued cards."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ltlaw import cards as K  # noqa: E402
from ltlaw import serious as S  # noqa: E402
from ltlaw import verify as V  # noqa: E402


def test_amounts_are_sums_and_terms_not_addresses():
    a = S.amounts("2. Finansų maklerio įmonių, išskyrus nurodytas šio straipsnio 3, 4 ir 6 dalyse, pradinis kapitalas turi būti ne mažesnis kaip 730 tūkstančių eurų.")
    b = S.amounts("4. Finansų maklerio įmonės, išskyrus šio straipsnio 2, 3 ir 5 dalyse nurodytas įmones, pradinis kapitalas turi būti ne mažesnis kaip 150 tūkstančių eurų.")
    assert a == {("730", "tūk")} and b == {("150", "tūk")}
    assert S.amounts("pagal 2014 m. gegužės 15 d. Reglamento (ES) Nr. 600/2014 7, 14 ir 26 straipsnius ir 3 dalies 2 punktą") == set()
    assert S.amounts("per 30 darbo dienų") == S.amounts("per 30 dienų") == {("30", "die")}


def test_second_reader_reads_article_numbers_of_a_code():
    lines = ["1 straipsnis. Patvirtinimas", "Patvirtinti kodeksą.", "6.922 straipsnis. Kitas", "1. Pirma.", "6.923 straipsnis. Lėšų nurašymo eiliškumas",
             "Lėšos nurašomos pagal gavimo eilę.", "Straipsnio pakeitimai:", "6.924 straipsnis. Atsakomybė", "Tekstas."]
    v = K.target_view(lines, {"seg": 1, "art": "6.923", "part": "2", "point": None})
    assert v.startswith("6.923 straipsnis. Lėšų nurašymo eiliškumas") and "Dalies „2.“ straipsnyje NĖRA. Rastos dalys: nenumeruotas tekstas" in v
    assert "NĖRA" not in K.target_view(lines, {"seg": 1, "art": "6.922", "part": "1", "point": None})
    assert K.shown_title("Lietuvos Respublikos civilinio kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Civilinis kodeksas", {"seg": 1}) == "Civilinis kodeksas"
    assert K.shown_title("Lietuvos Respublikos bankų įstatymas", {"seg": 0}) == "Lietuvos Respublikos bankų įstatymas"


def test_votes_on_a_reissued_card_do_not_count(tmp_path):
    card = "# Kortelės: {}\n\nTaisyklė.\n\nAtsakyk.\n\n### abc123 · C2\nAktas: X — 1 str.\nTeiginys: nėra\nŠaltinis: u\n"
    (tmp_path / "cards").mkdir()
    for name in ("nuorodos-01", "recheck-01"):
        (tmp_path / "cards" / f"{name}.md").write_text(card.format(name), encoding="utf-8")
    for who, files in {"a": {"nuorodos-01": "no", "recheck-01": "yes"}, "b": {"nuorodos-01": "no", "recheck-01": "yes"}, "j": {"adjudication": "no"}}.items():
        (tmp_path / "verdicts" / who).mkdir(parents=True)
        for name, val in files.items():
            (tmp_path / "verdicts" / who / f"{name}.json").write_text(json.dumps([{"id": "abc123", "fact": val, "defect": val, "why": "x"}]), encoding="utf-8")
    V.final(str(tmp_path), "a", "b", "j")
    r = json.loads((tmp_path / "verification.json").read_text(encoding="utf-8"))["findings"][0]
    assert r["defect"] == "yes" and r["reissued"] and r["votes"]["j"] is None and not r["adjudicated"]


def test_card_of_a_numbering_finding_states_the_claim_and_shows_whole_units(tmp_path, monkeypatch):
    # in a code a part is two paragraphs (the act, then the penalty): a card showing only first lines left both verifiers unsure
    page = ("<html><body><p>266<sup>1</sup> straipsnis. Kontrabanda</p><p>1. Tas, kas gabeno,</p><p>baudžiamas bauda.</p>"
            "<p>3. Tas, kas sukėlė grėsmę,</p><p>baudžiamas laisvės atėmimu iki septynerių metų.</p>"
            "<p>4. Tas, kas gabeno labai didelį kiekį,</p><p>baudžiamas laisvės atėmimu iki dvylikos metų.</p><p>Straipsnio dalies numeracijos pakeitimas:</p>"
            "<p>4. Už šiame straipsnyje numatytas veikas atsako ir juridinis asmuo.</p><p>267 straipsnis. Kitas</p><p>1. Tekstas.</p></body></html>")
    monkeypatch.delenv("LTLAW_PAGES", raising=False)
    (tmp_path / "raw").mkdir()
    (tmp_path / "raw" / "X.html").write_text(page, encoding="utf-8")
    f = {"id": "g", "class": "G1", "tier": "candidate", "doc": "X", "law": "Kodeksas", "level": "part", "type": "duplicate",
         "host": {"art": "266^1", "part": None}, "duplicates": ["4"], "missing": [], "url": "u"}
    text = K.card(f, str(tmp_path), {})[0]
    assert "pažymėti tuo pačiu numeriu: 4" in text and "NERADO" not in text
    assert "numeriai iš eilės: 1, 3, 4, 4" in text
    assert "labai didelį kiekį, | baudžiamas laisvės atėmimu iki dvylikos metų." in text and "atsako ir juridinis asmuo.»" in text
    assert "267 straipsnis" not in text

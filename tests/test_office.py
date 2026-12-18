"""An edition the register offers only as a file: what is carried over, what is refused, and that nothing is silent."""
import io
import json
import os
import sys
import urllib.error
import zipfile

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from ltlaw import fetch as F  # noqa: E402
from ltlaw import history as H  # noqa: E402
from ltlaw import office as O  # noqa: E402
from ltlaw import store  # noqa: E402
from ltlaw.parse import parse  # noqa: E402

NS = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'
LAW = (
    '<w:p><w:r><w:t>1 straipsnis. Pavadinimas</w:t></w:r></w:p>'
    '<w:p><w:r><w:t xml:space="preserve">1. Pirma dalis pagal 5</w:t></w:r><w:r><w:rPr><w:vertAlign w:val="superscript"/></w:rPr><w:t>1</w:t></w:r>'
    '<w:r><w:t xml:space="preserve"> straipsnį.</w:t></w:r></w:p>'
    '<w:p><w:pPr><w:pStyle w:val="Pastaba"/></w:pPr><w:r><w:t>Straipsnio pakeitimai:</w:t></w:r></w:p>'  # italic through its style
    '<w:p><w:r><w:rPr><w:i/></w:rPr><w:t xml:space="preserve">Nr. </w:t></w:r>'
    '<w:fldSimple w:instr=" HYPERLINK https://www.e-tar.lt/portal/legalAct.html?documentId=abc123456789 "><w:r><w:rPr><w:i/></w:rPr><w:t>XV-1</w:t></w:r></w:fldSimple>'
    '<w:r><w:rPr><w:i/></w:rPr><w:t>, 2026-01-01</w:t></w:r></w:p>'
    '<w:p><w:r><w:t>2 straipsnis. Antras</w:t><w:cr/><w:t>Vienintelė dalis su minkš</w:t><w:softHyphen/><w:t>tuoju brūkšneliu,</w:t><w:br/><w:t>ta pati pastraipa.</w:t></w:r></w:p>'
    '<w:tbl><w:tr><w:tc><w:p><w:r><w:t>Langelis</w:t></w:r></w:p></w:tc></w:tr></w:tbl>')
STYLES = '<w:style w:type="paragraph" w:styleId="Pastaba"><w:basedOn w:val="Kursyvas"/></w:style><w:style w:type="paragraph" w:styleId="Kursyvas"><w:rPr><w:i/></w:rPr></w:style>'


def docx(body, styles=STYLES):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        z.writestr("word/document.xml", f"<w:document {NS}><w:body>{body}</w:body></w:document>")
        z.writestr("word/styles.xml", f"<w:styles {NS}>{styles}</w:styles>")
    return buf.getvalue()


def test_docx_text_italics_superscripts_links_and_line_ends_are_carried_over():
    page, notes = O.docx_page(docx(LAW))
    assert not O.blocking(notes) and notes["text_not_carried"] == 0
    ps = O.paragraphs(page.decode("utf-8"))
    assert [t for t, _ in ps] == ["1 straipsnis. Pavadinimas", "1. Pirma dalis pagal 5^1 straipsnį.", "Straipsnio pakeitimai:", "Nr. XV-1, 2026-01-01",
                                  "2 straipsnis. Antras", "Vienintelė dalis su minkš­tuoju brūkšneliu, ta pati pastraipa.", "Langelis"]
    assert [it for _, it in ps] == [False, False, True, True, False, False, False]
    assert "documentId=abc123456789" in page.decode("utf-8") and "<table>" in page.decode("utf-8")
    law = parse(page.decode("utf-8"), "X")
    assert law["flat_page"] and law["structure_ok"] and [u["num"] for u in law["units"] if u["kind"] == "article"] == ["1", "2"]
    assert [n["label"] for n in law["units"][0]["notes"]] == ["Straipsnio pakeitimai:", "Nr. XV-1, 2026-01-01"]


@pytest.mark.parametrize("extra, why", [
    ('<w:p><w:del><w:r><w:delText>buvo</w:delText></w:r></w:del><w:ins><w:r><w:t>yra</w:t></w:r></w:ins></w:p>', "tracked_changes"),
    ('<w:p><w:pPr><w:numPr><w:ilvl w:val="0"/><w:numId w:val="3"/></w:numPr></w:pPr><w:r><w:t>Dalis be savo numerio</w:t></w:r></w:p>', "auto_numbered"),
    ('<w:p><w:r><w:t>Žr. išnašą</w:t><w:footnoteReference w:id="2"/></w:r></w:p>', "note_references"),
    ('<w:p><w:r><w:t>pirkimo</w:t><w:sym w:font="Symbol" w:char="F02D"/><w:t>pardavimo</w:t></w:r></w:p>', "symbols"),
    ('<w:p><w:nezinomas><w:r><w:t>tekstas nežinomoje vietoje</w:t></w:r></w:nezinomas></w:p>', "text_not_carried"),
])
def test_a_docx_that_cannot_be_carried_over_completely_says_so(extra, why):
    _, notes = O.docx_page(docx(LAW + extra))
    assert why in O.blocking(notes)


def test_doc_the_line_break_inside_a_paragraph_is_put_back_and_a_mismatch_is_counted():
    book = "<book><bookinfo><date>x</date></bookinfo><chapter><para>1997 m. Nr. VIII-454Vilnius</para><para>\n</para><para>1 straipsnis. <emphasis>Kursyvas</emphasis></para></chapter></book>"
    page, notes = O.doc_page_from(book.encode(), "1997 M. NR. VIII-454\nVILNIUS\n\n      1 straipsnis. Kursyvas\n")
    assert [t for t, _ in O.paragraphs(page.decode("utf-8"))] == ["1997 m. Nr. VIII-454 Vilnius", "1 straipsnis. Kursyvas"]
    assert notes["line_breaks_restored"] == 1 and not O.blocking(notes) and "<i>Kursyvas</i>" in page.decode("utf-8")
    _, notes = O.doc_page_from(book.encode(), "1997 M. NR. VIII-454\nVILNIUS\n\n1.\n1 straipsnis. Kursyvas\n")  # a number only the plain reading has
    assert "lines_only_in_text_reading" in O.blocking(notes)
    _, notes = O.doc_page_from(book.encode(), "1997 M. NR. VIII-454\nVILNIUS\n\n1 straipsnis. Kitas tekstas\n")
    assert "unaligned_paragraphs" in O.blocking(notes)


def server(monkeypatch, tmp_path, pages):
    monkeypatch.delenv("LTLAW_PAGES", raising=False)
    monkeypatch.delenv("LTLAW_OFFLINE", raising=False)
    asked = []

    def get(url):
        path = url.replace(F.BASE, "")
        asked.append(path)
        if path not in pages:
            raise urllib.error.HTTPError(url, 404, "Not Found", {}, None)
        return pages[path] if isinstance(pages[path], bytes) else pages[path].encode("utf-8")

    monkeypatch.setattr(F, "_get", get)
    monkeypatch.setattr(H, "_get", get)
    data = tmp_path / "data"
    data.mkdir(parents=True)
    return str(data), asked


FILE_LINK = '<a href="/rs/actualedition/A/a1/format/MSO2010_DOCX/">DOCX</a> <a href="/rs/actualedition/A/a1/format/ISO_PDF/">PDF</a>'
FRAME = '<iframe id="legalActFrame" src="/rs/actualedition/A/a1/" frameborder="0">'


def test_an_edition_without_a_page_is_made_from_its_file_and_both_are_kept_with_their_hashes(tmp_path, monkeypatch):
    data, asked = server(monkeypatch, tmp_path, {"/portal/lt/legalAct/A/a1": FILE_LINK, "/rs/actualedition/A/a1/format/MSO2010_DOCX/": docx(LAW)})
    p = H.fetch_edition("A", "a1", data)
    assert asked == ["/rs/actualedition/A/a1/", "/portal/lt/legalAct/A/a1", "/rs/actualedition/A/a1/format/MSO2010_DOCX/"]
    assert store.has(p) and store.read(store.page(data, "editions", "A", "a1.docx")) == docx(LAW)
    rec = json.load(open(f"{data}/editions/A/converted.json", encoding="utf-8"))["a1"]
    assert rec["format"] == "MSO2010_DOCX" and rec["notes"]["text_not_carried"] == 0 and store.check(data)
    del asked[:]
    H.fetch_edition("A", "a1", data)
    assert asked == []  # stored: nothing is asked for again
    store.save(store.page(data, "editions", "A", "a1.docx"), b"something else")
    assert not store.check(data)  # the file a page was made from is checked as well


def test_the_file_is_not_used_when_the_register_shows_a_page_or_when_it_cannot_be_carried_over(tmp_path, monkeypatch):
    data, _ = server(monkeypatch, tmp_path, {"/portal/lt/legalAct/A/a1": FRAME + FILE_LINK, "/rs/actualedition/A/a1/format/MSO2010_DOCX/": docx(LAW)})
    with pytest.raises(ValueError, match="shows a page"):  # the page was missing for a moment only
        H.fetch_edition("A", "a1", data)
    bad = docx(LAW + '<w:p><w:ins><w:r><w:t>yra</w:t></w:r></w:ins></w:p>')
    data, _ = server(monkeypatch, tmp_path / "second", {"/portal/lt/legalAct/A/a1": FILE_LINK, "/rs/actualedition/A/a1/format/MSO2010_DOCX/": bad})
    with pytest.raises(ValueError, match="cannot be carried over completely"):
        H.fetch_edition("A", "a1", data)
    assert not store.has(store.page(data, "editions", "A", "a1.html")) and not os.path.exists(f"{data}/editions/A/converted.json")
    data, _ = server(monkeypatch, tmp_path / "third", {"/portal/lt/legalAct/A/a1": '<a href="/rs/actualedition/A/a1/format/ISO_PDF/">PDF</a>'})
    with pytest.raises(ValueError, match="no file in a format that is read"):
        H.fetch_edition("A", "a1", data)


def test_the_adopted_text_never_stands_in_for_an_edition_in_force_that_has_no_page(tmp_path, monkeypatch):
    adopted = '<html><body><p class="MsoNormal">1 straipsnis. Pirminis</p></body></html>'
    data, _ = server(monkeypatch, tmp_path, {
        "/portal/lt/legalAct/A/asr": FILE_LINK, "/rs/actualedition/A/a1/format/MSO2010_DOCX/": docx(LAW),  # in force, but only as a file
        "/portal/lt/legalAct/B/asr": '<iframe id="legalActFrame" src="/rs/legalact/B/">', "/portal/lt/legalAct/B": '<iframe id="legalActFrame" src="/rs/legalact/B/">',
        "/rs/legalact/B/": adopted})  # never consolidated: the adopted text is the text in force
    text, meta = F.fetch_law("A", data)
    assert meta["kind"] == "suvestine" and meta["converted_from"] == "MSO2010_DOCX" and meta["edition"] == "a1" and "2 straipsnis. Antras" in text
    assert store.has(store.page(data, "editions", "A", "a1.html")) and store.check(data)
    text, meta = F.fetch_law("B", data)
    assert meta["kind"] == "original" and "converted_from" not in meta and "Pirminis" in text


def test_a_law_stored_with_the_adopted_text_although_an_edition_was_in_force_is_named(tmp_path, monkeypatch):
    monkeypatch.delenv("LTLAW_PAGES", raising=False)
    data = tmp_path / "data"
    for sub in ("raw", "editions/A", "editions/B", "editions/C"):
        (data / sub).mkdir(parents=True)
    (data / "corpus.csv").write_text("doc_id,title\nA,a\nB,b\nC,c\n", encoding="utf-8")
    for doc, kind, since in (("A", "original", "2026-05-01"), ("B", "original", "2027-01-01"), ("C", "suvestine", "2026-05-01")):
        store.write_json(str(data / "raw" / f"{doc}.json"), {"doc_id": doc, "kind": kind, "fetched_at": "2026-12-11T11:29:45"})
        store.write_json(str(data / "editions" / doc / "index.json"), [{"id": "x", "from": since}])
    assert O.stale(str(data)) == ["A"]  # B's only edition comes into force later, C is stored as an edition

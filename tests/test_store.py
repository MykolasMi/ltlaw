"""The page store: a compressed page must read back exactly as the plain file would, and a page must never go missing quietly."""
import hashlib
import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from ltlaw import store  # noqa: E402


def test_compressed_page_reads_like_the_plain_file(tmp_path):
    raw = "1 straipsnis.\r\nĄžuolas\rpabaiga\n".encode("utf-8") + b"\xff"
    plain = tmp_path / "plain.html"
    plain.write_bytes(raw)
    p = str(tmp_path / "packed" / "a.html")
    assert not store.has(p)
    store.save(p, raw)
    assert store.has(p) and not os.path.exists(p) and os.path.exists(p + ".gz")
    assert store.read(p) == raw
    # line ends and undecodable bytes are treated as open() treats them: the parser sees the same text as before
    assert store.text(p, "replace") == open(plain, encoding="utf-8", errors="replace").read()
    with pytest.raises(UnicodeDecodeError):
        store.text(p)


def test_missing_pages_folder_is_an_error_not_an_empty_corpus(tmp_path, monkeypatch):
    monkeypatch.delenv("LTLAW_PAGES", raising=False)
    (tmp_path / "pages.path").write_text(str(tmp_path / "gone") + "\n", encoding="utf-8")
    with pytest.raises(FileNotFoundError):
        store.page(str(tmp_path), "raw", "x.html")


def test_copy_then_drop_removes_only_pages_with_an_identical_copy(tmp_path, monkeypatch):
    monkeypatch.delenv("LTLAW_PAGES", raising=False)
    data, dest = tmp_path / "data", tmp_path / "pages"
    (data / "raw").mkdir(parents=True)
    (data / "editions" / "X").mkdir(parents=True)
    (data / "raw" / "a.html").write_bytes(b"<p>a</p>")
    (data / "raw" / "a.json").write_text('{"sha256": "%s"}' % hashlib.sha256(b"<p>a</p>").hexdigest(), encoding="utf-8")
    (data / "editions" / "X" / "e1.html").write_bytes(b"<p>e</p>")
    store.copy(str(data), str(dest))
    (data / "editions" / "X" / "e1.html").write_bytes(b"<p>changed after the copy</p>")
    store.drop(str(data))
    assert not (data / "raw" / "a.html").exists() and (data / "raw" / "a.json").exists()
    assert (data / "editions" / "X" / "e1.html").exists()
    assert store.text(store.page(str(data), "raw", "a.html")) == "<p>a</p>"
    assert store.check(str(data))


def test_edition_hashes_are_recorded_and_checked(tmp_path, monkeypatch):
    monkeypatch.delenv("LTLAW_PAGES", raising=False)
    data = tmp_path / "data"
    (data / "editions" / "X").mkdir(parents=True)
    store.save(store.page(str(data), "editions", "X", "e1.html"), b"<p>one</p>")
    store.save(store.page(str(data), "editions", "X", "e2.html"), b"<p>two</p>")
    store.note_sha(str(data), "X", "e1", b"<p>one</p>")
    store.hashes(str(data))  # e2 had none
    assert store.sha_list(str(data), "X")[1] == {"e1": hashlib.sha256(b"<p>one</p>").hexdigest(), "e2": hashlib.sha256(b"<p>two</p>").hexdigest()}
    assert store.check(str(data))
    store.save(store.page(str(data), "editions", "X", "e2.html"), b"<p>two, altered</p>")
    assert not store.check(str(data))


def test_acts_linked_on_an_edition_page_are_found_in_both_address_forms(tmp_path, monkeypatch):
    # the official pages use legalAct.html?documentId=<id>; a pattern that knew only legalAct/<id> found nothing on any page
    from ltlaw import consol
    monkeypatch.delenv("LTLAW_PAGES", raising=False)
    page = ('<p>1 straipsnis.</p><p><i>Nr. <a href="https://www.e-tar.lt/portal/legalAct.html?documentId=7ccc7482d9b411f08918e1adc7c5b1ec"><span>XV-655</span></a>, 2025-12-11</i></p>'
            '<p><a href="/portal/lt/legalAct/TAR.0123456789AB/asr">XI-1</a> <a href="https://www.e-tar.lt/portal/legalAct.html?documentId=TAR.SELF00000000">pats</a></p>')
    store.save(store.page(str(tmp_path), "editions", "TAR_SELF00000000", "e1.html"), page.encode("utf-8"))
    assert consol.page_links("TAR.SELF00000000", "e1", str(tmp_path)) == {"7ccc7482d9b411f08918e1adc7c5b1ec": "XV-655", "TAR.0123456789AB": "XI-1"}

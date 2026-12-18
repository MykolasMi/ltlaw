"""The download of every law's editions: order, repeatability, and what happens to an answer that is not a page."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from ltlaw import history as H  # noqa: E402
from ltlaw import pilot_fetch as PF  # noqa: E402
from ltlaw import store  # noqa: E402

LAWS = {  # doc id -> (title, edition ids with their dates)
    "A": ("Lietuvos Respublikos pirmas įstatymas", [("a1", "2016-01-01"), ("a2", "2017-01-01")]),
    "B": ("Lietuvos Respublikos bandomasis kodeksas", [("b1", "2014-01-01"), ("b0", "2013-01-01")]),
    "C": ("Lietuvos Respublikos trečias įstatymas", [("c1", "2016-01-01"), ("c2", "2017-01-01"), ("c3", "2018-01-01")]),
    "D": ("Lietuvos Respublikos niekada nekeistas įstatymas", []),
}


def setup(tmp_path, monkeypatch, cut_off=(), no_list=(), notice=()):
    monkeypatch.delenv("LTLAW_PAGES", raising=False)
    monkeypatch.delenv("LTLAW_OFFLINE", raising=False)
    monkeypatch.setattr(PF.time, "sleep", lambda s: None)
    data = tmp_path / "data"
    data.mkdir()
    (data / "corpus.csv").write_text("doc_id,title,pilot\n" + "".join(f"{d},{t},\n" for d, (t, _) in LAWS.items()), encoding="utf-8")
    asked = []

    def get(url):
        asked.append(url.split("/portal/lt/")[-1].split("/rs/")[-1])
        if "legalActEditions" in url:
            doc = url.rsplit("/", 1)[1]
            if doc in no_list:
                return b"<html>Some other page</html>"
            return ("Suvestinių redakcijų sąrašas pagal datą: "  # as on the real page: no document id unless an edition is linked
                    + "".join(f'<a href="/portal/lt/legalAct/{doc}/{e}">Suvestinė nuo {d}</a>' for e, d in LAWS[doc][1])).encode()
        eid = url.rstrip("/").rsplit("/", 1)[1]
        if eid in notice:  # what the site showed during its maintenance of 2026-12-11..13, here with an ordinary status
            return '<!DOCTYPE html>\n<html lang="lt"><body>Atnaujinimo darbai</body></html>'.encode()
        return b"<html>half of the pa" if eid in cut_off else f'<html><body><p class="MsoNormal">{eid}</p></body></html>'.encode()

    monkeypatch.setattr(H, "_get", get)
    return str(data), asked


def test_all_laws_codes_first_then_most_amended_and_only_whole_pages_are_kept(tmp_path, monkeypatch):
    data, asked = setup(tmp_path, monkeypatch, cut_off={"c2"})
    PF.editions(PF.Gentle(data), data, "all:100")
    pages = [a for a in asked if a.startswith("actualedition")]
    # the code first (only its last edition before 2015), then the law with most editions; the unchanged law asks for nothing
    assert pages == ["actualedition/B/b1/", "actualedition/C/c1/", "actualedition/C/c2/", "actualedition/C/c3/", "actualedition/A/a1/", "actualedition/A/a2/"]
    assert not store.has(store.page(data, "editions", "C", "c2.html"))  # the cut-off answer was not stored
    done = json.load(open(f"{data}/pilot_editions_all.json", encoding="utf-8"))
    assert done["laws_with_full_edition_history"] == ["B", "A"] and done["laws_with_pages_missing"] == ["C"]
    assert store.check(data)  # every stored page has its SHA-256


def test_a_second_run_asks_only_for_what_is_missing(tmp_path, monkeypatch):
    data, asked = setup(tmp_path, monkeypatch, cut_off={"c2"})
    PF.editions(PF.Gentle(data), data, "all:100")
    del asked[:]
    monkeypatch.setattr(H, "_get", lambda url: (asked.append(url), b'<html><body><p class="MsoNormal">c2</p></body></html>')[1])
    PF.editions(PF.Gentle(data), data, "all:100")
    assert [a.split("/rs/")[1] for a in asked] == ["actualedition/C/c2/"]
    assert json.load(open(f"{data}/pilot_editions_all.json", encoding="utf-8"))["laws_with_pages_missing"] == []


def test_the_sites_notice_page_is_not_stored_as_an_edition(tmp_path, monkeypatch):
    data, asked = setup(tmp_path, monkeypatch, notice={"a2"})
    PF.editions(PF.Gentle(data), data, "all:100")
    assert not store.has(store.page(data, "editions", "A", "a2.html")) and "a2" not in store.sha_list(data, "A")[1]
    assert store.has(store.page(data, "editions", "A", "a1.html"))
    assert json.load(open(f"{data}/pilot_editions_all.json", encoding="utf-8"))["laws_with_pages_missing"] == ["A"]


def test_a_page_that_is_not_an_edition_list_is_not_recorded_as_no_editions(tmp_path, monkeypatch):
    data, asked = setup(tmp_path, monkeypatch, no_list={"A"})
    PF.editions(PF.Gentle(data), data, "all:100")
    assert not os.path.exists(f"{data}/editions/A/index.json")
    assert json.load(open(f"{data}/pilot_editions_all.json", encoding="utf-8"))["laws_without_edition_list"] == ["A"]
    assert os.path.exists(f"{data}/editions/D/index.json")  # a real list with no editions is recorded


def test_what_a_shutdown_in_the_middle_leaves_behind_is_repaired_by_the_next_run(tmp_path, monkeypatch):
    data, asked = setup(tmp_path, monkeypatch)
    PF.editions(PF.Gentle(data), data, "all:100")
    with open(f"{data}/editions/A/index.json", "w") as f:  # a list cut off
        f.write('[{"id": "a1", "fr')
    with open(f"{data}/editions/C/sha256.json", "w") as f:  # a hash file cut off
        f.write('{"c1": "ab')
    os.remove(f"{data}/editions/B/sha256.json")  # a page stored, its hash not written yet
    with open(store.page(data, "editions", "A", "a9.html") + ".gz.part", "wb") as f:  # half a page
        f.write(b"\x1f\x8b half")
    del asked[:]
    PF.editions(PF.Gentle(data), data, "all:100")
    assert asked == ["legalActEditions/A"]  # only the cut-off list is asked for again, no page twice
    assert set(store.sha_list(data, "C")[1]) == {"c1", "c2", "c3"} and set(store.sha_list(data, "B")[1]) == {"b1"}
    assert not store.has(store.page(data, "editions", "A", "a9.html")) and store.check(data)
    done = json.load(open(f"{data}/pilot_editions_all.json", encoding="utf-8"))
    assert sorted(done["laws_with_full_edition_history"]) == ["A", "B", "C"] and done["laws_with_pages_missing"] == []


def test_five_failures_in_a_row_stop_the_download(tmp_path, monkeypatch):
    data, asked = setup(tmp_path, monkeypatch)
    lists = H._get

    def refuse(url):  # the edition lists arrive, every page is refused
        if "legalActEditions" in url:
            return lists(url)
        asked.append(url)
        raise OSError("HTTP Error 403: Forbidden")

    monkeypatch.setattr(H, "_get", refuse)
    try:
        PF.editions(PF.Gentle(data), data, "all:100")
        stopped = False
    except SystemExit:
        stopped = True
    assert stopped and len([a for a in asked if "actualedition" in a]) == 5  # 6 pages were wanted

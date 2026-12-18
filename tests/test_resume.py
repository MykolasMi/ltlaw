"""Long runs go on where they were cut (ltlaw/resume.py); every run takes its laws by one rule (corpus.chosen)."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from ltlaw import resume  # noqa: E402
from ltlaw.corpus import chosen  # noqa: E402


def test_a_cut_run_goes_on_and_a_half_written_line_is_dropped(tmp_path):
    p = str(tmp_path / "progress.jsonl")
    log = resume.Log(p, {"role": "dev"})
    assert log.done == {} and log.resumed == 0
    got = log.put("A", {"findings": [{"src": ("x", 1)}], "tally": {"laws": 1}})
    assert got == {"findings": [{"src": ["x", 1]}], "tally": {"laws": 1}}  # as it will be read back
    log.put("B", {"findings": [], "tally": {"laws": 1}})
    with open(p, "a", encoding="utf-8") as f:
        f.write('{"doc": "C", "result": {"findi')  # the computer was switched off here
    again = resume.Log(p, {"role": "dev"})
    assert list(again.done) == ["A", "B"] and again.resumed == 2 and again.today == log.today
    again.put("C", {"findings": [], "tally": {}})
    assert [json.loads(line).get("doc") for line in open(p, encoding="utf-8")] == [None, "A", "B", "C"]


def test_checkpoints_of_other_arguments_or_other_code_are_not_used(tmp_path, monkeypatch):
    p = str(tmp_path / "progress.jsonl")
    resume.Log(p, {"role": "dev"}).put("A", {"tally": {}})
    assert resume.Log(p, {"role": "test"}).done == {}
    resume.Log(p, {"role": "test"}).put("A", {"tally": {}})
    monkeypatch.setattr(resume, "code_sha", lambda: "other code")
    assert resume.Log(p, {"role": "test"}).done == {}


def test_the_day_of_the_first_start_stays_the_day_of_the_run(tmp_path):
    p = str(tmp_path / "progress.jsonl")
    log = resume.Log(p, {"role": "dev"})
    head = json.loads(open(p, encoding="utf-8").readline())
    head["today"] = "2020-02-02"
    open(p, "w", encoding="utf-8").write(json.dumps(head) + "\n")
    assert resume.Log(p, {"role": "dev"}).today == "2020-02-02" != log.today


def test_which_laws_a_run_takes():
    rows = [{"doc_id": "a", "split": "dev", "pilot": ""}, {"doc_id": "b", "split": "dev", "pilot": "fin-dev"},
            {"doc_id": "c", "split": "test", "pilot": "fin-test"}, {"doc_id": "d", "split": "test", "pilot": ""}]
    ids = lambda role: [r["doc_id"] for r in chosen(rows, role)]  # noqa: E731
    assert ids("dev") == ["a", "b"] and ids("all") == ["a", "b", "c", "d"]
    assert ids("test") == ["d"]  # a law spent in a pilot test never returns to the held-out half
    assert ids("pilot:fin-test") == ids("fin-test") == ["c"] and ids("nothing") == []


def test_act_under_an_old_id_is_not_asked_for(tmp_path, monkeypatch):
    """Acts linked under an id of the Seimas database get no request and do not count as failed downloads."""
    import pytest
    from ltlaw import consol, store
    asked = []
    monkeypatch.setattr(store, "root", lambda data_dir: str(tmp_path / "pages"))
    monkeypatch.setattr(consol, "_get", lambda url: asked.append(url) or (_ for _ in ()).throw(OSError("down")))
    monkeypatch.setattr(consol, "_failed", [0])
    monkeypatch.setattr(consol, "_bad", set())
    monkeypatch.delenv("LTLAW_NO_ACTS", raising=False)
    for _ in range(7):
        with pytest.raises(consol.NotServed):
            consol.act_text("TAIS.226059", str(tmp_path))
    assert asked == [] and consol._failed[0] == 0
    for _ in range(3):  # a failed download is not repeated in the same start
        with pytest.raises(OSError):
            consol.act_text("0123456789abcdef0123456789abcdef", str(tmp_path))
    assert len(asked) == 1 and consol._failed[0] == 1


def test_sample_takes_every_strong_finding_and_is_repeatable():
    from ltlaw import sample
    fs = [{"id": f"a{i:03d}", "class": "A2", "tier": "strong" if i < 3 else "candidate"} for i in range(40)]
    fs += [{"id": f"d{i:03d}", "class": "D", "tier": "candidate", "weak": ["citing_law_spent"] if i < 30 else []} for i in range(36)]
    fs += [{"id": f"s{i:03d}", "class": "S5", "tier": "candidate", "evidence": {"institution": "X" if i < 9 else "Y"}} for i in range(12)]
    fs += [{"id": "g1", "class": "G2", "tier": "info"}, {"id": "i1", "class": "S2", "tier": "info"}]
    got, table = sample.pick(fs, 10, "7")
    ids = [f["id"] for f in got]
    assert {"a000", "a001", "a002"} <= set(ids) and len([i for i in ids if i.startswith("a")]) == 13
    d = [f for f in got if f["class"] == "D"]
    assert len(d) == 6 and sum("citing_law_spent" in f["weak"] for f in d) == 3  # a weak class: half of 10, in two strata of 3
    more = [f["id"] for f in sample.pick(fs, 20, "7")[0]]
    assert set(ids) <= set(more) and len(more) > len(ids)  # a larger sample contains the smaller one
    assert table["A2"][""]["order"][:10] == sorted((i for i in ids if i.startswith("a") and i > "a002"), key=table["A2"][""]["order"].index)
    assert len([f for f in got if f["class"] == "S5"]) == 2  # one mention per institution
    assert not [f for f in got if f["tier"] == "info"]
    assert ids == [f["id"] for f in sample.pick(list(reversed(fs)), 10, "7")[0]]  # same seed, same sample, whatever the input order
    assert ids != [f["id"] for f in sample.pick(fs, 10, "8")[0]]
    one = table["D"]["one_off_act"]
    assert (one["candidates"], one["candidates_sampled"], len(one["order"])) == (30, 3, 30)


def test_lost_superscript_is_not_a_strong_finding():
    from ltlaw import check as C
    f = {"weak": [], "tier": "strong"}
    C._hint(f, "15^2")
    assert f["tier"] == "candidate" and f["weak"] == ["maybe_lost_superscript"] and f["hint_lost_superscript"] == "15^2"
    g = {"weak": [], "tier": "strong"}
    C._hint(g, None)
    assert g["tier"] == "strong" and g["weak"] == [] and g["hint_lost_superscript"] is None


def test_when_a_stale_legal_basis_is_strong():
    from ltlaw import serious as S
    base = {"law": "Lietuvos bankas 2016-01-14 nutarimas Nr. 03-2: Dėl taisyklių patvirtinimo", "basis_date": "2016-01-14", "repealed_from": ""}
    assert S.s1_weak(dict(base, status="missing", then="existed_then")) == []
    assert S.s1_weak(dict(base, status="missing", then="absent_then")) == ["basis_not_seen_then"]
    assert S.s1_weak(dict(base, status="missing", then="unreadable_then")) == ["basis_not_seen_then"]
    assert S.s1_weak(dict(base, status="repealed", then="unreadable_then", repealed_from="2019-05-01")) == []  # repealed later, so it was there
    assert S.s1_weak(dict(base, status="repealed", then="unreadable_then", repealed_from="2015-01-01")) == ["basis_not_seen_then"]
    yearly = dict(base, basis_date="2012-03-28", law="Lietuvos banko valdyba 2012-03-28 nutarimas Nr. 03-74: Dėl įmokų dydžių 2012 metams")
    assert S.s1_weak(dict(yearly, status="repealed", then="unreadable_then", repealed_from="2015-12-03")) == ["citing_act_for_one_year"]
    assert S.s1_weak(dict(base, status="law_not_in_force")) == []


def test_reference_ahead_is_not_counted_as_strong():
    from ltlaw import sample
    fs = [{"id": "a", "class": "C2", "tier": "strong", "weak": []}, {"id": "b", "class": "C2", "tier": "strong", "weak": []}]
    got = sample.settled(fs, {"a": "not_yet_in_force", "b": "removed_without_placeholder"})
    assert [(f["id"], f["tier"]) for f in got] == [("a", "candidate"), ("b", "strong")]
    assert got[0]["weak"] == ["target_not_yet_in_force"] and got[0]["tier_before_history"] == "strong" and fs[0]["tier"] == "strong"


def test_a_claim_repeated_in_one_sentence_is_one_finding():
    from ltlaw import serious as S
    a = {"id": "x", "class": "B2"}
    got = S.once([a, {"id": "y", "class": "S2"}, {"id": "x", "class": "B2"}, {"id": "x", "class": "B2"}])
    assert [f["id"] for f in got] == ["x", "y"] and got[0]["times"] == 3 and "times" not in got[1]


def test_duplicate_number_sample_has_two_groups_and_its_card_names_the_article():
    from ltlaw import cards, sample
    fs = [{"id": f"m{i}", "class": "G1", "tier": "candidate", "copy_is_only_a_repeal_mark": i % 2 == 0} for i in range(30)]
    chosen, table = sample.pick(fs, 10, "s")
    assert len(chosen) == 10 and table["G1"]["one_copy_is_a_repeal_mark"]["candidates_sampled"] == 5 and table["G1"]["two_copies_with_text"]["candidates_sampled"] == 5
    f = {"id": "g", "class": "G1", "tier": "candidate", "doc": "no-such-doc", "law": "Bandomasis įstatymas", "level": "article", "type": "duplicate",
         "seg": 0, "num": "48", "units": [1, 2], "copy_is_only_a_repeal_mark": False}
    got = cards.card(f, "data", {})
    text = got if isinstance(got, str) else next(x for x in got if isinstance(x, str))
    assert "straipsnis Nr. 48" in text and "du straipsniai pažymėti tuo pačiu numeriu: 48" in text and "None str." not in text


def test_freeze_notices_a_changed_file(tmp_path):
    from ltlaw import freeze
    (tmp_path / "ltlaw").mkdir(); (tmp_path / "tests").mkdir(); (tmp_path / "data").mkdir()
    (tmp_path / "PROTOCOL.md").write_bytes(b"rules\r\n")
    (tmp_path / "run.py").write_text("x = 1\n")
    (tmp_path / "ltlaw" / "a.py").write_text("a = 1\n")
    whole, n = freeze.write("test", str(tmp_path))
    assert n == 3 and freeze.check(str(tmp_path)) == []
    (tmp_path / "PROTOCOL.md").write_bytes(b"rules\n")  # other line endings only: the same text
    assert freeze.check(str(tmp_path)) == []
    (tmp_path / "ltlaw" / "a.py").write_text("a = 2\n")
    (tmp_path / "ltlaw" / "b.py").write_text("b = 1\n")
    assert freeze.check(str(tmp_path)) == [("ltlaw/a.py", "changed"), ("ltlaw/b.py", "not in the freeze")]

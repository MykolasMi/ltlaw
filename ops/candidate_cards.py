"""Reader cards for EVERY candidate on the findings page that nobody has read yet (not a sample). Same texts as ops/act_context.py shows:
the act around the reference and the whole cited article in the editions that matter. Cards about one article stand together, so that its
text is printed once per file.   python -I ops/candidate_cards.py <register copy> <folder for batches> <folder for answers>"""
import collections
import glob
import gzip
import hashlib
import json
import os
import re
import sqlite3
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.path[:0] = [".", "ops"]
import act_context as A  # noqa: E402
import flatlaw as F  # noqa: E402
import radiniai_vertical as RV  # noqa: E402
import triage as T  # noqa: E402
import vertical_report as VR  # noqa: E402
import vertical_sample as VS  # noqa: E402

RUNS, SIZE, MOST = ("v3-dev", "v3-test1", "v3-test2"), 60000, 12
RULES = A.RULES.replace("\n---\n", "Cards about the same article of a law stand together. A text that was already printed in an earlier card of this file is not printed again;\n"
                        "the card names the earlier card: go back to it and read it there. Judge each card on its own, even if its neighbours look alike.\n"
                        "When a card says that the text of an edition is word for word the same as in another edition, that is checked: use that text, the different date is no contradiction.\n"
                        "A publication note such as (Žin., 2011, Nr. 145-6818) after the name of a law only says where the law was printed; it does NOT mean that the act deliberately cites an old\n"
                        "edition. Only words like \"redakcija, galiojusi iki ...\" or \"... m. redakcijos\" do.\n\n---\n")
assert RULES != A.RULES


def texts(db, copy, docs):
    """Text of each act, one pass over every shard."""
    want, out = collections.defaultdict(dict), {}
    for d in docs:
        r = db.execute("select shard, line from suv where dokumento_id=? and galioja_iki is null and text_len > 50 order by galioja_nuo desc", (d,)).fetchone()
        t = "Suvestine"
        if not r:
            r, t = db.execute("select shard, line from dok where dokumento_id=?", (d,)).fetchone(), "Dokumentas"
        want[(t, r[0])][r[1]] = d
    for (t, shard), L in sorted(want.items()):
        last = max(L)
        with gzip.open(os.path.join(copy, t, shard), "rt", encoding="utf-8") as g:
            for i, ln in enumerate(g):
                if i in L:
                    out[L[i]] = json.loads(ln).get("tekstas_lt") or ""
                if i >= last:
                    break
    return out


def main(copy, where, answers, only=None):
    only = set(json.load(open(only, encoding="utf-8"))) if only else None  # a list of ids: a second reading of these
    F.pin_today(copy)
    db = sqlite3.connect("file:" + os.path.join(copy, "index.sqlite").replace("\\", "/") + "?mode=ro", uri=True)
    VS.REG["db"] = db
    read = {i for r in RUNS for p in glob.glob(f"out/{r}/act-context-readings*.json") for i in json.load(open(p, encoding="utf-8"))}
    todo, n = {}, collections.Counter()
    for r in RUNS:
        groups = collections.OrderedDict()
        for x in open(f"E:/ltlaw/runs/{r}/findings.jsonl", encoding="utf-8"):
            f = json.loads(x)
            pt = RV.ptype(f)
            if not pt or T.act_group(f)[1] == "tiketina_ne":
                continue
            groups.setdefault((f["doc"], pt[0], f.get("target_doc"), f.get("target")), []).append(f)
        for (doc, t, _, _), fs in groups.items():
            n["places on the page"] += 1
            if any(f["id"] in read for f in fs):
                n["read already"] += 1
                continue
            if only is None or fs[0]["id"] in only:
                todo[fs[0]["id"]] = (r, t, fs[0], [f["id"] for f in fs[1:]])
    print(dict(n), "to read", len(todo), dict(collections.Counter(v[1] for v in todo.values())), flush=True)
    TXT = texts(db, copy, {v[2]["doc"] for v in todo.values()})
    print("acts with text", len(TXT), flush=True)
    laws, urls, cards, bad = F.Laws(copy, keep=4), RV.Urls(copy), [], collections.Counter()

    def key(v):
        f = v[2]
        return (f.get("target_doc") or "", [int(x) for x in re.findall(r"\d+", (f.get("tgt") or {}).get("art") or VS.address(f.get("ref"))[0] or "0")], f.get("adopted") or "", f["id"])

    for k, (r, t, f, same) in enumerate(sorted(todo.values(), key=key), 1):
        s = VS.kind(f, VR.vtype(f))
        c = VS.card(laws, urls, s, k, f)
        head = VS.markdown([c]).split("\n\n", 2)[2].split("**Akte parašyta:**")[0].split("\n", 2)[2].strip().split("`fact`")[0].strip()
        txt = A.around(TXT.get(f["doc"]) or "", f.get("quote") or "", f.get("ref") or "")
        if not txt:
            bad["reference not found in the act's text"] += 1
            txt = c["sentence"]
        if (c["ev"] or {}).get("error"):
            bad["law text error"] += 1
        blocks, tg = [], f.get("tgt") or {}
        for kk, label in VS.LABEL:
            ev = (c["ev"] or {}).get(kk)
            if not (isinstance(ev, dict) and ev.get("since")):
                continue
            art = tg.get("art") or VS.address(f.get("ref"))[0]
            e = next((e for e in laws.editions(f["target_doc"]) if e["from"] == ev["since"] and e["kind"] == ev.get("kind")), None)
            body = A.article(e, art, tg.get("part")) if e and art else ev["text"]
            note = f"(Įrankio išvada apie šį tekstą: {ev['text'][:200]})" if e and art and "nėra" in ev["text"] else ""
            blocks.append((f"**{label}** (redakcija nuo {ev['since']}):", body, note))
        tail = []
        if f["status"] == "law_not_in_force" and not (c["ev"] or {}).get("register"):
            c["ev"] = dict(c["ev"] or {}, register=VS.register(f["target_doc"]))
        if (c["ev"] or {}).get("register"):
            tail = ["**Registro įrašas apie cituojamą įstatymą:** " + c["ev"]["register"],
                    "**Panašaus pavadinimo įstatymai, galiojantys 2026-12-15 (pagal registrą; panašus pavadinimas dar nereiškia, kad tai perėmėjas):** " + A.in_force_now(f.get("target_law") or "")]
        cards.append((f["id"], f"### {f['id']}\n{head}\n\n**Akte parašyta:**\n{txt}\n", blocks, tail, r, t, f, same))
        if k % 500 == 0:
            print(k, "cards", flush=True)

    os.makedirs(where, exist_ok=True)
    os.makedirs(os.path.join(answers, "haiku"), exist_ok=True)
    index, meta, total = {}, {}, 0
    state = dict(n=0, out=[], size=0, shown={}, count=0)

    def flush():
        if state["out"]:
            open(os.path.join(where, f"batch-{state['n']:02d}.md"), "w", encoding="utf-8", newline="\n").write(RULES + "\n\n".join(state["out"]) + "\n")

    def render(card, shown):
        i, top, blocks, tail = card[:4]
        o, new = [top], {}
        for label, body, note in blocks:
            old = shown.get(body) or new.get(body)
            o += [label, (f"šios redakcijos straipsnio tekstas žodis žodin toks pat kaip kortelėje {old[0]}, „{old[1]}“ (patikrinta; skiriasi tik redakcijos data)" if old and old[0] != i else f"šios redakcijos straipsnio tekstas žodis žodin toks pat kaip šioje kortelėje, „{old[1]}“ (patikrinta)" if old else body)]
            if note:
                o.append(note)
            o.append("")
            if not old:
                new[body] = (i, re.sub(r"\*|:$", "", label))
        return "\n".join(o + [x + "\n" for x in tail]), new

    for card in cards:
        text, new = render(card, state["shown"])
        if not state["n"] or state["count"] >= MOST or (state["out"] and state["size"] + len(text) > SIZE):
            flush()
            state.update(n=state["n"] + 1, out=[], size=0, shown={}, count=0)
            text, new = render(card, {})
        state["out"].append(text); state["size"] += len(text); state["shown"].update(new); state["count"] += 1
        total += len(text)
        i, r, t, f, same = card[0], *card[4:]
        index[i] = f"batch-{state['n']:02d}"
        meta[i] = dict(run=r, type=t, doc=f["doc"], target_doc=f.get("target_doc"), target=f.get("target"), same=same)
    flush()
    json.dump(index, open(os.path.join(answers, "index.json"), "w", encoding="utf-8"), indent=0)
    json.dump(meta, open(os.path.join(answers, "meta.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print("cards", len(cards), "batches", state["n"], "letters", total, "problems", dict(bad))
    print("longest batch", max(os.path.getsize(os.path.join(where, f"batch-{i:02d}.md")) for i in range(1, state["n"] + 1)))


if __name__ == "__main__":
    main(*sys.argv[1:5])

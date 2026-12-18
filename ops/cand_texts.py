"""Whole texts for the candidates of lower-level acts on the findings page: the act around the reference and the whole cited article in the
editions that matter (the same texts the AI readers had, ops/candidate_cards.py). Kept on the external drive, so the page builds without it
being made again.   python -I ops/cand_texts.py <register copy> <out.json.gz>"""
import collections
import gzip
import json
import os
import re
import sqlite3
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.path[:0] = [".", "ops"]
import act_context as A  # noqa: E402
import candidate_cards as C  # noqa: E402
import flatlaw as F  # noqa: E402
import radiniai_vertical as RV  # noqa: E402
import triage as T  # noqa: E402
import vertical_report as VR  # noqa: E402
import vertical_sample as VS  # noqa: E402


def main(copy, out):
    F.pin_today(copy)
    db = sqlite3.connect("file:" + os.path.join(copy, "index.sqlite").replace("\\", "/") + "?mode=ro", uri=True)
    VS.REG["db"] = db
    todo = {}
    for r in C.RUNS:
        for x in open(f"E:/ltlaw/runs/{r}/findings.jsonl", encoding="utf-8"):
            f = json.loads(x)
            pt = RV.ptype(f)
            if pt and T.act_group(f)[1] != "tiketina_ne":
                todo.setdefault(f"{f['doc']}|{pt[0]}|{f.get('target_doc')}|{f.get('target')}", f)
    print("places", len(todo), flush=True)
    TXT = C.texts(db, copy, {f["doc"] for f in todo.values()})
    print("acts with text", len(TXT), flush=True)
    laws, urls, res, bad = F.Laws(copy, keep=4), RV.Urls(copy), {}, collections.Counter()
    for n, (key, f) in enumerate(sorted(todo.items(), key=lambda kv: (kv[1].get("target_doc") or "", kv[0])), 1):
        c = VS.card(laws, urls, VS.kind(f, VR.vtype(f)), n, f)
        act = A.around(TXT.get(f["doc"]) or "", f.get("quote") or "", f.get("ref") or "")
        bad["reference not found in the act"] += not act
        ev_, tg, L = c["ev"] or {}, f.get("tgt") or {}, []
        for kk, label in VS.LABEL:
            ev = ev_.get(kk)
            if not (isinstance(ev, dict) and ev.get("since")):
                continue
            art = tg.get("art") or VS.address(f.get("ref"))[0]
            e = next((e for e in laws.editions(f["target_doc"]) if e["from"] == ev["since"] and e["kind"] == ev.get("kind")), None)
            L.append([kk, label, ev["since"], A.article(e, art, tg.get("part")) if e and art else ev["text"], tg.get("part") or "", tg.get("point") or ""])
        res[key] = dict(act=act or c["sentence"], laws=L)
        if n % 500 == 0:
            print(n, flush=True)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with gzip.open(out, "wt", encoding="utf-8") as g:
        json.dump(res, g, ensure_ascii=False)
    print("kept", len(res), dict(bad), round(os.path.getsize(out) / 2**20, 1), "MB")


if __name__ == "__main__":
    main(*sys.argv[1:3])

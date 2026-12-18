"""Run every check over one split of the corpus and write findings, metrics and a manifest.

usage: python -I run.py run_check <data_dir> <dev|test|all> <out_dir>

metrics.json accounts for every reference: checked, or not checked and why.
manifest.json records exactly which code and which downloaded bytes produced the result.
"""
import collections
import csv
import glob
import hashlib
import json
import os
import platform
import sys
import time

from . import check as C
from . import flatcheck
from . import office
from . import refs as R
from . import store
from .corpus import chosen
from .fetch import fname


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def main(data_dir, split, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    corpus = list(csv.DictReader(open(f"{data_dir}/corpus.csv", encoding="utf-8", newline="")))
    meta_by = {r["doc_id"]: r for r in corpus}
    titles = C.Titles(f"{data_dir}/titles.csv")
    cache = {}

    def get_law(doc):
        if doc not in cache:
            p = store.page(data_dir, "raw", fname(doc) + ".html")
            cache[doc] = flatcheck.read(store.text(p), doc) if store.has(p) else None
        return cache[doc]

    todo = chosen(corpus, split)
    tally = collections.Counter()
    by_kind = collections.Counter()
    findings, per_law, used = [], [], []
    stale, not_current, from_file, differ = set(office.stale(data_dir)), [], [], {}
    for r in todo:
        law = get_law(r["doc_id"])
        if law is None:
            tally["law_not_downloaded"] += 1
            continue
        if r["doc_id"] in stale:  # the stored text is the adopted one although an edition was in force: not the law as it stands
            tally["law_adopted_text_but_edition_in_force"] += 1
            not_current.append(r["doc_id"])
            continue
        made_from = (store.read_json(f"{data_dir}/raw/{fname(r['doc_id'])}.json") or {}).get("converted_from")
        if made_from:  # no page in the register, the text was read from the file it offers (office.py)
            tally["laws_text_from_file"] += 1
            from_file.append({"doc": r["doc_id"], "format": made_from})
        used.append(r["doc_id"])
        tally["laws"] += 1
        tally["laws_flat_page"] += bool(law["flat_page"])
        tally["laws_structure_not_ok"] += not law["structure_ok"]
        if law["readings_differ"]:  # articles that the reading without the block tree reads differently (flatcheck.read)
            tally["laws_readings_differ"] += 1
            tally["articles_readings_differ"] += len(law["readings_differ"])
            differ[r["doc_id"]] = sorted(a for _, a in law["readings_differ"])
        tally["laws_no_articles"] += not law["segments"]
        tally["laws_multi_segment"] += len(law["segments"]) > 1
        n_before = len(findings)
        flags = C.law_flags(law, r["title"])
        for fl in flags:
            tally["laws_" + fl] += 1
        heads = {u["i"]: u["heading"] for u in law["units"] if u["kind"] == "article"}
        art_of = {}
        for u in law["units"]:
            tally["units_" + u["kind"]] += 1
            tally["units_repealed"] += u["repealed"] is not None
            tally["units_implicit_part"] += bool(u["implicit"])
            cur = u
            while cur["kind"] != "article" and cur["parent"] is not None:
                cur = law["units"][cur["parent"]]
            art_of[u["i"]] = cur["i"]
            if not u["text"] or u["repealed"] is not None:
                continue
            tally["residue_tokens"] += R.residue(u["text"])
            for ref in R.extract(u["text"], heads.get(art_of[u["i"]], "")):
                tally["refs"] += 1
                by_kind[ref["kind"] + ("+inherited" if ref["inherited"] else "")] += 1
                outcome, fs = C.check_ref(ref, law, u, {"doc_id": r["doc_id"], "title": r["title"], "priimtas": r["priimtas"], "flags": flags}, get_law, titles)
                tally["outcome_" + outcome] += 1
                findings += fs
        m = {"doc_id": r["doc_id"], "title": r["title"], "priimtas": r["priimtas"], "flags": flags}
        findings += C.structure_findings(law, m) + C.text_findings(law, m)
        per_law.append({"doc": r["doc_id"], "articles": sum(1 for u in law["units"] if u["kind"] == "article"),
                        "flat_page": law["flat_page"], "structure_ok": law["structure_ok"], "version_from": law["version_from"],
                        "findings": len(findings) - n_before, "anomalies": law["anomalies"]})
    for f in findings:
        f["url"] = f"https://www.e-tar.lt/portal/lt/legalAct/{f['doc']}/asr"
        if "id" not in f:  # structure and text findings: the id is a hash of what was found, so it survives reruns
            key = json.dumps({k: f.get(k) for k in ("class", "doc", "at", "level", "type", "host", "num", "duplicates", "missing", "text")},
                             sort_keys=True, ensure_ascii=False)
            f["id"] = hashlib.sha1(key.encode()).hexdigest()[:12]
    findings.sort(key=lambda f: (f["class"], f["tier"], f["doc"], json.dumps(f.get("at"), sort_keys=True), f.get("ref", "")))
    with open(f"{out_dir}/findings.jsonl", "w", encoding="utf-8") as fh:
        for f in findings:
            fh.write(json.dumps(f, ensure_ascii=False) + "\n")
    by_class = collections.Counter((f["class"], f["tier"]) for f in findings)
    weak = collections.Counter(w for f in findings for w in f.get("weak", []))
    metrics = {"split": split, "tally": dict(sorted(tally.items())), "refs_by_designator": dict(by_kind.most_common()),
               "findings_by_class_tier": {f"{k[0]}/{k[1]}": v for k, v in sorted(by_class.items())},
               "weak_reasons": dict(weak.most_common()), "laws_with_findings": sum(1 for p in per_law if p["findings"]),
               "text_from_file": from_file, "adopted_text_but_edition_in_force": not_current, "readings_differ": differ,
               "per_law": per_law}
    json.dump(metrics, open(f"{out_dir}/metrics.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    raw_shas = []
    for d in sorted(set(used) | {d for d, v in cache.items() if v is not None}):
        raw_shas.append(d + ":" + json.load(open(f"{data_dir}/raw/{fname(d)}.json", encoding="utf-8"))["sha256"])
    manifest = {"created": time.strftime("%Y-%m-%dT%H:%M:%S"), "split": split, "python": platform.python_version(),
                "code": {os.path.basename(p): sha(p) for p in sorted(glob.glob(os.path.join(os.path.dirname(__file__), "*.py")))},
                "corpus_csv": sha(f"{data_dir}/corpus.csv"), "titles_csv": sha(f"{data_dir}/titles.csv"),
                "laws_checked": len(used), "laws_read_as_targets_only": len(raw_shas) - len(used),
                "raw_snapshot_sha256": hashlib.sha256("\n".join(raw_shas).encode()).hexdigest(),
                "findings_sha256": sha(f"{out_dir}/findings.jsonl")}
    json.dump(manifest, open(f"{out_dir}/manifest.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps({k: v for k, v in metrics.items() if k != "per_law"}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main(*sys.argv[1:4])

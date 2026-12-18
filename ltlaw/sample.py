"""Which findings go to the verifiers: every strong one and the first N candidates of each class in a seeded random order.

The order is fixed by the seed alone, so a sample is always the beginning of it: a larger sample contains the smaller one,
and a sample can be enlarged later without choosing anything (sample.json holds the whole order).
N is the number given on the command line; classes in which the rehearsal on the dev half confirmed next to nothing
(LOW) get half of it, rounded up.

Two classes are sampled in a way that follows what one card can tell:
  D   in two strata - laws that are one-off acts (weak reason citing_law_spent) and all other laws;
  G1  in two strata - one copy is only the mark "neteko galios", or both copies have text;
      each stratum gets half of the number of its class, rounded up;
  S5  one mention per institution: every mention of the same institution asks the same question.
Informational findings get no card and are left out. The same seed gives the same sample.

usage: python -I run.py sample <out_dir> <dest_dir> <candidates per class> <seed> [findings files; default findings, serious, consol]
"""
import collections
import json
import os
import random
import shutil
import sys

NO_CARD = ("G2", "E2")


def weak(f):
    return f.get("weak") or (f.get("evidence") or {}).get("weak") or []


LOW = ("D", "S3a", "S4a", "S4b", "S5", "S6a", "S6b")
TWO_STRATA = ("D", "G1")


def size(cls, per_class):
    n = -(-per_class // 2) if cls in LOW else per_class
    return -(-n // 2) if cls in TWO_STRATA else n


def ordered(pool, cls, st, seed):
    """The candidates of one class (stratum) in the order in which they are given to the verifiers."""
    rnd = random.Random(f"{seed}:{cls}:{st}")
    units = list(pool)
    if cls == "S5":  # clusters: one mention of every institution
        by = collections.defaultdict(list)
        for f in pool:
            by[(f.get("evidence") or {}).get("institution") or f["id"]].append(f)
        units = [rnd.choice(by[k]) for k in sorted(by)]
    rnd.shuffle(units)
    return units


def stratum(f):
    if f["class"] == "D":
        return "one_off_act" if "citing_law_spent" in weak(f) else "other_laws"
    if f["class"] == "G1":  # one copy is only the mark "neteko galios": nothing is in force twice, a group of its own
        return "one_copy_is_a_repeal_mark" if f.get("copy_is_only_a_repeal_mark") else "two_copies_with_text"
    return ""


def settled(findings, verdicts):
    """The tier after the history check: a target that exists only in an edition not yet in force is a reference ahead,
    a group of its own, and not a strong finding (protocol, section 9, question 4)."""
    out = []
    for f in findings:
        if f.get("tier") == "strong" and verdicts.get(f["id"]) == "not_yet_in_force":
            f = dict(f, tier="candidate", tier_before_history="strong", weak=sorted(set(f.get("weak") or []) | {"target_not_yet_in_force"}))
        out.append(f)
    return out


def verdicts_of(path):
    return {r["id"]: r.get("verdict") for r in map(json.loads, open(path, encoding="utf-8"))} if os.path.exists(path) else {}


def pick(findings, per_class, seed):
    """-> (chosen findings, table: class -> stratum -> counts)."""
    fs = sorted((f for f in findings if f.get("tier") != "info" and f["class"] not in NO_CARD), key=lambda f: f["id"])
    table = collections.defaultdict(lambda: collections.defaultdict(collections.Counter))
    chosen, pools = [], collections.defaultdict(list)
    for f in fs:
        t = table[f["class"]][stratum(f)]
        if f["tier"] == "strong":
            t["strong"] += 1
            chosen.append(f)
        else:
            t["candidates"] += 1
            pools[f["class"], stratum(f)].append(f)
    for (cls, st), pool in sorted(pools.items()):
        seq = ordered(pool, cls, st, seed)
        if cls == "S5":
            table[cls][st]["institutions"] = len(seq)
        got = seq[:size(cls, per_class)]
        table[cls][st]["candidates_sampled"] = len(got)
        table[cls][st]["order"] = [f["id"] for f in seq]
        chosen += got
    return sorted(chosen, key=lambda f: f["id"]), {c: {s: dict(v) for s, v in d.items()} for c, d in table.items()}


def main(out_dir, dest, per_class, seed, *paths):
    paths = paths or [f"{out_dir}/{n}" for n in ("findings.jsonl", "serious.jsonl", "consol.jsonl") if os.path.exists(f"{out_dir}/{n}")]
    fs = [json.loads(l) for p in paths for l in open(p, encoding="utf-8") if l.strip()]
    chosen, table = pick(settled(fs, verdicts_of(f"{out_dir}/history.jsonl")), int(per_class), seed)
    os.makedirs(dest, exist_ok=True)
    with open(f"{dest}/sample.jsonl", "w", encoding="utf-8") as fo:
        for f in chosen:
            fo.write(json.dumps(f, ensure_ascii=False) + "\n")
    for name in ("history.jsonl", "origin.jsonl"):  # the cards quote these
        if os.path.exists(f"{out_dir}/{name}"):
            shutil.copyfile(f"{out_dir}/{name}", f"{dest}/{name}")
    json.dump({"from": [p.replace("\\", "/") for p in paths], "candidates_per_class": int(per_class), "seed": seed, "findings": len(chosen), "by_class": table},
              open(f"{dest}/sample.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(chosen), {c: sum(v.get("strong", 0) + v.get("candidates_sampled", 0) for v in d.values()) for c, d in sorted(table.items())})


if __name__ == "__main__":
    main(*sys.argv[1:])

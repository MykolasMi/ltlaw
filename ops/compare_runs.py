"""What a new rule version changed, finding by finding: nothing may disappear without a name.

    python -I ops/compare_runs.py <old.jsonl> <new.jsonl> [<out.json>]

A finding is matched by its id, else by (class, law, address, what it points to). Prints gone, new and re-tiered findings.
"""
import collections
import json
import sys

sys.stdout.reconfigure(encoding="utf-8")


def load(p):
    return [json.loads(x) for x in open(p, encoding="utf-8")]


def soft(f):
    e = f.get("evidence") or {}
    return json.dumps([f["class"], f["doc"], (f.get("at") or {}).get("art"), (f.get("at") or {}).get("part"), f.get("ref") or e.get("ref"),
                       f.get("target") or e.get("target") or e.get("term") or f.get("num") or f.get("missing")], ensure_ascii=False, sort_keys=True)


def compare(old, new):
    oi, ni = {f["id"]: f for f in old}, {f["id"]: f for f in new}
    gone, come = [f for i, f in oi.items() if i not in ni], [f for i, f in ni.items() if i not in oi]
    pool = collections.defaultdict(list)
    for f in come:
        pool[soft(f)].append(f)
    moved, lost = [], []
    for f in gone:
        hit = pool[soft(f)]
        if hit:
            moved.append((f, hit.pop()))
        else:
            lost.append(f)
    came = [f for v in pool.values() for f in v]
    tier = [(oi[i], ni[i]) for i in oi if i in ni and oi[i]["tier"] != ni[i]["tier"]]
    return {"lost": lost, "new": came, "same_place_new_id": moved, "tier": tier}


def short(f):
    a = f.get("at") or {}
    e = f.get("evidence") or {}
    return (f"{f['class']}/{f['tier'][:4]} {f['id']} {f.get('law', '')[20:62]} | {a.get('art')}/{a.get('part')}/{a.get('point')} | "
            f"{(f.get('ref') or e.get('ref') or f.get('claim') or '')[:60]} -> {f.get('target') or e.get('target') or ''}")


if __name__ == "__main__":
    old, new = load(sys.argv[1]), load(sys.argv[2])
    r = compare(old, new)
    print(f"old {len(old)}, new {len(new)};", {k: len(v) for k, v in r.items()})
    for k in ("lost", "new"):
        print(f"\n{k}:", dict(collections.Counter(f["class"] + "/" + f["tier"] for f in r[k])))
        for f in r[k][:60]:
            print("  ", short(f))
    print("\ntier:", dict(collections.Counter(a["class"] + " " + a["tier"] + ">" + b["tier"] for a, b in r["tier"])))
    for a, b in r["tier"][:40]:
        print("  ", short(a), "=>", b["tier"], sorted(set(b.get("weak") or []) - set(a.get("weak") or [])))
    if len(sys.argv) > 3:
        json.dump({k: v for k, v in r.items()}, open(sys.argv[3], "w", encoding="utf-8"), ensure_ascii=False, indent=1)

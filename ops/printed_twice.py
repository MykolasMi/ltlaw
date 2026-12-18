"""Laws whose official page prints two wordings of one provision ("5 dalies redakcija nuo 2023-01-01:"). A finding that stands in the wording
which is no longer (or not yet) in force is not an error of the law in force today. Offline.
  python -I ops/printed_twice.py <triage.jsonl> <out.json> [<today>]"""
import collections
import json
import os
import re
import sys

os.environ["LTLAW_OFFLINE"] = "1"
sys.stdout.reconfigure(encoding="utf-8")
sys.path[:0] = [".", "ops"]
import context_cards as X  # noqa: E402

HEAD = re.compile(r"^(?:\*+\s*)?(?:(\S+) (straipsnio|dalies|punkto)|(Straipsnio|Dalies|Punkto|Įstatymo|Priedo)|.{0,60}?(straipsnio|dalies|punkto)) (?:\S+ ){0,3}redakcija (nuo|iki) (\d{4})[- ](?:m\. )?(\d{2}|[a-zž]+)[- ]?(\d{2})?", re.I)


def unit_no(l):
    m = re.match(r"^(\d+(?:\^\d+)?)([.)])", l)
    a = re.match(r"^(\d+(?:\^\d+)?)\s*straipsnis", l)
    return (a.group(1), "str") if a else (m.group(1), m.group(2)) if m else None


def main(src, out, today="2026-12-15"):
    T = [json.loads(x) for x in open(src, encoding="utf-8")]
    by = collections.defaultdict(list)
    for t in T:
        by[t["doc"]].append(t)
    laws, res = 0, {}
    for doc, fs in by.items():
        ls = X.raw(doc)
        if not ls:
            continue
        heads = [(i, HEAD.match(l)) for i, l in enumerate(ls)]
        heads = [(i, m) for i, m in heads if m]
        if not heads:
            continue
        laws += 1
        for i, m in heads:
            day = f"{m.group(6)}-{m.group(7)}-{m.group(8)}" if (m.group(7) or "").isdigit() and m.group(8) else None
            if i + 1 >= len(ls) or not day or m.group(5).lower() != "nuo":
                continue
            u = unit_no(ls[i + 1])
            if not u:
                continue
            # the earlier wording of the same unit: nearest line above with the same number
            j = next((k for k in range(i - 1, max(-1, i - 400), -1) if unit_no(ls[k]) == u), None)
            if j is None:
                continue
            old, new = " ".join(ls[j:i]), []
            for l in ls[i + 1:i + 60]:
                if new and (unit_no(l) and unit_no(l)[1] == u[1] or HEAD.match(l)):
                    break
                new.append(l)
            new = " ".join(new)
            dead, name = (old, "old wording") if day <= today else (new, "wording not yet in force")
            for f in fs:
                q = X.squash(f.get("quote"))[:120]
                if len(q) > 25 and q in X.squash(dead) and q not in X.squash(new if day <= today else old):
                    res[f["id"]] = dict(state=name, day=day, head=ls[i][:120], now=(new if day <= today else old)[:260], cls=f["class"], group=f["group"], ai=f.get("ai"), law=f["law"][20:90], at=f.get("at"))
    json.dump(res, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("laws with two wordings printed:", laws, "| findings in a wording that is not in force:", len(res), collections.Counter((r["group"], r["state"]) for r in res.values()))
    for i, r in res.items():
        if r["group"] in ("radinys", "perziureti"):
            a = r["at"] or {}
            print(i, r["cls"], r["group"], r["state"], r["day"], r["ai"], r["law"][:45], "/".join(str(a.get(k)) for k in ("art", "part", "point")), "| now:", r["now"][:90])


if __name__ == "__main__":
    main(*sys.argv[1:4])

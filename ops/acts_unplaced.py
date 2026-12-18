"""Act places that are under review or weak but make no card on the findings page: list every act, so that nothing is only counted.

Usage: python -I ops/acts_unplaced.py <run> [<run> ...] -> out/v11/acts-unplaced.json"""
import collections
import json
import os
import sys

sys.path[:0] = [os.path.dirname(os.path.dirname(os.path.abspath(__file__))), os.path.dirname(os.path.abspath(__file__))]
import radiniai_vertical as RV  # noqa: E402
import triage as T  # noqa: E402

OUT = "out/v11/acts-unplaced.json"


def main(runs):
    acts = collections.OrderedDict()
    for run in runs:
        for line in open(os.path.join(run, "findings.jsonl"), encoding="utf-8"):
            f = json.loads(line)
            if RV.ptype(f):
                continue
            _, group, why = T.act_group(f)
            if group not in ("perziureti", "silpna"):
                continue
            a = acts.setdefault((f["doc"], group, why), {"doc": f["doc"], "url": f["url"], "issuer": f.get("issuer"), "nr": f.get("act_nr"), "title": f.get("act_title"),
                                                         "date": f.get("adopted"), "group": group, "why": why, "refs": []})
            r = [f.get("target_law"), f.get("target")]
            if r not in a["refs"]:
                a["refs"].append(r)
    json.dump(list(acts.values()), open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print(len(acts), "acts", dict(collections.Counter((a["group"], a["why"]) for a in acts.values())))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main(sys.argv[1:])

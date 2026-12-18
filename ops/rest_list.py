"""Reports of the laws-rest reading that the second reader also called errors, for the hand check.
  python -I ops/rest_list.py <kind,kind> <sure,sure> [<from>] [<to>]      short lines, in a fixed order (law, report id)"""
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.path[:0] = [".", "ops"]
import law_verdicts as V  # noqa: E402


def rows(kinds, sures):
    return sorted((r for r in V.load().values() if r["src"].startswith("rest-") and r["kind"] in kinds and r["sure"] in sures and r.get("second") == "error" and not r["small"]),
                  key=lambda r: (r["law"], r["id"]))


if __name__ == "__main__":
    L = rows(sys.argv[1].split(","), sys.argv[2].split(","))
    a, z = (int(x) for x in (sys.argv[3:5] if len(sys.argv) > 4 else (0, 10**6)))
    cut = lambda s, n: re.sub(r"\s+", " ", s or "")[:n]
    for k, r in enumerate(L):
        if a <= k < z:
            law = re.sub(r"^Lietuvos Respublikos |įstatymas$|Dėl ", "", r["law"]).strip()
            print(f"{k} {r['id']} [{cut(law, 60)}] {r['art']} | „{cut(r['quote'], 150)}“ | vs „{cut(r['against'], 130)}“ | {cut(r['why'], 190)} || {cut(r['second_why'], 150)}")
    print("total", len(L), file=sys.stderr)

"""For new reports: is a report on (nearly) the same words already a numbered finding, or already judged? Usage: python -I ops/near_status.py <kinds> <sure>  |  python -I ops/near_status.py <id> ..."""
import os
import re
import sys

os.environ["LTLAW_OFFLINE"] = "1"
sys.path[:0] = [".", "ops"]
sys.stdout.reconfigure(encoding="utf-8")
import whole_law_findings as W  # noqa: E402
import law_verdicts as V  # noqa: E402


def flat(s):
    return re.sub(r"[^0-9a-ząčęėįšųūž^]+", " ", (s or "").lower()).strip()


def status(i, R):
    r = R[i]
    q, out = flat(r["quote"]), []
    for f in W.F:
        if f[1] == r["doc"] and q and any(isinstance(x, str) and (q in flat(x) or (len(flat(x)) > 12 and flat(x) in q)) for x in f[4:] if x):
            out.append(f"PAGE {f[3]}: {f[5][:130]}")
    for k in [i] + list(r.get("near") or []):
        if k in W.SAME:
            out.append(f"PAGE same as {W.SAME[k]}")
        if k in W.ON_PAGE:
            out.append("PAGE *" + k)
        if k in W.HAND:
            out.append(f"{W.HAND[k][0]} ({k}): {W.HAND[k][1][:110]}")
    return out


if __name__ == "__main__":
    R = V.load()
    for i in sys.argv[1:]:
        print(i, R[i]["law"].replace("Lietuvos Respublikos ", "")[:40], R[i]["art"][:30], "|", " || ".join(dict.fromkeys(status(i, R))) or "-")

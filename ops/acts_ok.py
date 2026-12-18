"""Did the step reach the register every time it asked for an adopted act? Exit code 0 if yes.

Only "the register has no such text" (404) is an answer; a timeout, a refused connection or a server error means the
law was judged without an act it should have read, and the step has to be started again.

usage: python -I ops/acts_ok.py <consol_metrics.json>   |   python -I ops/acts_ok.py --log <run.log>   (last "acts:" line)
"""
import ast
import json
import sys


def main(args):
    if args[0] == "--log":
        last = [l for l in open(args[1], encoding="utf-8", errors="replace") if l.startswith("acts: ")][-1]
        acts = ast.literal_eval(last[6:].strip())
    else:
        acts = json.load(open(args[0], encoding="utf-8")).get("acts") or {}
    bad = {k: v for k, v in acts.items() if k.startswith("failed_") and k != "failed_404"}
    ok = not bad and not acts.get("stopped_after_5_failures_in_a_row")
    print("acts_ok:", "yes" if ok else "NO", acts)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

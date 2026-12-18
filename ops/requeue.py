"""Before a cut-off `consol undeclared` step is started again: forget the saved result of every law whose result says
that an adopted act could not be read. Such a law is then worked out again; if the act really is not served by the
register, its result comes out the same.

Why: when the register cannot be reached, the tool stops asking after 5 failures in a row and goes on without the acts.
A law finished in that state would otherwise be taken from the checkpoint as it is when the step is started again.
This file is not part of the frozen tool (FREEZE.json): it changes no rule, it only makes the frozen tool do a law again.

usage: python -I ops/requeue.py <consol_progress.jsonl>
"""
import json
import os
import sys


def main(path):
    if not os.path.exists(path):
        print("requeue: no checkpoint yet")
        return
    lines = open(path, encoding="utf-8").read().split("\n")
    keep, dropped = lines[:1], 0
    for line in lines[1:]:
        try:
            d = json.loads(line)
        except ValueError:
            continue  # the line that was being written when the run was cut
        unread = any("named_acts_not_read" in ((f.get("evidence") or {}).get("weak") or f.get("weak") or []) for f in d["result"].get("findings") or [])
        if unread:
            dropped += 1
        else:
            keep.append(line)
    tmp = path + ".tmp"
    open(tmp, "w", encoding="utf-8", newline="\n").write("\n".join(keep) + "\n")
    os.replace(tmp, path)
    print(f"requeue: {len(keep) - 1} laws kept, {dropped} laws with an unread act will be done again")


if __name__ == "__main__":
    main(sys.argv[1])

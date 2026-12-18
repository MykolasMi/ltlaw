"""Checkpoints for long runs: one line for each law that is done.

A run that is killed, or cut by the computer being switched off, goes on where it stopped when the same command
is given again. The checkpoints are thrown away when the code or the arguments have changed, so that a result never
mixes two versions of the rules. The day of the first start stays the run's "today".
"""
import datetime
import glob
import hashlib
import json
import os


def code_sha():
    h = hashlib.sha256()
    for p in sorted(glob.glob(os.path.join(os.path.dirname(__file__), "*.py"))):
        h.update(os.path.basename(p).encode() + b"\0" + open(p, "rb").read())
    return h.hexdigest()


class Log:
    def __init__(self, path, args):
        self.path, self.done = path, {}
        want = {"code": code_sha(), "args": args}
        lines = open(path, encoding="utf-8").read().split("\n") if os.path.exists(path) else []
        head = None
        try:
            head = json.loads(lines[0]) if lines else None
        except ValueError:
            pass
        if head and {k: head.get(k) for k in want} == want:
            self.today = head["today"]
            for line in lines[1:]:
                try:
                    d = json.loads(line)
                except ValueError:  # the line that was being written when the run was cut
                    continue
                self.done[d["doc"]] = d["result"]
        else:
            self.today = datetime.date.today().isoformat()
        with open(path, "w", encoding="utf-8") as f:  # written anew, so that a cut line cannot spoil the next one
            f.write(json.dumps(dict(want, today=self.today)) + "\n")
            for doc, result in self.done.items():
                f.write(json.dumps({"doc": doc, "result": result}, ensure_ascii=False) + "\n")
        self.resumed = len(self.done)

    def put(self, doc, result):
        line = json.dumps({"doc": doc, "result": result}, ensure_ascii=False)
        with open(self.path, "a", encoding="utf-8") as f:
            f.write(line + "\n")
        self.done[doc] = json.loads(line)["result"]  # the same shape whether the law was done now or in an earlier start
        return self.done[doc]

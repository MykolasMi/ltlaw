"""Freeze record of PROTOCOL-3.md (rule version 3: laws and sub-statutory acts together): FREEZE-3.json.

    python -I ops/freeze3.py write <copy_dir> <label>
    python -I ops/freeze3.py check <copy_dir>

The earlier versions (v1.0-R1, v2.0) are kept whole in frozen/rules-v1.0-R1-and-v2.0.zip.
Recorded: the protocol, the scripts a protocol run and its sample use, the reliability map of the flat-text
reader, the round-1 freeze record, and the two data files of the register copy that a run reads
(index.sqlite: which acts and editions exist; laws.sqlite: which provisions each law edition has).
Text files are hashed with CRLF read as LF (as in round 1), data files as they are.
A check also runs the round-1 check (FREEZE.json), because the run uses the round-1 tool to read references.
"""
import hashlib
import json
import os
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from ltlaw import freeze as F1  # noqa: E402

NAME = "FREEZE-3.json"
FILES = ("PROTOCOL-3.md", "PROTOCOL-2.md", "FREEZE.json", "ops/flatlaw.py", "ops/vertical_run.py", "ops/vertical_report.py",
         "ops/vertical_sample.py", "ops/radiniai_vertical.py", "ops/branches.py", "ops/triage.py", "ops/next_rules.py", "ops/recheck.py", "ops/tests/test_act_recheck.py", "ops/act_context.py", "ops/context_collect.py", "ops/compare_runs.py", "ops/l_cards.py", "ops/readers2.py", "ops/freeze3.py",
         "out/register-01/flatlaw_validation.json")
DATA = ("index.sqlite", "laws.sqlite")


def sha_text(path):
    return hashlib.sha256(open(path, "rb").read().replace(b"\r\n", b"\n")).hexdigest()


def sha_data(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 22), b""):
            h.update(block)
    return h.hexdigest()


def state(copy):
    st = {p: sha_text(os.path.join(ROOT, p)) for p in FILES}
    st.update({"copy/" + p: sha_data(os.path.join(copy, p)) for p in DATA})
    return st


def write(copy, label):
    bad = F1.check(ROOT)
    if bad:
        sys.exit("round-1 files differ from FREEZE.json: " + ", ".join(p for p, _ in bad))
    st = state(copy)
    whole = hashlib.sha256(json.dumps(st, sort_keys=True).encode()).hexdigest()
    with open(os.path.join(ROOT, NAME), "w", encoding="utf-8", newline="\n") as f:
        json.dump({"label": label, "frozen_at": time.strftime("%Y-%m-%dT%H:%M:%S"), "python": sys.version.split()[0],
                   "copy": os.path.basename(os.path.normpath(copy)),
                   "hashing": "SHA-256; text files with CRLF read as LF, copy/* as they are; 'all' is the SHA-256 of this list as sorted JSON",
                   "all": whole, "files": st}, f, ensure_ascii=False, indent=1)
    return whole, len(st)


def check(copy):
    """-> the label and 'all' hash when nothing has changed; otherwise stops the program with the list."""
    rec = json.load(open(os.path.join(ROOT, NAME), encoding="utf-8"))
    now = state(copy)
    bad = [p for p in sorted(rec["files"]) if now.get(p) != rec["files"][p]] + [p + " (round 1)" for p, _ in F1.check(ROOT)]
    if bad:
        sys.exit("differs from " + NAME + ": " + ", ".join(bad))
    return {"label": rec["label"], "all": rec["all"]}


if __name__ == "__main__":
    if sys.argv[1] == "write":
        print("frozen: %s (%d files)" % write(sys.argv[2], sys.argv[3]))
    else:
        print("the working files are the frozen ones:", check(sys.argv[2]))

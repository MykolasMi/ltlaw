"""Freeze: record the SHA-256 of everything that decides what a run finds, and check it before a run.

usage: python -I run.py freeze write <label>    -> FREEZE.json
       python -I run.py freeze check            -> says which files differ from FREEZE.json; exit code 1 if any does

Frozen are the protocol, all code and tests, and the lists a run reads (the corpus with its split, the titles index,
the resolutions, the activity of institutions). Text is hashed with line endings normalised to LF, so that a checkout
with other line endings gives the same numbers. Downloaded pages are not listed here: every page has its own SHA-256
in the page store (`store check`), and every run writes the hash of the pages it read into its manifest.
"""
import glob
import hashlib
import json
import os
import platform
import sys
import time

LISTS = ("data/corpus.csv", "data/titles.csv", "data/secondary.csv", "data/institutions_activity.csv")
NAME = "FREEZE.json"


def files(root="."):
    out = ["PROTOCOL.md", "run.py"] + sorted(glob.glob("ltlaw/*.py", root_dir=root)) + sorted(glob.glob("tests/*.py", root_dir=root)) + list(LISTS)
    return [p.replace("\\", "/") for p in out]


def sha(path):
    return hashlib.sha256(open(path, "rb").read().replace(b"\r\n", b"\n")).hexdigest()


def state(root="."):
    return {p: sha(os.path.join(root, p)) for p in files(root) if os.path.exists(os.path.join(root, p))}


def write(label, root="."):
    st = state(root)
    whole = hashlib.sha256(json.dumps(st, sort_keys=True).encode()).hexdigest()
    json.dump({"label": label, "frozen_at": time.strftime("%Y-%m-%dT%H:%M:%S"), "python": platform.python_version(),
               "hashing": "SHA-256 of each file with CRLF read as LF; 'all' is the SHA-256 of this list as sorted JSON",
               "all": whole, "files": st}, open(os.path.join(root, NAME), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
    return whole, len(st)


def check(root="."):
    """-> list of (file, what): empty when the working files are the frozen ones."""
    rec = json.load(open(os.path.join(root, NAME), encoding="utf-8"))["files"]
    now = state(root)
    return ([(p, "changed") for p in sorted(rec) if p in now and now[p] != rec[p]] + [(p, "missing") for p in sorted(rec) if p not in now]
            + [(p, "not in the freeze") for p in sorted(now) if p not in rec])


if __name__ == "__main__":
    if sys.argv[1] == "write":
        print("frozen: %s (%d files)" % write(sys.argv[2]))
    else:
        bad = check()
        for p, what in bad:
            print(what + ":", p)
        print("the working files are the frozen ones" if not bad else f"{len(bad)} files differ from {NAME}")
        sys.exit(1 if bad else 0)

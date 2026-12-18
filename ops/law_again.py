"""A second, independent search of all 908 laws: the same texts in the same pieces, the same instructions, another reader, who is told nothing
about the first search. Laws that lower-level acts cite most come first, so an interrupted run has still read the most important ones.
  python -I ops/law_again.py <folder for batches>      -> out/v12/laws-again/{index.json,PROMPT.md,haiku/}"""
import json
import os
import re
import sys

os.environ["LTLAW_OFFLINE"] = "1"
sys.stdout.reconfigure(encoding="utf-8")
sys.path[:0] = [".", "ops"]
import law_rest as R  # noqa: E402

ROOT, READERS = "out/v12/laws-again", "E:/ltlaw/readers"
load = lambda p: json.load(open(p, encoding="utf-8"))
body = lambda p: open(p, encoding="utf-8").read().split("\n---\n", 1)[1].strip("\n")


def main(where):
    os.makedirs(where, exist_ok=True)
    os.makedirs(ROOT + "/haiku", exist_ok=True)
    sets = []
    for n, v in load("out/v12/laws100/index.json").items():
        sets.append((f"{READERS}/laws100/{n}.md", {"L1": v}, "laws100/" + n))
    for n, v in load("out/v11/whole-laws/index.json").items():
        sets.append((f"out/v11/whole-laws/batches/{n}.md", {"L1": dict(v, part=1, parts=1, law=v["law"].split(",", 6)[-1].strip(",\"") if v["law"].count(",") > 5 else v["law"])}, "whole-laws/" + n))
    for n, v in load("out/v12/laws-rest/index.json").items():
        sets.append((f"{READERS}/laws-rest/{n}.md", v, "laws-rest/" + n))
    index, total = {}, 0
    for k, (path, laws, first) in enumerate(sets, 1):
        t = body(path)
        if not first.startswith("laws-rest"):  # one law without a code: the same heading as in the other files
            t, n = re.subn(r"\A# .*", lambda m: f"# L1 | {laws['L1']['law']}", t, count=1)
            assert n == 1, path
        assert re.findall(r"^# (L\d+) \| ", t, re.M) == list(laws), path
        text = R.RULES + t + "\n"
        name = f"batch-{k:04d}"
        open(os.path.join(where, name + ".md"), "w", encoding="utf-8", newline="\n").write(text)
        index[name], total = {c: dict(v, first=v.get("first", ""), source=first) for c, v in laws.items()}, total + len(text)
    json.dump(index, open(ROOT + "/index.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    p = open("out/v12/laws-rest/PROMPT.md", encoding="utf-8").read()
    assert p.count("laws-rest") == 2 and "(two or three digits, as in the file names)" in p
    open(ROOT + "/PROMPT.md", "w", encoding="utf-8", newline="\n").write(p.replace("laws-rest", "laws-again").replace("(two or three digits, as in the file names)", "(four digits, as in the file names)"))
    print("files", len(sets), "| laws", len({v["doc"] for f in index.values() for v in f.values()}), "| letters", total)


if __name__ == "__main__":
    main(sys.argv[1])

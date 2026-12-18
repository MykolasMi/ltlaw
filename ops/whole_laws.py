"""Whole laws for a reader without any hint from the tool: what does a careful reading find that the tool has no class for?
  python -I ops/whole_laws.py <out dir> <number of laws> [<shortest> <longest>]      laws are drawn by SHA-256, not chosen"""
import hashlib
import json
import os
import sys

os.environ["LTLAW_OFFLINE"] = "1"
sys.stdout.reconfigure(encoding="utf-8")
sys.path[:0] = [".", "ops"]
import context_cards as X  # noqa: E402

RULES = """# Reader instructions

Below is the complete text of one Lithuanian law in force, as printed on the official page (editorial notes about amendments are included and are
not part of the law). Read it from the first line to the last, as a careful legislative editor would. Report every defect you can show with words
of this text. You are not told whether there are any. Look for:
- ref: a reference to an article, part or point of this law that does not exist, is repealed, or speaks about something else than the sentence assumes
  (check each internal reference against the cited place);
- contradiction: two provisions that cannot both be applied, or different numbers, terms, amounts or names for the same thing;
- term: a defined term used in another sense, two names for one thing, a term or abbreviation used but never introduced;
- body: an institution, document or procedure named in two incompatible ways, or a duty without anyone named to carry it out;
- numbering: the same number twice, a missing number without a note that it was repealed;
- text: missing or doubled words, wrong case or number that changes or hides the meaning;
- date: an impossible or long expired date in a provision that reads as if it were still to come;
- other: any other mistake that a legislator should correct.
Not defects: matters of policy or style, old but consistent wording, references to other laws that you cannot check here (mention them only if the
text itself shows that something is wrong).

Output: one JSON object per line, nothing else in the file:
{"art": "12 str. 3 d. 2 p.", "kind": "ref", "quote": "words copied exactly from the text", "against": "words of the other place, copied exactly, or empty", "why": "at most 40 words in English", "sure": "high | medium | low"}
If you find nothing, write one line: {"art": "", "kind": "none", "quote": "", "against": "", "why": "nothing found", "sure": "high"}

---

"""


def main(out, n, lo=15000, hi=60000):
    T = {}
    for x in open("out/v11/triage-laws.jsonl", encoding="utf-8"):
        t = json.loads(x)
        T[t["doc"]] = t["law"]
    for x in open("data/corpus.csv", encoding="utf-8"):
        d = x.split(",")[0]
        T.setdefault(d, x.strip()[:200])
    picked, os_ = [], os.path.join
    for d in sorted(T, key=lambda d: hashlib.sha256(("whole-laws|" + d).encode()).hexdigest()):
        if any(w in T[d].lower() for w in ("pakeitimo", "pripažinimo netekusi", "nutarimas", "ratifikavimo", "papildymo")):
            continue  # main laws only
        ls = X.raw(d)
        if ls and int(lo) <= sum(map(len, ls)) <= int(hi):
            picked.append((d, ls))
        if len(picked) == int(n):
            break
    for s in ("batches", "haiku"):
        os.makedirs(os_(out, s), exist_ok=True)
    index = {}
    for k, (d, ls) in enumerate(picked, 1):
        open(os_(out, "batches", f"law-{k:02d}.md"), "w", encoding="utf-8", newline="\n").write(RULES + f"# {T[d]}\n\n" + "\n".join(ls) + "\n")
        index[f"law-{k:02d}"] = dict(doc=d, law=T[d], letters=sum(map(len, ls)))
        print(f"law-{k:02d}", d, sum(map(len, ls)), T[d][:90])
    json.dump(index, open(os_(out, "index.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)


if __name__ == "__main__":
    main(*sys.argv[1:])

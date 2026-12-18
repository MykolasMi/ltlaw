"""Readers of the part-2 sample (PROTOCOL-2.md, section 8): cut the cards into batches, collect and tally answers.

    python -I ops/readers2.py batches <run_dir> <N> <N_ASIDE> [<cards per batch>]
    python -I ops/readers2.py collect <run_dir> <reader>

'batches' takes the first N acts of every main stratum and the first N_ASIDE of every control stratum from
<run_dir>/sample_cards.json (the order fixed before the run), mixes them in a fixed order and writes
<run_dir>/readers/batches/batch-NN.md, each with the reader's rules on top. A reader writes
<run_dir>/readers/<reader>/batch-NN.jsonl, one line per card: {"card", "fact", "defect", "note"}.
'collect' checks the answers and counts them per stratum. Not part of the frozen files; changes no rule.
"""
import collections
import hashlib
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vertical_sample as VS  # noqa: E402

ANS = ("yes", "no", "unclear")
RULES = """# Reader instructions

You are checking the output of a tool that looks for broken references in Lithuanian sub-statutory acts
(Government resolutions, ministers' orders, municipal decisions) to provisions of laws. Below are cards, each about
one place in one act. The cards are in Lithuanian. Judge ONLY from what the card shows. Do not use the web or any other source.

What a card holds:
- "Įrankio teiginys" - the tool's claim about this place.
- "Aktas" - the act that cites (issuer, date, number, title; whether it has later consolidated editions).
- "Cituojama" - the law and the provision the tool thinks is cited, and what the tool says about it.
- "Akte parašyta" - the sentence from the act; the reference is marked [[like this]].
- Law text at that address: "Įstatyme akto priėmimo dieną" (on the day the act was adopted), "Paskutinė redakcija ... kurioje nuostata buvo"
  (the last edition that still had the provision), "Įstatyme dabar" (today). A line such as "3 dalyje punktų - 0; 3 punkto nėra"
  or "straipsnio šioje redakcijoje nėra" means the provision is absent from that edition.
- "Registro įrašas" (repealed-law cards) - the official register's own record of the cited law. Take it as proof of whether the law is in force.
  If another law of the same title is in force today, ask whether the sentence can be read as meaning that newer law, and say so in the note.

Answer two questions for every card, each with exactly one of: yes, no, unclear.

fact - is the tool's claim about the texts true?
  yes: the marked reference really points to that provision of that law, and the law text on the card supports the claim
       (the provision is absent from the edition named / the law is no longer in force / the article has points but no parts).
  For cards whose claim begins with "atidėta:" (set aside by the tool), fact asks whether the stated reason is true
  (for example: the place is the title of an amending law; the act itself names an earlier edition).
  no: the sentence cites something else, or the law text on the card does not show what the tool claims.
  unclear: the card does not show enough.

defect - is this a reference that ought to be corrected?
  yes: the sentence, read today (for cards K-V2-...: read on the day the act was adopted), sends the reader to a provision that is
       not there, or to a law that is no longer in force as if it were in force; for K-V3-...: the unit is called by the wrong name
       (a part is cited where the article has only points); for K-P-...: in the law that has this title today, something else or
       nothing stands at that address.
  no:  the sentence speaks about the past or a transitional period; it deliberately names an earlier edition; it is not a reference
       at all (a title of another act, a quotation); or the act is a one-off individual act that has already been carried out
       (an appointment, a dismissal, an allocation for one year).
  unclear: the card does not show enough to decide.

Do not be generous to the tool: if the card does not actually show what is claimed, answer no or unclear.

Output: one JSON object per line, in the order of the cards, nothing else in the file:
{"card": "K-V1-003", "fact": "yes", "defect": "no", "note": "at most 15 words in English saying why"}

---

"""


def h(s):
    return hashlib.sha256(("%s|read|%s" % (VS.SEED, s)).encode()).hexdigest()


def chosen(run, n, n_aside):
    d = json.load(open(os.path.join(run, "sample_cards.json"), encoding="utf-8"))
    return [c for c in d["cards"] if c["rank"] <= (n if c["stratum"] in VS.MAIN else n_aside)]


def batches(run, n, n_aside, size=16):
    cards = sorted(chosen(run, n, n_aside), key=lambda c: h(c["card"]))
    out = os.path.join(run, "readers", "batches")
    os.makedirs(out, exist_ok=True)
    index = {}
    for k in range(0, len(cards), size):
        part = cards[k:k + size]
        name = "batch-%02d" % (k // size + 1)
        body = VS.markdown(part).split("\n## ", 1)[1]
        with open(os.path.join(out, name + ".md"), "w", encoding="utf-8", newline="\n") as f:
            f.write(RULES + "## " + body)
        for c in part:
            index[c["card"]] = name
    with open(os.path.join(out, "index.json"), "w", encoding="utf-8") as f:
        json.dump({"n": n, "n_aside": n_aside, "seed": VS.SEED, "cards": index}, f, ensure_ascii=False, indent=1)
    print("cards", len(cards), "batches", len(set(index.values())), "in", out)


def wilson(k, n, z=1.96):
    if not n:
        return None
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    w = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return [round(max(0.0, c - w), 3), round(min(1.0, c + w), 3)]


def collect(run, reader):
    base = os.path.join(run, "readers")
    index = json.load(open(os.path.join(base, "batches", "index.json"), encoding="utf-8"))["cards"]
    got, bad = {}, []
    folder = os.path.join(base, reader)
    for fn in sorted(os.listdir(folder)):
        if not (fn.startswith("batch-") and fn.endswith(".jsonl")):
            continue
        for i, ln in enumerate(open(os.path.join(folder, fn), encoding="utf-8-sig")):
            ln = ln.strip().strip("`")
            if not ln or not ln.startswith("{"):
                continue
            try:
                a = json.loads(ln)
            except ValueError:
                bad.append((fn, i + 1, "not JSON"))
                continue
            c = a.get("card")
            if c not in index or index[c] != fn[:-6]:
                bad.append((fn, i + 1, "card not in this batch: %r" % c))
            elif a.get("fact") not in ANS or a.get("defect") not in ANS:
                bad.append((fn, i + 1, "answer not yes/no/unclear"))
            elif c in got:
                bad.append((fn, i + 1, "answered twice: " + c))
            else:
                got[c] = {"card": c, "fact": a["fact"], "defect": a["defect"], "note": str(a.get("note") or "")[:300]}
    missing = sorted(set(index) - set(got))
    with open(os.path.join(folder, "answers.jsonl"), "w", encoding="utf-8", newline="\n") as f:
        for c in sorted(got):
            f.write(json.dumps(got[c], ensure_ascii=False) + "\n")
    tab = collections.defaultdict(collections.Counter)
    for c, a in got.items():
        s = c.split("-")[1] if c.count("-") == 2 else "-".join(c.split("-")[1:-1])
        tab[s]["n"] += 1
        tab[s]["fact_" + a["fact"]] += 1
        tab[s]["defect_" + a["defect"]] += 1
        tab[s]["both_yes"] += a["fact"] == "yes" and a["defect"] == "yes"
    summary = {"reader": reader, "cards": len(index), "answered": len(got), "missing": missing, "bad_lines": bad, "strata": {}}
    print(f"reader {reader}: answered {len(got)} of {len(index)}; missing {len(missing)}; bad lines {len(bad)}")
    print(f"{'stratum':<8}{'n':>4} | fact y/n/? | defect y/n/? | fact and defect yes, 95 % Wilson")
    for s in VS.MAIN + VS.ASIDE:
        t = tab.get(s)
        if not t:
            continue
        ci = wilson(t["both_yes"], t["n"])
        summary["strata"][s] = dict(t, wilson=ci)
        print(f"{s:<8}{t['n']:>4} | {t['fact_yes']:>2}/{t['fact_no']}/{t['fact_unclear']}      | {t['defect_yes']:>2}/{t['defect_no']}/{t['defect_unclear']}"
              f"        | {t['both_yes']}/{t['n']}  {ci}")
    with open(os.path.join(folder, "summary.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=1)
    for b in bad[:10]:
        print("  bad:", b)
    if missing:
        print("  missing:", ", ".join(missing[:20]))


def kappa(pairs):
    n = len(pairs)
    po = sum(x == y for x, y in pairs) / n
    pe = sum((sum(x == k for x, _ in pairs) / n) * (sum(y == k for _, y in pairs) / n) for k in ANS)
    return round((po - pe) / (1 - pe), 2) if pe < 1 else 1.0


def agree(run, r1, r2):
    """Two readers on the same cards: agreement, and per stratum how many cards both call fact = yes and defect = yes."""
    base = os.path.join(run, "readers")
    A, B = ({json.loads(ln)["card"]: json.loads(ln) for ln in open(os.path.join(base, r, "answers.jsonl"), encoding="utf-8")} for r in (r1, r2))
    both = sorted(set(A) & set(B))
    out = {"readers": [r1, r2], "cards": len(both),
           "kappa_fact": kappa([(A[c]["fact"], B[c]["fact"]) for c in both]),
           "kappa_defect": kappa([(A[c]["defect"], B[c]["defect"]) for c in both]), "strata": {}}
    print(f"cards {len(both)}; kappa fact {out['kappa_fact']}, defect {out['kappa_defect']}")
    print(f"{'stratum':<8}{'n':>4} | both readers yes+yes | both defect no | other | 95 % Wilson of the first")
    tab = collections.defaultdict(collections.Counter)
    for c in both:
        s = "-".join(c.split("-")[1:-1])
        y1, y2 = (r[c]["fact"] == "yes" and r[c]["defect"] == "yes" for r in (A, B))
        n1, n2 = (r[c]["defect"] == "no" for r in (A, B))
        tab[s]["n"] += 1
        tab[s]["yes" if y1 and y2 else "no" if n1 and n2 else "other"] += 1
    for s in VS.MAIN + VS.ASIDE:
        t = tab.get(s)
        if t:
            ci = wilson(t["yes"], t["n"])
            out["strata"][s] = dict(t, wilson=ci)
            print(f"{s:<8}{t['n']:>4} | {t['yes']:>3} | {t['no']:>3} | {t['other']:>3} | {ci}")
    with open(os.path.join(base, f"agreement-{r1}-{r2}.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print("differences in defect:")
    for c in both:
        if A[c]["defect"] != B[c]["defect"]:
            print(f"  {c:<10} {r1}={A[c]['defect']:<7} {r2}={B[c]['defect']:<7} | {B[c]['note'][:90]}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if sys.argv[1] == "batches":
        batches(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]) if len(sys.argv) > 5 else 16)
    elif sys.argv[1] == "agree":
        agree(sys.argv[2], sys.argv[3], sys.argv[4])
    else:
        collect(sys.argv[2], sys.argv[3])

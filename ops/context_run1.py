"""Which law places go to the readers with whole articles, first round: every "error" and "needs review" place (not S1, a legal question;
not S3a and D, whose cards already hold all the text there is), every place whose old card showed a sentence from elsewhere, and the 23
tool mistakes read by hand, as hidden checks.   python -I ops/context_run1.py"""
import collections
import json
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.path[:0] = [".", "ops"]
import context_cards as X  # noqa: E402

T = [json.loads(x) for x in open("out/v11/triage-laws.jsonl", encoding="utf-8")]
bad = {r["id"] for r in json.load(open("out/v11/cards-audit.json", encoding="utf-8")) if "different" in r["state"] or "other article" in r["state"]}
S = [t for t in T if (t["group"] in ("radinys", "perziureti") and t["class"] not in ("S3a", "D", "S1")) or t["id"] in bad or t.get("fixed")]
idx = X.build(S, "out/v11/readers-context")
gone = [t for t in S if t["id"] not in idx]
print("asked for", len(S), "| no text stored:", len(gone), collections.Counter(t["class"] for t in gone))

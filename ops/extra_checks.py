"""Extra checks on the texts already on disk. NOT part of the frozen tool and not part of protocol v1.0-R1.

It reads the stored pages of the 908 laws, the 585 resolutions of Lietuvos bankas and the adopted (amending) acts,
downloads nothing and changes nothing outside its own output folder.

Classes (all are candidates until a reader confirms them):
  K1  a cited act: the date in the citation is not the date the register tables on disk give for that number
  K2  the same act (same kind and number) is cited with different dates; the citations with the rarer date are listed
  T1  a time limit ("iki <data>") that had already passed when the act was adopted
  N1  a number written in digits and in words that do not agree
  P1  the same paragraph printed twice in a row
  K3  a regulation of the European Union cited by a number without its year
  K4  the year in the number of a European Union act is not the year of the date it is cited with
  E1x / E2x  the frozen E1 / E2 rules (impossible date, same word twice) on every paragraph, also outside the article tree

usage: python -I ops/extra_checks.py <data_dir> <out_dir> [dev|test|all]
The third argument only chooses which documents' findings are written; the citation table (K2) is always built from all texts.
"""
import collections
import csv
import datetime
import hashlib
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ltlaw import check as C  # noqa: E402
from ltlaw import store  # noqa: E402
from ltlaw.fetch import fname  # noqa: E402

import flattext  # noqa: E402

MON = "|".join(C.MONTHS)
DATE_RE = re.compile(r"(\d{4})\s*m\.\s*(" + MON + r")\s+(\d{1,2})\s*d\.")
EU_RE = re.compile(r"((?i:reglament|direktyv|sprendim))\w*\s*(?:\(([^)]{2,25})\)\s*)?(?:Nr\.\s*)?(\d{1,4}/\d{1,4})(?:/([A-ZĄČĘĖĮŠŲŪŽ]{2,9}))?(?![\w/])")
NAT_RE = re.compile(r"((?i:įstatym|nutarim|įsakym|potvark|dekret|sprendim|rezoliucij))\w*\s+Nr\.\s*(V\s\d{4}/\([^)]*\)-[\d-]+|[0-9A-Za-zĄ-ž][\w./()-]*?)(?=[\s,;:“”\"„)]|\.(?:\s|$)|$)")
# a regulation of the European Union cited by a number that has no year ("reglamento (EB) Nr. 684, kuriuo ...")
K3_RE = re.compile(r"(?i:reglament)\w*\s*\((?:ES|EB|EEB|EAPB|Euratomas)[^)]{0,14}\)\s*Nr\.\s*(\d+)(?![\d/]|\s*/)")
SEIMAS_NR_RE = re.compile(r"^[IVX]+-\d+[A-Z]?$")
HEAD_RE = re.compile(r"^(\d{4})\s*m\.\s*(" + MON + r")\s+(\d{1,2})\s*d\.\s*Nr\.\s*(\S+)\s*$")
IKI_RE = re.compile(r"\b(iki|ne vėliau kaip)\s+(\d{4})\s*m\.\s*(" + MON + r")\s+(\d{1,2})\s*d\.")
# a duty or an instruction in the same sentence: only then "iki <data>" reads as a time limit
DUTY_RE = re.compile(r"\b(?:privalo|turi\s+(?:būti\s+)?\w+ti\b|įpareigo\w+|paved\w+|pasiūlyti|priima\b|patvirtina\b|parengia\b|pateikia\b|įgyvendina\b|"
                     r"sudaro\b|įsteigia\b|paskiria\b|atlieka\b|užtikrina\b|suderina\b|paskelbia\b|pertvarko\b|perregistruo\w+|pakeičia\b|"
                     r"nustato\b|išduoda\b|perduoda\b|informuoja\b|praneša\b|sumoka\b|grąžina\b|likviduoja\w*|reorganizuoja\w*)", re.I)
NUMW_RE = re.compile(r"(?<![\w/.,-])(\d{1,3}(?: \d{3})+|\d+)\s*\(([a-ząčęėįšųūž]+(?: [a-ząčęėįšųūž]+){0,6})\)")
NUM_STEMS = [("vienuolik", 11), ("dvylik", 12), ("trylik", 13), ("keturiolik", 14), ("penkiolik", 15), ("šešiolik", 16), ("septyniolik", 17),
             ("aštuoniolik", 18), ("devyniolik", 19), ("dvidešim", 20), ("trisdešim", 30), ("keturiasdešim", 40), ("penkiasdešim", 50),
             ("šešiasdešim", 60), ("septyniasdešim", 70), ("aštuoniasdešim", 80), ("devyniasdešim", 90), ("dešim", 10),
             ("vien", 1), ("dviej", 2), ("dvej", 2), ("dviem", 2), ("dvi", 2), ("du", 2), ("trys", 3), ("trij", 3), ("tris", 3), ("trej", 3), ("trim", 3),
             ("ketur", 4), ("ketver", 4), ("penk", 5), ("šeš", 6), ("septyn", 7), ("aštuon", 8), ("devyn", 9)]
NUM_FULL = re.compile(r"^(?:vien(?:as|a|ą|o|os|am|ai|u|eri|erių|erius|eriems|erios|eriais)|du|dvi|dviejų|dvejų|dviem|dvejus|dveji|trys|trijų|tris|trejų|trejus|treji|trims|"
                      r"(?:ketur|ketver|penk|penker|šeš|šešer|septyn|septyner|aštuon|aštuoner|devyn|devyner)(?:i|ių|is|ios|ias|iems|ioms|iais|iomis|iuose|iose)|"
                      r"dešimt|dešimties|dešimtis|(?:vienuolik|dvylik|trylik|keturiolik|penkiolik|šešiolik|septyniolik|aštuoniolik|devyniolik)(?:a|os|ai|ą)|"
                      r"(?:dvi|tris|keturias|penkias|šešias|septynias|aštuonias|devynias)dešimt(?:ies)?|"
                      r"šimt(?:as|o|ą|ai|ų|us)|tūkstan(?:tis|čio|tį|čiai|čių|čius)|milijon(?:as|o|ą|ai|ų|us))$")
FUNCTION_WORDS = set("ir ar arba bei kad į iš su be po už dėl per prie nuo iki apie pagal yra nėra gali turi kaip kai o bet jei jeigu ne tik taip pat "
                     "šio šios šiame šioje to tos tai tas ta tie jo jos jų kuris kuri kurie kurių kurio kurios kuriame kurioje būti buvo bus ant "
                     "tarp prieš todėl nes nei ją jį juos jas šis ši šie šį šią".split())


def iso(y, mon, d):
    try:
        return datetime.date(int(y), C.MONTHS[mon], int(d)).isoformat()
    except ValueError:
        return None


def number_of(words):
    """'dvidešimt penki' -> 25; None when a word is not a numeral."""
    total = cur = 0
    for w in words.split():
        if not NUM_FULL.match(w):
            return None
        if w.startswith("šimt"):
            cur = (cur or 1) * 100
        elif w.startswith("tūkstan"):
            total, cur = total + (cur or 1) * 1000, 0
        elif w.startswith("milijon"):
            total, cur = total + (cur or 1) * 1000000, 0
        else:
            cur += next(v for s, v in NUM_STEMS if w.startswith(s))
    return total + cur


def citations(t):
    """Every 'YYYY m. <mėnesio> D d. ... <kind> Nr. X' in a paragraph -> dicts with key, date, issuer words, quote."""
    out = []
    for m in DATE_RE.finditer(t):
        tail = t[m.end(): m.end() + 200]
        nd = DATE_RE.search(tail)
        if nd:
            tail = tail[:nd.start()]
        e, n = EU_RE.search(tail), NAT_RE.search(tail)
        k = min((x for x in (e, n) if x), key=lambda x: x.start(), default=None)
        if k is None:
            continue
        gap, before = tail[:k.start()], t[max(0, m.start() - 12): m.start()].lower()
        if not re.fullmatch(r"[^\W\d_]*(?:[\s-]+[^\W\d_]+)*\s*", gap.strip() + " ") or len(gap) > (90 if k is e else 40):
            continue  # another number, a bracket or a comma in between: the date belongs to something else
        if re.search(r"\b(?:iki|nuo|po|kaip)\s*$", before) or re.match(r"\s*redakcij", gap):
            continue  # "iki 2015 m. gruodžio 31 d. ...": a point in time, not the date of an act
        year = int(m.group(1))
        if k is e:
            key = ("EU", k.group(1).lower(), k.group(3))
        else:
            num = k.group(2).rstrip(".").upper()
            key = ("LT", "seimas", num) if SEIMAS_NR_RE.match(num) else ("LT", k.group(1).lower(), num, year)
        pre = t[max(0, m.start() - 80): m.start()]
        out.append({"key": key, "date": iso(*m.groups()), "date_text": m.group(0),
                    "issuer": " ".join(re.findall(r"[^\W\d_]+", pre)[-4:]).lower(),
                    "quote": (pre[-70:] + m.group(0) + tail[:k.end() + 60]).strip()})
    return out


def eu_year(key):
    """The year a European Union act number carries: 575/2013, 2019/2033, 2014/65(/ES), 1408/71, 92/12(/EEB)."""
    a, b = key[2].split("/")
    if key[1].lower() == "reglament":
        new_style, old_style = len(a) == 4 and 2015 <= int(a) <= 2100, len(b) == 4 and 1950 <= int(b) <= 2014
        if new_style and old_style:
            return None  # "2018/1999" or "2073/2005": the number alone does not tell
        if new_style or old_style:
            return int(a) if new_style else int(b)
        return 1900 + int(b) if len(b) == 2 and int(b) >= 50 else None
    if len(a) == 4 and 1950 <= int(a) <= 2100:
        return int(a)
    return 1900 + int(a) if len(a) == 2 and int(a) >= 50 else None


def split_of_act(doc):
    return "dev" if int(hashlib.sha256(doc.encode()).hexdigest(), 16) % 2 == 0 else "test"


def documents(data_dir):
    """-> dicts: doc, src (law|secondary|act), split, title, adopted (ISO or None), url"""
    for r in csv.DictReader(open(f"{data_dir}/corpus.csv", encoding="utf-8", newline="")):
        yield {"doc": r["doc_id"], "src": "law", "sub": "raw", "split": r["split"], "title": r["title"], "adopted": r["priimtas"], "nr": r["nr"],
               "url": f"https://www.e-tar.lt/portal/lt/legalAct/{r['doc_id']}/asr"}
    for r in csv.DictReader(open(f"{data_dir}/secondary.csv", encoding="utf-8", newline="")):
        yield {"doc": r["dokumento_id"], "src": "secondary", "sub": "secondary", "split": r["split"], "adopted": r["priimtas"], "nr": r["atv_dok_nr"],
               "title": f"{r['priemusi_inst'].splitlines()[0]} {r['priimtas']} {r['rusis'].lower()} Nr. {r['atv_dok_nr']}: {r['pavadinimas'][:120]}",
               "url": f"https://www.e-tar.lt/portal/lt/legalAct/{r['dokumento_id']}/asr"}
    for f in sorted(os.listdir(f"{data_dir}/acts")):
        if f.endswith(".json"):
            doc = json.load(open(f"{data_dir}/acts/{f}", encoding="utf-8"))["doc"]
            yield {"doc": doc, "src": "act", "sub": "acts", "split": split_of_act(doc), "title": None, "adopted": None, "nr": None,
                   "url": f"https://www.e-tar.lt/portal/lt/legalAct/{doc}"}


def main(data_dir, out_dir, role="all"):
    os.makedirs(out_dir, exist_ok=True)
    tally, found, cites = collections.Counter(), [], []
    seimas_reg, lb_reg = collections.defaultdict(set), collections.defaultdict(set)
    for r in csv.DictReader(open(f"{data_dir}/titles.csv", encoding="utf-8", newline="")):
        if r["nr"] and r["priimtas"]:
            seimas_reg[r["nr"].upper()].add(r["priimtas"])
    for r in csv.DictReader(open(f"{data_dir}/secondary.csv", encoding="utf-8", newline="")):
        if r["priemusi_inst"].startswith("Lietuvos bank") and r["rusis"] == "Nutarimas":
            lb_reg[(r["priimtas"][:4], r["atv_dok_nr"].upper())].add(r["priimtas"])

    def add(d, klass, par, quote, **ev):
        found.append({"class": klass, "doc": d["doc"], "src": d["src"], "split": d["split"], "title": d["title"], "art": par["art"],
                      "quote": quote, "url": d["url"], **ev})

    docs = list(documents(data_dir))
    for d in docs:
        p = store.page(data_dir, d["sub"], fname(d["doc"]) + ".html")
        if not store.has(p):
            tally["page_missing_" + d["src"]] += 1
            continue
        pars = flattext.paragraphs(store.text(p))
        tally["docs_" + d["src"]] += 1
        tally["paragraphs"] += len(pars)
        if d["src"] == "act":  # its own title and date of adoption are in the head of the page
            for par in pars[:14]:
                h = HEAD_RE.match(par["t"])
                if h:
                    d["adopted"], d["nr"] = iso(*h.groups()[:3]), h.group(4).upper()
                    break
            d["title"] = " ".join(x["t"] for x in pars[:3])[:240]
            tally["act_head_found"] += d["adopted"] is not None
        if d["nr"] and d["adopted"] and SEIMAS_NR_RE.match(d["nr"].upper()):
            seimas_reg[d["nr"].upper()].add(d["adopted"])
        depth, prev = 0, None
        for par in pars:
            t = par["t"]
            in_quote = depth > 0 or t.startswith("„")
            depth = max(0, depth + t.count("„") - t.count("“"))
            # ---- citations (K1 now, K2 after all texts are read)
            for c in citations(t):
                tally["citations"] += 1
                cites.append((d, par, c))
            # ---- T1: a time limit that had passed at adoption
            if d["adopted"]:
                for m in IKI_RE.finditer(t):
                    when = iso(*m.groups()[1:])
                    if when and when < d["adopted"]:
                        s0 = max(t.rfind(". ", 0, m.start()) + 2, 0)
                        s1 = t.find(". ", m.end())
                        sent = t[s0: (s1 + 1 if s1 >= 0 else len(t))]
                        duty = bool(DUTY_RE.search(t[m.end(): m.end() + 70]))
                        tally["T1_limit_before_adoption"] += 1
                        tally["T1_with_duty_word"] += duty
                        add(d, "T1" if duty else "T1i", par, sent[:500], limit=when, adopted=d["adopted"], in_quote=in_quote)
            # ---- N1: digits and words disagree
            for m in NUMW_RE.finditer(t):
                n = number_of(m.group(2))
                if n is None:
                    continue
                tally["N1_pairs"] += 1
                if n != int(m.group(1).replace(" ", "")):
                    add(d, "N1", par, t[max(0, m.start() - 120): m.end() + 80], digits=m.group(1), words=m.group(2), words_value=n)
            # ---- P1: the same paragraph twice in a row
            if prev is not None and t == prev and len(t) >= 80 and len(t.split()) >= 10 and re.search(r"[.;:]$", t) and re.search(r"[a-ząčęėįšųūž]{4}", t):
                add(d, "P1", par, t[:300])
            prev = t
            # ---- E1x, E2x: the frozen rules, on every paragraph
            for m in C.DATE_RE.finditer(t):
                if iso(*m.groups()) is None:
                    add(d, "E1x", par, t[max(0, m.start() - 120): m.end() + 60], date_text=m.group(0))
            for m in K3_RE.finditer(t):
                add(d, "K3", par, t[max(0, m.start() - 120): m.end() + 100], number=m.group(1))
            for m in C.REPEAT_RE.finditer(t) if len(t.split()) > 6 else ():
                w = m.group(1)
                add(d, "E2x", par, t[max(0, m.start() - 90): m.end() + 60], word=w, function_word=w.lower() in FUNCTION_WORDS)

    # ---- K1: the date of a cited act against the tables on disk
    for d, par, c in cites:
        k = c["key"]
        if c["date"] is None:
            continue
        if k[1] == "seimas" and k[2] in seimas_reg:
            tally["K1_checked_seimas"] += 1
            if c["date"] not in seimas_reg[k[2]]:
                add(d, "K1", par, c["quote"], cited=c["date"], register=sorted(seimas_reg[k[2]]), number=k[2])
        elif k[1] == "nutarim" and "banko valdybos" in c["issuer"]:
            reg = lb_reg.get((str(k[3]), k[2]))
            if reg:
                tally["K1_checked_lb"] += 1
                if c["date"] not in reg:
                    add(d, "K1", par, c["quote"], cited=c["date"], register=sorted(reg), number=k[2])
    # ---- K2: the same act cited with different dates (counted by documents, an act's own quotation of a law does not vote twice)
    groups = collections.defaultdict(lambda: collections.defaultdict(set))
    samples = collections.defaultdict(lambda: collections.defaultdict(list))
    for d, par, c in cites:
        if c["date"]:
            groups[c["key"]][c["date"]].add(d["doc"])
            samples[c["key"]][c["date"]].append(f"{d['src']} {d['doc']} {par['art']} str.: {c['quote'][:170]}")
        # ---- K4: the year in the number of a European Union act and the year of its date
        ny = eu_year(c["key"]) if c["key"][0] == "EU" else None
        if ny and c["date"]:
            y = int(c["date"][:4])
            tally["K4_checked"] += 1
            if abs(ny - y) >= 2:
                add(d, "K4", par, c["quote"], cited=c["date"], number=c["key"][2], number_year=ny)
    tally["K2_acts_cited"] = len(groups)
    tally["K2_acts_cited_in_2plus_documents"] = sum(1 for g in groups.values() if len(set().union(*g.values())) > 1)
    for d, par, c in cites:
        g = groups.get(c["key"])
        if not c["date"] or not g or len(g) < 2:
            continue
        ranked = sorted(g.items(), key=lambda kv: (-len(kv[1]), kv[0]))
        top, second = ranked[0], ranked[1]
        tie = len(top[1]) == len(second[1])
        if c["date"] != top[0] or tie:
            add(d, "K2", par, c["quote"], cited=c["date"], key=list(c["key"]), tie=tie, issuer=c["issuer"],
                dates={k: len(v) for k, v in ranked}, variants={k: samples[c["key"]][k][:3] for k, _ in ranked})
    tally["K2_keys_with_2plus_dates"] = sum(1 for g in groups.values() if len(g) > 1)

    chosen = [f for f in found if role == "all" or f["split"] == role]
    for f in chosen:
        tally["found_" + f["class"]] += 1
    with open(f"{out_dir}/extra_{role}.jsonl", "w", encoding="utf-8") as o:
        for f in chosen:
            o.write(json.dumps(f, ensure_ascii=False) + "\n")
    script = hashlib.sha256(b"".join(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), n), "rb").read()
                                     for n in ("extra_checks.py", "flattext.py"))).hexdigest()
    json.dump({"role": role, "script_sha256": script, "tally": dict(sorted(tally.items()))},
              open(f"{out_dir}/extra_{role}_metrics.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps(dict(sorted(tally.items())), ensure_ascii=False, indent=1))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main(*sys.argv[1:])

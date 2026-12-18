"""Evidence cards for the verifiers (AI now, a lawyer later).

The text on a card is cut from the official page by a second, deliberately simple reader that shares
no code with parse.py: paragraphs in page order, an article = the lines from its heading to the next heading.
If the two readers disagree, the card says so - that disagreement is itself a check on the tool.

usage: python -I run.py cards <data_dir> <out_dir> <findings.jsonl> [more.jsonl ...]
"""
import collections
import json
import os
import re
import sys

from lxml import html as LH

from . import store

ART_RE = re.compile(r"^(\d+(?:\.\d+)?(?:\^\d+)?)\s*straipsnis\b", re.I)  # 5, 75^2, and 6.923 as in the Civil Code
PART_RE = re.compile(r"^(\d+(?:\^\d+)?)\.\s?\S")
PER_BATCH = 28
_lines = {}

GROUPS = [("nuorodos", ("A1", "A2", "C1", "C2")), ("istatymai", ("B", "B2", "D")), ("pagrindas", ("S1",)), ("forma", ("G1", "E1")),
          ("perkelta", ("S2",)), ("redakcijos", ("S3a",)), ("savokos", ("S4a", "S4b")), ("institucijos", ("S5",)), ("ratas", ("S6a", "S6b"))]

HOW = {
    "nuorodos": "Įrankis teigia: sakinys nurodo straipsnį, dalį ar punktą, kuris neteko galios arba kurio nėra. FAKTAS = ar iš kortelės teksto matyti, kad nurodyto vieneto tikrai nėra arba jis netekęs galios (ir kad nuoroda tikrai veda į tą įstatymą). TRŪKUMAS = ar tai taisytina klaida dabar galiojančiame tekste (ne, jei sakinys sąmoningai kalba apie praeitį ar pereinamąjį laikotarpį).",
    "istatymai": "Įrankis teigia: tekste įvardytas įstatymas, kurio tokiu pavadinimu nebėra galiojančio (B, B2), arba tekstas parašytas anksčiau, nei priimtas dabar tą pavadinimą turintis įstatymas ar kodeksas (D). FAKTAS = ar sakinys tikrai įvardija būtent tą įstatymą. TRŪKUMAS = ar nuoroda turėjo būti atnaujinta (ne, jei tai netekusių galios aktų sąrašas, pereinamoji nuostata ar sąmoninga nuoroda į praeitį).",
    "pagrindas": "Įrankis teigia: galiojančio Lietuvos banko nutarimo preambulėje kaip teisinis pagrindas nurodyta įstatymo nuostata, kurios dabar nėra / kuri neteko galios, arba įstatymas, kuris nebegalioja. FAKTAS = ar preambulė tikrai remiasi ta nuostata ir ar iš kortelės matyti, kad jos dabar nėra. TRŪKUMAS = ar akto nurodytas teisinis pagrindas pasenęs taip, kad jį reikėtų peržiūrėti (jei kortelėje parašyta, kad priėmimo dieną nuostata egzistavo, tai pasenęs pagrindas, ne priėmimo klaida - vis tiek vertink, ar tai trūkumas).",
    "forma": "G1: tame pačiame straipsnyje du galiojantys vienetai turi tą patį numerį. E1: neįmanoma data. FAKTAS = ar tai matyti iš teksto. TRŪKUMAS = ar tai taisytina.",
    "perkelta": "Įrankis teigia: nuoroda formaliai veikia, bet tekstas, apie kurį ji buvo rašyta, po pakeitimų atsidūrė kitu numeriu, o dabartinis nurodyto numerio turinys kitas. FAKTAS = ar „tada“ tekstas tikrai sutampa su „dabar kitur“ tekstu ir skiriasi nuo „dabar nurodytu numeriu“. TRŪKUMAS = ar pagal sakinio prasmę nuoroda dabar veda ne ten (ne, jei dabartinis turinys sakiniui tinka).",
    "redakcijos": "Įrankis teigia: straipsnio tekstas dviejose gretimose suvestinėse redakcijose skiriasi, nors pastabose neatsirado naujo keičiančio akto, o naujos formuluotės nerasta nė viename pastabose nurodytame akte. FAKTAS = ar „prieš“ ir „po“ ištraukos tikrai skiriasi turiniu (ne tik tarpais ar skyryba). TRŪKUMAS = ar tai panašu į suvestinės redakcijos rengimo klaidą ar tylų pataisymą (neaišku, jei gali būti etapais įsigaliojantis pakeitimas).",
    "savokos": "Įrankis teigia: tekstas sako „kaip apibrėžta X įstatyme“ (arba nurodo konkrečią dalį), bet ten tokios sąvokos apibrėžimo nerasta. FAKTAS = ar sakinys tikrai remiasi apibrėžimu kitame akte ar vienete. TRŪKUMAS = ar tai tikėtina klaida (ne, jei „apibrėžta“ pavartota laisvai, reikšme „nustatyta“, arba sąvoka ten akivaizdžiai yra kita forma).",
    "institucijos": "Įrankis teigia: tekste minima institucija, kuri seniai nepriima teisės aktų (galbūt panaikinta). FAKTAS = ar tekste tikrai minima būtent ta institucija. TRŪKUMAS = ar tekstas dabar jai priskiria veikiančią pareigą ar teisę (ne, jei tai istorinė ar pereinamoji nuostata apie jos likvidavimą). Jei žinai, kad institucija panaikinta ar tebeveikia, parašyk tai paaiškinime.",
    "ratas": "S6a: vienetas nurodo pats save. S6b: du vienetai nukreipia vienas į kitą. FAKTAS = ar tai matyti iš teksto. TRŪKUMAS = ar dėl to norma neveikia arba numeris akivaizdžiai klaidingas (ne, jei tai įprasta abipusė nuoroda ar tos pačios dalies kita pastraipa).",
}


def squash(s):
    return re.sub(r"[\W_]+", "", (s or "").lower())


def lines_of(path):
    if path not in _lines:
        if not store.has(path):
            return None
        d = LH.fromstring(store.text(path, "replace"))
        for s in d.iter("sup"):
            s.text = "^" + (s.text or "")
        _lines[path] = [x for x in (re.sub(r"\s+", " ", p.text_content()).strip() for p in d.body.iter("p")) if x]
        if len(_lines) > 80:
            _lines.pop(next(iter(_lines)))
    return _lines[path]


def blocks(lines, num):
    out, cur = [], None
    for l in lines:
        m = ART_RE.match(l)
        if m:
            if cur is not None:
                out.append(cur)
            cur = [l] if m.group(1) == num else None
        elif cur is not None:
            cur.append(l)
    if cur is not None:
        out.append(cur)
    return out


def part_lines(block, part):
    a = next((i for i, l in enumerate(block) if i and re.match(rf"^{re.escape(part)}\.\s?\S", l)), None)  # not the heading: "6.923 straipsnis" is not part 6
    if a is None:
        return None
    b = next((j for j in range(a + 1, len(block)) if PART_RE.match(block[j])), len(block))
    return block[a:b]


def cut(s, n):
    return s if len(s) <= n else s[:n] + " […]"


def where_is(lines, quote, art=None):
    """Find the quoted sentence with the second reader. -> (line index or None, text with neighbours)"""
    key = squash(quote)[:60]
    if len(key) < 15:
        return None, ""
    hits = [i for i, l in enumerate(lines) if key in squash(l)] or [i for i, l in enumerate(lines) if squash(l) and squash(l)[:60] in squash(quote) and len(squash(l)) > 25]
    if not hits:
        return None, ""
    i = hits[0]
    l, k = lines[i], squash(lines[i]).find(key)
    a = max(0, int(len(l) * k / max(1, len(squash(l)))) - 200) if k > 0 else 0  # keep the quoted place in view
    return i, ("[…] " if a else "") + cut(l[a:], 650)


def target_view(lines, at):
    """What the second reader finds at an address. -> text for the card"""
    bl = blocks(lines, at["art"])
    if not bl:
        nums = [m.group(1) for l in lines for m in [ART_RE.match(l)] if m]
        base = at["art"].split("^")[0]
        near = [n for n in nums if n.split("^")[0] in (base, str(int(base) - 1), str(int(base) + 1))] if base.isdigit() else []
        return f"Straipsnio „{at['art']} straipsnis“ antraštės puslapyje NĖRA. Gretimi rasti straipsniai: {', '.join(dict.fromkeys(near)) or '-'} (iš viso antraščių: {len(nums)})."
    b = max(bl, key=len)
    head = cut(b[0], 200) + (f"  [tokių antraščių puslapyje: {len(bl)}]" if len(bl) > 1 else "")
    if not at.get("part") and not at.get("point"):
        return head + "\n" + cut(" | ".join(b[1:4]), 500)
    host = b
    if at.get("part"):
        pl = part_lines(b, at["part"])
        if pl is None:
            have = [m.group(1) for l in b[1:] for m in [PART_RE.match(l)] if m]
            return head + f"\nDalies „{at['part']}.“ straipsnyje NĖRA. Rastos dalys: {', '.join(have) or 'nenumeruotas tekstas'}.\n" + cut(" | ".join(b[1:3]), 300)
        host = pl
    if at.get("point"):
        pt = next((l for l in host if re.match(rf"^{re.escape(at['point'])}\)", l)), None)
        if pt is None:
            have = [m.group(1) for l in host for m in [re.match(r"^(\d+(?:\^\d+)?)\)", l)] if m]
            return head + "\n" + cut(host[0], 300) + f"\nPunkto „{at['point']})“ čia NĖRA. Rasti punktai: {', '.join(have) or 'punktų nėra'}."
        return head + "\n" + cut(host[0], 250) + "\n" + cut(pt, 500)
    return head + "\n" + cut(" | ".join(host[:4]), 420)


def shown_title(title, at):
    """A code is published inside the law that approves it; when the address is in the code, name the code."""
    if at and at.get("seg") and ". " in (title or ""):
        return title.rsplit(". ", 1)[1]
    return title or ""


def path_of(data_dir, doc):
    f = doc.replace(".", "_")
    for sub in ("raw", "secondary"):
        p = store.page(data_dir, sub, f + ".html")
        if store.has(p):
            return p
    return None


def card(f, data_dir, extra):
    ev = f.get("evidence") or {}
    k = f["class"]
    host = f.get("host") if isinstance(f.get("host"), dict) else {}
    at = f.get("at") or {"art": host.get("art") or (str(f.get("host")).split()[0] if f.get("host") else None), "part": host.get("part"), "point": None}
    where = "preambulė" if at.get("art") == "preambulė" else f"{at.get('art')} str." + (f" {at['part']} d." if at.get("part") else "") + (f" {at['point']} p." if at.get("point") else "")
    claim = f.get("claim") or {"repealed": "nurodytas vienetas neteko galios", "repealed_section": "nurodytas vienetas yra netekusiame galios skirsnyje",
                               "missing": "nurodyto vieneto dabartinėje redakcijoje nėra", "law_not_in_force": "nurodytas įstatymas nebegalioja",
                               "predecessor": "tekstas senesnis už dabar tą pavadinimą turintį įstatymą", "duplicate": "du vienetai tuo pačiu numeriu",
                               "impossible_date": "neįmanoma data"}.get(f.get("status"), f.get("status") or "")
    two_articles = k == "G1" and f.get("level") == "article"  # the number of an article printed twice: there is no host article and no list
    if two_articles:
        where, claim = f"straipsnis Nr. {f.get('num')}", f"du straipsniai pažymėti tuo pačiu numeriu: {f.get('num')}"
    if k == "G1" and not claim:  # a numbering finding has no sentence and no status: say what is claimed
        claim = "tame pačiame straipsnyje keli galiojantys vienetai pažymėti tuo pačiu numeriu: " + ", ".join(str(d) for d in f.get("duplicates") or [])
    out = [f"### {f['id']} · {k}", f"Aktas: {f['law'][:150]} — {where}", f"Teiginys: {claim}" + (f" → {shown_title(f.get('target_law', ''), f.get('tgt'))[:90]} {f.get('target') or ''}" if f.get("target_law") and not f.get("claim") else "")]
    p = path_of(data_dir, f["doc"])
    lines = lines_of(p) if p else None
    quote = f.get("quote") or ""
    i, ctx = where_is(lines, quote) if lines else (None, "")
    if ctx or quote:  # a finding about numbering has no sentence to look for
        out.append("Sakinys oficialiame puslapyje (antrasis skaitytuvas):\n«" + ctx + "»" if ctx else "Sakinio antrasis skaitytuvas NERADO; įrankio ištrauka:\n«" + cut(quote, 600) + "»")
    if f.get("ref") or ev.get("ref"):
        out.append(f"Nuoroda: „{f.get('ref') or ev.get('ref')}“")
    tgt_doc = f.get("target_doc") or ev.get("target_doc")
    tgt_at = f.get("tgt") or ev.get("target_at")
    if k in ("A1", "A2", "C1", "C2", "S4b", "S6a", "S2") or (k == "S1" and f.get("tgt")):
        tp = path_of(data_dir, tgt_doc) if tgt_doc else None
        tl = lines_of(tp) if tp else None
        if tl and tgt_at and tgt_at.get("art"):
            out.append(f"Nurodyta vieta dabar ({shown_title(f.get('target_law') or ev.get('target_law') or '', tgt_at)[:80]}):\n«" + target_view(tl, tgt_at) + "»")
    if k == "S2":
        ep = store.page(data_dir, "editions", tgt_doc.replace(".", "_"), ev["then_edition"] + ".html")
        el = lines_of(ep)
        if el:
            out.append(f"Ta pati vieta {ev['as_of']} redakcijoje (kai nuoroda jau buvo):\n«" + target_view(el, tgt_at) + "»")
        out.append(f"Dabar tas tekstas yra {ev['moved_to']}:\n«" + target_view(tl, ev["moved_at"]) + "»")
    if k == "S3a":
        out.append(f"Redakcija nuo {ev['edition_before']['from']}:\n«{cut(ev['text_before'], 500)}»\nRedakcija nuo {ev['edition_after']['from']}:\n«{cut(ev['text_after'], 500)}»")
        out.append(f"Pastabose nurodyti aktai (paskutiniai): {', '.join(ev['acts_named']) or '-'}; naujos formuluotės ieškota aktuose: {', '.join(ev['acts_checked']) or 'nė vieno su nuoroda'}; pakeistų vietų: {ev['changed_places']}")
    if k == "S6b":
        op = path_of(data_dir, ev["other_doc"])
        j, octx = where_is(lines_of(op), ev["other_quote"]) if op else (None, "")
        out.append(f"Atgalinė nuoroda ({ev['other_at']}, „{ev['other_ref']}“):\n«" + (octx or cut(ev["other_quote"], 500)) + "»")
    if k == "S4a":
        out.append(f"Tiksliniame įstatyme apibrėžtų sąvokų: {ev.get('definitions_in_target')}; junginys kitur tekste pavartotas {ev.get('term_used_in_target')} k." + (f" (pirmą kartą {ev['term_first_used_at']})" if ev.get("term_first_used_at") else ""))
    if k == "S5":
        out.append(f"Registre: „{ev['institution']}“ priėmė {ev['acts']} aktų, pirmą {ev['first_act']}, paskutinį {ev['last_act']}.")
    if k in ("B", "B2", "D") or (k == "S1" and not f.get("tgt")):
        t = f.get("target_law") or ev.get("target_law") or ""
        rf = f.get("repealed_from") or ev.get("repealed_from") or ""
        out.append(f"Registre: {t[:120]} — " + (f"negalioja nuo {rf}" if k != "D" and f.get("status") != "predecessor" else f"dabartinis tokio pavadinimo aktas galioja nuo {rf}; cituojantis tekstas datuotas anksčiau"))
    if two_articles:
        bl = blocks(lines, str(f.get("num"))) if lines else []
        out.append(f"Įrankio duomenys: lygmuo straipsnis, pasikartojantis numeris {f.get('num')}; antrasis skaitytuvas straipsnių tokiu numeriu rado {len(bl)}")
        if f.get("copy_is_only_a_repeal_mark"):
            out.append("Įrankio duomenys: viena iš kopijų yra tik žyma „neteko galios“ (du galiojantys straipsniai tuo pačiu numeriu – tik jei abi kopijos turi tekstą)")
        if bl:
            out.append("Straipsniai tuo numeriu, kiekvieno pradžia (antrasis skaitytuvas):\n«" + "»\n«".join(cut(" | ".join(b), 500) for b in bl[:4]) + "»")
    elif k == "G1":
        bl = blocks(lines, at["art"]) if lines else []
        num = (f.get("duplicates") or [""])[0] if isinstance(f.get("duplicates"), list) else f.get("duplicates") or ""
        out.append(f"Įrankio duomenys: vieta {f.get('host')}, lygmuo {f.get('level')}, pasikartojantys numeriai {f.get('duplicates')}")
        if f.get("copy_is_only_a_repeal_mark"):
            out.append("Įrankio duomenys: viena iš kopijų yra tik žyma „neteko galios“ (du galiojantys vienetai tuo pačiu numeriu – tik jei abi kopijos turi tekstą)")
        if bl:
            b = max(bl, key=len)
            starts = [i for i, l in enumerate(b) if i and re.match(r"^\d+(\^\d+)?[.)]\s", l)]  # every numbered line of the article
            dup = []
            for i in starts:
                if re.match(rf"^{re.escape(str(num))}[.)]", b[i]):  # the whole unit: up to the next numbered line, registry notes included
                    dup.append(cut(" | ".join(b[i:next((j for j in starts if j > i), len(b))]), 700))
            out.append(f"Straipsnio antraštė: «{cut(b[0], 200)}». Numeruotų eilučių numeriai iš eilės: " + ", ".join(re.match(r"^\d+(\^\d+)?", b[i]).group(0) for i in starts))
            out.append("Vienetai tuo numeriu, kiekvienas visas (antrasis skaitytuvas):\n«" + "»\n«".join(dup[:4]) + "»")
    x = extra.get(f["id"], {})
    facts = []
    if x.get("history"):
        facts.append("istorija: " + {"broke_later": "nuoroda buvo teisinga, tikslas panaikintas vėliau", "born_broken": "nuoroda įrašyta, kai tikslo jau nebebuvo",
                                    "removed_without_placeholder": "tikslas kadaise buvo, vėliau dingo be žymos", "never_existed": "tikslo nebuvo nė vienoje redakcijoje",
                                    "not_yet_in_force": "tikslas dar neįsigaliojęs"}.get(x["history"], x["history"]))
    if f.get("then"):
        facts.append({"existed_then": "preambulės rašymo dieną nuostata egzistavo", "absent_then": "preambulės rašymo dieną nuostatos NEBUVO",
                      "in_force_soon_after": "preambulės rašymo dieną nuostata jau buvo priimta, įsigaliojo netrukus", "unreadable_then": "tos dienos redakcijos struktūra neįskaitoma",
                      "repealed_then": "preambulės rašymo dieną nuostata jau buvo netekusi galios"}.get(f["then"], "tos dienos redakcija nepatikrinta"))
    if x.get("origin"):
        facts.append("kilmė: " + {"in_amending_act": f"sakinys toks pat priimtame keičiančiame akte {x.get('act', '')}", "in_original_text": "sakinys toks pat pirminiame priimtame tekste",
                                  "not_in_linked_acts": "sakinio nerasta pastabose nurodytuose aktuose", "no_linked_act": "pastabose nėra aktų su nuoroda",
                                  "not_in_original_text": "sakinio nerasta pirminiame tekste",
                                  "whole_law_reenacted_not_traced": "visas įstatymas išdėstytas nauja redakcija, kilmė nepatikrinta"}.get(x["origin"], x["origin"]))
    weak = f.get("weak") or ev.get("weak") or []
    if weak:
        facts.append("įrankio abejonės: " + ", ".join(weak))
    if f.get("hint_lost_superscript"):
        facts.append("galimas pamestas viršutinis indeksas: " + str(f["hint_lost_superscript"])[:80])
    if facts:
        out.append("Papildomai: " + "; ".join(facts))
    out.append(f"Šaltinis: {f.get('url', '')}")
    return "\n".join(out), ctx != ""


def main(data_dir, out_dir, *paths):
    os.makedirs(f"{out_dir}/cards", exist_ok=True)
    extra = collections.defaultdict(dict)
    for name, key in (("history.jsonl", "history"), ("origin.jsonl", "origin")):
        p = f"{out_dir}/{name}"
        if os.path.exists(p):
            for line in open(p, encoding="utf-8"):
                r = json.loads(line)
                extra[r["id"]][key] = r.get("verdict") if key == "history" else r.get("origin")
                if key == "origin" and r.get("act"):
                    extra[r["id"]]["act"] = r["act"]
    fs = [json.loads(l) for p in paths for l in open(p, encoding="utf-8")]
    fs = [f for f in fs if f.get("tier") != "info" and f["class"] not in ("G2", "E2")]
    index, stats = {}, collections.Counter()
    for gname, classes in GROUPS:
        g = sorted((f for f in fs if f["class"] in classes), key=lambda f: f["id"])  # id order = arbitrary but fixed
        for b in range(0, len(g), PER_BATCH):
            name = f"{gname}-{b // PER_BATCH + 1:02d}"
            body = [f"# Kortelės: {name}", "", HOW[gname], "",
                    "Kiekvienai kortelei atsakyk tik pagal jos tekstą. fact: yes | no | unclear. defect: yes | no | unclear. why: iki 20 žodžių.", ""]
            for f in g[b: b + PER_BATCH]:
                text, located = card(f, data_dir, extra)
                stats["cards"] += 1
                stats["sentence_located_by_second_reader"] += located
                body += [text, ""]
            open(f"{out_dir}/cards/{name}.md", "w", encoding="utf-8").write("\n".join(body))
            index[name] = [f["id"] for f in g[b: b + PER_BATCH]]
    json.dump({"batches": index, "stats": dict(stats)}, open(f"{out_dir}/cards/index.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(dict(stats), {k: len(v) for k, v in index.items()})


def recheck(data_dir, out_dir, ids, *paths):
    """Issue again the cards of the given findings (after the card builder was corrected). A re-issued card replaces the earlier
    one of the same id, and votes cast on the earlier card no longer count (verify.py). One file per group of classes."""
    want = set(ids.split(","))
    fs = {}
    for p in paths:
        for l in open(p, encoding="utf-8"):
            f = json.loads(l)
            if f["id"] in want:
                fs.setdefault(f["id"], f)
    extra = collections.defaultdict(dict)
    if os.path.exists(f"{out_dir}/origin.jsonl"):
        for line in open(f"{out_dir}/origin.jsonl", encoding="utf-8"):
            r = json.loads(line)
            extra[r["id"]].update(origin=r.get("origin"), **({"act": r["act"]} if r.get("act") else {}))
    idx = json.load(open(f"{out_dir}/cards/index.json", encoding="utf-8"))
    n = sum(1 for k in idx["batches"] if k.startswith("recheck"))
    for gname, classes in GROUPS:
        g = sorted((f for f in fs.values() if f["class"] in classes), key=lambda f: f["id"])
        if not g:
            continue
        n += 1
        name = f"recheck-{n:02d}"
        body = [f"# Kortelės: {name}", "", HOW[gname], "",
                "Kiekvienai kortelei atsakyk tik pagal jos tekstą. fact: yes | no | unclear. defect: yes | no | unclear. why: iki 20 žodžių.", ""]
        for f in g:
            body += [card(f, data_dir, extra)[0], ""]
        open(f"{out_dir}/cards/{name}.md", "w", encoding="utf-8").write("\n".join(body))
        idx["batches"][name] = [f["id"] for f in g]
        print(name, [f["id"] for f in g])
    json.dump(idx, open(f"{out_dir}/cards/index.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    recheck(*sys.argv[2:]) if sys.argv[1] == "recheck" else main(*sys.argv[1:])

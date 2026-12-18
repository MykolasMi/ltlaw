"""Public findings page: one list, one status and one plain error type for every entry.

Input:  out/site/radiniai-full.html and out/site/radiniai-full.json (what ops/make_radiniai.py writes; needs the E: drive)
Output: docs/radiniai.html, docs/radiniai/*.json   (docs/tekstai/ stays as it is)
Run from the repo root:  python -I -X utf8 ops/build_findings.py
Nothing is judged again here: the status and the type are read from what the generator already wrote.
"""
import collections, html, json, os, re, shutil, sys

sys.path.insert(0, "ops")
import site_style as SITE

FULL = open("out/site/radiniai-full.html", encoding="utf-8").read()
ROWS = json.load(open("out/site/radiniai-full.json", encoding="utf-8"))
MAIN = FULL[FULL.index("<main>"):FULL.index("</main>")]

STATUS = [  # key, name, colour, what it means (the same words stand on docs/index.html and docs/metodika.html)
    ("ok", "Patikrinta", "#3f9b5e", "Stipresnis DI modelis sulygino vietą su oficialiu tekstu ir patvirtino klaidą."),
    ("tik", "Tikėtina klaida", "#d9822b", "Dvi patikros sutaria, kad tai klaida, bet su oficialiu tekstu jos dar nelyginome. Dalis pasirodys ne klaidos."),
    ("ziu", "Reikia pažiūrėti", "#6b7075", "Antra patikra abejojo arba programa negalėjo nustatyti. Daug šių vietų pasirodys ne klaidos."),
]
TYPES = [
    ("ref", "Bloga nuoroda"), ("text", "Teksto klaida"), ("term", "Nevienodos sąvokos"), ("contra", "Prieštaravimas"),
    ("date", "Blogas terminas ar data"), ("upd", "Neaiškus pakeitimas"), ("num", "Numeracijos klaida"), ("body", "Institucijų painiava"), ("other", "Kita"),
]
CODE = {"A1": "ref", "A2": "ref", "C1": "ref", "C2": "ref", "ND": "ref", "S1": "ref", "S2": "ref", "S6a": "ref", "S6b": "ref", "B": "ref", "B2": "ref", "D": "ref",
        "K": "ref", "K1": "ref", "K2": "ref", "K3": "ref", "K4": "ref", "PR": "contra", "SK": "contra", "TX": "text", "E2": "text", "E2x": "text",
        "SV": "term", "S4a": "term", "S4b": "term", "T1": "date", "T1i": "date", "E1": "date", "E1x": "date", "G1": "num", "G2": "num",
        "S5": "body", "KT": "upd", "NG": "upd", "S3a": "upd"}
KIND = {"ref": "ref", "text": "text", "term": "term", "contradiction": "contra", "expired": "date", "date": "date", "numbering": "num", "body": "body", "other": "other"}
W = {"136": "ref", "197": "ref", "378": "contra", "522": "text"}  # four entries found by hand: typed by what their text says
LABEL = {"S3a": "Straipsnio tekstas pasikeitė, bet nenurodyta, kuris įstatymas jį pakeitė.", "D": "Nuoroda parašyta anksčiau, nei priimtas aktas, kuris dabar turi tą pavadinimą.",
         "A1": "Nurodyta to paties įstatymo vieta panaikinta.", "A2": "Nurodytos vietos tame pačiame įstatyme nėra.", "C1": "Nurodyta kito įstatymo vieta panaikinta.",
         "C2": "Nurodytos kito įstatymo vietos nėra.", "B": "Minimas įstatymas, kuris nebegalioja.", "B2": "Minimas įstatymas, kuris nebegalioja.", "E2": "Tas pats žodis pakartotas du kartus.",
         "E2x": "Tas pats žodis pakartotas du kartus.", "E1x": "Tokios datos kalendoriuje nėra.", "G1": "Tas pats numeris pavartotas du kartus.", "G2": "Praleistas numeris.",
         "K1": "Nesutampa cituojamo akto data ar numeris.", "K2": "Nesutampa cituojamo ES akto data.", "K4": "Nesutampa cituojamo ES akto numeris.", "S1": "Akto teisinis pagrindas – nuostata, kurios dabar nebėra."}


def plain(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


def line(s, n=330):  # one line for the list: text with superscripts kept
    s = re.sub(r"<sup>(.*?)</sup>", "\x01\\1\x02", s, flags=re.S)
    s = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()
    if len(s) > n:
        s = s[:n].rsplit(" ", 1)[0] + "…"
        if s.count("\x01") > s.count("\x02"):
            s = s[:s.rindex("\x01")] + "…"
    return html.escape(s, quote=False).replace("\x01", "<sup>").replace("\x02", "</sup>")


def grab(pat, s, d=""):
    m = re.search(pat, s, re.S)
    return m.group(1) if m else d


def dl(h):
    m = re.search(r'<dl class="rows">(.*?)</dl>', h, re.S)
    return re.findall(r"<dt[^>]*>(.*?)</dt><dd[^>]*>(.*?)</dd>", m.group(1), re.S) if m else []


def rows_html(pairs):
    return '<dl class="rows">' + "".join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in pairs) + "</dl>"


def go(h, extra=""):
    url = grab(r'<a href="([^"]+)"', h)
    return f'<p class="go"><a href="{url}">Atversti e-tar.lt</a>{extra}</p>'


EN = '<span class="edl">Paaiškinimas kol kas tik anglų kalba.</span>'
out = []


def words(x):  # nobody "read" anything on this page: there was a program, a first check and a second check
    for a, b in ((r"abu (?:DI|AI) skaitytojai", "abi DI patikros"), (r"Abu (?:DI|AI) skaitytojai", "Abi DI patikros"), (r"(?:DI|AI) skaitytojai: Haiku – ([^;<]+); Sonnet – ([^<;]+)", r"dvi DI patikros: \1 ir \2"),
                 (r"(?:DI|AI) skaitytojas \(Haiku\)", "DI patikra"), (r"(?:DI|AI) skaitytojas", "DI patikra"), (r"(?:DI|AI) skaitytojai", "DI patikros"), (r"Vienas iš dviejų DI skaitytojų", "Viena iš dviejų DI patikrų"), (r"DI skaitytojams", "DI patikroms"),
                 (r"ką aprašo skaitytojas", "kas aprašyta"), (r"abiejų skaitytojų", "abiejų patikrų"), (r"\bskaitytojai", "patikros"), (r"\bskaitytojas", "pirma patikra")):
        x = re.sub(a, b, x)
    return x


def add(st, ty, src, lvl, title, place, sub, why, body, t=None, num=""):
    assert st in ("ok", "tik", "ziu", "ne") and ty in dict(TYPES), (st, ty)
    if t is not None:
        body = f'<div data-t="{t}"></div>' + body
    body = words(body)
    out.append(dict(num=num, st=st, ty=ty, src=src, lvl=lvl, title=line(title, 220), place=line(place, 90), sub=line(sub, 160), why=words(why), body=body))


# ---- numbered findings
secs = [(i, MAIN.index(f'<section id="{i}"')) for i in ("l1", "l2", "l3", "l4", "laws")]
for m in re.finditer(r'<article class="item".*?</article>', MAIN, re.S):
    a = m.group(0)
    lvl = sum(m.start() >= p for _, p in secs)
    num = grab(r'class="num">(.*?)</span>', a)
    if not num:  # three entries that were moved out after a second look
        pairs = dl(a)
        title = grab(r"<a [^>]*>(.*?)</a>", a) or grab(r'<p class="head">(.*?)</p>', a)
        why = next((b for k, b in pairs if "Buvo" in k), "")
        add("ne", "ref", "ist", 5, title, grab(r'class="plc">(.*?)</span>', a), "", line(why), re.sub(r'^<article[^>]*>|</article>$', "", a))
        continue
    code = grab(r'<span class="chip">([A-Z][A-Za-z0-9]*) · ', a)
    ty = W[num] if code == "W" else CODE[code]
    head = grab(r'<p class="head">(.*?)</p>', a)
    wr = re.findall(r'<p class="wrong"><b>(.*?)</b>(.*?)</p>', a, re.S) or dl(a)  # No. 347 is written as a plain list
    why = next(b for k, b in wr if k.startswith("Kas"))
    body = re.sub(r'^<article[^>]*>|</article>$', "", a)
    body = body.replace(f'<p class="head">{head}</p>', "", 1)
    body = re.sub(r'<p class="wrong"><b>Kas (?:galimai )?negerai\.</b>.*?</p>', "", body, count=1, flags=re.S)
    body = re.sub(r'<p class="chips">.*?</p>', "", body, flags=re.S)
    body += go(head, f'<a class="nr" href="#nr-{num}">Nr. {num}</a>')
    add("ok" if "patikrinta tekste" in a else "tik", ty, "ist", lvl, grab(r"<a [^>]*>(.*?)</a>", head), grab(r'class="plc">(.*?)</span>', head), "", line(why, 1200), body, num=num)

# ---- everything else
REN = {"Tekste parašyta": "Tekste parašyta", "Lyginama su": "Lyginama su", "Patikrinus": "Ką parodė patikra", "Pirmas skaitytojas": "Kas negerai", "Antras skaitytojas": "Antra patikra",
       "Galimas poveikis": "Kuo tai svarbu", "Šaltinis": "Šaltinis", "Įrankis sako": "Kas rasta", "Pastaba": "Antra patikra", "AI skaitytojas": "Antra patikra", "Akte parašyta": "Akte parašyta"}
for r in ROWS:
    g, h = r["g"], r["h"]
    keep = 'data-u="1"' in h
    t = grab(r'data-t="(\d+)"', h) or None
    if g.startswith("unplaced"):
        title, tail = grab(r"<a [^>]*>(.*?)</a>", h), grab(r"</a>(.*)</p>", h)
        mm = re.match(r"\s*\((.*?, \d{4}-\d\d-\d\d)\):\s*(.*)$", tail, re.S)
        assert mm, tail
        who, where = mm.groups()
        why = f"Nuoroda: {line(where).rstrip('. ')}. Programa negalėjo nustatyti, kas toje vietoje buvo priimant aktą."
        add("ziu" if keep else "ne", "ref", "kit", 5, title, "", who, why, go(h))
        continue
    pairs = dl(h)
    d = dict(pairs)
    if g[0] == "g":  # a lower act that points at a law
        s = grab(r"<summary>(.*?)</summary>", h)
        head = grab(r'<p class="head">(.*?)</p>', h)
        st = "ne" if not keep else "tik" if "AI skaitytojas: klaida" in h else "ziu"
        who = plain(re.sub(r'<span class="ar">.*', "", re.sub(r'<span class="d">.*?</span>', "", s, flags=re.S), flags=re.S))
        new = []
        for k, v in pairs:
            if k == "Kas negerai":
                continue
            v = v.replace("Jo žodžiai (angl.):", "Paaiškinimas (angl.):")
            new.append((REN.get(k, k), v))
        day = grab(r'class="d">(.*?)</span>', s)
        add(st, "ref", "kit", int(g[1]), grab(r"<a [^>]*>(.*?)</a>", head), "", f"{who}, {day}", line(d["Kas negerai"], 600), rows_html(new) + go(head), t)
        continue
    title, place = grab(r"<summary><b>(.*?)</b>", h), grab(r'class="tg">(.*?)</span>', h)
    if g.startswith("law-"):
        grp, kind = re.match(r"law-(p\d|[a-z]+)-(\w+)", g).groups()
        if kind == "all":
            kind = "contradiction" if "Lyginama su" in d else "other"
        if grp == "ne":
            st = "ne"
        elif grp in ("klaida", "ranka"):
            st = "tik"
        elif grp == "abejotina":
            st = "ziu"
        else:
            st = "tik" if "antras AI skaitytojas: taip" in h else "ziu"
        q, ag = d.get("Tekste parašyta", ""), d.get("Lyginama su", "")
        why = line(d["Patikrinus"], 600) if "Patikrinus" in d else "„" + line(q, 230).strip("„“") + "“" + (" ir „" + line(ag, 180).strip("„“") + "“" if ag and KIND[kind] in ("contra", "term", "ref", "num", "body") else "")
        new = []
        for k, v in pairs:
            if k == "Patikrinus":
                continue
            v = v.replace('<span class="edl">žodžiai angliški, kaip parašė AI</span>', EN)
            new.append(("Pirma patikra" if st == "ne" and k == "Pirmas skaitytojas" else REN[k], v))
        assert (st == "ne") == (not keep), g
        add(st, KIND[kind], "ist", int(grp[1]) if grp[0] == "p" and grp[1:].isdigit() else 5, title, place, "", why, rows_html(new), t)
        continue
    code = g.rsplit("-", 1)[1]
    said = d.get("Įrankis sako", "")
    why = line(said, 400) if said and not re.match(r"nurodoma:|pasikartojantis žodis|cituojamo akto data|Teisinis pagrindas", plain(said)) and code not in ("S3a", "E2") else LABEL[code]
    if code == "S5":
        why = re.sub(r"^Minima institucija („.*“), kuri paskutinį teisės aktą registre priėmė (\d{4})-.*$", r"Minima institucija \1. Paskutinį teisės aktą ji priėmė \2 m., todėl jos gali nebebūti.", why)
    if code in ("T1", "T1i"):
        why = line("Terminas" + said[8:] if said.startswith("terminas") else said) + "."
    new = []
    for k, v in pairs:
        if k == "Kodėl čia":
            if not keep:
                new.append(("Kodėl ne klaida", v))
            continue
        if k == "Pastaba":
            v = re.sub(r"DI skaitytojas \(Haiku\), perskaitęs visą straipsnį: ", "", v)
        if v.strip():
            new.append((REN[k], v))
    add("ziu" if keep else "ne", CODE[code], "ist", 5, title, place, "", why, rows_html(new), t)

N = collections.Counter(x["st"] for x in out)
print(dict(N), "kept:", N["ok"] + N["tik"] + N["ziu"])
T = collections.Counter(x["ty"] for x in out if x["st"] != "ne")
TS = collections.Counter((x["ty"], x["st"]) for x in out if x["st"] != "ne")
for k, n in TYPES:
    print(f"{T[k]:6} {n}  ok {TS[k, 'ok']} tik {TS[k, 'tik']} ziu {TS[k, 'ziu']}")

assert (N["ok"], N["tik"], N["ziu"]) == (613, 6543, 6332), N

left = collections.Counter(m for x in out for m in re.findall(r"[^<>.;]{0,40}skaitytoj[^<>.;]{0,25}", x["why"] + x["body"]))
print("still says skaitytojas:", sum(left.values()), left.most_common(8))

# ---- order: checked first, then by how much it matters, then as the generator had it
rank = {"ok": 0, "tik": 1, "ziu": 2, "ne": 3}
out.sort(key=lambda x: (rank[x["st"]], x["lvl"]))
if os.path.isdir("docs/radiniai"):
    shutil.rmtree("docs/radiniai")
os.makedirs("docs/radiniai")
st_i, ty_i = {k: i for i, k in enumerate(("ok", "tik", "ziu", "ne"))}, {k: i for i, (k, _) in enumerate(TYPES)}
index, starts, part, size = [], [0], [], 0


def flush():
    json.dump(part, open(f"docs/radiniai/{len(starts) - 1}.json", "w", encoding="utf-8", newline="\n"), ensure_ascii=False, separators=(",", ":"))


for i, x in enumerate(out):
    if part and (size + len(x["body"]) > 160000 or len(part) == 150):
        flush()
        starts.append(i)
        part, size = [], 0
    part.append(x["body"])
    size += len(x["body"])
    index.append([st_i[x["st"]], ty_i[x["ty"]], x["src"] == "kit" and 1 or 0, x["title"], x["place"], x["sub"], x["why"], x["num"]])
flush()
json.dump({"parts": starts, "rows": index}, open("docs/radiniai/sarasas.json", "w", encoding="utf-8", newline="\n"), ensure_ascii=False, separators=(",", ":"))
print("parts", len(starts), "index bytes", os.path.getsize("docs/radiniai/sarasas.json"))

num = lambda n: f"{n:,}".replace(",", "&nbsp;")
cards = "".join(f"""
      <button type="button" class="st" data-st="{i}" aria-pressed="false">
        <span class="big">{num(N[k])}</span>
        <span class="nm"><i style="background:{c}"></i>{n}</span>
        <span class="df">{d}</span>
      </button>""" for i, (k, n, c, d) in enumerate(STATUS))
pills = "".join(f'<button type="button" data-ty="{i}" aria-pressed="false">{n} <span></span></button>' for i, (k, n) in enumerate(TYPES))
old_css = FULL[FULL.index("<style"):FULL.index("</style>")]
entry_css = old_css[old_css.index(".rows { display: grid;"):old_css.index(".cand .d {")] + old_css[old_css.index(".item details:not(.item) > summary {"):old_css.index("/* tags under an entry")] \
    + old_css[old_css.index("/* ---------- The texts:"):old_css.index("/* ---------- Tables and plain lists")]
entry_css = entry_css.replace(".item details:not(.item)", ".e .in details")
tpl = open("ops/findings_page.html", encoding="utf-8").read()
page = tpl
for a, b in (("%FONTS%", SITE.FONTS), ("%SITE_CSS%", SITE.CSS), ("%ENTRY_CSS%", entry_css), ("%PEN%", SITE.PEN), ("%TOPNAV%", SITE.TOPNAV), ("%FOOTER%", SITE.FOOTER), ("%CARDS%", cards),
             ("%PILLS%", pills), ("%NE_RAW%", str(N["ne"])), ("%NE%", num(N["ne"])), ("%TYKEYS%", json.dumps([k for k, _ in TYPES])), ("%TYNAMES%", json.dumps([n for _, n in TYPES], ensure_ascii=False)),
             ("%STS%", json.dumps([[n, c] for _, n, c, _ in STATUS] + [["Atmesta", "#b4b9bf"]], ensure_ascii=False))):
    assert a in page, a
    page = page.replace(a, b)
assert not re.search(r"%[A-Z_]+%", page)
open("docs/radiniai.html", "w", encoding="utf-8", newline="\n").write(page)
print("page bytes", len(page.encode()))

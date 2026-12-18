"""One page for reading every finding by hand, most serious first.

Reads the evidence cards, the verifiers' final labels and the findings, orders the cards
(confirmed, then unclear, then rejected; inside each group by how much the defect changes
what the law says) and writes <out_dir>/review.html. The page needs no network. The reader's
own marks stay in the browser and can be saved as a verdict file in the format verify.py reads.

The order is a proposal of the authors, not a measured quantity: see LEVELS.

usage: python -I run.py review <out_dir> <findings.jsonl> ...
"""
import collections
import glob
import html
import json
import os
import re
import sys

# from the defect that changes the meaning of a norm without anyone noticing, down to the harmless
LEVELS = [
    ("Suvestinė redakcija pasikeitė be keičiančio akto",
     "Oficialus galiojantis tekstas skirtųsi nuo to, ką priėmė Seimas. Jei pasitvirtintų, tai būtų rimčiausias atvejis."),
    ("Nuoroda veda į kitą turinį",
     "Nuoroda formaliai veikia, bet po pakeitimų tuo numeriu yra kita nuostata. Skaitytojas klaidos nemato, o norma reiškia nebe tai, kas buvo priimta."),
    ("Nuoroda į nuostatą, kurios nėra arba kuri neteko galios",
     "Įstatymas siunčia į vietą, kurioje nieko nėra. Klaida matoma, bet normos turinys lieka neapibrėžtas."),
    ("Du vienetai tuo pačiu numeriu",
     "Tame pačiame straipsnyje dvi skirtingos dalys tuo pačiu numeriu: cituojant neaišku, kuri turima omenyje."),
    ("Sąvoka apibrėžiama per įstatymą, kuriame jos nėra",
     "Sąvokos turinys liktų neapibrėžtas."),
    ("Įstatymas mini nebegaliojantį įstatymą",
     "Nurodytas įstatymas panaikintas. Jį pakeitusį aktą dažniausiai galima rasti, todėl pasekmė mažesnė."),
    ("Nutarimo teisinio pagrindo nebuvo jau priėmimo dieną",
     "Poįstatyminis aktas remiasi nuostata, kurios jo priėmimo dienos redakcijoje nerasta."),
    ("Nutarimo teisinis pagrindas – nebegaliojantis įstatymas arba galios netekusi nuostata",
     "Pagrindas buvo, bet vėliau panaikintas, o nutarimas tebegalioja su senąja preambule."),
    ("Nutarimo teisinio pagrindo nuostatos dabartinėje redakcijoje nebėra",
     "Priėmimo dieną pagrindas egzistavo; vėliau įstatymas pernumeruotas ar pakeistas, o preambulė – ne. Ar tai klaida, yra teisės klausimas."),
    ("Minima institucija, kuri nebeleidžia teisės aktų",
     "Gali būti pasenęs institucijos pavadinimas, bet dažnai tai tiesiog pareigybė ar asmenų kategorija."),
    ("Nuoroda į save arba abipusis nukreipimas",
     "Formali ypatybė; dažniausiai nekenksminga."),
]
CLASSES = {
    "A1": "nuoroda į galios netekusį vienetą (tas pats įstatymas)", "A2": "nuoroda į neesantį vienetą (tas pats įstatymas)",
    "C1": "nuoroda į galios netekusį vienetą (kitas įstatymas)", "C2": "nuoroda į neesantį vienetą (kitas įstatymas)",
    "B": "nuoroda į nebegaliojantį įstatymą", "B2": "paminėtas nebegaliojantis įstatymas", "D": "nuoroda į ankstesnį to paties pavadinimo įstatymą",
    "G1": "pasikartojantis numeris", "G2": "numeracijos spraga", "E1": "formos trūkumas", "E2": "formos trūkumas",
    "S1": "pasenęs nutarimo teisinis pagrindas", "S2": "nuoroda veda nebe į tą tekstą", "S3a": "suvestinė redakcija pasikeitė be keičiančio akto",
    "S4a": "sąvokos nėra nurodytame įstatyme", "S4b": "sąvokos nėra nurodytoje nuostatoje", "S5": "nebeveikianti institucija",
    "S6a": "vienetas nurodo pats save", "S6b": "abipusis nukreipimas",
}
STATUS = {"yes": "patvirtinta", "unclear": "neaišku", "no": "atmesta"}
GROUPS = [("yes", "Tikrintojų patvirtinti", "Abu DI tikrintojai (arba dauguma iš trijų) sutiko, kad tai taisytinas trūkumas."),
          ("unclear", "Neaiškūs", "Iš kortelės teksto tikrintojai negalėjo nuspręsti. Čia rankinė peržiūra reikalingiausia."),
          ("no", "Tikrintojų atmesti", "Tikrintojai laikė, kad tai ne trūkumas arba kad įrankis suklydo. Verta peržiūrėti, ar atmesta pagrįstai.")]
WHO = {"sonnet": "Sonnet", "haiku": "Haiku", "judge": "Trečias (ginčui)"}
WORD = {"yes": "taip", "no": "ne", "unclear": "neaišku"}


def level(cls, f):
    if cls == "S3a":
        return 0
    if cls == "S2":
        return 1
    if cls in ("A1", "A2", "C1", "C2"):
        return 2
    if cls in ("G1", "G2", "E1", "E2"):
        return 3
    if cls in ("S4a", "S4b"):
        return 4
    if cls in ("B", "B2", "D"):
        return 5
    if cls == "S1":
        if f.get("then") == "absent_then":
            return 6
        return 7 if f.get("status") in ("law_not_in_force", "repealed") else 8
    return 9 if cls == "S5" else 10


def read_cards(out_dir):
    out, seen = [], collections.Counter()
    for p in sorted(glob.glob(f"{out_dir}/cards/*.md")):
        if os.path.basename(p).startswith("adjudication"):
            continue
        for chunk in open(p, encoding="utf-8").read().split("\n### ")[1:]:
            lines = chunk.strip().split("\n")
            m = re.match(r"(\w+) · (\w+)", lines[0])
            if os.path.basename(p).startswith("recheck") and seen[m.group(1)]:  # a corrected card replaces the earlier one
                next(c for c in out if c["id"] == m.group(1))["lines"] = lines[1:]
                continue
            seen[m.group(1)] += 1
            out.append({"id": m.group(1), "n": seen[m.group(1)], "class": m.group(2), "lines": lines[1:]})
    return out


def parse(lines):
    c = {"act": "", "place": "", "claim": "", "ref": "", "extra": "", "url": "", "blocks": [], "notes": []}
    label, i = "", 0
    while i < len(lines):
        s = lines[i]
        i += 1
        if s.startswith("«"):
            q = [s[1:]]
            while not q[-1].rstrip().endswith("»") and i < len(lines):
                q.append(lines[i])
                i += 1
            if q[-1].rstrip().endswith("»"):
                q[-1] = q[-1].rstrip()[:-1]
            c["blocks"].append((label, q))
            label = ""
        elif s.startswith("Aktas: "):
            a, sep, b = s[7:].rpartition(" — ")
            c["act"], c["place"] = (a, b) if sep else (b, "")
        elif s.startswith("Teiginys:"):
            c["claim"] = s[9:].strip()
        elif s.startswith("Nuoroda: "):
            c["ref"] = s[9:].strip().strip("„“”\"")
        elif s.startswith("Papildomai: "):
            c["extra"] = s[12:].strip()
        elif s.startswith("Šaltinis: "):
            c["url"] = s[10:].strip()
        elif s.rstrip().endswith(":"):
            label = s.rstrip()[:-1]
        elif s.strip():
            c["notes"].append(s.strip())
    return c


def esc(s):
    return re.sub(r"(\d)\^(\d+)", r"\1<sup>\2</sup>", html.escape(str(s), quote=True))


def natural(s):
    return [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", s)]


def block_html(label, q, ref):
    rows = []
    for ln in q:
        t = esc(ln)
        if ref and label.startswith("Sakinys") and esc(ref) in t:
            t = t.replace(esc(ref), "<mark>" + esc(ref) + "</mark>")
        rows.append(f'<span class="{"absent" if "NĖRA" in ln else "ln"}">{t}</span>')
    lab = f'<div class="lab">{esc(label)}</div>' if label else ""
    return f'<div class="blk">{lab}<blockquote>{"<br>".join(rows)}</blockquote></div>'


def card_html(no, c):
    p, v, f = c["p"], c["v"], c["f"]
    key = c["id"] if c["n"] == 1 else f'{c["id"]}~{c["n"]}'
    st = v["defect"]
    badges = [f'<span class="num">{no}</span>',
              f'<span class="badge cls" title="{html.escape(CLASSES.get(c["class"], ""))}">{c["class"]}</span>',
              f'<span class="badge st-{st}">{STATUS[st]}</span>']
    if c["tuning"]:
        badges.append('<span class="badge soft" title="Radinys iš tos įstatymų pusės, kuria derintas įrankis">derinimo pusė</span>')
    if v.get("reissued"):
        badges.append('<span class="badge soft" title="Pirmoje kortelėje buvo įrankio klaida; kortelė pataisyta ir patikrinta iš naujo">tikrinta iš naujo</span>')
    if v.get("adjudicated"):
        badges.append('<span class="badge soft" title="Pirmi du tikrintojai nesutarė; sprendė trečias">spręsta trečio</span>')
    claim = p["claim"]
    if not claim and c["class"] == "G1":
        claim = f'{(f.get("host") or {}).get("art", "")} straipsnyje kartojasi numeris {", ".join(f.get("duplicates") or [])}'
    votes = []
    for who, a in v["votes"].items():
        if a:
            votes.append(f'<tr><th>{esc(WHO.get(who, who))}</th><td>faktas: <b>{WORD[a["fact"]]}</b></td>'
                         f'<td>trūkumas: <b>{WORD[a["defect"]]}</b></td><td>{esc(a["why"])}</td></tr>')
    links = []
    if p["url"]:
        links.append(f'<a href="{html.escape(p["url"])}" target="_blank" rel="noopener">Atidaryti aktą e-tar.lt</a>')
    tdoc = f.get("target_doc") or (f.get("evidence") or {}).get("target_doc")
    if tdoc and tdoc != f.get("doc"):
        links.append(f'<a href="https://www.e-tar.lt/portal/lt/legalAct/{html.escape(tdoc)}/asr" target="_blank" rel="noopener">Nurodytas aktas</a>')
    links.append(f'<span class="id">{key}</span>')
    q = ('<div class="q"><span>{t}</span><button type="button" data-f="{f}" data-v="yes">taip</button>'
         '<button type="button" data-f="{f}" data-v="no">ne</button><button type="button" data-f="{f}" data-v="unclear">neaišku</button></div>')
    return "".join([
        f'<article class="card s-{st}" id="c-{key}" data-key="{key}" data-id="{c["id"]}" data-n="{c["n"]}" data-class="{c["class"]}" data-status="{st}">',
        f'<div class="chead">{"".join(badges)}</div>',
        f'<h4>{esc(p["act"])}{" — " + esc(p["place"]) if p["place"] else ""}</h4>',
        f'<p class="claim">{esc(claim)}</p>' if claim else "",
        '<div class="body">', "".join(block_html(lab, q_, p["ref"]) for lab, q_ in p["blocks"]),
        "".join(f'<p class="note">{esc(n)}</p>' for n in p["notes"]),
        f'<p class="note"><b>Papildomai:</b> {esc(p["extra"])}</p>' if p["extra"] else "",
        f'<table class="votes">{"".join(votes)}</table>', '</div>',
        '<div class="mine"><div class="mt">Mano vertinimas</div>',
        q.format(t="Įrankio teiginys apie tekstą teisingas?", f="fact"), q.format(t="Taisytinas trūkumas?", f="defect"),
        '<input class="why" type="text" placeholder="Pastaba (nebūtina)" aria-label="Pastaba"></div>',
        f'<div class="links">{" · ".join(links)}</div>', '</article>'])


CSS = """
:root{--bg:#f5f4f0;--card:#fff;--ink:#1d1c1a;--mute:#6a6964;--line:#dfddd6;--yes:#b3261e;--unc:#9a5b00;--no:#73777c;--acc:#1f4e79;--mark:#ffe27a;--q:#faf9f5;--on:#1d1c1a;--onink:#fff}
@media(prefers-color-scheme:dark){:root{--bg:#151514;--card:#1f1f1d;--ink:#ecebe6;--mute:#a3a29c;--line:#383733;--yes:#ff8f85;--unc:#f0b35a;--no:#9aa0a6;--acc:#8ab4f8;--mark:#6a5500;--q:#191918;--on:#ecebe6;--onink:#151514}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.5 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
.wrap{max-width:940px;margin:0 auto;padding:0 18px 80px}
h1{font-size:26px;line-height:1.2;margin:28px 0 8px}.lead{color:var(--mute);max-width:72ch;margin:0 0 16px}
.tiles{display:flex;flex-wrap:wrap;gap:10px;margin:0 0 14px}.tile{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:8px 14px;min-width:120px}
.tile b{display:block;font-size:22px;line-height:1.2}.tile span{color:var(--mute);font-size:13px}.tile.yes b{color:var(--yes)}.tile.unclear b{color:var(--unc)}.tile.no b{color:var(--no)}
details.legend{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:10px 14px;margin:0 0 14px}
details.legend summary{cursor:pointer;font-weight:600}.legend ol{margin:10px 0 4px;padding-left:22px}.legend li{margin:0 0 8px}.legend small{color:var(--mute);display:block}
.legend .cnt{color:var(--mute);font-weight:400}
.bar{position:sticky;top:0;z-index:5;background:var(--bg);border-bottom:1px solid var(--line);padding:10px 0;display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.seg{display:inline-flex;border:1px solid var(--line);border-radius:8px;overflow:hidden;background:var(--card)}
.seg button{border:0;background:none;color:var(--ink);padding:6px 11px;font:inherit;cursor:pointer}.seg button+button{border-left:1px solid var(--line)}
.seg button.on{background:var(--on);color:var(--onink)}
select{max-width:200px}select,input[type=search],.btn{font:inherit;color:var(--ink);background:var(--card);border:1px solid var(--line);border-radius:8px;padding:6px 10px}
input[type=search]{flex:1;min-width:150px}.btn{cursor:pointer}.btn.pri{background:var(--acc);border-color:var(--acc);color:#fff}
@media(prefers-color-scheme:dark){.btn.pri{color:#10151c}}
.meta{width:100%;color:var(--mute);font-size:13px;display:flex;flex-wrap:wrap;gap:6px 16px;align-items:center}
section.grp>h2{font-size:20px;margin:30px 0 2px}section.grp>p{color:var(--mute);margin:0 0 4px}
section.lvl>h3{font-size:16px;margin:22px 0 2px}section.lvl>p{color:var(--mute);font-size:13.5px;margin:0 0 10px;max-width:80ch}
.card{background:var(--card);border:1px solid var(--line);border-left:4px solid var(--no);border-radius:10px;padding:14px 16px;margin:0 0 14px}
.card.s-yes{border-left-color:var(--yes)}.card.s-unclear{border-left-color:var(--unc)}.card.done{box-shadow:inset 0 0 0 1px var(--acc)}
.chead{display:flex;flex-wrap:wrap;gap:6px;align-items:center}.num{font-weight:700;margin-right:4px;font-variant-numeric:tabular-nums}
.badge{font-size:12px;border-radius:999px;padding:1px 9px;border:1px solid var(--line);white-space:nowrap}.badge.cls{font-weight:600}
.badge.st-yes{color:var(--yes);border-color:var(--yes)}.badge.st-unclear{color:var(--unc);border-color:var(--unc)}.badge.st-no{color:var(--no)}.badge.soft{color:var(--mute)}
.card h4{font-size:15.5px;margin:8px 0 4px;line-height:1.35;overflow-wrap:anywhere}.claim{margin:0 0 10px;font-weight:600}
.lab{font-size:12.5px;color:var(--mute);margin:10px 0 3px}
blockquote{margin:0;background:var(--q);border:1px solid var(--line);border-radius:8px;padding:9px 12px;font:15px/1.55 Georgia,"Times New Roman",serif;overflow-wrap:anywhere}
mark{background:var(--mark);color:inherit;padding:0 2px;border-radius:3px}.absent{color:var(--yes);font-weight:700;font-family:system-ui,sans-serif;font-size:14px}
.note{font-size:13.5px;color:var(--mute);margin:8px 0 0}
table.votes{width:100%;border-collapse:collapse;margin:12px 0 0;font-size:13.5px}.votes th,.votes td{text-align:left;vertical-align:top;padding:5px 10px 5px 0;border-top:1px solid var(--line)}
.votes th{white-space:nowrap;font-weight:600}.votes td:nth-child(2),.votes td:nth-child(3){white-space:nowrap}
.mine{margin:12px 0 0;padding:10px 12px;border:1px dashed var(--line);border-radius:8px;display:flex;flex-wrap:wrap;gap:8px 18px;align-items:center}
.mt{width:100%;font-size:12.5px;color:var(--mute)}.q{display:flex;align-items:center;gap:6px;flex-wrap:wrap}.q span{font-size:13.5px}
.q button{font:inherit;font-size:13.5px;border:1px solid var(--line);background:var(--card);color:var(--ink);border-radius:999px;padding:2px 12px;cursor:pointer}
.q button.on{background:var(--on);color:var(--onink);border-color:var(--on)}
.why{flex:1;min-width:220px;font:inherit;font-size:13.5px;color:var(--ink);background:var(--card);border:1px solid var(--line);border-radius:8px;padding:5px 10px}
.links{margin:10px 0 0;font-size:13px;color:var(--mute)}.links a{color:var(--acc)}.id{font-family:ui-monospace,Consolas,monospace;font-size:12px}
body.compact .card .body{display:none}.empty{color:var(--mute);padding:30px 0}[hidden]{display:none!important}
button:focus-visible,a:focus-visible,select:focus-visible,input:focus-visible,summary:focus-visible{outline:2px solid var(--acc);outline-offset:2px}
@media(max-width:600px){.votes td:nth-child(2),.votes td:nth-child(3){white-space:normal}h1{font-size:22px}}
"""

JS = r"""
(function(){
var KEY='ltlaw-review-'+document.body.dataset.run, S={};
try{S=JSON.parse(localStorage.getItem(KEY)||'{}')||{}}catch(e){S={}}
function save(){try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}}
var cards=[].slice.call(document.querySelectorAll('.card')), F={status:'all',cls:'',mine:'',q:''};
function marked(k){var m=S[k];return !!(m&&(m.fact||m.defect))}
function paint(c){var m=S[c.dataset.key]||{};
  [].forEach.call(c.querySelectorAll('.q button'),function(b){b.classList.toggle('on',m[b.dataset.f]===b.dataset.v);b.setAttribute('aria-pressed',m[b.dataset.f]===b.dataset.v)});
  var w=c.querySelector('.why');if(document.activeElement!==w)w.value=m.why||'';
  c.classList.toggle('done',marked(c.dataset.key))}
function apply(){var shown=0,done=0,q=F.q.toLowerCase();
  cards.forEach(function(c){var k=c.dataset.key,m=S[k]||{},ok=true;
    if(F.status!=='all'&&c.dataset.status!==F.status)ok=false;
    if(F.cls&&c.dataset.class!==F.cls)ok=false;
    if(F.mine==='todo'&&marked(k))ok=false;
    if(F.mine==='done'&&!marked(k))ok=false;
    if(F.mine==='diff'&&!(m.defect&&m.defect!==c.dataset.status))ok=false;
    if(q&&c.textContent.toLowerCase().indexOf(q)<0)ok=false;
    c.hidden=!ok;if(ok)shown++;if(marked(k))done++});
  [].forEach.call(document.querySelectorAll('section.lvl,section.grp'),function(s){s.hidden=!s.querySelector('.card:not([hidden])')});
  document.getElementById('shown').textContent=shown;document.getElementById('done').textContent=done;
  document.getElementById('tdone').textContent=done;document.getElementById('empty').hidden=shown>0}
document.getElementById('list').addEventListener('click',function(e){var b=e.target.closest('.q button');if(!b)return;
  var c=b.closest('.card'),k=c.dataset.key,m=S[k]||(S[k]={});
  if(m[b.dataset.f]===b.dataset.v)delete m[b.dataset.f];else m[b.dataset.f]=b.dataset.v;
  if(!m.fact&&!m.defect&&!m.why)delete S[k];save();paint(c);apply()});
document.getElementById('list').addEventListener('input',function(e){if(!e.target.classList.contains('why'))return;
  var c=e.target.closest('.card'),k=c.dataset.key,m=S[k]||(S[k]={});m.why=e.target.value;
  if(!m.fact&&!m.defect&&!m.why)delete S[k];save()});
[].forEach.call(document.querySelectorAll('#fstatus button'),function(b){b.addEventListener('click',function(){
  F.status=b.dataset.v;[].forEach.call(document.querySelectorAll('#fstatus button'),function(x){x.classList.toggle('on',x===b)});apply()})});
document.getElementById('fcls').addEventListener('change',function(e){F.cls=e.target.value;apply()});
document.getElementById('fmine').addEventListener('change',function(e){F.mine=e.target.value;apply()});
document.getElementById('fq').addEventListener('input',function(e){F.q=e.target.value;apply()});
document.getElementById('compact').addEventListener('click',function(e){var on=document.body.classList.toggle('compact');e.target.textContent=on?'Rodyti tekstus':'Slėpti tekstus'});
function rows(){return cards.filter(function(c){return marked(c.dataset.key)}).map(function(c){var m=S[c.dataset.key];
  return {id:c.dataset.id,n:+c.dataset.n,'class':c.dataset.class,fact:m.fact||'unclear',defect:m.defect||'unclear',why:m.why||''}})}
document.getElementById('export').addEventListener('click',function(){var t=JSON.stringify(rows(),null,1),box=document.getElementById('out');
  box.value=t;document.getElementById('outwrap').hidden=false;
  try{var a=document.createElement('a');a.href=URL.createObjectURL(new Blob([t],{type:'application/json'}));a.download='manual-verdicts.json';document.body.appendChild(a);a.click();a.remove()}catch(e){}});
document.getElementById('import').addEventListener('change',function(e){var f=e.target.files[0];if(!f)return;var r=new FileReader();
  r.onload=function(){try{JSON.parse(r.result).forEach(function(x){var k=x.n>1?x.id+'~'+x.n:x.id;S[k]={fact:x.fact,defect:x.defect,why:x.why||''}});save();cards.forEach(paint);apply()}catch(err){alert('Failo nepavyko perskaityti')}};
  r.readAsText(f)});
cards.forEach(paint);apply();
})();
"""


def main(out_dir, *paths):
    ver = {r["id"]: r for r in json.load(open(f"{out_dir}/verification.json", encoding="utf-8"))["findings"]}
    found, tuning = {}, set()
    for p in paths:
        for line in open(p, encoding="utf-8"):
            f = json.loads(line)
            found.setdefault(f["id"], f)
            if f.get("half") == "tuning":
                tuning.add(f["id"])
    cards = read_cards(out_dir)
    for c in cards:
        c["p"], c["v"], c["f"] = parse(c["lines"]), ver[c["id"]], found.get(c["id"], {})
        c["tuning"], c["level"] = c["id"] in tuning, level(c["class"], found.get(c["id"], {}))
    order = {g[0]: i for i, g in enumerate(GROUPS)}
    cards.sort(key=lambda c: (order[c["v"]["defect"]], c["level"], bool(c["v"].get("adjudicated")), c["p"]["act"], natural(c["p"]["place"]), c["n"]))
    n = collections.Counter(c["v"]["defect"] for c in cards)
    per_level = collections.Counter((c["level"], c["v"]["defect"]) for c in cards)
    run = os.path.basename(os.path.normpath(out_dir))

    body, no = [], 0
    for g, title, why in GROUPS:
        mine = [c for c in cards if c["v"]["defect"] == g]
        if not mine:
            continue
        body.append(f'<section class="grp"><h2>{title} · {len(mine)}</h2><p>{why}</p>')
        for lv in sorted({c["level"] for c in mine}):
            part = [c for c in mine if c["level"] == lv]
            body.append(f'<section class="lvl"><h3>{esc(LEVELS[lv][0])} · {len(part)}</h3><p>{esc(LEVELS[lv][1])}</p>')
            for c in part:
                no += 1
                body.append(card_html(no, c))
            body.append('</section>')
        body.append('</section>')
    legend = "".join(
        f'<li><b>{esc(t)}</b> <span class="cnt">– patvirtinta {per_level[(i, "yes")]}, neaišku {per_level[(i, "unclear")]}, atmesta {per_level[(i, "no")]}</span><small>{esc(w)}</small></li>'
        for i, (t, w) in enumerate(LEVELS))
    classes = "".join(f'<option value="{k}">{k} – {esc(CLASSES.get(k, ""))}</option>' for k in sorted({c["class"] for c in cards}, key=natural))
    page = f"""<!doctype html>
<html lang="lt"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Radinių peržiūra – {esc(run)}</title><style>{CSS}</style></head>
<body data-run="{html.escape(run)}"><div class="wrap">
<h1>Radinių peržiūra · {esc(run)}</h1>
<p class="lead">Visi bandomojo paleidimo radiniai vienoje vietoje, nuo rimčiausio iki mažiausiai reikšmingo. Prie kiekvieno – oficialaus teksto ištraukos, nuoroda į e-tar.lt ir DI tikrintojų atsakymai. Žymos „patvirtinta“ ir „atmesta“ yra kalbos modelių, ne teisininko; rankinis vertinimas žymimas kiekvienos kortelės apačioje.</p>
<div class="tiles"><div class="tile"><b>{len(cards)}</b><span>kortelės ({len(ver)} skirtingi radiniai)</span></div>
<div class="tile yes"><b>{n["yes"]}</b><span>patvirtinta</span></div><div class="tile unclear"><b>{n["unclear"]}</b><span>neaišku</span></div>
<div class="tile no"><b>{n["no"]}</b><span>atmesta</span></div><div class="tile"><b id="tdone">0</b><span>pažymėta ranka</span></div></div>
<details class="legend"><summary>Kaip surikiuota</summary>
<p>Pirmiausia pagal tikrintojų išvadą: patvirtinti, tada neaiškūs, tada atmesti. Kiekvienoje grupėje – pagal tai, kiek trūkumas keičia tai, ką sako teisės aktas (sąrašas žemiau, nuo rimčiausio). To paties lygio radiniuose pirmi tie, dėl kurių abu tikrintojai sutarė iš karto. Ši tvarka yra autorių siūlymas, ne išmatuotas dydis.</p>
<ol>{legend}</ol></details>
<div class="bar">
<div class="seg" id="fstatus" role="group" aria-label="Tikrintojų išvada"><button type="button" class="on" data-v="all">Visi</button><button type="button" data-v="yes">Patvirtinti</button><button type="button" data-v="unclear">Neaiškūs</button><button type="button" data-v="no">Atmesti</button></div>
<select id="fcls" aria-label="Klasė"><option value="">Visos klasės</option>{classes}</select>
<select id="fmine" aria-label="Mano žymos"><option value="">Visos kortelės</option><option value="todo">Dar nepažymėtos</option><option value="done">Mano pažymėtos</option><option value="diff">Mano išvada kitokia nei tikrintojų</option></select>
<input type="search" id="fq" placeholder="Ieškoti tekste (aktas, straipsnis, žodis)" aria-label="Paieška">
<div class="meta"><span>Rodoma <b id="shown">0</b> iš {len(cards)}</span><span>Pažymėta ranka: <b id="done">0</b></span>
<button type="button" class="btn" id="compact">Slėpti tekstus</button><button type="button" class="btn pri" id="export">Išsaugoti mano žymas</button>
<label class="btn">Įkelti žymas<input type="file" id="import" accept="application/json,.json" hidden></label></div>
</div>
<div id="outwrap" hidden><p class="note">Žymos atsisiųstos kaip <b>manual-verdicts.json</b>. Jei failas neatsisiuntė, tekstą galima nukopijuoti iš čia. Failą dėti į <code>{esc(out_dir)}/verdicts/&lt;vardas&gt;/</code> – tokį formatą skaito tikrinimo žingsnis.</p>
<textarea id="out" rows="6" style="width:100%;font:12px ui-monospace,Consolas,monospace" readonly></textarea></div>
<main id="list">{"".join(body)}<p class="empty" id="empty" hidden>Pagal šiuos filtrus kortelių nėra.</p></main>
</div><script>{JS}</script></body></html>"""
    with open(f"{out_dir}/review.html", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(page)
    print(json.dumps({"cards": len(cards), "findings": len(ver), "by_label": dict(n), "written": f"{out_dir}/review.html", "bytes": len(page.encode("utf-8"))}, ensure_ascii=False))


if __name__ == "__main__":
    main(*sys.argv[1:])

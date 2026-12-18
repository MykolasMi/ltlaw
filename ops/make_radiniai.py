# -*- coding: utf-8 -*-
"""Builds out/site/radiniai-full.html (ops/build_findings.py then makes the public docs/radiniai.html from it): every finding with some support, ordered by effect (not by confidence),
then by kind of act, branch and sub-branch of law, newest first (the structure a lawyer asked for).
Candidates of the sub-statutory run come from <run>/page_items.json (ops/radiniai_vertical.py).

Not part of the frozen tool. It only reads result files of earlier runs; the effect level and the
two explanatory sentences of each entry are hand-written below and are the author's judgment.
Usage:  python -I ops/make_radiniai.py [<vertical run dir> ...]
"""
import collections, csv, glob, html, json, os, re, sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
sys.path.insert(0, ROOT)
from ltlaw import store  # read-only use of the frozen tool: locating stored pages
from ltlaw.fetch import fname
sys.path.insert(0, os.path.join(ROOT, "ops"))
import branches as BR
import fulltext as FT  # whole articles with the wrong words marked
import whole_law_findings as WLF  # findings and hand notes of the laws read start to finish
import site_style as SITE  # fonts, colours, top bar and footer of the site (docs/index.html, docs/metodika.html)
WLF_R = WLF.reports()
_LR = json.load(open("out/v12/law-reports.json", encoding="utf-8"))  # "again": the second search said the same about the same words (ops/law_reports.py)
_DUPS = {}
for _k, _v in WLF.SAME.items():
    _DUPS.setdefault(_v if isinstance(_v, str) else _v[0], set()).add(_k)


def both_searches(ref):
    """Did both whole-law searches report this finding (the report itself, a repeat noted on it, or a duplicate merged into it)?"""
    ks = [k for k in {ref} | _DUPS.get(ref, set()) if k in _LR]
    return any(not _LR[k]["src"].startswith("again-") for k in ks) and any(_LR[k]["src"].startswith("again-") or "again" in _LR[k] for k in ks)


VRUNS = sys.argv[1:] or ["E:/ltlaw/runs/v3-dev", "E:/ltlaw/runs/v3-test1", "E:/ltlaw/runs/v3-test2"]
PART = {"v3-dev": "derinimo pusė", "v3-test1": "anksčiau matyta dalis", "v3-test2": "nematyta dalis (taisyklės užfiksuotos iš anksto)"}
TRIAGE = [json.loads(x) for x in open("out/v11/triage-laws.jsonl", encoding="utf-8")]  # every law finding: group, reason, readers (ops/triage.py)
# Places whose group was changed after reading the whole text by hand; the reason is shown on the page.
HAND = {
    "a751ea687536": ("tiketina_ne", "perskaitytas visas tekstas: 6 dalis iš eilės nustato sankcijas už 1, 2, 3, 4 ir 5 dalių pažeidimus ir buvo perrašyta kartu su nauja numeracija (draudimas vairuoti be antialkoholinio užrakto parašytas prie 4 ir 5 dalių, kurios dabar ir yra apie neblaivius vairuotojus); įrankis klydo, o abiem DI skaitytojams kortelė per klaidą parodė sakinį iš kito straipsnio"),
    "e789c9542c9c": ("perziureti", "7^1 straipsnis yra, bet įsigalioja tik 2028-01-01; iki tol nuoroda rodo į dar negaliojančią nuostatą – ar taip sumanyta, turi pasakyti žmogus"),
}
HAND["7c26d93423cd"] = ("tiketina_ne", "oficialus puslapis spausdina dvi 5 dalies redakcijas: senąją, kurioje yra nuoroda, ir galiojančią nuo 2023-01-01 – „5. Neteko galios“; įrankis skaitė senąją. Pirmame skaitymo rate abu DI skaitytojai to nematė")
HAND["d4f62766df05"] = ("perziureti", "nuoroda stovi senojoje punkto redakcijoje; puslapyje po ja išspausdinta nauja, galiojanti nuo 2023-04-01 – tikrinti ją")
HAND["9098f7099998"] = ("perziureti", "67 straipsnio 3 dalyje dabar išvardyti pagrindai, o sakinys mini „sąlygas“, todėl nuoroda gali būti teisinga; DI skaitytojai nesutarė")
for _i in ("75be07b0ed38", "9432551caf7b", "ad0a454f407a", "1a3ae0f82c57"):
    HAND[_i] = ("tiketina_ne", "įrankio klaida, kurią rado DI skaitytojas, perskaitęs visą straipsnį: „šios dalies“ sakinyje reiškia anksčiau paminėtą 17 straipsnio 2 dalį, o joje 1–11 punktai yra; patikrinta įstatyme")
for _i in ("10f9ca34a462", "d2c8a1ed9da4", "5046bafa50bc", "c730a192b955", "c646c95876b7", "1087bedb4881"):
    HAND[_i] = ("perziureti", "dviprasmiška formuluotė: sakinyje parašyta „šios dalies“, nors pažodžiui ši dalis punktų neturi – turima omenyje ką tik paminėta kita dalis. Nuostata yra, bet skaitytojas siūlo taisyti sakinį")
HAND["8b537a964431"] = ("perziureti", "nuostata apie Rūmų steigimą: gali būti sąmoningai kalbama apie pažymėjimus, išduotus pagal senąjį įstatymą")
HAND["5477fc9be940"] = ("perziureti", "neaišku, ar ši privatizavimo tvarka dar taikoma; institucijos nebėra, bet perėmėjas tekste nenurodytas")
HAND["15987de52dd6"] = ("perziureti", "94 straipsnis panaikintas, bet intervalas „90–94“ lieka suprantamas; ar tai laikytina klaida, turi pasakyti žmogus")
# read by hand 2026-12-16: the reader could not tell, because its card did not show which law is in force now; the outdated name is real
for _i in ("880fd024d903", "9ee93117310e", "2becbe05aec3", "0b65cfd2c10c", "c6ef9eaedcb5"):
    HAND[_i] = ("perziureti", "patikrinta ranka, pavadinimas pasenęs: šis įstatymas (Nr. I-1115) dabar vadinasi „Dokumentų ir archyvų įstatymas“, o nuorodoje likęs senasis „Archyvų įstatymas“")
HAND["6d232efccf81"] = ("perziureti", "patikrinta ranka, pavadinimas pasenęs: „Geležinkelio transporto kodeksas“ negalioja nuo 2004-05-01, dabar galioja „Geležinkelių transporto kodeksas“")
HAND["1e52d44501d8"] = ("perziureti", "patikrinta ranka, nuoroda pasenusi: Seimo rinkimų įstatymas negalioja nuo 2022-09-01, jį pakeitė Rinkimų kodeksas")
HAND["05985bd01611"] = ("perziureti", "patikrinta ranka, nuoroda pasenusi: Valstybės registrų įstatymas negalioja nuo 2012-01-01, dabar registrus reglamentuoja Valstybės informacinių išteklių valdymo įstatymas")
for _i in ("46f9f108d176", "f93030e32e8a", "ef768eddc364", "6a779e6c07af"):
    HAND[_i] = ("tiketina_ne", "DI skaitytojas klydo: „su turtu susietas žetonas“ yra terminas, todėl „su su turtu susietų žetonų …“ parašyta taisyklingai; patikrinta ranka")
for _i in ("331141347925", "000a61d941f2", "dfd1ec46c428"):
    HAND[_i] = ("tiketina_ne", "DI skaitytojas klydo: „mokestį išskaičiuojantis asmuo“ yra įstatymo terminas, todėl „mokestį mokestį išskaičiuojantis asmuo“ parašyta taisyklingai; patikrinta ranka")
for _i in ("ad19be306e24", "26b366377a4a"):
    HAND[_i] = ("tiketina_ne", "DI skaitytojas klydo: „asmens kodas“ yra terminas, todėl „fizinio asmens asmens kodas“ parašyta taisyklingai; patikrinta ranka")
for _i, _x in json.load(open("out/v11/s5-alive.json", encoding="utf-8")).items():  # the office exists, the register only writes its name differently now
    HAND.setdefault(_i, ("tiketina_ne", f"įstaiga tebėra: registre ji dabar įrašoma kaip „{_x[0]}“ (naujausias aktas {_x[1]}), įrankis palaikė tai kita įstaiga"))
HAND["834c338491e1"] = ("tiketina_ne", "DI skaitytojas klydo: „fondų fondas“ yra terminas, jo daugiskaitos kilmininkas – „fondų fondų“; patikrinta ranka")
for _i in ("9f1403966d47", "897d8df6f3c1"):
    HAND[_i] = ("tiketina_ne", "įstaiga tebėra: 2026 m. registre ji įrašyta „Valstybinė augalininkystės tarnyba“, senesniuose įrašuose – „Valstybinės augalininkystės tarnyba“; įrankis palaikė tai dviem įstaigomis")
for _i in ("67bac6059cc9", "43290eeddcd1", "d65ef08b0855"):
    HAND[_i] = ("perziureti", "14 straipsnis perrašytas 2021 m.: 2 dalis anksčiau ir dabar nustato didžiausią pradinį kapitalą (730, dabar 750 tūkst. eurų), todėl nuoroda greičiausiai tebėra teisinga; ar neturėjo būti paminėta ir nauja 5 dalis, turi pasakyti teisininkas")


def _load(p_):
    return json.load(open(p_, encoding="utf-8")) if os.path.exists(p_) else {}
LATER, SECOND, REENACTED = _load("out/v11/future-targets.json"), _load("out/v11/second-reader-finds.json"), _load("out/v11/s2-reenacted.json")
CONTEXT = _load("out/v11/haiku-context.json")  # second reading, whole articles shown (ops/context_run1.py, context_run2.py)
CLS_SHORT = {"S5": "institucija, kurios galbūt nebėra", "E2": "pakartotas žodis", "G2": "skylė numeracijoje", "S2": "pasislinkęs tekstas", "S6b": "nuorodų ratas", "S6a": "nuoroda į save", "T1i": "praėjęs terminas"}
SAYS = {"error": "klaida", "not an error": "ne klaida", "open": "neaišku"}
for x in TRIAGE:  # a place set aside goes back to review when a reader who saw the whole article calls it an error
    if x["group"] == "tiketina_ne" and x["id"] not in HAND and CONTEXT.get(x["id"], {}).get("verdict") == "error":
        HAND[x["id"]] = ("perziureti", f"buvo nukelta ({x['reason']}), bet DI skaitytojas, perskaitęs visą straipsnį, sako, kad tai klaida")
for x in TRIAGE:  # a weak signal goes up to review in the same way
    if x["group"] == "silpna" and x["id"] not in HAND and CONTEXT.get(x["id"], {}).get("verdict") == "error":
        HAND[x["id"]] = ("perziureti", f"silpnas požymis ({CLS_SHORT.get(x['class'], x['class'])}), bet DI skaitytojas, perskaitęs visą straipsnį, sako, kad tai klaida")
for x in TRIAGE:
    if x["id"] in HAND:
        x["group"], x["reason"] = HAND[x["id"]]


def note(x):
    """What was found after the sorting and helps whoever reviews the place."""
    i, out = x["id"], []
    if i in SECOND:
        out.append(f"Pastraipos tame straipsnyje nenumeruotos. Skaičiuojant iš eilės, {SECOND[i]['target']} dabar yra: „{SECOND[i]['text'].strip()[:180]}“. Patikrinti, ar kalbama apie ją.")
    elif i in LATER:
        out.append(f"Tokia nuostata atsiras {LATER[i]['from_']}: „{LATER[i]['text'].strip()}“.")
    if REENACTED.get(i, {}).get("state") == "re-enacted":
        out.append(f"Nuorodą turinti nuostata pati buvo perrašyta ({', '.join(REENACTED[i]['changed'][:3])}) tada ar vėliau, kai tekstas persikėlė ({REENACTED[i]['moved_from']}), todėl nuoroda gali būti teisinga.")
    if i in CONTEXT:
        out.append(f"DI skaitytojas (Haiku), perskaitęs visą straipsnį: {SAYS[CONTEXT[i]['verdict']]}.")
    return " ".join(out)


GROUP = {}
for x in TRIAGE:
    for i in (x["id"], x.get("old_id")):
        if i: GROUP[i] = x
RUNS = [("main-01", "nematyta pusė"), ("pilot-01", "bandomasis, finansų sektorius"), ("dev-08", "derinimo pusė")]

F, RUN = {}, {}
for run, _ in RUNS:
    for name in ("findings.jsonl", "serious.jsonl"):
        p = f"out/{run}/{name}"
        if os.path.exists(p):
            for line in open(p, encoding="utf-8"):
                x = json.loads(line)
                if x["id"] not in F:
                    F[x["id"]] = x; RUN[x["id"]] = run

VOTES = collections.defaultdict(dict)
for folder in ("out/dev-08-verify/verdicts", "out/pilot-01/verdicts", "out/main-01-verify/verdicts"):
    for reader in ("sonnet", "haiku", "judge"):
        for p in glob.glob(f"{folder}/{reader}/*.json"):
            data = json.load(open(p, encoding="utf-8"))
            if isinstance(data, dict):
                data = data.get("verdicts") or data.get("cards") or [v for v in data.values() if isinstance(v, dict)]
            for v in data or []:
                if isinstance(v, dict) and v.get("id"):
                    VOTES[v["id"]][reader] = v.get("defect")
for _i, _v in CONTEXT.items():  # the reading with whole articles replaces Haiku's reading of one sentence
    for _k in {_i, (GROUP.get(_i) or {}).get("old_id")} - {None}:
        VOTES[_k]["haiku"] = {"error": "yes", "not an error": "no", "open": "unclear"}[_v["verdict"]]

CLS = {
    "A1": "nuoroda į panaikintą vietą tame pačiame įstatyme", "A2": "nuoroda į vietą, kurios tame pačiame įstatyme nėra",
    "C1": "nuoroda į panaikintą kito įstatymo vietą", "C2": "nuoroda į kito įstatymo vietą, kurios nėra",
    "B": "minimas negaliojantis įstatymas", "B2": "minimas negaliojantis įstatymas",
    "D": "nuoroda senesnė už aktą, kuris dabar turi tą pavadinimą", "G1": "tas pats numeris du kartus",
    "G2": "skylė numeracijoje", "E1": "neįmanoma data", "E2": "tas pats žodis du kartus",
    "S1": "poįstatyminio akto teisinis pagrindas", "S2": "nuoroda rodo į pasislinkusį tekstą",
    "S4a": "sąvoka, kurios apibrėžimo nėra", "S4b": "sąvoka, kurios apibrėžimo nėra",
    "S5": "minima institucija, kurios nebėra", "S6a": "nuoroda į save", "S6b": "nuorodų ratas",
    "W": "rasta skaitant visą įstatymą",
    "KT": "Konstitucinio Teismo paneigtas tekstas tebėra įstatyme", "PR": "dvi to paties įstatymo nuostatos prieštarauja viena kitai",
    "ND": "nuoroda rodo ne į tą vietą",
    "NG": "pakeistas ar pasibaigęs tekstas tebespausdinamas kaip galiojantis", "TX": "praleisti, supainioti ar klaidingi žodžiai",
    "SK": "skaičiai nesutampa", "SV": "tas pats dalykas pavadintas skirtingai",
    "K": "cituojamo akto data ar numeris", "T1": "pasibaigęs terminas",
    "K1": "cituojamo akto data ar numeris", "K2": "cituojamo ES akto data", "K3": "cituojamo akto data ar numeris", "K4": "cituojamo ES akto numeris",
    "T1i": "praėjęs terminas be pareigos", "E1x": "neįmanoma data", "E2x": "tas pats žodis du kartus", "S3a": "tekstas pakito be nurodyto pakeitimo",
}
LEVELS = {
    1: ("Didžiausias poveikis", "Nuo nuorodos priklauso žmogaus teisė, pareiga, bauda ar bausmė."),
    2: ("Didelis poveikis", "Institucijų įgaliojimai, procedūros, privalomų nutarimų teisinis pagrindas."),
    3: ("Vidutinis poveikis", "Nuoroda sugedusi, bet prasmė lieka suprantama, arba įstatymas praktiškai nebetaikomas."),
    4: ("Mažas poveikis", "Formalūs netikslumai: datos, numeriai, rašyba, numeracija."),
}
ENTRIES = []


def E(level, ids, what, why, chk=0, split=""):
    ENTRIES.append(dict(level=level, ids=[i.strip() for i in ids.split(",")], what=what, why=why, chk=chk, split=split))


def M(level, law, place, doc, quote, what, why, chk, cls, half, act=False):
    url = f"https://www.e-tar.lt/portal/lt/legalAct/{doc}" + ("" if act else "/asr")
    ENTRIES.append(dict(level=level, ids=[], what=what, why=why, chk=chk,
                        manual=dict(doc=doc, law=law, place=place, url=url, quote=quote, cls=cls, half=half)))


# ---------------------------------------------------------------- 1
# one entry split in two (1a, 1b) without moving the numbers of the others: the owner's notes use them
E(1, "c13610,87aad7", "2 ir 8 dalys nurodo 140^16 straipsnį, kuris neteko galios 2025-01-01.", "Straipsnis nustato, kaip elgiamasi su prieglobsčio prašymais per karo ar nepaprastąją padėtį ir ekstremaliąją situaciją dėl masinio užsieniečių antplūdžio. Taisyklės atsiremia į straipsnį, kurio nebėra.", 1, "a")
E(1, "209d2e", "10 dalis nurodo 5 straipsnio 7 dalį, kuri neteko galios 2025-01-01.", "Dalis išvardija 5 straipsnio dalis, kurios šiuo atveju netaikomos; tarp jų liko panaikinta 7 dalis. Kitaip nei 1a, tai beveik nieko nekeičia: netaikoma dalis, kurios ir taip nebėra.", 1, "b")
E(1, "7c26d9", "Teismas bausmės atlikimo vietą parenka „vadovaudamasis Baudžiamojo kodekso 50 straipsnio 3 dalimi“. Ši dalis neteko galios 2020-07-01.", "Kai Lietuva perima vykdyti kitoje ES valstybėje paskirtą laisvės atėmimo bausmę, teismui liepta remtis nuostata, kurios nėra.", 1)
E(1, "a16f51", "Baudą gali skirti „ir šio straipsnio 4 dalyje nurodyti asmenys“. 4 dalis neteko galios 2024-01-01.", "Nebeaišku, kas dar, be teismo, gali skirti baudą už piktnaudžiavimą nušalinimo teise.", 1)
E(1, "128c99", "Atsakomybė taikoma už pažeidimus, nurodytus 54, 55 ir 59 straipsniuose. 55 straipsnis neteko galios 2026-05-01.", "Sakinys nustato, kam taikoma atsakomybė (juridinių asmenų padaliniams, užsienio organizacijoms). Vienas iš trijų pagrindų panaikintas vos prieš pusmetį.", 1)
E(1, "0611b0", "Bauda nuo 500 iki 1 000 eurų skiriama už 4 straipsnio 1^1 dalies reikalavimų pažeidimą. 4 straipsnyje yra 1–7 dalys, 1^1 dalies nėra.", "Bauda pririšta prie nuostatos, kurios tekste nėra.", 1)
E(1, "a6abb33b,9a84e79c,e0a93eaf,bbac0377,ddce016f,e38e4923", "Tris kartus minimos licencijos, „nurodytos šio kodekso 8 straipsnio 4 dalies 4 ir 5 punktuose“. 8 straipsnio 4 dalyje tokių punktų nėra.", "Nuo to, kokią licenciją turi vežėjas, priklauso, kurių reikalavimų nesilaikymas tampa pagrindu imtis priemonių dėl licencijos. Licencijų rūšys nurodytos punktuose, kurių nėra.", 1)
E(1, "46ac35f5", "„Šiuo atveju netaikoma šio kodekso 2.66 straipsnio 5 dalis.“ Tekstas, kuris 5 dalyje buvo 2015 m., dabar yra 6 dalyje, o 5 dalyje – kita taisyklė.", "Išimtis dabar formaliai išjungia ne tą taisyklę, kuriai buvo skirta.", 1)
E(1, "842df991", "Pareiga „laikytis šio įstatymo 22 straipsnio 10 dalyje nustatytų pareigų“. Tekstas, kuris ten buvo 2015 m., dabar yra 11 dalyje.", "Tai privalomų pareigų sąrašo punktas; nuoroda dabar rodo į kitą dalį nei ta, kuri buvo turėta omenyje.", 1)
E(1, "41e65b,84e8f2", "Nurodomos Valstybinių pensijų įstatymo 11 straipsnio 4 ir 5 dalys. Tame straipsnyje yra tik 3 dalys.", "Pagal šį sąrašą sprendžiama, ar asmuo turi teisę gauti teisėjo valstybinę pensiją.", 1)
E(1, "83a4c266", "Minima „šio įstatymo 4 straipsnio 4 dalyje nurodyta pareiškėjo deklaracija“. 4 straipsnyje tokios dalies nėra.", "Pagal šią deklaraciją kasmet tikrinama, ar žmogus dar turi teisę į nemokamą antrinę teisinę pagalbą.", 1)
E(1, "658509", "Leidimo negauna asmuo, teistas už veikas, nurodytas Baudžiamojo kodekso 199 straipsnio 2 dalyje. Tos dalies tekstas nuo nuorodos parašymo pasikeitė arba persikėlė.", "Nuo nuorodos priklauso, už kokius nusikaltimus teistas žmogus negali verstis šia veikla.", 0)
# ---------------------------------------------------------------- 2
E(2, "9683c3,3cee1c,0bb8c3,d24145,9f1e99,aa24cd", "Kelis kartus minimos „67 straipsnio 3 dalyje nustatytos priemonės“ ir tos dalies 5 punktas. Priemonių tekstas, buvęs 3 dalyje, dabar yra 4 dalyje; dabartinė 3 dalis yra apie privalomų nurodymų pagrindus ir turi tik 3 punktus.", "Tai priežiūros veiksmai tarptautinėms bankų grupėms. Neaišku, kokios priemonės turimos omenyje.", 1)
E(2, "ef4de0", "Nurodoma 72 straipsnio 11 dalis. 72 straipsnyje tokios dalies nėra.", "Sakinys nustato, kada akcininkas atgauna balsavimo teisę.", 1)
E(2, "97b401", "Nurodoma 88 straipsnio 1 dalis. 88 straipsnio įstatyme nebėra (po 87 straipsnio eina 95).", "Sąlyga, kada priežiūros institucija nebetaiko poveikio priemonių, remiasi išbrauktu straipsniu.", 1)
E(2, "b12362,624480,2568df", "Priemonėms taikomi „Lietuvos banko įstatymo 43^7 straipsnio 1 dalies 2, 3 ir 4 punktuose nustatyti reikalavimai“. 43^7 straipsnis yra apie baudų išieškojimą, jo 1 dalyje punktų nėra.", "Reikalavimai, kuriais ribojamos priežiūros priemonės, nurodyti vietoje, kur jų nėra.", 1)
E(2, "6aba93", "Nurodoma Civilinio kodekso 6.923 straipsnio 2 dalis. Tame straipsnyje yra viena dalis.", "Tai eilė, kuria tenkinami reikalavimai, kai sąskaitoje neužtenka lėšų.", 1)
E(2, "f56377", "Mokėjimo įstaigų bankrotą „reglamentuoja ir Įmonių bankroto įstatymas“. Jis negalioja nuo 2020-01-01.", "Įstatymas pats pasako, kuriuo įstatymu vadovautis bankroto atveju, ir nurodo negaliojantį.", 1)
E(2, "8471a3", "Sąrašo punktas: „rinkimai pripažįstami negaliojančiais arba šiurkščiai pažeidžiamas Seimo rinkimų įstatymas“. Šis įstatymas negalioja nuo 2022-09-01.", "Punktas remiasi įstatymu, kurį pakeitė Rinkimų kodeksas.", 1)
E(2, "215ace", "Terminai gali būti trumpesni, „negu nustatyta šio straipsnio 3 ir 5 dalyse“. 3 dalis neteko galios 2026-04-10.", "Biudžeto svarstymo skubos tvarka terminai lyginami su dalimi, kurios nebėra.", 1)
E(2, "e039ce", "Sakinyje nurodoma 25 straipsnio 7 dalis. Ji neteko galios 2019-05-01.", "Sakinys nustato, kas ir kokius priežiūros institucijos nutarimus gali skųsti teismui.", 1)
E(2, "47bc0f", "Nurodomas šio įstatymo 53 straipsnis. Jis neteko galios 2023-01-01.", "Tai priežiūros institucijos teisės perleidžiant kredito unijos turtą ir teises.", 1)
E(2, "c6446e", "Nurodomos Saugomų teritorijų įstatymo 24^1 straipsnio 10 ir 11 dalys. Tokio straipsnio tame įstatyme nėra.", "Sakinys nustato, kas nelaikoma žala natūralioms buveinėms ir saugomoms rūšims, tai yra atsakomybės išimtį.", 1)
E(2, "51b17c", "Teismo nutartis gaunama pagal Aplinkos apsaugos valstybinės kontrolės įstatymo 12^1 straipsnį. Tokio straipsnio nėra.", "Procedūra, kuria pareigūnai gauna teismo leidimą, nurodyta straipsnyje, kurio nėra.", 1)
E(2, "a07f22", "Nurodoma Saugomų teritorijų įstatymo 31 straipsnio 7 dalis. Tame straipsnyje yra 5 dalys.", "Punktas nustato, kas ir kokius įsiterpusius valstybinės žemės ūkio paskirties žemės plotus gali įsigyti.", 1)
E(2, "fa1902", "Nurodoma Viešojo administravimo įstatymo 15 straipsnio 5 dalis. Naujos redakcijos 15 straipsnis yra apie klaidų taisymą ir turi 4 dalis.", "Nuo nuorodos priklauso, už kurias Lietuvos banko paslaugas negalima imti atlyginimo.", 1)
E(2, "49238f", "Konsultacijos teikiamos „Viešojo administravimo įstatymo 36^3 straipsnio pagrindu“. Naujoje to įstatymo redakcijoje tokio straipsnio nėra.", "Konsultavimo pagrindas nurodytas pagal seną įstatymo numeraciją.", 1)
E(2, "8f7ea7e7,bebeaaf9", "Nurodomi „33 straipsnio 2 dalies 1 ir 2 punktai“. Tokių punktų 33 straipsnio 2 dalyje nėra.", "Tai sąrašas, ką priežiūros institucijos privalo skelbti viešai.", 1)
E(2, "f43443,46bd9a,79534f", "Tris kartus nurodomas Valstybės ir savivaldybių turto valdymo, naudojimo ir disponavimo juo įstatymo 23^1 straipsnis. Tokio straipsnio nėra.", "Tai reikalavimai valstybės ir savivaldybių įmonių valdybų nariams.", 1)
E(2, "f34e6a", "Nurodoma Baudžiamojo kodekso 146 straipsnio 3 dalis. Straipsnyje yra 2 dalys.", "Nusikaltimų sąrašas nustato, kada proceso dalyviams gali būti taikoma apsauga nuo nusikalstamo poveikio.", 1)
E(2, "e3d300", "Nurodomas Baudžiamojo kodekso 75 straipsnio 5 dalies 10 punktas. 5 dalyje punktų nėra.", "Tai teismo paskirtos pareigos, kurių vykdymą tikrina probacijos tarnyba.", 1)
E(2, "85313c", "Nurodomas „šio straipsnio 3 dalies 4 punktas“. 3 dalyje punktų nėra.", "Tai sąlygos, kada sustabdyta licencija ar leidimas panaikinami.", 1)
E(2, "fb678c", "Nuoroda į 21 straipsnio 3 dalies 3 punktą; tekstas, kuris ten buvo anksčiau, dabar kitoje vietoje.", "Punktas nustato, kada gyvūnų laikytojas privalo leisti pareigūnams tikrinti.", 0)
E(2, "68f16d", "9 dalis nurodo pati save: „šio straipsnio 9 dalyje nurodytos baudos“.", "Tai baudos dydžio skaičiavimo taisyklė; neaišku, kuri bauda turima omenyje.", 0)
E(2, "f111a7", "Nurodoma 19 straipsnio 3 dalis. Tokios dalies nėra.", "Tai muitinės pareigūnų pareigų sąrašas.", 1)
E(2, "e97f62", "Sprendimai skundžiami „Reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymo 6 straipsnio 27 dalyje nustatyta tvarka“. Tokios dalies nėra ir nebuvo.", "Tai tvarka, kuria architektas gali apskųsti sprendimą dėl kvalifikacijos pripažinimo.", 1)
E(2, "bf6b54", "Nurodomos Valstybės informacinių išteklių valdymo įstatymo 24 straipsnio 5 ir 6 dalys. Tokių dalių ten nėra.", "Tai Gyventojų registro tvarkytojo teisės ir pareigos.", 1)
E(2, "c94f25", "Nurodoma 44 straipsnio 23 dalis. Tokios dalies nėra ir nebuvo.", "Taisyklė, kas vyksta, kai iki kadencijos pabaigos neišrenkamas naujas rektorius.", 1)
E(2, "b78608", "Santuoką galima ginčyti „3.21 straipsnio 3 dalyje numatytu pagrindu“. 3.21 straipsnis neteko galios.", "Teisė reikalauti pripažinti santuoką negaliojančia pririšta prie pagrindo, kurio nebėra.", 1)
E(2, "ba2538,5780df", "Išimtis – informacija, „nurodyta šio kodekso 2.44 straipsnio 3 dalyje“. Ši dalis neteko galios.", "Nuo to priklauso, kokią informaciją dokumentuose privalo nurodyti užsienio juridinio asmens filialas ar atstovybė.", 1)
E(2, "c7278f", "Nurodomas 2 straipsnio 20 dalies 1 punktas. 20 dalis dabar apibrėžia „pakuočių vartotoją“ ir punktų neturi.", "Nuo nuorodos priklauso, kurie ūkinės veiklos vykdytojai privalo laikytis atliekų tvarkymo prioritetų.", 1)
E(2, "6e898a,a2ca8f,9aa00c", "Tris kartus nurodomas šio įstatymo 15^3 straipsnis. Tokio straipsnio įstatyme nėra.", "Tai valdžios ir privataus subjektų partnerystės apibrėžimas ir jos šalys.", 1)
E(2, "3c0a9a", "Terminai lyginami su nustatytais „Finansinių priemonių rinkų įstatymo 10 straipsnyje“. Tame straipsnyje dabar kitas tekstas.", "Tai pertvarkymo institucijos teisė prašyti greičiau įvertinti akcijų paketo įsigijėją.", 0)
E(2, "6cb79074", "Nuoroda į „20 dalį“; tekstas, kuris ten buvo 2020 m., dabar yra 24 dalyje.", "Tai investuotojų patikros terminai ir pasekmės, kai komisija nepriima išvados. Mažo tikrumo radinys.", 0)
E(2, "3430c7,0d9937,6ade29", "Nutarimo teisinis pagrindas – straipsnis, kuris neteko galios: Kredito unijų įstatymo 69 straipsnis (nuo 2024-01-01), 52 straipsnis (nuo 2023-01-01), Lietuvos banko įstatymo 46^1 straipsnis (nuo 2012-01-01).", "Galiojantis privalomas nutarimas remiasi įgaliojimu, kurio įstatyme nebėra.", 1)
E(2, "349bd2,e31224,c5e6e8,d48859,71a551,a69a95,db317b", "Nutarimo teisinis pagrindas – įstatymo nuostata, kurios dabartinis tekstas kalba apie ką kita arba kurios nebėra: Statybos įstatymo 37 straipsnio 8 dalis, Vartojimo kredito įstatymo 21^1 straipsnis ir kitos.", "Privalomas nutarimas nurodo įgaliojimą ten, kur jo dabar nėra.", 1)
E(2, "7a2da0,cc1c5a,d51695,eadb9c,996dc4,e042e9", "Nutarimo teisinis pagrindas – Lietuvos banko įstatymo 8 straipsnio 1 dalies 7, 8 ar 9 punktas. Tų punktų dabartinis tekstas nebe tas, kuriuo remtasi.", "Statistikos ir ataskaitų reikalavimai finansų įstaigoms remiasi punktais, kurie nuo to laiko pakeisti.", 0)
E(2, "fc90014e,fc6b9784", "Dvi sąvokos – pašarų ūkio subjekto „patvirtinimas“ ir „registravimas“ – atskiriamos pagal veiklą, „nurodytą šio įstatymo 5 straipsnio 4 dalyje“. 5 straipsnyje yra trys dalys.", "Pagal šią ribą sprendžiama, kuriai veiklai reikia patvirtinimo, o kuriai pakanka registracijos. 4 dalis 5 straipsnyje atsiras 2027-01-01, bet ji bus apie registro duomenų tvarkymą, ne apie veiklą.", 1)
E(2, "92374b9b", "Komisija nesprendžia bylų, nurodytų Administracinių bylų teisenos įstatymo „20 straipsnio 2, 3, 4 dalyse“. 20 straipsnyje yra trys dalys.", "Sakinys nustato, kokių ginčų Lietuvos administracinių ginčų komisija nenagrinėja; viena iš nurodytų dalių neegzistuoja.", 1)
E(2, "b301eae8", "Jei savivaldybės biudžetas nepatvirtintas, jos veikla finansuojama „Biudžeto sandaros įstatymo 29 straipsnyje nustatyta tvarka“. 29 straipsnis dabar yra apie Vyriausybės teises, o nepatvirtinto biudžeto vykdymas – 24 straipsnyje.", "Įvedus tiesioginį valdymą savivaldybėje, finansavimo tvarkos nurodytoje vietoje nėra.", 1)
E(2, "08533da0", "Ataskaitoje pateikiami asmenų, nurodytų Viešųjų ir privačių interesų derinimo įstatymo „4 straipsnio 3 dalies 8 punkte“, vardai. 8 punktas dabar yra apie viešųjų įstaigų valdybų narius, o pirkimų vadovai, komisijų nariai ir ekspertai – 10 punkte.", "Interesų konfliktų koncesijose ataskaita pagal raidę turėtų minėti ne tuos asmenis.", 1)
# ---------------------------------------------------------------- 3
E(3, "15987d", "Nurodomi „90–94 straipsniai“. 94 straipsnis neteko galios 2012-07-01.", "Intervalas apima panaikintą straipsnį; kiti galioja, todėl prasmė lieka aiški.", 1)
E(3, "a6e2ea", "Nurodomas 122 straipsnis, netekęs galios 2008-01-01.", "Ataskaitų turinys aprašytas per straipsnį, kurio nėra jau 18 metų.", 1)
E(3, "1252eb", "Nurodomos „šio straipsnio 1–3 dalys“. 3 dalis neteko galios 2016-10-01.", "Intervalas apima panaikintą dalį; skaičiavimo taisyklė lieka suprantama.", 1)
E(3, "e5377b", "Nurodomas „šio straipsnio 1 dalies 3 punktas“, kuris neteko galios.", "Atvejų, kada antstolis surašo aktą, sąraše liko panaikintas punktas.", 1)
E(3, "e1798e", "Nurodomi „9 straipsnio 1 dalies 2–6 punktai“. 6 punktas neteko galios.", "Intervalas apima panaikintą punktą.", 1)
E(3, "407889,c319f1,695d08", "Nurodomas Valstybinių pensijų įstatymo 1 straipsnio 1 dalies 5 punktas. Tokio punkto nėra.", "Nuo jo priklausė, kurios valstybinės pensijos indeksuojamos. Įstatymas skirtas 2022 metams, todėl šiandien poveikis istorinis.", 1)
E(3, "d1aa74,b39a59", "Nurodomas 1 straipsnio 2 dalies 4^1 punktas. Tokio punkto nėra ir nebuvo.", "Sakinys apie informacijos atskleidimo išimtis remiasi punktu, kurio nėra.", 1)
E(3, "9e19e0", "Nurodoma 59 straipsnio 8 dalis. Straipsnyje yra 7 dalys.", "Tai pareigūnai, galintys tiesiogiai perduoti Europos tyrimo orderį.", 1)
E(3, "bd25b4,fa7d8b", "Nuoroda į „šio straipsnio 2 dalies 6 punktą“; tekstas, kuris ten buvo, dabar kitame punkte.", "Tai terminas, per kurį Viešųjų pirkimų tarnyba priima sprendimą dėl sutikimo.", 0)
E(3, "8b537a,a72eff,ce731a,9e90f3,ad28d5", "Minimas Turto ir verslo vertinimo pagrindų įstatymas. Jis negalioja nuo 2026-05-01.", "Penki įstatymai turto vertę ar vertintojo kvalifikaciją apibrėžia per įstatymą, kuris prieš pusmetį neteko galios.", 1)
E(3, "554cc8", "Minimas Įmonių bankroto įstatymas, negaliojantis nuo 2020-01-01.", "Atvejų sąrašas remiasi įstatymu, kurį pakeitė Juridinių asmenų nemokumo įstatymas.", 1)
E(3, "88d2b6", "Minimas Įmonių grupių konsoliduotosios atskaitomybės įstatymas, negaliojantis nuo 2024-07-01.", "Sąvokos apibrėžimas remiasi negaliojančiu įstatymu.", 1)
E(3, "81ff3a", "Minimas Elektroninio parašo įstatymas, negaliojantis nuo 2018-05-09.", "Reikalavimai elektroniniam parašui nurodyti pagal įstatymą, kurio nebėra.", 1)
E(3, "6d232e", "Minimas „Geležinkelio transporto kodeksas“. Aktas tokiu pavadinimu negalioja nuo 2004-05-01; dabartinis vadinasi Geležinkelių transporto kodeksas.", "Pavadinimo netikslumas; aišku, kuris aktas turimas omenyje.", 1)
E(3, "5477fc", "Minima Vertybinių popierių komisija. Šios institucijos nebėra nuo 2012 m., jos funkcijas perėmė Lietuvos bankas.", "Prospekto reikalavimus pagal tekstą nustato institucija, kurios nebėra.", 0)
E(3, "abb3ff", "Minima „Valstybinė veterinarijos tarnyba“; dabartinė institucija vadinasi Valstybinė maisto ir veterinarijos tarnyba.", "Pasenęs institucijos pavadinimas.", 0)
E(3, "dc1a49", "4 dalis nurodo pati save („pagal šio straipsnio 4 dalį“).", "Neaišku, ar tai klaida, ar tyčinė formuluotė.", 0)
E(3, "3f1761,4eb7aa,f57c53,52ce4b,e8bc4d,4df28d,9bff26", "Septynios nuorodos į Koncesijų ir Statybos įstatymų vietas, kurių po naujų tų įstatymų redakcijų nebėra.", "Įstatymas skirtas Visagino atominės elektrinės projektui, kuris nevykdomas, todėl praktinis poveikis mažas.", 1)
E(3, "ac89a8,8b204d", "Nurodomos Biudžetinių įstaigų įstatymo 15 straipsnio 7 ir 8 dalys, kurių nėra.", "Įstatymas skirtas 2011 m. priežiūros institucijų sujungimui, kuris baigtas.", 0)
E(3, "f439bd", "Minimas Valstybės turto fondo įstatymas, negaliojantis nuo 2014-10-01.", "Vienkartinis senas įstatymas; praktinio poveikio nebėra.", 1)
E(3, "260bd3b4", "Skatinimu lošti nelaikomas „20^6 straipsnyje nurodytos informacijos skelbimas“. 20^6 straipsnis neteko galios 2025-11-01.", "Draudimo skatinti lošti išimtis remiasi straipsniu, kurio nebėra; kitos sąraše minimos nuostatos galioja.", 1)
E(3, "dde4fe59", "Baudų sąraše – „12 straipsnio 2, 3, 4 ir 5 dalių“ pažeidimai. 12 straipsnio 4 dalis neteko galios 2020-07-01.", "Bauda – nuo 2 iki 4 procentų metinių pajamų; sąraše likusi panaikinta dalis.", 1)
E(3, "3a4635c3", "Protokolas asmeniui nedalyvaujant gali būti surašytas dėl „243^1 straipsnio 1 dalyje“ numatyto nusižengimo. 243^1 straipsnis neteko galios 2026-08-01.", "Sąraše liko panaikintas nusižengimas. Vienas iš dviejų DI skaitytojų abejojo, ar tai trūkumas: nusižengimams, padarytiems iki panaikinimo, nuoroda dar gali būti reikalinga.", 1)
E(3, "080f9f57", "Draudimas prekiauti netaikomas „šio straipsnio 1 dalies 2, 3, 4, 5 punktuose nurodytais atvejais“. 4 punktas neteko galios 2024-06-01.", "Išimčių sąraše liko panaikintas punktas.", 1)
E(3, "0187a15a", "Nurodomos bibliotekos iš „3 dalies 2, 3, 4 ir 5 punktų“. 7 straipsnio 3 dalies 4 punktas neteko galios 2018-01-01.", "Sąrašas, apie kurių bibliotekų pertvarkymą pranešama Kultūros ministerijai, mini panaikintą punktą.", 1)
E(3, "962e0a85", "Sąlyga remiasi reikalavimais, nustatytais „33 straipsnio 1, 2, 3, 4, 5 dalyse“. 33 straipsnio 5 dalis neteko galios 2023-01-01.", "Tai viena iš sąlygų, kada galima pirkti neskelbiamų derybų būdu; sąraše liko panaikinta dalis.", 1)
E(3, "86b8d317", "Įtaka dalyvavimui – „kaip apibrėžta šio įstatymo 3 straipsnio 2 dalyje“. 2 dalis apibrėžia kontroliuojamąją bendrovę, o dalyvavimas apibrėžtas 3 dalyje.", "Darbuotojų teisės dalyvauti susirinkime sąlyga nukreipia į kitos sąvokos apibrėžimą.", 1)
E(3, "cf984a71", "Terminas priimti sprendimą „dėl šio straipsnio 2 dalies 5 punkte nurodyto sutikimo“. Sutikimas dabar yra 6 punkte, o 5 punktas – apie įpareigojimą nutraukti pirkimą.", "Ta pati klaida kaip Viešųjų pirkimų įstatymo 95 straipsnyje: įterpus naują punktą nuoroda nepakeista. Iš sakinio suprantama, kas turėta omenyje.", 1)
M(3, "Teisėkūros pagrindų įstatymas", "28 str. 1 d.", "TAR.B4FA4C56B8D5", "Vyriausybė iki 2012 m. rugsėjo 1 d. pateikia Seimui…", "Terminas baigėsi anksčiau, nei įstatymas priimtas: priimta 2012-09-18, terminas – iki 2012-09-01.", "Pavedimas Vyriausybei, kurio nuo pirmos dienos nebuvo įmanoma įvykdyti laiku.", 1, "T1", "derinimo pusė")
M(3, "Politinių organizacijų įstatymas (priimtas tekstas, Nr. XIV-1415)", "38 str. 3 d.", "e58cadd035b811edb4cae1b158f98ea5", "Vyriausybė iki 2022 m. rugpjūčio 31 d. priima…", "Įstatymas priimtas 2022-09-15, o terminas – iki 2022-08-31. Dabartinėje suvestinėje redakcijoje šio sakinio neradau.", "Tas pats: pavedimas su jau praėjusiu terminu. Tik priimtame tekste.", 1, "T1", "priimti aktai", True)
ENTRIES.append("AUTO_S1")
# ---------------------------------------------------------------- 4
M(4, "Finansinių priemonių rinkų įstatymas", "priedo 8 p.", "TAR.AB7AFE2F35B2", "2014 m. gegužės 14 d. Europos Parlamento ir Tarybos direktyva 2014/65/ES", "Direktyva priimta gegužės 15 d. Ta pati neteisinga data pakartota 4 keitimo įstatymuose.", "Aktas atpažįstamas iš numerio, todėl prasmė nenukenčia.", 1, "K", "derinimo pusė")
M(4, "Kibernetinio saugumo įstatymas", "priedo 4.1.2 p.", "5468a25089ef11e4a98a9f2247652cf4", "2013 m. birželio 26 d. reglamentas (ES) Nr. 648/2012", "Reglamentas priimtas 2012 m. liepos 4 d.; 2013 metų data negali priklausyti 2012 metų reglamentui.", "Aktas atpažįstamas iš numerio.", 1, "K", "nematyta pusė")
M(4, "Krizių valdymo ir civilinės saugos įstatymas", "priedo 4.1.2 p.", "TAR.C15592B096FA", "2013 m. birželio 26 d. reglamentas (ES) Nr. 648/2012", "Ta pati klaida kaip Kibernetinio saugumo įstatyme: turi būti 2012 m. liepos 4 d.", "Aktas atpažįstamas iš numerio.", 1, "K", "nematyta pusė")
M(4, "Bankų įstatymas", "52 str. 1 d.", "TAR.B6B636C7384A", "2023 m. rugsėjo 13 d. reglamentas (ES) 2023/1803", "Reglamentas priimtas 2023 m. rugpjūčio 13 d.", "Aktas atpažįstamas iš numerio.", 1, "K", "derinimo pusė")
M(4, "Reklamos įstatymas", "18 str. 1 d.", "TAR.303FC0152D04", "2012 m. gruodžio 22 d. reglamentas (ES) Nr. 528/2012", "Reglamentas priimtas 2012 m. gegužės 22 d.", "Aktas atpažįstamas iš numerio.", 1, "K", "derinimo pusė")
M(4, "Koncesijų įstatymas", "30 str. 1 d.", "TAR.6A449FCC534B", "2019 m. rugsėjo 11 d. įgyvendinimo reglamentas (ES) 2019/1780", "Reglamentas priimtas 2019 m. rugsėjo 23 d.", "Aktas atpažįstamas iš numerio.", 1, "K", "nematyta pusė")
M(4, "Pašarų įstatymas", "3 str. 2 d.", "TAR.5B55C0654B4A", "2016 m. kovo 29 d. reglamentas (ES) 2016/429", "Reglamentas priimtas 2016 m. kovo 9 d.", "Aktas atpažįstamas iš numerio.", 1, "K", "nematyta pusė")
M(4, "Administracinių nusižengimų kodeksas", "priedas", "4ebe66c0262311e5bf92d6af3f6a2e8b", "2019 m. birželio 28 d. reglamentas (ES) 2019/1243", "Reglamentas priimtas 2019 m. birželio 20 d.", "Aktas atpažįstamas iš numerio.", 1, "K", "nematyta pusė")
M(4, "Žemės ūkio, maisto ūkio ir kaimo plėtros įstatymas", "priedas", "TAR.80CA64E588A1", "2019 m. liepos 20 d. reglamentas (ES) 2019/1243", "Tas pats reglamentas, kita neteisinga data: turi būti 2019 m. birželio 20 d.", "Aktas atpažįstamas iš numerio.", 1, "K", "derinimo pusė")
M(4, "Akcizų įstatymas", "3 str. 5 d.", "TAR.B9E1D301256F", "reglamento (EB) Nr. 684", "Numeris be metų; turi būti Nr. 684/2009.", "Nepilnas numeris; iš konteksto aišku, kuris aktas.", 1, "K", "derinimo pusė")
M(4, "Įmonių ir įmonių grupių atskaitomybės įstatymas", "priedo 2 p.", "a71c2bf036d511efbdaea558de59136c", "reglamentas (EB) 2023/1803", "2023 metų reglamentas pažymėtas „(EB)“; turi būti „(ES)“.", "Rašybos netikslumas akto žymėjime.", 1, "K", "nematyta pusė")
M(4, "Baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas", "2 str. 4 d.", "TAR.88059DE4EB75", "patvirtintas 1971 m. birželio 15 d. įstatymu Nr. VIII-7", "Registro lentelėje Pataisos darbų kodekso data – 1971-07-15. Kitame šaltinyje nepatikrinta, kuri data teisinga.", "Sena istorinė nuoroda; kandidatas.", 0, "K", "derinimo pusė")
# found by an AI reader that read 12 whole laws without any hint from the tool (out/v11/whole-laws/), then confirmed by hand in the text
M(2, "Privačios detektyvinės veiklos įstatymas", "8 str. 1 d. 6 p.", "4a1c0850ef2f11e4927fda1d051299fb", "jam buvo šio įstatymo 12 straipsnio 2 dalies 3, 4, 5, 6, 7 ar 8 punktuose nustatytais pagrindais panaikintas privataus detektyvo kvalifikacijos pažymėjimas", "12 straipsnis nustato, kada panaikinamas kitas dokumentas – privataus detektyvo veiklos pažymėjimas, ne kvalifikacijos pažymėjimas.", "Nuo šio punkto priklauso, ar asmuo gali tapti privačiu detektyvu; pagal raidę neaišku, kurio dokumento panaikinimas trejus metus užkerta kelią.", 1, "W", "perskaitytas visas įstatymas")
M(3, "Prekybos, pramonės ir amatų rūmų įstatymas", "12 str.", "TAR.B35BAADC3F4E", "5 straipsnio 8 punktas dėl prekybos registro tvarkymo ir 11 punktas dėl Rūmų arbitražo steigimo įsigalioja priėmus atitinkamus Lietuvos Respublikos įstatymus", "Apie Rūmų arbitražo steigimą kalba 5 straipsnio 13 punktas. 11 punktas – apie nenugalimos jėgos (force majeure) pažymas.", "Pagal raidę atidėtas ne to punkto įsigaliojimas, bet iš žodžių „dėl Rūmų arbitražo steigimo“ aišku, kas turėta omenyje.", 1, "W", "perskaitytas visas įstatymas")
M(3, "Valstybės vėliavos ir kitų vėliavų įstatymas", "4 str. 4 d.", "TAR.07CAE5E6C2B3", "Valstybės institucijos, išskyrus Respublikos Prezidentą, negali turėti savo vėliavų.", "To paties įstatymo 13 straipsnio 1 dalis reglamentuoja statutinių institucijų vėliavų naudojimą, t. y. leidžia joms vėliavas turėti.", "Galimas prieštaravimas tame pačiame įstatyme; ar 13 straipsnis laikytinas išimtimi, turi pasakyti teisininkas.", 1, "W", "perskaitytas visas įstatymas")
M(4, "Ūkinių bendrijų įstatymas", "14 str. 2 d.", "TAR.22F9E22CD358", "Bendrijos jungtinės veiklos sutartyje gali būti nustatytos ir kitos išstojimo iš bendrijos sąlygos", "Kitur įstatyme ši sutartis vadinama „bendrosios jungtinės veiklos sutartimi“ (6 ir 7 straipsniai).", "Rašybos klaida; prasmė aiški.", 1, "W", "perskaitytas visas įstatymas")
M(4, "Ūkinių bendrijų įstatymas", "7 str. 2 d. 12 p.", "TAR.22F9E22CD358", "asmenų, įgaliotų atstovauti bendrijai, tai pat tvarkyti kitus jos reikalus", "Turi būti „taip pat“.", "Rašybos klaida.", 1, "W", "perskaitytas visas įstatymas")
M(4, "Odontologų rūmų įstatymas", "13 str. 7 d.", "dc7630e0a62811eea5a28c81c82193a8", "panaikinti jos galiojimą ar patiksinti jos duomenis", "Turi būti „patikslinti“.", "Rašybos klaida.", 1, "W", "perskaitytas visas įstatymas")
M(4, "Geležinkelių transporto eismo saugos įstatymas", "1 str. 3 d.", "TAR.C7A984833333", "mutandis mutandis", "Turi būti „mutatis mutandis“.", "Rašybos klaida.", 1, "E2", "nematyta pusė")
E(4, "e0bb3d", "„Baigiama mokėti 2009 m. birželio 31 d.“ Birželis turi 30 dienų.", "Neįmanoma data; terminas seniai praėjęs.", 1)
E(4, "bd8e07", "266^1 straipsnyje 4 dalis išspausdinta du kartus.", "Dvigubas numeris: nuoroda į „4 dalį“ dviprasmiška.", 0)
E(4, "fbe22b", "13 straipsnio 1 dalyje 15 punktas išspausdintas du kartus.", "Dvigubas numeris.", 0)
E(4, "6e5b4a", "2 straipsnyje 65 dalis išspausdinta du kartus.", "Dvigubas numeris sąvokų straipsnyje.", 0)
E(3, "ad70c5", "5 straipsnyje 14 dalis išspausdinta du kartus, o 4 dalies nėra. 2023 m. pakeistoje dalyje mokama licenciją išduodančiai institucijai, kitoje – valstybės rinkliava.", "Skaitytojas mato du skirtingus mokesčius už tą pačią licenciją.", 0)
E(4, "0c6d5871", "48 straipsnyje yra dvi 5 dalys: viena apie kolektyvo tarybų narių teises, kita – apie draudimą juos persekioti.", "Dvigubas numeris: nuoroda į „5 dalį“ dviprasmiška.", 1)
E(4, "fc2f1f17", "7 straipsnyje yra dvi 2 dalys.", "Dvigubas numeris: nuoroda į „2 dalį“ dviprasmiška.", 1)
M(4, "Trys keitimo įstatymai: Alternatyviųjų degalų (XV-113), Švietimo (XIV-1263), Vandens (XIV-2311)", "", "23fcf072d80511efa5ddd96c482819f5", "iki 2025 m. sausio 1 d.", "Keitimo įstatymas pakartoja terminą, kuris priėmimo dieną jau praėjęs (pavyzdžiui, priimta 2025-01-14, terminas – iki 2025-01-01).", "Greičiausiai perrašyta sena nuostata, o ne nustatytas naujas terminas. Tik priimtuose tekstuose.", 1, "T1", "priimti aktai", True)
M(4, "Trys netikslumai tik istoriniuose tekstuose", "", "TAR.AB0E44DE47D8", "2000 m. birželio 31 d.", "Neįmanoma data 1999 m. keitimo įstatymo pereinamojoje nuostatoje; direktyva 93/96/EEB su 1990 metų data 2004 m. Užsieniečių teisinės padėties įstatymo tekste; reglamentas Nr. 1408/71 su paskelbimo, o ne priėmimo data.", "Dabartinių galiojančių tekstų tai neliečia.", 1, "K", "priimti aktai")

# found by reading all 908 laws start to finish and from the Constitutional Court notes in them, confirmed by Claude in the text
for _e, _f in zip(WLF.entries(), WLF.F):
    M(_e["level"], _e["law"], _e["place"], _e["doc"], _e["quote"], _e["what"], _e["why"], 1, _e["cls"], "registro pastabos visuose 908 įstatymuose" if _e["cls"] == "KT" else "perskaitytas visas įstatymas")
    ENTRIES[-1]["manual"].update(texts=_e["texts"], others=_f[8], against=(WLF_R.get(_e["ref"]) or {}).get("against") or "", both=bool(_e["ref"]) and both_searches(_e["ref"]), readers=None if _e["cls"] == "KT" else (2, 2) if WLF_R[_e["ref"]].get("second") == "error" else (1, 2))

# 124 law reports added 2026-12-17 (out/v12/impact/new-entries.json): their own numbers N1 …, tagged "Nauja".
# 44 were read in the law text (checked), 80 only by the AI readers; the owner wants both on the page for a colleague's review.
def norm_place(art):
    """'37 straipsnio 4 dalis' -> '37 str. 4 d.'; '1 d. ir 2 d.' -> '1 ir 2 d.'; anything else unchanged."""
    s_ = art.strip()
    m_ = re.match(r"^(\d+(?:\.\d+)?(?:\^\d+)?)\s+straipsn\w*\s*(?:(\d+(?:\^\d+)?)\s+dal\w*)?\s*(?:(\d+(?:\^\d+)?)\s+punkt\w*)?$", s_)
    if m_:
        s_ = f"{m_[1]} str." + (f" {m_[2]} d." if m_[2] else "") + (f" {m_[3]} p." if m_[3] else "")
    return re.sub(r"(\d+(?:\^\d+)?) ([dp])\. ir (\d+(?:\^\d+)?) \2\.", r"\1 ir \3 \2.", s_)


NEW = json.load(open("out/v12/impact/new-entries.json", encoding="utf-8"))
NEW_IDS = {x["id"] for x in NEW}
NEW_TROUBLE = []  # new entries whose words or place were not found in the text: shown all the same
for x in NEW:
    M(x["level"], x["law"], norm_place(x["art"]), x["doc"], x["quote"], x["what"], x["why"], 1 if x["checked"] else 0, x["type"], "perskaitytas visas įstatymas")
    ENTRIES[-1]["manual"].update(others=x.get("places") or (), against="", both=both_searches(x["id"]), new="c" if x["checked"] else "u", nid=x["id"],
                                 readers=(2, 2) if (WLF_R.get(x["id"]) or {}).get("second") == "error" else (1, 2))

# ---------------------------------------------------------------- rendering
esc = html.escape


def sup(s):
    return re.sub(r"\^(\d+)", r"<sup>\1</sup>", esc(s or ""))


def find(pre):
    for k, v in F.items():
        if k.startswith(pre):
            return v
    return None


def clean(s):
    s = re.sub(r"^Lietuvos Respublikos ", "", s or "")
    return s[:1].upper() + s[1:]


def lawname(x):
    s = x["law"]
    at = x.get("at") or {}
    if ". " in s and isinstance(at, dict) and at.get("seg"):
        s = s.split(". ", 1)[1]
    return clean(s)


def place(x):
    at = x.get("at") or x.get("host") or {}
    if not isinstance(at, dict) or not at.get("art"):
        return f"{x['num']} str." if x.get("num") else ""
    s = f"{at['art']} str."
    if at.get("part"): s += f" {at['part']} d."
    if at.get("point"): s += f" {at['point']} p."
    return s


def excerpt(x, n=330):
    q = x.get("quote") or ""
    ref = x.get("ref") or (x.get("evidence") or {}).get("ref") or ""
    i = q.lower().find(ref.lower()) if ref else -1
    if len(q) > n and i >= 0:
        a_ = max(0, i - n // 2); b_ = min(len(q), i + len(ref) + n // 2)
        q, i = ("…" if a_ else "") + q[a_:b_] + ("…" if b_ < len(x["quote"]) else ""), i - a_ + (1 if a_ else 0)
    elif len(q) > n:
        q, i = q[:n] + "…", (i if 0 <= i < n - len(ref) else -1)
    if i >= 0 and ref:
        return sup(q[:i]) + "<mark>" + sup(q[i:i + len(ref)]) + "</mark>" + sup(q[i + len(ref):])
    return sup(q)


def readers(ids):
    best = None
    for i in ids:
        v = VOTES.get(i)
        if v:
            y = sum(1 for d in v.values() if d == "yes")
            if best is None or y > best[0]: best = (y, len(v))
    return best


# ---- sources: which edition was read, when it was fetched, what the claim rests on
H, O = {}, {}
for run, _ in RUNS:
    for name, d in (("history.jsonl", H), ("origin.jsonl", O)):
        p = f"out/{run}/{name}"
        if os.path.exists(p):
            for line in open(p, encoding="utf-8"):
                r = json.loads(line); d.setdefault(r["id"], r)
TITLES = {r["doc_id"]: r["title"] for r in csv.DictReader(open("data/corpus.csv", encoding="utf-8"))}
META = {}


def meta(doc):
    if doc in META: return META[doc]
    m = {}
    for kind in ("raw", "secondary"):
        p = f"data/{kind}/{fname(doc)}.json"
        if os.path.exists(p):
            m = json.load(open(p, encoding="utf-8"))
            try:
                t = store.text(store.page("data", kind, fname(doc) + ".html"))[:80000]
                t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t)))
                mm = re.search(r"Suvestinė redakcija nuo (\d{4}-\d{2}-\d{2})(?: iki (\d{4}-\d{2}-\d{2}))?", t)
                if mm: m["from"], m["to"] = mm.group(1), mm.group(2)
            except Exception as err:
                m["err"] = str(err)
            break
    else:
        p = f"data/acts/{doc}.json"
        if os.path.exists(p):
            m = json.load(open(p, encoding="utf-8")); m["act"] = True
    META[doc] = m
    return m


def a(url, text):
    return f'<a href="{esc(url)}">{esc(text)}</a>'


def portal(doc, cur=True):
    return f"https://www.e-tar.lt/portal/lt/legalAct/{doc}" + ("/asr" if cur else "")


def edition(doc):
    m = meta(doc)
    if m.get("from"): return f"redakcija nuo {m['from']}" + (f" iki {m['to']}" if m.get("to") else "")
    if "/rs/legalact/" in (m.get("edition_url") or ""): return "pirminis tekstas, suvestinės redakcijos e-tar nėra"
    return ""


def src_body(doc, name):
    m = meta(doc)
    if m.get("act"):
        return f"{esc(name)} – priimtas aktas, ne suvestinė redakcija; {a(portal(doc, False), 'aktas e-tar')}, parsiųsta {m['fetched_at'][:10]}."
    if not m.get("edition_url"):
        return f"{esc(name)} – {a(portal(doc, False), 'e-tar')}; šio teksto neskaitėme, remiamės registro duomenimis."
    ed = edition(doc)
    ed = ("suvestinė " + ed) if m.get("from") else (ed or "redakcijos data tekste nenurodyta")
    return f"{esc(name)}, {ed} – {a(m['edition_url'], 'skaitytas tekstas')}, parsiųsta {m['fetched_at'][:10]}; {a(portal(doc), 'dabartinė redakcija e-tar')}."


def src_text(doc, label, name):
    return f"<b>{label}:</b> {src_body(doc, name)}"


def hist(h):
    v = h.get("verdict")
    if v == "broke_later": return f"iki redakcijos nuo {h.get('citing_edition_before')} nuoroda veikė; sugedo nuo {h.get('broken_since')}."
    if v == "born_broken": return f"nuoroda pirmą kartą matoma redakcijoje nuo {h.get('reference_first_seen')}, o tikslo nėra nuo {h.get('target_gone_since')} – sugedusi nuo pat įrašymo."
    if v == "removed_without_placeholder": return f"tikslas paskutinį kartą matytas redakcijoje nuo {h.get('target_last_seen')}, išbrauktas {h.get('removed_on')} nepaliekant žymos."
    if v == "never_existed":
        k = h.get("editions_read") or 0
        return f"tokios vietos nerasta nė vienoje iš {k} perskaitytų ankstesnių redakcijų." if k > 0 else "tokios vietos ankstesnėse redakcijose nerasta."
    if v == "not_yet_in_force": return f"tikslas dar neįsigaliojęs, įsigalios {h.get('in_force_from')}."
    return "ankstesnių redakcijų palyginti nepavyko."


def tgfmt(tg):
    return tg + " str." if re.fullmatch(r"[\d.]+(\^\d+)?", tg or "") else (tg or "")


def sources(xs):
    items, order = {}, []
    allp = []
    for x in xs:
        if place(x) not in allp: allp.append(place(x))

    def add(label, body, plc=None):
        k = (label, body)
        if k not in items:
            items[k] = []; order.append(k)
        if plc and plc not in items[k]: items[k].append(plc)
    for x in xs:
        add("Kur parašyta", src_body(x["doc"], lawname(x)))
    for x in xs:
        ev = x.get("evidence") or {}
        cls, pl = x["class"], place(x)
        td = x.get("target_doc") or ev.get("target_doc")
        tl = x.get("target_law") or ev.get("target_law") or ""
        if ". " in tl and ((x.get("tgt") or ev.get("target_at") or {}).get("seg")): tl = tl.split(". ", 1)[1]
        tl = clean(tl)
        tg = x.get("target") or ev.get("target") or ""
        tg = tgfmt(tg if isinstance(tg, str) else "")
        rep = x.get("repealed_from") or ev.get("repealed_from") or ""
        if cls in ("B", "B2"):
            if td: add("Minimas įstatymas", f"{esc(tl)}, negalioja nuo {rep} pagal Teisės aktų registro duomenis – {a(portal(td, False), 'e-tar')}.")
        elif cls == "S5":
            add("Institucija registre", f"„{esc(ev.get('institution') or '')}“ yra priėmusi {ev.get('acts')} aktus, paskutinį – {ev.get('last_act')} (Teisės aktų registro duomenys).")
        elif cls == "S2":
            if td and td != x["doc"]: add("Į ką nurodo", src_body(td, tl))
            then = f"https://www.e-tar.lt/rs/actualedition/{td}/{ev['then_edition']}/" if ev.get("then_edition") and td else ""
            s = f"lyginta su redakcija nuo {ev.get('as_of')}" + (f" – {a(then, 'tas tekstas')}" if then else "") + "."
            if ev.get("text_then"): s += f" Tada {sup(tg)} buvo: „{sup(ev['text_then'][:140])}…“."
            if ev.get("moved_to"): s += f" Dabar šis tekstas yra {sup(ev['moved_to'])} (sutapimas {str(ev.get('similarity')).replace('.', ',')})."
            add("Ankstesnė redakcija", s, pl)
        elif cls in ("S6a", "G1", "E1"):
            pass
        elif td:
            st = x.get("status")
            if st == "repealed": w = "neteko galios" + (f" nuo {rep}" if rep else "")
            elif st == "repealed_section": w = "yra išbrauktoje įstatymo dalyje" + (f" (nuo {rep})" if rep else "")
            else: w = "tokios vietos toje redakcijoje nėra"
            if td == x["doc"]:
                add("Į ką nurodo", f"to paties teksto {sup(tg)}: {w}.", pl)
            else:
                add("Į ką nurodo", src_body(td, tl))
                add("Tikslas", f"{esc(tl)}, {sup(tg)}: {w}.", pl)
            ra = x.get("repeal_act")
            if ra and ra.get("doc"): add("Panaikino", f"įstatymas Nr. {esc(ra.get('nr') or '')}, priimtas {ra.get('date')} – {a(portal(ra['doc'], False), 'aktas e-tar')}.", pl)
            if cls == "S1" and x.get("basis_date"): add("Nutarimo įžanga keista", f"{x['basis_date']}.", lawname(x)[:60])
            if cls != "S1" and x.get("citing_changed"): add("Cituojanti vieta keista", f"paskutinį kartą {x['citing_changed']} (pagal registro pastabas tekste).", pl)
        h = H.get(x["id"])
        if h: add("Redakcijų istorija", hist(h), pl)
        o = O.get(x["id"])
        if o and o.get("origin") == "in_original_text": add("Kas įrašė nuorodą", "ji yra jau pirminiame priimtame tekste.", pl)
        if o and o.get("origin") == "in_amending_act": add("Kas įrašė nuorodą", f"keitimo įstatymas Nr. {esc(o.get('act') or '')}, priimtas {o.get('act_date')} – {a(portal(o['act_doc'], False), 'aktas e-tar')}.", pl)
    out = []
    for label, body in order:
        ps = items[(label, body)]
        tag = f" ({'; '.join(sup(p) for p in ps)})" if ps and len(allp) > 1 and len(ps) < len(allp) else ""
        if label == "Nutarimo įžanga keista" and ps: tag = f" ({esc(ps[0])}…)" if len(xs) > 1 else ""
        out.append(f"<b>{label}{tag}:</b> {body}")
    return out


EUR = "https://eur-lex.europa.eu/legal-content/LT/TXT/?uri=CELEX:"
EU = {
    "TAR.AB7AFE2F35B2": ("Direktyva 2014/65/ES", "32014L0065", "2014-05-15"),
    "5468a25089ef11e4a98a9f2247652cf4": ("Reglamentas (ES) Nr. 648/2012", "32012R0648", "2012-07-04"),
    "TAR.C15592B096FA": ("Reglamentas (ES) Nr. 648/2012", "32012R0648", "2012-07-04"),
    "TAR.B6B636C7384A": ("Reglamentas (ES) 2023/1803", "32023R1803", "2023-08-13"),
    "TAR.303FC0152D04": ("Reglamentas (ES) Nr. 528/2012", "32012R0528", "2012-05-22"),
    "TAR.6A449FCC534B": ("Įgyvendinimo reglamentas (ES) 2019/1780", "32019R1780", "2019-09-23"),
    "TAR.5B55C0654B4A": ("Reglamentas (ES) 2016/429", "32016R0429", "2016-03-09"),
    "4ebe66c0262311e5bf92d6af3f6a2e8b": ("Reglamentas (ES) 2019/1243", "32019R1243", "2019-06-20"),
    "TAR.80CA64E588A1": ("Reglamentas (ES) 2019/1243", "32019R1243", "2019-06-20"),
    "TAR.B9E1D301256F": ("Reglamentas (EB) Nr. 684/2009", "32009R0684", "2009-07-24"),
    "a71c2bf036d511efbdaea558de59136c": ("Reglamentas (ES) 2023/1803", "32023R1803", "2023-08-13"),
}
MSRC = {
    "TAR.B4FA4C56B8D5": ["<b>Priėmimo data:</b> 2012-09-18, Nr. XI-2220 (įstatymo antraštė ir Teisės aktų registro duomenys)."],
    "e58cadd035b811edb4cae1b158f98ea5": ["<b>Priėmimo data:</b> 2022-09-15, Nr. XIV-1415 (akto antraštė)."],
    "TAR.88059DE4EB75": ["<b>Su kuo lyginta:</b> Teisės aktų registro atvirų duomenų lentelėje Pataisos darbų kodekso priėmimo data – 1971-07-15."],
    "23fcf072d80511efa5ddd96c482819f5": ["<b>Kiti du aktai:</b> " + a(portal("262732f0037a11edb32c9f9d8ba206f8", False), "Švietimo įstatymo keitimas XIV-1263") + ", " + a(portal("9a7364b09a5711eea5a28c81c82193a8", False), "Vandens įstatymo keitimas XIV-2311") + "."],
    "TAR.AB0E44DE47D8": ["<b>Oficialūs aktai:</b> direktyva 93/96/EEB priimta 1993-10-29 – " + a(EUR + "31993L0096", "EUR-Lex") + "; reglamentas (EEB) Nr. 1408/71 priimtas 1971-06-14 – " + a(EUR + "31971R1408", "EUR-Lex") + "."],
}

used, missing, cards = set(), [], {1: [], 2: [], 3: [], 4: []}
ADOPTED = {r["doc_id"]: (r.get("priimtas") or "")[:10] for r in csv.DictReader(open("data/corpus.csv", encoding="utf-8"))}
ADOPTED.update({r["doc_id"]: (r.get("priimtas") or "")[:10] for r in csv.DictReader(open("data/titles.csv", encoding="utf-8"))})
LAWS = "Įstatymai ir kodeksai"
STATE = "Kitų valstybės institucijų aktai"


def add(level, html_, title, doc=None, kind=None):
    """One hand-written entry: where it sits in the lawyer's structure."""
    if kind is None:
        t = (title or "").lower()
        kind = STATE if ("lietuvos banko" in t and "įstatym" not in t) else LAWS
    b, sb = BR.branch(title)
    cards[level].append(dict(kind=kind, branch=b, sub=sb, date=ADOPTED.get(doc, ""), html=html_, cand=False, rules=sorted(LAST_RULES), split=""))
half_of = dict(RUNS)

# S1 candidates with at least one reader "yes": grouped by the legal basis they cite
PUT_ASIDE = []  # hand-written entries whose every finding was sorted as probably not an error: shown in their own list
hand_ids = {find(p)["id"] for e in ENTRIES if isinstance(e, dict) for p in e["ids"] if find(p)}
groups = collections.defaultdict(list)
for i, x in F.items():
    if x["class"] == "S1" and i not in hand_ids and any(d == "yes" for d in VOTES.get(i, {}).values()):
        ev = x.get("evidence") or {}
        tl = re.sub(r"^Lietuvos Respublikos ", "", ev.get("target_law") or x.get("target_law") or "")
        tg = ev.get("target") or x.get("target") or ev.get("ref") or ""
        tg = tg if isinstance(tg, str) else ""
        groups[(tl, tg if tl.lower() not in tg.lower() and "įstatymo" not in tg else "", ev.get("repealed_from") or x.get("repealed_from") or "")].append(x)


def chips(cls, chk, rd, half):
    out = [f'<span class="chip">{esc(cls)} · {esc(CLS.get(cls, ""))}</span>']
    if chk: out.append('<span class="chip ok">patikrinta tekste</span>')
    if rd: out.append(f'<span class="chip {"ok" if rd[0] == rd[1] else "wait"}">AI skaitytojai: {rd[0]} iš {rd[1]}</span>')
    else: out.append('<span class="chip">AI skaitytojai neskaitė</span>')
    out.append(f'<span class="chip">{esc(half)}</span>')
    return "".join(out)


LATER = []  # whole texts of the long lists; docs/tekstai/<number>.json, loaded when an entry is opened
LATER_RULES = collections.Counter()


def later(h):
    """-> the attribute that tells the page where the whole texts of this entry are."""
    if not h:
        return ""
    LATER_RULES.update(RULE_MARK.findall(h))
    LATER.append(RULE_MARK.sub("", h).replace("Čia yra klaida", "Vieta, kur įtariama klaida"))  # nobody has confirmed the entries of the long lists
    return f' data-t="{len(LATER) - 1}"'


# finished texts are kept on the external drive; they are made again when ops/fulltext.py or the entry changes
import gzip, hashlib, atexit
KEEP = "E:/ltlaw/page-texts/made.json.gz"
KEEP_V = hashlib.sha256(open("ops/fulltext.py", "rb").read()).hexdigest()[:12]
MADE, MADE_NOW = {}, {}
if os.path.exists(KEEP):
    with gzip.open(KEEP, "rt", encoding="utf-8") as _g:
        _k = json.load(_g)
    MADE = _k["texts"] if _k["version"] == KEEP_V else {}


def made(key, how):
    k_ = hashlib.sha256(key.encode("utf-8")).hexdigest()[:20]
    MADE_NOW[k_] = MADE[k_] if k_ in MADE else how()
    return MADE_NOW[k_]


def tool_text(x):
    return later(made("tool|" + json.dumps(x, sort_keys=True, default=str), lambda: FT.by_tool([x], place, lawname, edition)))


def report_text(r):
    return later(made("report|" + json.dumps([r.get(k_) for k_ in ("doc", "art", "kind", "quote", "against")]), lambda: FT.by_report(r, edition(r["doc"]))))


def keep_made():
    if os.path.isdir("E:/ltlaw") and MADE_NOW:
        os.makedirs(os.path.dirname(KEEP), exist_ok=True)
        with gzip.open(KEEP + ".part", "wt", encoding="utf-8", compresslevel=3) as g_:
            json.dump(dict(version=KEEP_V, texts={**MADE, **MADE_NOW}), g_, ensure_ascii=False)
        os.replace(KEEP + ".part", KEEP)


atexit.register(keep_made)
CAND_TEXT = {}
if os.path.exists("E:/ltlaw/page-texts/candidates.json.gz"):  # ops/cand_texts.py
    with gzip.open("E:/ltlaw/page-texts/candidates.json.gz", "rt", encoding="utf-8") as _g:
        CAND_TEXT = json.load(_g)
NO_TEXT = []  # cards without the whole article, with the reason to look at them


RULE_MARK = re.compile(r"<!--R(\d)-->")
LAST_RULES = set()


def card(law, plc, url, what, quote_html, why, chiphtml, srcs, more="", ed="", texts=(), full=""):
    global LAST_RULES
    LAST_RULES = set(RULE_MARK.findall(full or ""))
    full = RULE_MARK.sub("", full or "")
    head = a(url, law) + (f' <span class="plc">{sup(plc)}</span>' if plc else "") + (f' <span class="ed">· {esc(ed)}</span>' if ed else "")
    rows = f"<dt>Kas negerai</dt><dd>{sup(what)}</dd>"
    if full:
        rows = f'<p class="wrong"><b>Kas negerai.</b> {sup(what)}</p>'
        quote_html = ""
    if quote_html: rows += f'<dt>Tekste parašyta</dt><dd><span class="quote">{quote_html}</span></dd>'
    rows += "".join(f'<dt>{sup(p_)}</dt><dd><span class="quote">{sup(t_)}</span></dd>' for p_, t_ in texts)
    src_ = "<ul class=\"src\">" + "".join(f"<li>{s}</li>" for s in srcs) + f"</ul>{more}"
    if full:
        i_ = rows.index("</p>") + 4
        body = rows[:i_] + f'<p class="wrong"><b>Kodėl svarbu.</b> {sup(why)}</p>' + full + (f'<dl class="rows">{rows[i_:]}</dl>' if rows[i_:] else "") + f'<details class="srcs"><summary>Šaltiniai ir istorija</summary>{src_}</details>'
    else:
        body = f'<dl class="rows">{rows}<dt>Kodėl svarbu</dt><dd>{sup(why)}</dd><dt>Šaltiniai</dt><dd>{src_}</dd></dl>'
        NO_TEXT.append((law, plc))
    return f'<article class="item"><p class="head"><span class="num">#NUM#</span> {head}</p>{body}<p class="chips">{chiphtml}</p></article>'


for e in ENTRIES:
    if e == "AUTO_S1":
        for (tl, tg, rep), xs in sorted(groups.items(), key=lambda kv: -len(kv[1])):
            xs.sort(key=lambda x: x["law"])
            tgs = (tg + " str." if tg.replace("^", "").isdigit() else tg)
            what = f"Teisinis pagrindas – {tl[:1].upper() + tl[1:]}" + (f", {tgs}" if tgs else "") + (f". Negalioja nuo {rep}." if rep else ". Dabartinis tos nuostatos tekstas nebe tas, kuriuo remtasi.")
            td = xs[0].get("target_doc")
            srcs = [src_text(td, "Teisinis pagrindas", clean(xs[0].get("target_law")))] if td else []
            srcs.append(f"<b>Kur parašyta:</b> {len(xs)} Lietuvos banko nutarim{'o įžangoje' if len(xs) == 1 else 'ų įžangose'}; kiekvieno redakcija ir skaitytas tekstas – sąraše.")
            lst = "".join(f'<li>{a(x["url"], lawname(x)[:130])} – {edition(x["doc"]) or "redakcijos data tekste nenurodyta"}, {a(meta(x["doc"]).get("edition_url") or x["url"], "skaitytas tekstas")}</li>' for x in xs)
            more = f'<details><summary>{len(xs)} nutarim{"as" if len(xs) == 1 else "ai"}</summary><ul>{lst}</ul></details>'
            add(3, card(f"Lietuvos banko nutarimai ({len(xs)})", "", xs[0]["url"], what, "", "Nutarimo įžangoje nurodytas įgaliojimas pasikeitęs. Kiek tai svarbu, priklauso nuo to, ar įgaliojimas tik persikėlė, ar jo nebėra; to dar niekas nevertino.", chips("S1", 0, readers([x["id"] for x in xs]), "Lietuvos banko nutarimai"), srcs, more, "", (), FT.by_tool(xs[:1], place, lawname, edition)), tl, None, STATE)
            used.update(x["id"] for x in xs)
        continue
    if e.get("manual"):
        m = e["manual"]; doc = m["doc"]
        srcs = [src_text(doc, "Kur parašyta", clean(TITLES.get(doc) or m["law"]))]
        if doc in EU and m["cls"] == "K":
            nm, celex, d = EU[doc]
            srcs.append(f"<b>Oficialus aktas:</b> {esc(nm)}, priimtas {d} – {a(EUR + celex, 'EUR-Lex')}, žiūrėta 2026-12-14.")
        srcs += MSRC.get(doc, [])
        full, shown = FT.by_hand(dict(doc=doc, place=m["place"], quote=m["quote"], cls=m["cls"], what=e["what"]), m.get("others") or (), m.get("against") or "", edition(doc))
        rest = [(l_, t_) for l_, t_ in m.get("texts") or () if not full or l_ not in shown]
        add(e["level"], card(m["law"], m["place"], m["url"], e["what"], "„" + sup(m["quote"]) + "“" if m["quote"] else "", e["why"], chips(m["cls"], e["chk"], m.get("readers"), m["half"]) + ('<span class="chip ok">rado abi paieškos</span>' if m.get("both") else ""), srcs, "", edition(doc), rest, full), TITLES.get(doc) or m["law"], doc)
        if m.get("new"):
            c_ = cards[e["level"]][-1]
            tag = '<span class="chip new">Nauja · patikrinta</span>' if m["new"] == "c" else '<span class="chip new u">Nauja · nepatikrinta</span>'
            h_ = c_["html"].replace('<article class="item">', f'<article class="item" data-new="{m["new"]}">', 1).replace('<p class="chips">', '<p class="chips">' + tag, 1)
            if m["new"] == "u":
                h_ = h_.replace("<b>Kas negerai.</b>", "<b>Kas galimai negerai.</b>", 1).replace("<dt>Kas negerai</dt>", "<dt>Kas galimai negerai</dt>", 1).replace("Čia yra klaida", "Vieta, kur įtariama klaida")
            c_.update(html=h_, new=m["new"])
            if not full:
                NEW_TROUBLE.append((m["nid"], m["law"], m["place"], "straipsnio tekste nerasta nei vieta, nei žodžiai"))
            elif "<mark" not in full:
                NEW_TROUBLE.append((m["nid"], m["law"], m["place"], "rodomas straipsnis, bet cituojami žodžiai jame nerasti"))
        if len(FT.place_refs(m["place"])) > 1:
            cards[e["level"]][-1]["several"] = dict(what=e["what"], law=m["law"], places=[" ".join(filter(None, (a_ + " str.", p_ and p_ + " d.", q_ and q_ + " p."))) for a_, p_, q_ in FT.place_refs(m["place"])], cls=m["cls"])
        continue
    xs = []
    for p in e["ids"]:
        x = find(p)
        if x: xs.append(x)
        else: missing.append(p)
    if not xs: continue
    x = xs[0]; used.update(v["id"] for v in xs)
    if all((GROUP.get(v["id"]) or {}).get("group") == "tiketina_ne" for v in xs):
        PUT_ASIDE.append((e, xs)); continue
    more = ""
    places = []
    for v in xs:
        t = (v["doc"], place(v))
        if t not in places: places.append(t)
    if len(places) > 1:
        seen, lst = set(), ""
        for v in xs:
            t = (v["doc"], place(v))
            if t in seen: continue
            seen.add(t)
            lst += f'<li>{a(meta(v["doc"]).get("edition_url") or v["url"], lawname(v)[:130])} {sup(place(v))}' + (f' – {edition(v["doc"])}' if edition(v["doc"]) else "") + "</li>"
        more = f'<details><summary>{len(xs)} nuorodos, {len(places)} vietos</summary><ul>{lst}</ul></details>'
    elif len(xs) > 1:
        more = f'<p class="cnt">{len(xs)} nuorodos toje pačioje vietoje.</p>'
    review = all((GROUP.get(v["id"]) or {}).get("id") in HAND and GROUP[v["id"]]["group"] == "perziureti" for v in xs)
    add(e["level"], card(lawname(x)[:160], place(x), x["url"], e["what"], excerpt(x), e["why"], ('<span class="chip wait">reikia peržiūros</span>' if review else "") + chips(x["class"], e["chk"], readers([v["id"] for v in xs]), half_of[RUN[x["id"]]]), sources(xs), more, edition(x["doc"]), (), made("entry|" + e["what"] + json.dumps(xs, sort_keys=True, default=str), lambda: FT.by_tool(xs, place, lawname, edition, e["what"]))), lawname(x), x["doc"])
    cards[e["level"]][-1]["split"] = e.get("split") or ""
    if len(places) > 1:
        tg_ = lambda v: (v.get("target_doc") or (v.get("evidence") or {}).get("target_doc") or "", json.dumps(v.get("tgt") or (v.get("evidence") or {}).get("target_at") or {}, sort_keys=True))
        cards[e["level"]][-1]["several"] = dict(what=e["what"], law=lawname(x)[:90], places=[p_ for _, p_ in places], targets=len({tg_(v) for v in xs}))

fetched = sorted(m["fetched_at"][:10] for m in META.values() if m.get("fetched_at"))
fmin, fmax = (fetched[0], fetched[-1]) if fetched else ("", "")

# ---- candidates of the sub-statutory run (tool output nobody has read)
TYPE = {"V1": "gyva nuoroda į nebesančią nuostatą", "V1b": "nuoroda į nebesančią nuostatą, aktas nekeistas",
        "V2": "priimta remiantis nuostata, kurios jau nebuvo", "V3": "supainiotas vienetas",
        "L": "nuoroda į nebegaliojantį įstatymą", "P": "nuoroda į ankstesnį to paties pavadinimo įstatymą"}
EV = [("then", "Įstatyme akto priėmimo dieną"), ("before", "Paskutinė redakcija, kurioje ji buvo"),
      ("last", "Paskutinė redakcija, kurioje ji buvo"), ("now", "Įstatyme dabar")]


def short(law):
    s_ = clean(law or "")
    return s_.replace(" įstatymas", " įst.").replace(" kodeksas", " kod.")[:70]


def unit(t):
    """'683' -> '683 str.'; '16 str. 2 d.' stays."""
    t = t or ""
    return t + " str." if re.fullmatch(r"[\d^().]+", t) else t


OLDER_NAMESAKE = {w["doc"] for w in json.load(open("out/v11/wrong-law-suspects.json", encoding="utf-8")) if "gyventojų turto" in w["law"]}  # ops/wrong_law.py


def what_cand(c, pl):
    law, tg = clean(pl.get("law") or c["law"]), sup(unit(pl.get("target")).rstrip("."))
    if c["type"] in ("V1", "V1b"):
        s_ = f"Galiojančio akto tekste cituojama: {esc(law)}, {tg}. Šios nuostatos įstatyme "
        s_ += f"nebėra nuo {pl['gone_since']}." if pl.get("gone_since") else "dabar nėra."
        if c["type"] == "V1" and c["after_loss"]:
            s_ += f" Aktas keistas ir po to (dabartinė redakcija nuo {c['edition_from']}), bet nuoroda palikta."
        elif c["type"] == "V1b":
            s_ += " Aktas nuo priėmimo nekeistas."
        return s_
    if c["type"] == "V2":
        return f"Aktas priimtas {c['date']}, remiantis: {esc(law)}, {tg}. Tą dieną galiojusioje įstatymo redakcijoje šios nuostatos jau nebuvo."
    if c["type"] == "V3":
        return f"Nurodyta: {esc(law)}, {tg}. Tame straipsnyje dalių nėra, yra tik punktai – vienetas pavadintas neteisingai."
    if c["type"] == "L":
        if c["doc"] in OLDER_NAMESAKE and "gyventojų turto ir pajamų" in (pl.get("law") or ""):
            return ("Galiojančio akto tekste minimas Gyventojų turto ir pajamų deklaravimo įstatymas. Tai vėlesnis įstatymas Nr. I-1338, kuris tebegalioja, bet dabar vadinasi "
                    "Gyventojų turto deklaravimo įstatymas: pasenęs tik pavadinimas. Senesnis to paties pavadinimo įstatymas neteko galios 1996-05-29.")
        return f"Galiojančio akto tekste minimas {esc(law)}, kuris nebegalioja" + (f" nuo {pl['repealed_from']}." if pl.get("repealed_from") else ".")
    return (f"Akto tekste cituojamas {esc(law)}. Įstatymas tokiu pavadinimu priimtas {pl.get('law_adopted') or 'vėliau'} – vėliau nei aktas, "
            "taigi cituojamas ankstesnis to paties pavadinimo įstatymas.")


AIV = json.load(open("out/v12/candidate-verdicts.json", encoding="utf-8"))  # ops/ai_verdicts.py
AI_LT = {"error": "klaida", "not an error": "ne klaida", "open": "neaišku"}
n_ai = collections.Counter()


def ai_of(c):
    """-> (error | open | not an error | None, reasons) for one card: an error at any of its places makes the card an error."""
    ps = list(AIV.get(f"{c['doc']}|{c['type']}", {}).values())
    if not ps:
        return None, []
    v = next(k for k in ("error", "open", "not an error") if any(p_["verdict"] == k for p_ in ps))
    return v, [w for w, _ in collections.Counter(p_["reason"] for p_ in ps if p_.get("reason")).most_common()]


def ai_row(c, pl):
    p_ = AIV.get(f"{c['doc']}|{c['type']}", {}).get(f"{pl.get('law_doc')}|{pl.get('target')}")
    if not p_:
        return ""
    txt = f"<b>{AI_LT[p_['verdict']]}</b>" + (f" – {esc(p_['reason'])}" if p_.get("reason") else "") + (" (skaityta du kartus)" if p_["readings"] == 2 else "")
    nomark = lambda t: (t or "").replace("[[", "‹").replace("]]", "›")  # the reader quotes the card's own marks; they must not show as such
    return (f'<dt>AI skaitytojas</dt><dd>{txt}. <span class="edl">Jo žodžiai (angl.): {esc(nomark(p_["why"]))}</span>'
            + (f'<span class="edl">Kartu pastebėta (netikrinta): {esc(nomark(p_["other"])[:400])}</span>' if p_.get("other") else "") + "</dd>")


def cand_card(c):
    pl = c["full"][0]
    tgt = short(pl.get("law") or c["law"]) + (" " + unit(pl.get("target")) if c["type"] not in ("L", "P") else "")
    more_n = c["n_targets"] - 1
    summ = (f'<span class="d">{esc(c["date"] or "")}</span> <b>{esc(c["issuer"] or "")}</b>, {esc((c["act_kind"] or "").lower())} Nr. {esc(c["nr"] or "")} '
            f'<span class="ar">→</span> <span class="tg">{sup(tgt)}</span>' + (f' <span class="mo">+{more_n}</span>' if more_n > 0 else ""))
    ed = (f"dabartinė redakcija nuo {c['edition_from']}, redakcijų – {c['n_editions']}" if c["n_editions"] >= 2 and c["edition_from"]
          else "nuo priėmimo nekeistas")
    rows = ""
    for k, p_ in enumerate(c["full"]):
        if k:
            rows += '<dt class="sep">Kita vieta</dt><dd class="sep"></dd>'
        rows += f"<dt>Kas negerai</dt><dd>{what_cand(c, p_)}</dd>"
        q = sup(p_["pre"]) + (f"<mark>{sup(p_['ref'])}</mark>" if p_["ref"] else "") + sup(p_["post"])
        rows += f'<dt>Akte parašyta</dt><dd><span class="quote">{q}</span></dd>'
        for key, label in EV:
            ev = (p_.get("ev") or {}).get(key)
            if not ev:
                continue
            src = ("redakcija nuo " + ev["since"]) if ev.get("kind") == "suvestine" else "priimtas tekstas"
            rows += (f'<dt>{label}</dt><dd><span class="quote{"" if ev["state"] == "exists" else " no"}">{esc(ev["text"])}</span>'
                     f'<span class="edl">{src} – {a(ev["url"], "e-tar")}</span></dd>')
        rows += ai_row(c, p_)
    if c["more"]:
        lst = "".join(f"<li>{sup(m_)}</li>" for m_ in c["more"])
        rest = c["n_targets"] - len(c["full"]) - len(c["more"])
        rows += (f'<dt>Kitos vietos</dt><dd><details><summary>dar {c["n_targets"] - len(c["full"])} tame pačiame akte</summary><ul>{lst}</ul>'
                 + (f"<p class='cnt'>ir dar {rest}.</p>" if rest > 0 else "") + "</details></dd>")
    ch = [f'<span class="chip">{esc(TYPE[c["type"]])}</span>', f'<span class="chip {"ok" if c["ai"] == "error" else "wait"}">{"AI skaitytojas: " + AI_LT[c["ai"]] + ("" if c["ai"] != "not an error" or not c["ai_why"] else " – " + esc(c["ai_why"][0])) if c["ai"] else "niekas neskaitė"}</span>',
          f'<span class="chip">{"stiprus požymis" if c.get("group") == "radinys" else "silpnas požymis" if c.get("group") == "silpna" else "reikia peržiūros"}</span>']
    if c.get("part"):
        ch.append(f'<span class="chip">{esc(c["part"])}</span>')
    if c["type"] == "V1" and c["after_loss"]:
        ch.append('<span class="chip">aktas keistas po nuostatos dingimo</span>')
    if c["weak"]:
        ch.append('<span class="chip">įstatymo struktūra skaitoma netiksliai</span>')
    if c["n_places"] > 1:
        ch.append(f'<span class="chip">{c["n_places"]} nuorodos akte</span>')
    head = a(c["url"], (c["title"] or "").strip()[:170] or "aktas") + f' <span class="ed">· {esc(ed)}</span>'
    full = "".join(FT.by_candidate(CAND_TEXT[k_]) for k_ in dict.fromkeys(f"{c['doc']}|{c['type']}|{p_.get('law_doc')}|{p_.get('target')}" for p_ in c["full"]) if k_ in CAND_TEXT)
    n_cand["with whole texts"] += bool(full)
    return (f'<details class="item cand"{later(full)}><summary>{summ}</summary><p class="head">{head}</p><dl class="rows">{rows}</dl>'
            f'<p class="chips">{"".join(ch)}</p></details>')


def context_of(x):
    return CONTEXT.get(x["id"]) or CONTEXT.get(x.get("old_id"))


def review_item(x):
    """One line of the two long lists of law findings: law, place, words of the law, reason, readers."""
    ai = x.get("ai") or {}
    lt = {"yes": "taip", "no": "ne", "unclear": "neaišku"}
    said = "; ".join(f"{n_} – {lt.get(ai[k], ai[k])}" for k, n_ in (("haiku", "Haiku"), ("sonnet", "Sonnet")) if ai.get(k))
    ev = x.get("evidence") or {}
    claim = x.get("claim") or (f"nurodoma: {x.get('ref') or ''} → {x.get('target') or ''}" if x.get("ref") else x.get("text") or x.get("num") or "")
    q = excerpt(x, 300)
    return (f'<details class="item cand"{tool_text(x)}><summary><b>{esc(lawname(x)[:110])}</b> <span class="tg">{sup(place(x))}</span> <span class="mo">{esc(CLS.get(x["class"], x["class"]))}</span></summary>'
            f'<dl class="rows"><dt>Įrankis sako</dt><dd>{sup(str(claim)[:420])}</dd>' + (f'<dt>Tekste parašyta</dt><dd><span class="quote">{q}</span></dd>' if q else "")
            + f'<dt>Kodėl čia</dt><dd>{sup(x["reason"])}</dd>' + (f'<dt>Pastaba</dt><dd>{sup(note(x))}</dd>' if note(x) else "") + f'<dt>Šaltinis</dt><dd>{a(x["url"], "dabartinė redakcija e-tar")}</dd></dl>'
            + (f'<p class="chips"><span class="chip">AI skaitytojai: {esc(said)}</span></p>' if said else "") + "</details>")


n_cand = collections.Counter()
RUNS_IN = []
for vr in VRUNS:
    vp = os.path.join(vr, "page_items.json")
    if not os.path.exists(vp):
        print("no", vp, "- the page is built without the candidates of this run")
        continue
    name = os.path.basename(os.path.normpath(vr))
    RUNS_IN.append(name)
    for c in json.load(open(vp, encoding="utf-8")):
        c["part"] = PART.get(name, "")
        if c["level"] == 2 and not c.get("norm"):
            c["level"] = 3  # a maintained act whose title does not say rules: often an individual act (an appointment, a dismissal)
            n_cand["moved to level 3: title not normative"] += 1
        c["ai"], c["ai_why"] = ai_of(c)
        n_ai[c["level"], c["ai"]] += 1
        cards[c["level"]].append(dict(kind=c["kind"], branch=c["branch"], sub=c["sub"], date=c["date"] or "", html=cand_card(c), cand=True,
                                      rank={"error": 0, "open": 1, None: 1, "not an error": 2}[c["ai"]]))
        n_cand[c["type"]] += 1

ACTS_ASIDE = []  # acts the rules set aside: nothing is dropped, each is listed with its reason
for vr in VRUNS:
    ap = os.path.join(vr, "set_aside.json")
    if os.path.exists(ap):
        ACTS_ASIDE += json.load(open(ap, encoding="utf-8"))


def acts_aside_html():
    by = collections.defaultdict(list)
    for a in ACTS_ASIDE:
        by[a["why"]].append(a)
    out = []
    for why, xs in sorted(by.items(), key=lambda w: -len(w[1])):
        rows = "".join(
            f'<li><a href="{esc(a["url"] or "")}">{esc((a["title"] or "be pavadinimo")[:160])}</a> ({esc(a["issuer"] or "")}, {esc(a["date"] or "")}): '
            + "; ".join(f'{esc((r["law"] or "").replace("Lietuvos Respublikos ", ""))} {esc(r["target"] or "")}'.strip() for r in a["refs"][:4]) + "</li>"
            for a in sorted(xs, key=lambda a: a["date"] or "", reverse=True))
        out.append(f'<details><summary>{esc(why)}: {len(xs)}</summary><ul>{rows}</ul></details>')
    return "".join(out)


KINDS = [LAWS, "Vyriausybės nutarimai", "Ministrų įsakymai", STATE, "Savivaldybių tarybų sprendimai", "Savivaldybių merų ir administracijų aktai"]
CAND_LEAD = {
    1: "Kandidatų čia nėra: įrankis šio lygio pats nepriskiria. Šio lygio įrašus atrinko Claude, skaitydamas tekstą; žmogus lygių dar netikrino.",
    2: "Kandidatai – tik aktai, kurių pavadinimas rodo taisykles (aprašas, nuostatai, taisyklės, tvarka ir pan.): gyvos nuorodos prižiūrimuose aktuose į nebesančią įstatymo nuostatą ar nebegaliojantį įstatymą; aktai, priimti remiantis nuostata, kurios tą dieną jau nebuvo.",
    3: "Kandidatai: tokios pat nuorodos aktuose, kurių po priėmimo niekas nekeitė, ir aktuose be norminio pavadinimo (tarp jų – individualūs: skyrimai, atleidimai); nuorodos į ankstesnį to paties pavadinimo įstatymą.",
    4: "Kandidatai: supainiotas vienetas – parašyta „dalis“, nors straipsnis turi tik punktus.",
}


def words(n_, one, few, many):
    return f"{n_} " + (one if n_ % 10 == 1 and n_ % 100 != 11 else few if 2 <= n_ % 10 <= 9 and not 12 <= n_ % 100 <= 19 else many)


def count(items):
    f_, c_ = sum(1 for i in items if not i["cand"]), sum(1 for i in items if i["cand"])
    out = []
    if f_: out.append(words(f_, "radinys", "radiniai", "radinių"))
    if c_: out.append(words(c_, "kandidatas", "kandidatai", "kandidatų"))
    return ", ".join(out)


n, nn, body, nav, CAND_OUT = 0, 0, [], [], []
RULES_BY_NUM = {}
# Findings taken off after a second look. The numbers of the others stay as they were, so the gaps are explained at the end of the page.
OFF = {
    "21": ("Pensijų kaupimo", "4 str. 8 d.", "Kaupimo pabaiga dėl svarbių priežasčių jau įrašyta 5 punkte; klaidos nebėra."),
    "63": ("Akcinių bendrovių", "20 str. 4 d. 2 p.", "1994 m. įstatymas Nr. I-528 pakeistas įstatymu Nr. VIII-1835; senasis taikomas tik reorganizavimui ir likvidavimui, nuspręstiems iki 2001-06-30."),
    "239": ("privatizavimo", "17 str. 2 d. 1 p.", "Įstatymas Nr. I-1001 nuo 1997-12-01 neteko galios, išskyrus iki tol patvirtintas privatizavimo programas."),
    "439": ("Ūkinių bendrijų", "14 str. 2 d.", "1990 m. įstatymas Nr. I-676 nuo 2004-01-01 pakeistas įstatymu Nr. IX-1804."),
    "440": ("Ūkinių bendrijų", "7 str. 2 d. 12 p.", "Tas pats pakeistas įstatymas Nr. I-676."),
    "441": ("Ūkinių bendrijų", "7 str.", "Tas pats pakeistas įstatymas Nr. I-676."),
}
OFF_LIST = []
n_ = 0
for lv in (1, 2, 3, 4):
    for kind in KINDS:
        for b in BR.ORDER:
            ib = [i for i in cards[lv] if i["kind"] == kind and i["branch"] == b]
            for sb in sorted({i["sub"] for i in ib}):
                for i in sorted([i for i in ib if i["sub"] == sb], key=lambda i: (i["cand"], i.get("rank", 0), [-ord(ch) for ch in i["date"]])):
                    if not i["cand"] and not i.get("new"):
                        n_ += i["split"] != "b"
                        i["no"] = f"{n_}{i['split']}"
                        if i["no"] in OFF:
                            word, plc_, why_ = OFF[i["no"]]
                            head_ = re.search(r'class="num">#NUM#</span> (<a .*?</a>)', i["html"]).group(1)
                            assert word in head_ and plc_ in re.sub("<[^>]+>", "", i["html"]), (i["no"], head_)
                            i["off"] = True
                            OFF_LIST.append(f'<li><b>Nr. {i["no"]}</b> {head_}, {plc_} – {why_}</li>')
assert len(OFF_LIST) == len(OFF)
for lv in cards:
    cards[lv] = [i for i in cards[lv] if not i.get("off")]
for lv in (1, 2, 3, 4):
    title, lead = LEVELS[lv]
    blocks = []
    for kind in KINDS:
        ik = [i for i in cards[lv] if i["kind"] == kind]
        if not ik:
            continue
        brs = []
        for b in BR.ORDER:
            ib = [i for i in ik if i["branch"] == b]
            if not ib:
                continue
            subs = []
            for sb in sorted({i["sub"] for i in ib}):
                isb = sorted([i for i in ib if i["sub"] == sb], key=lambda i: (i["cand"], i.get("rank", 0), [-ord(ch) for ch in i["date"]]))
                htmls, gid = [], f"g{lv}-{KINDS.index(kind)}-{BR.ORDER.index(b)}-{len(subs)}"
                for i in isb:
                    if not i["cand"] and i.get("new"):
                        nn += 1
                        num_ = f"N{nn}"
                        RULES_BY_NUM[num_] = dict(rules=i["rules"], several=i.get("several"))
                        htmls.append(i["html"].replace("#NUM#", num_))
                    elif not i["cand"]:
                        num_ = i["no"]
                        RULES_BY_NUM[num_] = dict(rules=i["rules"], several=i.get("several"))
                        htmls.append(i["html"].replace("#NUM#", num_))
                    else:
                        CAND_OUT.append({"g": gid, "h": i["html"]})
                subs.append(f'<div class="sub" id="{gid}"><h4>{esc(sb)} <span class="c">{len(isb)}</span></h4>{"".join(htmls)}</div>')
            opened = " open" if kind == LAWS else ""
            brs.append(f'<details class="br"{opened}><summary>{esc(b)} <span class="c">{count(ib)}</span></summary>{"".join(subs)}</details>')
        blocks.append(f'<details class="kind" open><summary>{esc(kind)} <span class="c">{count(ik)}</span></summary>{"".join(brs)}</details>')
    nf, nc = sum(1 for i in cards[lv] if not i["cand"]), sum(1 for i in cards[lv] if i["cand"])
    nav.append(f'<a href="#l{lv}"><b>{nf}</b> {esc(title.lower())}' + (f'<span class="k">+ {nc} kand., iš jų AI skaitytojui klaida – {n_ai[lv, "error"]}</span>' if nc else "") + "</a>")
    body.append(f'<section id="l{lv}" class="lv lv{lv}"><h2><span class="n">{lv}</span>{esc(title)}</h2><p class="lead">{esc(lead)} {esc(CAND_LEAD[lv])}</p>{"".join(blocks)}</section>')

N_ALL = sum(1 for lv in cards for i in cards[lv] if not i["cand"])
N_NEW = sum(1 for lv in cards for i in cards[lv] if not i["cand"] and i.get("new"))
N_UNC = sum(1 for lv in cards for i in cards[lv] if not i["cand"] and i.get("new") == "u")
N_CHK = N_NEW - N_UNC

# ---- law findings that are not among the numbered ones: to be reviewed, weak, probably not errors. None is left out.
LISTS = {"perziureti": [], "silpna": [], "teisininkui": [], "tiketina_ne": []}
def bare(t):
    return re.sub(r"[^a-ząčęėįšųūž0-9]+", "", (t or "").lower())


MANUAL = [(e["manual"]["doc"], bare(e["manual"]["quote"])) for e in ENTRIES if isinstance(e, dict) and e.get("manual")]


def shown_by_hand(x):  # a side-check result that stands among the numbered entries, where it was written in by hand
    q_ = bare(x.get("quote"))
    return x.get("run") == "extra-01" and any(d == x["doc"] and m_ and (m_[:40] in q_ or q_[:40] in m_) for d, m_ in MANUAL)


for x in TRIAGE:
    if (x["id"] in used or x.get("old_id") in used) and x["group"] != "tiketina_ne" or shown_by_hand(x):
        continue
    LISTS["perziureti" if x["group"] == "radinys" else x["group"]].append(x)
LIST_OUT, LIST_HTML = [], {}
for g, rows_ in LISTS.items():
    by = collections.defaultdict(list)
    for x in rows_:
        by[x["class"]].append(x)
    blocks = []
    for c in sorted(by, key=lambda c_: -len(by[c_])):
        gid = f"t-{g}-{c}"
        by[c].sort(key=lambda x: ({"error": 0, "open": 1, "not an error": 3}.get((context_of(x) or {}).get("verdict"), 2), lawname(x)))
        LIST_OUT += [{"g": gid, "h": review_item(x)} for x in by[c]]
        blocks.append(f'<details class="br"><summary>{esc(CLS.get(c, c))} <span class="c">{len(by[c])}</span></summary><div class="sub" id="{gid}"></div></details>')
    LIST_HTML[g] = "".join(blocks)
# ---- every report of the readers that read the 908 laws whole: those that are not findings above are listed here with what was said about them
KIND_LT = {"text": "Rašyba, praleisti ar sumaišyti žodžiai", "contradiction": "Prieštaravimai", "term": "Sąvokos vartojamos nevienodai", "ref": "Nuorodos", "body": "Institucijos",
           "date": "Datos ir terminai", "other": "Kita", "numbering": "Numeracija",
           "expired": "Praėję terminai: nuostata įvykdyta ar pasibaigusi, bet liko tekste"}
EXPIRED = re.compile(r"expired|long past|already past|has passed|passed long|is past|in the past|long gone|long over|still reads|reads as|future")
LAW_N = collections.Counter()
# how big the effect would be if the report is right: Haiku's rating of 2026-12-17 (ops/impact_cards.py), not checked by anybody
IMPACT = {x["id"]: x for x in json.load(open("out/v12/impact/ranking.json", encoding="utf-8"))}
# what Opus (2026-12-17, 200 reports) and Claude (three of the new ones) said after reading the law: shown like the earlier checks in the text
LATE = {x["id"]: ({"no": WLF.NO, "likely": WLF.LIKELY, "doubtful": "abejotina"}[x["verdict"]], x["reason"])
        for k_ in (1, 2, 3, 4) for x in json.load(open(f"out/v12/deep/result-1-{k_}.json", encoding="utf-8")) if x["verdict"] != "error"}
LATE["a2b3d5dd603f"] = (WLF.NO, "Bauda skirta asmenims, privalantiems teikti deklaracijas; sakinys suprastas klaidingai.")
LATE["8998f842f092"] = LATE["b57730fc3eda"] = (WLF.NO, "Netektas dalyvumas (darbingumas) nustatomas kas 5 procentus, todėl į tarpą tarp ribų niekas nepatenka.")
IMP_LT = {1: "didžiausias", 2: "didelis", 3: "vidutinis", 4: "mažas"}
IMP_SAID = {"error": "klaida", "likely": "tikėtina klaida", "doubtful": "neaišku", "no": "greičiausiai ne klaida"}


def report_item(i, r, hand):
    said = {"error": "taip", "open": "neaišku", "not an error": "ne"}.get(r.get("second"), "neskaitė")
    ch = [f'<span class="chip {"ok" if r.get("second") == "error" else "wait"}">antras AI skaitytojas: {said}</span>']
    if hand: ch.append(f'<span class="chip">patikrinta tekste: {hand[0]}</span>')
    imp = IMPACT.get(i)
    if imp: ch.insert(0, f'<span class="chip">Haiku poveikis: {IMP_LT[imp["level"]]}</span><span class="chip">vertinant poveikį: {IMP_SAID[imp["verdict"]]}</span>')
    if r.get("small"): ch.append('<span class="chip">smulkmena</span>')
    if r.get("in_tool"): ch.append('<span class="chip">tą vietą buvo pažymėjęs ir įrankis</span>')
    rows = f'<dt>Tekste parašyta</dt><dd><span class="quote">{sup(r["quote"])}</span></dd>' if r.get("quote") else ""
    if r.get("against"): rows += f'<dt>Lyginama su</dt><dd><span class="quote">{sup(r["against"])}</span></dd>'
    if hand: rows += f"<dt>Patikrinus</dt><dd>{sup(hand[1])}</dd>"
    rows += f'<dt>Pirmas skaitytojas</dt><dd>{sup(r["why"])} <span class="edl">žodžiai angliški, kaip parašė AI</span></dd>'
    if r.get("second_why"): rows += f'<dt>Antras skaitytojas</dt><dd>{sup(r["second_why"])}</dd>'
    if imp and imp.get("effect"): rows += f'<dt>Galimas poveikis</dt><dd>{sup(imp["effect"])}</dd>'
    rows += f'<dt>Šaltinis</dt><dd>{a(portal(r["doc"]), "dabartinė redakcija e-tar")}</dd>'
    return (f'<details class="item cand"{report_text(r)}><summary><b>{esc(clean(r["law"].split(". ", 1)[-1])[:110])}</b> <span class="tg">{sup(r["art"])}</span></summary><dl class="rows">{rows}</dl><p class="chips">{"".join(ch)}</p></details>')


def law_reports():
    """-> {group: html}; the groups together with the numbered findings hold every report."""
    groups_, used_ = collections.defaultdict(lambda: collections.defaultdict(list)), {e_[1] for e_ in WLF.F}
    for i, r in WLF_R.items():
        hand = WLF.HAND.get(i)
        if i in used_ or i in WLF.SAME or i in WLF.ON_PAGE or i in NEW_IDS:
            LAW_N["radiniai"] += 1; continue
        g_ = ("ne" if hand[0] == WLF.NO else "ranka" if hand[0] == WLF.LIKELY else "abejotina") if hand else {"error": "klaida", "open": "abejotina", "not an error": "ne"}[r["second"]]
        LAW_N[g_] += 1
        groups_[g_]["expired" if r["kind"] == "date" and r["sure"] != "high" and EXPIRED.search(r["why"]) else r["kind"]].append((i, r, hand))
    out, rated, dest = {}, collections.defaultdict(lambda: collections.defaultdict(list)), collections.defaultdict(lambda: collections.defaultdict(list))
    by_kind = lambda k_: list(KIND_LT).index(k_) if k_ in KIND_LT and k_ not in ("contradiction", "ref") else -1
    for g_, kinds_ in groups_.items():
        for k_ in sorted(kinds_, key=by_kind):
            for t in sorted(kinds_[k_], key=lambda t: (bool(t[1].get("small")), ("high", "medium", "low").index(t[1]["sure"]), t[1]["law"])):
                late, imp = LATE.get(t[0]) if not t[2] else None, IMPACT.get(t[0])
                h_, to = report_item(t[0], t[1], late or t[2]), g_
                if late: to = {WLF.NO: "ne", WLF.LIKELY: "ranka"}.get(late[0], "abejotina")
                LAW_N[g_] -= 1
                if imp and to != "ne":
                    LAW_N[f"p{imp['level']}"] += 1
                    rated[imp["level"]]["all" if imp["level"] == 1 else k_].append((list(IMP_SAID).index(imp["verdict"]), {"error": 0, "open": 1}.get(t[1].get("second"), 2), -(imp.get("score") or 0), h_))
                else:
                    LAW_N[to] += 1; dest[to][k_].append(h_)
    for g_ in dest:
        parts_ = []
        for k_ in sorted(dest[g_], key=by_kind):
            LIST_OUT.extend({"g": f"law-{g_}-{k_}", "h": h_} for h_ in dest[g_][k_])
            parts_.append(f'<details class="br"><summary>{KIND_LT[k_]} <span class="c">{len(dest[g_][k_])}</span></summary><div class="sub" id="law-{g_}-{k_}"></div></details>')
        out[g_] = "".join(parts_)
    for lv_ in IMP_LT:
        parts_ = []
        for k_ in sorted(rated[lv_], key=by_kind):
            xs = sorted(rated[lv_][k_], key=lambda t: t[:3])
            LIST_OUT.extend({"g": f"law-p{lv_}-{k_}", "h": t[3]} for t in xs)
            parts_.append(f'<details class="br"><summary>{KIND_LT.get(k_, "Visos rūšys")} <span class="c">{len(xs)}</span></summary><div class="sub" id="law-p{lv_}-{k_}"></div></details>')
        out[f"p{lv_}"] = "".join(parts_)
    assert sum(LAW_N.values()) == len(WLF_R)
    return out


LAW_HTML = law_reports()
aside_html = "".join(f'<article class="item"><p class="head">{a(xs[0]["url"], lawname(xs[0])[:160])} <span class="plc">{sup(place(xs[0]))}</span></p><dl class="rows"><dt>Buvo parašyta</dt><dd>{sup(e["what"])}</dd>'
                     f'<dt>Kodėl nukelta</dt><dd>{sup(GROUP[xs[0]["id"]]["reason"])}</dd></dl></article>' for e, xs in PUT_ASIDE)

# ---- what was only counted in the sub-statutory run
# acts under review or weak that make no card (ops/acts_unplaced.py): all listed, loaded with the candidates
UNPLACED = collections.defaultdict(list)
for _a in json.load(open("out/v11/acts-unplaced.json", encoding="utf-8")):
    UNPLACED[(_a["group"], _a["why"])].append(_a)


def unplaced_html(group):
    out = []
    for n_, ((g_, why), xs) in enumerate(sorted(UNPLACED.items(), key=lambda w: -len(w[1]))):
        if g_ != group:
            continue
        gid = f"unplaced-{n_}"
        for a in sorted(xs, key=lambda a: a["date"] or "", reverse=True):
            refs = "; ".join(f'{(r[0] or "").replace("Lietuvos Respublikos ", "")} {unit(r[1]) if r[1] else ""}'.strip() for r in a["refs"][:4])
            more = f' ir dar {len(a["refs"]) - 4}' if len(a["refs"]) > 4 else ""
            LIST_OUT.append({"g": gid, "h": f'<p class="item"><a href="{esc(a["url"] or "")}">{esc((a["title"] or "be pavadinimo")[:150])}</a> ({esc(a["issuer"] or "")}, {esc(a["date"] or "")}): {sup(refs)}{more}</p>'})
        out.append(f'<details class="kind"><summary>{esc(why)}: {len(xs)} aktų</summary><div id="{gid}"></div></details>')
    return "".join(out)


UNPLACED_HTML = {g: unplaced_html(g) for g in ("perziureti", "silpna")}
VSS = [json.load(open(sp, encoding="utf-8")) for sp in (next((q for q in (f"out/{name}/summary.json", f"out/register-01/{name}/summary.json") if os.path.exists(q)), "") for name in RUNS_IN) if sp]
assert len(VSS) == len(RUNS_IN), "a run without its summary: the page would show wrong totals"
vt = [(k, v) for VS in VSS for k, v in VS.get("types", {}).items()]


def vnum(prefix, field="places"):
    return sum(v[field] for k, v in vt if k.startswith(prefix))


def vplace(prefix, keys):
    return sum(n_ for k, v in vt if k.startswith(prefix) for kk, n_ in v.get("place", {}).items() if kk.split("/")[0] in keys)


def fmt(n_):
    return f"{n_:,}".replace(",", " ")


stat_rows = "" if not vt else "".join(f"<tr><td>{esc(a_)}</td><td class='r'>{fmt(b_)}</td><td>{esc(c_)}</td></tr>" for a_, b_, c_ in [
    ("Teisinis pagrindas, kuris akto priėmimo dieną buvo, o vėliau dingo", vnum("V4 "), f"{fmt(vnum('V4 ', 'acts'))} aktų; iš jų {fmt(sum(v.get('gone_since', {}).get('2023', 0) for k, v in vt if k.startswith('V4 ')))} vietų – nuo 2023 m., kai Vietos savivaldos įstatymas išdėstytas nauja redakcija"),
    ("Pagrinde minimas įstatymas, kuris vėliau neteko galios", vplace("L ", ("basis", "body_basis")), "daugiausia Vyriausiosios rinkimų komisijos sprendimai pagal ankstesnius rinkimų įstatymus"),
    ("Pagrinde cituojamas ankstesnis to paties pavadinimo įstatymas", vplace("P ", ("basis", "body_basis")), "priėmimo dieną nuoroda buvo teisinga"),
    ("Seimo nutarimai (sesijų darbų programos vardija įstatymų projektus)", vnum("S "), "ne nuorodos"),
    ("Keičiančio įstatymo ar jo projekto pavadinimas akto tekste", vnum("A "), "ne nuorodos"),
    ("Aktas pats nurodo ankstesnę redakciją („redakcija, galiojusi iki…“)", vnum("H "), "sąmoninga nuoroda"),
    ("Nepavyko nustatyti, ar nuostata buvo akto priėmimo dieną", vnum("X "), "trūksta įstatymo redakcijų istorijos, seni įstatymai su nenumeruotomis dalimis, galbūt turėtas omenyje naujesnis įstatymas, neperskaityta dabartinė akto redakcija"),
])
vpop = {"acts": sum(VS.get("population", {}).get("acts", 0) for VS in VSS)}
SHARE = {3: "visų, išskyrus Seimo nutarimus ir keičiančius aktus", 2: "trijuose ketvirčiuose visų"}.get(len(RUNS_IN), "dalyje visų")
SAMPLE = ""  # what an AI reader with the full context said about a random sample of the part that was never read before the rules were locked
if os.path.exists("out/v3-test2/act-context-readings.json"):
    _c = collections.defaultdict(collections.Counter)
    for _v in json.load(open("out/v3-test2/act-context-readings.json", encoding="utf-8")).values():
        _c[re.sub(r"^K-|-\d+$", "", _v["card"])][_v["verdict"]] += 1
    _n = lambda *ks: f'{sum(_c[k]["error"] for k in ks)} iš {sum(sum(_c[k].values()) for k in ks)}'
    SAMPLE = (f" Iš nematytos dalies atsitiktinai paimtų kandidatų AI skaitytojas (Haiku), gavęs visą kontekstą, klaida pavadino: gyvų nuorodų prižiūrimuose aktuose {_n('V1')}, "
              f"niekad nekeistose taisyklėse {_n('V1b')}, „nuostatos jau nebuvo priimant aktą“ {_n('V2')}, supainiotų vienetų {_n('V3')}, panaikintų įstatymų {_n('L-m')}. Tai vieno skaitytojo nuomonė, ne tikslumo matavimas.")
_ai = collections.Counter()
for (_, v_), k_ in n_ai.items():
    _ai[v_] += k_
AI_SUM = f"Iš {fmt(sum(_ai.values()))} kandidatų: klaida – {fmt(_ai['error'])}, ne klaida – {fmt(_ai['not an error'])}, neaišku – {fmt(_ai['open'])}" + (f", neskaityta – {_ai[None]}" if _ai[None] else "") + "."
TESTED = (" Bandymo dalies kandidatai gauti taisyklėmis, užfiksuotomis prieš ją skaitant (<code>PROTOCOL-3.md</code>, 3.1 versija); derinimo pusėje taisyklės kurtos žiūrint į ją pačią."
          if len(RUNS_IN) > 1 else "")
tot = collections.Counter(x["class"] for x in F.values())
shown = collections.Counter(F[i]["class"] for i in used)
rows = "".join(f"<tr><td>{c}</td><td>{esc(CLS.get(c, ''))}</td><td class='r'>{tot[c]}</td><td class='r'>{shown[c]}</td></tr>" for c in sorted(tot))
EXTRA = [("K1–K4", "cituojamo akto data ar numeris nesutampa", 40, 13), ("T1", "terminas ankstesnis už priėmimo datą, su pareigos veiksmažodžiu", 25, 5),
         ("T1i", "toks pat terminas be pareigos veiksmažodžio", 695, 0), ("E2x", "tas pats žodis du kartus (visose pastraipose)", 32, 1)]
rows2 = "".join(f"<tr><td>{a}</td><td>{esc(b)}</td><td class='r'>{c}</td><td class='r'>{d}</td></tr>" for a, b, c, d in EXTRA)

_un = collections.Counter(x["class"] for xs_ in LISTS.values() for x in xs_ if not x.get("ai") and not context_of(x))
print("law-list places no AI reader has read:", dict(_un), "of", sum(len(v) for v in LISTS.values()))
UNREAD_TXT = (f"Iš {fmt(sum(len(v) for v in LISTS.values()))} vietų įstatymų sąrašuose AI neskaitė {fmt(sum(_un.values()))}: {_un['S3a']} straipsnių, kurių tekstas pakito nenurodžius keičiančio akto (tai reikia lyginti su keitimo aktais, o ne skaityti), "
              f"ir {_un['S1']} Lietuvos banko nutarimų pagrindų. Ištisai perskaityti visi 908 įstatymai, bet klaidų ieškojo vienas skaitytojas, tad ką nors jis galėjo praleisti. Teismų sprendimai ir poįstatyminių aktų nuorodos vienų į kitus dar netikrinti.")
# The look of the site (ops/site_style.py), then this page. Light only. The thousands of entries get no
# filters, shadows or transitions, so the long page stays quick to scroll.
CSS = SITE.CSS + r"""
.site-nav { background: #fff; backdrop-filter: none; }  /* no blur over a page this long */
main { width: var(--wrap); margin: 0 auto; padding: 0 0 6rem; }
main a { text-underline-offset: 3px; text-decoration-thickness: 1px; }
sup { line-height: 0; }
.hide { display: none !important; }
section[id], .sub[id] { scroll-margin-top: 5rem; }
summary { cursor: pointer; }
button:focus-visible, summary:focus-visible, a:focus-visible { outline: 2px solid var(--ink); outline-offset: 2px; }
code { font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: .86em; background: rgba(0, 0, 0, .05); padding: .05em .3em; border-radius: 4px; overflow-wrap: anywhere; }

/* ---------- Head ---------- */
.page-head { padding: 4.5rem 0 0; }
.page-head h1 { max-width: 16em; font-family: var(--serif); font-variation-settings: "opsz" 22; font-weight: 400; font-size: clamp(2.3rem, 4.6vw, 3.5rem); line-height: 1.06; letter-spacing: -.02em; color: var(--ink); text-wrap: balance; }
.page-head > .lead { margin-top: 1.5rem; max-width: 44rem; font-size: 1.15rem; line-height: 1.55; color: #222; }
.page-head > .by { margin-top: 1rem; font-size: .92rem; color: var(--soft); }
.page-head > .by a { color: #222; }

/* the four impact levels */
.nav { margin-top: 2.75rem; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: .75rem; }
.nav a { display: flex; flex-direction: column; padding: 1.35rem 1.35rem 1.3rem; background: var(--grey); border-radius: 12px; color: var(--text); font-size: 1rem; line-height: 1.35; text-decoration: none; }
.nav a:hover { background: #e9ebee; }
.nav b { margin-bottom: .75rem; font-family: var(--serif); font-variation-settings: "opsz" 22; font-weight: 400; font-size: clamp(2.4rem, 3.6vw, 3rem); line-height: 1; letter-spacing: -.02em; color: var(--ink); }
.nav .k { margin-top: .6rem; font-size: .84rem; line-height: 1.4; color: var(--soft); }

/* how to read: folded */
details.how { margin-top: 2.5rem; border-top: 1px solid var(--line); border-bottom: 1px solid var(--line); }
details.how > .box { max-width: 46rem; padding: 0 0 1.4rem; font-size: .97rem; line-height: 1.6; color: #3a3d40; }
details.how > .box + .box { padding-top: 1.3rem; border-top: 1px dashed var(--line-strong); }
details.how .box p + p { margin-top: .8rem; }
details.how .box b { font-weight: 600; color: var(--ink); }

/* filters and search */
.controls { margin-top: 2rem; padding: 1.2rem 1.3rem 1.3rem; background: var(--grey); border-radius: 12px; display: flex; flex-direction: column; gap: .9rem; }
#load { font-size: .9rem; line-height: 1.45; color: var(--soft); }
.flt { display: flex; flex-wrap: wrap; align-items: center; gap: .5rem; font-size: .92rem; }
.flt b { margin-right: .25rem; font-weight: 500; color: var(--ink); }
.flt button, .tools button { font: inherit; font-size: .9rem; line-height: 1.3; padding: .5rem 1rem; border: 1px solid var(--line-strong); border-radius: 999px; background: #fff; color: var(--ink); cursor: pointer; }
.flt button:hover, .tools button:hover { border-color: var(--ink); }
.flt button.on { background: var(--ink); border-color: var(--ink); color: #fff; }
.tools { display: flex; flex-wrap: wrap; align-items: center; gap: .5rem; }
.tools input { flex: 1 1 16rem; min-width: 0; font: inherit; font-size: .95rem; line-height: 1.3; padding: .55rem 1.05rem; border: 1px solid var(--line-strong); border-radius: 999px; background: #fff; color: var(--ink); }
.tools input::placeholder { color: var(--fade); }
.tools input:focus { outline: 1px solid var(--ink); outline-offset: 0; border-color: var(--ink); }
.tools .hits { font-size: .85rem; color: var(--soft); }

/* ---------- Sections and groups ---------- */
main > section { margin-top: 5rem; }
main > section > h2 { display: flex; align-items: center; gap: .9rem; font-family: var(--serif); font-variation-settings: "opsz" 22; font-weight: 400; font-size: clamp(1.8rem, 2.7vw, 2.3rem); line-height: 1.1; letter-spacing: -.015em; color: var(--ink); text-wrap: balance; }
h2 .n { flex: none; display: inline-grid; place-items: center; width: 2.7rem; height: 2.7rem; border-radius: 50%; background: var(--grey); font-size: 1.3rem; letter-spacing: 0; }
main > section > .lead { margin-top: 1rem; max-width: 46rem; font-size: 1.02rem; line-height: 1.6; color: #3a3d40; }
main > section > .lead + .lead { margin-top: .7rem; }
main > section > h3 { margin-top: 3.75rem; font-family: var(--serif); font-variation-settings: "opsz" 22; font-weight: 400; font-size: 1.5rem; line-height: 1.2; color: var(--ink); text-wrap: balance; }
main > section > h3 + .lead { margin-top: .75rem; }
main > section > h4 { margin: 2.75rem 0 .8rem; font-size: 1.05rem; font-weight: 600; line-height: 1.35; color: var(--ink); }

details.how > summary, details.kind > summary, details.br > summary, details.item > summary, main > section > details:not([class]) > summary { list-style: none; }
details.how > summary::-webkit-details-marker, details.kind > summary::-webkit-details-marker, details.br > summary::-webkit-details-marker, details.item > summary::-webkit-details-marker, main > section > details:not([class]) > summary::-webkit-details-marker { display: none; }
details.how > summary::after, details.kind > summary::after, details.br > summary::after, main > section > details:not([class]) > summary::after { content: "+"; flex: none; margin-left: auto; width: 1rem; text-align: center; font-family: var(--serif); font-size: 1.35rem; font-weight: 400; line-height: 1; color: var(--fade); }
details.how[open] > summary::after, details.kind[open] > summary::after, details.br[open] > summary::after, main > section > details:not([class])[open] > summary::after { content: "\2013"; }
summary:hover::after { color: var(--ink); }
main details > summary:has(> .c)::after { margin-left: 0; }
details.how > summary { display: flex; align-items: center; gap: 1rem; padding: 1rem 0; font-size: 1rem; font-weight: 500; color: var(--ink); }

/* kind of act inside an impact level */
.lv details.kind { margin-top: 2.5rem; }
.lv details.kind > summary { display: flex; align-items: baseline; gap: .8rem; padding: 0 0 .85rem; border-bottom: 1px solid var(--ink); font-family: var(--serif); font-variation-settings: "opsz" 22; font-size: 1.4rem; line-height: 1.25; color: var(--ink); }
.lv details.kind > summary .c { font-family: var(--sans); font-size: .9rem; color: var(--soft); }
.lv details.kind > summary:has(> .c)::after { margin-left: auto; align-self: center; }

/* branches and other folded lists: rows with counts */
details.br, main > section:not(.lv) > details.kind, main > section > details:not([class]) { border-bottom: 1px solid var(--line); }
main > section > details.br, main > section:not(.lv) > details.kind, main > section > details:not([class]) { border-top: 1px solid var(--line); }
main > section > details + details { border-top: 0; }
details.br > summary, main > section:not(.lv) > details.kind > summary, main > section > details:not([class]) > summary { display: flex; align-items: baseline; gap: .8rem; padding: .85rem 0; font-size: 1rem; font-weight: 500; line-height: 1.4; color: var(--ink); }
details.br > summary .c { margin-left: auto; font-size: .88rem; font-weight: 400; color: var(--soft); white-space: nowrap; }
main > section > details:not([class]) > ul { margin: 0 0 1rem; padding-left: 1.2rem; display: flex; flex-direction: column; gap: .35rem; font-size: .9rem; line-height: 1.5; overflow-wrap: anywhere; }
.sub { display: flex; flex-direction: column; gap: .8rem; padding: .35rem 0 1.6rem; }
.sub:empty { display: none; }
.sub > h4 { margin-top: .9rem; font-size: .95rem; font-weight: 600; line-height: 1.35; color: var(--ink); }
.sub > h4:first-child { margin-top: .25rem; }
.sub > h4 .c { margin-left: .35rem; font-size: .85rem; font-weight: 400; color: var(--soft); }
[id^="unplaced-"] { padding: 0 0 1rem; }

/* ---------- Entries ---------- */
/* numbered findings: solid border; candidates and list entries: dashed, folded */
article.item { display: flex; flex-direction: column; gap: .85rem; padding: 1.3rem 1.4rem 1.25rem; background: #fff; border: 1px solid #d5d9de; border-radius: 12px; }
main > section > article.item { margin-top: 1rem; }
main > section > article.item + details { margin-top: 1.75rem; }
details.item { padding: .75rem 1.05rem; background: #fff; border: 1px dashed #b4b9bf; border-radius: 10px; }
details.item > summary { position: relative; padding-right: 1.6rem; font-size: .93rem; line-height: 1.5; color: var(--ink); }
details.item > summary::after { content: "+"; position: absolute; right: 0; top: 0; font-family: var(--serif); font-size: 1.25rem; line-height: 1.1; color: var(--fade); }
details.item[open] > summary::after { content: "\2013"; }
details.item > :not(summary) { margin-top: .75rem; }
p.item { padding: .6rem 0; border-bottom: 1px solid var(--line); font-size: .93rem; line-height: 1.5; overflow-wrap: anywhere; }
p.item:last-child { border-bottom: 0; }

.head { font-size: 1.05rem; font-weight: 600; line-height: 1.45; color: var(--ink); overflow-wrap: anywhere; }
details.item > .head { font-size: .98rem; }
.head a { color: var(--ink); text-decoration-color: #b4b9bf; }
.head a:hover { text-decoration-color: currentColor; }
.num { display: inline-block; margin-right: .3rem; padding: .05rem .45rem; border-radius: 6px; background: var(--grey); font-size: .8rem; font-weight: 600; line-height: 1.5; color: var(--ink); vertical-align: .08em; font-variant-numeric: tabular-nums; }
.plc { font-weight: 500; color: var(--ink); }
.ed { font-size: .82rem; font-weight: 400; color: var(--soft); }
.wrong { max-width: 48rem; font-size: 1rem; line-height: 1.6; color: #222; }
.wrong b { font-weight: 600; color: var(--ink); }
.why, .cnt { font-size: .93rem; color: var(--soft); }
.why b { font-weight: 500; color: var(--ink); }
.key { display: flex; flex-wrap: wrap; gap: .4rem 1.1rem; font-size: .88rem; color: var(--soft); }

.rows { display: grid; grid-template-columns: 8.5rem minmax(0, 1fr); gap: .55rem 1.1rem; margin: 0; font-size: .95rem; line-height: 1.55; }
.rows dt { padding-top: .12rem; font-size: .82rem; line-height: 1.45; color: var(--soft); }
.rows dd { margin: 0; min-width: 0; overflow-wrap: anywhere; }
.rows dt.sep, .rows dd.sep { padding-top: .6rem; border-top: 1px dashed var(--line-strong); }
.quote { display: block; padding: .6rem .85rem; background: var(--grey); border-radius: 8px; font-family: var(--serif); font-size: 1rem; line-height: 1.55; color: #1d1d1d; overflow-wrap: anywhere; }
.quote.no { border-left: 3px solid var(--pen); border-radius: 0 8px 8px 0; }
.edl { display: block; margin-top: .25rem; font-size: .8rem; line-height: 1.45; color: var(--soft); }
.cand .d { font-size: .82rem; color: var(--soft); font-variant-numeric: tabular-nums; }
.cand .tg { font-weight: 500; }
.cand .ar { color: var(--fade); }
.cand .mo { font-size: .78rem; color: var(--soft); }

.item details:not(.item) > summary { font-size: .88rem; color: #444; }
.item details:not(.item) > summary:hover { color: var(--ink); }
.item details:not(.item) ul { margin: .45rem 0 0; padding-left: 1.2rem; font-size: .88rem; line-height: 1.5; }
.src { margin: .5rem 0 0; padding-left: 1.1rem; display: flex; flex-direction: column; gap: .3rem; font-size: .88rem; line-height: 1.5; color: #444; overflow-wrap: anywhere; }
.rows .src { margin-top: 0; }
.src b { font-weight: 500; color: var(--ink); }

/* tags under an entry: green = checked in the text, orange = not checked or needs a look */
.chips { display: flex; flex-wrap: wrap; gap: .4rem; }
.chip { display: inline-flex; align-items: center; gap: .4rem; padding: .16rem .65rem; border: 1px solid var(--line); border-radius: .9rem; background: #fff; font-size: .78rem; line-height: 1.4; color: #4a4e53; }
.chip.ok, .chip.new { color: var(--ok); background: #eef7f1; border-color: #c8e3d1; }
.chip.wait, .chip.new.u { color: var(--wait); background: #fdf4ea; border-color: #f0cfa8; }
.chip.ok::before, .chip.new::before, .chip.wait::before { content: ""; flex: none; width: 7px; height: 7px; border-radius: 2px; background: currentColor; }
.chip.wait::before, .chip.new.u::before { background: var(--orange); }
.chip.new { font-weight: 600; border-color: var(--ok); }
.chip.new.u { border: 1px dashed var(--orange); }

/* ---------- The texts: where the mistake is, the place it points to, what was there before ---------- */
.texts { display: grid; gap: .75rem; align-items: start; }
@media (min-width: 860px) { .texts.n2 { grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); } }
.col { display: flex; flex-direction: column; gap: .75rem; min-width: 0; }
.txt { --ap: .95rem; display: block; min-width: 0; overflow: hidden; background: #fff; border: 1px solid var(--line); border-radius: 10px; }
.txt h5 { display: flex; flex-wrap: wrap; align-items: baseline; gap: .15rem .7rem; padding: .6rem var(--ap); background: var(--grey); border-bottom: 1px solid var(--line); font-size: .88rem; font-weight: 600; line-height: 1.35; color: var(--ink); }
.txt h5 span { font-size: .8rem; font-weight: 400; color: var(--soft); }
.txt.here { border-color: #e9d27c; }
.txt.here h5 { background: #fdf7dc; border-bottom-color: #f0e3a8; }
.txt.there { border-color: #bcd2f0; }
.txt.there h5 { background: #eff5fd; border-bottom-color: #d6e4f7; }
.txt.then { border-style: dashed; border-color: #b4b9bf; }
.txt > p.cut { padding: .6rem var(--ap) 0; }
.art { display: flex; flex-direction: column; gap: .5rem; padding: .8rem var(--ap) .9rem; font-family: var(--serif); font-size: 1rem; line-height: 1.6; color: #1d1d1d; overflow-wrap: anywhere; }
.art p { color: #5f6368; }
.art p.h { font-weight: 500; color: var(--ink); }
.art p.hit { margin-left: calc(-1 * var(--ap)); padding-left: calc(var(--ap) - 3px); border-left: 3px solid #e2b52a; color: #1d1d1d; }
.txt.there .art p.hit { border-left-color: #6d9fe2; }
.txt.then .art p.hit { border-left-color: #b4b9bf; }
.art p.hit.end { border-left-color: var(--pen); }
.art p.none, p.none { font-family: var(--sans); font-size: .92rem; font-weight: 600; color: var(--pen); }
.art p.cut, .art p.cnote { font-family: var(--sans); font-size: .82rem; line-height: 1.5; color: var(--soft); }
.art:not(.open) .far { display: none; }
.art.open .gap { display: none; }
.gap { align-self: flex-start; padding: .15rem 0; border: 0; background: none; font: inherit; font-family: var(--sans); font-size: .85rem; color: #1d1d1d; text-align: left; text-decoration: underline; text-decoration-color: #b4b9bf; text-underline-offset: 3px; cursor: pointer; }
.gap:hover { text-decoration-color: currentColor; }
mark { padding: 0 .12em; border-radius: 3px; background: #fff0a6; color: inherit; }
mark.o { background: #dce9fb; }
.art mark { font-weight: 500; color: #000; }
.art p.cnr { position: relative; padding-left: 2.3rem; }
.art p.hit.cnr { padding-left: calc(var(--ap) - 3px + 2.3rem); }
.cn { position: absolute; left: 0; top: .2rem; padding: 0 .3rem; border: 1px dashed var(--fade); border-radius: 4px; font-family: var(--sans); font-size: .72rem; line-height: 1.45; color: var(--soft); }
.art p.hit .cn { left: calc(var(--ap) - 3px); }
.lb { display: block; font-family: var(--sans); font-size: .75rem; font-weight: 600; line-height: 1.5; color: #8a6a00; }
.txt.there .lb { color: #2d5d9f; }

/* ---------- Tables and plain lists ---------- */
.tw { margin-top: 1.5rem; overflow-x: auto; }
table { width: 100%; border-collapse: collapse; font-size: .92rem; line-height: 1.45; }
th, td { padding: .55rem .75rem .55rem 0; border-bottom: 1px solid var(--line); text-align: left; vertical-align: top; }
th { font-weight: 500; color: var(--soft); border-bottom-color: var(--line-strong); }
td.r, th.r { text-align: right; white-space: nowrap; font-variant-numeric: tabular-nums; }
ul.plain { margin: 1.5rem 0 0; max-width: 48rem; padding-left: 1.2rem; display: flex; flex-direction: column; gap: .6rem; font-size: 1rem; line-height: 1.55; }
ul.plain ul { margin: .5rem 0 0; padding-left: 1.2rem; font-size: .95rem; }

@media (max-width: 860px) {
  .nav { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}
@media (max-width: 700px) {
  .page-head { padding-top: 3rem; }
  .page-head > .lead { font-size: 1.05rem; }
  .nav { margin-top: 2rem; gap: .6rem; }
  .nav a { padding: 1rem 1rem 1.05rem; font-size: .95rem; }
  .nav b { margin-bottom: .55rem; font-size: 2.2rem; }
  .controls { padding: 1rem; }
  .flt button, .tools button { padding: .42rem .8rem; font-size: .86rem; }
  .tools input { flex-basis: 100%; }
  main > section { margin-top: 3.75rem; }
  .lv details.kind > summary { font-size: 1.25rem; }
  article.item { padding: 1rem; }
  details.item { padding: .7rem .85rem; }
  .txt { --ap: .8rem; }
  .rows { grid-template-columns: minmax(0, 1fr); gap: .15rem; }
  .rows dd { margin-bottom: .55rem; }
  .rows dd.sep { display: none; }
}
"""
N_OLD = 0
for r in CAND_OUT + LIST_OUT:
    if r["g"].startswith(("law-ne-", "t-tiketina_ne")) or "AI skaitytojas: ne klaida" in r["h"]:
        continue  # probably not mistakes: they stay in their lists, the filter leaves them out
    N_OLD += 1
    r["h"] = r["h"].replace('class="item', 'data-u="1" class="item', 1)
print("older entries that may be mistakes:", N_OLD, "of", len(CAND_OUT) + len(LIST_OUT))
PAGE = f"""<!DOCTYPE html>
<html lang="lt">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Radiniai pagal poveikį</title>
<meta name="claude:search" content="Lietuvos įstatymų ir poįstatyminių aktų nuorodų patikros radiniai ir įrankio kandidatai, surikiuoti nuo didžiausio poveikio iki mažiausio, tada pagal akto rūšį, teisės šaką ir pošakį, naujausi viršuje. Prie kiekvieno – citata iš akto, įstatymo tekstas tada ir dabar, nuoroda į e-tar ir atskira tikrumo žyma. Yra paieška ir išskleidžiamos grupės.">
{SITE.FONTS}
<style>
{CSS}</style>
</head>
<body>
{SITE.PEN}
{SITE.TOPNAV}
<main>
<header class="page-head">
<h1>Radiniai <span class="fade">pagal galimą poveikį</span></h1>
<p class="lead">Viskas, ką iki 2026-12-17 radome Lietuvos įstatymuose ir poįstatyminiuose aktuose. Surikiuota nuo didžiausio galimo poveikio iki mažiausio, ne pagal tikrumą.</p>
<p class="by">Kaip ieškojome klaidų ir kaip jas tikrinome, aprašėme <a href="metodika.html">metodikoje</a>.</p>
<nav class="nav">{"".join(nav)}</nav>
<details class="how">
<summary>Kaip skaityti šį sąrašą</summary>
<div class="box">
<p><b>Kaip skaityti.</b> Prie radinio rodomas visas straipsnis. <mark>Geltonai</mark> pažymėti žodžiai, kuriuose yra klaida; <mark class="o">mėlynai</mark> – vieta, su kuria jie nesutampa. Šalia – straipsnis, į kurį nurodoma, ir, jei jis panaikintas ar perkeltas, kaip jis atrodė anksčiau. Ilgų straipsnių kitos pastraipos atsidaro paspaudus.</p>
<p><b>Kaip sudėliota.</b> Poveikio lygis → akto rūšis (įstatymai, Vyriausybės nutarimai, ministrų įsakymai, kitų valstybės institucijų aktai, savivaldybių aktai) → teisės šaka → pošakis. Kiekvienoje grupėje naujausi aktai viršuje.</p>
<p><b>Du įrašų tipai.</b> <b>Radinys</b> – vieta įstatyme, kurią Claude patikrino tekste arba kurią skaitė du AI skaitytojai (ištisinis kraštas, numeruota; prie kiekvieno nurodyta, kas skaitė). Lygius radiniams parinko Claude, žmogus jų dar netikrino. <b>Kandidatas</b> – tai, ką įrankis pažymėjo {fmt(vpop.get("acts", 0))} galiojančių poįstatyminių aktų ({SHARE}) (punktyrinis kraštas, išskleidžiama).{TESTED} Kiekvieną kandidatą perskaitė vienas AI skaitytojas (Haiku), matęs akto ištrauką ir visą cituojamą straipsnį, o neaiškius – du kartus. {AI_SUM} Grupėje pirma eina tie, kuriuos jis pavadino klaida, toliau neaiškūs, gale – „ne klaida“ su priežastimi; niekas neištrinta. Tai AI nuomonė, ne teisininko išvada.</p>
<p><b>Nauji įrašai.</b> Įrašai N1–N{N_NEW} su žyma „Nauja“ pridėti 2026-12-17 iš ištisai perskaitytų įstatymų pranešimų: {N_CHK} Claude patikrino tekste („Nauja · patikrinta“), {N_UNC} vertino tik AI skaitytojai („Nauja · nepatikrinta“, jų antraštė – „Kas galimai negerai“); maždaug pusė nepatikrintųjų gali pasirodyti ne klaidos.</p>
<p><b>Rado abi paieškos.</b> Visi 908 įstatymai perskaityti du kartus, dviem atskiromis paieškomis. Žyma „rado abi paieškos“ reiškia, kad tą pačią klaidą toje pačioje vietoje nurodė abi – tai stipresnis įrodymas; be žymos radinį rado viena paieška arba įrankis.</p>
<p><b>Šakos priskirtos automatiškai</b> pagal įstatymo pavadinimo žodžius (kandidatams – pagal cituojamą įstatymą). Registre tokio skirstymo nėra, tad jis apytikslis; grupė „Kita“ – tai, ko žodžiai nepagavo.</p>
</div>
<div class="box">
<p><b>Poveikis</b> – mano vertinimas, kiek sugedusi vieta galėtų pakeisti kieno nors teises, pareigas ar institucijos veiksmus. Tai ne teisininko išvada.</p>
<p><b>Tikrumas</b> rodomas atskirai, žymomis po kiekvienu radiniu. „Patikrinta tekste“ reiškia, kad pats pažiūrėjau į dabartinį tekstą, registro duomenis arba oficialų ES aktą ir pamačiau, kad nurodytos vietos nėra, ji panaikinta, įstatymas nebegalioja arba data kita. „AI skaitytojai“ – kiek iš nepriklausomų AI skaitytojų, gavusių kortelę su tekstu, pasakė, kad tai klaida.</p>
<p>Nė vieno radinio dar nepatvirtino teisininkas ar Seimo kanceliarija. Pavadinimas veda į galiojančią suvestinę redakciją e-tar, kad galėtum pasitikrinti pats.</p>
</div>
<div class="box">
<p><b>Iš kur tekstai.</b> Visi tekstai – iš Teisės aktų registro (e-tar.lt). Skaitytos tuo metu galiojusios suvestinės redakcijos, parsiųstos nuo {fmin} iki {fmax}. Prie kiekvieno radinio parašyta, kuri redakcija skaityta, ir yra dvi nuorodos: „skaitytas tekstas“ – tiksliai ta redakcija, kurią skaitė įrankis; „dabartinė redakcija“ – tai, kas e-tar rodoma šiandien.</p>
<p><b>Kas yra redakcija.</b> Suvestinė redakcija – įstatymo tekstas su visais iki tos dienos padarytais pakeitimais. Radinys teisingas tai redakcijai, kuri nurodyta. Jei įstatymas po to pakeistas, klaidos gali nebebūti.</p>
<p><b>Kiti šaltiniai.</b> Ankstesnės redakcijos ir priimti keitimo įstatymai – taip pat iš e-tar; iš jų matyti, kada nuoroda sugedo ir kas ją įrašė. Kurie įstatymai nebegalioja ir kada jie priimti – iš Teisės aktų registro atvirų duomenų. ES aktų datos – iš EUR-Lex.</p>
<p><b>Kandidatų tekstai</b> – iš Teisės aktų registro atvirų duomenų kopijos (2026-12-15). Prie kiekvieno parodyta, kas akte parašyta, kas tuo adresu stovėjo įstatyme akto priėmimo dieną ir kas stovi dabar, su nuoroda į tą pačią redakciją e-tar. Raudonas kraštas reiškia, kad nuostatos toje redakcijoje nėra.</p>
</div>
</details>
<div class="controls">
<p class="lead" id="load">Kandidatų sąrašas kraunamas…</p>
<div class="flt" id="flt" role="group" aria-label="Rodyti"><b>Rodyti:</b><button type="button" data-f="all" class="on" aria-pressed="true">Visi radiniai ({N_ALL})</button><button type="button" data-f="new" aria-pressed="false">Tik nauji ({N_NEW})</button><button type="button" data-f="unc" aria-pressed="false">Nauji nepatikrinti ({N_UNC})</button><button type="button" data-f="old" aria-pressed="false">Kiti nepatikrinti ({N_OLD})</button></div>
<div class="tools"><input id="q" type="search" placeholder="Ieškoti: institucija, įstatymas, straipsnis…" aria-label="Ieškoti radiniuose"><button id="open" type="button">Išskleisti grupes</button><button id="shut" type="button">Suskleisti</button><span class="hits" id="hits"></span></div>
</div>
</header>
{"".join(body)}
<section id="laws">
<h2>Ištisai perskaityti įstatymai: visi pranešimai</h2>
<p class="lead">Visus 908 galiojančius pagrindinius įstatymus nuo pradžios iki galo du kartus, dviem atskiromis paieškomis, perskaitė AI skaitytojas (Haiku), ieškodamas bet kokių klaidų. Jis parašė {fmt(len(WLF_R))} pranešimų, kiekvieną perskaitė antras skaitytojas. Svarbiausius Claude patikrino tekste: {LAW_N["radiniai"]} iš jų jau yra tarp radinių aukščiau. Čia – visi kiti. Daugumos niekas, išskyrus AI, dar netikrino.</p>
<p class="lead">Pirmiausia – {fmt(sum(LAW_N[f"p{i_}"] for i_ in IMP_LT))} pranešimai, kurių galimą poveikį 2026-12-17 įvertino Haiku, nuo didžiausio iki mažiausio. Šis vertinimas dažnai per didelis, jo niekas netikrino. Kiti pranešimai, kurių poveikis nevertintas, – po jų.</p>
{"".join(f'<h4>Haiku poveikis: {IMP_LT[i_]} ({LAW_N[f"p{i_}"]})</h4>{LAW_HTML[f"p{i_}"]}' for i_ in IMP_LT)}
<h4>Claude pažiūrėjo į tekstą: tikėtina klaida, bet turi pasakyti teisininkas ({LAW_N["ranka"]})</h4>
{LAW_HTML["ranka"]}
<h4>Abu AI skaitytojai sako, kad klaida ({LAW_N["klaida"]})</h4>
{LAW_HTML["klaida"]}
<h4>Neaišku arba abejotina ({LAW_N["abejotina"]})</h4>
{LAW_HTML["abejotina"]}
</section>
<section id="review">
<h2>Reikia peržiūros: įstatymai</h2>
<p class="lead">Gali būti klaida, bet turi pažiūrėti žmogus. Pirma tos, kurias jau skaitė AI ir nesutarė arba abejojo. Nieko neištrinta: visos įrankio pažymėtos vietos yra čia, tarp radinių aukščiau arba žemiau esančiame sąraše.</p>
{LIST_HTML["perziureti"]}
<h4>Silpnas požymis: šių rūšių skaitytojai beveik nepatvirtino</h4>
{LIST_HTML["silpna"]}
<h3>Reikia peržiūros: poįstatyminiai aktai, kurių įrankis nepajėgė įvertinti</h3>
<p class="lead">Nuoroda atrodo sugedusi, bet įrankis negalėjo patikrinti, kas įstatyme buvo akto priėmimo dieną. Kiekvienas aktas išvardytas.</p>
{UNPLACED_HTML["perziureti"]}
<h4>Silpnas požymis: greičiausiai turėtas omenyje naujasis įstatymas</h4>
{UNPLACED_HTML["silpna"]}
<h4>Vienas klausimas teisininkui: ar akto pagrindas, dingęs po akto priėmimo, yra trūkumas?</h4>
{LIST_HTML["teisininkui"]}
</section>
<section id="aside">
<h2>Greičiausiai ne klaidos: įstatymai</h2>
<p class="lead">Prie kiekvienos vietos parašyta, kodėl. Jei priežastis atrodo neteisinga, vieta grąžinama į peržiūrą.</p>
{aside_html}
{LIST_HTML["tiketina_ne"]}
<h3>Greičiausiai ne klaidos: ištisai perskaityti įstatymai ({LAW_N["ne"]})</h3>
<p class="lead">Pranešimus atmetė antrasis AI skaitytojas arba Claude, pažiūrėjęs į tekstą.</p>
{LAW_HTML["ne"]}
<h3>Greičiausiai ne klaidos: poįstatyminiai aktai</h3>
{acts_aside_html()}
</section>
<section id="stat">
<h2>Tik suskaičiuota</h2>
<p class="lead">Poįstatyminių aktų patikros dalys, kurios į sąrašą nedėtos: arba tai greičiausiai ne trūkumas, arba įrankis negali pasakyti.</p>
<div class="tw"><table>
<tr><th>Kas</th><th class="r">Vietų</th><th>Pastaba</th></tr>
{stat_rows}
</table></div>
</section>
<section>
<h2>Ko šiame sąraše nėra</h2>
<ul class="plain">
<li><b>Išimta iš radinių 2026-12-17.</b> Šie radiniai pasirodė neteisingi arba yra iš nebegaliojančių įstatymų; kitų numeriai nepakeisti.<ul>{"".join(OFF_LIST)}</ul></li>
<li><b>Atmesta kaip ne klaidos.</b> 11 iš 25 tvirtų nematytos pusės radinių: 7 Azartinių lošimų įstatymo nuorodos į 6 straipsnio 1 dalies 3<sup>2</sup> punktą, po vieną Socialinės paramos mokiniams įstatyme ir Administracinių nusižengimų kodekse, 2 Pašarų įstatymo nuorodos į dar neįsigaliojusią dalį.</li>
<li><b>Atmesta šiandien tikrinant.</b> 5 Aplinkos apsaugos įstatymo nuorodos (15 ir 37 straipsniai): nurodytos dalys yra, tik sunumeruotos žodžiais. Finansinių priemonių rinkų įstatymo „30 straipsnio 21 dalis“ greičiausiai yra 2<sup>1</sup> dalis. Pensijų kaupimo įstatymo nuoroda veda į dar neįsigaliojusį straipsnį.</li>
<li><b>Atmesta iš papildomų patikrų.</b> Pasikartojantys žodžiai, kurie yra taisyklinga kalba („fondų fondų“, „asmens asmens kodas“); numerių sutapimai tarp Aukščiausiosios Tarybos ir Seimo aktų; skirtingų institucijų nutarimai tuo pačiu numeriu.</li>
<li><b>Dar niekieno neskaityta.</b> {UNREAD_TXT}</li>
<li><b>Nepatikrinta visai.</b> 1 460 cituojamų aktų, kurie minimi tik viename dokumente: jų datų nėra su kuo palyginti be oficialaus šaltinio.</li>
</ul>
<div class="tw"><table>
<tr><th>Klasė</th><th>Ką reiškia</th><th class="r">Įrankis pažymėjo</th><th class="r">Šiame puslapyje</th></tr>
{rows}{rows2}
</table></div>
<p class="lead">Skaičiai – iš trijų paleidimų (derinimo pusė, nematyta pusė, bandomasis finansų sektoriaus) ir papildomų patikrų. Vienas radinys puslapyje gali apimti kelias įrankio pažymėtas nuorodas.</p>
</section>
</main>
{SITE.FOOTER}
<script>
(function () {{
  var q = document.getElementById("q"), hits = document.getElementById("hits");
  var groups = Array.prototype.slice.call(document.querySelectorAll("details.br, details.kind, .sub"));
  var items = null, texts = null, timer = null, load = document.getElementById("load");
  fetch("radiniai-kandidatai.json").then(function (r) {{ if (!r.ok) throw new Error(r.status); return r.json(); }}).then(function (rows) {{
    var by = {{}};
    rows.forEach(function (r) {{ (by[r.g] = by[r.g] || []).push(r.h); }});
    Object.keys(by).forEach(function (g) {{
      var el = document.getElementById(g);
      if (el) el.insertAdjacentHTML("beforeend", by[g].join(""));
    }});
    items = texts = null;
    load.textContent = "Įkelta kandidatų ir kitų sąrašo įrašų: " + rows.length + ". Grupės suskleistos – spausk šakos pavadinimą.";
    if (q.value.trim() || filt !== "all") run();
  }}).catch(function () {{
    load.textContent = "Kandidatų sąrašo įkelti nepavyko; matomi tik radiniai. Skaičiai grupių antraštėse lieka teisingi.";
  }});
  var filt = "all", fbs = Array.prototype.slice.call(document.querySelectorAll("#flt button"));
  var HASH = {{ "#nauji": "new", "#nauji-nepatikrinti": "unc", "#kiti-nepatikrinti": "old" }}, BACK = {{ "new": "#nauji", "unc": "#nauji-nepatikrinti", "old": "#kiti-nepatikrinti" }};
  function setF(f, write) {{
    filt = f;
    fbs.forEach(function (b) {{ var on = b.getAttribute("data-f") === f; b.classList.toggle("on", on); b.setAttribute("aria-pressed", on ? "true" : "false"); }});
    if (write) history.replaceState(null, "", f === "all" ? location.pathname + location.search : BACK[f]);
    run();
  }}
  fbs.forEach(function (b) {{ b.addEventListener("click", function () {{ setF(b.getAttribute("data-f"), true); }}); }});
  window.addEventListener("hashchange", function () {{ if (HASH[location.hash]) setF(HASH[location.hash], false); }});
  function run() {{
    var s = q.value.trim().toLowerCase();
    if (!items) items = Array.prototype.slice.call(document.querySelectorAll(".item"));
    if (!texts) texts = items.map(function (el) {{ return el.textContent.toLowerCase(); }});
    var n = 0;
    items.forEach(function (el, i) {{
      var nw = el.getAttribute("data-new");
      var ok = (!s || texts[i].indexOf(s) >= 0) && (filt === "all" || (filt === "old" ? el.hasAttribute("data-u") : (nw && (filt === "new" || nw === "u"))));
      el.classList.toggle("hide", !ok);
      if (ok) n++;
    }});
    groups.forEach(function (g) {{
      var any = g.querySelector(".item:not(.hide)");
      g.classList.toggle("hide", !any);
      if ((s || (filt !== "all" && filt !== "old")) && any && g.tagName === "DETAILS") g.open = true;
    }});
    document.querySelectorAll("main > section").forEach(function (sec) {{
      sec.classList.toggle("hide", filt !== "all" && !sec.querySelector(".item:not(.hide)"));
    }});
    document.querySelectorAll(".nav a").forEach(function (a) {{
      var sec = document.querySelector(a.getAttribute("href"));
      a.classList.toggle("hide", !!sec && sec.classList.contains("hide"));
    }});
    hits.textContent = s || filt !== "all" ? "rodoma: " + n : "";
  }}
  q.addEventListener("input", function () {{ clearTimeout(timer); timer = setTimeout(run, 180); }});
  if (HASH[location.hash]) setF(HASH[location.hash], false);
  var packs = {{}};
  function pack(k) {{
    if (!packs[k]) packs[k] = fetch("tekstai/" + k + ".json").then(function (r) {{ if (!r.ok) throw new Error(r.status); return r.json(); }}).then(function (o) {{
      var b = Uint8Array.from(atob(o.gz), function (c) {{ return c.charCodeAt(0); }});
      return new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream("gzip"))).json();
    }});
    return packs[k];
  }}
  document.addEventListener("toggle", function (e) {{
    var d = e.target, t = d.getAttribute && d.getAttribute("data-t");
    if (!d.open || t === null || t === undefined || t === "" || d.querySelector(".full")) return;
    var box = document.createElement("div");
    box.className = "full"; box.textContent = "Keliamas visas tekstas…";
    d.insertBefore(box, d.querySelector("dl"));
    pack(Math.floor(t / 100)).then(function (a) {{ box.innerHTML = a[t % 100]; }}).catch(function () {{ box.remove(); delete packs[Math.floor(t / 100)]; }});
  }}, true);
  document.addEventListener("click", function (e) {{
    var b = e.target.closest ? e.target.closest(".gap") : null;
    if (b) b.parentNode.classList.add("open");
  }});
  document.getElementById("open").addEventListener("click", function () {{
    document.querySelectorAll("details.br, details.kind").forEach(function (d) {{ d.open = true; }});
  }});
  document.getElementById("shut").addEventListener("click", function () {{
    document.querySelectorAll("details.br, details.cand").forEach(function (d) {{ d.open = false; }});
  }});
}})();
</script>
</body>
</html>
"""
MAIL = re.compile(r"[\w.+-]+@(?:<[^>]+>)*[\w-]+(?:\.(?:<[^>]+>)*[\w-]+)+")  # addresses quoted from acts may belong to a person
n_mail = len(MAIL.findall(PAGE)) + sum(len(MAIL.findall(r["h"])) for r in CAND_OUT + LIST_OUT)
PAGE = MAIL.sub("[el. paštas]", PAGE)
for r in CAND_OUT + LIST_OUT:
    r["h"] = MAIL.sub("[el. paštas]", r["h"])
n_mail += sum(len(MAIL.findall(h_)) for h_ in LATER)
LATER = [MAIL.sub("[el. paštas]", h_) for h_ in LATER]
print("e-mail addresses removed:", n_mail)
import base64, gzip, shutil
shutil.rmtree("docs/tekstai", ignore_errors=True)
os.makedirs("docs/tekstai")
for k_ in range(0, len(LATER), 100):  # squeezed, because neighbouring entries repeat the same articles
    with open(f"docs/tekstai/{k_ // 100}.json", "w", encoding="ascii") as fh:
        json.dump(dict(gz=base64.b64encode(gzip.compress(json.dumps(LATER[k_:k_ + 100], ensure_ascii=False).encode("utf-8"), 9, mtime=0)).decode()), fh)
print("whole texts of the lists:", len(LATER), "in", len(os.listdir("docs/tekstai")), "files,", round(sum(os.path.getsize("docs/tekstai/" + f_) for f_ in os.listdir("docs/tekstai")) / 1e6, 1), "MB")
open("out/site/radiniai-full.html", "w", encoding="utf-8", newline="\n").write(PAGE)
with open("out/site/radiniai-full.json", "w", encoding="utf-8", newline="\n") as fh:  # one array, one record per line
    fh.write("[\n" + ",\n".join(json.dumps(r, ensure_ascii=False) for r in CAND_OUT + LIST_OUT) + "\n]\n")
print("law lists", {g: len(v) for g, v in LISTS.items()}, "| moved out of the numbered list:", [e["ids"] for e, _ in PUT_ASIDE])
print("candidates", dict(n_cand), "| page", round(len(PAGE.encode("utf-8")) / 1e6, 2), "MB")
print("entries", n, {lv: len(cards[lv]) for lv in cards}, "| findings used", len(used), "| votes for", len(VOTES), "ids | S1 groups", len(groups))
print("cards without the whole article:", len(NO_TEXT), NO_TEXT[:40])
if missing: print("MISSING id prefixes:", missing)
os.makedirs("out/v12/page", exist_ok=True)
json.dump(RULES_BY_NUM, open("out/v12/page/rules-by-entry.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print("rules fired in numbered entries:", dict(collections.Counter(r_ for v_ in RULES_BY_NUM.values() for r_ in v_["rules"])), "| in the long lists:", dict(LATER_RULES))

print("new entries placed:", dict(collections.Counter((i["new"], lv) for lv in cards for i in cards[lv] if i.get("new"))))
json.dump([dict(id=t[0], law=t[1], place=t[2], trouble=t[3]) for t in NEW_TROUBLE], open("out/v12/page/new-trouble.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("new entries with trouble:", len(NEW_TROUBLE))

"""Branch and sub-branch of law by the title of a law (not part of the frozen tool).

The register copy has no subject classification, so this is a keyword list of my own:
first match wins, the order matters. Approximate; a lawyer should correct it.

    python -I ops/branches.py            # coverage over data/titles.csv
"""
import collections
import csv
import os
import sys

RULES = [
    # (šaka, pošakis, keywords in the lower-cased title)
    ("Baudžiamoji teisė", "Baudžiamasis kodeksas ir procesas", ["baudžiamojo kodekso", "baudžiamojo proceso", "baudžiamosiose bylose"]),
    ("Baudžiamoji teisė", "Bausmių vykdymas", ["bausmių vykdymo", "suėmimo", "probacij"]),
    ("Baudžiamoji teisė", "Teisėsaugos institucijos", ["policij", "kriminalinės žvalgybos", "operatyvinės veiklos", "specialiųjų tyrimų",
                                                    "finansinių nusikaltimų", "valstybės saugumo departament", "žvalgyb", "poligraf"]),
    ("Administracinė teisė", "Administracinė atsakomybė", ["administracinių nusižengimų", "administracinių teisės pažeidimų"]),
    ("Konstitucinė teisė ir valstybės valdymas", "Rinkimai, referendumai, peticijos", ["rinkim", "referendum", "peticij", "politinių kampanij", "politinių partij"]),
    ("Konstitucinė teisė ir valstybės valdymas", "Teismai ir teisinės profesijos", ["teismų", "konstitucinio teismo", "prokuratūr", "advokatūr",
                                                                                   "notariat", "antstoli", "mediacij", "teisinės pagalbos"]),
    ("Konstitucinė teisė ir valstybės valdymas", "Pilietybė ir migracija", ["pilietyb", "užsieniečių", "migracij"]),
    ("Konstitucinė teisė ir valstybės valdymas", "Valstybės tarnyba", ["valstybės tarnyb", "valstybės politikų", "pareigūnų", "vidaus tarnybos",
                                                                      "diplomatinės tarnybos", "karjeros", "valdininkų"]),
    ("Konstitucinė teisė ir valstybės valdymas", "Seimas, Prezidentas, Vyriausybė", ["seimo", "prezident", "vyriausybės įstatym", "valstybės kontrol",
                                                                                    "statut", "konstitucij", "ordinų", "įstatymų leidybos iniciatyv", "teisės aktų skelbimo",
                                                                                    "norminių aktų rengimo"]),
    ("Finansų teisė", "Valstybės ir savivaldybių turtas", ["turto valdymo", "privatizavim", "centralizuotai valdomo", "valstybės ir savivaldybės įmonių",
                                                           "valstybės ir savivaldybių įmonių", "turto fondo", "turto ir verslo vertinimo"]),
    ("Finansų teisė", "Biudžetas", ["biudžeto sandaros", "biudžetinių įstaigų", "biudžet", "fiskalinės", "valstybės skolos", "valstybės iždo"]),
    ("Vietos savivalda", "Vietos savivalda", ["vietos savivald", "savivaldybių", "savivaldybės", "administracinių vienetų", "seniūn"]),
    ("Administracinė teisė", "Korupcijos prevencija ir skaidrumas", ["korupcij", "viešųjų ir privačių interesų", "lobistin", "pranešėjų apsaug"]),
    ("Finansų teisė", "Viešieji pirkimai", ["pirkimų", "koncesij"]),
    ("Finansų teisė", "Apskaita ir auditas", ["atskaitomyb", "apskait", "audito", "finansinės atskaitomybės"]),
    ("Sveikata", "Sveikatos draudimas", ["sveikatos draudimo"]),
    ("Darbo ir socialinė teisė", "Socialinis draudimas ir pensijos", ["socialinio draudimo", "pensij", "ligos ir motinystės", "nelaimingų atsitikimų darbe"]),
    ("Finansų teisė", "Mokesčiai ir muitai", ["mokesč", "akciz", "pridėtinės vertės", "pelno", "gyventojų pajamų", "muitin", "rinkliav", "muit", "pajamų deklaravimo"]),
    ("Finansų teisė", "Bankai ir finansų rinkos", ["bank", "finansų įstaig", "finansinių priemonių", "vertybinių popierių", "draudimo", "kredito",
                                                   "mokėjim", "pinigų plovimo", "kolektyvinio investavimo", "investicij", "finansų rink",
                                                   "elektroninių pinigų", "indėlių"]),
    ("Darbo ir socialinė teisė", "Darbo santykiai", ["darbo kodekso", "darbo sutarties", "užimtum", "darbuotojų saugos", "profesinių sąjung",
                                                    "darbo apmokėjimo", "darbo taryb", "darbo ginč", "garantijų komandiruot", "bedarbių"]),
    ("Darbo ir socialinė teisė", "Socialinė parama ir paslaugos", ["socialinių paslaugų", "išmok", "socialinės paramos", "neįgal", "šeimos", "vaik",
                                                                  "globos", "socialinės apsaugos", "jaunimo", "lygių galimybių", "smurto"]),
    ("Civilinė ir verslo teisė", "Civilinis kodeksas ir procesas", ["civilinio kodekso", "civilinio proceso", "arbitraž"]),
    ("Civilinė ir verslo teisė", "Įmonės ir kiti juridiniai asmenys", ["akcinių bendrovių", "įmonių", "viešųjų įstaigų", "asociacij", "labdaros",
                                                                      "fondų", "kooperatin", "nemokum", "bankrot", "restruktūrizav", "bendrij",
                                                                      "juridinių asmenų", "smulkiojo ir vidutinio", "visuomeninių organizacij"]),
    ("Civilinė ir verslo teisė", "Konkurencija, vartotojai, prekyba", ["konkurencij", "vartotoj", "reklam", "produktų saug", "atitikties įvertinim",
                                                                      "metrologij", "prekyb", "turizm", "paslaugų įstatym", "antidemping",
                                                                      "protekcin", "valstybės pagalbos"]),
    ("Civilinė ir verslo teisė", "Intelektinė nuosavybė", ["autorių teisių", "patentų", "prekių ženklų", "dizaino"]),
    ("Ūkio šakos", "Žemės ūkis, maistas, veterinarija", ["žemės ūkio", "maisto", "veterinar", "augal", "pašar", "gyvūn", "kaimo plėtr", "sėkl", "cukraus"]),
    ("Aplinka, žemė, statyba", "Žemė ir teritorijų planavimas", ["žemės", "teritorijų planavimo", "kadastr", "geodezij", "specialiųjų žemės", "nuosavybės teisių"]),
    ("Švietimas, mokslas, kultūra, sportas", "Kultūra ir paveldas", ["kultūros paveld", "kultūros", "bibliotek", "muziej", "archyv", "kalbos",
                                                                    "kino", "meno", "tautinio paveldo"]),
    ("Aplinka, žemė, statyba", "Statyba ir būstas", ["statyb", "būst", "daugiabuči", "architektūr", "nekilnojamojo turto"]),
    ("Aplinka, žemė, statyba", "Aplinkos apsauga ir gamtos ištekliai", ["aplinkos", "atliek", "mišk", "saugomų teritorij", "medžiokl", "žuvinink",
                                                                        "žvejyb", "vandens", "klimato", "taršos", "gyvūnijos", "augalijos",
                                                                        "žemės gelmių", "pakuoč", "cheminių"]),
    ("Ūkio šakos", "Energetika", ["energetik", "energij", "elektros", "šilumos", "dujų", "atsinaujinanči", "branduolin", "naftos", "degalų"]),
    ("Ūkio šakos", "Transportas", ["transporto", "kelių", "aviacij", "geležinkel", "saugaus eismo", "jūr", "laivyb", "uost", "motorinių"]),
    ("Ūkio šakos", "Alkoholis, tabakas, lošimai", ["alkoholio", "tabako", "azartinių lošimų", "loterij"]),
    ("Sveikata", "Sveikatos priežiūra", ["sveikatos", "farmacij", "vaistų", "pacient", "psichikos", "transplantacij", "medicinos", "slaugos",
                                         "užkrečiamųjų", "narkotin", "odontolog", "pagalbinio apvaisinimo", "biomedicin"]),
    ("Švietimas, mokslas, kultūra, sportas", "Švietimas ir mokslas", ["švietimo", "mokslo ir studijų", "profesinio mokymo", "aukštojo mokslo",
                                                                     "universitet", "mokslo", "studij", "neformaliojo"]),
    ("Švietimas, mokslas, kultūra, sportas", "Sportas", ["sporto", "kūno kultūros"]),
    ("Administracinė teisė", "Informacija, duomenys, ryšiai", ["asmens duomenų", "informacinių išteklių", "teisės gauti informaciją", "kibernetin",
                                                              "elektroninių ryšių", "telekomunikacij", "visuomenės informavimo", "registr",
                                                              "nepilnamečių apsaugos nuo neigiamo", "pašto", "elektroninės atpažinties",
                                                              "valstybės ir tarnybos paslapč", "dokumentų ir archyvų", "statistik", "spaudos"]),
    ("Krašto apsauga ir viešasis saugumas", "Krašto apsauga ir viešasis saugumas", ["krašto apsaugos", "karo", "kariuomen", "karinės", "karių",
                                                                                    "mobilizacij", "nepaprastosios padėties", "valstybės sienos",
                                                                                    "civilinės saugos", "priešgaisrin", "ginklų", "nacionalinio saugumo",
                                                                                    "šaulių", "krizių", "asmens ir turto saugos", "viešojo saugumo"]),
    ("Administracinė teisė", "Viešasis administravimas", ["viešojo administravimo", "teisėkūros", "administracinių bylų", "ikiteisminio",
                                                         "licencij", "priežiūr", "strateginio valdymo", "regioninės plėtros", "valstybės įmon", "apskrit"]),
]
OTHER = ("Kita", "Nepriskirta")
ORDER = ["Konstitucinė teisė ir valstybės valdymas", "Vietos savivalda", "Administracinė teisė", "Baudžiamoji teisė", "Civilinė ir verslo teisė",
         "Darbo ir socialinė teisė", "Finansų teisė", "Sveikata", "Švietimas, mokslas, kultūra, sportas", "Aplinka, žemė, statyba",
         "Ūkio šakos", "Krašto apsauga ir viešasis saugumas", "Kita"]


def branch(title):
    t = (title or "").lower()
    for b, s, keys in RULES:
        if any(k in t for k in keys):
            return b, s
    return OTHER


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    here = os.path.dirname(os.path.abspath(__file__))
    c, rest = collections.Counter(), []
    for r in csv.DictReader(open(os.path.join(here, "..", "data", "titles.csv"), encoding="utf-8")):
        b = branch(r["title"])
        c[b] += 1
        if b == OTHER:
            rest.append(r["title"])
    for (b, s), n in sorted(c.items(), key=lambda kv: (ORDER.index(kv[0][0]), kv[0][1])):
        print(f"{n:5d}  {b} / {s}")
    print("\nnot assigned, sample:")
    for t in rest[:40]:
        print("  ", t[:110])

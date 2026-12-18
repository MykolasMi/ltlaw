# Reader instructions

A tool looked for formal errors in Lithuanian laws. Below are articles of laws; under each, one or more places ("### id") where
the tool thinks something is wrong. You decide whether it is right. The tool is often wrong. Use only the text given here; no web, no other files.

How the text is given: the citing article comes first, whole (of a very long article, the part in question is whole and the other lines
are shortened, marked […]). The line in question is marked ">>>" and the reference [[like this]]. Then comes the article that is cited,
whole, as it stands today. For moved text you also get both places as they stood in the older edition. "Neteko galios" = repealed.
Paragraphs may be unnumbered: then "the third part" is the third paragraph. We have put a counter (¶1, ¶2 ...) in front of such paragraphs;
the counter is ours, not the law's, and can be off by one where a paragraph is split.

READ THE WHOLE ARTICLE BEFORE YOU ANSWER. In particular:
- Is the reference one item of a list that goes through parts 1, 2, 3, 4 ... in order? Then compare every item with the part it names: if the
  other items fit today's numbering, this one fits too.
- Does what stands at the cited place today make sense in the citing sentence? If yes, the reference may be right even if the numbering changed.
- Was the citing provision itself rewritten after the numbering changed? Then its author probably used the new numbers.
- Is the old or repealed law named on purpose (past periods, transition, "until", "adopted under", a title of an act)?

For every place answer:
fact   - yes / no / unclear: is what the tool says about the text true?
defect - yes / no / unclear: is it an error that should be corrected in the law?
quote  - the words of the law (at most 15, copied exactly, in Lithuanian) that decided it. No quote, no "yes".
why    - at most 25 words in English.
more   - what text you would still need to be sure, or "" if nothing.
Say "unclear" when the text does not settle it. A wrong "yes" and a wrong "no" are equally bad.

Output: one JSON object per line, one line per place, in order, nothing else in the file:
{"id": "0123456789ab", "fact": "yes", "defect": "no", "quote": "...", "why": "...", "more": ""}

---

## Lietuvos Respublikos kelių įstatymas
Citing article, whole:
5 straipsnis. Kelių plėtros politika, strategija ir jų įgyvendinimas
1. Kelių priežiūros ir plėtros valstybės politikos kryptis nustato Seimas priimdamas įstatymus.
2. Susisiekimo ministerija formuoja kelių priežiūros ir plėtros valstybės politiką, organizuoja, koordinuoja ir kontroliuoja jos įgyvendinimą, tvirtina valstybinės reikšmės kelių plėtros, modernizavimo ir veiklos užtikrinimo pažangos priemones, Lietuvos kelių projektavimo normatyvinius dokumentus, nustato prisijungimo prie valstybinės reikšmės kelių tvarką ir sąlygas.
3. Valstybinės reikšmės kelių valdytojas organizuoja ir koordinuoja valstybinės reikšmės kelių atkūrimą, priežiūrą ir plėtrą, taip pat:
1) atlieka valstybinės reikšmės kelių projektavimo, tiesimo, statybos, rekonstravimo, taisymo (remonto) ir priežiūros darbų užsakovo funkcijas;
2) atlieka valstybinės reikšmės kelių būklės ir eismo tyrimus;
3) tvarko ir analizuoja duomenis apie valstybinės reikšmės kelius;
4) teikia Susisiekimo ministerijai pasiūlymus dėl valstybinės reikšmės kelių tinklo plėtros, modernizavimo ir priežiūros užtikrinimo pažangos priemonių rengimo;
5) atlieka planuojamų valstybinės reikšmės kelių tiesimo, statybos ir rekonstrukcijos projektų analizę, Lietuvos Respublikos Vyriausybės nustatytais atvejais ir jos nustatyta tvarka atlieka šių projektų sąnaudų ir naudos analizę ir pasirenka geriausią projekto įgyvendinimo galimybę, ir šio pasirinkimo rezultatus paskelbia savo interneto svetainėje;
6) atlieka valstybinės reikšmės kelių projektavimo, tiesimo, statybos, rekonstravimo, taisymo (remonto) ir priežiūros darbų, kurie finansuojami valstybės biudžeto lėšomis ar iš kitų finansavimo šaltinių, kokybės vertinimą, kokybės kontrolinius patikrinimus ir techninę, ekonominę ir aplinkos apsaugos stebėseną;
7) skaidriomis ir nediskriminacinėmis sąlygomis, vadovaudamasi Elektroninių ryšių įstatymo 45 straipsniu (išskyrus 45 straipsnio 5 dalies nuostatą, kad Lietuvos Respublikos ryšių reguliavimo tarnyba, nagrinėdama tarp infrastruktūros naudotojo ir infrastruktūros valdytojo kilusį ginčą, turi teisę nustatyti užmokesčio už naudojimąsi elektroninių ryšių infrastruktūra ir (arba) tinkamos paskirties fizine infrastruktūra dydį), suteikia operatoriams, siekiantiems užtikrinti ryšį, reikalingą eismo dalyvių įrenginiams, transporto sistemoms ir transporto priemonėms veikti, bendrai naudotis valstybinės reikšmės kelių valdytojo patikėjimo teise valdomais, naudojamais ir disponuojamais ryšių bokštais, esančiais valstybinės reikšmės keliuose, (toliau – ryšių bokštų bendras naudojimas). Sutartyje dėl ryšių bokštų bendro naudojimo turi būti numatytas ne ilgesnis kaip 10 metų sutarties galiojimo terminas, kuris gali būti pratęsiamas tam pačiam laikotarpiui neribotą kartų skaičių, užmokesčio dydis, jo mokėjimo ir peržiūros tvarka, 0,05 procento dydžio delspinigiai nuo laiku operatoriaus nesumokėtos sumos už kiekvieną uždelstą kalendorinę dieną, operatoriaus atsakomybė už netinkamą sutarties įsipareigojimų vykdymą, sutarties nutraukimo atvejai ir tvarka. Užmokestis, kurį moka operatoriai už ryšių bokštų bendrą naudojimą, yra apskaičiuojamas susisiekimo ministro nustatyta tvarka ir turi būti pagrįstas patirtomis ryšių bokštų įrengimo, eksploatavimo sąnaudomis ir protingumo kriterijų atitinkančia investicijų grąža. Lėšos, gautos už ryšių bokštų bendrą naudojimą, yra valstybinės reikšmės kelių valdytojo pajamos. Šios lėšos naudojamos ryšių bokštams statyti ir jiems funkcionuoti reikalingiems elektros, ryšių linijų įvadams įrengti skirtai paskolai grąžinti ir palūkanoms mokėti, taip pat ryšių bokštų ir jiems funkcionuoti reikalingų elektros, ryšių linijų įvadų eksploatavimo sąnaudoms ir kitoms su šio turto eksploatavimu, naudojimu ir priežiūra susijusioms sąnaudoms padengti.
4. Vietinės reikšmės kelių projektavimo, tiesimo, statybos, rekonstravimo, taisymo (remonto) ir priežiūros užsakovo funkcijas vykdo jų savininkai ir (ar) valdytojai.
5. Neteko galios nuo 2020-09-01
6. Kelių projektavimo, tiesimo, statybos, rekonstravimo ir taisymo (remonto) darbai vykdomi Viešųjų pirkimų įstatymo ir kitų teisės aktų nustatyta tvarka. Keliai gali būti tiesiami ar rekonstruojami koncesiniais pagrindais.
7. Gatvių, kurios nėra valstybinės reikšmės kelių tąsa, projektavimo, tiesimo, rekonstravimo, taisymo (remonto) ir priežiūros darbus organizuoja ir užsakovo funkcijas atlieka savivaldybės. Gatvių, kurios yra valstybinės reikšmės kelių tąsa, projektavimo, tiesimo, rekonstravimo, taisymo (remonto) ir priežiūros darbų tvarką nustato Vyriausybė.
>>> 8. Geležinkelių pervažų įrengimą ir priežiūrą reglamentuoja Geležinkelio transporto kodeksas.

### 6d232efccf81
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2004-05-01: Lietuvos Respublikos geležinkelio transporto kodeksas
Register: the cited law is not in force since 2004-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos geležinkelio transporto kodeksas; būsena – negalioja; priimtas 1996-06-04; įsigaliojo 1996-06-22; nebegalioja nuo 2004-05-01 (https://e-tar.lt/portal/lt/legalAct/TAR.179AB2FCFD5D). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos kelių įstatymas

---

## Lietuvos Respublikos turto arešto aktų registro įstatymas
Citing article, whole:
13 straipsnis. Turto arešto aktų registro duomenų perdavimas
1. Turto arešto aktų registro duomenų perdavimo tvarka nustatyta Turto arešto aktų registro nuostatuose.
>>> 2. Turto arešto aktų registro duomenys teikiami už atlyginimą, kurio dydis nustatomas Lietuvos Respublikos Vyriausybės nustatyta tvarka. Neatlygintinai turto arešto aktų registro duomenys teikiami Lietuvos Respublikos valstybės registrų įstatyme ir Turto arešto aktų registro nuostatuose nustatytais atvejais, taip pat viešojo administravimo subjektams – jų tiesioginėms funkcijoms atlikti.

### 4dba8e12cc9c
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2012-01-01: Lietuvos Respublikos valstybės registrų įstatymas
Register: the cited law is not in force since 2012-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos valstybės registrų įstatymas; būsena – negalioja; priimtas 1996-08-13; įsigaliojo 1996-09-13; nebegalioja nuo 2012-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.65532A74E296). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos turto arešto aktų registro įstatymas

---

## Lietuvos Respublikos kolektyvinio investavimo subjektų įstatymas
Citing article, whole:
>>> 30 straipsnis. Neteko galios nuo 2022-01-01
¶1 Straipsnio naikinimas:

### 542fb7d1039a
Tool says: the text of the article changed but the notes name no amending act for it.
Details: 30 str. tekstas redakcijoje nuo 2022-01-01 skiriasi nuo ankstesnės (2021-12-29), bet pastabose nenurodytas joks naujas keičiantis aktas
Edition from 2021-12-29: Pagrindinės informacijos investuotojams dokumentas 1. Pagrindinės informacijos investuotojams dokumente turi būti aiškiai nurodyti žodžiai „pagrindinė informacija investuotojams“ ir pateikiama visa investuotojams reikalinga informacija apie esmines kolektyvinio investavimo subjekto savybes, kurios pagrindu jie galėtų suprasti jiems siūlomo kolektyvinio investavimo subjekto esmę bei jam būdingą riziką ir galėtų priimti pagrįstus investicinius sprendimus. 2. Siekiant, kad informaciją būtų galima palyginti, pagrindinės informacijos investuotojams dokumentas turi būti parengtas laikantis Europos K
Edition from 2022-01-01: Neteko galios nuo 2022-01-01
Adopted / register number of the citing law: Lietuvos Respublikos kolektyvinio investavimo subjektų įstatymas

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
75 straipsnis. Sesijų, išskyrus pirmąją, rengimą organizuoja
¶1 Seimo Pirmininkas. Jis kartu su Seimo kancleriu parengia sesijos
¶2 darbų programos bei pirmosios savaitės posėdžių darbotvarkės
¶3 projektus. Šiuos projektus Seimo nariai gali gauti posėdžių
¶4 sekretoriate ne vėliau kaip likus 2 darbo dienoms iki sesijos
¶5 pradžios. Sesijos darbų programos projekte nurodoma, kokie Seimo
¶6 komitetai yra atsakingi už į programą įtrauktus klausimus, kada
¶7 numatoma pateikti klausimą Seimo posėdyje. Darbų programos
¶8 projektas perduodamas Vyriausybei ir Respublikos Prezidentui.
¶9 Sesijos darbų programos projektą apsvarsto Seniūnų sueiga,
¶10 gavusi raštiškus Vyriausybės ir Respublikos Prezidento
¶11 pasiūlymus. Ji gali projekte daryti pataisas ir papildymus šio
>>> ¶12 statuto [[24 straipsnio ketvirtojoje dalyje]] nustatyta tvarka.
¶13 Projektas su Seniūnų sueigos pataisomis bei papildymais, taip pat
¶14 su patariamosiomis išvadomis ir rekomendacijomis pateikiamas
¶15 svarstyti Seimui.
¶16 Pirmojoje po rinkimų sesijoje darbų programą Seimas
¶17 paprastai svarsto ir tvirtina tuo metu, kaip nurodyta šio
¶18 statuto 68 straipsnyje. Kitos sesijos pradedamos darbų programos
¶19 aptarimu ir tvirtinimu. Darbų programą Seimas vėliau gali
¶20 tikslinti šio statuto numatyta tvarka.
¶21 Atskiri sesijos darbų programos punktai Seime aptariami
¶22 ir dėl jų balsuojama ta pačia tvarka kaip įstatymų priėmimo
¶23 metu jų straipsniai. Dėl balsavimo motyvų šiuo atveju gali
¶24 pasisakyti "už" ir "prieš" po vieną Seimo narį.

Cited law (Lietuvos Respublikos Seimo statutas): there is no heading „24 straipsnis“ in the law today.
Straipsnio „24 straipsnis“ antraštės puslapyje NĖRA. Gretimi rasti straipsniai: - (iš viso antraščių: 59).

### 10138dd12b4a
Tool says: the cited place does not exist in the same law.
Details: „24 straipsnio ketvirtojoje dalyje“ → Lietuvos Respublikos Seimo statutas 24
Reference: „24 straipsnio ketvirtojoje dalyje“ at 75 str. 2 d.
COMPLETE list of the article numbers printed on the official page of the cited law (59), read to the end; 24 is not among them: 66, 67, 68, 69, 70, 72, 73, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 96, 97, 99, 100, 101, 103, 104, 105, 106, 108, 109, 110, 111, 112, 113, 114, 122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 134, 136, 137, 138, 139
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

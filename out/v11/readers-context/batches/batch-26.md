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

## Lietuvos Respublikos aplinkos apsaugos įstatymas
Citing article, whole:
37 straipsnis. Pareigūnai, turintys teisę tirti juridinių asmenų padarytus pažeidimus, surašyti juridinių asmenų padarytų pažeidimų protokolus ir nagrinėti bylas dėl ekonominių sankcijų skyrimo
¶1 Juridinių asmenų padarytus pažeidimus tiria, juridinių asmenų padarytų pažeidimų protokolus surašo ir bylas dėl ekonominių sankcijų skyrimo nagrinėja:
1) vyriausieji valstybiniai aplinkos apsaugos inspektoriai – dėl šio įstatymo 55–58 straipsniuose, 58^1 straipsnyje (dėl dažų, lakų, transporto priemonių pakartotinės apdailos produktų naudojimo Lietuvos Respublikos teritorijoje), 59–109 straipsniuose, 109^1 straipsnio pirmojoje, antrojoje, trečiojoje, ketvirtojoje, penktojoje, šeštojoje, septintojoje, devintojoje dalyse, 110, 110^1 straipsniuose, 110^3 straipsnio pirmojoje dalyje, 110^4–128 straipsniuose numatytų pažeidimų;
2) neteko galios nuo 2021-07-01;
3) neteko galios nuo 2021-07-01;
4) Lietuvos geologijos tarnybos prie Aplinkos ministerijos įgalioti valstybės tarnautojai – dėl šio įstatymo 113 ir 115^ straipsniuose numatytų pažeidimų;
>>> 5) Lietuvos transporto saugos administracijos įgalioti pareigūnai, kitų valstybinę kelių transporto kontrolę atliekančių viešojo administravimo subjektų įgalioti pareigūnai – dėl šio įstatymo 90 straipsnio 1, 2, 5, 6 dalyse, [[91 straipsnio 1, 2, 6, 7 dalyse]] numatytų pažeidimų, padarytų keliuose ir kelių apsaugos zonose;
6) Muitinės departamento prie Lietuvos Respublikos finansų ministerijos įgalioti muitinės pareigūnai – dėl šio įstatymo 58^1 straipsnyje (dėl dažų, lakų, transporto priemonių pakartotinės apdailos produktų tiekimo Lietuvos Respublikos rinkai), 78 straipsnio pirmojoje, antrojoje, trečiojoje, ketvirtojoje, penktojoje, šeštojoje, septintojoje, aštuntojoje, devintojoje dalyse (dėl atliekų įvežimo, importo į Lietuvos Respublikos teritoriją, išvežimo ar eksporto iš Lietuvos Respublikos teritorijos ar vežimo tranzitu per Lietuvos Respublikos teritoriją), 79 straipsnio pirmojoje, antrojoje, trečiojoje, ketvirtojoje, šeštojoje, septintojoje, aštuntojoje dalyse (dėl atliekų įvežimo, importo į Lietuvos Respublikos teritoriją, išvežimo ar eksporto iš Lietuvos Respublikos teritorijos ar vežimo tranzitu per Lietuvos Respublikos teritoriją), 87 straipsnyje, 95 straipsnyje (dėl įvežimo į Lietuvos Respublikos teritoriją), 98 straipsnyje (dėl įvežimo į Lietuvos Respublikos teritoriją), 100 straipsnyje (dėl įvežimo į Lietuvos Respublikos teritoriją), 101 straipsnyje (dėl įvežimo į Lietuvos Respublikos teritoriją), 109 straipsnio aštuntojoje dalyje, 109^1 straipsnio pirmojoje, antrojoje, devintojoje dalyse, 110 straipsnio ketvirtojoje, aštuntojoje, devintojoje dalyse, 110^1 straipsnio septintojoje, vienuoliktojoje, dvyliktojoje dalyse, 110^3 straipsnio antrojoje dalyje, 122^1 straipsnio pirmojoje, antrojoje dalyse, 122^2 straipsnio pirmojoje, antrojoje dalyse, 122^3 straipsnio pirmojoje, antrojoje dalyse, 122^4 straipsnio trečiojoje, ketvirtojoje dalyse, 122^6 straipsnio pirmojoje, antrojoje dalyse numatytų pažeidimų;
7) Valstybinės vartotojų teisių apsaugos tarnybos įgalioti pareigūnai – dėl šio įstatymo 58^1, 97, 98, 100 straipsniuose, 109 straipsnio pirmojoje, vienuoliktojoje, dvyliktojoje, keturioliktojoje, septynioliktojoje, dvidešimt pirmojoje dalyse, 110 straipsnio ketvirtojoje, aštuntojoje, devintojoje dalyse, 110^1 straipsnio septintojoje ir devintojoje dalyse, 118^2 straipsnyje, 128^1 straipsnyje numatytų pažeidimų;
8) Valstybinės darbo inspekcijos prie Socialinės apsaugos ir darbo ministerijos įgalioti pareigūnai – dėl šio įstatymo 109^ straipsnio 1, 13, 19 dalyse numatytų pažeidimų.
9. Valstybinės maisto ir veterinarijos tarnybos įgalioti pareigūnai – dėl šio Įstatymo 118^2 straipsnyje numatytų pažeidimų;
10) NVS centras – dėl šio įstatymo 109^1 straipsnio aštuntojoje dalyje numatytų pažeidimų.
¶2 Teisę tirti juridinių asmenų padarytus pažeidimus, surašyti juridinių asmenų padarytų pažeidimų protokolus ir perduoti bylą dėl ekonominės sankcijos skyrimo nagrinėti šio straipsnio 1 dalies 1 punkte nurodytiems pareigūnams turi:
1) neteko galios nuo 2021-07-01;
2) neteko galios nuo 2021-07-01;
>>> 3) Lietuvos transporto saugos administracijos įgalioti pareigūnai, kitų valstybinę kelių transporto kontrolę atliekančių viešojo administravimo subjektų įgalioti pareigūnai – dėl šio įstatymo 90 straipsnio 3, 7 dalyse, [[91 straipsnio 3, 4, 8, 9 dalyse]] numatytų pažeidimų, padarytų keliuose ir kelių apsaugos zonose;
4) Muitinės departamento prie Lietuvos Respublikos finansų ministerijos nustatyta tvarka įgalioti muitinės pareigūnai – dėl šio įstatymo 78 straipsnio 10 dalyje (dėl atliekų įvežimo, importo į Lietuvos Respublikos teritoriją, išvežimo ar eksporto iš Lietuvos Respublikos teritorijos ar vežimo tranzitu per Lietuvos Respublikos teritoriją), 79 straipsnio 5, 9, 10 dalyse (dėl atliekų įvežimo, importo į Lietuvos Respublikos teritoriją, išvežimo ar eksporto iš Lietuvos Respublikos teritorijos ar vežimo tranzitu per Lietuvos Respublikos teritoriją), 109^1 straipsnio 3, 4, 7 dalyse numatytų pažeidimų;
5) Valstybinės darbo inspekcijos prie Socialinės apsaugos ir darbo ministerijos įgalioti pareigūnai – dėl šio įstatymo 109 straipsnio 22, 23, 24, 25 dalyse, 109^1 straipsnio 5, 6, 7 dalyse numatytų pažeidimų;
6) Valstybinės vartotojų teisių apsaugos tarnybos įgalioti pareigūnai – dėl šio įstatymo 109 straipsnio 2, 18, 23, 24, 25 dalyse, 109^1 straipsnio 4 dalyje (dėl gyvsidabrio savo sudėtyje turinčių produktų, nurodytų Reglamento (ES) 2017/852 II priede, importo į Lietuvos Respublikos teritoriją) ir 7 dalyje (dėl naujų produktų, kurių sudėtyje yra gyvsidabrio, tiekimo rinkai) numatytų pažeidimų;
7) vyresnieji valstybiniai aplinkos apsaugos inspektoriai ir valstybiniai aplinkos apsaugos inspektoriai – dėl šio Įstatymo 55–58 straipsniuose, 58^1 straipsnyje (dėl dažų, lakų, transporto priemonių pakartotinės apdailos produktų naudojimo Lietuvos Respublikos teritorijoje), 59–109 straipsniuose, 109^1 straipsnio pirmojoje, antrojoje, trečiojoje, ketvirtojoje, penktojoje, šeštojoje, septintojoje, devintojoje dalyse, 110, 110^1 straipsniuose, 110^3 straipsnio pirmojoje dalyje, 110^4–128 straipsniuose numatytų pažeidimų;
8) Valstybinės augalininkystės tarnybos prie Žemės ūkio ministerijos pareigūnai – dėl šio įstatymo 109^1 straipsnio 4 dalyje (dėl augalų apsaugos produktų importo į Lietuvos Respublikos teritoriją) ir 7 dalyje (dėl augalų apsaugos produktų tiekimo rinkai) numatytų pažeidimų;
9) viešosios įstaigos Lietuvos prabavimo rūmų įgalioti pareigūnai – dėl šio įstatymo 109 straipsnio 23 dalyje numatytų pažeidimų.

Cited law (Lietuvos Respublikos aplinkos apsaugos įstatymas), 91 straipsnis today:
91 straipsnis. Juridinių asmenų atsakomybė už pavojingųjų atliekų išmetimą į aplinką
¶1 Pavojingųjų atliekų išmetimas į aplinką, kai išmestas mažesnis kaip 0,1 kubinio metro pavojingųjų atliekų kiekis, užtraukia baudą nuo aštuonių šimtų penkiasdešimt iki vieno tūkstančio keturių šimtų eurų.
¶2 Pavojingųjų atliekų išmetimas į aplinką, kai išmestas 0,1 kubinio metro ir didesnis, bet mažesnis kaip 1 kubinio metro pavojingųjų atliekų kiekis, užtraukia baudą nuo vieno tūkstančio keturių šimtų iki trijų tūkstančių eurų.
¶3 Pavojingųjų atliekų išmetimas į aplinką, kai išmestas 1 kubinio metro ir didesnis, bet mažesnis kaip 5 kubinių metrų pavojingųjų atliekų kiekis, užtraukia baudą nuo penkių tūkstančių iki aštuonių tūkstančių eurų.
¶4 Pavojingųjų atliekų išmetimas į aplinką, kai išmestas 5 kubinių metrų ir didesnis, bet mažesnis kaip 7 kubinių metrų pavojingųjų atliekų kiekis, užtraukia baudą nuo dvidešimt dviejų tūkstančių iki trisdešimt devynių tūkstančių eurų.
5. Neteko galios nuo 2024-01-01
¶5 Pavojingųjų atliekų išmetimas į aplinką, padarytas pakartotinai, kai išmestas mažesnis kaip 0,1 kubinio metro pavojingųjų atliekų kiekis, užtraukia baudą nuo vieno tūkstančio keturių šimtų iki trijų tūkstančių eurų.
¶6 Pavojingųjų atliekų išmetimas į aplinką, padarytas pakartotinai, kai išmestas 0,1 kubinio metro ir didesnis, bet mažesnis kaip 1 kubinio metro pavojingųjų atliekų kiekis, užtraukia baudą nuo trijų tūkstančių iki šešių tūkstančių eurų.
¶7 Pavojingųjų atliekų išmetimas į aplinką, padarytas pakartotinai, kai išmestas 1 kubinio metro ir didesnis, bet mažesnis kaip 5 kubinių metrų pavojingųjų atliekų kiekis, užtraukia baudą nuo šešių tūkstančių iki keturiolikos tūkstančių eurų.
¶8 Pavojingųjų atliekų išmetimas į aplinką, padarytas pakartotinai, kai išmestas 5 kubinių metrų ir didesnis, bet mažesnis kaip 7 kubinių metrų pavojingųjų atliekų kiekis, užtraukia baudą nuo trisdešimt devynių tūkstančių iki aštuoniasdešimt keturių tūkstančių eurų.
10. Neteko galios nuo 2024-01-01
¶9 Už šio straipsnio antrojoje ir šeštojoje dalyse numatytus pažeidimus gali būti skiriamas transporto priemonės, iš kurios ar kuria pavojingos atliekos išmestos į aplinką, konfiskavimas. Už šio straipsnio trečiojoje, ketvirtojoje, septintojoje, aštuntojoje ir devintojoje dalyse numatytus pažeidimus privaloma skirti transporto priemonės, iš kurios ar kuria pavojingos atliekos išmestos į aplinką, konfiskavimą.
¶10 92^ straipsnis. Juridinių asmenų atsakomybė už nepagrįstą gaminių ir (ar) pakuočių atliekų sutvarkymą įrodančio dokumento išdavimą
¶11 Nepagrįstas gaminių ir (ar) pakuočių atliekų sutvarkymą įrodančio dokumento išdavimas, kai šiuo dokumentu patvirtinamas mažesnio kaip 0,5 tonos kiekio gaminių ir (ar) pakuočių atliekų sutvarkymas, užtraukia baudą nuo vieno tūkstančio keturių šimtų iki trijų tūkstančių eurų.
¶12 Nepagrįstas gaminių ir (ar) pakuočių atliekų sutvarkymą įrodančio dokumento išdavimas, kai šiuo dokumentu patvirtinamas 0,5 tonos ir didesnio, bet mažesnio kaip 5 tonų kiekio gaminių ar pakuočių atliekų sutvarkymas, užtraukia baudą nuo trijų tūkstančių iki šešių tūkstančių eurų.
¶13 Nepagrįstas gaminių ir (ar) pakuočių atliekų sutvarkymą įrodančio dokumento išdavimas, kai šiuo dokumentu patvirtinamas 5 tonų ir didesnio, bet mažesnio kaip 15 tonų kiekio gaminių ar pakuočių atliekų sutvarkymas, užtraukia baudą nuo šešių tūkstančių iki keturiolikos tūkstančių eurų.
¶14 Nepagrįstas gaminių ir (ar) pakuočių atliekų sutvarkymą įrodančio dokumento išdavimas, kai šiuo dokumentu patvirtinamas 15 tonų ir didesnio, bet mažesnio kaip 25 tonų kiekio gaminių ar pakuočių atliekų sutvarkymas, užtraukia baudą nuo keturiolikos tūkstančių iki trisdešimt tūkstančių eurų.
¶15 Nepagrįstas gaminių ir (ar) pakuočių atliekų sutvarkymą įrodančio dokumento išdavimas, kai šiuo dokumentu patvirtinamas 25 tonų ir didesnio kiekio gaminių ar pakuočių atliekų sutvarkymas, užtraukia baudą nuo trisdešimt tūkstančių iki penkiasdešimt penkių tūkstančių eurų.
¶16 Nepagrįstas gaminių ir (ar) pakuočių atliekų sutvarkymą įrodančio dokumento išdavimas, padarytas pakartotinai, kai šiuo dokumentu patvirtinamas mažesnio kaip 0,5 tonos kiekio gaminių ir (ar) pakuočių atliekų sutvarkymas, užtraukia baudą nuo dviejų tūkstančių iki penkių tūkstančių eurų.
¶17 Nepagrįstas gaminių ir (ar) pakuočių atliekų sutvarkymą įrodančio dokumento išdavimas, padarytas pakartotinai, kai šiuo dokumentu patvirtinamas 0,5 tonos ir didesnio, bet mažesnio kaip 5 tonų kiekio gaminių ar pakuočių atliekų sutvarkymas, užtraukia baudą nuo penkių tūkstančių iki aštuonių tūkstančių eurų.
¶18 Nepagrįstas gaminių ir (ar) pakuočių atliekų sutvarkymą įrodančio dokumento išdavimas, padarytas pakartotinai, kai šiuo dokumentu patvirtinamas 5 tonų ir didesnio, bet mažesnio kaip 15 tonų kiekio gaminių ar pakuočių atliekų sutvarkymas, užtraukia baudą nuo aštuonių tūkstančių iki dvidešimt tūkstančių eurų.
¶19 Nepagrįstas gaminių ir (ar) pakuočių atliekų sutvarkymą įrodančio dokumento išdavimas, padarytas pakartotinai, kai šiuo dokumentu patvirtinamas 15 tonų ir didesnio, bet mažesnio kaip 25 tonų kiekio gaminių ar pakuočių atliekų sutvarkymas, užtraukia baudą nuo dvidešimt tūkstančių iki keturiasdešimt tūkstančių eurų.
¶20 Nepagrįstas gaminių ir (ar) pakuočių atliekų sutvarkymą įrodančio dokumento išdavimas, padarytas pakartotinai, kai šiuo dokumentu patvirtinamas 25 tonų ir didesnio kiekio gaminių ar pakuočių atliekų sutvarkymas, užtraukia baudą nuo keturiasdešimt tūkstančių iki vieno šimto tūkstančių eurų.
¶21 93^ straipsnis. Juridinių asmenų atsakomybė už atliekų susidarymo ir (ar) tvarkymo apskaitos vykdymo, atliekų susidarymo ir (ar) tvarkymo apskaitos ataskaitų teikimo reikalavimų nevykdymą
¶22 Atliekų susidarymo ir (ar) tvarkymo apskaitos vykdymas nesilaikant teisės aktuose nustatytų reikalavimų po to, kai juridinis asmuo apie pažeidimą buvo įspėtas raštu, užtraukia baudą nuo vieno šimto penkiasdešimt iki trijų šimtų eurų.
¶23 Šio straipsnio 1 dalyje numatytas pažeidimas, padarytas pakartotinai, užtraukia baudą nuo trijų šimtų iki šešių šimtų eurų.
¶24 Akivaizdžiai neteisingų ar suklastotų duomenų atliekų susidarymo ir (ar) tvarkymo apskaitos dokumentuose ir (ar) atliekų susidarymo ir (ar) tvarkymo apskaitos ataskaitose pateikimas užtraukia baudą nuo dviejų šimtų penkiasdešimt iki šešių šimtų eurų.
¶25 Atliekų susidarymo ir (ar) tvarkymo apskaitos ataskaitų nepateikimas po to, kai raštu buvo įspėta apie šių dokumentų pateikimo terminus, užtraukia baudą nuo dviejų šimtų penkiasdešimt iki keturių šimtų penkiasdešimt eurų.
¶26 Atliekų susidarymo ir (ar) tvarkymo apskaitos nevykdymas užtraukia baudą nuo septynių šimtų iki vieno tūkstančio keturių šimtų eurų.

### f2a1eea253a3
Tool says: the cited place does not exist in the same law.
Details: „91 straipsnio 1, 2, 6, 7 dalyse“ → Lietuvos Respublikos aplinkos apsaugos įstatymas 91 str. 1 d.
Reference: „91 straipsnio 1, 2, 6, 7 dalyse“ at 37 str. 1 d. 5 p.

### 42245b344600
Tool says: the cited place does not exist in the same law.
Details: „91 straipsnio 1, 2, 6, 7 dalyse“ → Lietuvos Respublikos aplinkos apsaugos įstatymas 91 str. 2 d.
Reference: „91 straipsnio 1, 2, 6, 7 dalyse“ at 37 str. 1 d. 5 p.

### 2f1955ec9040
Tool says: the cited place does not exist in the same law.
Details: „91 straipsnio 1, 2, 6, 7 dalyse“ → Lietuvos Respublikos aplinkos apsaugos įstatymas 91 str. 6 d.
Reference: „91 straipsnio 1, 2, 6, 7 dalyse“ at 37 str. 1 d. 5 p.

### 4cc9af2a0cf5
Tool says: the cited place does not exist in the same law.
Details: „91 straipsnio 1, 2, 6, 7 dalyse“ → Lietuvos Respublikos aplinkos apsaugos įstatymas 91 str. 7 d.
Reference: „91 straipsnio 1, 2, 6, 7 dalyse“ at 37 str. 1 d. 5 p.

### 0e56e8366555
Tool says: the cited place does not exist in the same law.
Details: „91 straipsnio 3, 4, 8, 9 dalyse“ → Lietuvos Respublikos aplinkos apsaugos įstatymas 91 str. 3 d.
Reference: „91 straipsnio 3, 4, 8, 9 dalyse“ at 37 str. 2 d. 3 p.

### ae88e9f08f72
Tool says: the cited place does not exist in the same law.
Details: „91 straipsnio 3, 4, 8, 9 dalyse“ → Lietuvos Respublikos aplinkos apsaugos įstatymas 91 str. 4 d.
Reference: „91 straipsnio 3, 4, 8, 9 dalyse“ at 37 str. 2 d. 3 p.

### 32cd9223cc39
Tool says: the cited place does not exist in the same law.
Details: „91 straipsnio 3, 4, 8, 9 dalyse“ → Lietuvos Respublikos aplinkos apsaugos įstatymas 91 str. 8 d.
Reference: „91 straipsnio 3, 4, 8, 9 dalyse“ at 37 str. 2 d. 3 p.

### 89096f732a3b
Tool says: the cited place does not exist in the same law.
Details: „91 straipsnio 3, 4, 8, 9 dalyse“ → Lietuvos Respublikos aplinkos apsaugos įstatymas 91 str. 9 d.
Reference: „91 straipsnio 3, 4, 8, 9 dalyse“ at 37 str. 2 d. 3 p.

---

## Lietuvos Respublikos vidaus tarnybos statuto patvirtinimo įstatymas
Citing article, whole:
39 straipsnis. Pareigūnų skatinimas ir apdovanojimai
1. Už nepriekaištingą ir pavyzdingą tarnybinių pareigų atlikimą pareigūnai gali būti skatinami ir apdovanojami.
2. Pareigūnai gali būti skatinami:
1) padėka;
2) ne didesne kaip pareigūno 2 vidutinių darbo užmokesčių dydžio (išskyrus šio straipsnio 4 dalyje nustatytą atvejį) vienkartine pinigine išmoka, skiriama ir mokama Vyriausybės nustatyta tvarka;
3) Statuto 53 straipsnio 1 ir 2 dalyse nustatyta tvarka suteikiant papildomas mokamas atostogas;
4) vardine dovana;
5) nuo 1 iki 2 pareiginių algų dydžio pinigine išmoka už asmeninį išskirtinį indėlį įgyvendinant statutinei įstaigai nustatytus tikslus arba pasiektus rezultatus ir įgyvendintus uždavinius (tačiau ne dažniau kaip 2 kartus per kalendorinius metus).
3. Pareigūnai gali būti apdovanojami:
1) žinybiniu ženklu;
2) vardiniu ginklu.
4. Pareigūnai, tiesiogiai dalyvavę atskleidžiant ar ištiriant nusikalstamas veikas ir kitus teisės pažeidimus, Vyriausybės nustatytomis sąlygomis ir tvarka gali būti skatinami Vyriausybės nustatyto dydžio vienkartine pinigine išmoka.
5. Pareigūnai už ypatingus nuopelnus Lietuvos valstybei gali būti teikiami gauti valstybės apdovanojimą Lietuvos Respublikos valstybės apdovanojimų įstatymo nustatyta tvarka.
>>> 6. Ministras turi teisę skatinti ir apdovanoti pareigūnus visais šio straipsnio 2, 3, 4 ir 10 dalyse nurodytais skatinimo būdais ir apdovanojimais, statutinės įstaigos vadovas – šio straipsnio [[2 dalyje]], 3 dalies 1 punkte, 4 ir 10 dalyse nurodytais skatinimo būdais ir apdovanojimais.
7. Pareigūnai, turintys galiojančią tarnybinę nuobaudą, neskatinami ir neapdovanojami. Pareigūnai negali būti skatinami ir Viešųjų ir privačių interesų derinimo įstatymo 23 straipsnio 2, 3 ir 4 dalyse nustatytais atvejais. Pareigūnai negali būti skatinami ir apdovanojami, kai jie yra pripažinti padarę pareigūnų tarnybinės etikos principų pažeidimą, už kurį nebuvo paskirta tarnybinė nuobauda, ir nuo šio pažeidimo paaiškėjimo dienos nėra praėję 6 mėnesiai.
8. Šio straipsnio 3 dalyje nurodytas apdovanojimas gali būti atimtas, kai paaiškėja aplinkybės, dėl kurių pareigūnas negalėjo būti apdovanotas, arba kai pareigūnas pažemina pareigūno vardą.
9. Pareigūnų skatinimo ir apdovanojimo tvarką, išskyrus vienkartinių piniginių išmokų skyrimą ir mokėjimą, taip pat šio straipsnio 3 dalyje nurodyto apdovanojimo atėmimo tvarką, suderinęs su teisingumo ir finansų ministrais, nustato vidaus reikalų ministras.
10. Pareigūnui gali būti taikomi ir kiti centrinės statutinės įstaigos vadovo ir (ar) šakos kolektyvinėje sutartyje nustatyti pareigūnų skatinimo atvejai ir būdai.

Cited place: in the same article, shown above.

OLDER EDITION (2013-12-30) of the cited article:
39 straipsnis. Sveikatos priežiūra
1. Pareigūnai turi teisę į šio Statuto ir kitų įstatymų nustatytą sveikatos priežiūrą. Asmens sveikatos priežiūros paslaugos pareigūnams Vyriausybės nustatyta tvarka apmokamos iš Privalomojo sveikatos draudimo fondo, valstybės ir savivaldybių biudžetų lėšų.
2. Pareigūnų sveikatos priežiūra, apimanti specializuotąją medicininę ekspertizę, prevencinę medicinos pagalbą, šio Statuto 42 straipsnyje numatytą asmens sveikatos priežiūrą, psichologinės paramos, sveikatos ugdymo ir stiprinimo priemonių taikymą, taip pat neapmokamą iš Privalomojo sveikatos draudimo fondo biudžeto asmens sveikatos priežiūrą asmens sveikatos priežiūros įstaigose, kurių steigėja yra Vidaus reikalų ministerija, papildomai per programas remiama iš valstybės biudžeto lėšų, skirtų Vidaus reikalų ministerijai. Papildomai per programas iš valstybės biudžeto remiamos pareigūnų sveikatos priežiūros mastą nustato vidaus reikalų ministras, suderinęs su sveikatos apsaugos ministru.
3. Vidaus reikalų ministerija ar jos įgaliota institucija organizuoja šio straipsnio 2 dalyje nurodytą pareigūnų sveikatos priežiūrą asmens sveikatos priežiūros įstaigose, kurių steigėja yra Vidaus reikalų ministerija, ir naudodamasi pareigūnų tarnybos arba (ir) gyvenamųjų vietovių asmens ir visuomenės sveikatos priežiūros įstaigų teikiamomis paslaugomis.
4. Pareigūnų specializuotosios medicininės ekspertizės ir privalomų periodinių profilaktinių sveikatos patikrinimų tvarką nustato vidaus reikalų ministras, suderinęs su sveikatos apsaugos ministru.
5. Į pareigūnams teikiamas iš valstybės biudžeto remiamas sveikatos priežiūros paslaugas asmens sveikatos priežiūros įstaigose, kurių steigėja yra Vidaus reikalų ministerija, turi teisę ir buvę pareigūnai – pareigūnų ir karių valstybinių pensijų gavėjai.

Cited law (where the old text stands now), 59 straipsnis today:
59 straipsnis. Sveikatos priežiūra
1. Pareigūnai turi teisę į Statute ir kituose įstatymuose nustatytą sveikatos priežiūrą. Asmens sveikatos priežiūros paslaugos pareigūnams apmokamos iš Privalomojo sveikatos draudimo fondo, valstybės ir savivaldybių biudžetų lėšų.
2. Pareigūnų sveikatos priežiūra, apimanti specializuotąją medicininę ekspertizę, prevencinę medicinos pagalbą, Statuto 61 straipsnyje nustatytą asmens sveikatos priežiūrą, psichologinės paramos, sveikatos ugdymo ir stiprinimo priemonių taikymą, taip pat iš Privalomojo sveikatos draudimo fondo biudžeto neapmokamą asmens sveikatos priežiūrą įstaigose, kurių savininko teises ir pareigas įgyvendina Vidaus reikalų ministerija, papildomai per programas remiama iš valstybės biudžeto lėšų, skirtų Vidaus reikalų ministerijai. Papildomai per programas iš valstybės biudžeto remiamos pareigūnų sveikatos priežiūros mastą, suderinęs su teisingumo, finansų ir sveikatos apsaugos ministrais, nustato vidaus reikalų ministras.
3. Vidaus reikalų, Lietuvos Respublikos teisingumo ir Lietuvos Respublikos finansų ministerijos ar jų įgaliotos statutinės įstaigos organizuoja šio straipsnio 2 dalyje nurodytą pareigūnų sveikatos priežiūrą įstaigose, kurių savininko teises ir pareigas įgyvendina Vidaus reikalų ministerija, naudodamosi ir kitų asmens ir visuomenės sveikatos priežiūros įstaigų teikiamomis paslaugomis.
4. Pareigūnų specializuotosios medicininės ekspertizės ir privalomų periodinių profilaktinių sveikatos patikrinimų tvarką, suderinęs su teisingumo, finansų ir sveikatos apsaugos ministrais, nustato vidaus reikalų ministras.
5. Teisę į pareigūnams teikiamas iš valstybės biudžeto remiamas sveikatos priežiūros paslaugas įstaigose, kurių savininko teises ir pareigas įgyvendina Vidaus reikalų ministerija, turi ir buvę pareigūnai – pareigūnų ir karių valstybinių pensijų gavėjai.

### cc73e3e31c09
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „2 dalyje“ veda į  vidaus tarnybos statuto patvirtinimo įstatymas 39 str. 2 d., bet tekstas, kuris ten buvo 2013-12-30 redakcijoje, dabar yra 59 str. 2 d.
Reference: „2 dalyje“ at 39 str. 6 d.

---

## Lietuvos Respublikos valstybinio socialinio draudimo fondo biudžeto 2016 metų rodiklių patvirtinimo įstatymas
Citing article, whole:
5 straipsnis. Lėšos Lietuvos Respublikos užimtumo rėmimo įstatymo nustatytoms aktyvios darbo rinkos politikos priemonėms įgyvendinti
>>> ¶1 Lietuvos Respublikos užimtumo rėmimo įstatymo nustatytoms aktyvios darbo rinkos politikos priemonėms įgyvendinti 2016 metais skirti 28 962 002 eurus nedarbo socialinio draudimo lėšų.

### b7a0421a3b26
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2017-07-01: Lietuvos Respublikos užimtumo rėmimo įstatymas
Register: the cited law is not in force since 2017-07-01.

---

## Lietuvos Respublikos valstybės ir savivaldybių turto privatizavimo įstatymas
Citing article, whole:
17 straipsnis. Viešas akcijų pardavimas
1. Viešas akcijų pardavimas – tai toks akcijų pardavimo būdas, kai akcijos parduodamos viešai, t.y. neribojamas nei pirkėjų, nei jų pasirašomų akcijų skaičius, o akcijų pardavimo kaina nustatoma pagal paklausos ir pasiūlos santykį.
2. Kai akcinių bendrovių akcijos parduodamos Nacionalinėje vertybinių popierių biržoje, jos parduodamos per valstybės (savivaldybės) finansinio maklerio įmonę pagal šios biržos nustatytas taisykles.
Taikant viešo akcijų pardavimo būdą, kai akcijos parduodamos ne Nacionalinėje vertybinių popierių biržoje, įmonės steigėjas privalo:
>>> 1) parengti ir išleisti privatizavimo objekto prospektą, vadovaudamasis Vertybinių popierių komisijos nustatytais reikalavimais, kurie taikomi vertybinių popierių registravimo prospektams;
2) Informaciniame privatizavimo biuletenyje ir akcijų pardavimo vietoje viešai paskelbti parduodamų akcijų nominalią ir emisijos kainą, parduodamų akcijų skaičių, jų pardavimo vietą, laiką, akcijų pardavimo pradžią ir pabaigą.

### 5477fc9be940
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos vertybinių popierių komisija“, kuri paskutinį teisės aktą registre priėmė 2011-12-22
Register: „Lietuvos Respublikos vertybinių popierių komisija“ adopted 392 acts, the first 1996-11-04, the last 2011-12-22.

---

## Lietuvos Respublikos finansinių priemonių rinkų įstatymas
Citing article, long: the part in question whole, the rest shortened:
29 straipsnis. Finansų maklerio įmonės pareigos teikiant klientui investicines paslaugas
1. Finansų maklerio įmonė, teikdama klientui investicines paslaugas ir (arba) papildomas paslaugas, turi sąžiningai, teisingai ir profesionaliai veikti geriausiomis klien […]
2. Finansų maklerio įmonės, išleidžiančios finansines priemones, skirtas parduoti klientams, turi užtikrinti, kad šios finansinės priemonės būtų sukurtos taip, kad atitik […]
3. Finansų maklerio įmonė turi suprasti finansines priemones, kurias siūlo arba rekomenduoja, įvertinti finansinių priemonių atitiktį klientų, kuriems teikia investicines […]
4. Visa informacija, kurią finansų maklerio įmonė teikia klientams ir (arba) potencialiems klientams, įskaitant reklaminio pobūdžio informaciją apie įmonės veiklą ir siūl […]
5. Finansų maklerio įmonė turi laiku aiškiai ir suprantamai suteikti klientams ir potencialiems klientams informaciją apie finansų maklerio įmonę ir jos teikiamas paslaug […]
6. Įgyvendindama šio straipsnio 5 dalyje nustatytus reikalavimus, finansų maklerio įmonė klientams ir potencialiems klientams privalo pateikti šią informaciją:
1) finansų maklerio įmonė, teikianti investavimo rekomendaciją, turi iš anksto, prieš pradėdama teikti investavimo rekomendaciją, pateikti informaciją:
a) ar teikiama investavimo rekomendacija atitinka nepriklausomos investavimo rekomendacijos požymius, ar jų neatitinka;
b) ar investavimo rekomendacija teikiama atlikus išsamią ar ribotą skirtingų tipų finansinių priemonių analizę;
c) ar finansų maklerio įmonės vertintas finansines priemones išleido arba pateikė subjektai, su kuriais finansų maklerio įmonė susijusi glaudžiais ryšiais arba kitokiais  […]
d) ar finansų maklerio įmonė įsipareigoja periodiškai vertinti klientui rekomenduotų finansinių priemonių tolesnį tinkamumą;
2) informaciją apie finansines priemones ir siūlomą investavimo strategiją, kuri turi apimti tinkamą informavimą ir įspėjimus apie riziką, būdingą investicijoms į šias fi […]
3) informaciją apie visas išlaidas ir kitus susijusius mokėjimus, kuri turi apimti informaciją, susijusią su investicinėmis ir papildomomis paslaugomis, įskaitant, jeigu  […]
4) informaciją, nurodytą Reglamente (ES) 2019/2088 ir Reglamento (ES) 2020/852 5, 6 ir 7 straipsniuose.
7. Informacija apie visas išlaidas ir kitus mokėjimus, įskaitant su investicinėmis paslaugomis ir finansinėmis priemonėmis susijusias išlaidas ir mokėjimus, kurie atsiran […]
7^1. Kai sutartis dėl finansinės priemonės pirkimo arba pardavimo sudaroma naudojant nuotolinio ryšio priemones, kuriomis negalima iš anksto pateikti informacijos apie iš […]
1) klientas sutinka gauti informaciją nedelsiant po sandorio sudarymo;
2) finansų maklerio įmonė yra suteikusi klientui galimybę atidėti sandorio sudarymą, kol klientas gaus informaciją.
7^2. Finansų maklerio įmonė privalo suteikti klientui galimybę prieš sudarant sandorį gauti informaciją apie išlaidas ir mokesčius telefonu, išskyrus šio straipsnio 7^1 d […]
8. Šio straipsnio 4–7, 12, 13 ir 14 dalyse nurodyta informacija turi būti teikiama suprantamai ir tokiu būdu, kad klientai arba potencialūs klientai galėtų suprasti inves […]
8^1. Visa informacija, kurią finansų maklerio įmonė privalo teikti pagal šį įstatymą, teikiama klientams arba potencialiems klientams elektroniniu formatu, išskyrus tuos  […]
8^2. Finansų maklerio įmonė esamus neprofesionaliuosius klientus, kurie gauna privalomą informaciją pagal šį įstatymą popierine forma, ne vėliau kaip per 8 savaites iki i […]
9. Kai investicinė paslauga teikiama kaip dalis finansinio produkto, kuriam taikomi kituose teisės aktuose nustatyti reikalavimai dėl kredito įstaigų ir vartojimo kreditų […]
10. Finansų maklerio įmonė, informavusi klientą, kad teikia nepriklausomas investavimo rekomendacijas, privalo:
1) įvertinti, ar pakankamas kiekis rinkoje prieinamų finansinių priemonių, kurios turi būti skirtingos pagal tipą ir emitentus ar produkto pardavėjus arba platintojus, si […]
a) pati finansų maklerio įmonė;
b) su finansų maklerio įmone glaudžiais ryšiais susiję kiti subjektai arba
c) subjektai, su kuriais finansų maklerio įmonę sieja sutartiniai, teisiniai ar ekonominiai ryšiai, keliantys grėsmę teikiamos nepriklausomos investavimo rekomendacijos o […]
2) nepriimti, o gavusi – nedelsdama perleisti klientui arba grąžinti užmokestį, komisinį atlyginimą arba kitokią piniginę ar nepiniginę naudą, kurią sumoka arba suteikia  […]
11. Jeigu teikiama finansinių priemonių portfelio valdymo paslauga, finansų maklerio įmonė neturi teisės priimti, o gavusi privalo nedelsdama perleisti klientui arba grąž […]
12. Laikoma, kad finansų maklerio įmonė nevykdo šio įstatymo 28 straipsnyje nustatytų reikalavimų, taip pat ji nelaikoma sąžiningai, teisingai ir profesionaliai veikianči […]
1) yra numatyti klientui skirtų paslaugų kokybei pagerinti ir
2) netrukdo finansų maklerio įmonei laikytis pareigos sąžiningai, teisingai ir profesionaliai veikti geriausiomis klientui sąlygomis ir jo interesais.
13. Informacija apie šio straipsnio 12 dalyje nurodytų atitinkamų mokėjimų ir naudos pobūdį ir dydį, o jeigu mokėjimų arba naudos dydis negali būti tiksliai nustatytas, i […]
14. Šio straipsnio 12 dalies nuostatos netaikomos mokėjimams arba naudai, kurie sudaro sąlygas arba yra būtini teikiant investicines paslaugas, įskaitant turto saugojimo, […]
14^1. Finansų maklerio įmonės, teikiančios klientams portfelio valdymo arba kitas investicines ar papildomas paslaugas, užsakymu atliekamas tyrimas laikomas šio straipsni […]
1) finansų maklerio įmonė ir vykdymo paslaugas teikianti bei tyrimus atliekanti trečioji šalis yra sudariusios susitarimą, kuriuo nustatoma atlygio apskaičiavimo metodika […]
2) finansų maklerio įmonė savo klientus informuoja apie savo sprendimą, ar už vykdymo paslaugas ir tyrimus mokama bendrai, ar atskirai, pateikia jiems informaciją apie mo […]
3) finansų maklerio įmonė kasmet įvertina naudojamų tyrimų kokybę, tinkamumą juos naudoti ir jų vertę, taip pat naudojamų tyrimų naudą siekdama priimti geresnius investav […]
4) finansų maklerio įmonei nusprendus už vykdymo paslaugas ir tyrimus mokėti atskirai, trečiųjų šalių tyrimų paslaugos finansų maklerio įmonei teikiamos mainais arba už t […]
14^2. Šio straipsnio 14^1 dalyje nurodytas tyrimas suprantamas kaip tyrimas, apimantis tyrimo medžiagos parengimą arba paslaugų, susijusių su viena ar keliomis finansinėm […]
14^3. Kai finansų maklerio įmonė gauna tyrimus iš tyrimų paslaugų teikėjo, kuris neteikia vykdymo paslaugų ir nepriklauso finansinių paslaugų grupei, kuriai priklauso fin […]
14^4. Finansų maklerio įmonės ar trečiųjų šalių atlikti tyrimai, kuriuos naudoja finansų maklerio įmonė, jos esami ar potencialūs klientai arba kurie jiems platinami, net […]
14^5. Finansų maklerio įmonė, teikianti portfelio valdymo arba kitas investicines paslaugas ar papildomas paslaugas, užtikrina, kad tyrimai, kuriuos ji platina esamiems a […]
14^6. Tyrimų, kurie ženklinami kaip emitentų remiami tyrimai, medžiagos pirmame puslapyje aiškiai ir pastebimai nurodoma, kad jie atliekami pagal emitentų remiamiems tyri […]
14^7. Finansų maklerio įmonė, kuri atlieka ar platina emitentų remiamus tyrimus, privalo nustatyti organizacinę tvarką, kuria užtikrinama, kad tokie tyrimai atitiktų emit […]
14^8. Emitento remiamų tyrimų medžiaga nelaikoma reglamentuojama informacija, kaip tai suprantama Vertybinių popierių įstatyme, o tyrimai nelaikomi investiciniais tyrimai […]
15. Finansų maklerio įmonė neturi teisės mokėti atlygio darbuotojams arba vertinti darbuotojų veiklos rezultatų tokiu būdu, kuris trukdo finansų maklerio įmonei veikti ge […]
16. Jeigu investicinė paslauga siūloma kartu su kita paslauga ar produktu kaip paslaugų ar produktų paketo dalis arba kaip to paties susitarimo arba paslaugų ar produktų  […]
17. Jeigu rizika, kylanti iš šio straipsnio 16 dalyje nurodyto susitarimo arba paslaugų ar produktų paketo, siūlomo neprofesionaliajam klientui, tikėtina, skiriasi nuo ri […]
18. Finansų maklerio įmonė privalo priežiūros institucijos nustatyta tvarka nagrinėti klientų skundus (prašymus), susijusius su teikiamomis investicinėmis ir (arba) papil […]
>>> 19. Finansų maklerio įmonė, teikianti paslaugas profesionaliesiems klientams, išskyrus investavimo rekomendacijų teikimą ir portfelio valdymą, gali nesilaikyti šio straipsnio 6 dalies 3 punkte nustatytų reikalavimų. Finansų maklerio įmonė taip pat gali nesilaikyti šio įstatymo [[30 straipsnio 21 dalyje]] ir 31 straipsnio 1–3 dalyse nustatytų reikalavimų, nebent profesionalieji klientai elektroniniu būdu arba popierine forma informuoja finansų maklerio įmonę, kad pageidauja naudotis šiuose straipsniuose numatytomis teisėmis. Finansų maklerio įmonė registruoja šiuos profesionaliųjų klientų prašymus.

Cited law (Lietuvos Respublikos finansinių priemonių rinkų įstatymas), 30 straipsnis today:
30 straipsnis. Tinkamumo ir priimtinumo vertinimas
1. Finansų maklerio įmonė, prieš pradėdama teikti klientui investicines paslaugas, kurios apima investavimo rekomendacijų teikimą ir (arba) finansinių priemonių portfelio […]
1) žinias ir patirtį investavimo srityje, susijusias su konkrečios rūšies investicinėmis paslaugomis ar finansinėmis priemonėmis;
2) finansinę padėtį, įskaitant asmens galimybes patirti nuostolių;
3) tikslus, kurių jis siekia naudodamasis investicinėmis paslaugomis, įskaitant asmens toleranciją rizikai.
2. Finansų maklerio įmonė, surinkusi ir įvertinusi šio straipsnio 1 dalyje nurodytą informaciją, turi rekomenduoti klientui ar potencialiam klientui konkrečias investicin […]
2^1. Finansų maklerio įmonė, teikdama investavimo rekomendacijas arba portfelio valdymo paslaugas, apimančias vienų finansinių priemonių pakeitimą kitomis, privalo surink […]
3. Finansų maklerio įmonė, prieš pradėdama teikti investicines paslaugas, kitas negu nurodytos šio straipsnio 1 ir 6 dalyse, turi pasiūlyti klientui ar potencialiam klien […]
4. Jeigu finansų maklerio įmonė, įvertinusi šio straipsnio 3 dalyje nurodytą informaciją, nustato, kad investicinė paslauga ar finansinė priemonė konkrečiam klientui ar p […]
5. Jeigu klientas ar potencialus klientas atsisako suteikti šio straipsnio 3 dalyje nurodytą informaciją arba pateikia nepakankamai informacijos apie savo žinias ir patir […]
6. Finansų maklerio įmonė, kurios teikiamos investicinės paslaugos apima tik pavedimų vykdymą klientų sąskaita ir (arba) pavedimų priėmimą ir perdavimą, neatsižvelgdama į […]
7. Investicinės paslaugos šio straipsnio 6 dalyje nustatyta tvarka gali būti teikiamos dėl šių finansinių priemonių:
1) bendrovių akcijų, įtrauktų į prekybą reguliuojamoje rinkoje, lygiavertėje rinkoje trečiojoje valstybėje arba daugiašalėje prekybos sistemoje, išskyrus kolektyvinio inv […]
2) obligacijų ar kitokių įsiskolinimą patvirtinančių finansinių priemonių, įtrauktų į prekybą reguliuojamoje rinkoje, lygiavertėje rinkoje trečiojoje valstybėje arba daug […]
3) pinigų rinkos priemonių, išskyrus pinigų rinkos priemones, kurios apima išvestinę finansinę priemonę arba yra tokios struktūros, dėl kurios klientui gali būti sudėting […]
4) suderintųjų kolektyvinio investavimo subjektų vienetų ar akcijų, išskyrus struktūrizuotų suderintųjų kolektyvinio investavimo subjektų, apibrėžtų 2010 m. liepos 1 d. K […]
5) struktūrizuotų indėlių, išskyrus struktūrizuotus indėlius, kurie yra tokios struktūros, dėl kurios klientui gali būti sudėtinga suprasti su tokio finansinio produkto g […]
6) kitų nesudėtingų finansinių priemonių, atsižvelgiant į šioje dalyje nustatytą reglamentavimą.
8. Investicinės paslaugos gali būti teikiamos šio straipsnio 6 dalyje nustatyta tvarka, jeigu laikomasi šių papildomų sąlygų:
1) investicinė paslauga teikiama kliento ar potencialaus kliento iniciatyva;
2) klientas ar potencialus klientas buvo įspėti, kad investicines paslaugas teikianti finansų maklerio įmonė neturi pareigos įvertinti finansinių priemonių ir teikiamų ar […]
3) finansų maklerio įmonė laikosi šio įstatymo 28 straipsnyje nustatytų reikalavimų vengti interesų konfliktų.
9. Finansų maklerio įmonė privalo saugoti dokumentus, kuriuose nustatomi įmonės ir kliento sutartiniai santykiai ir jų tarpusavio teisės ir pareigos bei kitos investicini […]

### b000eb109119
Tool says: the cited place does not exist in the same law.
Details: „30 straipsnio 21 dalyje“ → Lietuvos Respublikos finansinių priemonių rinkų įstatymas 30 str. 21 d.
Reference: „30 straipsnio 21 dalyje“ at 29 str. 19 d.

---

## Lietuvos Respublikos pluoštinių kanapių įstatymas
Citing article, whole:
6 straipsnis. Licencijų išdavimo tvarka
1. Pareiškėjas, norintis gauti licenciją šio įstatymo 5 straipsnio 1 dalies 1 ir 2 punktuose nurodytiems pluoštinių kanapių produktams importuoti, turi būti nepriekaištingos reputacijos. Nepriekaištingos reputacijos asmeniu nelaikoma, jeigu pareiškėjas – fizinis asmuo arba pareiškėjo – juridinio asmens, kitos organizacijos ar šio juridinio asmens ar kitos organizacijos padalinio – vadovas:
>>> 1) teistas už nusikalstamas veikas, nurodytas Lietuvos Respublikos baudžiamojo kodekso [[199 straipsnio 2 dalyje]] ir 259–268 straipsniuose, ir teistumas neišnykęs arba nepanaikintas;
2) teistas už kitą tyčinę nusikalstamą veiką, išskyrus šios dalies 1 punkte nurodytas nusikalstamas veikas, ir teistumas neišnykęs arba nepanaikintas;
3) jam Lietuvos Respublikos organizuoto nusikalstamumo prevencijos įstatymo nustatyta tvarka skirtas vienas ar keli teismo įpareigojimai, – tol, kol galioja įpareigojimai;
4) per pastaruosius metus nustatyta tvarka pripažintas padaręs administracinį nusižengimą, nurodytą Lietuvos Respublikos administracinių nusižengimų kodekso 65, 67, 71, 339 ir 340 straipsniuose.
2. Patvirtintiesiems importuotojams licencijos išduodamos, jeigu jie raštu įsipareigoja Agentūrai pateikti dokumentus, įrodančius, kad per trumpesnį negu 12 mėnesių laikotarpį po licencijos išdavimo su licencijose nurodytomis sėjai neskirtomis pluoštinių kanapių sėklomis bus atlikta viena iš Deleguotojo reglamento (ES) Nr. 2016/1237 9 straipsnio 4 dalies pirmojoje pastraipoje nurodytų operacijų.
3. Pareiškėjas, norintis gauti licenciją šio įstatymo 5 straipsnio 1 dalies 1 ir 2 punktuose nurodytiems pluoštinių kanapių produktams importuoti, Agentūrai pateikia:
1) užpildytą paraišką gauti licenciją;
2) Licencijavimo taisyklėse nurodytos formos deklaraciją, kurioje nurodomi ketinamų importuoti pluoštinių kanapių veislių pavadinimai ir pluoštinių kanapių produktų panaudojimo tikslas.
4. Pareiškėjas, norintis gauti licenciją šio įstatymo 5 straipsnio 1 dalies 3 punkte nurodytiems pluoštinių kanapių produktams importuoti, turi būti patvirtintasis importuotojas ir privalo Agentūrai pateikti:
1) užpildytą paraišką gauti licenciją;
2) patvirtinamojo dokumento kopiją;
3) šio straipsnio 2 dalyje nurodytą rašytinį įsipareigojimą.
5. Paraiška išduoti licenciją, prie jos pridedami dokumentai gali būti pateikiami ir licencijos išduodamos Lietuvos Respublikos teisės aktuose nustatytomis elektroninėmis priemonėmis.
6. Įvertinusi šio straipsnio 3 dalyje išvardytus dokumentus, Agentūra, vadovaudamasi Licencijavimo taisyklėmis, pareiškėjams, atitinkantiems šio straipsnio 1 dalyje nurodytus reikalavimus, išduoda licenciją pagal Įgyvendinimo reglamento (ES) Nr. 2016/1239 I priede nustatytą šabloną. Sprendimas dėl licencijos išdavimo ar atsisakymo ją išduoti priimamas per 30 kalendorinių dienų, gavus pareiškėjo dokumentus. Atsisakius išduoti licenciją, apie tai pranešama pareiškėjui raštu arba elektroninėmis priemonėmis ne vėliau kaip per 3 darbo dienas nuo šio sprendimo priėmimo dienos, nurodant priežastis, dėl kurių atsisakoma licenciją išduoti.
7. Šio įstatymo 5 straipsnio 1 dalies 3 punkte nurodytiems pluoštinių kanapių produktams importuoti licencija pagal Įgyvendinimo reglamento (ES) Nr. 2016/1239 I priede nustatytą šabloną išduodama per 2 darbo dienas, pateikus Agentūrai visus šio straipsnio 4 dalyje nurodytus dokumentus. Agentūra privalo kontroliuoti, kaip licencijos turėtojas laikosi šio straipsnio 2 dalyje nurodyto rašytinio įsipareigojimo.
8. Jeigu pareiškėjas pateikia ne visus, nevisiškai arba neteisingai užpildytus dokumentus, jis raštu arba elektroninėmis priemonėmis apie tai informuojamas ne vėliau kaip per 3 darbo dienas nuo dokumentų gavimo dienos.
9. Teikti trūkstamus dokumentus ar duomenis patikslinti pareiškėjas gali ne vėliau kaip per 45 darbo dienas nuo Agentūros pateiktos informacijos gavimo dienos.
10. Pateikus ne visus, nevisiškai arba neteisingai užpildytus dokumentus, šio straipsnio 6 ir 7 dalyse nurodyti terminai skaičiuojami nuo visų arba papildytų (patikslintų) dokumentų gavimo dienos.
11. Pasikeitus licencijoje nurodytai informacijai (išskyrus licencijos turėtojo juridinio asmens ar kitos organizacijos, ar šio juridinio asmens ar kitos organizacijos padalinio kodą), licencijos turėtojas ne vėliau kaip per 10 darbo dienų nuo duomenų pasikeitimo turi pateikti Agentūrai motyvuotą prašymą dėl licencijos patikslinimo. Agentūra, gavusi šį prašymą ir patikrinusi fizinio ar juridinio asmens, kitos organizacijos ar šio juridinio asmens ar kitos organizacijos padalinio duomenis, sprendimą patikslinti licenciją priima per 5 darbo dienas nuo prašymo gavimo dienos. Apie šį sprendimą licencijos turėtojas informuojamas ne vėliau kaip per 3 darbo dienas nuo jo priėmimo dienos.
12. Agentūra, patikrinusi prašymą ir kitus dokumentus, kurių reikia licencijai patikslinti, ir nustačiusi, kad prašymas nevisiškai, neteisingai užpildytas ar jame pateikti neteisingi duomenys arba pateikti ne visi dokumentai, kurių reikia licencijai patikslinti, arba jie neatitinka dokumentams keliamų reikalavimų, ne vėliau kaip per 3 darbo dienas nuo prašymo ir dokumentų, kurių reikia licencijai papildyti arba patikslinti, gavimo dienos raštu ar elektroninėmis priemonėmis apie tai praneša licencijos turėtojui, pateikusiam prašymą dėl licencijos patikslinimo. Licencijos turėtojas teikti trūkstamus dokumentus ar duomenis patikslinti gali ne vėliau kaip per 30 darbo dienų nuo Agentūros pateiktos informacijos gavimo dienos. Pateikus ne visus, nevisiškai ar neteisingai užpildytus dokumentus, šio straipsnio 11 dalyje nurodytas terminas skaičiuojamas nuo visų arba papildytų (patikslintų) dokumentų gavimo dienos.
13. Agentūra licencijas registruoja jos nustatyta tvarka patvirtintame elektroniniame žurnale.
14. Licencijos galiojimo terminas – vieni metai. Licencijos galiojimo terminas nepratęsiamas.
15. Informacija apie licencijų išdavimą skelbiama Agentūros interneto svetainėje.

Cited law (Baudžiamasis kodeksas), 199 straipsnis today:
199 straipsnis. Kontrabanda
1. Tas, kas per Lietuvos Respublikos valstybės sieną gabendamas privalomus pateikti muitinei daiktus, kurių vertė viršija 150 MGL, bet neviršija 400 MGL dydžio sumos, nepateikė jų muitinės kontrolei ar kitaip šios kontrolės išvengė,
baudžiamas bauda arba laisvės atėmimu iki ketverių metų.
2. Tas, kas per Lietuvos Respublikos valstybės sieną gabendamas privalomus pateikti muitinei daiktus, kurių vertė viršija 400 MGL, bet neviršija 900 MGL dydžio sumos, nepateikė jų muitinės kontrolei ar kitaip šios kontrolės išvengė,
baudžiamas bauda arba laisvės atėmimu iki šešerių metų.
3. Tas, kas per Lietuvos Respublikos valstybės sieną gabendamas privalomus pateikti muitinei daiktus, kurių vertė viršija 900 MGL dydžio sumą, nepateikė jų muitinės kontrolei ar kitaip šios kontrolės išvengė arba neturėdamas leidimo per Lietuvos Respublikos valstybės sieną gabeno kilnojamąsias kultūros vertybes ar antikvarinius daiktus,
baudžiamas bauda arba laisvės atėmimu iki aštuonerių metų.
4. Tas, kas per Lietuvos Respublikos valstybės sieną gabendamas privalomus pateikti muitinei daiktus nepateikė jų muitinės kontrolei ar kitaip šios kontrolės išvengė, jeigu tai sukėlė realią grėsmę žmogaus gyvybei ar sveikatai, nacionaliniam saugumui užtikrinti svarbios įmonės veiklai arba sutrikdė saugų transporto eismą, arba padarė didelę turtinę žalą,
baudžiamas laisvės atėmimu nuo dvejų iki aštuonerių metų.
5. Už šiame straipsnyje numatytas veikas atsako ir juridinis asmuo.

OLDER EDITION (2021-10-23) of the cited article:
199 straipsnis. Kontrabanda
1. Tas, kas per Lietuvos Respublikos valstybės sieną gabendamas privalomus pateikti muitinei daiktus, kurių vertė viršija 150 MGL, bet neviršija 250 MGL dydžio sumos, nepateikė jų muitinės kontrolei ar kitaip šios kontrolės išvengė,
baudžiamas bauda arba laisvės atėmimu iki ketverių metų.
2. Tas, kas nepateikdamas muitinės kontrolei ar kitaip jos išvengdamas arba neturėdamas leidimo per Lietuvos Respublikos valstybės sieną gabeno Lietuvos Respublikos tam tikrų dopingo medžiagų kontrolės įstatyme nurodytas medžiagas,
baudžiamas bauda arba areštu, arba laisvės atėmimu iki šešerių metų.
3. Tas, kas per Lietuvos Respublikos valstybės sieną gabendamas privalomus pateikti muitinei daiktus, kurių vertė viršija 250 MGL dydžio sumą, nepateikė jų muitinės kontrolei ar kitaip šios kontrolės išvengė arba neturėdamas leidimo per Lietuvos Respublikos valstybės sieną gabeno kilnojamąsias kultūros vertybes ar antikvarinius daiktus,
baudžiamas bauda arba laisvės atėmimu iki aštuonerių metų.
4. Tas, kas nepateikdamas muitinės kontrolei ar kitaip jos išvengdamas arba neturėdamas leidimo per Lietuvos Respublikos valstybės sieną gabeno šaunamuosius ginklus, šaudmenis, sprogmenis, sprogstamąsias, radioaktyviąsias medžiagas ar kitas strategines prekes, nuodingąsias, stipriai veikiančias, narkotines, psichotropines medžiagas arba narkotinių ar psichotropinių medžiagų pirmtakus (prekursorius),
baudžiamas laisvės atėmimu nuo trejų iki dešimties metų.
5. Už šiame straipsnyje numatytas veikas atsako ir juridinis asmuo.

Cited law (where the old text stands now), 276^4 straipsnis today:
276^4 straipsnis. Lietuvos Respublikos tam tikrų dopingo medžiagų kontrolės įstatyme nurodytų medžiagų kontrabanda
1. Tas, kas nepateikdamas muitinės kontrolei ar kitaip jos išvengdamas arba neturėdamas leidimo per Lietuvos Respublikos valstybės sieną gabeno ar siuntė Lietuvos Respublikos tam tikrų dopingo medžiagų kontrolės įstatyme nurodytas medžiagas turėdamas tikslą jas parduoti ar kitaip platinti,
baudžiamas bauda arba areštu, arba laisvės atėmimu iki šešerių metų.
2. Tas, kas padarė šio straipsnio 1 dalyje numatytą veiką, jeigu tai sukėlė realią grėsmę žmogaus gyvybei ar sveikatai, nacionaliniam saugumui užtikrinti svarbios įmonės veiklai arba sutrikdė saugų transporto eismą, arba padarė didelę turtinę žalą,
baudžiamas laisvės atėmimu nuo dvejų iki šešerių metų.
3. Už šiame straipsnyje numatytą veiką atsako ir juridinis asmuo.

OLDER EDITION (2020-07-01) of the citing provision (6 str. 1 d. 1 p.):
1. Pareiškėjas, norintis gauti licenciją šio įstatymo 5 straipsnio 1 dalies 1 ir 2 punktuose nurodytiems produktams importuoti, turi būti nepriekaištingos reputacijos. Nepriekaištingos reputacijos asmeniu nelaikoma, jeigu pareiškėjas – fizinis asmuo arba pareiškėjo – juridinio asmens ar kitos organizacijos – vadovas:
1) teistas už nusikalstamas veikas, nurodytas Lietuvos Respublikos baudžiamojo kodekso 199 straipsnio 2 dalyje ir 259–268 straipsniuose, ir teistumas neišnykęs arba nepanaikintas;
2) teistas už kitą tyčinę nusikalstamą veiką, išskyrus šios dalies 1 punkte nurodytas nusikalstamas veikas, ir teistumas neišnykęs arba nepanaikintas;
3) jam Lietuvos Respublikos organizuoto nusikalstamumo prevencijos įstatymo nustatyta tvarka skirtas vienas ar keli teismo įpareigojimai, – kol galioja teismo įpareigojimai;
4) per pastaruosius metus nustatyta tvarka pripažintas padaręs administracinį nusižengimą, nurodytą Lietuvos Respublikos administracinių nusižengimų kodekso 65, 67, 71, 339 ir 340 straipsniuose.

### 658509887e8f
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „199 straipsnio 2 dalyje“ veda į  baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. 199 str. 2 d., bet tekstas, kuris ten buvo 2021-10-23 redakcijoje, dabar yra 276^4 str. 1 d.
Reference: „199 straipsnio 2 dalyje“ at 6 str. 1 d. 1 p.

---

## Lietuvos Respublikos azartinių lošimų įstatymas
Citing article, whole:
11 straipsnis. Nepriekaištinga reputacija
1. Ketinanti gauti licenciją organizuoti lošimus bendrovė (dokumentų licencijai gauti pateikimo metu) ir tokią licenciją turinti bendrovė privalo būti nepriekaištingos reputacijos.
2. Šio įstatymo 6 straipsnio 1 dalies 2, 3, 3^1 ir 3^2 punktuose ir 2 dalies 3 punkte nurodyti asmenys, lošimo namų (kazino), bingo, automatų salonų, totalizatoriaus ir lažybų punktų, nuotolinių lošimų organizavimo vadovai, jų pavaduotojai, lošėjus aptarnaujančio personalo darbuotojai turi būti nepriekaištingos reputacijos.
>>> 3. Fizinis asmuo, išskyrus šio įstatymo [[6 straipsnio 1 dalies 3^1 ir 3^2 punktuose]] nurodytus asmenis, laikomas nepriekaištingos reputacijos, išskyrus atvejus, kai:
1) jis yra pripažintas kaltu padaręs Lietuvos Respublikos baudžiamajame kodekse numatytą sunkų arba labai sunkų nusikaltimą ar bet kurį iš šių nusikaltimų atitinkančią nusikalstamą veiką pagal kitų valstybių baudžiamuosius įstatymus ir po asmens teistumo išnykimo arba panaikinimo nepraėjo 8 metai;
2) jis yra pripažintas kaltu padaręs Baudžiamajame kodekse numatytą nesunkų arba apysunkį nusikaltimą nuosavybei, turtinėms teisėms ir turtiniams interesams, ekonomikai ir verslo tvarkai, finansų sistemai, teisingumui, visuomenės saugumui, valstybės tarnybai ir viešiesiems interesams ar bet kurį iš šių nusikaltimų atitinkančią nusikalstamą veiką pagal kitų valstybių baudžiamuosius įstatymus ir po asmens teistumo išnykimo arba panaikinimo nepraėjo 5 metai;
3) jis yra pripažintas kaltu padaręs kitą, negu nurodyta šios dalies 1 ir 2 punktuose, Baudžiamajame kodekse arba kitų valstybių baudžiamuosiuose įstatymuose numatytą nusikalstamą veiką ir nuo bausmės atlikimo, bausmės vykdymo atidėjimo ar atleidimo nuo bausmės atlikimo dienos nepraėjo 3 metai;
4) jis yra uždraustos organizacijos narys ar kelia grėsmę valstybės saugumui.
4. Šio įstatymo 6 straipsnio 1 dalies 3^1 ir 3^2 punktuose nurodyti asmenys laikomi nepriekaištingos reputacijos, išskyrus atvejus, kai jie yra pripažinti kaltais dėl Baudžiamajame kodekse numatyto sunkaus, labai sunkaus arba tyčinio nusikaltimo nuosavybei, turtinėms teisėms ir turtiniams interesams, ekonomikai ir verslo tvarkai, finansų sistemai, teisingumui, visuomenės saugumui, valstybės tarnybai ir viešiesiems interesams ar juos atitinkančių nusikalstamų veikų pagal kitų valstybių baudžiamuosius įstatymus ir turi neišnykusį ar nepanaikintą teistumą, yra uždraustos organizacijos nariai ar kelia grėsmę valstybės saugumui.
5. Bendrovė laikoma nepriekaištingos reputacijos, išskyrus atvejus, kai:
1) ji yra pripažinta kalta dėl Baudžiamajame kodekse numatyto sunkaus arba labai sunkaus nusikaltimo nuosavybei, turtinėms teisėms ir turtiniams interesams, ekonomikai ir verslo tvarkai, finansų sistemai, valstybės tarnybai ir viešiesiems interesams, teisingumui, visuomenės saugumui, valdymo tvarkai ar dėl juos atitinkančių nusikalstamų veikų padarymo pagal kitų valstybių baudžiamuosius įstatymus ir nuo teistumo išnykimo ar panaikinimo dienos nepraėjo 8 metai;
2) šio įstatymo 6 straipsnio 1 dalies 2, 3 punktuose ir 2 dalies 3 punkte nurodyti asmenys yra pripažinti kaltais padarę Baudžiamajame kodekse numatytą sunkų arba labai sunkų nusikaltimą ar bet kurį iš šių nusikaltimų atitinkančią nusikalstamą veiką pagal kitų valstybių baudžiamuosius įstatymus ir nuo asmens teistumo išnykimo ar panaikinimo dienos nepraėjo 8 metai ar šio įstatymo 6 straipsnio 1 dalies 2, 3 punktuose ir 2 dalies 3 punkte nurodyti asmenys yra uždraustos organizacijos nariai;
3) šio įstatymo 6 straipsnio 1 dalies 2, 3 punktuose ir 2 dalies 3 punkte nurodyti asmenys yra pripažinti kaltais padarę Baudžiamajame kodekse numatytą nesunkų arba apysunkį nusikaltimą nuosavybei, turtinėms teisėms ir turtiniams interesams, ekonomikai ir verslo tvarkai, finansų sistemai, valstybės tarnybai ir viešiesiems interesams, teisingumui, visuomenės saugumui ar bet kurį iš šių nusikaltimų atitinkančią nusikalstamą veiką pagal kitų valstybių baudžiamuosius įstatymus ir po asmens teistumo išnykimo arba panaikinimo nepraėjo 5 metai;
4) šio įstatymo 6 straipsnio 1 dalies 2, 3 punktuose ir 2 dalies 3 punkte nurodyti asmenys yra pripažinti kaltais padarę kitą, negu nurodyta šios dalies 2 ir 3 punktuose, Baudžiamajame kodekse arba kitų valstybių baudžiamuosiuose įstatymuose numatytą nusikalstamą veiką ir nuo bausmės atlikimo, bausmės vykdymo atidėjimo ar atleidimo nuo bausmės atlikimo dienos nepraėjo 3 metai;
5) šio įstatymo 6 straipsnio 1 dalies 3^1 ir 3^2 punktuose nurodyti asmenys yra pripažinti kaltais dėl Baudžiamajame kodekse numatyto sunkaus, labai sunkaus nusikaltimo arba tyčinio nusikaltimo nuosavybei, turtinėms teisėms ir turtiniams interesams, ekonomikai ir verslo tvarkai, finansų sistemai, teisingumui, visuomenės saugumui, valstybės tarnybai ir viešiesiems interesams ar juos atitinkančių nusikalstamų veikų pagal kitų valstybių baudžiamuosius įstatymus ir turi neišnykusį ar nepanaikintą teistumą, yra uždraustos organizacijos nariai ar kelia grėsmę valstybės saugumui;
6) šios bendrovės akcininkas (juridinis asmuo) yra bendrovė, kuriai licencijos organizuoti lošimus galiojimas panaikintas pagal šio įstatymo 7^2 straipsnio 8 dalies 1, 4, 5 ir 6 punktus ir nuo licencijos galiojimo panaikinimo nepraėjo 5 metai.

Cited law (Lietuvos Respublikos azartinių lošimų įstatymas), 6 straipsnis today:
6 straipsnis. Licencijos organizuoti lošimus išdavimas ir patikslinimas
1. Bendrovė, norinti gauti licenciją organizuoti lošimus, Priežiūros tarnybai pateikia šios tarnybos nustatytos formos prašymą išduoti licenciją organizuoti lošimus (toliau – prašymas išduoti licenciją). Kartu su prašymu išduoti licenciją pateikiami Lošimų licencijavimo taisyklėse nurodyti dokumentai, kuriais patvirtinami šie duomenys ir informacija:
1) dokumentai, kuriais patvirtinamas šio įstatymo 13 straipsnyje nurodytas įstatinio kapitalo suformavimas pinigais, apmokėjimas ir disponavimas juo;
2) duomenys apie bendrovės akcininką kontroliuojantį (kontroliuojančius) asmenį (asmenis);
3) duomenys apie bendrovės akcininkus, stebėtojų tarybos, valdybos narius, bendrovės vadovą, vadovo pavaduotoją, finansinę apskaitą tvarkančius asmenis;
3^1) duomenys apie fizinius asmenis, kurie yra kontroliuojantys asmenys:
a) pelno siekiančio juridinio asmens ar pelno siekiančiose juridinio asmens statuso neturinčiose organizacijose, kuriose kontroliuojančiais asmenimis yra bendrovės stebėtojų tarybos, valdybos nariai, bendrovės vadovas, vadovo pavaduotojas, filialo vadovas, bendrovę kontroliuojantys, jos finansinę apskaitą tvarkantys asmenys;
b) juridinio asmens ar juridinio asmens statuso neturinčiose organizacijose, įsteigtose ar veikiančiose de facto siekiant turtinės naudos bendrovės stebėtojų tarybos, valdybos nariams, bendrovės vadovui, vadovo pavaduotojui, filialo vadovui, bendrovę kontroliuojantiems, jos finansinę apskaitą tvarkantiems asmenims;
3^2) duomenys apie fizinius asmenis, juridinius asmenis, organizacijas, neturinčias juridinio asmens teisių, ar jų filialus, pasitelktus lošimų veiklos leidime nurodomai lošimų organizavimo veiklai vykdyti ar konsultavimui dėl šios veiklos vykdymo;
4) Neteko galios nuo 2024-11-01
5) dokumentai ir informacija apie bendrovės akcininkų lėšų, naudotų bendrovės vardinėms akcijoms įsigyti, kilmę (pinigų gavimo šaltinius);
6) rašytinis patvirtinimas, kad bendrovė atitinka šio įstatymo 10 straipsnio 4 ir 14 dalyse ir 14 straipsnyje nustatytus reikalavimus;
7) paskutinių ir einamųjų metų finansinių ataskaitų rinkiniai kartu su auditoriaus išvadomis (jeigu lošimų veikla numato verstis veikianti bendrovė) ar bendrovės balansas (jeigu lošimų veikla ketina verstis įsteigta nauja ir veiklos nevykdžiusi bendrovė). Paskutinių metų finansinių ataskaitų rinkinys kartu su auditoriaus išvada pateikiamas tik tuo atveju, jeigu Akcinių bendrovių įstatyme nustatyta tvarka bendrovė šios informacijos nėra pateikusi Juridinių asmenų registro tvarkytojui.
2. Jeigu prašymą išduoti licenciją pateikia užsienio bendrovės – kitoje valstybėje narėje pagal tos valstybės narės teisės aktus įsteigto bet kokios teisinės formos jurid […]
1) valstybės narės, kurioje užsienio bendrovė yra įsteigta, institucijos, suteikusios teisę užsienio bendrovei vykdyti lošimų veiklą toje valstybėje narėje, rašytinis pat […]
2) užsienio bendrovės rašytinis įsipareigojimas, kad įsteigtas filialas finansinės apskaitos ir kitus su filialo vykdoma veikla susijusius dokumentus tvarkys ir laikys fi […]
3) duomenys apie filialo vadovą.
3. Priežiūros tarnyba, gavusi šio straipsnio 1 ir 2 dalyse nurodytus dokumentus ir duomenis, ne vėliau kaip per 3 darbo dienas nuo prašymo išduoti licenciją gavimo dienos […]
4. Priežiūros tarnyba, gavusi šio straipsnio 1, 2 ir 3 dalyse nurodytus dokumentus ir duomenis, ne vėliau kaip per 7 darbo dienas nuo prašymo išduoti licenciją gavimo die […]
5. Priežiūros tarnyba per 7 darbo dienas nuo visų šio straipsnio 1, 2 ir 3 dalyse nurodytų tinkamų dokumentų ir informacijos gavimo dienos turi:
1) kreiptis į Įtariamųjų, kaltinamųjų ir nuteistųjų registro tvarkytoją, siekdama patikrinti, ar bendrovė, ar šio straipsnio 1 dalies 2, 3, 3^1 ir^ 3^2 punktuose ir 2 dal […]
2) kreiptis į Lietuvos Respublikos valstybės saugumo departamentą dėl išvadų, ar šio straipsnio 1 dalies 2, 3, 3^1 ir 3^2 punktuose ir 2 dalies 3 punkte nurodyti asmenys  […]
3) kreiptis į Finansinių nusikaltimų tyrimo tarnybą prie Vidaus reikalų ministerijos dėl turimos neigiamos informacijos apie bendrovę ir šio straipsnio 1 dalies 2, 3, 3^1 […]
4) patikrinti, ar bendrovė neturi mokestinių nepriemokų Lietuvos Respublikos valstybės biudžetui, savivaldybių biudžetams ar fondams, į kuriuos mokamus mokesčius administ […]
5^1. Priežiūros tarnyba, vertindama bendrovės, šio straipsnio 1 dalies 2, 3, 3^1 ir 3^2 punktuose ir 2 dalies 3 punkte nurodytų asmenų atitiktį šio įstatymo 11 straipsnyj […]
6. Šio straipsnio 5 dalies 1, 2 ir 3 punktuose nurodytos institucijos pagal kompetenciją turi pateikti išvadas Priežiūros tarnybai ne vėliau kaip per 20 darbo dienų nuo k […]
7. Licencija organizuoti lošimus išduodama arba rašytinis motyvuotas atsisakymas išduoti licenciją pateikiamas per 30 dienų nuo visų tinkamai įformintų dokumentų, kurių r […]
8. Priežiūros tarnyba sprendimo dėl licencijos organizuoti lošimus išdavimo priėmimo dieną licencijos duomenis įrašo į Licencijų informacinę sistemą, apie išduotą licenci […]
9. Licencija organizuoti lošimus išduodama neterminuotam laikui.
10. Priežiūros tarnyba ne vėliau kaip per 5 darbo dienas nuo licencijos organizuoti lošimus išdavimo ar patikslinimo dienos praneša Finansinių nusikaltimų tyrimo tarnybai […]
11. Pasikeitus bendrovės pavadinimui, kodui, buveinės adresui, ne vėliau kaip per 5 darbo dienas nuo duomenų pasikeitimo dienos bendrovė privalo pranešti Priežiūros tarny […]
12. Priežiūros tarnyba, gavusi bendrovės prašymą patikslinti licenciją organizuoti lošimus, ją patikslina ne vėliau kaip per 5 darbo dienas.

### c7f1afaf8e1b
Tool says: the cited place does not exist in the same law.
Details: „6 straipsnio 1 dalies 3^1 ir 3^2 punktuose“ → Lietuvos Respublikos azartinių lošimų įstatymas 6 str. 1 d. 3^2 p.
Reference: „6 straipsnio 1 dalies 3^1 ir 3^2 punktuose“ at 11 str. 3 d.

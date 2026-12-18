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
{"id": "0123456789ab", "fact": "yes", "defect": "no", "quote": "...", "why": "...", "other": "any OTHER broken reference, wrong number, contradiction or drafting mistake you notice in the text shown: article, copied words, what is wrong; empty if none", "more": ""}

---

## Lietuvos Respublikos elektros energetikos įstatymas
Citing article, long: the part in question whole, the rest shortened:
43 straipsnis. Visuomeninis elektros energijos tiekimas
1. Visuomeninis tiekėjas privalo sudaryti sutartis ir šioje dalyje nurodytais terminais tiekti elektros energiją visuomenine elektros energijos kaina jam išduotoje licenc […]
1) 2026 m. sausio 1 d. – visiems buitiniams vartotojams, kurių faktinis elektros energijos suvartojimas objekte laikotarpiu nuo 2024 m. sausio 1 d. iki 2024 m. gruodžio 3 […]
2) 2026 m. liepos 1 d. – visiems buitiniams vartotojams, kurių faktinis elektros energijos suvartojimas objekte laikotarpiu nuo 2025 m. sausio 1 d. iki 2025 m. gruodžio 3 […]
3) 2027 m. liepos 1 d. – visiems buitiniams vartotojams, kurių faktinis elektros energijos suvartojimas objekte laikotarpiu nuo 2026 m. sausio 1 d. iki 2026 m. gruodžio 3 […]
4) 2028 m. liepos 1 d. – visiems buitiniams vartotojams, kurių faktinis elektros energijos suvartojimas objekte laikotarpiu nuo 2027 m. sausio 1 d. iki 2027 m. gruodžio 3 […]
5) 2030 m. sausio 1 d. – visiems likusiems vartotojams, kuriems elektros energija tiekiama visuomenine elektros energijos kaina.
2. Visuomeninis tiekėjas:
1) ne vėliau kaip iki 2025 m. birželio 1 d. raštu ir (ar) elektroninių ryšių priemonėmis informuoja šio straipsnio 1 dalies 1 punkte nurodytus vartotojus apie sutarties s […]
2) elektroninių ryšių priemonėmis pateikdamas vartotojų objektų numerius ne vėliau kaip iki 2025 m. birželio 1 d. informuoja skirstomųjų tinklų operatorių apie šio straip […]
3) ne vėliau kaip iki 2026 m. kovo 1 d. raštu ir (ar) elektroninių ryšių priemonėmis informuoja šio straipsnio 1 dalies 2 punkte nurodytus vartotojus apie sutarties su vi […]
4) elektroninių ryšių priemonėmis pateikdamas vartotojų objektų numerius ne vėliau kaip iki 2026 m. kovo 1 d. informuoja skirstomųjų tinklų operatorių apie šio straipsnio […]
5) ne vėliau kaip iki 2027 m. kovo 1 d. raštu ir (ar) elektroninių ryšių priemonėmis informuoja šio straipsnio 1 dalies 3 punkte nurodytus vartotojus apie sutarties su vi […]
6) elektroninių ryšių priemonėmis pateikdamas vartotojų objektų numerius ne vėliau kaip iki 2027 m. kovo 1 d. informuoja skirstomųjų tinklų operatorių apie šio straipsnio […]
7) ne vėliau kaip iki 2028 m. kovo 1 d. raštu ir (ar) elektroninių ryšių priemonėmis informuoja šio straipsnio 1 dalies 4 punkte nurodytus vartotojus apie sutarties su vi […]
8) elektroninių ryšių priemonėmis pateikdamas vartotojų objektų numerius ne vėliau kaip iki 2028 m. kovo 1 d. informuoja skirstomųjų tinklų operatorių apie šio straipsnio […]
9) ne vėliau kaip iki 2029 m. kovo 1 d. raštu ir (ar) elektroninių ryšių priemonėmis informuoja šio straipsnio 1 dalies 5 punkte nurodytus vartotojus apie sutarties su vi […]
10) elektroninių ryšių priemonėmis pateikdamas vartotojų objektų numerius ne vėliau kaip iki 2029 m. kovo 1 d. informuoja skirstomųjų tinklų operatorių apie šio straipsni […]
>>> 11) šios dalies 1–8 punktuose nurodytais terminais raštu ir (ar) elektroninių ryšių priemonėmis informuoja šio straipsnio 1 dalyje nurodytus vartotojus, kad skirstomųjų tinklų operatorius šio straipsnio [[3 dalyje]] nustatyta tvarka perduos jų asmens duomenis nepriklausomiems tiekėjams pasiūlymų dėl elektros energijos pirkimo–pardavimo ir persiuntimo paslaugos teikimo sutarties su vartotoju sudarymo pateikimo tikslu, nurodant, kokie asmens duomenys bus perduoti to pageidaujantiems nepriklausomiems tiekėjams, ir apie tai, kad šie vartotojai turi teisę pranešti skirstomųjų tinklų operatoriui apie savo nesutikimą dėl jų asmens duomenų perdavimo nepriklausomiems tiekėjams;
12) elektroninių ryšių priemonėmis pateikdamas vartotojų objektų numerius šios dalies 1–8 punktuose nurodytais terminais informuoja skirstomųjų tinklų operatorių apie šio […]
3. Skirstomųjų tinklų operatorius:
1) iš visuomeninio tiekėjo gavęs informaciją apie numatomą elektros energijos tiekimo visuomenine elektros energijos kaina nutraukimą konkretiems šio straipsnio 1 dalies  […]
2) iš visuomeninio tiekėjo gavęs informaciją apie numatomą elektros energijos tiekimo visuomenine elektros energijos kaina nutraukimą konkretiems šio straipsnio 1 dalies  […]
3) iš visuomeninio tiekėjo gavęs informaciją apie numatomą elektros energijos tiekimo visuomenine elektros energijos kaina nutraukimą konkretiems šio straipsnio 1 dalies  […]
4) iš visuomeninio tiekėjo gavęs informaciją apie numatomą elektros energijos tiekimo visuomenine elektros energijos kaina nutraukimą konkretiems šio straipsnio 1 dalies  […]
5) iš visuomeninio tiekėjo gavęs informaciją apie numatomą elektros energijos tiekimo visuomenine elektros energijos kaina nutraukimą konkretiems šio straipsnio 1 dalies  […]
6) nepriklausomiems tiekėjams perduoda vartotojų, kurių elektros įrenginiai pirmą kartą prie skirstomųjų tinklų prijungiami po 2029 m. kovo 1 d., duomenis, nurodytus šios […]
7) iš visuomeninio tiekėjo gavęs šio straipsnio 2 dalies 12 punkte nurodytą informaciją ne anksčiau kaip kiekvienų einamųjų metų balandžio 1 dieną duomenų teikimo sutarty […]
4. Skirstomųjų tinklų operatorius neteikia vartotojų duomenų nepriklausomam tiekėjui, jeigu vartotojas nesutinka, kad jo duomenys būtų perduoti, ir:
1) apie tai jis ne vėliau kaip iki 2025 m. birželio 30 d. praneša skirstomųjų tinklų operatoriui, jeigu apie sutarties su visuomeniniu tiekėju nutraukimą vartotojas buvo  […]
2) apie tai jis ne vėliau kaip iki 2026 m. kovo 31 d. praneša skirstomųjų tinklų operatoriui, jeigu apie sutarties su visuomeniniu tiekėju nutraukimą vartotojas buvo info […]
3) apie tai jis ne vėliau kaip iki 2027 m. kovo 31 d. praneša skirstomųjų tinklų operatoriui, jeigu apie sutarties su visuomeniniu tiekėju nutraukimą vartotojas buvo info […]
4) apie tai jis ne vėliau kaip iki 2028 m. kovo 31 d. praneša skirstomųjų tinklų operatoriui, jeigu apie sutarties su visuomeniniu tiekėju nutraukimą vartotojas buvo info […]
5) apie tai jis ne vėliau kaip iki 2029 m. kovo 31 d. praneša skirstomųjų tinklų operatoriui, jeigu apie sutarties su visuomeniniu tiekėju nutraukimą vartotojas buvo info […]
6) apie tai jis ne vėliau kaip iki atitinkamų einamųjų metų kovo 31 dienos praneša skirstomųjų tinklų operatoriui, jeigu apie vartotojų duomenų perdavimą nepriklausomiems […]
5. Skirstomųjų tinklų operatorius nepriklausomiems tiekėjams perduoda:
1) šio straipsnio 3 dalies 1 punkte nurodytus duomenis skirstomųjų tinklų operatorius perduoda nepriklausomiems tiekėjams ne anksčiau kaip 2025 m. liepos 1 d., kai apie s […]
2) šio straipsnio 3 dalies 2 punkte nurodytus duomenis skirstomųjų tinklų operatorius perduoda nepriklausomiems tiekėjams ne anksčiau kaip 2026 m. balandžio 1 d., kai api […]
3) šio straipsnio 3 dalies 3 punkte nurodytus duomenis skirstomųjų tinklų operatorius perduoda nepriklausomiems tiekėjams ne anksčiau kaip 2027 m. balandžio 1 d., kai api […]
4) šio straipsnio 3 dalies 4 punkte nurodytus duomenis skirstomųjų tinklų operatorius perduoda nepriklausomiems tiekėjams ne anksčiau kaip 2028 m. balandžio 1 d., kai api […]
5) šio straipsnio 3 dalies 5 punkte nurodytus duomenis skirstomųjų tinklų operatorius perduoda nepriklausomiems tiekėjams ne anksčiau kaip 2029 m. balandžio 1 d., kai api […]
6) šio straipsnio 3 dalies 7 punkte nurodytus duomenis skirstomųjų tinklų operatorius perduoda nepriklausomiems tiekėjams ne anksčiau kaip kiekvienų einamųjų metų balandž […]
6. Kai vartotojo duomenys šio straipsnio nustatyta tvarka yra perduoti nepriklausomam tiekėjui, apie savo nesutikimą tvarkyti vartotojo duomenis vartotojas informuoja kon […]
7. Nepriklausomi tiekėjai šiame straipsnyje nustatyta tvarka gautus vartotojų duomenis turi teisę tvarkyti (įskaitant teisę ir pareigą juos saugoti) tiek, kiek to reikia  […]
8. Buitinių vartotojų, kuriems garantinis tiekimas užtikrinamas dėl to, kad jų pasirinktas nepriklausomas tiekėjas nevykdo prisiimtų įsipareigojimų tiekti elektros energi […]
9. Nepriklausomi tiekėjai turi naudotis tik aktualiais skirstomųjų tinklų operatoriaus nepriklausomiems tiekėjams perduotais vartotojų duomenimis.
10. Kol šiame straipsnyje nustatyta tvarka ir terminais skirstomųjų tinklų operatorius vartotojų duomenų neperdavė nepriklausomiems tiekėjams, visuomeniniam tiekėjui drau […]
11. Jeigu vienas asmuo vykdo visuomeninio tiekimo veiklą ir nepriklausomo tiekimo veiklą, šis asmuo negali naudotis jo valdomais visuomeninio tiekimo veiklos vartotojų du […]
12. Buitiniams vartotojams, nepasirinkusiems nepriklausomo elektros energijos tiekėjo, ar kai jų pasirinktas nepriklausomas tiekėjas nevykdo prisiimtų įsipareigojimų tiek […]
13. Tinklų operatorius ne vėliau kaip prijungimo prie elektros tinklų dieną informuoja buitinį vartotoją, nepasirinkusį nepriklausomo tiekėjo, apie visuomeninį tiekėją, u […]
14. Visuomeninis tiekėjas neprivalo vykdyti šiame straipsnyje nurodytų reikalavimų, jeigu tai padaryti trukdo nuo visuomeninio tiekėjo nepriklausančios aplinkybės, tarp j […]
15. Buitiniai vartotojai, kurie yra sudarę elektros energijos pirkimo–pardavimo ir persiuntimo paslaugos teikimo sutartis su nepriklausomu tiekėju ir kurių faktinis elekt […]
16. Buitiniai vartotojai, kurie yra sudarę elektros energijos pirkimo–pardavimo ir persiuntimo paslaugos teikimo sutartis su nepriklausomu tiekėju ir kurių faktinis elekt […]
17. Buitiniai vartotojai, kurie yra sudarę elektros energijos pirkimo–pardavimo ir persiuntimo paslaugos teikimo sutartis su nepriklausomu tiekėju ir kurių faktinis elekt […]
18. Šio įstatymo 69 straipsnio 14 ir 15 dalyse nurodyti vartotojai, kurie yra sudarę elektros energijos pirkimo–pardavimo sutartis arba elektros energijos pirkimo–pardavi […]
19. Kai pažeidžiamo vartotojo, kuris turi teisę į visuomeninį elektros energijos tiekimą šiame straipsnyje nustatyta tvarka, su nepriklausomu tiekėju sudarytoje fiksuotos […]

### b0f2c0d46138
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 43 str. 2 d. 11 p. siunčia į 43 str. 3 d., o 43 str. 3 d. 7 p. ( elektros energetikos įstatymas) siunčia atgal į 43 str. 2 d. 12 p.
Reference: „3 dalyje“ at 43 str. 2 d. 11 p.
The other provision (43 str. 3 d. 7 p.): 7) iš visuomeninio tiekėjo gavęs šio straipsnio 2 dalies 12 punkte nurodytą informaciją ne anksčiau kaip kiekvienų einamųjų metų balandžio 1 dieną duomenų teikimo sutartyje nustatyta tvarka perduoda visiems to pageidaujantiems nepriklausomiems tiekėjams šio straipsnio 1 dalyje nurodytų vartotojų duomenis: objekto numerį, objekto adresą, kontaktinę informaciją: telefono ryšio numerį ir elektroninio pašto adresą, jeigu tokius duomenis skirstomųjų tinklų operatorius turi, vartotojo pasirinktą tarif
Adopted / register number of the citing law: Lietuvos Respublikos elektros energetikos įstatymas

---

## Byla Nr. 19/2017 LIETUVOS RESPUBLIKOS KONSTITUCINIS TEISMAS Lietuvos Respublikos vardu
Citing article, whole:
>>> iki 2017 m. birželio 6 d., tačiau tiek VSDF valdybos Vilniaus skyrius 2017 m.

### x860d725b285
Tool says: a time limit has passed.
Details: terminas 2017-06-06 ankstesnis už priėmimo datą 2018-12-19 | limit: 2017-06-06, adopted: 2018-12-19
Adopted / register number of the citing law: Byla Nr. 19/2017 LIETUVOS RESPUBLIKOS KONSTITUCINIS TEISMAS Lietuvos Respublikos vardu

---

## LIETUVOS RESPUBLIKOS BRANDUOLINĖS SAUGOS ĮSTATYMO NR. XI-1539 2, 3, 9, 11, 14, 17, 22, 25, 26, 27, 28, 30, 32, 35, 36, 38, 39, 41, 42, 50 STRAIPSNIŲ, SEPTINTOJO
Citing article, long: the part in question whole, the rest shortened:
13 straipsnis. 32 straipsnio pakeitimas
1. Pakeisti 32 straipsnio 7 dalį ir ją išdėstyti taip:
„7. Branduolinės energetikos objektus eksploatuojantys licencijos turėtojai periodiškumu, nurodytu šio straipsnio 7^1 dalyje, turi atlikti šių objektų periodinę saugos an […]
1) periodinės saugos analizės ir pagrindimo metu turi būti nustatyta, ar, atsižvelgiant į branduolinės energetikos objekto aikštelės ir (arba) jos aplinkos pasikeitimus,  […]
2) periodinės saugos analizės ir pagrindimo metu licencijos turėtojas turi išanalizuoti naujausių mokslinių tyrimų rezultatus, tarptautinių branduolinės saugos standartų  […]
3) periodinės saugos analizės ir pagrindimo metu turi būti nustatyta, ar į aplinką išmetami radionuklidai, jų aktyvumas, išmetimo keliai, būdai ar taškai atitinka nustaty […]
4) periodinio saugos vertinimo ataskaitoje, vadovaujantis šio straipsnio 7^1 dalimi, turi būti nurodytas terminas, iki kurio turi būti atlikta kita periodinė saugos anali […]
2. Papildyti 32 straipsnį 7^1 dalimi:
„7^1. Branduolinės energetikos objekto periodinė saugos analizė ir pagrindimas turi būti atlikti ir periodinio saugos vertinimo ataskaita pateikta Valstybinės atominės en […]
1) ne rečiau kaip kas 10 metų po šio įstatymo 22 straipsnio 2 dalies 4 punkte nurodyto leidimo išdavimo, išskyrus šios dalies 2 ir 3 punktuose nurodytus atvejus;
2) ne rečiau kaip kas 10 metų nuo branduolinės energetikos objekto pirmosios periodinio saugos vertinimo ataskaitos suderinimo su Valstybine atominės energetikos saugos i […]
>>> 3) iki 2020 m. gruodžio 29 d. ir ne rečiau kaip kas 10 metų skaičiuojant nuo šios datos, jeigu branduolinės energetikos objekto pirmoji periodinio saugos vertinimo ataskaita nebuvo pateikta Valstybinei atominės energetikos saugos inspekcijai suderinti iki 2017 m. rugpjūčio 15 d.“
3. Papildyti 32 straipsnį 7^2 dalimi:
„7^2. Branduolinės energetikos objektų branduolinės, radiacinės ir fizinės saugos bei avarinės parengties reikalavimus, taikomus atliekant periodinę saugos analizę ir pag […]
4. Papildyti 32 straipsnį 7^3 dalimi:
„7^3. Jeigu branduolinės energetikos objekto periodinio saugos vertinimo ataskaita nėra pateikta Valstybinės atominės energetikos saugos inspekcijai suderinti terminais,  […]
1) įspėja licencijos turėtoją apie galimą licencijos sustabdymą dėl periodinio saugos vertinimo ataskaitos nepateikimo;
2) nurodo pateikti periodinio saugos vertinimo ataskaitą suderinti ir nustato vienų metų terminą, skaičiuojamą nuo šio sprendimo gavimo dienos, per kurį licencijos turėto […]
3) nurodo sustabdyti branduolinės energetikos objekto, dėl kurio periodinė saugos vertinimo ataskaita nepateikta, eksploatavimą ir nurodo sustabdymo terminą.“
5. Papildyti 32 straipsnį 7^4 dalimi:
„7^4. Šio straipsnio 7^3 dalies 1, 2 ir 3 punktuose nurodytus sprendimus Valstybinės atominės energetikos saugos inspekcijos viršininkas priima ir pateikia licencijos tur […]
6. Papildyti 32 straipsnį 7^5 dalimi:
„7^5. Licencijos galiojimas sustabdomas, jeigu per šio straipsnio 7^3 dalies 2 punkte nurodytą terminą periodinio saugos vertinimo ataskaita Valstybinei atominės energeti […]
7. Papildyti 32 straipsnį 7^6 dalimi:
„7^6. Valstybinės atominės energetikos saugos inspekcijos viršininkas priima sprendimą nesuderinti periodinio saugos vertinimo ataskaitos, jeigu ji neatitinka šio įstatym […]
8. Papildyti 32 straipsnį 7^7 dalimi:
„7^7. Jeigu Valstybinės atominės energetikos saugos inspekcijos viršininkas priima sprendimą nesuderinti periodinio saugos vertinimo ataskaitos, jis nurodo sustabdyti šio […]
9. Papildyti 32 straipsnį 7^8 dalimi:
„7^8. Jeigu Valstybinės atominės energetikos saugos inspekcijos viršininkas priima sprendimą nesuderinti periodinio saugos vertinimo ataskaitos, licencijos turėtojas, ats […]
10. Papildyti 32 straipsnį 7^9 dalimi:
„7^9 Neįgyvendinus koreguojančių priemonių, nurodytų periodinio saugos vertinimo ataskaitoje vadovaujantis šio straipsnio 7 dalies 1 punktu, šioje ataskaitoje nustatytais […]
11. Pripažinti netekusia galios 32 straipsnio 11 dalį.

### xce605731858
Tool says: a time limit has passed.
Details: terminas 2017-08-15 ankstesnis už priėmimo datą 2017-09-28 | limit: 2017-08-15, adopted: 2017-09-28
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS BRANDUOLINĖS SAUGOS ĮSTATYMO NR. XI-1539 2, 3, 9, 11, 14, 17, 22, 25, 26, 27, 28, 30, 32, 35, 36, 38, 39, 41, 42, 50 STRAIPSNIŲ, SEPTINTOJO SKYRIAUS PAVADINIMO IR 2 PRIEDO PAKEITI

---

## Lietuvos Respublikos teisėjams nesumokėtos darbo užmokesčio dalies grąžinimo įstatymas
Citing article, whole:
2 straipsnis. Laikotarpis, už kurį apskaičiuojama nesumokėta darbo užmokesčio dalis
1. Teisėjams, kurių įgaliojimai nepasibaigę iki 2008 m. spalio 31 d., nesumokėta darbo užmokesčio dalis grąžinama už paskutinius trejus metus – nuo 2005 m. spalio 31 d. iki 2008 m. spalio 31 d.
2. Teisėjams, kurių įgaliojimai pasibaigę nuo 2006 m. sausio 1 d. iki 2008 m. spalio 31 d., nesumokėta darbo užmokesčio dalis grąžinama už paskutinius trejus metus nuo teisėjo įgaliojimų pasibaigimo dienos.
>>> 3. Teisėjams, kurių įgaliojimai pasibaigę nuo 2003 m. sausio 1 d. iki 2005 m. gruodžio 31 d., nesumokėta darbo užmokesčio dalis grąžinama už laikotarpį, dirbtą nuo 2003 m. sausio 1 d. iki teisėjų įgaliojimų pasibaigimo dienos.

### x78f1f6eaf75
Tool says: a time limit has passed.
Details: terminas 2005-12-31 ankstesnis už priėmimo datą 2008-10-28 | limit: 2005-12-31, adopted: 2008-10-28
Adopted / register number of the citing law: Lietuvos Respublikos teisėjams nesumokėtos darbo užmokesčio dalies grąžinimo įstatymas

---

## Lietuvos Respublikos kompensacijų už valstybės išperkamą nekilnojamąjį turtą dydžio, šaltinių, mokėjimo terminų bei tvarkos, taip pat valstybės garantijų ir len
Citing article, whole:
1 straipsnis. Įstatymo paskirtis
>>> ¶1 Šis Įstatymas nustato kompensacijų, numatytų Lietuvos Respublikos piliečiams pagal Piliečių nuosavybės teisių į išlikusį nekilnojamąjį turtą atkūrimo įstatymą už valstybės išperkamą nekilnojamąjį turtą, dydį, šaltinius, mokėjimo terminus ir tvarką, taip pat valstybės garantijų sugrąžintų gyvenamųjų namų, jų dalių, butų savininkams ir nuomininkams, kurie gyvena piliečiams bei religinėms bendruomenėms ir bendrijoms grąžintuose gyvenamuosiuose namuose, jų dalyse, butuose, įgyvendinimo tvarką ir sąlygas, garantijų turėtojų teises ir pareigas bei lengvatas asmenims, pripažintiems nedarbingais Neįgaliųjų socialinės integracijos įstatymo nustatyta tvarka, ar asmenims, sukakusiems senatvės pensijos amžių, kuriems teisės aktų nustatyta tvarka yra pripažintas didelių specialiųjų poreikių lygis (iki 2005 m. liepos 1 d. – I grupės invalidams), 1918–1920 m. nepriklausomybės kovų kariams savanoriams, pasipriešinimo (rezistencijos) dalyviams, politiniams kaliniams, tremtiniams ir Vyčio Kryžiaus ordinu iki 1940 m. birželio 15 d. apdovanotiems asmenims, jų sutuoktiniams, tėvams (įtėviams), vaikams (įvaikiams), asmenims, kuriems reikalingos endoprotezavimo operacijos, ir asmenims, sergantiems sunkiomis ligomis, įrašytomis į Sveikatos apsaugos ministerijos patvirtintą sąrašą.

### x5557f81844f
Tool says: a time limit has passed.
Details: terminas 1940-06-15 ankstesnis už priėmimo datą 1998-06-16 | limit: 1940-06-15, adopted: 1998-06-16
Adopted / register number of the citing law: Lietuvos Respublikos kompensacijų už valstybės išperkamą nekilnojamąjį turtą dydžio, šaltinių, mokėjimo terminų bei tvarkos, taip pat valstybės garantijų ir lengvatų, numatytų Piliečių nuosavybės teis

---

## Lietuvos Respublikos informacinės visuomenės paslaugų įstatymas
Citing article, whole:
22 straipsnis. Reglamento (ES) 2022/2065 ir šio įstatymo taikymo priežiūra
>>> 1. Ryšių reguliavimo tarnyba prižiūri Reglamento (ES) 2022/2065 ir šio įstatymo 4, 16–19 straipsnių įgyvendinimą ir užtikrina jų vykdymą, išskyrus Reglamento (ES) 2022/2065 ir šio įstatymo nuostatas, kurių įgyvendinimas ir vykdymo užtikrinimas pagal Reglamentą (ES) 2022/2065 yra Europos Komisijos ar pagal šį įstatymą Valstybinės vartotojų teisių apsaugos tarnybos, Valstybinės duomenų apsaugos inspekcijos, Žurnalistų etikos inspektoriaus tarnybos ar ekonomikos ir inovacijų ministro įgaliotos institucijos kompetencija. Ryšių reguliavimo tarnyba, bendradarbiaudama su kitomis kompetentingomis institucijomis, koordinuoja Reglamento (ES) 2022/2065 įgyvendinimą nacionaliniu lygmeniu.
2. Kompetentingos institucijos, įgyvendindamos Reglamentą (ES) 2022/2065 ir priimdamos sprendimus dėl jo vykdymo užtikrinimo, yra nepriklausomos, nesiekia ir nepriima nurodymų iš valstybės institucijų ar bet kokio kito viešojo ar privataus subjekto. Kompetentingų institucijų funkcijoms atlikti ir įgaliojimams vykdyti yra užtikrinami visi būtini finansiniai, techniniai ir žmogiškieji ištekliai.
3. Kompetentingos institucijos Ryšių reguliavimo tarnybos prašymu pateikia visą šiai tarnybai reikalingą informaciją dėl savo vykdomos veiklos pagal Reglamentą (ES) 2022/2065. Kompetentingos institucijos teikia informaciją Ryšių reguliavimo tarnybos nustatytais terminais, kurie negali būti trumpesni kaip 5 darbo dienos.

### a727186fc497
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Žurnalistų etikos inspektorius“, kuri paskutinį teisės aktą registre priėmė 2013-12-18
Register: „Žurnalistų etikos inspektorius“ adopted 169 acts, the first 2001-03-07, the last 2013-12-18.
Adopted / register number of the citing law: Lietuvos Respublikos informacinės visuomenės paslaugų įstatymas

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
89 straipsnis. Seimo sesijos darbų programa
1. Seimo sesijų rengimą organizuoja Seimo Pirmininkas. Jis kartu su Seimo Pirmininko pavaduotojais ne vėliau kaip likus 2 darbo dienoms iki sesijos, išskyrus pirmąją, pradžios parengia Seimo sesijos darbų programos ir sesijos pirmosios savaitės posėdžių darbotvarkių projektus.
2. Seimo sesijos darbų programos projektas skelbiamas Seimo interneto svetainėje.
3. Seimo sesijos darbų programos projekte nurodoma, kokie Seimo komitetai yra atsakingi už į programą įtrauktus klausimus, kada numatoma pateikti klausimą Seimo posėdyje.
4. Seimo sesijos darbų programos projektą apsvarsto Seniūnų sueiga, gavusi rašytinius Respublikos Prezidento ir Vyriausybės pasiūlymus. Seniūnų sueiga gali Seimo sesijos darbų programos projektą pataisyti ir papildyti šio statuto 37 straipsnyje nustatyta tvarka.
>>> 5. Seimo nutarimo dėl Seimo sesijos darbų programos patvirtinimo projektas su Seniūnų sueigos pataisomis ir papildymais užregistruojamas Seimo posėdžių sekretoriate.
6. Seimo posėdyje pateikiant, svarstant ir priimant Seimo nutarimą dėl Seimo sesijos darbų programos patvirtinimo šio statuto nuostatos dėl Seimo nutarimų projektų pateikimo, svarstymo ir priėmimo taikomos tiek, kiek jos neprieštarauja šio straipsnio nuostatoms.
7. Seimo Pirmininkas ar jo įgaliotas Seimo Pirmininko pavaduotojas Seimo nutarimo dėl Seimo sesijos darbų programos patvirtinimo projektą pateikia svarstyti Seimui. Seimo nutarimo dėl Seimo sesijos darbų programos patvirtinimo projekto pateikimo metu Ministras Pirmininkas pristato Vyriausybės pateiktus pasiūlymus dėl Seimo sesijos darbų programos. Po to savo pasiūlymus dėl Seimo sesijos darbų programos pristato Seimo frakcijų atstovai.
8. Seimo nutarimo dėl Seimo sesijos darbų programos patvirtinimo projektą papildomų komitetų teisėmis apsvarsto visi komitetai pagal šiame statute nustatytas komitetų veiklos kryptis. Išvadas dėl šio projekto komitetai turi pateikti Seimui ne vėliau kaip per 7 dienas nuo projekto pateikimo Seimo posėdyje dienos.
>>> 9. Po svarstymo komitetuose Seimo Pirmininkas ar jo įgaliotas Seimo Pirmininko pavaduotojas Seimo posėdžių sekretoriate užregistruoja patobulintą Seimo nutarimo dėl Seimo sesijos darbų programos patvirtinimo projektą su komitetų pateiktais pasiūlymais. Tarpusavyje prieštaraujantys komitetų pasiūlymai, taip pat Seimo narių užregistruoti pasiūlymai Seimo posėdyje aptariami ir dėl jų balsuojama ta pačia tvarka kaip dėl pataisų įstatymų projektų svarstymo Seimo posėdyje metu.
10. Atskiri Seimo nutarimo dėl Seimo sesijos darbų programos patvirtinimo punktai Seime aptariami ir dėl jų balsuojama ta pačia tvarka kaip įstatymų priėmimo metu dėl straipsnių.
11. Seimo nutarimo dėl Seimo sesijos darbų programos patvirtinimo projektas svarstomas ir priimamas tame pačiame posėdyje, jeigu Seimas nenusprendžia kitaip.
12. Pirmojoje naujai išrinkto Seimo sesijoje darbų programą Seimas paprastai svarsto ir tvirtina šio statuto 84 straipsnyje nurodytu metu. Kitos Seimo sesijos pradedamos darbų programos aptarimu ir tvirtinimu.
13. Seimo sesijos darbų programą Seimas vėliau gali tikslinti šio statuto nustatyta tvarka.

### 1ca19d416fb1
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Seimo posėdžių sekretoriatas“, kuri paskutinį teisės aktą registre priėmė 2012-06-15
Register: „Lietuvos Respublikos Seimo posėdžių sekretoriatas“ adopted 131 acts, the first 2008-05-28, the last 2012-06-15.
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

### 59c166303c7a
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Seimo posėdžių sekretoriatas“, kuri paskutinį teisės aktą registre priėmė 2012-06-15
Register: „Lietuvos Respublikos Seimo posėdžių sekretoriatas“ adopted 131 acts, the first 2008-05-28, the last 2012-06-15.
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

---

## LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 ST
Citing article, whole:
22 straipsnis. 44 straipsnio pakeitimas
1. Pakeisti 44 straipsnio 2 dalį ir ją išdėstyti taip:
„2. Šio straipsnio 1 dalies 1 punkte nurodyta parama teikiama Lietuvos Respublikos Vyriausybės ar jos įgaliotos institucijos nustatyta tvarka Užimtumo tarnybos atrinktiems darbdaviams (toliau – subsidijos gavėjai) šio įstatymo 45 straipsnyje nurodytais atvejais, mokant subsidiją:
1) techninės pagalbos priemonėms, reikalingoms darbo vietai pritaikyti asmenims su negalia, ar darbo procese naudojamiems specialiems įrenginiams (mašinoms, aparatams, prietaisams, įrankiams, įtaisams), ar kitiems specialiems reikmenims, kurių reikia darbuotojui su negalia darbo funkcijoms atlikti, projektuoti, gaminti, pirkti ir montuoti (įrengti);
2) turto valdymo teise ne mažiau kaip 36 mėnesius nuo numatomos darbo vietos pritaikymo dienos valdomam pastatui (patalpai, patalpoms) remontuoti, siekiant užtikrinti aplinkos prieinamumą asmenims su negalia (aplinkos atitiktį asmenų su negalia poreikiams), pritaikant darbo vietos aplinką, gamybines ir poilsio patalpas, taip pat aplinką pritaikant neregiams, perkant, projektuojant, gaminant ir montuojant (įrengiant) specialius įrenginius ir kitą įrangą, be kurios darbuotojas su negalia nepajėgtų patekti į darbo vietą ar pastate esančias poilsio patalpas.“
2. Pakeisti 44 straipsnio 8 dalies 8 punktą ir jį išdėstyti taip:
„8) turi paskirtą baudą už šio įstatymo 56, 56^1,^ 57, 58 ar 59^1 straipsnyje nurodytą pažeidimą, taip pat jeigu subsidijos gavėjo vadovui ar kitam atsakingam asmeniui pagal Lietuvos Respublikos administracinių nusižengimų kodeksą paskirta administracinė nuobauda už nelegalų darbą arba pagal šį kodeksą paskirta antra per kalendorinius metus administracinė nuobauda už darbo įstatymų, darbuotojų saugos ir sveikatos norminių teisės aktų pažeidimus, nelaimingo atsitikimo darbe nuslėpimą, nustatytos pranešimo ir ištyrimo tvarkos, darbo užmokesčio apskaičiavimo ir mokėjimo tvarkos, darbo laiko apskaitos, laikinųjų darbuotojų darbo sąlygų bei komercinės ar ūkinės veiklos tvarkos pažeidimus.“
3. Pakeisti 44 straipsnio 9 dalį ir ją išdėstyti taip:
„9. Subsidijos gavėjas privalo:
1) apmokėti ne mažiau kaip 35 procentus kiekvienos darbo vietos steigimo ar pritaikymo išlaidų, išskyrus atvejus, kai įdarbinami asmenys su negalia (už kiekvieną darbuotoją su negalia, kuriam nustatytas sunkaus neįgalumo lygis (iki 2023 m. gruodžio 31 d. – sunkus neįgalumo lygis) ar 25 procentų neviršijantis dalyvumo lygis (iki 2023 m. gruodžio 31 d. – 0–25 procentų darbingumo lygis), – 20 procentų; už darbuotoją su negalia, kuriam nustatytas vidutinio neįgalumo lygis (iki 2023 m. gruodžio 31 d. – vidutinis neįgalumo lygis) ar 30–40 procentų dalyvumo lygis (iki 2023 m. gruodžio 31 d. – 30–40 procentų darbingumo lygis), – 30 procentų), ir įsteigtą ar pritaikytą darbo vietą išlaikyti ne mažiau kaip 36 mėnesius nuo Užimtumo tarnybos siųstų asmenų įdarbinimo. Darbdavys savo sprendimu gali nustatyti didesnę, negu nurodyta šiame punkte, nuosavų lėšų dalį, skiriamą darbo vietų steigimo ar pritaikymo išlaidoms apmokėti;
2) iki vienos iš paramos darbo vietoms steigti priemonių įgyvendinimo ir finansavimo sutarties pasirašymo dienos Užimtumo tarnybai pateikti šios sutarties įvykdymo užtikrinimą, kurio dydis – ne mažiau kaip 50 procentų numatytos skirti subsidijos sumos sutarties galiojimo laikotarpiu;
3) valstybės ir nuosavoms lėšoms atsidaryti specialią sąskaitą Lietuvos Respublikoje ar kitoje Europos Sąjungos valstybėje narėje veikiančioje kredito, mokėjimo ir (ar) elektroninių pinigų įstaigoje, iš kurios atsiskaitymai vykdomi atliekant mokėjimo pavedimus;
4) darbo vietą įsteigti ar pritaikyti ir Lietuvos Respublikos Vyriausybės ar jos įgaliotos institucijos nustatyta tvarka visiškai atsiskaityti su Užimtumo tarnyba už suteiktą subsidiją ne vėliau kaip per 10 mėnesių nuo vienos iš paramos darbo vietoms steigti priemonių įgyvendinimo ir finansavimo sutarties pasirašymo dienos;
5) savo lėšomis apdrausti ilgalaikį materialųjį turtą, kuriam įsigyti steigiant darbo vietą ar ją pritaikant buvo naudota subsidija, maksimaliu turto atkuriamosios vertės draudimu nuo visų galimų rizikos atvejų, nuo kurių draudžia subsidijos gavėjo pasirinkta draudimo bendrovė, ne mažiau kaip 36 mėnesiams nuo darbo vietos įsteigimo ar pritaikymo dienos, o šio straipsnio 7 dalies 4 punkte nurodytais atvejais – ne trumpiau kaip iki pratęsto įsteigtos darbo vietos išlaikymo laikotarpio pabaigos ir raštu ar elektroninių ryšių priemonėmis pateikti Užimtumo tarnybai draudimą įrodančius dokumentus (draudimo liudijimo kopiją).“
4. Pakeisti 44 straipsnio 10 dalies 3 punktą ir jį išdėstyti taip:
>>> „3) keisti įdarbinto asmens darbo vietą ar darbo funkcijas, nustatyti ne visą darbo laiką arba ne visą darbo savaitę, kaip nurodyta Lietuvos Respublikos darbo kodekse, jeigu to nebuvo numatęs paraiškoje gauti subsidiją darbo vietai (vietoms) steigti ar pritaikyti, išskyrus asmenų, kuriems nustatytas iki 25 procentų dalyvumo lygis (iki 2023 m. gruodžio 31 d. – 0–25 procentų darbingumo lygis) ar sunkaus neįgalumo lygis (iki 2023 m. gruodžio 31 d. – sunkus neįgalumo lygis) arba 30–40 procentų dalyvumo lygis (iki 2023 m. gruodžio 31 d. – 30–40 procentų darbingumo lygis) ar vidutinio neįgalumo lygis (iki 2023 m. gruodžio 31 d. – vidutinis neįgalumo lygis), arba 45–55 procentų dalyvumo lygis (iki 2023 m. gruodžio 31 d. – 45–55 procentų darbingumo lygis) ar lengvo neįgalumo lygis (iki 2023 m. gruodžio 31 d. – lengvas neįgalumo lygis) ir kurie dėl sveikatos būklės gali dirbti ne visą darbo dieną ar ne visą darbo savaitę, įdarbinimo atvejus.“
5. Pakeisti 44 straipsnio 11 dalį ir ją išdėstyti taip:
„11. Darbo vietai steigti ar pritaikyti ir asmeniui įdarbinti vienu metu gali būti taikomas tik vienas iš šio straipsnio 1 dalyje nurodytų paramos būdų. Darbdavys negali į darbo vietą, įsteigtą šio straipsnio 1 dalies 2 ir 3 punktuose nustatytos paramos lėšomis, įdarbinti asmens pagal remiamojo įdarbinimo priemones, išskyrus šio įstatymo 41 straipsnio 3 dalyje nurodytą atvejį, kai darbo vietos išlaikomos šio įstatymo 25 straipsnio 10 punkte nurodytiems užimtiems asmenims.“

### xdb7387b0d82
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-05-16 | limit: 2023-12-31, adopted: 2024-05-16
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 STRAIPSNIŲ, IV SKYRIAUS PAKEITIMO IR ĮSTAT

### x8fb11684789
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-05-16 | limit: 2023-12-31, adopted: 2024-05-16
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 STRAIPSNIŲ, IV SKYRIAUS PAKEITIMO IR ĮSTAT

---

## Lietuvos Respublikos įstatymas dėl Europos Sąjungos valstybių narių sprendimų baudžiamosiose bylose tarpusavio pripažinimo ir vykdymo
Citing article, whole:
87 straipsnis. Įstatymo įsigaliojimas ir taikymas
>>> 1. Šio įstatymo II ir III skyrių nuostatos taikomos sprendimams dėl laisvės atėmimo bausmės, kurie priimti po 2011 m. gruodžio 5 d. Tais atvejais, kai sprendimas dėl laisvės atėmimo bausmės priimtas iki 2011 m. gruodžio 5 d., taikomos Lietuvos Respublikos baudžiamojo proceso kodekso 365 straipsnio ir atitinkamos tarptautinių sutarčių nuostatos.
2. Informaciją apie Lietuvos Respublikoje gautų, pripažintų ir atsisakytų pripažinti, taip pat kitoms Europos Sąjungos valstybėms narėms perduotų vykdyti ir kitose Europos Sąjungos valstybėse narėse pripažintų ar atsisakytų pripažinti sprendimų dėl laisvės atėmimo bausmės ir sprendimų dėl bausmės, nesusijusios su laisvės atėmimu, bei sprendimų dėl probacijos skaičių renka ir sistemina Nacionalinė teismų administracija. Kiekvienais metais iki vasario 1 dienos susistemintą informaciją apie Lietuvos Respublikoje gautus, pripažintus ir atsisakytus pripažinti, taip pat kitoms Europos Sąjungos valstybėms narėms perduotus vykdyti ir kitose Europos Sąjungos valstybėse narėse pripažintus ar atsisakytus pripažinti sprendimus dėl laisvės atėmimo bausmės Nacionalinė teismų administracija pateikia laisvės atėmimo vietų įstaigai, o informaciją apie Lietuvos Respublikoje gautus, pripažintus ir atsisakytus pripažinti, taip pat kitoms Europos Sąjungos valstybėms narėms perduotus vykdyti ir kitose Europos Sąjungos valstybėse narėse pripažintus ar atsisakytus pripažinti sprendimus dėl bausmės, nesusijusios su laisvės atėmimu, ir sprendimus dėl probacijos – Lietuvos probacijos tarnybai.
3. Informaciją apie šio įstatymo II ir III skyriuose nustatyta tvarka iš kitų Europos Sąjungos valstybių narių perimtų ir kitoms Europos Sąjungos valstybėms narėms perduotų nuteistųjų skaičių renka, sistemina ir kiekvienais metais iki vasario 1 dienos laisvės atėmimo vietų įstaigai teikia Viešojo saugumo tarnyba prie Lietuvos Respublikos vidaus reikalų ministerijos.
4. Informaciją apie kitoms Europos Sąjungos valstybėms narėms perduotų vykdyti ir kitose Europos Sąjungos valstybėse narėse įvykdytų turto (arba įrodymų) arešto akto liudijimų, taip pat iš kitų Europos Sąjungos valstybių narių gautų, pripažintų ir įvykdytų ar atsisakytų pripažinti ir įvykdyti turto (įrodymų) arešto akto liudijimų, nurodytų šio įstatymo XII, XIII ir XVI skyriuose, skaičių renka, sistemina ir kiekvienais metais iki vasario 1 dienos Lietuvos Respublikos teisingumo ministerijai teikia Lietuvos Respublikos generalinė prokuratūra.
5. Informaciją apie kitoms Europos Sąjungos valstybėms narėms perduotų vykdyti ir apie kitose Europos Sąjungos valstybėse narėse įvykdytų sprendimų konfiskuoti turtą, taip pat apie iš kitų Europos Sąjungos valstybių narių gautų, pripažintų ir įvykdytų ar atsisakytų pripažinti ar įvykdyti sprendimų konfiskuoti turtą, nurodytų šio įstatymo XIV, XV ir XVII skyriuose, skaičių renka, sistemina ir kiekvienais metais iki vasario 1 dienos Lietuvos Respublikos teisingumo ministerijai teikia Nacionalinė teismų administracija.
6. Lietuvos Respublikos generalinė prokuratūra ir Nacionalinė teismų administracija pagal kompetenciją renka ir kiekvienais metais iki kovo 1 dienos Lietuvos Respublikos teisingumo ministerijai pateikia Reglamento (ES) 2023/1543 28 straipsnio 2 dalyje nurodytą statistinę informaciją. Lietuvos Respublikos teisingumo ministerija gautus duomenis apibendrina ir iki kovo 31 dienos pateikia Europos Komisijai.
7. Šio įstatymo XII, XIII, XIV ir XV skyrių nuostatos taikomos tik toms Europos Sąjungos valstybėms narėms, kurioms netaikomas Reglamentas (ES) 2018/1805.

### x3b4581c886a
Tool says: a time limit has passed.
Details: terminas 2011-12-05 ankstesnis už priėmimo datą 2014-11-13 | limit: 2011-12-05, adopted: 2014-11-13
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl Europos Sąjungos valstybių narių sprendimų baudžiamosiose bylose tarpusavio pripažinimo ir vykdymo

---

## Lietuvos Respublikos piliečių nuosavybės teisių į išlikusį nekilnojamąjį turtą atkūrimo įstatymas
Citing article, whole:
12 straipsnis. Valstybės išperkama žemė
¶1 Žemė iš šio įstatymo 2 straipsnyje nurodytų piliečių išperkama valstybės ir už ją atlyginama pagal šio įstatymo 16 straipsnį, jeigu ji:
1) užimta valstybės ir savivaldybės kelių su šalia jų esančiais valstybinės žemės plotais, pagal teritorijų planavimo dokumentus ar žemės valdos projektus reikalingais šių kelių plėtrai; aerodromų (jų sąrašą ir žemės plotus tvirtina Vyriausybė); užimta karinių dalinių ir skirta valstybės sienos apsaugai (žemės plotus ir jų ribas tvirtina Vyriausybė); yra naudingųjų iškasenų naudojamų telkinių teritorijoje;
¶2 TAR pastaba. Iki įstatymo Nr. XII-1809 įsigaliojimo (2015-09-01) pradėtos nuosavybės teisių atkūrimo procedūros užbaigiamos pagal iki įstatymo Nr. XII-1809 įsigaliojimo (2015-09-01) galiojusias Lietuvos Respublikos piliečių nuosavybės teisių į išlikusį nekilnojamąjį turtą atkūrimo įstatymo nuostatas. Nuosavybės teisių atkūrimo procedūra laikoma pradėta, jeigu grąžintinas natūra arba perduotinas neatlygintinai nuosavybėn žemės sklypas suprojektuotas teritorijų planavimo dokumente ar žemės valdos projekte, teisės aktų nustatyta tvarka patvirtintame iki įstatymo Nr. XII-1809 įsigaliojimo dienos (2015-09-01).
2) kaimo vietovėje ir po 1995 m. birželio 1 d. miestams priskirtoje teritorijoje pagal įstatymus yra užimta: namų valdų (sodybų) sklypų; valstybinių įstaigų ir organizacijų bei visuomeninės paskirties pastatams ir įrenginiams (statomiems arba pastatytiems) eksploatuoti reikalingų sklypų, išskyrus poilsiaviečių pastatų ir statinių užimtus žemės sklypus; kitų visuomenės poreikiams naudojamų teritorijų (gatvių, aikščių, skverų, kapinių, vandenviečių, paplūdimių ir kt.); yra suteikta individualių gyvenamųjų namų statybai. Šių žemės sklypų (teritorijų) plotai ir ribos nustatomi žemėtvarkos projektuose;
>>> 3) iki 1995 m. birželio 1 d. buvo miestams nustatyta tvarka priskirtose teritorijose ir pagal įstatymus nustatyta tvarka patvirtintuose detaliuosiuose planuose yra užimta: pastatams, statiniams ar įrenginiams (statomiems arba pastatytiems) eksploatuoti reikalingų žemės sklypų; kitų naudojamų ar naujų infrastruktūros objektų – įvairių veiklos sričių, aptarnaujančių ūkį ir gyventojus, užtikrinančių krašto, gyventojų saugumą, gamtos ir kultūros vertybių apsaugą, komplekso (energetika, transportas, ryšiai, statyba, švietimas, sveikatos apsauga, rekreacija bei turizmas, gamtos ir kultūros vertybių apsauga bei atliekų sutvarkymas, krašto, civilinė ir priešgaisrinė sauga) teritorijų; žemės sklypų, numatomų naudoti uostams ir jų įrenginiams, valstybiniams geležinkeliams, magistraliniams vamzdynams, aukštos įtampos elektros linijoms tiesti, svarbioms valstybinės reikšmės statyboms, bendroms gyventojų reikmėms, visuomeninei statybai bei rekreacijai; valstybinių geodezinių, gravimetrinių ir astronominių tinklų punktams įtvirtinti; gamtos, archeologijos ir istorijos kompleksų bei objektų apsaugos reikalams; savivaldybių funkcijoms vykdyti reikalingų komunalinio ūkio, socialinių, švietimo, kurortinio gydymo, rekreacijos, reabilitacijos, poilsio tikslams skirtų objektų, kurių svarbą vietos bendruomenei savo sprendimu pripažįsta savivaldybės taryba, eksploatacijai ir bendram (viešam) naudojimui; įgyvendinti valstybei svarbius ekonominius projektus, kurių valstybinę svarbą savo sprendimu pripažįsta Seimas arba Vyriausybė; žemės sklypų, numatomų perduoti individualiai statybai nuosavybėn neatlygintinai asmenims, pagal šio įstatymo 5 straipsnio 2 dalį, jeigu jie jau suprojektuoti grąžintinoje piliečiui žemėje;
4) užimta sodininkų bendrijų sodų;
5) yra valstybinių rezervatų, nacionalinių ir regioninių parkų rezervatų, Kuršių nerijos nacionalinio parko teritorijoje;
6) pagal įstatymus įsigyta privačion nuosavybėn;
7) pagal įstatymus suteikta ir naudojama gyventojų asmeniniam ūkiui, taip pat suteikta tarnybinėms daloms. Šios žemės sklypų dydžiai ir jų ribos nustatomi naujai parengtuose žemės reformos žemėtvarkos projektuose;
8) suteikta mokslo ir studijų institucijoms, šių institucijų įsteigtoms viešosioms įstaigoms, organizuojančioms praktinį mokymą ir tyrimus, profesinio mokymo, valstybinėms socialinės globos bei rūpybos įstaigoms, valstybinėms įstaigoms ir organizacijoms, valstybiniams specializuotiems sėklininkystės, veislininkystės ūkiams ir specializuotą veislininkystės bei sėklininkystės veiklą vykdančioms valstybės kontroliuojamoms akcinėms bendrovėms ir uždarosioms akcinėms bendrovėms, kuriose valstybei priklauso daugiau kaip 1/2 akcijų. Šios žemės naudotojų sąrašą ir jų naudojamų žemės sklypų dydžius nustato Vyriausybė;
9) yra su įrengtais tvenkiniais, pramoninės žuvininkystės tvenkiniais (įskaitant užtvankos įrenginių užimtą žemę);
10) (neteko galios);
11) pagal įstatymus suteikta ir naudojama valstiečių ūkiui, jeigu šią žemę jos naudotojui buvo leista pirkti ir už ją sumokėti pinigai ar valstybės vienkartinės išmokos;
12) yra valstybinių parkų ir valstybinių draustinių teritorijose, ypač vertingose ekologiniu, archeologiniu ir rekreaciniu požiūriais. Šių teritorijų ribas nustato Vyriausybė;
13) užimta gyvenamųjų namų, jų dalių, butų, kurie pagal šio įstatymo 15 straipsnį priskirti valstybės išperkamiems. Šių žemės sklypų, jų dalių plotai ir ribos nustatomi teritorijų planavimo dokumentuose ar žemės valdos projektuose;
>>> 14) iki 1995 m. birželio 1 d. buvo miestams nustatyta tvarka priskirtose teritorijose ir yra užimta parkų. Šių parkų ribas ir plotus nustato Vyriausybė;
15) pagal Žemės įstatymo 2 straipsnio 5^1 dalį priskiriama rezervuotiems investiciniams valstybinės žemės sklypams.
2. Žemė iš šio įstatymo 2 straipsnyje nurodytų piliečių, kuriems teismo sprendimu atnaujinti šio įstatymo 10 straipsnio 1 ir 4 dalyse nurodyti praleisti terminai, taip pat išperkama valstybės ir už ją atlyginama pagal šio įstatymo 16 straipsnį, jeigu ji:
1) pagal įstatymų nustatyta tvarka patvirtintus žemės reformos žemėtvarkos projektus užimta suprojektuotų, numatomų perduoti neatlygintinai nuosavybėn kitiems piliečiams žemės sklypų;
>>> 2) iki 1995 m. birželio 1 d. buvo miestams nustatyta tvarka priskirtose teritorijose, kur buvo likusi rėžių sistema, ir pagal nustatyta tvarka savivaldybės administracijos direktoriaus patvirtintus žemės sklypų planus numatoma grąžinti piliečiams, kurie prašymus atkurti nuosavybės teises ir nuosavybės teises bei giminystės ryšį su savininku patvirtinančius dokumentus pateikė iki sprendimo dėl šių planų patvirtinimo priėmimo.
¶3 Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
¶4 2001 04 02, Žin., 2001, Nr. 29-938 (2001 04 04)

### x4f04b2587d8
Tool says: a time limit has passed.
Details: terminas 1995-06-01 ankstesnis už priėmimo datą 1997-07-01 | limit: 1995-06-01, adopted: 1997-07-01
Adopted / register number of the citing law: Lietuvos Respublikos piliečių nuosavybės teisių į išlikusį nekilnojamąjį turtą atkūrimo įstatymas

### xf754f048afd
Tool says: a time limit has passed.
Details: terminas 1995-06-01 ankstesnis už priėmimo datą 1997-07-01 | limit: 1995-06-01, adopted: 1997-07-01
Adopted / register number of the citing law: Lietuvos Respublikos piliečių nuosavybės teisių į išlikusį nekilnojamąjį turtą atkūrimo įstatymas

### x760c8693400
Tool says: a time limit has passed.
Details: terminas 1995-06-01 ankstesnis už priėmimo datą 1997-07-01 | limit: 1995-06-01, adopted: 1997-07-01
Adopted / register number of the citing law: Lietuvos Respublikos piliečių nuosavybės teisių į išlikusį nekilnojamąjį turtą atkūrimo įstatymas

### x57f2c5bd44a
Tool says: a time limit has passed.
Details: terminas 1995-06-01 ankstesnis už priėmimo datą 1997-07-01 | limit: 1995-06-01, adopted: 1997-07-01
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS PILIEČIŲ NUOSAVYBĖS TEISIŲ Į IŠLIKUSĮ NEKILNOJAMĄJĮ TURTĄ ATKŪRIMO Į S T A T Y M A S

---

## Lietuvos Respublikos iš valstybės ir savivaldybių biudžetų išlaikomų įstaigų ir akcinės bendrovės "Lietuvos energija" skolų pripažinimo valstybės vidaus skola i
Citing article, whole:
2 straipsnis. Valstybės vidaus skolos pripažinimas
1. Pagrįstomis skolomis laikyti iš valstybės ir savivaldybių biudžetų išlaikomų įstaigų skolas už mitybą, medikamentus, šilumos ir elektros energiją ir nepadengtus akcinės bendrovės “Lietuvos energija” nuostolius dėl 1996 m. ketvirtame ketvirtyje lengvatinėmis kainomis tiektos šilumos energijos.
>>> 2. Taip pat pagrįstomis skolomis laikyti kitas iš valstybės ir savivaldybių biudžetų išlaikomų įstaigų skolas (išskyrus darbo užmokesčio ir fizinių asmenų pajamų mokesčio įsiskolinimą), susidariusias iki 1997 m. sausio 1 d.:
1) iš valstybės biudžeto finansuojamų įstaigų skolas, ne didesnes už valstybės biudžeto asignavimų valdytojams 1994-1996 metais neperduotas biudžeto asignavimų sumas;
2) iš savivaldybių biudžetų finansuojamų įstaigų (įskaitant Pasaulio banko paskolų, suteiktų savivaldybėms 1996 metais atsiskaityti už biudžetinių įstaigų suvartotą elektros, šilumos energiją ir dujas, sumas) skolas, ne didesnes už 1994-1996 metais negautas savivaldybių biudžetų pajamas (įskaitant neperduotą dotaciją) pagal priedėlį. Nustatant savivaldybėms valstybės vidaus skolos dydį, sumažinti jį savivaldybių biudžetų 1997 metų viršplaninėmis pajamomis (palyginti su skaičiuojant atskaitymų į savivaldybių biudžetus normatyvus priimtais planais) ir lėšomis, skirtomis 1997 metais pagal Vyriausybės sprendimus (atsižvelgus į savivaldybių biudžetų pajamų vykdymą).
3. Šio straipsnio 2 dalyje nurodytos iš valstybės ir savivaldybių biudžetų išlaikomų įstaigų skolos, priskiriamos valstybės vidaus skolai, sumažintos debitorinio įsiskolinimo sumomis.

### xf4e734f9913
Tool says: a time limit has passed.
Details: terminas 1997-01-01 ankstesnis už priėmimo datą 1997-05-20 | limit: 1997-01-01, adopted: 1997-05-20
Adopted / register number of the citing law: Lietuvos Respublikos iš valstybės ir savivaldybių biudžetų išlaikomų įstaigų ir akcinės bendrovės "Lietuvos energija" skolų pripažinimo valstybės vidaus skola ir šios skolos padengimo įstatymas

---

## Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas
Citing article, whole:
25 straipsnis. Gydytojų specialistų įgytos teisės
>>> 1. Lietuvos Respublikos kompetentinga institucija reikalauja, kad atvykstantys kitų valstybių narių gydytojai specialistai, kurių nenuoseklias studijas reglamentavo nuo 1975 m. birželio 20 d. galiojusios įstatymų ir kitų teisės aktų nuostatos ir kurie jas pradėjo ne vėliau kaip 1983 m. gruodžio 31 d., kartu su formalios kvalifikacijos įrodymu turėtų pažymėjimą, patvirtinantį, kad veiksmingai ir teisėtai užsiėmė atitinkama veikla bent trejus metus iš eilės per penkerius metus iki to pažymėjimo išdavimo.
>>> 2. Lietuvos Respublikos kompetentinga institucija pripažįsta gydytojų specialistų kvalifikaciją, suteiktą Ispanijoje gydytojams, baigusiems gydytojų specialistų rengimą iki 1995 m. sausio 1 d., net jeigu tas rengimas neatitinka šio įstatymo 23 straipsnyje numatytų būtiniausių rengimo reikalavimų, jeigu kvalifikacija patvirtinama Ispanijos kompetentingų institucijų išduotu pažymėjimu, įrodančiu, kad atitinkamas asmuo išlaikė specialios profesinės kompetencijos egzaminą, surengtą pagal išskirtines priemones dėl pripažinimo, numatytas Karališkuoju dekretu 1497/99, siekiant nustatyti, ar atitinkamas asmuo turi žinių ir įgūdžių, palyginamų su gydytojų, turinčių gydytojo specialisto kvalifikaciją, apibrėžtą Ispanijai šio įstatymo 3 priedo 3.1.2 ir 3.1.3 papunkčiuose, žiniomis ir įgūdžiais.
3. Jeigu Lietuvos Respublika pripažįsta netekusiomis galios savo įstatymų ir kitų teisės aktų nuostatas dėl gydytojo specialisto, nurodyto šio įstatymo 3 priedo 3.1.2 ir 3.1.3 papunkčiuose, formalios kvalifikacijos įrodymo išdavimo ir patvirtina priemones, susijusias su Lietuvos Respublikos piliečių įgytomis teisėmis, ji turi suteikti kitų valstybių narių piliečiams teisę pasinaudoti tomis priemonėmis, jeigu toks formalios kvalifikacijos įrodymas buvo išduotas iki datos, kai Lietuvos Respublikos kompetentinga institucija nutraukė tokių atitinkamos kvalifikacijos įrodymų išdavimą. Šioje dalyje minimų nuostatų pripažinimo netekusiomis galios datos turi būti nurodytos šio įstatymo 3 priedo 3.1.3 papunktyje.
>>> 4. Lietuvos Respublikos kompetentinga institucija pripažįsta gydytojų specialistų kvalifikacijas, suteiktas Italijoje ir nurodytas šio įstatymo 3 priedo 3.1.2 ir 3.1.3 papunkčiuose, gydytojams, kurie specialistų rengimą pradėjo po 1983 m. gruodžio 31 d. ir iki 1991 m. sausio 1 d., nepaisant to, kad atitinkamas rengimas neatitinka visų šio įstatymo 23 straipsnyje nustatytų būtiniausių rengimo reikalavimų, jeigu kartu su kvalifikacija pateikiamas Italijos kompetentingų institucijų išduotas pažymėjimas, kuriame nurodyta, kad atitinkamas gydytojas bent septynerius metus iš eilės per dešimt metų iki pažymėjo išdavimo dienos Italijoje faktiškai ir teisėtai vykdė atitinkamos tos pačios srities medicinos specialisto profesinę veiklą.

### xce4d0a588df
Tool says: a time limit has passed.
Details: terminas 1983-12-31 ankstesnis už priėmimo datą 2008-04-03 | limit: 1983-12-31, adopted: 2008-04-03
Adopted / register number of the citing law: Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas

### x9facc562621
Tool says: a time limit has passed.
Details: terminas 1995-01-01 ankstesnis už priėmimo datą 2008-04-03 | limit: 1995-01-01, adopted: 2008-04-03
Adopted / register number of the citing law: Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas

### x21f03ba44bd
Tool says: a time limit has passed.
Details: terminas 1991-01-01 ankstesnis už priėmimo datą 2008-04-03 | limit: 1991-01-01, adopted: 2008-04-03
Adopted / register number of the citing law: Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas

---

## LIETUVOS RESPUBLIKOS PACIENTŲ TEISIŲ IR ŽALOS SVEIKATAI ATLYGINIMO ĮSTATYMO NR. I-1562 2, 24, 25, 26 IR 27 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, whole:
6 straipsnis. Įstatymo įsigaliojimas, įgyvendinimas ir taikymas
1. Šis įstatymas, išskyrus šio straipsnio 2 dalį, įsigalioja 2023 m. sausio 1 d.
2. Lietuvos Respublikos Vyriausybė, jos įgaliota institucija ir sveikatos apsaugos ministras iki 2022 m. gruodžio 31 d. priima šio įstatymo įgyvendinamuosius teisės aktus.
3. Naujas sveikatos priežiūros specialistų nevyriausybinių organizacijų deleguotas atstovas Pacientų sveikatai padarytos žalos nustatymo komisijos (toliau – Komisija) nariu skiriamas likusiam iki šio įstatymo įsigaliojimo sudarytos Komisijos kadencijos laikotarpiui šiame įstatyme ir Komisijos nuostatuose nustatyta tvarka.
4. Higienos instituto atstovas Žalos pacientų sveikatai prevencijos komisijos (toliau – Prevencijos komisija) nariu skiriamas likusiam iki šio įstatymo įsigaliojimo sudarytos Prevencijos komisijos kadencijos laikotarpiui šiame įstatyme ir Prevencijos komisijos darbo reglamente nustatyta tvarka.
>>> 5. Komisija šio įstatymo 4 straipsniu keičiamo Lietuvos Respublikos pacientų teisių ir žalos sveikatai atlyginimo įstatymo 26 straipsnio 11 dalyje nustatyta tvarka Prevencijos komisijai teikia ir Komisijos sprendimus, priimtus vadovaujantis Pacientų teisių ir žalos sveikatai atlyginimo įstatymo nuostatomis, galiojusiomis iki 2020 m. sausio 1 d.
6. Iki šio įstatymo įsigaliojimo pradėti nagrinėti prašymai dėl turtinės ir neturtinės žalos, atsiradusios dėl paciento sveikatai padarytos žalos, atlyginimo baigiami nagrinėti pagal iki šio įstatymo įsigaliojimo galiojusias nuostatas.
part_4d1c5880391344d4b7787873f81a3e06_end
part_72eb3836793a44acb5f1f7ed59dd13e7_end
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
Respublikos Prezidentas Gitanas Nausėda
part_49b4a5718cd34632a61adba447f6fc52_end

### x7a6beda92c3
Tool says: a time limit has passed.
Details: terminas 2020-01-01 ankstesnis už priėmimo datą 2022-11-03 | limit: 2020-01-01, adopted: 2022-11-03
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS PACIENTŲ TEISIŲ IR ŽALOS SVEIKATAI ATLYGINIMO ĮSTATYMO NR. I-1562 2, 24, 25, 26 IR 27 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 11, 12, 45, 46, 47, 48, 53 IR 62 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, whole:
7 straipsnis. 53 straipsnio pakeitimas
1. Pakeisti 53 straipsnio 4 dalį ir ją išdėstyti taip:
„4. Individualioji pensijos dalis apskaičiuojama pagal šio įstatymo 18 straipsnį. Taikant šį straipsnį, asmens įgytu apskaitos vienetų skaičiumi laikomas dydis, apskaičiuotas pagal formulę AV3 + 0,78 · S3 · K + AV4, kurioje:
1) AV3 – iki šio įstatymo įsigaliojimo asmens įgytų apskaitos vienetų skaičius (šio įstatymo 47 straipsnis);
2) AV4 – po šio įstatymo įsigaliojimo asmens įgytų apskaitos vienetų skaičius (šio įstatymo 59 straipsnis);
3) S3 – metų skaičius nuo šio įstatymo įsigaliojimo iki senatvės pensijos skyrimo dienos, bet ne ilgiau kaip iki senatvės pensijos amžiaus sukakties dienos;
4) K – asmens draudžiamųjų pajamų koeficientas už laikotarpį nuo 1994 metų, pagal kurį pensija buvo mokama 2017 m. gruodį.“
2. Pakeisti 53 straipsnio 5 dalį ir ją išdėstyti taip:
>>> „5. Jeigu apskaičiuota senatvės pensija yra mažesnė negu asmeniui iki senatvės pensijos amžiaus sukakties mokėta netekto darbingumo (invalidumo) pensija arba asmuo neturi teisės gauti senatvės pensiją, asmeniui toliau mokama netekto darbingumo (invalidumo) pensija (dalyvavusiems pensijų kaupime asmenims – sumažinta dėl dalyvavimo pensijų kaupime iki 2017 m. gruodžio 31 d. galiojusia tvarka, o gavusiems išankstinę senatvės pensiją asmenims – sumažinta šio įstatymo 23 straipsnio 3 dalyje nustatyta tvarka), indeksuojant šio įstatymo 8 straipsnyje nustatyta tvarka.“

### x2ee04c01aab
Tool says: a time limit has passed.
Details: terminas 2017-12-31 ankstesnis už priėmimo datą 2018-06-28 | limit: 2017-12-31, adopted: 2018-06-28
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 11, 12, 45, 46, 47, 48, 53 IR 62 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos kai kurių savivaldybių įmonių reorganizavimo į valstybės įmones įstatymas
Citing article, whole:
2 straipsnis. Įmonių perdavimas apskričių viršininkų administracijoms
>>> ¶1 Žemės ir miškų ūkio ministerija ir rajonų savivaldybės 1 straipsnyje išvardytas įmones perduoda apskričių viršininkų administracijoms.
¶2 Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
¶3 RESPUBLIKOS PREZIDENTAS ALGIRDAS BRAZAUSKAS

### 027c5bf77e42
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos žemės ir miškų ūkio ministerija“, kuri paskutinį teisės aktą registre priėmė 1998-04-23
Register: „Lietuvos Respublikos žemės ir miškų ūkio ministerija“ adopted 60 acts, the first 1996-12-24, the last 1998-04-23.
Adopted / register number of the citing law: Lietuvos Respublikos kai kurių savivaldybių įmonių reorganizavimo į valstybės įmones įstatymas

---

## Lietuvos Respublikos kriptoturto rinkų įstatymas
Citing article, whole:
20 straipsnis. Su turtu susietų žetonų emitento ar kriptoturto paslaugų teikėjo reorganizavimas ir likvidavimas
1. Su turtu susietų žetonų emitentas ar kriptoturto paslaugų teikėjas gali būti reorganizuojamas ar likviduojamas jo visuotinio akcininkų susirinkimo sprendimu tik gavus išankstinį priežiūros institucijos leidimą reorganizuoti arba likviduoti su turtu susietų žetonų emitentą ar kriptoturto paslaugų teikėją. Sprendimas dėl leidimo reorganizuoti arba likviduoti su turtu susietų žetonų emitentą ar kriptoturto paslaugų teikėją priimamas per 3 mėnesius nuo prašymo išduoti šį leidimą pateikimo priežiūros institucijai dienos, mutatis mutandis vadovaujantis Lietuvos banko įstatymo 43^1 straipsnio 1, 2 ir 4 dalių nuostatomis.
2. Teismas priima sprendimą dėl su turtu susietų žetonų emitento ar kriptoturto paslaugų teikėjo likvidavimo, jeigu per nustatytus terminus neatliekami šio įstatymo 3 straipsnio 7 dalyje nurodyti veiksmai. Kreiptis į teismą dėl su turtu susietų žetonų emitento ar kriptoturto paslaugų teikėjo likvidavimo turi teisę priežiūros institucija ir su turtu susietų žetonų emitento ar kriptoturto paslaugų teikėjo vadovas.
3. Jeigu sprendimą reorganizuoti ar likviduoti su turtu susietų žetonų emitentą ar kriptoturto paslaugų teikėją priima teismas, prieš priimdamas tokį sprendimą jis privalo gauti priežiūros institucijos išvadą dėl tokio sprendimo įtakos su turtu susietų žetonų emitento ir žetonų turėtojo ar kriptoturto paslaugų teikėjo, jo kliento turtiniams interesams ir visos su turtu susietų žetonų emitento ar kriptoturto paslaugų teikėjo rinkos sistemos stabilumui ir patikimumui. Priežiūros institucija šią išvadą pateikia per 10 darbo dienų nuo prašymo pateikti išvadą gavimo dienos. Teismas, priėmęs sprendimą reorganizuoti ar likviduoti su turtu susietų žetonų emitentą ar kriptoturto paslaugų teikėją, apie tai per 5 darbo dienas nuo sprendimo priėmimo dienos informuoja priežiūros instituciją.
4. Leidimas reorganizuoti su turtu susietų žetonų emitentą ar kriptoturto paslaugų teikėją neišduodamas, jeigu:
1) pateikti dokumentai neatitinka Dokumentų ir archyvų įstatyme ir jo įgyvendinamuosiuose teisės aktuose jiems nustatytų reikalavimų, priežiūros institucijos teisės aktuose nustatytų reikalavimų, pateikti ne visi privalomi pateikti dokumentai ar papildomai pareikalauti dokumentai arba jie neatitinka tikrovės;
>>> 2) reorganizavus su turtu susietų žetonų emitentą ar kriptoturto paslaugų teikėją, jo teisės ir pareigos, susijusios su su turtu susietų žetonų leidimu ar su kriptoturto paslaugų teikimu, pereis juridiniam asmeniui, kuris neturi teisės leisti su turtu susietų žetonų ar teikti kriptoturto paslaugų Lietuvos Respublikoje;
3) galima daryti išvadą, kad bus pažeidžiami su turtu susietų žetonų emitento žetonų turėtojo ar kriptoturto paslaugų teikėjo kliento turtiniai interesai arba gali kilti pavojus visos kriptoturto rinkos sistemos stabilumui ir patikimumui.
5. Jeigu reorganizuojant su turtu susietų žetonų emitentą ar kriptoturto paslaugų teikėją įsteigiamas naujas su turtu susietų žetonų emitentas ar kriptoturto paslaugų teikėjas, jis šio įstatymo nustatyta tvarka turi gauti su turtu susietų žetonų emitento ar kriptoturto paslaugų teikėjo licenciją.
6. Leidimas likviduoti su turtu susietų žetonų emitentą ar kriptoturto paslaugų teikėją neišduodamas, jeigu:
1) pateikti dokumentai neatitinka Dokumentų ir archyvų įstatyme ir jo įgyvendinamuosiuose teisės aktuose jiems nustatytų reikalavimų, priežiūros institucijos teisės aktuose nustatytų reikalavimų, pateikti ne visi privalomi pateikti dokumentai ar papildomai pareikalauti dokumentai arba jie neatitinka tikrovės;
2) galima daryti išvadą, kad bus pažeidžiami su turtu susietų žetonų emitento žetonų turėtojo ar kriptoturto paslaugų teikėjo kliento turtiniai interesai arba gali kilti pavojus visos kriptoturto rinkos sistemos stabilumui ir patikimumui.
7. Šio straipsnio 1 ir 6 dalys netaikomos, jeigu sprendimas likviduoti su turtu susietų žetonų emitentą ar kriptoturto paslaugų teikėją priimamas pagal šio įstatymo 3 straipsnio 7 dalį.

### f93030e32e8a
Tool says: the same word twice.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos kriptoturto rinkų įstatymas

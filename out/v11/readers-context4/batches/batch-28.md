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

## LIETUVOS RESPUBLIKOS ELEKTROS ENERGETIKOS ĮSTATYMO NR. VIII-1881 42, 43, 60 IR 69 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, long: the part in question whole, the rest shortened:
2 straipsnis. 43 straipsnio pakeitimas
Pakeisti 43 straipsnį ir jį išdėstyti taip:
„43 straipsnis. Visuomeninis elektros energijos tiekimas
1. Visuomeninis tiekėjas privalo sudaryti sutartis ir šioje dalyje nurodytais terminais tiekti elektros energiją visuomenine elektros energijos kaina visiems jam išduotoj […]
>>> 1) 2021 m. sausio 1 d. – visiems buitiniams vartotojams, kurių faktinis elektros energijos suvartojimas objekte laikotarpiu nuo 2019 m. birželio 1 d. iki 2020 m. gegužės 31 d. yra ne mažesnis kaip 5 000 kWh, taip pat buitiniams vartotojams, kurių objektai prijungti prie vidutinės įtampos elektros tinklų, išskyrus vartotojus, nurodytus šio įstatymo 69 straipsnio 14 ir 15 dalyse, ir pažeidžiamus vartotojus, kurie laikotarpiu nuo 2019 m. birželio 1 d. iki 2020 m. gruodžio 31 d. bent kartą buvo įgiję pažeidžiamo vartotojo statusą;
>>> 2) 2022 m. liepos 1 d. – visiems buitiniams vartotojams, kurių faktinis elektros energijos suvartojimas objekte laikotarpiu nuo 2020 m. birželio 1 d. iki 2021 m. gegužės 31 d. yra ne mažesnis kaip 1 000 kWh, išskyrus vartotojus, nurodytus šio įstatymo 69 straipsnio 14 ir 15 dalyse, ir pažeidžiamus vartotojus, kurie laikotarpiu nuo 2020 m. birželio 1 d. iki 2022 m. birželio 30 d. bent kartą buvo įgiję pažeidžiamo vartotojo statusą;
3) 2026 m. sausio 1 d. – visiems likusiems vartotojams, kuriems elektros energija tiekiama visuomenine elektros energijos kaina, įskaitant vartotojus, nurodytus šio įstat […]
2. Visuomeninis tiekėjas:
1) ne vėliau kaip iki 2021 m. rugpjūčio 1 d. raštu ir (ar) elektroninių ryšių priemonėmis informuoja šio straipsnio 1 dalies 2 ir 3 punktuose nurodytus vartotojus apie su […]
>>> 2) elektroninių ryšių priemonėmis pateikdamas vartotojų objektų numerius ne vėliau kaip iki 2021 m. rugpjūčio 1 d. informuoja skirstomųjų tinklų operatorių apie šio straipsnio 1 dalies 2 ir 3 punktuose nurodytus vartotojus ir ne vėliau kaip iki 2022 m. gegužės 1 d. – šio straipsnio 1 dalies 3 punkte nurodytus vartotojus, kuriems numatomas elektros energijos tiekimo visuomenine elektros energijos kaina nutraukimas (išskyrus atvejus, kai skirstomųjų tinklų operatorius toje pačioje licencijuojamos veiklos teritorijoje kartu vykdo ir elektros energijos visuomeninio tiekimo veiklą);
>>> 3) ne vėliau kaip iki 2022 m. gegužės 1 d. raštu ir (ar) elektroninių ryšių priemonėmis šio straipsnio 1 dalies 3 punkte nurodytiems vartotojams pateikia šios dalies 1 punkte nurodytą informaciją;
4) ne vėliau kaip iki 2025 m. kovo 1 d. raštu ir (ar) elektroninių ryšių priemonėmis informuoja šio straipsnio 1 dalies 3 punkte nurodytus vartotojus apie sutarties su vi […]
5) elektroninių ryšių priemonėmis pateikdamas vartotojų objektų numerius ne vėliau kaip iki 2025 m. kovo 1 d. informuoja skirstomųjų tinklų operatorių apie šio straipsnio […]
3. Skirstomųjų tinklų operatorius:
>>> 1) iš visuomeninio tiekėjo gavęs informaciją apie numatomą elektros energijos tiekimo visuomenine elektros energijos kaina nutraukimą konkretiems šio straipsnio 1 dalies 2 ir 3 punktuose nurodytiems vartotojams, duomenų teikimo sutartyje nustatyta tvarka perduoda visiems to pageidaujantiems nepriklausomiems tiekėjams šių vartotojų duomenis: objekto numerį, objekto adresą, kontaktinę informaciją: telefono ryšio numerį ir elektroninio pašto adresą, jeigu tokius duomenis skirstomųjų tinklų operatorius turi, vartotojo pasirinktą tarifą ar tarifo planą, įskaitant laiko zonų skaičių, per kalendorinį mėnesį objekte suvartotos elektros energijos kiekį per 12 kalendorinių mėnesių nuo 2020 m. birželio 1 d. iki 2021 m. gegužės 31 d. (kai nepriklausomiems tiekėjams perduodami šio straipsnio 1 dalies 2 ir 3 punktuose nurodytų vartotojų duomenys) ir nuo 2021 m. sausio 1 d. iki 2021 m. gruodžio 31 d. (kai nepriklausomiems tiekėjams perduodami šio straipsnio 1 dalies 3 punkte nurodytų vartotojų duomenys) laikotarpį;
2) nepriklausomiems tiekėjams perduoda vartotojų, kurių elektros įrenginiai pirmą kartą prie skirstomųjų tinklų prijungiami po 2022 m. gegužės 1 d., duomenis, nurodytus š […]
3) iš visuomeninio tiekėjo ne vėliau kaip iki 2025 m. kovo 1 d. gavęs informaciją apie numatomą elektros energijos tiekimo visuomenine elektros energijos kaina nutraukimą […]
4) nepriklausomiems tiekėjams perduoda vartotojų, kurių elektros įrenginiai pirmą kartą prie skirstomųjų tinklų prijungiami po 2025 m. kovo 1 d., duomenis, nurodytus šios […]
4. Skirstomųjų tinklų operatorius neteikia vartotojų duomenų nepriklausomam tiekėjui, jeigu vartotojas nesutinka, kad jo duomenys būtų perduoti, ir apie tai jis ne vėliau […]
5. Skirstomųjų tinklų operatorius neteikia vartotojų duomenų nepriklausomam tiekėjui, jeigu vartotojas nesutinka, kad jo duomenys būtų perduoti, ir apie tai jis ne vėliau […]
6. Šio straipsnio 3 dalies 1 punkte nurodytus duomenis skirstomųjų tinklų operatorius perduoda nepriklausomiems tiekėjams ne anksčiau kaip 2021 m. rugsėjo 1 d., kai apie  […]
7. Šio straipsnio 3 dalies 3 punkte nurodytus duomenis skirstomųjų tinklų operatorius perduoda nepriklausomiems tiekėjams ne anksčiau kaip 2025 m. balandžio 1 d., kai api […]
8. Kai vartotojo duomenys šio straipsnio 6 ir 7 dalyse nustatyta tvarka yra perduoti nepriklausomam tiekėjui, apie savo nesutikimą tvarkyti vartotojo duomenis vartotojas  […]
9. Nepriklausomi tiekėjai šiame straipsnyje nustatyta tvarka gautus vartotojų duomenis turi teisę tvarkyti (įskaitant teisę ir pareigą juos saugoti) tiek, kiek to reikia  […]
10. Nepriklausomi tiekėjai, pasibaigus šio straipsnio 9 dalyje nurodytam terminui, vartotojų, kuriems užtikrinamas garantinis tiekimas, kas mėnesį skirstomųjų tinklų oper […]
11. Nepriklausomi tiekėjai turi naudotis tik aktualiais skirstomųjų tinklų operatoriaus nepriklausomiems tiekėjams perduotais vartotojų duomenimis.
12. Kol šio straipsnio 6 ir 7 dalyse nustatyta tvarka ir terminais skirstomųjų tinklų operatorius vartotojų duomenų neperdavė nepriklausomiems tiekėjams, visuomeniniam ti […]
13. Jeigu vienas asmuo vykdo visuomeninio tiekimo veiklą ir nepriklausomo tiekimo veiklą, šis asmuo negali naudotis jo valdomais visuomeninio tiekimo veiklos vartotojų du […]
14. Buitiniams vartotojams, nepasirinkusiems nepriklausomo elektros energijos tiekėjo ar kai jų pasirinktas nepriklausomas tiekėjas nevykdo prisiimtų įsipareigojimų tiekt […]
15. Tinklų operatorius ne vėliau kaip prijungimo prie elektros tinklų dieną informuoja buitinį vartotoją, nepasirinkusį nepriklausomo tiekėjo, apie visuomeninį tiekėją, u […]
16. Visuomeninis tiekėjas neprivalo vykdyti šiame straipsnyje nurodytų reikalavimų, jeigu tai padaryti trukdo nuo visuomeninio tiekėjo nepriklausančios aplinkybės, tarp j […]

### x3e86498fa01
Tool says: a time limit has passed.
Details: terminas 2020-05-31 ankstesnis už priėmimo datą 2022-10-10 | limit: 2020-05-31, adopted: 2022-10-10
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ELEKTROS ENERGETIKOS ĮSTATYMO NR. VIII-1881 42, 43, 60 IR 69 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### xbb0986c40aa
Tool says: a time limit has passed.
Details: terminas 2020-12-31 ankstesnis už priėmimo datą 2022-10-10 | limit: 2020-12-31, adopted: 2022-10-10
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ELEKTROS ENERGETIKOS ĮSTATYMO NR. VIII-1881 42, 43, 60 IR 69 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### xbb2c351cb65
Tool says: a time limit has passed.
Details: terminas 2021-05-31 ankstesnis už priėmimo datą 2022-10-10 | limit: 2021-05-31, adopted: 2022-10-10
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ELEKTROS ENERGETIKOS ĮSTATYMO NR. VIII-1881 42, 43, 60 IR 69 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### xb800f91b7ef
Tool says: a time limit has passed.
Details: terminas 2022-06-30 ankstesnis už priėmimo datą 2022-10-10 | limit: 2022-06-30, adopted: 2022-10-10
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ELEKTROS ENERGETIKOS ĮSTATYMO NR. VIII-1881 42, 43, 60 IR 69 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### x3daa35e286f
Tool says: a time limit has passed.
Details: terminas 2022-05-01 ankstesnis už priėmimo datą 2022-10-10 | limit: 2022-05-01, adopted: 2022-10-10
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ELEKTROS ENERGETIKOS ĮSTATYMO NR. VIII-1881 42, 43, 60 IR 69 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### x550a3967610
Tool says: a time limit has passed.
Details: terminas 2022-05-01 ankstesnis už priėmimo datą 2022-10-10 | limit: 2022-05-01, adopted: 2022-10-10
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ELEKTROS ENERGETIKOS ĮSTATYMO NR. VIII-1881 42, 43, 60 IR 69 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### x40a3947b8e7
Tool says: a time limit has passed.
Details: terminas 2021-05-31 ankstesnis už priėmimo datą 2022-10-10 | limit: 2021-05-31, adopted: 2022-10-10
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ELEKTROS ENERGETIKOS ĮSTATYMO NR. VIII-1881 42, 43, 60 IR 69 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### x7d37f336a9b
Tool says: a time limit has passed.
Details: terminas 2021-12-31 ankstesnis už priėmimo datą 2022-10-10 | limit: 2021-12-31, adopted: 2022-10-10
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ELEKTROS ENERGETIKOS ĮSTATYMO NR. VIII-1881 42, 43, 60 IR 69 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos aplinkos apsaugos įstatymas
Citing article, whole:
37 straipsnis. Pareigūnai, turintys teisę tirti juridinių asmenų padarytus pažeidimus, surašyti juridinių asmenų padarytų pažeidimų protokolus ir nagrinėti bylas dėl ekonominių sankcijų skyrimo
¶1 Juridinių asmenų padarytus pažeidimus tiria, juridinių asmenų padarytų pažeidimų protokolus surašo ir bylas dėl ekonominių sankcijų skyrimo nagrinėja:
1) vyriausieji valstybiniai aplinkos apsaugos inspektoriai – dėl šio įstatymo 55–58 straipsniuose, 58^1 straipsnyje (dėl dažų, lakų, transporto priemonių pakartotinės apdailos produktų naudojimo Lietuvos Respublikos teritorijoje), 59–109 straipsniuose, 109^1 straipsnio pirmojoje, antrojoje, trečiojoje, ketvirtojoje, penktojoje, šeštojoje, septintojoje, devintojoje dalyse, 110, 110^1 straipsniuose, 110^3 straipsnio pirmojoje dalyje, 110^4–128 straipsniuose numatytų pažeidimų;
2) neteko galios nuo 2021-07-01;
3) neteko galios nuo 2021-07-01;
4) Lietuvos geologijos tarnybos prie Aplinkos ministerijos įgalioti valstybės tarnautojai – dėl šio įstatymo 113 ir 115^ straipsniuose numatytų pažeidimų;
5) Lietuvos transporto saugos administracijos įgalioti pareigūnai, kitų valstybinę kelių transporto kontrolę atliekančių viešojo administravimo subjektų įgalioti pareigūnai – dėl šio įstatymo 90 straipsnio 1, 2, 5, 6 dalyse, 91 straipsnio 1, 2, 6, 7 dalyse numatytų pažeidimų, padarytų keliuose ir kelių apsaugos zonose;
6) Muitinės departamento prie Lietuvos Respublikos finansų ministerijos įgalioti muitinės pareigūnai – dėl šio įstatymo 58^1 straipsnyje (dėl dažų, lakų, transporto priemonių pakartotinės apdailos produktų tiekimo Lietuvos Respublikos rinkai), 78 straipsnio pirmojoje, antrojoje, trečiojoje, ketvirtojoje, penktojoje, šeštojoje, septintojoje, aštuntojoje, devintojoje dalyse (dėl atliekų įvežimo, importo į Lietuvos Respublikos teritoriją, išvežimo ar eksporto iš Lietuvos Respublikos teritorijos ar vežimo tranzitu per Lietuvos Respublikos teritoriją), 79 straipsnio pirmojoje, antrojoje, trečiojoje, ketvirtojoje, šeštojoje, septintojoje, aštuntojoje dalyse (dėl atliekų įvežimo, importo į Lietuvos Respublikos teritoriją, išvežimo ar eksporto iš Lietuvos Respublikos teritorijos ar vežimo tranzitu per Lietuvos Respublikos teritoriją), 87 straipsnyje, 95 straipsnyje (dėl įvežimo į Lietuvos Respublikos teritoriją), 98 straipsnyje (dėl įvežimo į Lietuvos Respublikos teritoriją), 100 straipsnyje (dėl įvežimo į Lietuvos Respublikos teritoriją), 101 straipsnyje (dėl įvežimo į Lietuvos Respublikos teritoriją), 109 straipsnio aštuntojoje dalyje, 109^1 straipsnio pirmojoje, antrojoje, devintojoje dalyse, 110 straipsnio ketvirtojoje, aštuntojoje, devintojoje dalyse, 110^1 straipsnio septintojoje, vienuoliktojoje, dvyliktojoje dalyse, 110^3 straipsnio antrojoje dalyje, 122^1 straipsnio pirmojoje, antrojoje dalyse, 122^2 straipsnio pirmojoje, antrojoje dalyse, 122^3 straipsnio pirmojoje, antrojoje dalyse, 122^4 straipsnio trečiojoje, ketvirtojoje dalyse, 122^6 straipsnio pirmojoje, antrojoje dalyse numatytų pažeidimų;
7) Valstybinės vartotojų teisių apsaugos tarnybos įgalioti pareigūnai – dėl šio įstatymo 58^1, 97, 98, 100 straipsniuose, 109 straipsnio pirmojoje, vienuoliktojoje, dvyliktojoje, keturioliktojoje, septynioliktojoje, dvidešimt pirmojoje dalyse, 110 straipsnio ketvirtojoje, aštuntojoje, devintojoje dalyse, 110^1 straipsnio septintojoje ir devintojoje dalyse, 118^2 straipsnyje, 128^1 straipsnyje numatytų pažeidimų;
8) Valstybinės darbo inspekcijos prie Socialinės apsaugos ir darbo ministerijos įgalioti pareigūnai – dėl šio įstatymo 109^ straipsnio 1, 13, 19 dalyse numatytų pažeidimų.
9. Valstybinės maisto ir veterinarijos tarnybos įgalioti pareigūnai – dėl šio Įstatymo 118^2 straipsnyje numatytų pažeidimų;
10) NVS centras – dėl šio įstatymo 109^1 straipsnio aštuntojoje dalyje numatytų pažeidimų.
¶2 Teisę tirti juridinių asmenų padarytus pažeidimus, surašyti juridinių asmenų padarytų pažeidimų protokolus ir perduoti bylą dėl ekonominės sankcijos skyrimo nagrinėti šio straipsnio 1 dalies 1 punkte nurodytiems pareigūnams turi:
1) neteko galios nuo 2021-07-01;
2) neteko galios nuo 2021-07-01;
3) Lietuvos transporto saugos administracijos įgalioti pareigūnai, kitų valstybinę kelių transporto kontrolę atliekančių viešojo administravimo subjektų įgalioti pareigūnai – dėl šio įstatymo 90 straipsnio 3, 7 dalyse, 91 straipsnio 3, 4, 8, 9 dalyse numatytų pažeidimų, padarytų keliuose ir kelių apsaugos zonose;
4) Muitinės departamento prie Lietuvos Respublikos finansų ministerijos nustatyta tvarka įgalioti muitinės pareigūnai – dėl šio įstatymo 78 straipsnio 10 dalyje (dėl atliekų įvežimo, importo į Lietuvos Respublikos teritoriją, išvežimo ar eksporto iš Lietuvos Respublikos teritorijos ar vežimo tranzitu per Lietuvos Respublikos teritoriją), 79 straipsnio 5, 9, 10 dalyse (dėl atliekų įvežimo, importo į Lietuvos Respublikos teritoriją, išvežimo ar eksporto iš Lietuvos Respublikos teritorijos ar vežimo tranzitu per Lietuvos Respublikos teritoriją), 109^1 straipsnio 3, 4, 7 dalyse numatytų pažeidimų;
5) Valstybinės darbo inspekcijos prie Socialinės apsaugos ir darbo ministerijos įgalioti pareigūnai – dėl šio įstatymo 109 straipsnio 22, 23, 24, 25 dalyse, 109^1 straipsnio 5, 6, 7 dalyse numatytų pažeidimų;
6) Valstybinės vartotojų teisių apsaugos tarnybos įgalioti pareigūnai – dėl šio įstatymo 109 straipsnio 2, 18, 23, 24, 25 dalyse, 109^1 straipsnio 4 dalyje (dėl gyvsidabrio savo sudėtyje turinčių produktų, nurodytų Reglamento (ES) 2017/852 II priede, importo į Lietuvos Respublikos teritoriją) ir 7 dalyje (dėl naujų produktų, kurių sudėtyje yra gyvsidabrio, tiekimo rinkai) numatytų pažeidimų;
7) vyresnieji valstybiniai aplinkos apsaugos inspektoriai ir valstybiniai aplinkos apsaugos inspektoriai – dėl šio Įstatymo 55–58 straipsniuose, 58^1 straipsnyje (dėl dažų, lakų, transporto priemonių pakartotinės apdailos produktų naudojimo Lietuvos Respublikos teritorijoje), 59–109 straipsniuose, 109^1 straipsnio pirmojoje, antrojoje, trečiojoje, ketvirtojoje, penktojoje, šeštojoje, septintojoje, devintojoje dalyse, 110, 110^1 straipsniuose, 110^3 straipsnio pirmojoje dalyje, 110^4–128 straipsniuose numatytų pažeidimų;
>>> 8) Valstybinės augalininkystės tarnybos prie Žemės ūkio ministerijos pareigūnai – dėl šio įstatymo 109^1 straipsnio 4 dalyje (dėl augalų apsaugos produktų importo į Lietuvos Respublikos teritoriją) ir 7 dalyje (dėl augalų apsaugos produktų tiekimo rinkai) numatytų pažeidimų;
9) viešosios įstaigos Lietuvos prabavimo rūmų įgalioti pareigūnai – dėl šio įstatymo 109 straipsnio 23 dalyje numatytų pažeidimų.

### 9f4fb319a09b
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Valstybinės augalininkystės tarnyba prie Žemės ūkio ministerijos“, kuri paskutinį teisės aktą registre priėmė 2013-12-02
Register: „Valstybinės augalininkystės tarnyba prie Žemės ūkio ministerijos“ adopted 232 acts, the first 2010-07-02, the last 2013-12-02.
Adopted / register number of the citing law: Lietuvos Respublikos aplinkos apsaugos įstatymas

---

## LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 PAKEITIMO ĮSTATYMO NR. XII-2512 1 IR 3 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, whole:
22 straipsnis. 1 straipsnyje išdėstyto Lietuvos Respublikos socialinio draudimo pensijų įstatymo 42 straipsnio pakeitimas
Pakeisti 1 straipsnyje išdėstyto Lietuvos Respublikos socialinio draudimo pensijų įstatymo 42 straipsnį ir jį išdėstyti taip:
„42 straipsnis. Pensijos skyrimas asmeniui gyvenant užsienio valstybėje ir pensijos mokėjimas pensijos gavėjui persikėlus gyventi į užsienio valstybę
1. Asmeniui gyvenant užsienio valstybėje, kurioje jam taikomos Lietuvos Respublikos tarptautinių sutarčių ar Europos Sąjungos socialinės apsaugos sistemų koordinavimo reglamentų nuostatos dėl pensijų mokėjimo, pensija skiriama ir mokama pagal šį įstatymą ir Lietuvos Respublikos tarptautinių sutarčių ar Europos Sąjungos socialinės apsaugos sistemų koordinavimo reglamentų nuostatas dėl pensijų mokėjimo.
2. Asmeniui gyvenant užsienio valstybėje, kurioje jam netaikomos Lietuvos Respublikos tarptautinių sutarčių ar Europos Sąjungos socialinės apsaugos sistemų koordinavimo reglamentų nuostatos dėl pensijų mokėjimo, pensija skiriama už šio įstatymo 10 straipsnio 8 dalyje nurodytus stažo laikotarpius.
3. Pensijos gavėjui persikėlus gyventi į užsienio valstybę, kurioje jam netaikomos Lietuvos Respublikos tarptautinių sutarčių ar Europos Sąjungos socialinės apsaugos sistemų koordinavimo reglamentų nuostatos dėl pensijų mokėjimo, jam mokama paskirtoji pensija, jeigu pensijos gavėjas yra įgijęs ne mažesnį kaip minimalųjį stažą atitinkamos rūšies pensijai gauti ir visą šį stažą įgijo dirbdamas Lietuvos įmonėse arba pensijos gavėjas yra reabilituotas politinis kalinys ar tremtinys, įgijęs dalį stažo kalinimo metu ar tremtyje. Tais atvejais, kai pensijos gavėjas yra įgijęs ne mažesnį kaip minimalųjį stažą atitinkamos rūšies pensijai gauti dirbdamas Lietuvos įmonėse, tačiau į jo stažą buvo įskaityti laikotarpiai, įgyti dirbant užsienio valstybėse, pensija perskaičiuojama tik pagal stažo, įgyto dirbant Lietuvos įmonėse, duomenis ir mokama perskaičiuota pensija.
>>> 4. Našlių ar našlaičių pensijos gavėjui, persikėlusiam gyventi į užsienio valstybę, kurioje jam netaikomos Lietuvos Respublikos tarptautinių sutarčių ar Europos Sąjungos socialinės apsaugos sistemų koordinavimo reglamentų nuostatos dėl pensijų mokėjimo, paskirtoji našlių ar našlaičių pensija mokama, jei mirusysis (paskelbtas mirusiu) atitiko šio įstatymo 35 straipsnio 4 dalyje nurodytas sąlygas. Jeigu našlių pensija, paskirta iki 2007 m. sausio 1 d., ar našlaičių pensija buvo paskirta už mirusiojo (paskelbto mirusiu) įgytą minimalųjį stažą atitinkamos rūšies pensijai gauti dirbant Lietuvos įmonėse, tačiau į jo stažą buvo įskaityti laikotarpiai, įgyti dirbant užsienio valstybėse, našlių ar našlaičių pensija perskaičiuojama šio straipsnio 3 dalyje nustatyta tvarka pagal mirusiojo (paskelbto mirusiu) stažo, įgyto dirbant Lietuvos įmonėse, duomenis ir mokama perskaičiuota pensija.
5. Kitais atvejais užsienio valstybėje gyvenančiam asmeniui, neatitinkančiam šio straipsnio 2, 3 ir 4 dalyse nustatytų sąlygų, pensija mokama dar šešis mėnesius po asmens išvykimo mėnesio ir po to jos mokėjimas nutraukiamas.
6. Šio straipsnio 2, 3, 4 ir 5 dalių nuostatos dėl pensijos mokėjimo pensijos gavėjui persikėlus gyventi į užsienio valstybę taikomos tik tais atvejais, kai pensijos gavėjas išvyksta į užsienio valstybę, kurioje jam netaikomos Lietuvos Respublikos tarptautinių sutarčių ar Europos Sąjungos socialinės apsaugos sistemų koordinavimo reglamentų nuostatos dėl pensijų mokėjimo. Lietuvos Respublikai prisijungus prie tarptautinių konvencijų arba sudarius tarptautines sutartis dėl pensijų mokėjimo, pensija mokama taip, kaip nustatyta tarptautinėse konvencijose arba sutartyse.“

### x9fe9482554a
Tool says: a time limit has passed.
Details: terminas 2007-01-01 ankstesnis už priėmimo datą 2017-12-12 | limit: 2007-01-01, adopted: 2017-12-12
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 PAKEITIMO ĮSTATYMO NR. XII-2512 1 IR 3 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## LIETUVOS RESPUBLIKOS ĮSTATYMO „DĖL EUROPOS SĄJUNGOS VALSTYBIŲ NARIŲ SPRENDIMŲ BAUDŽIAMOSIOSE BYLOSE TARPUSAVIO PRIPAŽINIMO IR VYKDYMO“ NR. XII-1322 1, 2 STRAIPS
Citing article, whole:
9 straipsnis. 87 straipsnio pakeitimas
Pakeisti 87 straipsnį ir jį išdėstyti taip:
„87 straipsnis. Įstatymo taikymas
>>> 1. Šio įstatymo II ir III skyrių nuostatos taikomos sprendimams dėl laisvės atėmimo bausmės, kurie priimti po 2011 m. gruodžio 5 d. Tais atvejais, kai sprendimas dėl laisvės atėmimo bausmės priimtas iki 2011 m. gruodžio 5 d., taikomos Lietuvos Respublikos baudžiamojo proceso kodekso 365 straipsnio ir atitinkamos tarptautinių sutarčių nuostatos.
2. Informaciją apie Lietuvos Respublikoje gautų, pripažintų ir atsisakytų pripažinti, taip pat kitoms Europos Sąjungos valstybėms narėms perduotų vykdyti ir kitose Europos Sąjungos valstybėse narėse pripažintų ar atsisakytų pripažinti sprendimų dėl laisvės atėmimo bausmės ir sprendimų dėl su laisvės atėmimu nesusijusios bausmės, ir sprendimų dėl probacijos skaičių renka, sistemina ir kiekvienais metais iki vasario 1 dienos Lietuvos Respublikos teisingumo ministerijai teikia Nacionalinė teismų administracija.
3. Informaciją apie šio įstatymo II ir III skyriuose nustatyta tvarka iš kitų Europos Sąjungos valstybių narių perimtų ir kitoms Europos Sąjungos valstybėms narėms perduotų nuteistųjų skaičių renka, sistemina ir kiekvienais metais iki vasario 1 dienos Lietuvos Respublikos teisingumo ministerijai teikia Viešojo saugumo tarnyba prie Lietuvos Respublikos vidaus reikalų ministerijos.
4. Informaciją apie kitoms Europos Sąjungos valstybėms narėms perduotų vykdyti ir kitose Europos Sąjungos valstybėse narėse įvykdytų turto (arba įrodymų) arešto akto liudijimų, taip pat iš kitų Europos Sąjungos valstybių narių gautų, pripažintų ir įvykdytų ar atsisakytų pripažinti ir įvykdyti turto (įrodymų) arešto akto liudijimų, nurodytų šio įstatymo XII, XIII ir XVI skyriuose, skaičių renka, sistemina ir kiekvienais metais iki vasario 1 dienos Lietuvos Respublikos teisingumo ministerijai teikia Lietuvos Respublikos generalinė prokuratūra.
5. Informaciją apie kitoms Europos Sąjungos valstybėms narėms perduotų vykdyti ir apie kitose Europos Sąjungos valstybėse narėse įvykdytų sprendimų konfiskuoti turtą, taip pat apie iš kitų Europos Sąjungos valstybių narių gautų, pripažintų ir įvykdytų ar atsisakytų pripažinti ar įvykdyti sprendimų konfiskuoti turtą, nurodytų šio įstatymo XIV, XV ir XVII skyriuose, skaičių renka, sistemina ir kiekvienais metais iki vasario 1 dienos Lietuvos Respublikos teisingumo ministerijai teikia Nacionalinė teismų administracija.
6. Šio įstatymo XII, XIII, XIV ir XV skyrių nuostatos taikomos tik toms Europos Sąjungos valstybėms narėms, kurioms netaikomas Reglamentas (ES) 2018/1805.“

### xb60b7f6b456
Tool says: a time limit has passed.
Details: terminas 2011-12-05 ankstesnis už priėmimo datą 2020-12-03 | limit: 2011-12-05, adopted: 2020-12-03
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ĮSTATYMO „DĖL EUROPOS SĄJUNGOS VALSTYBIŲ NARIŲ SPRENDIMŲ BAUDŽIAMOSIOSE BYLOSE TARPUSAVIO PRIPAŽINIMO IR VYKDYMO“ NR. XII-1322 1, 2 STRAIPSNIŲ, XIV, XV SKYRIŲ IR PRIEDO PAKEITIMO,

---

## Lietuvos Respublikos sveikatos draudimo įstatymas
Citing article, whole:
25 straipsnis. Asmens sveikatos priežiūros paslaugų apmokėjimas Privalomojo sveikatos draudimo fondo biudžeto lėšomis
1. Asmens sveikatos priežiūros paslaugų, apmokamų iš Privalomojo sveikatos draudimo fondo biudžeto, apmokėjimo tvarkas ir būdus Valstybinės ligonių kasos teikimu nustato sveikatos apsaugos ministras.
>>> 2. Sveikatos apsaugos ministras, įvertinęs Privalomojo sveikatos draudimo tarybos nuomonę, tvirtina Asmens sveikatos priežiūros paslaugų, apmokamų iš Privalomojo sveikatos draudimo fondo biudžeto, bazinių kainų nustatymo metodiką ir pagal šią metodiką Valstybinės ligonių kasos apskaičiuotas asmens sveikatos priežiūros paslaugų, apmokamų iš Privalomojo sveikatos draudimo fondo biudžeto, bazines kainas.

### f79e7bede003
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Privalomojo sveikatos draudimo taryba“, kuri paskutinį teisės aktą registre priėmė 2002-04-23
Register: „Privalomojo sveikatos draudimo taryba“ adopted 36 acts, the first 1999-02-11, the last 2002-04-23.
Adopted / register number of the citing law: Lietuvos Respublikos sveikatos draudimo įstatymas

---

## LIETUVOS RESPUBLIKOS SOCIALINIŲ PASLAUGŲ ĮSTATYMO NR. X-493 1, 2, 3, 4, 6, 8, 11, 14, 15, 16, 17, 18, 19, 20, 26, 29, 34, 38 STRAIPSNIŲ PAKEITIMO, ĮSTATYMO PAPI
Citing article, whole:
23 straipsnis. 38 straipsnio pakeitimas
¶1 Pakeisti 38 straipsnio 4^1 dalį ir ją išdėstyti taip:
>>> ¶2 „4^1. Socialinės paslaugos senyvo amžiaus asmenims, suaugusiems asmenims su negalia, vaikams su negalia, iki 2007 m. sausio 1 d. pradėjusiems gauti ilgalaikę socialinę globą apskričių viršininkų socialinių paslaugų įstaigose ir nepertraukiamai ją gavusiems iki 2020 m. spalio 31 d. imtinai, nuo 2020 m. lapkričio 1 d. socialinės apsaugos ir darbo ministro nustatyta tvarka finansuojamos iš valstybės biudžeto lėšų, netaikant šio įstatymo aštuntojo skirsnio nuostatų.“

### xbe3c436c345
Tool says: a time limit has passed.
Details: terminas 2007-01-01 ankstesnis už priėmimo datą 2021-12-23 | limit: 2007-01-01, adopted: 2021-12-23
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SOCIALINIŲ PASLAUGŲ ĮSTATYMO NR. X-493 1, 2, 3, 4, 6, 8, 11, 14, 15, 16, 17, 18, 19, 20, 26, 29, 34, 38 STRAIPSNIŲ PAKEITIMO, ĮSTATYMO PAPILDYMO 6^1, 19^3, 20^1, 20^2 sTRAIPSNIAIS

### x51fd69a459f
Tool says: a time limit has passed.
Details: terminas 2020-10-31 ankstesnis už priėmimo datą 2021-12-23 | limit: 2020-10-31, adopted: 2021-12-23
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SOCIALINIŲ PASLAUGŲ ĮSTATYMO NR. X-493 1, 2, 3, 4, 6, 8, 11, 14, 15, 16, 17, 18, 19, 20, 26, 29, 34, 38 STRAIPSNIŲ PAKEITIMO, ĮSTATYMO PAPILDYMO 6^1, 19^3, 20^1, 20^2 sTRAIPSNIAIS

---

## LIETUVOS RESPUBLIKOS ŽEMĖS ĮSTATYMO NR. I-446 2, 7, 8, 9, 10, 11, 15, 22, 23, 29, 32, 34, 35, 37, 40, 41, 43, 45, 47, 55, 56, 64, 66 STRAIPSNIŲ IR VI^1 SKYRIAUS
Citing article, long: the part in question whole, the rest shortened:
6 straipsnis. 11 straipsnio pakeitimas
Pakeisti 11 straipsnį ir jį išdėstyti taip:
„11 straipsnis. Valstybinės žemės nuosavybės teisės perleidimas
1. Valstybinės žemės sklypus (jų dalis) kitų asmenų nuosavybėn įstatymų ir kitų teisės aktų nustatyta tvarka perleidžia:
1) centralizuotai valdomo valstybės turto valdytojas – kai valstybinės žemės sklypai (jų dalys) pagal teritorijų planavimo dokumentus ar žemės valdos projektus yra priski […]
2) Vyriausybė – kai šio ir kitų įstatymų nustatytais atvejais valstybinės žemės sklypai (jų dalys) yra perduodami neatlygintinai savivaldybių nuosavybėn;
3) Nacionalinė žemės tarnyba – visais kitais atvejais. Sprendimą parduoti valstybinės žemės sklypą (jo dalį) priima ir valstybinės žemės pirkimo–pardavimo sutartį sudaro  […]
2. Valstybinės žemės sklypo (jo dalies) pirkimo–pardavimo sutartyje turi būti numatoma, kad pirkėjas savo lėšomis per 3 mėnesius nuo žemės sklypo (jo dalies) perdavimo pr […]
3. Pagal Žemės reformos įstatymą suformuoti valstybinės žemės sklypai parduodami Žemės reformos įstatymo nustatyta tvarka.
4. Valstybinės žemės sklypai (jų dalys), išskyrus šio straipsnio 5 dalyje nustatytus atvejus, parduodami aukciono būdu asmeniui, kuris už parduodamą žemės sklypą (jo dalį […]
5. Valstybinės žemės sklypai (jų dalys) parduodami be aukciono:
1) jeigu jie užstatyti fiziniams ir juridiniams asmenims nuosavybės teise priklausančiais statiniais ar įrenginiais ir naudojami bei būtini jiems eksploatuoti pagal pagri […]
>>> 2) jeigu teisės aktų nustatyta tvarka jie suteikti sodininkų bendrijoms, – šių bendrijų nariams, taip pat kiti mėgėjų sodo teritorijoje esantys žemės sklypai (jų dalys) – jų naudotojams. Sodo sklypai (jų dalys), sodininkų bendrijos valdybos sprendimais suteikti bendrijų nariams ir naudotojams iki 1995 m. gegužės 18 d., prilyginami suteiktiems teisės aktų nustatyta tvarka;
3) jeigu teisės aktų nustatyta tvarka jie suteikti individualiems gyvenamiesiems namams statyti miesto ir kaimo gyvenamosiose vietovėse ir už šiuos valstybinės žemės skly […]
4) jeigu jie įsiterpę tarp privačių žemės sklypų ir neviršija šio įstatymo 9 straipsnio 7 dalyje ar Saugomų teritorijų įstatyme, ar Žemės reformos įstatyme, ar Žemės ūkio […]
5) jeigu jie yra su įrengtais akvakultūros tvenkiniais (įskaitant užtvankos įrenginių užimtą žemę), – tvenkiniuose akvakultūrai naudojamų statinių ar įrenginių savininkam […]
6) jeigu žemės sklypas valstybei priklauso bendrosios dalinės nuosavybės teise su kitais bendraturčiais – privačiais asmenimis, – šiems bendraturčiams, kai nėra galimybės […]
7) kitais valstybinės žemės sklypų (jų dalių) nuosavybės teisės perleidimą reglamentuojančių įstatymų nustatytais atvejais.
6. Parduodamų valstybinės žemės sklypų dydis nustatomas pagal teritorijų planavimo dokumentus ar žemės valdos projektus. Didžiausius parduodamų valstybinės žemės sklypų d […]
7. Valstybinės žemės sklypų (jų dalių) pardavimo aukciono būdu ir be aukciono tvarką nustato Vyriausybė. Parduodant valstybinės žemės sklypą (jo dalį) be aukciono fizinia […]
>>> 1) vieną kartą tam pačiam fiziniam asmeniui parduodant vieną, ne didesnį kaip 0,06 hektaro žemės sklypą (jo dalį) gyvenamosios paskirties pastatų naudojimui, esantį iki 1995 m. birželio 1 d. nustatyta tvarka patvirtintose miestų ribose ir iki šios datos miestams priskirtose teritorijose;
2) vieną kartą tam pačiam fiziniam asmeniui parduodant vieną, ne didesnį kaip 0,15 hektaro žemės sklypą (jo dalį) gyvenamosios paskirties pastatų naudojimui, esantį kaimo […]
8. Žemės ūkio paskirties ir miškų ūkio paskirties valstybinės žemės sklypų (jų dalių), taip pat gamtos ir kultūros paveldo objektų teritorijose bei kitose saugomose terit […]
9. Vandens telkiniai, išskyrus priskirtus valstybinės reikšmės paviršiniams vandens telkiniams, šio įstatymo ir Žemės reformos įstatymo nustatyta tvarka ir sąlygomis gali […]
10. Valstybinės žemės sklypų (jų dalių), reikalingų naujos branduolinės (atominės) elektrinės, nurodytos Lietuvos Respublikos branduolinės (atominės) elektrinės įstatyme, […]
11. Valstybinės žemės sklypai (jų dalys) negali būti parduodami privačion nuosavybėn, jeigu pagal teritorijų planavimo dokumentus nustatyta, kad statiniai ir (ar) įrengin […]
12. Aukciono būdu išnuomotame valstybinės žemės sklype (jo dalyje) valstybinės žemės sklypo (jo dalies) nuomininkui pastačius naujus statinius ar įrenginius, valstybinės  […]
13. Valstybinės žemės sklypai neformuojami ir neparduodami šio įstatymo 9 straipsnio 25 dalyje nurodytais atvejais.
14. Kai pagal teritorijų planavimo dokumentą ar žemės valdos projektą keliems savarankiškai funkcionuojantiems statiniams ir (ar) įrenginiams, Nekilnojamojo turto registr […]
15. Šiame straipsnyje nustatytais atvejais, parduodant valstybinės žemės sklypo dalį, pirkėjo iniciatyva ir lėšomis parduodama valstybinės žemės sklypo dalis atidalijama  […]

### xf108b69cb3c
Tool says: a time limit has passed.
Details: terminas 1995-05-18 ankstesnis už priėmimo datą 2025-05-15 | limit: 1995-05-18, adopted: 2025-05-15
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ŽEMĖS ĮSTATYMO NR. I-446 2, 7, 8, 9, 10, 11, 15, 22, 23, 29, 32, 34, 35, 37, 40, 41, 43, 45, 47, 55, 56, 64, 66 STRAIPSNIŲ IR VI^1 SKYRIAUS PAKEITIMO ĮSTATYMAS

### x982c0ff61ef
Tool says: a time limit has passed.
Details: terminas 1995-06-01 ankstesnis už priėmimo datą 2025-05-15 | limit: 1995-06-01, adopted: 2025-05-15
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ŽEMĖS ĮSTATYMO NR. I-446 2, 7, 8, 9, 10, 11, 15, 22, 23, 29, 32, 34, 35, 37, 40, 41, 43, 45, 47, 55, 56, 64, 66 STRAIPSNIŲ IR VI^1 SKYRIAUS PAKEITIMO ĮSTATYMAS

---

## LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 1, 2, 5, 6, 10, 13, 20, 23, 35, 36, 38, 39, 40, 41, 58, 59 STRAIPSNIŲ, III SKYRIAUS IR ĮSTAT
Citing article, whole:
1 straipsnis. 1 straipsnio pakeitimas
¶1 Pakeisti 1 straipsnio 2 dalį ir ją išdėstyti taip:
¶2 „2. Šis įstatymas taikomas:
1) asmenims, atitinkantiems šio įstatymo nustatytus pensijų socialinio draudimo stažo bei kitus šio įstatymo nustatytus reikalavimus atitinkamos rūšies socialinio draudimo pensijai skirti ir bent vieną iš šių sąlygų:
¶3 a) jie yra sukakę šiame įstatyme nustatytą socialinio draudimo senatvės pensijos amžių (toliau – senatvės pensijos amžius) arba jiems iki šiame įstatyme nustatyto senatvės pensijos amžiaus yra likę ne daugiau kaip 5 metai;
¶4 b) jie yra asmenys, kuriems Lietuvos Respublikos asmens su negalia teisių apsaugos pagrindų įstatymo nustatyta tvarka nustatytas 55 procentų ar mažesnis dalyvumo lygis (toliau – asmuo su negalia);
>>> ¶5 c) jie yra asmenys, kurie iki 2005 m. birželio 30 d. buvo pripažinti invalidais, ar asmenys, kuriems nuo 2005 m. liepos 1 d. iki 2023 m. gruodžio 31 d. buvo nustatytas 55 procentų ar mažesnis darbingumo lygis (toliau – nedarbingais ar iš dalies darbingais pripažinti asmenys);
2) mirus šios dalies 1 punkte nurodytiems asmenims arba juos paskelbus mirusiais – jų sutuoktiniams ir vaikams (įvaikiams).“

### x658bdfb210e
Tool says: a time limit has passed.
Details: terminas 2005-06-30 ankstesnis už priėmimo datą 2023-12-14 | limit: 2005-06-30, adopted: 2023-12-14
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 1, 2, 5, 6, 10, 13, 20, 23, 35, 36, 38, 39, 40, 41, 58, 59 STRAIPSNIŲ, III SKYRIAUS IR ĮSTATYMO 3, 6 PRIEDŲ PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos finansų rinkos priežiūros sistemos pertvarkos įstatymas
Citing article, whole:
7 straipsnis. Priežiūros institucijų likvidavimo užbaigimo finansavimas
>>> 1. Finansines prievoles, susijusias su Draudimo priežiūros komisijos ir Vertybinių popierių komisijos pirmininkų, šių komisijų narių, valstybės tarnautojų ir darbuotojų, dirbančių pagal darbo sutartis, atleidimu dėl priežiūros institucijų likvidavimo, nuo 2012 m. sausio 1 d. perima valstybė. Šios prievolės vykdomos iš Lietuvos Respublikos finansų ministerijai tam skirtų Lietuvos Respublikos valstybės biudžeto asignavimų.
2. Priežiūros institucijų likvidavimo procedūros užbaigiamos iš Lietuvos Respublikos finansų ministerijai tam skirtų Lietuvos Respublikos valstybės biudžeto asignavimų.

### 0d579a6d2c85
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos vertybinių popierių komisija“, kuri paskutinį teisės aktą registre priėmė 2011-12-22
Register: „Lietuvos Respublikos vertybinių popierių komisija“ adopted 392 acts, the first 1996-11-04, the last 2011-12-22.
Adopted / register number of the citing law: Lietuvos Respublikos finansų rinkos priežiūros sistemos pertvarkos įstatymas

### f03cc2586cee
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos draudimo priežiūros komisija“, kuri paskutinį teisės aktą registre priėmė 2011-12-28
Register: „Lietuvos Respublikos draudimo priežiūros komisija“ adopted 559 acts, the first 2004-01-08, the last 2011-12-28.
Adopted / register number of the citing law: Lietuvos Respublikos finansų rinkos priežiūros sistemos pertvarkos įstatymas

---

## Lietuvos Respublikos Konstitucinio Teismo įstatymas
Citing article, whole:
86 straipsnis. Konstitucinio Teismo kanceliarija
>>> ¶1 Konstitucinis Teismas turi kanceliariją. Jos struktūrą ir nuostatus tvirtina Konstitucinis Teismas. Konstitucinio Teismo kanceliarijai vadovauja Konstitucinio Teismo kancleris. Jis pavaldus Konstitucinio Teismo pirmininkui.
¶2 Konstitucinio Teismo kancleris tvirtina Konstitucinio Teismo valstybės tarnautojų ir darbuotojų, dirbančių pagal darbo sutartis ir gaunančių darbo užmokestį iš valstybės biudžeto, pareigybių sąrašą ir pareigybių aprašymus.
¶3 Konstitucinio Teismo kancleris, Konstitucinio Teismo valstybės tarnautojai ir kiti darbuotojai į pareigas priimami įstatymų nustatyta tvarka.

### 70fa99051bad
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos Konstitucinio Teismo įstatymas

---

## Lietuvos bankas 2017-07-13 nutarimas Nr. 03-115: Dėl Kredito unijų kapitalo pakankamumo skaičiavimo taisyklių ir kredito unijų priežiūrai skirtų ataskaitų formų
Citing article, whole:
>>> pajiniai įnašai, įmokėti už iki 2016 m. gruodžio 31 d. įsigytus papildomus pajus, kurie neatitinka Lietuvos Respublikos kredito unijų įstatymo 14 straipsnio nuostatų;

### x4563c2b7ee2
Tool says: a time limit has passed.
Details: terminas 2016-12-31 ankstesnis už priėmimo datą 2017-07-13 | limit: 2016-12-31, adopted: 2017-07-13
Adopted / register number of the citing law: Lietuvos bankas 2017-07-13 nutarimas Nr. 03-115: Dėl Kredito unijų kapitalo pakankamumo skaičiavimo taisyklių ir kredito unijų priežiūrai skirtų ataskaitų formų patvirti

---

## Lietuvos Respublikos etninės kultūros valstybinės globos pagrindų įstatymas
Citing article, whole:
5 straipsnis. Etninės kultūros valstybinę globą užtikrinančios institucijos
¶1 Etninės kultūros valstybinę globą pagal savo kompetenciją užtikrina šios institucijos:
1) Lietuvos Respublikos Seimas (toliau – Seimas) formuoja etninės kultūros globos ir nematerialaus kultūros paveldo apsaugos politiką;
2) Etninės kultūros globos taryba, kaip ekspertinė įvairių etninės kultūros sričių atstovus sujungianti institucija, padeda Seimui ir Vyriausybei spręsti strateginius etninės kultūros valstybinės globos ir politikos bei nematerialaus kultūros paveldo apsaugos klausimus;
>>> 3) Vyriausybė, Kultūros ministerija, Švietimo ir mokslo ministerija bei kitos ministerijos ir jų valdymo sričiai priskirtos etninės kultūros valstybinės globos institucijos bei jų padaliniai užtikrina etninės kultūros politikos bei nematerialaus kultūros paveldo apsaugos įgyvendinimą ir sudaro sąlygas etninės kultūros veiklai, sklaidai ir tyrimams;
4) savivaldybių institucijos rūpinasi vietos etninės kultūros išsaugojimu ir stiprinimu, išlaiko esamas ir (ar) steigia naujas etninės kultūros gyvosios tradicijos globai bei nematerialaus kultūros paveldo apsaugai reikalingas institucijas ar padalinius, darbuotojų etatus, bendradarbiaudamos su šalies mokslinių tyrimų institutais ir etninės kultūros srities asociacijomis organizuoja etninės kultūros vertybių nustatymą, rinkimą, fiksavimą ir tyrinėjimą.

### 611f221e9622
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos etninės kultūros valstybinės globos pagrindų įstatymas

---

## Lietuvos Respublikos Konstitucija
Citing article, whole:
82 straipsnis
¶1 Išrinktas Respublikos Prezidentas savo pareigas pradeda eiti rytojaus dieną pasibaigus Respublikos Prezidento kadencijai, po to kai Vilniuje, dalyvaujant Tautos atstovams – Seimo nariams, prisiekia Tautai būti ištikimas Lietuvos Respublikai ir Konstitucijai, sąžiningai eiti savo pareigas ir būti visiems lygiai teisingas.
¶2 Prisiekia ir perrinktas Respublikos Prezidentas.
>>> ¶3 Respublikos Prezidento priesaikos aktą pasirašo jis pats ir Konstitucinio Teismo pirmininkas, o jo nesant – vienas iš Konstitucinio Teismo teisėjų.

### 9e7aac3fafd6
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos Konstitucija

---

## Lietuvos Respublikos energijos išteklių rinkos įstatymas
Citing article, whole:
11 straipsnis. Energijos išteklių biržos operatoriaus licencijos išdavimas
1. Energijos išteklių biržos operatoriaus veiklą turi teisę vykdyti asmuo, turintis šiame įstatyme nustatyta tvarka ir sąlygomis Tarybos išduotą energijos išteklių biržos operatoriaus licenciją.
2. Asmuo, ketinantis vykdyti energijos išteklių biržos operatoriaus veiklą, pateikia Tarybai jos nustatytos formos prašymą ir dokumentus, įrodančius asmens atitiktį šiame straipsnyje nustatytiems reikalavimams. Licencija išduodama šiame įstatyme, Energetikos įstatyme ir Energijos išteklių biržos operatoriaus licencijavimo taisyklėse nustatyta tvarka.
3. Energijos išteklių biržos operatoriaus licencija išduodama asmeniui, turinčiam pakankamus technologinius, finansinius ir vadybinius pajėgumus, leidžiančius tinkamai vykdyti licencijuojamos veiklos sąlygas. Asmens, norinčio gauti energijos išteklių biržos operatoriaus licenciją, technologinių, finansinių ir vadybinių pajėgumų įvertinimo tvarką nustato ir šiuos pajėgumus vertina Taryba, atsižvelgdama į šiuos kriterijus:
1) asmuo privalo nuosavybės teise ar kitais teisėtais pagrindais valdyti technines priemones ir programinę įrangą, kurių reikia energijos išteklių biržai organizuoti ir kitai licencijuojamai veiklai vykdyti; reikalavimus energijos išteklių biržos operatoriaus valdomoms techninėms priemonėms ir programinei įrangai nustato Taryba;
2) asmuo privalo nuosavybės teise ar kitais teisėtais pagrindais valdyti ryšio priemones, kurių reikia pranešimams iš energijos išteklių biržos dalyvių gauti ir jiems siųsti; reikalavimus energijos išteklių biržos operatoriaus valdomoms ryšio priemonėms nustato Taryba;
3) asmens finansinį pajėgumą, įvertinamą pagal jo dvejų paskutinių ataskaitinių metų finansinių ataskaitų (balanso, pelno (nuostolių), pinigų srautų, nuosavo kapitalo pokyčių ataskaitos, aiškinamojo rašto ir audito išvados, jeigu auditas buvo atliktas) duomenis, kai asmuo vykdė ūkinę komercinę veiklą, arba planuojamos veiklos prognozuojamus finansinius duomenis, kai asmuo nevykdė ūkinės komercinės veiklos, kurie vertinami pagal Tarybos nustatytus finansinio pajėgumo rodiklius;
4) asmuo privalo turėti darbuotojų licencijuojamai veiklai vykdyti ir ataskaitoms rengti, atskirai licencijuojamos veiklos apskaitai tvarkyti, energijos išteklių biržos dalyviams informuoti ir konsultuoti, skundams dėl licencijuojamos veiklos sąlygų nagrinėti.
4. Energijos išteklių biržos operatoriaus licencija išduodama valstybės tiesiogiai ar netiesiogiai, per kitus asmenis, kontroliuojamam asmeniui, atitinkančiam šio įstatymo 12 straipsnyje nustatytus reikalavimus. Kontrolė suprantama taip, kaip nurodyta Konkurencijos įstatyme.
>>> 5. Energijos išteklių biržos operatoriaus licencija išduodama 7 metų laikotarpiui. Energijos išteklių biržos operatorius ne vėliau kaip likus 6 mėnesiams iki licencijos galiojimo laikotarpio pabaigos teikia Tarybai prašymą pratęsti licencijos galiojimą arba pranešimą apie veiklos nutraukimą šio įstatymo [[14 straipsnyje]] nustatyta tvarka. Kartu su prašymu pratęsti licencijos galiojimą energijos išteklių biržos operatorius pateikia Tarybai dokumentus, įrodančius jo atitiktį šiame straipsnyje nustatytiems reikalavimams. Licencijos galiojimo pratęsimui mutatis mutandis taikomi licencijos išdavimo reikalavimai, nustatyti šiame įstatyme, Energetikos įstatyme ir Energijos išteklių biržos operatoriaus licencijavimo taisyklėse. Licencija kiekvieną kartą gali būti pratęsta ne ilgesniam kaip 7 metų laikotarpiui. Licencijos galiojimo pratęsimų skaičius neribojamas.
6. Energijos išteklių biržos operatoriaus licencijoje nurodoma veiklos teritorija – Lietuvos Respublika. Energijos išteklių biržos operatoriaus licencijos galiojimo laikotarpiu energijos išteklių biržos operatoriui suteikiamos išimtinės teisės ir pareigos vykdyti licencijoje nurodytą veiklą.
7. Šio straipsnio 6 dalyje nustatytas reikalavimas neriboja asmenų teisės kurti kitas prekybos įvairiais energijos ištekliais sistemas, organizuoti aukcionus ar prekiauti energijos ištekliais kitais teisės aktuose numatytais būdais.
8. Energijos išteklių biržos operatoriaus licencijos galiojimą pratęsia, sustabdo, panaikina licencijos galiojimo sustabdymą, panaikina licencijos galiojimą, taip pat keičia ir tikslina licenciją Taryba šiame įstatyme, Energetikos įstatyme ir Energijos išteklių biržos operatoriaus licencijavimo taisyklėse nustatyta tvarka.
9. Energijos išteklių biržos operatorius ir (ar) jo dalyviai privalo užtikrinti šiame straipsnyje nustatytų reikalavimų tinkamą įgyvendinimą tiek energijos išteklių biržos operatoriaus licencijos išdavimo metu, tiek per visą energijos išteklių biržos operatoriaus veiklos laikotarpį.

### c76deedf9e1b
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 11 str. 5 d. siunčia į 14 str., o 14 str. 1 d. ( energijos išteklių rinkos įstatymas) siunčia atgal į 11 str.
Reference: „14 straipsnyje“ at 11 str. 5 d.
The other provision (14 str. 1 d.): Kai Energetikos įstatyme ir Energijos išteklių biržos operatoriaus licencijavimo taisyklėse nustatyta tvarka ir sąlygomis sustabdomas ar panaikinamas energijos išteklių biržos operatoriaus licencijos galiojimas, Tarybos sprendimu, atsižvelgiant į energijos išteklių biržos operatoriaus licencijuojamos veiklos pažeidimo mastą ir pobūdį, energijos išteklių biržos operatorius ar kita energetikos įmonė, atitinkanti šio įstatymo 11 straipsnyje nustatytus reikalavimus, gali būti skiriami laikinai atlik
Adopted / register number of the citing law: Lietuvos Respublikos energijos išteklių rinkos įstatymas

---

## Lietuvos Respublikos sveikatos draudimo įstatymas
Citing article, whole:
26^2 straipsnis. Valstybinės ligonių kasos sutartys su ūkio subjektais dėl medicinos pagalbos priemonių apmokėjimo
1. Sutartis dėl medicinos priemonių, įrašytų į šio Įstatymo 10 straipsnio 1 dalyje nurodytą Kompensuojamųjų medicinos pagalbos priemonių sąrašą ir pagal sveikatos apsaugos ministro patvirtintuose medicinos priemonių saugos techniniuose reglamentuose nurodytas taisykles klasifikuojamų kaip gaminamos I klasės medicinos priemonės arba in vitro diagnostikos medicinos priemonės, skirtos savikontrolei, (toliau – I klasės medicinos priemonės ir in vitro diagnostikos priemonės, skirtos savikontrolei) apmokėjimo sudaro Valstybinė ligonių kasa su to pageidaujančiais ūkio subjektais, atitinkančiais šio straipsnio 2 dalyje nurodytas sąlygas. Ši nuostata netaikoma vaistinėms, su kuriomis sutartys sudaromos šio Įstatymo 26 straipsnyje nustatyta tvarka.
2. Valstybinė ligonių kasa sudaro šio straipsnio 1 dalyje nurodytas sutartis su ūkio subjektais, jeigu šie užtikrina I klasės medicinos priemonių ir in vitro diagnostikos priemonių, skirtų savikontrolei, tiekimą į Lietuvos Respublikos rinką ir visas šias priemones išduoda (parduoda) sveikatos apsaugos ministro nustatyta tvarka.
3. Šio straipsnio 1 dalyje nurodytos sutartys sudaromos vadovaujantis šiuo Įstatymu, sveikatos apsaugos ministro nustatyta tvarka ir laikantis skaidrumo, nediskriminavimo bei vienodo vertinimo principų.
>>> 4. Šio straipsnio 1 dalyje nurodytų sutarčių sudarymo tvarkos aprašą tvirtina sveikatos apsaugos ministras, įvertinęs Valstybinės ligonių kasos ir Privalomojo sveikatos draudimo tarybos nuomones. Sveikatos apsaugos ministras tvirtina standartines šio straipsnio 1 dalyje nurodytų sutarčių sąlygas (išskyrus sutarčių priedus, kuriuose nustatomas išduodamų I klasės medicinos priemonių ir (arba) in vitro diagnostikos priemonių, skirtų savikontrolei, ir veiklos adresų sąrašas). Ne vėliau kaip kitą darbo dieną po patvirtinimo dienos šios sąlygos paskelbiamos Sveikatos apsaugos ministerijos interneto svetainėje. Standartinėse šio straipsnio 1 dalyje nurodytų sutarčių sąlygose nurodomos esminės sutarties sąlygos: sutarties šalių teisės ir pareigos, kainodaros taisyklės, atsiskaitymų tvarka, sutarties šalių atsakomybė, ginčų sprendimo tvarka, sutarties nutraukimo tvarka, sutarties galiojimas, papildymas ar sustabdymas.

### a3f28e87d088
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Privalomojo sveikatos draudimo taryba“, kuri paskutinį teisės aktą registre priėmė 2002-04-23
Register: „Privalomojo sveikatos draudimo taryba“ adopted 36 acts, the first 1999-02-11, the last 2002-04-23.
Adopted / register number of the citing law: Lietuvos Respublikos sveikatos draudimo įstatymas

---

## Lietuvos Respublikos paramos būstui įsigyti ar išsinuomoti įstatymas
Citing article, whole:
25 straipsnis. Savivaldybės būsto ir pagalbinio ūkio paskirties pastatų pardavimo atvejai
1. Savivaldybei nuosavybės teise priklausantis būstas savivaldybės tarybos sprendimu parduodamas kaina, kuri nustatoma pagal rinkos vertę, apskaičiuotą Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymo nustatyta tvarka, ir kuri mažinama remiantis pardavimo metu Lietuvos statistikos departamento apskaičiuotu gyvenamųjų pastatų statybos sąnaudų elementų kainų pokyčiu, palyginti su 1998 m. liepos 1 d. gyvenamųjų pastatų statybos sąnaudų elementų kainomis. Šioje dalyje nustatyta tvarka apskaičiuota kaina papildomai mažinama 50 procentų. Savivaldybei nuosavybės teise priklausantis būstas parduodamas šiais atvejais:“
>>> 1) kai būstą perka nuomininkai, kuriems Butų privatizavimo įstatyme nustatyta tvarka Lietuvos Respublikos Seimo sudaryta Butų privatizavimo komisija iki 1998 m. liepos 1 d. buvo išdavusi leidimus privatizuoti nuomojamus būstus pagal Butų privatizavimo įstatymą;
2) kai būstą perka nuomininkai, kuriems teismo sprendimu pripažinta teisė privatizuoti jų nuomojamus būstus pagal Butų privatizavimo įstatymą;
3) kai būstą perka nuomininkai, kurie yra iškeldinti arba dėl kurių yra priimtas sprendimas iškeldinti juos iš avarinių būstų ir patalpų, įrašytų į griaunamų namų sąrašą pagal miesto (miestelio) plėtros planą arba į visuomenės poreikiams paimamų pastatų, kurių dėl to nebuvo galima privatizuoti pagal Butų privatizavimo įstatymą, sąrašą;
4) kai patalpų savininkai perka pagal Butų privatizavimo įstatymą privatizuotų būstų papildomą naudingąjį plotą, atsiradusį atlikus privatizuoto buto inventorizaciją, taip pat plotą, atsiradusį savivaldybės tarybos sutikimu išplėtus privatizuoto buto naudingąjį plotą arba sumažinus gyvenamojo namo bendrojo naudojimo patalpų plotą (bendrabučių privatizavimo ir pertvarkymo į butus atvejais);
5) kai Vyriausybės ar jos įgaliotos institucijos nustatyta tvarka parduodami nuomos pagrindais suteikti būstai grįžusiems į Lietuvos Respubliką reabilituotiems politiniams kaliniams, tremtiniams ar jų našlėms (našliams) ir jų vaikams;
6) kai būstą perka nuomininkai, gyvenantys būstuose, kurie negrąžinti religinėms bendruomenėms ar bendrijoms, taip pat nuomininkai, kuriems suteikti kiti būstai, iškeldinus juos iš religinėms bendruomenėms ar bendrijoms grąžintų būstų;
7) atvejais, kurie yra nustatyti Lietuvos Respublikos piliečių nuosavybės teisių į išlikusį nekilnojamąjį turtą atkūrimo įstatyme ir (arba) kituose teisės aktuose, susijusiuose su jo įgyvendinimu.
2. Už rinkos vertę, apskaičiuotą pagal Turto ir verslo vertinimo pagrindų įstatymą, Civiliniame kodekse nustatyta tvarka įvertinus parduodamo objekto vertę pakeitusias nuomininko investicijas, savivaldybės tarybos sprendimu gali būti parduodami šie savivaldybei nuosavybės teise priklausantys būstai ir pagalbinio ūkio paskirties pastatai bei jų dalys:
1) kambariai ir butai, kuriuos sudaro tik viena patalpa su bendro naudojimo patalpų dalimi (ir jų priklausiniai), esantys iš dalies parduodamame bute ar gyvenamajame name, teikiant pirmenybę šio buto ar gyvenamojo namo bendraturčiams, taip pat patuštinti bendrabučių kambariai, kurie savivaldybės administracijos sprendimu gali būti priskirti greta esančių parduotų būstų savininkams, kad būtų sudarytos sąlygos bendrabučio kambarius pertvarkyti į butus;
2) būstų savininkų teisėtai naudojami pagalbinio ūkio paskirties pastatai, jų dalys (išskyrus laikinus pastatus), kitos pagalbinio ūkio paskirties patalpos, inžineriniai statiniai, teikiant pirmenybę šių būstų savininkams (bendraturčiams);
3) gyvenamųjų namų valdose esantys pagalbinio ūkio paskirties pastatai, jų dalys, teisėtai naudojami inžineriniai statiniai, šių namų savininkams teikiant pirmenybę pagal šio straipsnio 3 dalį;
4) būstų ir pagalbinio ūkio paskirties pastatų bendrosios dalinės nuosavybės dalis, tenkanti savivaldybės būstams ir pagalbinio ūkio paskirties pastatams, ar jos dalis pagal Civilinio kodekso 4.82 straipsnio 2 dalyje nustatytas sąlygas – bendraturčiams arba tretiesiems asmenims, kai ši bendrosios nuosavybės dalis ar jos dalis savivaldybės butų ir kitų patalpų valdytojo ar savininko pagal Valstybės ir savivaldybių turto valdymo, naudojimo ir disponavimo juo įstatymą priimtu sprendimu yra pripažinta nereikalinga arba netinkama (negalima) naudoti reikmėms, susijusioms su valstybės ar savivaldybės butų ar kitų patalpų naudojimu. Parduodant bendrosios nuosavybės dalį, taikomos Civilinio kodekso 4.79 straipsnio nuostatos;
5) savivaldybės būstai, kurie nuomojami ne socialinio būsto nuomos sąlygomis ir kuriuose nuomininkai yra išgyvenę ne trumpiau kaip 5 metus nuo būsto nuomos sutarties sudarymo dienos, neatsižvelgiant į taikytas būsto nuomos sąlygas.
3. Jeigu ketinama pirkti pagalbinio ūkio paskirties pastatus, jų dalis, inžinerinius statinius, kurių pardavimas numatytas šio straipsnio 2 dalies 3 punkte, tų pastatų valdytojas privalo raštu tai pranešti gyvenamojo namo savininkams ir pasiūlyti juos įsigyti pagal šį įstatymą. Jeigu gyvenamojo namo savininkai per vieną mėnesį nuo pasiūlymo įsigyti pagalbinio ūkio paskirties pastatus, jų dalis, inžinerinius statinius pateikimo dienos raštu nepareiškia pageidavimo juos įsigyti pagal šį įstatymą, jie gali būti parduodami pagal Valstybės ir savivaldybių turto valdymo, naudojimo ir disponavimo juo įstatymą.
4. Asmenys ir šeimos, įsigiję savivaldybės būstą ir pagalbinio ūkio paskirties pastatus šiame straipsnyje numatytais atvejais, parama būstui įsigyti ar išsinuomoti gali pasinaudoti tik praėjus 5 metams nuo savivaldybės būsto ir pagalbinio ūkio paskirties pastatų nuosavybės teisės perėjimo dienos, išskyrus asmenis ir šeimas, netekusius nusipirkto savivaldybės būsto ir pagalbinio ūkio paskirties pastatų dėl gaisrų, potvynių, stiprių vėjų ar kitų nuo žmogaus valios nepriklausančių aplinkybių.
5. Savivaldybės taryba tvirtina parduodamų savivaldybės būstų ir pagalbinio ūkio paskirties pastatų sąrašą, kurį skelbia savivaldybės interneto svetainėje.

### x0802009b09d
Tool says: a time limit has passed.
Details: terminas 1998-07-01 ankstesnis už priėmimo datą 2014-10-09 | limit: 1998-07-01, adopted: 2014-10-09
Adopted / register number of the citing law: Lietuvos Respublikos paramos būstui įsigyti ar išsinuomoti įstatymas

---

## Lietuvos Respublikos teismų reorganizavimo įstatymas
Citing article, whole:
2 straipsnis. Reorganizavimo būdas
1. Druskininkų miesto apylinkės teismas, Lazdijų rajono apylinkės teismas, Prienų rajono apylinkės teismas, Varėnos rajono apylinkės teismas reorganizuojami prijungimo būdu, šiuos teismus prijungiant prie Alytaus rajono apylinkės teismo.
2. Jonavos rajono apylinkės teismas, Kaišiadorių rajono apylinkės teismas, Kėdainių rajono apylinkės teismas reorganizuojami prijungimo būdu, šiuos teismus prijungiant prie Kauno apylinkės teismo.
3. Klaipėdos rajono apylinkės teismas reorganizuojamas prijungimo būdu, šį teismą prijungiant prie Klaipėdos miesto apylinkės teismo.
4. Jurbarko rajono apylinkės teismas, Šakių rajono apylinkės teismas, Vilkaviškio rajono apylinkės teismas reorganizuojami prijungimo būdu, šiuos teismus prijungiant prie Marijampolės rajono apylinkės teismo.
5. Biržų rajono apylinkės teismas, Kupiškio rajono apylinkės teismas, Pasvalio rajono apylinkės teismas, Rokiškio rajono apylinkės teismas reorganizuojami prijungimo būdu, šiuos teismus prijungiant prie Panevėžio miesto apylinkės teismo.
6. Kretingos rajono apylinkės teismas, Palangos miesto apylinkės teismas, Skuodo rajono apylinkės teismas reorganizuojami prijungimo būdu, šiuos teismus prijungiant prie Plungės rajono apylinkės teismo.
7. Joniškio rajono apylinkės teismas, Kelmės rajono apylinkės teismas, Pakruojo rajono apylinkės teismas, Radviliškio rajono apylinkės teismas, Raseinių rajono apylinkės teismas reorganizuojami prijungimo būdu, šiuos teismus prijungiant prie Šiaulių apylinkės teismo.
8. Šilalės rajono apylinkės teismas, Šilutės rajono apylinkės teismas reorganizuojami prijungimo būdu, šiuos teismus prijungiant prie Tauragės rajono apylinkės teismo.
9. Akmenės rajono apylinkės teismas, Mažeikių rajono apylinkės teismas reorganizuojami prijungimo būdu, šiuos teismus prijungiant prie Telšių rajono apylinkės teismo.
10. Anykščių rajono apylinkės teismas, Ignalinos rajono apylinkės teismas, Molėtų rajono apylinkės teismas, Visagino miesto apylinkės teismas, Zarasų rajono apylinkės teismas reorganizuojami prijungimo būdu, šiuos teismus prijungiant prie Utenos rajono apylinkės teismo.
11. Šalčininkų rajono apylinkės teismas, Širvintų rajono apylinkės teismas, Švenčionių rajono apylinkės teismas, Trakų rajono apylinkės teismas, Ukmergės rajono apylinkės teismas reorganizuojami prijungimo būdu, šiuos teismus prijungiant prie Vilniaus rajono apylinkės teismo.
>>> 12. Klaipėdos apygardos administracinis teismas, Panevėžio apygardos administracinis teismas, Šiaulių apygardos administracinis teismas reorganizuojami prijungimo būdu, šiuos teismus prijungiant prie Kauno apygardos administracinio teismo.

### a89cdd62e3f9
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Panevėžio apygardos administracinis teismas“, kuri paskutinį teisės aktą registre priėmė 2015-10-12
Register: „Panevėžio apygardos administracinis teismas“ adopted 19 acts, the first 2003-01-27, the last 2015-10-12.
Adopted / register number of the citing law: Lietuvos Respublikos teismų reorganizavimo įstatymas

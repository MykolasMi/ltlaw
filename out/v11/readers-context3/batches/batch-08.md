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
11) šios dalies 1–8 punktuose nurodytais terminais raštu ir (ar) elektroninių ryšių priemonėmis informuoja šio straipsnio 1 dalyje nurodytus vartotojus, kad skirstomųjų t […]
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
>>> 4) šio straipsnio [[3 dalies 4 punkte]] nurodytus duomenis skirstomųjų tinklų operatorius perduoda nepriklausomiems tiekėjams ne anksčiau kaip 2028 m. balandžio 1 d., kai apie sutarties su visuomeniniu tiekėju nutraukimą vartotojas buvo informuotas šio straipsnio 2 dalies 7 punkte nustatyta tvarka;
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

Cited place: in the same article, shown above.

OLDER EDITION (2025-01-17) of the cited article:
43 straipsnis. Visuomeninis elektros energijos tiekimas
1. Visuomeninis tiekėjas privalo sudaryti sutartis ir šioje dalyje nurodytais terminais tiekti elektros energiją visuomenine elektros energijos kaina visiems jam išduotoj […]
1) 2021 m. sausio 1 d. – visiems buitiniams vartotojams, kurių faktinis elektros energijos suvartojimas objekte laikotarpiu nuo 2019 m. birželio 1 d. iki 2020 m. gegužės  […]
2) 2022 m. liepos 1 d. – visiems buitiniams vartotojams, kurių faktinis elektros energijos suvartojimas objekte laikotarpiu nuo 2020 m. birželio 1 d. iki 2021 m. gegužės  […]
3) 2026 m. sausio 1 d. – visiems likusiems vartotojams, kuriems elektros energija tiekiama visuomenine elektros energijos kaina, įskaitant vartotojus, nurodytus šio įstat […]
2. Visuomeninis tiekėjas:
1) ne vėliau kaip iki 2021 m. rugpjūčio 1 d. raštu ir (ar) elektroninių ryšių priemonėmis informuoja šio straipsnio 1 dalies 2 ir 3 punktuose nurodytus vartotojus apie su […]
2) elektroninių ryšių priemonėmis pateikdamas vartotojų objektų numerius ne vėliau kaip iki 2021 m. rugpjūčio 1 d. informuoja skirstomųjų tinklų operatorių apie šio strai […]
3) ne vėliau kaip iki 2022 m. gegužės 1 d. raštu ir (ar) elektroninių ryšių priemonėmis šio straipsnio 1 dalies 3 punkte nurodytiems vartotojams pateikia šios dalies 1 pu […]
4) ne vėliau kaip iki 2025 m. kovo 1 d. raštu ir (ar) elektroninių ryšių priemonėmis informuoja šio straipsnio 1 dalies 3 punkte nurodytus vartotojus apie sutarties su vi […]
5) elektroninių ryšių priemonėmis pateikdamas vartotojų objektų numerius ne vėliau kaip iki 2025 m. kovo 1 d. informuoja skirstomųjų tinklų operatorių apie šio straipsnio […]
3. Skirstomųjų tinklų operatorius:
1) iš visuomeninio tiekėjo gavęs informaciją apie numatomą elektros energijos tiekimo visuomenine elektros energijos kaina nutraukimą konkretiems šio straipsnio 1 dalies 2 ir 3 punktuose nurodytiems vartotojams, duomenų teikimo sutartyje nustatyta tvarka perduoda visiems to pageidaujantiems nepriklausomiems tiekėjams šių vartotojų duomenis: objekto numerį, objekto adresą, kontaktinę informaciją: telefono ryšio numerį ir elektroninio pašto adresą, jeigu tokius duomenis skirstomųjų tinklų operatorius turi, vartotojo pasirinktą tarifą ar tarifo planą, įskaitant laiko zonų skaičių, per kalendorinį mėnesį objekte suvartotos elektros energijos kiekį per 12 kalendorinių mėnesių nuo 2020 m. birželio 1 d. iki 2021 m. gegužės 31 d. (kai nepriklausomiems tiekėjams perduodami šio straipsnio 1 dalies 2 ir 3 punktuose nurodytų vartotojų duomenys) ir nuo 2021 m. sausio 1 d. iki 2021 m. gruodžio 31 d. (kai nepriklausomiems tiekėjams perduodami šio straipsnio 1 dalies 3 punkte nurodytų vartotojų duomenys) laikotarpį;
2) nepriklausomiems tiekėjams perduoda vartotojų, kurių elektros įrenginiai pirmą kartą prie skirstomųjų tinklų prijungiami po 2022 m. gegužės 1 d., duomenis, nurodytus šios dalies 1 punkte;
3) iš visuomeninio tiekėjo ne vėliau kaip iki 2025 m. kovo 1 d. gavęs informaciją apie numatomą elektros energijos tiekimo visuomenine elektros energijos kaina nutraukimą konkretiems šio straipsnio 1 dalies 3 punkte nurodytiems vartotojams, duomenų teikimo sutartyje nustatyta tvarka perduoda visiems to pageidaujantiems nepriklausomiems tiekėjams šių vartotojų duomenis: objekto numerį, objekto adresą, kontaktinę informaciją: telefono ryšio numerį ir elektroninio pašto adresą, jeigu tokius duomenis skirstomųjų tinklų operatorius turi, vartotojo pasirinktą tarifą ar tarifo planą, įskaitant laiko zonų skaičių, per kalendorinį mėnesį objekte suvartotos elektros energijos kiekį per 12 kalendorinių mėnesių nuo 2024 m. sausio 1 d. iki 2024 m. gruodžio 31 d. laikotarpį;
4) nepriklausomiems tiekėjams perduoda vartotojų, kurių elektros įrenginiai pirmą kartą prie skirstomųjų tinklų prijungiami po 2025 m. kovo 1 d., duomenis, nurodytus šios dalies 3 punkte.
4. Skirstomųjų tinklų operatorius neteikia vartotojų duomenų nepriklausomam tiekėjui, jeigu vartotojas nesutinka, kad jo duomenys būtų perduoti, ir apie tai jis ne vėliau […]
5. Skirstomųjų tinklų operatorius neteikia vartotojų duomenų nepriklausomam tiekėjui, jeigu vartotojas nesutinka, kad jo duomenys būtų perduoti, ir apie tai jis ne vėliau […]
6. Šio straipsnio 3 dalies 1 punkte nurodytus duomenis skirstomųjų tinklų operatorius perduoda nepriklausomiems tiekėjams ne anksčiau kaip 2021 m. rugsėjo 1 d., kai apie  […]
7. Šio straipsnio 3 dalies 3 punkte nurodytus duomenis skirstomųjų tinklų operatorius perduoda nepriklausomiems tiekėjams ne anksčiau kaip 2025 m. balandžio 1 d., kai api […]
8. Kai vartotojo duomenys šio straipsnio 6 ir 7 dalyse nustatyta tvarka yra perduoti nepriklausomam tiekėjui, apie savo nesutikimą tvarkyti vartotojo duomenis vartotojas  […]
9. Nepriklausomi tiekėjai šiame straipsnyje nustatyta tvarka gautus vartotojų duomenis turi teisę tvarkyti (įskaitant teisę ir pareigą juos saugoti) tiek, kiek to reikia  […]
10. Nepriklausomi tiekėjai, pasibaigus šio straipsnio 9 dalyje nurodytam terminui, vartotojų, kurie per šio straipsnio 1 dalies 1, 2 ir 3 punktuose nurodytą terminą nepas […]
11. Nepriklausomi tiekėjai turi naudotis tik aktualiais skirstomųjų tinklų operatoriaus nepriklausomiems tiekėjams perduotais vartotojų duomenimis.
12. Kol šio straipsnio 6 ir 7 dalyse nustatyta tvarka ir terminais skirstomųjų tinklų operatorius vartotojų duomenų neperdavė nepriklausomiems tiekėjams, visuomeniniam ti […]
13. Jeigu vienas asmuo vykdo visuomeninio tiekimo veiklą ir nepriklausomo tiekimo veiklą, šis asmuo negali naudotis jo valdomais visuomeninio tiekimo veiklos vartotojų du […]
14. Buitiniams vartotojams, nepasirinkusiems nepriklausomo elektros energijos tiekėjo ar kai jų pasirinktas nepriklausomas tiekėjas nevykdo prisiimtų įsipareigojimų tiekt […]
15. Tinklų operatorius ne vėliau kaip prijungimo prie elektros tinklų dieną informuoja buitinį vartotoją, nepasirinkusį nepriklausomo tiekėjo, apie visuomeninį tiekėją, u […]
16. Visuomeninis tiekėjas neprivalo vykdyti šiame straipsnyje nurodytų reikalavimų, jeigu tai padaryti trukdo nuo visuomeninio tiekėjo nepriklausančios aplinkybės, tarp j […]

### 9ee5cfdeca89
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „3 dalies 4 punkte“ veda į  elektros energetikos įstatymas 43 str. 3 d. 4 p., bet tekstas, kuris ten buvo 2025-01-17 redakcijoje, dabar yra 43 str. 3 d. 6 p.
Reference: „3 dalies 4 punkte“ at 43 str. 5 d. 4 p.
Adopted / register number of the citing law: Lietuvos Respublikos elektros energetikos įstatymas

---

## Lietuvos Respublikos įstatymas dėl dalinės amnestijos akto
Citing article, whole:
4 straipsnis. Nuteistieji, kuriems netaikoma amnestija
1. Amnestija pagal šio įstatymo 1 ir 2 straipsnius netaikoma:
1) asmenims, kuriems paskirtas laisvės atėmimas iki gyvos galvos arba mirties bausmė pakeista laisvės atėmimu iki gyvos galvos;
2) asmenims, nuteistiems už genocidą pagal įstatymą „Dėl atsakomybės už Lietuvos gyventojų genocidą“;
3) nusikaltimų, padarytų grupės asmenų, grupės iš anksto susitarusių asmenų bei organizuotos grupės, organizatoriams;
4) asmenims, pripažintiems itin pavojingais recidyvistais;
5) asmenims, kuriems pagal Baudžiamojo kodekso 47^1 straipsnį bausmės vykdymas yra atidėtas;
>>> 6) asmenims, nuteistiems už itin pavojingus valstybinius nusikaltimus (Baudžiamojo kodekso [[62-71 straipsniai]]), banditizmą (Baudžiamojo kodekso [[75 straipsnis]]), masines riaušes (Baudžiamojo kodekso [[78 straipsnis]]), nelegalų asmenų gabenimą į Lietuvos Respublikos teritoriją, joje arba iš jos ar jų slėpimą sunkinančiomis aplinkybėmis (Baudžiamojo kodekso 82^1 straipsnio 2 dalis), tyčinį nužudymą sunkinančiomis aplinkybėmis (Baudžiamojo kodekso 105 straipsnis), išžaginimą itin sunkinančiomis aplinkybėmis (Baudžiamojo kodekso 118 straipsnio 4 dalis), įkaitų paėmimą (Baudžiamojo kodekso 131^1 straipsnis), itin piktybinį chuliganizmą (Baudžiamojo kodekso 225 straipsnio 3 dalis), nusikalstamą susivienijimą (Baudžiamojo kodekso 227^1 straipsnis), asmens terorizavimą (Baudžiamojo kodekso 227^2 straipsnis), teroro aktą (Baudžiamojo kodekso 227^3 straipsnis), plėšimą (Baudžiamojo kodekso [[272 straipsnis]]), turto prievartavimą (Baudžiamojo kodekso [[273 straipsnis]]), turto pasisavinimą arba iššvaistymą stambiu mastu (Baudžiamojo kodekso [[275 straipsnio 3 dalis]]), kontrabandą stambiu mastu (Baudžiamojo kodekso [[312 straipsnio 3 dalis]]), karo nusikaltimus (Baudžiamojo kodekso [[333-344 straipsniai]]).
2. Amnestija pagal šio įstatymo 3 straipsnį netaikoma asmenims, išvardytiems šio straipsnio 1 dalies 1-5 punktuose, taip pat asmenims, nuteistiems už sunkių nusikaltimų padarymą (nusikaltimų, kurie jų padarymo metu buvo įtraukti į Baudžiamojo kodekso 8^1 straipsnį).

### 36953fa6227d
Tool says: the reference is older than the law that has this title today.
Details: „272 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „272 straipsnis“ at 4 str. 1 d. 6 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl dalinės amnestijos akto

### 439ecfcdf604
Tool says: the reference is older than the law that has this title today.
Details: „273 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „273 straipsnis“ at 4 str. 1 d. 6 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl dalinės amnestijos akto

### 9691f51d7b3f
Tool says: the reference is older than the law that has this title today.
Details: „275 straipsnio 3 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „275 straipsnio 3 dalis“ at 4 str. 1 d. 6 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl dalinės amnestijos akto

### e694041bf172
Tool says: the reference is older than the law that has this title today.
Details: „312 straipsnio 3 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „312 straipsnio 3 dalis“ at 4 str. 1 d. 6 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl dalinės amnestijos akto

### 92f75e611663
Tool says: the reference is older than the law that has this title today.
Details: „333-344 straipsniai“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „333-344 straipsniai“ at 4 str. 1 d. 6 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl dalinės amnestijos akto

### ec90836ab8a5
Tool says: the reference is older than the law that has this title today.
Details: „62-71 straipsniai“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „62-71 straipsniai“ at 4 str. 1 d. 6 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl dalinės amnestijos akto

### 7a35e8fee50b
Tool says: the reference is older than the law that has this title today.
Details: „75 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „75 straipsnis“ at 4 str. 1 d. 6 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl dalinės amnestijos akto

### 1cb51cfdf877
Tool says: the reference is older than the law that has this title today.
Details: „78 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „78 straipsnis“ at 4 str. 1 d. 6 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl dalinės amnestijos akto

---

## Lietuvos Respublikos juridinių asmenų nemokumo įstatymas
Citing article, whole:
162 straipsnis. Bankroto ir restruktūrizavimo administratorių atestavimo komisija
>>> 1. Fiziniai asmenys, siekiantys Įmonių restruktūrizavimo įstatymo nustatyta tvarka įgyti teisę teikti įmonių restruktūrizavimo administravimo paslaugas arba Įmonių bankroto įstatymo nustatyta tvarka įgyti teisę teikti įmonių bankroto administravimo paslaugas ar teisę dirbti administratoriaus padėjėju, prašymą leisti laikyti kvalifikacinį egzaminą ar profesinio tinkamumo testą pateikia vėliausiai iki 2019 m. spalio 1 d.
2. Bankroto ir restruktūrizavimo administratorių atestavimo komisija atlieka šio straipsnio 1 dalyje nurodytų fizinių asmenų atestavimą iki 2019 m. gruodžio 31 d.

### 0fde57086387
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2020-01-01: Lietuvos Respublikos įmonių restruktūrizavimo įstatymas
Register: the cited law is not in force since 2020-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įmonių restruktūrizavimo įstatymas; būsena – negalioja; priimtas 2001-03-20; įsigaliojo 2001-07-01; nebegalioja nuo 2020-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.C69847B389DF). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos juridinių asmenų nemokumo įstatymas

---

## Lietuvos Respublikos juridinių asmenų nemokumo įstatymas
Citing article, whole:
158 straipsnis. Pereinamosios nuostatos dėl teisės administruoti nemokumo procesus įgijimo juridiniams asmenims
>>> 1. Juridiniai asmenys, turintys teisę teikti įmonių bankroto administravimo paslaugas pagal Įmonių bankroto įstatymą ir įmonių restruktūrizavimo paslaugas pagal Įmonių restruktūrizavimo įstatymą, nuo 2020 m. sausio 1 d. laikomi asmenimis, turinčiais teisę administruoti nemokumo procesus.
>>> 2. Juridiniai asmenys, turintys teisę teikti tik įmonių bankroto administravimo paslaugas pagal Įmonių bankroto įstatymą arba tik įmonių restruktūrizavimo paslaugas pagal Įmonių restruktūrizavimo įstatymą ir siekdami įgyti teisę administruoti nemokumo procesus, per 2 metus nuo 2020 m. sausio 1 d. turi įvykdyti šiame įstatyme nustatytus reikalavimus juridiniams asmenims, siekiantiems įgyti teisę administruoti nemokumo procesus.
3. Šio straipsnio 2 dalyje nurodyti juridiniai asmenys, per 2 metus nuo 2020 m. sausio 1 d. neįvykdę šiame įstatyme nustatytų reikalavimų juridiniams asmenims, siekiantiems įgyti teisę administruoti nemokumo procesus, pašalinami iš Nemokumo administratorių rūmų asocijuotų narių.

### a1bcab0412f9
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2020-01-01: Lietuvos Respublikos įmonių restruktūrizavimo įstatymas
Register: the cited law is not in force since 2020-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įmonių restruktūrizavimo įstatymas; būsena – negalioja; priimtas 2001-03-20; įsigaliojo 2001-07-01; nebegalioja nuo 2020-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.C69847B389DF). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos juridinių asmenų nemokumo įstatymas

### 3befcaebaadb
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2020-01-01: Lietuvos Respublikos įmonių restruktūrizavimo įstatymas
Register: the cited law is not in force since 2020-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įmonių restruktūrizavimo įstatymas; būsena – negalioja; priimtas 2001-03-20; įsigaliojo 2001-07-01; nebegalioja nuo 2020-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.C69847B389DF). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos juridinių asmenų nemokumo įstatymas

---

## Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį
Citing article, whole:
8 straipsnis. Nusikaltimai, už kuriuos nuteistiems asmenims amnestija netaikoma
>>> ¶1 Amnestija netaikoma asmenims, nuteistiems už: genocidą pagal Įstatymą „Dėl atsakomybės už Lietuvos gyventojų genocidą“ (nuteistiems iki Baudžiamojo kodekso 71 straipsnio įsigaliojimo), itin pavojingus valstybinius nusikaltimus (Baudžiamojo kodekso 62–71 straipsniai); banditizmą (Baudžiamojo kodekso 75 straipsnis); masines riaušes (Baudžiamojo kodekso 78 straipsnis); neteisėto užsieniečių gabenimo per Lietuvos Respublikos valstybės sieną arba neteisėtai valstybės sieną perėjusių užsieniečių slėpimo ar gabenimo Lietuvos Respublikoje organizavimą (Baudžiamojo kodekso 82^1 straipsnio 3 dalis); susisiekimo kelių ir transporto priemonių sugadinimą (Baudžiamojo kodekso 85 straipsnio 2 ir 3 dalys); tyčinį nužudymą (Baudžiamojo kodekso 104 straipsnis); tyčinį nužudymą sunkinančiomis aplinkybėmis (Baudžiamojo kodekso 105 straipsnis); išžaginimą (Baudžiamojo kodekso 118 straipsnio 2 ir 4 dalys); įkaitų paėmimą (Baudžiamojo kodekso 131^1 straipsnio 2 dalis); prekybą žmonėmis (Baudžiamojo kodekso 131^3 straipsnis); kėsinimąsi į policininko ar policijos rėmėjo gyvybę (Baudžiamojo kodekso 203^1 straipsnis); nusikalstamą susivienijimą (Baudžiamojo kodekso 227^1 straipsnio 2 dalis); teroro aktą (Baudžiamojo kodekso 227^3 straipsnis); neteisėtą stipriai veikiančių ar nuodingųjų medžiagų gaminimą arba realizavimą (Baudžiamojo kodekso 232 straipsnio 2 dalis); neteisėtą psichotropinių ar narkotinių medžiagų gaminimą, įsigijimą, laikymą, gabenimą, siuntimą, pardavimą ar kitokį platinimą (Baudžiamojo kodekso 232^1 straipsnio 4 ir 5 dalys); psichotropinių ar narkotinių medžiagų grobimą (Baudžiamojo kodekso 232^2 straipsnio 2 ir 3 dalys); lenkimą vartoti psichotropines ar narkotines medžiagas (Baudžiamojo kodekso 232^5 straipsnio 2 ir 3 dalys); radioaktyviųjų medžiagų grobimą (Baudžiamojo kodekso 234^2 straipsnis); nusikalstamų grupių ginklavimą (Baudžiamojo kodekso 234^4 straipsnis); orlaivio nuvarymą (Baudžiamojo kodekso 249^2 straipsnis); plėšimą (Baudžiamojo kodekso 272 straipsnio 2 ir 3 dalys); turto prievartavimą (Baudžiamojo kodekso 273 straipsnio 3 dalis); kyšio priėmimą (Baudžiamojo kodekso 282 straipsnio 3 dalis); kontrabandą (Baudžiamojo kodekso 312 straipsnio 3 dalis); karo nusikaltimus (Baudžiamojo kodekso [[333–339 straipsniai]]).

### b3f59b9e99c5
Tool says: the reference is older than the law that has this title today.
Details: „333–339 straipsniai“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas 339
Reference: „333–339 straipsniai“ at 8 str. 1 d.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį

---

## Dėl amnestijos
Citing article, whole:
4 straipsnis.
¶1 Sumažinti neatliktąją bausmės dalį 1/3, bet ne daugiau kaip 2 metais, asmenims, nuteistiems laisvės atėmimu iki septynerių metų įskaitytinai, ir ne daugiau kaip 1,5 metų asmenims, nuteistiems laisvės atėmimu nuo septynerių metų iki penkiolikos metų įskaitytinai.
¶2 Asmenims, atliekantiems laisvės atėmimo bausmę:
>>> 1) už piktnaudžiavimą oficialiais įgaliojimais (Baudžiamojo kodekso [[74^2 straipsnis]]); susisiekimo kelių ir transporto priemonių sugadinimą (Baudžiamojo kodekso [[85 straipsnis]]); tyčinį nužudymą (Baudžiamojo kodekso 104 straipsnis); motinos tyčinį nužudymą savo naujagimio (Baudžiamojo kodekso 106 straipsnis); tyčinį sunkų kūno sužalojimą (Baudžiamojo kodekso 111 straipsnis); išžaginimą (Baudžiamojo kodekso 118 straipsnio 1 ir 2 dalys); chuliganizmą (Baudžiamojo kodekso 225 straipsnio 2 ir 3 dalys); neteisėtą narkotinių priemonių gaminimą, įsigijimą, gabenimą, siuntimą arba realizavimą (Baudžiamojo kodekso 232^1 straipsnio 2, 3 ir 4 dalys); narkotinių priemonių grobimą (Baudžiamojo kodekso 232^2 straipsnis); neteisėtą šaunamojo ginklo, šaudmenų ir sprogstamųjų medžiagų nešiojimą, laikymą, įsigijimą, gaminimą ir realizavimą (Baudžiamojo kodekso 234 straipsnio 2 dalis); transporto priemones vairuojančių asmenų pažeidimą eismo saugumo ar transporto priemonių eksploatavimo taisyklių (Baudžiamojo kodekso 246 straipsnio 4 ir 5 dalys); vagystę (Baudžiamojo kodekso 271 straipsnio 2, 3 ir 4 dalys); plėšimą (Baudžiamojo kodekso 272 straipsnio 1 ir 2 dalys); tarnybos įgaliojimų viršijimą (Baudžiamojo kodekso 287 straipsnis); poveikį liudytojui, nukentėjusiajam, ekspertui, specialistui, revizoriui ar vertėjui (Baudžiamojo kodekso 297 straipsnis); kišimąsi į kvotėjo, tardytojo, prokuroro, teisėjo ar teismo antstolio veiklą (Baudžiamojo kodekso 298 straipsnio 3 dalis); kontrabandą (Baudžiamojo kodekso 312 straipsnis); neteisėtas finansines operacijas (Baudžiamojo kodekso 326 straipsnis); netikrų pinigų ar vertybinių popierių pagaminimą, laikymą arba paleidimą apyvarton (Baudžiamojo kodekso [[327 straipsnis]]);
2) pažeidinėjantiems laisvės atėmimo režimą, –
¶3 šio straipsnio pirmojoje dalyje numatytas bausmės sumažinimas taikomas, jei taip nusprendžia amnestijos komisija.

### d32e5c311c4c
Tool says: the reference is older than the law that has this title today.
Details: „327 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „327 straipsnis“ at 4 str. 2 d. 1 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### 674beb9d1aec
Tool says: the reference is older than the law that has this title today.
Details: „74^2 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „74^2 straipsnis“ at 4 str. 2 d. 1 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### 39112334c5d6
Tool says: the reference is older than the law that has this title today.
Details: „85 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „85 straipsnis“ at 4 str. 2 d. 1 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

---

## Lietuvos Respublikos politinių organizacijų įstatymas
Citing article, long: the part in question whole, the rest shortened:
38 straipsnis. Įstatymo įsigaliojimas ir taikymas
1. 2026 m. balandžio 1 d. netenka galios šio įstatymo 8 straipsnio 9 dalis.
2. 2026 m. balandžio 1 d. netenka galios šio įstatymo 8 straipsnio 10 dalis.
3. 2026 m. balandžio 1 d. šis įstatymas papildomas 8^1 straipsniu:
„8^1 straipsnis. Politinių organizacijų narių registras
1. Politinių organizacijų narių registras – tai Politinių organizacijų narių registro informacinėje sistemoje tvarkomas duomenų apie politinių organizacijų narius rinkiny […]
2. Politinių organizacijų narių registro informacinės sistemos objektas – politinių organizacijų nariai. Šioje informacinėje sistemoje tvarkomi šie politinės organizacijo […]
3. Politinių organizacijų narių registro informacinės sistemos paskirtis – registruoti šio straipsnio 2 dalyje nurodytus objektus, rinkti, kaupti, apdoroti, sisteminti, s […]
4. Politinių organizacijų narių registro informacinės sistemos, jos duomenų ir šioje informacinėje sistemoje tvarkomų asmens duomenų valdytoja yra Teisingumo ministerija.
5. Politinių organizacijų narių registro informacinės sistemos tvarkytojas ir registro duomenų tvarkytojas paskiriami teisingumo ministro įsakymu, kuriuo tvirtinami Polit […]
6. Politinių organizacijų narių įregistravimo Politinių organizacijų narių registro informacinėje sistemoje ir išregistravimo iš jos tvarka nustatoma šios informacinės si […]
7. Asmuo tampa politinės organizacijos nariu nuo jo duomenų įregistravimo Politinių organizacijų narių registro informacinėje sistemoje dienos. Asmens narystė politinėje  […]
8. Politinei organizacijai įstatuose nustatyta tvarka priėmus sprendimą priimti asmenį į politinę organizaciją arba gavus politinės organizacijos nario prašymą nutraukti narystę politinėje organizacijoje, politinės organizacijos vadovas arba jo įgaliotas asmuo naujo politinės organizacijos nario arba narystę nutraukusio asmens duomenis Politinių organizacijų narių registro duomenų tvarkytojui pateikia ne vėliau kaip per 5 darbo dienas nuo sprendimo priimti narį į politinę organizaciją priėmimo dienos arba nuo politinės organizacijos nario prašymo nutraukti narystę gavimo dienos. Įsteigta politinė organizacija savo narių sąrašą Politinių organizacijų narių registro duomenų tvarkytojui pateikia ne vėliau kaip per 5 darbo dienas nuo politinės organizacijos įregistravimo Juridinių asmenų registro informacinėje sistemoje dienos.
>>> 9. Politinės organizacijos narys narystę politinėje organizacijoje gali nutraukti politinės organizacijos įstatuose nustatyta tvarka arba pateikdamas prašymą Politinių organizacijų narių registro duomenų tvarkytojui. Kai politinės organizacijos vadovas arba jo įgaliotas asmuo per šio straipsnio [[8 dalyje]] nustatytą terminą Politinių organizacijų narių registro duomenų tvarkytojui nepateikia duomenų dėl narystės politinėje organizacijoje nutraukimo, politinės organizacijos narys, Politinių organizacijų narių registro informacinės sistemos nuostatuose nustatyta tvarka gavęs patvirtinimą dėl savo narystės, prašymą nutraukti narystę politinėje organizacijoje gali pateikti Politinių organizacijų narių registro duomenų tvarkytojui šios informacinės sistemos nuostatuose nustatyta tvarka.
10. Politinių organizacijų narių registro duomenų tvarkytojas gali atsisakyti įregistruoti Politinių organizacijų narių registro informacinės sistemos objektą tik šiais a […]
1) politinės organizacijos vadovas arba jo įgaliotas asmuo pateikė prašymą įregistruoti šios informacinės sistemos objektą arba pakeisti šio objekto duomenis neturėdamas  […]
2) pateiktas netinkamos formos prašymas;
3) pateiktame prašyme nurodyti ne visi šio straipsnio 2 dalyje nurodyti duomenys arba jie yra netikslūs ar klaidingi;
4) pateikti asmens duomenys įtraukti į kitos politinės organizacijos narių sąrašą;
5) asmuo neatitinka šio įstatymo 5 straipsnyje nustatytų reikalavimų;
6) asmuo pripažintas neveiksniu politinės veiklos srityje arba apribotas jo veiksnumas dalyvauti politinėje veikloje;
7) inicijuojamas politinės organizacijos likvidavimas arba politinė organizacija turi reorganizuojamos ar likviduojamos organizacijos teisinį statusą.
11. Atsisakymas įregistruoti Politinių organizacijų narių registro informacinės sistemos objektą, keisti jo duomenis ar išregistruoti šį objektą gali būti skundžiamas tei […]
12. Politinių organizacijų narių registro informacinėje sistemoje tvarkomi duomenys turi prima facie galią ir tvarkomi bei saugomi vadovaujantis šiuo įstatymu, Politinių  […]
13. Politinių organizacijų narių registro informacinės sistemos objektai įregistruojami Politinių organizacijų narių registro informacinėje sistemoje ir išregistruojami i […]
14. Politinių organizacijų narių registro informacinėje sistemoje tvarkomi duomenys, informacija, šiai informacinei sistemai pateikti dokumentai ir (ar) jų kopijos teikia […]
15. Žurnalistai Lietuvos Respublikos visuomenės informavimo įstatymo nustatytomis sąlygomis iš Politinių organizacijų narių registro informacinės sistemos turi teisę gaut […]
4. 2026 m. balandžio 1 d. įsigalioja tokia šio įstatymo 9 straipsnio 5 dalies redakcija:
„5. Jeigu politinėje organizacijoje ilgiau kaip 6 mėnesius yra mažiau narių, negu jai įsteigti būtinas steigėjų skaičius, ir šios politinės organizacijos suvažiavimas (su […]
5. Šio įstatymo 21 straipsnio 1 dalyje nustatytus kriterijus atitinkanti politinė partija, kuri iki šio įstatymo įsigaliojimo dienos, vadovaujantis Lietuvos Respublikos p […]
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
Respublikos Prezidentas Gitanas Nausėda
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos politinių organizacijų įstatymo Nr. XIV-1415 38 straipsnio pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos politinių organizacijų įstatymo Nr. XIV-1415 2, 4, 5, 6, 7, 8, 9, 10, 21, 23, 24, 26, 33, 35 ir 38 straipsnių pakeitimo įstatymas

Cited place: in the same article, shown above.

### 713a92220085
Tool says: the cited place does not exist in the same law.
Details: „8 dalyje“ → Lietuvos Respublikos politinių organizacijų įstatymas 38 str. 8 d.
Reference: „8 dalyje“ at 38 str. 3 d.
Adopted / register number of the citing law: Lietuvos Respublikos politinių organizacijų įstatymas

---

## Lietuvos Respublikos darbo kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas
Citing article, whole:
5 straipsnis. Įstatymų pripažinimas netekusiais galios
¶1 Įsigaliojus šiam įstatymui, pripažįstami netekusiais galios:
1) Lietuvos Respublikos darbo kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas Nr. IX-926 su visais pakeitimais ir papildymais;
2) Lietuvos Respublikos darbo tarybų įstatymas Nr. IX-2500 su visais pakeitimais ir papildymais;
3) Lietuvos Respublikos įdarbinimo per laikinojo įdarbinimo įmones įstatymas Nr. XI-1379 su visais pakeitimais ir papildymais;
4) Lietuvos Respublikos garantijų komandiruotiems darbuotojams įstatymas Nr. X-199 su visais pakeitimais ir papildymais;
>>> 5) Lietuvos Respublikos delspinigių nustatymo už išmokų, susijusių su darbo santykiais, pavėluotą mokėjimą įstatymas Nr. I-1214 su visais pakeitimais ir papildymais.

### 5faaa64cb80d
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2017-07-01: Lietuvos Respublikos delspinigių nustatymo už išmokų, susijusių su darbo santykiais, pavėluotą mokėjimą įstaty
Register: the cited law is not in force since 2017-07-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos delspinigių nustatymo už išmokų, susijusių su darbo santykiais, pavėluotą mokėjimą įstatymas; būsena – negalioja; priimtas 1996-02-20; įsigaliojo 1996-03-06; nebegalioja nuo 2017-07-01 (https://e-tar.lt/portal/lt/legalAct/TAR.2B8927CF0E9E). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos darbo kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas

---

## Lietuvos Respublikos teismų įstatymas
Citing article, whole:
54 straipsnis. Pretendentų į teisėjus egzamino komisija
>>> 1. Pretendentų į teisėjus egzamino komisiją trejiems metams iš septynių asmenų sudaro Teisėjų taryba. Pretendentų į teisėjus egzamino komisijos nariais skiriami nepriekaištingos reputacijos, kaip tai apibrėžta Lietuvos Respublikos valstybės tarnybos įstatyme, asmenys ne daugiau kaip dviem kadencijoms iš eilės. Ne mažiau kaip keturi šios komisijos nariai turi būti teisėjai. Du asmenis Komisijos nariais iš teisėjų ir vieną asmenį iš teisės krypties mokslininkų pasiūlo Teisėjų tarybos pirmininkas, po vieną asmenį iš teisėjų ir po vieną asmenį iš teisės krypties mokslininkų – daugiausia teisėjų vienijanti teisėjų asociacija ir teisingumo ministras. Teisėjų taryba iš Pretendentų į teisėjus egzamino komisijos narių skiria Komisijos pirmininką. Pretendentų į teisėjus egzamino komisijos nariais negali būti skiriami Teisėjų tarybos nariai.
2. Pretendentų į teisėjus egzamino komisijos posėdis yra teisėtas, kai jame dalyvauja ne mažiau kaip penki Komisijos nariai.
3. Pretendentų į teisėjus egzamino komisijos nutarimas dėl egzamino rezultatų per dešimt dienų nuo nutarimo paskelbimo dienos gali būti skundžiamas Teisėjų tarybai. Teisėjų tarybos sprendimas yra galutinis.
4. Pretendentų į teisėjus egzamino komisijos nuostatus, pretendentų į teisėjus egzamino programą tvirtina Teisėjų taryba. Pretendentų į teisėjus egzamino komisijos narių darbas Pretendentų į teisėjus egzamino komisijoje apmokamas valstybės ir savivaldybių įstaigų darbuotojų ir komisijų narių darbo apmokėjimą nustatančio įstatymo nustatyta tvarka.
5. Jeigu asmuo, išlaikęs pretendentų į teisėjus egzaminą, per penkerius metus nuo Pretendentų į teisėjus egzamino komisijos nutarimo dėl egzamino rezultatų priėmimo dienos nepaskiriamas teisėju, pretendentų į teisėjus egzamino rezultatai netenka galios.

### bd3a71a891c2
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „komisijos nariais skiriami nepriekaištingos reputacijos“ apibrėžiama pagal  valstybės tarnybos įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta
A possible definition in the cited law: ['heading', '5 str.']
Every line of the cited law that uses the term in a defining sentence: 4. Lietuvos Respublikos Seimo, Respublikos Prezidento ar Lietuvos Respublikos Vyriausybės paskirtiems valstybės institucijų ir įstaigų vadovams – valstybės pareigūnams, kitiems Seimo, Respublikos Prezidento, Vyriausybės ar Lietuvos Respublikos Ministro Pirmininko paskirtiems valstybės pareigūnams, valstybinių (nuolatinių) komisijų ir tarybų pirmininkams, jų pavaduotojams ir nariams, taip pat pagal specialiuosius įstatymus įsteigtų komisijų, tarybų, fondų valdybų pirmininkams ir nariams mutatis mutandis taikomi šio įstatymo 5 straipsnis (tiek, kiek jų nepriekaištingos reputacijos nereglamentuoj […] | 2. Valstybės tarnautojas arba asmuo, pretenduojantis tapti valstybės tarnautoju, nelaikomas nepriekaištingos reputacijos, jeigu jis: | 3. Įstaigų vadovams ar asmenims, pretenduojantiems tapti įstaigų vadovais, taikomi griežtesni nepriekaištingos reputacijos reikalavimai – šio straipsnio 2 dalyje nustatyti terminai pailginami vienais metais. | 1) jeigu iš Lietuvos Respublikos korupcijos prevencijos įstatymo nustatytais atvejais ir tvarka pateiktos informacijos, iš Viešojo sektoriaus darbuotojų registro informacinės sistemos gautos informacijos apie asmenis, atleistus iš valstybės tarnautojo pareigų už šiurkštų tarnybinį nusižengimą ar pripažintus padariusiais tarnybinį nusižengimą, už kurį jiems turėtų būti skirta tarnybinė nuobauda – atleidimas iš pareigų, iš asmens, siekiančio tapti valstybės tarnautoju, užpildytos deklaracijos ar kitų duomenų, gautų šio įstatymo 5 straipsnio 5 dalyje nustatyta tvarka, paaiškėja, kad jis neatitink […] | 1. Už nepriekaištingą tarnybinių pareigų atlikimą valstybės tarnautojus į pareigas priimantis asmuo, o kai valstybės tarnautoją į pareigas priima Vyriausybė arba savivaldybės taryba, – atitinkamai Ministras Pirmininkas arba savivaldybės taryba gali skatinti šio įstatymo ir kitų teisės aktų nustatyta tvarka. | 18) iš Korupcijos prevencijos įstatymo nustatytais atvejais ir tvarka pateiktos informacijos, iš Viešojo sektoriaus darbuotojų registro informacinės sistemos gautos informacijos apie asmenis, atleistus iš valstybės tarnautojo pareigų už šiurkštų tarnybinį nusižengimą ar pripažintus padariusiais tarnybinį nusižengimą, už kurį jiems turėtų būti skirta tarnybinė nuobauda – atleidimas iš pareigų, iš kitų duomenų, gautų šio įstatymo 5 straipsnio 5 dalyje nustatyta tvarka, paaiškėja, kad valstybės tarnautojas neatitinka nepriekaištingos reputacijos reikalavimų;
Adopted / register number of the citing law: Lietuvos Respublikos teismų įstatymas

---

## Lietuvos Respublikos rinkimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo konstitucinis įstatymas
Citing article, whole:
4 straipsnis. Teisės aktų pripažinimas netekusiais galios
¶1 Įsigaliojus Lietuvos Respublikos rinkimų kodeksui, pripažįstami netekusiais galios šie įstatymai:
1) Lietuvos Respublikos Seimo rinkimų įstatymas Nr. I-2721 su visais pakeitimais ir papildymais;
2) Lietuvos Respublikos Prezidento rinkimų įstatymas Nr. I-28 su visais pakeitimais ir papildymais;
3) Lietuvos Respublikos rinkimų į Europos Parlamentą įstatymas Nr. IX-1837 su visais pakeitimais ir papildymais;
>>> 4) Lietuvos Respublikos savivaldybių tarybų rinkimų įstatymas Nr. I-532 su visais pakeitimais ir papildymais;
5) Lietuvos Respublikos vyriausiosios rinkimų komisijos įstatymas Nr. IX-985 su visais pakeitimais ir papildymais;
6) Lietuvos Respublikos politinių kampanijų finansavimo ir finansavimo kontrolės įstatymas Nr. IX-2428 su visais pakeitimais ir papildymais.
¶2 Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
¶3 Respublikos Prezidentas Gitanas Nausėda
¶4 PATVIRTINTA
¶5 Lietuvos Respublikos
¶6 2022 m. liepos 19 d.
¶7 konstituciniu įstatymu Nr. XIV-1381
¶8 LIETUVOS RESPUBLIKOS
¶9 RINKIMŲ KODEKSAS
¶10 I SKYRIUS
¶11 BENDROSIOS NUOSTATOS

### 5c6872f900a1
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2022-09-01: Lietuvos Respublikos savivaldybių tarybų rinkimų įstatymas
Register: the cited law is not in force since 2022-09-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos savivaldybių tarybų rinkimų įstatymas; būsena – negalioja; priimtas 1994-07-07; įsigaliojo 1994-07-13; nebegalioja nuo 2022-09-01 (https://e-tar.lt/portal/lt/legalAct/TAR.336A4B109EBC). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos rinkimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo konstitucinis įstatymas

---

## Lietuvos Respublikos Lietuvos valstybinio komercinio banko restruktūrizavimo įstatymas
Citing article, whole:
5 straipsnis. Valstybės garantijos Lietuvos valstybinio komercinio
¶1 banko indėliams
>>> ¶2 Lietuvos valstybinio komercinio banko gyventojų indėliams, padėtiems į banką iki šio banko privatizavimo, taikomos Civilinio kodekso [[471 straipsnyje]] nustatytos garantijos.

### 1f0a6a760002
Tool says: the reference is older than the law that has this title today.
Details: „471 straipsnyje“ → Lietuvos Respublikos civilinio kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Civilinis kodeksa civilinio kodekso
Reference: „471 straipsnyje“ at 5 str. 1 d.
Register: the law that has this title today is in force since 2001-07-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos civilinio kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Civilinis kodeksas; būsena – galioja; priimtas 2000-07-18; įsigaliojo 2000-09-06; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.8A39C83848CB). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos Lietuvos valstybinio komercinio banko restruktūrizavimo įstatymas

---

## Lietuvos Respublikos socialinių išmokų perskaičiavimo ir mokėjimo laikinasis įstatymas
Citing article, whole:
6 straipsnis. Valstybinių socialinio draudimo pensijų perskaičiavimo tvarka
1. Valstybinė socialinio draudimo senatvės pensija (toliau – senatvės pensija), paskirta iki šio įstatymo įsigaliojimo, perskaičiuojama padidinant pagrindinę senatvės pensijos dalį iki 120 procentų valstybinės socialinio draudimo bazinės pensijos, kai asmuo turi būtinąjį senatvės pensijai valstybinio socialinio pensijų draudimo stažą, ir taikant Lietuvos Respublikos Vyriausybės patvirtintą šio įstatymo taikymui einamųjų metų draudžiamųjų pajamų dydį.
2. Jeigu asmuo neturi būtinojo senatvės pensijai valstybinio socialinio pensijų draudimo stažo, bet turi minimalų valstybinio socialinio pensijų draudimo stažą senatvės pensijai, pagrindinė senatvės pensijos dalis perskaičiuojama proporcingai turimam stažui, dauginant 120 procentų valstybinės socialinio draudimo bazinės pensijos dydį iš asmens turimo stažo ir dalijant iš būtinojo stažo.
>>> 3. Asmeniui, gaunančiam išankstinę senatvės pensiją, pagal Valstybinių socialinio draudimo pensijų įstatymą apskaičiuota senatvės pensija perskaičiuojama šio straipsnio 1 dalyje nustatyta tvarka ir atitinkamai mažinama taikant Valstybinių socialinio draudimo senatvės pensijų išankstinio mokėjimo įstatymo nuostatas.
4. Valstybinė socialinio draudimo netekto darbingumo pensija asmenims, netekusiems 60–70 procentų darbingumo (II grupės invalidumo pensija), perskaičiuojama šio straipsnio 1 ir 2 dalyse nustatyta tvarka. Valstybinė socialinio draudimo netekto darbingumo pensija asmenims, netekusiems 45–55 procentų darbingumo (III grupės invalidumo pensija), perskaičiuojama taip kaip asmenims, netekusiems 60–70 procentų darbingumo, o po to mažinama 50 procentų.
5. Valstybinės socialinio draudimo našlaičių pensijos perskaičiuojamos šio straipsnio 1–4 dalyse nustatyta tvarka pagal mirusiam asmeniui galėjusios priklausyti ar priklausiusios valstybinės socialinio draudimo senatvės, netekto darbingumo (invalidumo) ar išankstinės senatvės pensijos dydį.
6. Perskaičiuojant pagal Valstybinių socialinio draudimo pensijų įstatymą neperskaičiuotas pensijas, Valstybinių socialinio draudimo pensijų įstatymo 52 straipsnio 2 dalyje nurodytos neperskaičiuotos pensijos dalis, lygi 110 procentų valstybinės socialinio draudimo bazinės pensijos, padidinama iki 120 procentų valstybinės socialinio draudimo bazinės pensijos, likusi pensijos dalis be priedo už stažo metus perskaičiuojama pagal naujai patvirtintų ir prieš tai buvusių einamųjų metų draudžiamųjų pajamų santykį. Mokant pagal šį įstatymą perskaičiuotą šioje dalyje nurodytą pensiją, taikomos Valstybinių socialinio draudimo pensijų įstatymo 52 straipsnio 3 dalies nuostatos.
7. Jeigu pagal šį įstatymą perskaičiuota valstybinė socialinio draudimo pensija yra didesnė už pensiją, apskaičiuotą pagal Valstybinių socialinio draudimo pensijų įstatymą, asmeniui toliau mokama pagal šį įstatymą neperskaičiuota pensija.

### 0a6102e055f9
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2018-01-01: Lietuvos Respublikos valstybinių socialinio draudimo senatvės pensijų išankstinio mokėjimo įstatymas
Register: the cited law is not in force since 2018-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos valstybinių socialinio draudimo senatvės pensijų išankstinio mokėjimo įstatymas; būsena – negalioja; priimtas 2003-11-18; įsigaliojo 2004-07-01; nebegalioja nuo 2018-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.E68316F1B900). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos socialinių išmokų perskaičiavimo ir mokėjimo laikinasis įstatymas

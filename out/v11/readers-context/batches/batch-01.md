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

## Lietuvos Respublikos juridinių asmenų nemokumo įstatymas
Citing article, whole:
156 straipsnis. Nemokumo administratorių rūmų steigimas
1. Nemokumo administratorių rūmai steigiami Civilinio kodekso ir Asociacijų įstatymo nustatyta tvarka.
>>> 2. Nemokumo administratorių rūmų steigėjai yra fiziniai asmenys, turintys teisę teikti įmonių bankroto administravimo paslaugas pagal Įmonių bankroto įstatymą ir (ar) įmonių restruktūrizavimo paslaugas pagal Įmonių restruktūrizavimo įstatymą.
3. Nemokumo administratorių rūmų steigimą organizuoja priežiūros institucija.
4. Priežiūros institucija per 2 mėnesius nuo šio straipsnio įsigaliojimo dienos pateikia steigėjams siūlymus dėl Nemokumo administratorių rūmų steigimo sutarties, Nemokumo administratorių rūmų įstatų projektų ir sušaukia steigiamąjį susirinkimą.
5. Nemokumo administratorių rūmų steigėjai steigiamajame susirinkime priima Nemokumo administratorių rūmų įstatus, išrenka Nemokumo administratorių rūmų prezidiumo pirmininką ir narius, taip pat 3 Nemokumo administratorių garbės teismo narius, patvirtina Nemokumo administratorių rūmų nario mokesčio ir asocijuoto nario mokesčio dydžius.
>>> 6. Juridiniai asmenys, turintys teisę teikti įmonių bankroto administravimo paslaugas pagal Įmonių bankroto įstatymą ir (ar) įmonių restruktūrizavimo paslaugas pagal Įmonių restruktūrizavimo įstatymą, nuo 2020 m. sausio 1 d. tampa Nemokumo administratorių rūmų asocijuotais nariais.

### 392020258c6f
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2020-01-01: Lietuvos Respublikos įmonių bankroto įstatymas
Register: the cited law is not in force since 2020-01-01.

### ddc480522fdc
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2020-01-01: Lietuvos Respublikos įmonių bankroto įstatymas
Register: the cited law is not in force since 2020-01-01.

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
247 straipsnis. Ministras Pirmininkas ir ministrai, taip pat
¶1 teisėjai negali būti patraukti baudžiamojon atsakomybėn, suimti,
¶2 negali būti kitaip suvaržyta jų laisvė be išankstinio Seimo
¶3 sutikimo, o tarp Seimo sesijų - be išankstinio Respublikos
¶4 Prezidento sutikimo.
¶5 Jeigu yra Lietuvos Respublikos generalinio prokuroro
¶6 teikimas dėl Ministro Pirmininko, ministro ar teisėjo patraukimo
¶7 baudžiamojon atsakomybėn, sudaroma tyrimo komisija ir atliekami
>>> ¶8 kiti veiksmai pagal šio statuto [[147 ir 148 straipsnius]].
¶9 29 skirsnis. Paklausimai

Cited law (Lietuvos Respublikos Seimo statutas): there is no heading „148 straipsnis“ in the law today.
Straipsnio „148 straipsnis“ antraštės puslapyje NĖRA. Gretimi rasti straipsniai: - (iš viso antraščių: 27).

### 3188bb78f32e
Tool says: the cited place does not exist in the same law.
Details: „147 ir 148 straipsnius“ → Lietuvos Respublikos Seimo statutas 148
Reference: „147 ir 148 straipsnius“ at 247 str. 2 d.

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
171^3 straipsnis. Konstitucinių įstatymų projektų pateikimo ir svarstymo ypatumai
1. 50 tūkstančių Lietuvos Respublikos piliečių, turinčių rinkimų teisę, Piliečių įstatymų leidybos iniciatyvos konstitucinio įstatymo nustatyta tvarka Seime inicijuotą konstitucinio įstatymo projektą Seimas privalo svarstyti. Šis projektas turi būti pateiktas artimiausiame eilinės Seimo sesijos posėdyje, bet ne anksčiau kaip po 10 darbo dienų nuo jo įregistravimo Seimo posėdžių sekretoriate dienos.
2. Konstitucinių įstatymų projektai po jų pateikimo Seimo posėdyje skelbiami visuomenei svarstyti šio statuto 126 straipsnyje nustatyta tvarka.
3. Konstitucinių įstatymų projektai negali būti svarstomi ir priimami skubos ar ypatingos skubos tvarka.
4. Pagrindinis konstitucinių įstatymų projektus svarstantis komitetas yra Teisės ir teisėtvarkos komitetas. Komitetai, Seimo paskirti papildomais svarstyti konstitucinio įstatymo projektą, savo sprendimą dėl šio projekto privalo priimti likus ne mažiau kaip vienam mėnesiui iki šio projekto svarstymo Teisės ir teisėtvarkos komitete.
>>> 5. Teisės ir teisėtvarkos komitetas konstitucinio įstatymo projektą privalo apsvarstyti ne vėliau kaip prieš 10 dienų iki šio projekto svarstymo Seimo posėdyje. Teisės ir teisėtvarkos komiteto išvados ir, jei projektui pritarta, konstitucinio įstatymo projektas ir jo lyginamasis variantas užregistruojami Seimo posėdžių sekretoriate ir paskelbiami Seimo interneto svetainėje.
6. Svarstant konstitucinio įstatymo projektą, Seimo posėdyje neleidžiama riboti diskusijų dėl šio projekto, išskyrus atvejus, kai toks sprendimas priimamas ne mažesne kaip 1/3 visų Seimo narių balsų dauguma.

### 0e3550d0379e
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Seimo posėdžių sekretoriatas“, kuri paskutinį teisės aktą registre priėmė 2012-06-15
Register: „Lietuvos Respublikos Seimo posėdžių sekretoriatas“ adopted 131 acts, the first 2008-05-28, the last 2012-06-15.

---

## Lietuvos Respublikos finansų įstaigų įstatymas
Citing article, whole:
31 straipsnis. Verslo rizikos prisiėmimas
1. Finansų įstaiga privalo turėti rašytines vidaus taisykles, kurios užtikrintų, kad:
1) finansų įstaiga, sudarydama sandorius dėl finansinių paslaugų teikimo ir investuodama lėšas, veiktų saugiai bei patikimai;
2) finansų įstaiga galėtų laiku pastebėti iš sudaromų sandorių kylančią galimą riziką, tinkamai ją įvertinti bei sumažinti, nuolat ją stebėti bei valdyti.
2. Finansų įstaigos sandoriai, turintys galimos rizikos požymių, turi būti sudaryti raštiškai. Finansų įstaiga, veikdama kapitalo ir pinigų rinkose, gali sudaryti sandorius ir žodžiu, tačiau informacija apie tokių sandorių sudarymą vėliau turi būti išdėstyta raštiškai arba kita leidžiančia atskleisti sandorius forma.
3. Finansų įstaiga, prieš priimdama sprendimą įsigyti kapitalo arba pinigų rinkos priemonių, skolinti, prisiimti įsipareigojimus už savo klientą, privalo įsitikinti, kad:
1) įsigyjamas finansinis turtas, įkeičiamas arba kitas turtas, iš kurio ateityje gali būti tenkinamas finansų įstaigos reikalavimas, tikrai yra ir iš jo gali būti tenkinamas įgytas finansų įstaigos reikalavimas;
2) kliento finansinė bei ekonominė būklė ir jos prognozės leidžia tikėtis, kad klientas sugebės įvykdyti įsipareigojimus;
3) klientas vykdė ir vykdo savo finansinius įsipareigojimus finansų įstaigoms.
>>> 4. Finansų įstaiga privalo Lietuvos Respublikos archyvų įstatymo nustatyta tvarka, be kitų teisės aktuose nustatytų dokumentų, saugoti visus dokumentus, kurių pagrindu buvo priimtas sprendimas sudaryti sandorį.
5. Finansų įstaiga kliento įsipareigojimų įvykdymui užtikrinti negali priimti:
1) kliento arba trečiojo asmens turto, kuris jau įkeistas pagal kitą sandorį, įkeitimo, išskyrus atvejį, kai šio turto įkeitimas yra įregistruotas priklausomai nuo įkeisto turto – Nekilnojamojo turto registre arba Sutarčių ir teisių suvaržymų registre;
2) kliento arba trečiojo asmens turto, kurio įkeitimas yra įregistruotas priklausomai nuo įkeisto turto – Nekilnojamojo turto registre arba Sutarčių ir teisių suvaržymų registre, įkeitimo, kai šiuo įkeitimu užtikrinta kliento prievolė kitiems kreditoriams (kreditoriaus reikalavimas) yra didesnė kaip 70 procentų įkeisto turto vertės;
3) pačios finansų įstaigos įstatinio kapitalo ir (arba) balsavimo teisių dalies įkeitimo;
4) pačios finansų įstaigos kontroliuojamos arba ją globojančios (patronuojančios) finansų įstaigos įstatinio kapitalo ir (arba) balsavimo teisių dalies įkeitimo.
5) Neteko galios nuo 2003-09-26
6. Finansų įstaiga, sudariusi sandorį, privalo nuolat stebėti ir dokumentuose fiksuoti, ar klientas vykdo sutartinius įsipareigojimus, ar jo finansinė ir ekonominė būklė nekelia grėsmės tinkamam sutartinių įsipareigojimų finansų įstaigai vykdymui.
7. Finansų įstaiga, sudarydama su klientu sandorį, turintį galimos rizikos požymių, turi reikalauti, kad sutartyje būtų aiškiai nurodyta:
1) sutarties dėl finansinių paslaugų teikimo objektas, finansinės paslaugos teikimo paskirtis (jei ji yra);
2) duomenys apie klientą;
3) sutartį sudarančių šalių teisės, įsipareigojimai, įsipareigojimų įvykdymo užtikrinimo priemonės, jeigu jos yra;
4) finansų įstaigos teisė, jeigu klientas nevykdo sutartinių įsipareigojimų arba netinkamai juos vykdo, prieš terminą nutraukti sutartį arba pareikalauti iš kliento arba trečiojo asmens, prisiimančio įsipareigojimus už klientą, įvykdyti įsipareigojimus prieš terminą, arba pareikalauti suteikti papildomas prievolių įvykdymo užtikrinimo priemones;
5) kitos įstatymų nedraudžiamos priemonės, kurios leistų finansų įstaigai sumažinti prisiimamą riziką.

### 2becbe05aec3
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 1995-12-30: Lietuvos Respublikos archyvų įstatymas
Register: the cited law is not in force since 1995-12-30.

---

## LIETUVOS RESPUBLIKOS ELEKTROS ENERGETIKOS ĮSTATYMO NR. VIII-1881 42, 43, 60 IR 69 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, long: the part in question whole, the rest shortened:
2 straipsnis. 43 straipsnio pakeitimas
Pakeisti 43 straipsnį ir jį išdėstyti taip:
„43 straipsnis. Visuomeninis elektros energijos tiekimas
1. Visuomeninis tiekėjas privalo sudaryti sutartis ir šioje dalyje nurodytais terminais tiekti elektros energiją visuomenine elektros energijos kaina visiems jam išduotoj […]
1) 2021 m. sausio 1 d. – visiems buitiniams vartotojams, kurių faktinis elektros energijos suvartojimas objekte laikotarpiu nuo 2019 m. birželio 1 d. iki 2020 m. gegužės  […]
2) 2022 m. liepos 1 d. – visiems buitiniams vartotojams, kurių faktinis elektros energijos suvartojimas objekte laikotarpiu nuo 2020 m. birželio 1 d. iki 2021 m. gegužės  […]
3) 2026 m. sausio 1 d. – visiems likusiems vartotojams, kuriems elektros energija tiekiama visuomenine elektros energijos kaina, įskaitant vartotojus, nurodytus šio įstat […]
2. Visuomeninis tiekėjas:
>>> 1) ne vėliau kaip iki 2021 m. rugpjūčio 1 d. raštu ir (ar) elektroninių ryšių priemonėmis informuoja šio straipsnio 1 dalies 2 ir 3 punktuose nurodytus vartotojus apie sutarties su visuomeniniu tiekėju nutraukimą, jų pareigą pasirinkti nepriklausomą tiekėją iki šio straipsnio 1 dalies 2 ar 3 punkte nurodytos datos, numatomą elektros energijos tiekimo visuomenine elektros energijos kaina nutraukimą vartotojams per nustatytą terminą nepasirinkus nepriklausomo tiekėjo, įskaitant informaciją apie garantinį elektros energijos tiekėją, garantinio tiekimo pradžią ir garantinio tiekimo sąlygas, numatytas šio straipsnio 14 dalyje ir šio įstatymo 44 straipsnyje, naujų sutarčių sudarymą ir ankstesnių sutarčių pasibaigimą, taip pat apie tai, kad skirstomųjų tinklų operatorius perduos jų asmens duomenis nepriklausomiems tiekėjams pasiūlymo dėl elektros energijos pirkimo–pardavimo ir persiuntimo paslaugos teikimo sutarties su vartotoju sudarymo pateikimo tikslu, nurodant, kokiais terminais ir kokie asmens duomenys bus perduoti to pageidaujantiems nepriklausomiems tiekėjams, ir apie tai, kad šie vartotojai turi teisę pranešti skirstomųjų tinklų operatoriui apie savo nesutikimą dėl jų asmens duomenų perdavimo nepriklausomiems tiekėjams;
>>> 2) elektroninių ryšių priemonėmis pateikdamas vartotojų objektų numerius ne vėliau kaip iki 2021 m. rugpjūčio 1 d. informuoja skirstomųjų tinklų operatorių apie šio straipsnio 1 dalies 2 ir 3 punktuose nurodytus vartotojus ir ne vėliau kaip iki 2022 m. gegužės 1 d. – šio straipsnio 1 dalies 3 punkte nurodytus vartotojus, kuriems numatomas elektros energijos tiekimo visuomenine elektros energijos kaina nutraukimas (išskyrus atvejus, kai skirstomųjų tinklų operatorius toje pačioje licencijuojamos veiklos teritorijoje kartu vykdo ir elektros energijos visuomeninio tiekimo veiklą);
3) ne vėliau kaip iki 2022 m. gegužės 1 d. raštu ir (ar) elektroninių ryšių priemonėmis šio straipsnio 1 dalies 3 punkte nurodytiems vartotojams pateikia šios dalies 1 pu […]
4) ne vėliau kaip iki 2025 m. kovo 1 d. raštu ir (ar) elektroninių ryšių priemonėmis informuoja šio straipsnio 1 dalies 3 punkte nurodytus vartotojus apie sutarties su vi […]
5) elektroninių ryšių priemonėmis pateikdamas vartotojų objektų numerius ne vėliau kaip iki 2025 m. kovo 1 d. informuoja skirstomųjų tinklų operatorių apie šio straipsnio […]
3. Skirstomųjų tinklų operatorius:
1) iš visuomeninio tiekėjo gavęs informaciją apie numatomą elektros energijos tiekimo visuomenine elektros energijos kaina nutraukimą konkretiems šio straipsnio 1 dalies  […]
2) nepriklausomiems tiekėjams perduoda vartotojų, kurių elektros įrenginiai pirmą kartą prie skirstomųjų tinklų prijungiami po 2022 m. gegužės 1 d., duomenis, nurodytus š […]
3) iš visuomeninio tiekėjo ne vėliau kaip iki 2025 m. kovo 1 d. gavęs informaciją apie numatomą elektros energijos tiekimo visuomenine elektros energijos kaina nutraukimą […]
4) nepriklausomiems tiekėjams perduoda vartotojų, kurių elektros įrenginiai pirmą kartą prie skirstomųjų tinklų prijungiami po 2025 m. kovo 1 d., duomenis, nurodytus šios […]
>>> 4. Skirstomųjų tinklų operatorius neteikia vartotojų duomenų nepriklausomam tiekėjui, jeigu vartotojas nesutinka, kad jo duomenys būtų perduoti, ir apie tai jis ne vėliau kaip iki 2021 m. rugpjūčio 31 d. praneša skirstomųjų tinklų operatoriui, jeigu apie sutarties su visuomeniniu tiekėju nutraukimą vartotojas buvo informuotas šio straipsnio 2 dalies 1 punkte nustatyta tvarka, arba vartotojas apie tai ne vėliau kaip iki 2022 m. gegužės 31 d. praneša skirstomųjų tinklų operatoriui, jeigu apie sutarties su visuomeniniu tiekėju nutraukimą vartotojas buvo informuotas šio straipsnio 2 dalies 3 punkte nustatyta tvarka, arba ne vėliau kaip iki vartotojo elektros įrenginių prijungimo prie skirstomųjų tinklų dienos šio straipsnio 3 dalies 2 punkte numatytais atvejais.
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

### xd63062d2252
Tool says: a time limit had passed before the law was adopted.
Details: terminas 2021-08-01 ankstesnis už priėmimo datą 2022-10-10 | limit: 2021-08-01, adopted: 2022-10-10

### x1f13900fd57
Tool says: a time limit had passed before the law was adopted.
Details: terminas 2021-08-01 ankstesnis už priėmimo datą 2022-10-10 | limit: 2021-08-01, adopted: 2022-10-10

### x6b1826489f7
Tool says: a time limit had passed before the law was adopted.
Details: terminas 2021-08-31 ankstesnis už priėmimo datą 2022-10-10 | limit: 2021-08-31, adopted: 2022-10-10

### x576c7896cd8
Tool says: a time limit had passed before the law was adopted.
Details: terminas 2022-05-31 ankstesnis už priėmimo datą 2022-10-10 | limit: 2022-05-31, adopted: 2022-10-10

---

## Lietuvos Respublikos alternatyviųjų degalų įstatymas
Citing article, long: the part in question whole, the rest shortened:
18 straipsnis. DAEI apskaitos vienetų sistema
1. Siekiant užtikrinti skaidrų ir patikimą šio įstatymo 16 straipsnio 1, 2 ir 3 dalyse nustatytų įpareigojimų ir reikalavimų vykdymą, informacija apie DAEI apskaitos vien […]
2. DAEI apskaitos vienetų sistemos dalyviai, vadovaudamiesi DAEI apskaitos vienetų sistemos administravimo tvarkos aprašu, privalo:
1) registruotis DAEI apskaitos vienetų sistemoje, kaip numatyta šio įstatymo 16 straipsnio 4 dalyje arba kai subjektai siekia įgyti DAEI apskaitos vienetus už į vidaus rinką patiektus degalus iš atsinaujinančių energijos išteklių;
2) mokėti šio straipsnio 9 dalyje nustatytas įmokas;
3) teikti informaciją apie vidaus rinkai patiektus benzino, dyzelino, gamtinių dujų ir degalų iš atsinaujinančių energijos išteklių kiekius;
>>> 4) ne vėliau kaip iki einamųjų metų gegužės 31 dienos pateikti atestuoto auditoriaus arba audito įmonės audito ataskaitą apie praėjusiais kalendoriniais metais vidaus rinkoje patiektus benzino, dyzelino, gamtinių dujų kiekius ir degalų iš atsinaujinančių energijos išteklių kiekius, už kuriuos šio įstatymo nustatyta tvarka galėjo būti suteikti DAEI apskaitos vienetai (taikoma tik degalų tiekėjams ir transporto sektoriaus gamtinių dujų tiekėjams). Tarybos nustatyta tvarka terminas gali būti pratęstas ne daugiau kaip 30 kalendorinių dienų atsižvelgiant į dokumentais pagrįstus argumentus ir aplinkybes. Iki gegužės 31 dienos nepateikus audito ataskaitos ir Tarybai nepateikus prašymo dėl audito ataskaitos pateikimo termino pratęsimo, Taryba skiria sankciją pagal šio įstatymo 32 straipsnio 1 dalies 5 punktą ir kartu įpareigoja degalų tiekėją arba transporto sektoriaus gamtinių dujų tiekėją per 30 kalendorinių dienų pateikti audito ataskaitą. Jeigu degalų tiekėjas arba transporto sektoriaus gamtinių dujų tiekėjas nepateikia audito ataskaitos per Tarybos nustatytą terminą arba pagal degalų tiekėjo ir transporto sektoriaus gamtinių dujų tiekėjo prašymu Tarybos pratęstą terminą, už praėjusius kalendorinius metus sugeneruoti DAEI apskaitos vienetai yra panaikinami ir laikoma, kad degalų tiekėjas ir (ar) transporto sektoriaus gamtinių dujų tiekėjas neįvykdė šio įstatymo 16 straipsnio 1 ar 3 dalyje numatytų įpareigojimų ir už šį pažeidimą Taryba skiria sankciją pagal šio įstatymo [[32 straipsnio 1 dalies 1 punktą]];
5) per 14 kalendorinių dienų nuo degalų iš atsinaujinančių energijos išteklių išvežimo už Lietuvos Respublikos teritorijos ribų dienos informuoti DAEI apskaitos vienetų sistemos administratorių apie degalų iš atsinaujinančių energijos išteklių, už kuriuos buvo skirti DAEI apskaitos vienetai, išvežimą už Lietuvos Respublikos teritorijos ribų.
3. DAEI apskaitos vienetai skiriami tik Viešai prieinamų įkrovimo prieigų informacinėje sistemoje registruotiems viešai prieinamų įkrovimo prieigų operatoriams.
4. DAEI apskaitos vienetai sugeneruojami DAEI apskaitos vienetų sistemoje deklaruojant vidaus rinkai patiektus degalus. Deklaruojant vidaus rinkai patiektus degalus, turi […]
1) dokumento, kuriuo patvirtinamas akcizų mokėjimo už benziną ar dyzeliną laikino atidėjimo režimo panaikinimas, numeris, jeigu toks dokumentas pagal teisės aktų reikalav […]
2) pridėtinės vertės mokesčio sąskaitos faktūros, kuria buvo įformintas atitinkamų degalų pardavimas, numeris;
3) vidaus rinkai patiektų degalų ir (ar) degalų iš atsinaujinančių energijos išteklių kiekis, išreikštas energine verte, nustatyta energetikos ministro tvirtinamoje metod […]
4) vidaus rinkai patiektų degalų ir (ar) degalų iš atsinaujinančių energijos išteklių rūšis, įvardijant jų gamybai panaudotas žaliavas ir jų kilmės šalį;
5) per 60 kalendorinių dienų nuo degalų iš atsinaujinančių energijos išteklių patiekimo vidaus rinkai dienos turi būti pateikiamas degalų iš atsinaujinančių energijos išt […]
6) transporto sektoriaus gamtinių dujų tiekėjai, siekdami, kad jų tiekiama energija būtų laikoma atsinaujinančių išteklių energija, turi panaudoti atsinaujinančių ištekli […]
7) teikiant informaciją apie iš atsinaujinančių energijos išteklių pagamintą nebiologinės kilmės kurą ir kurą iš perdirbtų neatsinaujinančių išteklių atliekų, turi būti p […]
8) kita DAEI apskaitos vienetų sistemos administravimo tvarkos apraše nurodyta informacija.
5. Sudarant DAEI apskaitos vienetų perleidimo sandorį, registruojamą DAEI apskaitos vienetų sistemoje, nurodomi DAEI apskaitos vienetus identifikuojantys duomenys ir kita […]
6. DAEI apskaitos vienetų sistemos valdytoja yra energetikos ministro įgaliota įstaiga ar įmonė.
7. DAEI apskaitos vienetų sistemos valdytojas turi teisę pagal duomenų teikimo sutartis gauti informaciją iš Valstybinės mokesčių inspekcijos prie Lietuvos Respublikos fi […]
8. DAEI apskaitos vienetų sistemoje esanti informacija nėra vieša. DAEI apskaitos vienetų sistemoje esanti informacija gali būti neatlygintinai teikiama šio įstatymo 19 s […]
9. DAEI apskaitos vienetų sistemos valdytojas pagal šio straipsnio 2, 3, 4, 5 ir 6 dalis kaupdamas ir tvarkydamas informaciją:
1) užtikrina prieigą prie DAEI apskaitos vienetų sistemos šio įstatymo 19 straipsnyje nustatytoms priežiūrą vykdančioms institucijoms;
2) DAEI apskaitos vienetų sistemos administravimo tvarkos apraše nustatyta tvarka skelbia apibendrintus duomenis apie Lietuvos Respublikoje patiektus degalų ir degalų iš  […]
3) Lietuvos Respublikos teisės aktų, reglamentuojančių duomenų saugą, nustatyta tvarka užtikrina DAEI apskaitos vienetų sistemoje esančios informacijos ir duomenų saugą i […]
10. DAEI apskaitos vienetų sistemos sukūrimas ir administravimas yra finansuojamas DAEI apskaitos vienetų sistemos dalyvių įmokomis, kurios surenkamos ir administruojamos […]
11. Pasibaigus finansiniams metams, DAEI apskaitos vienetų sistemos valdytojas iki po jų einančių metų gegužės 1 dienos privalo pateikti Tarybai finansinių ataskaitų rink […]

### e16068724e27
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 18 str. 2 d. 4 p. siunčia į 32 str. 1 d. 1 p., o 32 str. 1 d. 5 p. ( alternatyviųjų degalų įstatymas) siunčia atgal į 18 str. 2 d. 4 p.
Reference: „32 straipsnio 1 dalies 1 punktą“ at 18 str. 2 d. 4 p.
The other provision (32 str. 1 d. 5 p.): 5) už šio įstatymo 18 straipsnio 2 dalies 4 punkte nustatyto įpareigojimo pateikti audito ataskaitą nevykdymą iki nustatyto termino arba vykdymą ne nustatytu terminu skiria įspėjimą arba baudą iki dešimties tūkstančių eurų.

---

## Lietuvos Respublikos akcinių bendrovių įstatymas
Citing article, whole:
15 straipsnis. Turtinės akcininkų teisės
1. Akcininkai turi šias turtines teises:
1) gauti bendrovės pelno dalį (dividendą);
2) gauti bendrovės lėšų, kai bendrovės įstatinis kapitalas mažinamas siekiant akcininkams išmokėti bendrovės lėšų;
>>> 3) neatlygintinai gauti akcijų, kai įstatinis kapitalas didinamas iš bendrovės lėšų, išskyrus šio Įstatymo [[42 straipsnio 4 dalyje]] nustatytą išimtį, ir šio Įstatymo 47^1 straipsnyje nustatytu atveju;
4) pirmumo teise įsigyti bendrovės išleidžiamų akcijų ar konvertuojamųjų obligacijų, išskyrus atvejį, kai visuotinis akcininkų susirinkimas šio Įstatymo nustatyta tvarka nusprendžia pirmumo teisę visiems akcininkams atšaukti;
5) įstatymų nustatytais būdais skolinti bendrovei, tačiau bendrovė, skolindamasi iš savo akcininkų, neturi teisės įkeisti akcininkams savo turto;
6) gauti likviduojamos bendrovės turto dalį;
7) kitas šio ir kitų įstatymų nustatytas turtines teises.
2. Šio straipsnio 1 dalies 1–4 punktuose nurodytas teises akcinėse bendrovėse turi asmenys, kurie buvo akcinės bendrovės akcininkai dešimtos darbo dienos po atitinkamą sprendimą priėmusio visuotinio akcininkų susirinkimo pabaigoje arba akcinės bendrovės valdybos (jei valdyba nesudaroma – akcinės bendrovės vadovo) sprendimo priėmimo dienos pabaigoje, kai šio Įstatymo nustatytais atvejais sprendimus, susijusius su šių teisių suteikimu, gali priimti akcinės bendrovės valdyba (jei valdyba nesudaroma – akcinės bendrovės vadovas), (toliau – teisių apskaitos dienos pabaiga).

Cited law (Lietuvos Respublikos akcinių bendrovių įstatymas), 42 straipsnis today:
42 straipsnis. Paprastosios ir privilegijuotosios akcijos
1. Visų paprastųjų akcijų nominalios vertės turi būti vienodos.
2. Bendrovė gali išleisti skirtingų klasių privilegijuotąsias akcijas. Privilegijuotosios akcijos be balso teisės negali sudaryti daugiau kaip 1/2 įstatinio kapitalo dalies. Bendrovės privilegijuotųjų akcijų klasės ir jų suteikiamos teisės nustatomos bendrovės įstatuose.
2^1. Bendrovė, išskyrus akcinę bendrovę, kurios akcijomis leista prekiauti reguliuojamoje rinkoje, mažų ir vidutinių įmonių augimo rinkoje ar daugiašalėje prekybos sistemoje, kaip jos apibrėžtos Finansinių priemonių rinkų įstatyme, gali išleisti naujas akcijas arba, vadovaudamasi visuotinio akcininkų susirinkimo patvirtintu akcijų konvertavimo tvarkos aprašu, bendrovės išleistas paprastąsias akcijas konvertuoti į akcijas, suteikiančias daugiau negu vieną balsą, (toliau – daugiabalsės akcijos), keisti daugiabalsių akcijų, taip pat jų suteikiamų balsų skaičių, jeigu kvalifikuota balsų dauguma šiam sprendimui balsuodami atskirai pritaria kiekvienos klasės akcijų savininkai. Vienodas teises suteikiančios bendrovės daugiabalsės akcijos sudaro atskirą paprastųjų akcijų klasę. Daugiabalses akcijas perleidus, šios akcijos laikomos paprastosiomis akcijomis, kurios suteikia šio Įstatymo 17 straipsnio 2 dalyje nurodytą balsų skaičių ir nelaikomos daugiabalsėmis. Bendrovės įstatuose taip pat gali būti nustatomos papildomos daugiabalsių akcijų neturinčių akcininkų interesus užtikrinančios priemonės. Daugiabalses akcijas paveldėjus, šių akcijų suteikiamos teisės nesikeičia.
3. Visos paprastosios akcijos suteikia balso teisę. Paprastųjų akcijų savininkų teisė į dividendą įgyvendinama tik po to, kai yra įgyvendintos atitinkamos privilegijuotųjų akcijų savininkų turtinės teisės, jeigu bendrovės įstatuose nenustatyta kitaip.
4. Tik paprastųjų akcijų savininkai turi teisę gauti naujų akcijų, kurios išleidžiamos, kai iš bendrovės nepaskirstytojo pelno ar sudarytų iš paskirstytojo pelno rezervų šio Įstatymo nustatyta tvarka didinamas įstatinis kapitalas. Jeigu įstatinis kapitalas didinamas iš akcijų priedų ar perkainojimo rezervo, privilegijuotųjų ir paprastųjų akcijų savininkai turi lygias teises gauti naujų akcijų.
5. Bendrovės paprastosios akcijos negali būti konvertuojamos į privilegijuotąsias akcijas. Bendrovei neleidžiama įstatuose ar akcijų pasirašymo sutartyje nustatyti dividendo dydį paprastųjų akcijų savininkams.
6. Bendrovės privilegijuotosios akcijos gali būti konvertuotos į paprastąsias akcijas arba kitos klasės privilegijuotąsias akcijas visuotinio akcininkų susirinkimo sprendimu, jeigu kvalifikuota balsų dauguma šiam sprendimui balsuodami atskirai pritaria kiekvienos klasės akcijų savininkai. Bendrovės privilegijuotosios akcijos konvertuojamos vadovaujantis visuotinio akcininkų susirinkimo patvirtintu akcijų konvertavimo tvarkos aprašu. Kai konvertuojamos ne visos visuotinio akcininkų susirinkimo, priėmusio sprendimą konvertuoti privilegijuotąsias akcijas į kitos klasės akcijas, sprendime numatytos akcijos ir šiame visuotinio akcininkų susirinkimo sprendime buvo numatyta tokia galimybė, bendrovės valdyba (jeigu valdyba nesudaroma – bendrovės vadovas) bendrovės įstatuose turi atitinkamai pakeisti akcijų skaičių pagal klases ir (ar) nominalią vertę ir pateikti pakeistus įstatus juridinių asmenų registro tvarkytojui. Konvertuodama privilegijuotąsias akcijas su kaupiamuoju dividendu į paprastąsias, taip pat į kitos klasės privilegijuotąsias akcijas su nekaupiamuoju dividendu, bendrovė turi visiškai atsiskaityti su privilegijuotųjų akcijų savininkais arba įsipareigoti įsiskolinimą padengti ne vėliau kaip iki kitų finansinių metų pabaigos.
6. Bendrovės privilegijuotosios akcijos gali būti konvertuotos į paprastąsias akcijas arba kitos klasės privilegijuotąsias akcijas visuotinio akcininkų susirinkimo sprendimu, jeigu kvalifikuota balsų dauguma šiam sprendimui balsuodami atskirai pritaria kiekvienos klasės akcijų savininkai. Bendrovės privilegijuotosios akcijos konvertuojamos vadovaujantis visuotinio akcininkų susirinkimo patvirtintu akcijų konvertavimo tvarkos aprašu. Kai konvertuojamos ne visos visuotinio akcininkų susirinkimo, priėmusio sprendimą konvertuoti privilegijuotąsias akcijas į kitos klasės akcijas, sprendime numatytos akcijos ir šiame visuotinio akcininkų susirinkimo sprendime buvo numatyta tokia galimybė, bendrovės valdyba (jeigu valdyba nesudaroma – bendrovės vadovas) bendrovės įstatuose turi atitinkamai pakeisti akcijų skaičių pagal klases ir (ar) nominalią vertę ir pateikti pakeistus įstatus juridinių asmenų registro duomenų tvarkytojui. Konvertuodama privilegijuotąsias akcijas su kaupiamuoju dividendu į paprastąsias, taip pat į kitos klasės privilegijuotąsias akcijas su nekaupiamuoju dividendu, bendrovė turi visiškai atsiskaityti su privilegijuotųjų akcijų savininkais arba įsipareigoti įsiskolinimą padengti ne vėliau kaip iki kitų finansinių metų pabaigos.
7. Bendrovės, kuri išleidžia privilegijuotąsias akcijas, įstatuose turi būti nustatytas konkretus (nekintamas) privilegijuotųjų akcijų dividendo dydis procentais, skaičiuojant nuo akcijos nominalios vertės, arba jo apskaičiavimo tvarka.
8. Privilegijuotosios akcijos pagal klases gali būti su kaupiamuoju arba su nekaupiamuoju dividendu, su balso teise ar be balso teisės. Bendrovė gali išleisti ir kitokias pagal suteikiamas teises privilegijuotąsias akcijas, jeigu tokia galimybė yra numatyta bendrovės įstatuose.
9. Privilegijuotųjų akcijų su kaupiamuoju dividendu savininkui garantuojama teisė į šiose akcijose nurodyto dydžio dividendą.
10. Jeigu dividendams skirtos paskirstytinojo pelno dalies nepakanka visam nustatytam dividendui privilegijuotųjų akcijų savininkams išmokėti, jiems išmokama proporcingai sumažinta suma. Privilegijuotųjų akcijų su kaupiamuoju dividendu savininkams neišmokėta suma perkeliama į kitus finansinius metus. Privilegijuotųjų akcijų su nekaupiamuoju dividendu savininkams neišmokėta suma į kitus finansinius metus neperkeliama.
11. Jeigu bendrovėje paskirti dividendai už trumpesnį negu finansiniai metai laikotarpį, iš dividendams skirtos sumos pirmiausia turi būti išmokama privilegijuotųjų akcijų su kaupiamuoju dividendu savininkams už praėjusius finansinius metus ir už tų pačių finansinių metų trumpesnį negu finansiniai metai laikotarpį neišmokėta suma.
12. Jeigu per 2 finansinius metus iš eilės bendrovė neskiria privilegijuotųjų akcijų su kaupiamuoju dividendu be balso teisės savininkams viso nustatyto dividendo, šios akcijos įgyja balso teisę iki tų finansinių metų, kuriais visiškai atsiskaityta su šių akcijų savininkais, pabaigos.

OLDER EDITION (2022-11-30) of the cited article:
42 straipsnis. Paprastosios ir privilegijuotosios akcijos
1. Paprastosios akcijos sudaro pagrindinę bendrovės akcijų dalį. Privilegijuotosios akcijos gali sudaryti ne didesnę kaip 1/3 įstatinio kapitalo dalį. Visų paprastųjų akcijų nominalios vertės turi būti vienodos.
2. Visos paprastosios akcijos suteikia balso teisę. Paprastųjų akcijų savininkų teisė į dividendą įgyvendinama tik po to, kai yra įgyvendintos atitinkamos privilegijuotųjų akcijų savininkų turtinės teisės.
3. Tik paprastųjų akcijų savininkai turi teisę gauti naujų akcijų, kurios išleidžiamos, kai iš bendrovės nepaskirstytojo pelno ar sudarytų iš paskirstytojo pelno rezervų šio Įstatymo nustatyta tvarka didinamas įstatinis kapitalas. Jeigu įstatinis kapitalas didinamas iš akcijų priedų ar perkainojimo rezervo, privilegijuotųjų ir paprastųjų akcijų savininkai turi lygias teises gauti naujų akcijų.
4. Bendrovės paprastosios akcijos negali būti konvertuojamos į privilegijuotąsias akcijas. Bendrovei neleidžiama įstatuose ar akcijų pasirašymo sutartyje nustatyti dividendo dydį paprastųjų akcijų savininkams.
5. Bendrovės privilegijuotosios akcijos gali būti konvertuotos į paprastąsias akcijas visuotinio akcininkų susirinkimo sprendimu, jei galimybė jas konvertuoti yra nustatyta bendrovės įstatuose ir jei kvalifikuota balsų dauguma šiam sprendimui balsuodami atskirai pritaria kiekvienos klasės akcijų savininkai. Konvertuodama privilegijuotąsias su kaupiamuoju dividendu akcijas į paprastąsias, bendrovė turi visiškai atsiskaityti su privilegijuotųjų akcijų savininkais arba įsipareigoti įsiskolinimą padengti ne vėliau kaip iki kitų finansinių metų pabaigos.
6. Bendrovės, kuri išleidžia privilegijuotąsias akcijas, įstatuose turi būti nustatytas konkretus (nekintamas) privilegijuotųjų akcijų dividendo dydis procentais, skaičiuojant nuo akcijos nominalios vertės.
7. Privilegijuotosios akcijos gali būti su kaupiamuoju arba su nekaupiamuoju dividendu, su balso teise ar be balso teisės. Tai nustatoma bendrovės įstatuose nurodant akcijų klases.
8. Privilegijuotųjų akcijų su kaupiamuoju dividendu savininkui garantuojama teisė į šiose akcijose nurodyto dydžio dividendą.
9. Jeigu dividendams skirtos paskirstytinojo pelno dalies nepakanka visam nustatytam dividendui privilegijuotųjų akcijų savininkams išmokėti, jiems išmokama proporcingai sumažinta suma. Privilegijuotųjų akcijų su kaupiamuoju dividendu savininkams neišmokėta suma perkeliama į kitus finansinius metus. Privilegijuotųjų akcijų su nekaupiamuoju dividendu savininkams neišmokėta suma į kitus finansinius metus neperkeliama.
10. Jeigu bendrovėje paskirti dividendai už trumpesnį negu finansiniai metai laikotarpį, iš dividendams skirtos sumos pirmiausia turi būti išmokama privilegijuotųjų akcijų su kaupiamuoju dividendu savininkams už praėjusius finansinius metus ir už tų pačių finansinių metų trumpesnį negu finansiniai metai laikotarpį neišmokėta suma.
11. Jeigu per 2 finansinius metus iš eilės bendrovė neskiria privilegijuotųjų akcijų su kaupiamuoju dividendu be balso teisės savininkams viso nustatyto dividendo, šios akcijos įgyja balso teisę iki tų finansinių metų, kuriais visiškai atsiskaityta su šių akcijų savininkais, pabaigos.

OLDER EDITION (2022-11-30) of the citing provision (15 str. 1 d. 3 p.):
1. Akcininkai turi šias turtines teises:
1) gauti bendrovės pelno dalį (dividendą);
2) gauti bendrovės lėšų, kai bendrovės įstatinis kapitalas mažinamas siekiant akcininkams išmokėti bendrovės lėšų;
3) neatlygintinai gauti akcijų, kai įstatinis kapitalas didinamas iš bendrovės lėšų, išskyrus šio Įstatymo 42 straipsnio 4 dalyje nustatytą išimtį, ir šio Įstatymo 47^1 straipsnyje nustatytu atveju;
4) pirmumo teise įsigyti bendrovės išleidžiamų akcijų ar konvertuojamųjų obligacijų, išskyrus atvejį, kai visuotinis akcininkų susirinkimas šio Įstatymo nustatyta tvarka nusprendžia pirmumo teisę visiems akcininkams atšaukti;
5) įstatymų nustatytais būdais skolinti bendrovei, tačiau bendrovė, skolindamasi iš savo akcininkų, neturi teisės įkeisti akcininkams savo turto. Bendrovei skolinantis iš akcininko, palūkanos negali viršyti paskolos davėjo gyvenamojoje ar verslo vietoje esančių komercinių bankų vidutinės palūkanų normos, galiojusios paskolos sutarties sudarymo momentu. Tokiu atveju bendrovei ir akcininkams draudžiama susitarti dėl didesnių palūkanų dydžio;
6) gauti likviduojamos bendrovės turto dalį;
7) kitas šio ir kitų įstatymų nustatytas turtines teises.

### 0dfc8e7deadf
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „42 straipsnio 4 dalyje“ veda į  akcinių bendrovių įstatymas 42 str. 4 d., bet tekstas, kuris ten buvo 2022-11-30 redakcijoje, dabar yra 42 str. 5 d.
Reference: „42 straipsnio 4 dalyje“ at 15 str. 1 d. 3 p.

---

## Lietuvos Respublikos įstatymas dėl Europos Sąjungos duomenų akto įgyvendinimo
Citing article, whole:
27 straipsnis. Įstatymo įsigaliojimas ir įgyvendinimas
1. Šis įstatymas, išskyrus šio straipsnio 4 dalį, įsigalioja 2026 m. rugpjūčio 1 d.
2. 2027 m. sausio 1 d. netenka galios šio įstatymo 21 straipsnio 7 dalis.
3. 2027 m. lapkričio 1 d. įsigalioja tokia šio įstatymo 24 straipsnio redakcija:
„24 straipsnis. Sprendimo sertifikuoti subjektą galiojimo panaikinimas
1. Sprendimo sertifikuoti subjektą galiojimas panaikinamas šiais atvejais:
1) jeigu sprendimo sertifikuoti subjektą galiojimas yra sustabdytas ir ginčų sprendimo įstaiga iki šio įstatymo 22 straipsnio 4 dalyje nustatyto termino nepateikia kompetentingai institucijai atitikties Reglamento (ES) 2023/2854 10 straipsnio 5 dalyje nustatytoms sąlygoms patvirtinančių dokumentų ir (arba) kitos informacijos;
2) ginčų sprendimo įstaigos prašymu.
>>> 2. Kompetentinga institucija sprendimą panaikinti sprendimo sertifikuoti subjektą galiojimą priima šio straipsnio 1 dalies 1 punkte nurodytu atveju ne vėliau kaip per 5 darbo dienas nuo sprendimo sertifikuoti subjektą galiojimo sustabdymo termino pabaigos ir ne vėliau kaip per 5 darbo dienas nuo šio straipsnio [[1 dalies 2 punkte]] nurodyto prašymo gavimo dienos.
3. Ginčų sprendimo įstaiga, kurios atžvilgiu sprendimo sertifikuoti subjektą galiojimas panaikintas, privalo ne vėliau kaip per 10 darbo dienų nuo šio straipsnio 2 dalyje nurodyto sprendimo priėmimo dienos raštu informuoti pradėtų ir nebaigtų nagrinėti ginčų šalis apie sprendimo sertifikuoti subjektą galiojimo panaikinimą ir apie galimas kitas ginčo šalių teisių gynimo priemones.
4. Kompetentinga institucija apie šio straipsnio 2 dalyje nurodytą sprendimą ne vėliau kaip per 3 darbo dienas nuo jo priėmimo dienos raštu informuoja:
1) ginčų sprendimo įstaigą, kurios atžvilgiu sprendimo sertifikuoti subjektą galiojimas panaikintas;
2) Ekonomikos ir inovacijų ministeriją, kuri šią informaciją perduoda Europos Komisijai.“
4. Kompetentinga institucija iki 2026 m. liepos 31 d. priima šio įstatymo įgyvendinamuosius teisės aktus.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
Respublikos Prezidentas Gitanas Nausėda
Lietuvos Respublikos įstatymo „Dėl Europos Sąjungos Duomenų akto įgyvendinimo“
priedas
ĮGYVENDINAMI EUROPOS SĄJUNGOS TEISĖS AKTAI
2023 m. gruodžio 13 d. Europos Parlamento ir Tarybos reglamentas (ES) 2023/2854 dėl suderintų sąžiningos prieigos prie duomenų ir jų naudojimo taisyklių, kuriuo iš dalies keičiamas Reglamentas (ES) 2017/2394 ir Direktyva (ES) 2020/1828 (Duomenų aktas).
___________________

Cited place: in the same article, shown above.

### abe0cf63863d
Tool says: the cited place does not exist in the same law.
Details: „1 dalies 2 punkte“ → Lietuvos Respublikos įstatymas dėl Europos Sąjungos duomenų akto įgyvendinimo 27 str. 1 d. 2 p.
Reference: „1 dalies 2 punkte“ at 27 str. 3 d.

---

## Lietuvos Respublikos įstatymas dėl Europos Sąjungos valstybių narių sprendimų baudžiamosiose bylose tarpusavio pripažinimo ir vykdymo
Citing article, whole:
9 straipsnis. Laisvės atėmimo bausmės suderinimas su Lietuvos Respublikos baudžiamaisiais įstatymais
1. Teismas, nusprendęs pripažinti sprendimą dėl laisvės atėmimo bausmės, ta pačia nutartimi suderina kitos Europos Sąjungos valstybės narės paskirtą laisvės atėmimo bausmę ar kitą priemonę su Lietuvos Respublikos baudžiamajame kodekse numatytomis bausmėmis ar kitomis priemonėmis.
2. Suderintos bausmės ar kitos priemonės trukmė turi kuo labiau atitikti kitos Europos Sąjungos valstybės narės paskirtą bausmę ar priemonę ir negali būti pakeista bauda ar kita turtinio pobūdžio bausme ar priemone.
3. Suderintos bausmės ar kitos priemonės trukmė gali būti sutrumpinta tik tuo atveju ir tik tiek, kiek ji viršija maksimalią bausmės ar kitos priemonės trukmę, kuri gali būti paskirta pagal Lietuvos Respublikos baudžiamuosius įstatymus už atitinkamą nusikalstamą veiką.
4. Suderinta bausmė ar kita priemonė negali būti griežtesnės negu kitos Europos Sąjungos valstybės narės teismo skirta bausmė ar kita priemonė.
>>> 5. Jeigu nuteistajam skiriama terminuoto laisvės atėmimo bausmė, teismas, vadovaudamasis Lietuvos Respublikos baudžiamojo kodekso [[50 straipsnio 3 dalimi]], parenka bausmės atlikimo vietą.
5 dalies redakcija nuo 2023-01-01:
5. Neteko galios 2023-01-01.
6. Teismas privalo įskaityti į bausmę ar į kitą priemonę visą kitoje Europos Sąjungos valstybėje narėje atliktos bausmės ar kitos priemonės laiką ir visą kardomojo kalinimo laiką, kurį nuteistasis buvo sulaikytas ir suimtas kitoje Europos Sąjungos valstybėje narėje ar Lietuvos Respublikoje tol, kol buvo sprendžiamas klausimas dėl sprendimo dėl laisvės atėmimo bausmės perėmimo vykdyti Lietuvos Respublikoje.
7. Jeigu nuteistajam Lietuvos Respublikos teismo įsiteisėjusiu apkaltinamuoju nuosprendžiu už kitą nusikalstamą veiką paskirta terminuoto laisvės atėmimo bausmė arba laisvės atėmimas iki gyvos galvos, teismas, vadovaudamasis Lietuvos Respublikos baudžiamojo kodekso nuostatomis ir atsižvelgdamas į šio įstatymo 15 straipsnio nuostatas, išsprendžia klausimą dėl paskirtų bausmių subendrinimo.

Cited law (Baudžiamasis kodeksas), 50 straipsnis today:
50 straipsnis. Terminuotas laisvės atėmimas
1. Terminuotą laisvės atėmimą teismas skiria šio kodekso specialiojoje dalyje numatytais atvejais. Bausmės terminas skaičiuojamas metais, mėnesiais ir dienomis.
2. Terminuoto laisvės atėmimo bausmė gali būti skiriama nuo trijų mėnesių iki dvidešimties metų. Jeigu skiriama bausmė pagal šio kodekso 64 straipsnį, kai neatlikus bausmės padaromas naujas nusikaltimas, gali būti paskirta iki dvidešimt penkerių metų laisvės atėmimo bausmė.
3. Neteko galios 2020-07-01.

### 7c26d93423cd
Tool says: the cited place of another law has been repealed.
Details: „50 straipsnio 3 dalimi“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas 50 str. 3 d.
Reference: „50 straipsnio 3 dalimi“ at 9 str. 5 d.

---

## Lietuvos Respublikos akcinės bendrovės "Alytaus tekstilė" akcijų įsigijimo įstatymas
Citing article, whole:
4 straipsnis. Įstatymo įgyvendinimo tvarka
1. Sprendimą dėl akcinės bendrovės „Alytaus tekstilė“ akcijų pirkimo-pardavimo sutarčių, nurodytų šio Įstatymo 3 straipsnio 1 dalyje, sudarymo priima Vyriausybė. Vyriausybei pritarus šių sutarčių projektams, jas su fiziniais ir (ar) privačiais juridiniais asmenimis pasirašo valstybės įmonė Valstybės turto fondas.
>>> 2. Lėšos akcinės bendrovės „Alytaus tekstilė“ akcijoms įsigyti bei privalomam oficialiam pasiūlymui pagal Lietuvos Respublikos vertybinių popierių rinkos įstatymą įgyvendinti naudojamos iš asignavimų, skirtų Ūkio ministerijai pagal Lietuvos Respublikos 2003 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymą.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS ROLANDAS PAKSAS
______________

### 3577a4fb02dc
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2007-02-08: Lietuvos Respublikos vertybinių popierių rinkos įstatymas
Register: the cited law is not in force since 2007-02-08.

---

## Lietuvos Respublikos kriptoturto rinkų įstatymas
Citing article, whole:
8 straipsnis. Auditoriaus ir audito įmonės, atliekančių su turtu susietų žetonų emitento ar kriptoturto paslaugų teikėjo finansinių ataskaitų auditą, pareigos
1. Auditorius ar audito įmonė, atlikę su turtu susietų žetonų emitento ar kriptoturto paslaugų teikėjo finansinių ataskaitų auditą, privalo priežiūros institucijai ne vėliau kaip per 3 darbo dienas nuo informacijos paaiškėjimo momento raštu pranešti apie aplinkybes ar faktus, kurie gali:
1) pagrįsti galimą licencijų, leidimų išdavimo sąlygų ar bendrovių veiklos reikalavimų, nustatytų Reglamente (ES) 2023/1114 ir šiame įstatyme, pažeidimą arba
2) pakenkti bendrovei nenutrūkstamai vykdyti savo veiklą, arba
3) sudaryti pagrindą atsisakyti pareikšti nuomonę dėl finansinių ataskaitų ar formuoti sąlyginę nuomonę.
>>> 2. Auditorius ar audito įmonė taip pat privalo priežiūros institucijai pranešti apie šio straipsnio 1 dalyje nurodytus faktus ir aplinkybes, kurie paaiškėja atliekant įmonės, kurią sieja glaudūs ryšiai su su turtu susietų žetonų emitentu ar kriptoturto paslaugų teikėju, finansinių ataskaitų auditą.
3. Šio straipsnio 1 ir 2 dalyse nurodytas priežiūros institucijos informavimas nelaikomas teisės aktuose ar sutartyje numatyto draudimo atskleisti konfidencialią informaciją pažeidimu, todėl nesukelia auditoriui ar audito įmonei jokių neigiamų pasekmių.

### x00456d4f897
Tool says: the same word twice.
Details: pasikartojantis žodis ar neįmanoma data | word: su

---

## Lietuvos Respublikos akcinių bendrovių įstatymas
Citing article, whole:
19 straipsnis. Visuotinis akcininkų susirinkimas
1. Visuotinis akcininkų susirinkimas yra aukščiausias bendrovės valdymo organas. Bendrovės visuotiniame akcininkų susirinkime turi teisę dalyvauti visi jos akcininkai, nesvarbu, kiek ir kokios klasės akcijų jie turi. Dalyvauti visuotiniame akcininkų susirinkime su patariamojo balso teise gali valdybos ir stebėtojų tarybos nariai bei administracijos vadovas, jeigu jie ir nėra akcininkai.
2. Akcinės bendrovės akcininkai gali dalyvauti visuotiniuose akcininkų susirinkimuose pateikę išrašus iš savo vertybinių popierių sąskaitų apie jiems nuosavybės teise priklausančias akcijas. Vertybinių popierių sąskaitas turi teisę tvarkyti finansų maklerio įmonės ir kiti įstatymų nustatyti ūkio subjektai (toliau – finansų maklerio įmonės).
3. Tik visuotinis akcininkų susirinkimas turi teisę:
1) keisti ir papildyti bendrovės įstatus (išskyrus šio įstatymo 30 straipsnio ketvirtojoje dalyje numatytą atvejį);
2) rinkti auditorių, revizorių, stebėtojų tarybos narius, jeigu stebėtojų taryba nesudaroma, – valdybos narius, o jeigu nesudaroma nei stebėtojų taryba, nei valdyba, – rinkti administracijos vadovą;
3) atšaukti visuotinio akcininkų susirinkimo išrinktus stebėtojų tarybos ir valdybos narius, revizorių (auditorių), administracijos vadovą. Jei bendrovė dirba nuostolingai, visuotinis akcininkų susirinkimas privalo svarstyti, ar stebėtojų tarybos, valdybos nariai arba administracijos vadovas (kai nėra sudaryta valdyba ir stebėtojų taryba) tinka eiti pareigas;
4) nustatyti revizoriaus atlyginimą bei audito paslaugų apmokėjimo sąlygas, metines išmokas (tantjemas) iš grynojo pelno valdybos ir stebėtojų tarybos nariams atsižvelgiant į šio įstatymo 47 straipsnio ketvirtosios dalies ir 48 straipsnio nuostatas;
5) tvirtinti metinės finansinės atskaitomybės dokumentus, valdybos (jei ji nėra sudaryta, – administracijos vadovo) ataskaitą apie bendrovės veiklą;
6) padidinti įstatinį kapitalą – nustatyti naujai išleidžiamų akcijų klasę, skaičių ir minimalią emisijos kainą arba sumažinti įstatinį kapitalą (išskyrus šio įstatymo 30 straipsnio ketvirtojoje dalyje numatytą atvejį), keisti vienos klasės ar rūšies akcijas į kitos, priimti sprendimą išleisti konvertuojamas obligacijas;
7) likviduoti arba reorganizuoti bendrovę;
8) skirti ekspertą (ekspertų grupę) bendrovės steigimui ir jos reikalų tvarkymui patikrinti;
9) tvirtinti nepiniginių (turtinių) įnašų įvertinimus;
10) nesuteikti visiems akcininkams pirmumo teisės įsigyti bendrovės išleidžiamų akcijų konkrečiai akcijų emisijai;
11) priimti nutarimą dėl pelno paskirstymo, išskyrus 48 straipsnio septintojoje dalyje numatytą atvejį;
12) priimti nutarimą dėl dalies bendrovės turto perdavimo už įsiskolinimus valstybės, savivaldybių ar valstybinio socialinio draudimo fondo biudžetams.
4. Visuotiniame akcininkų susirinkime dalyvaujantys akcininkai (jų įgaliotiniai) registruojami pasirašytinai registravimo sąraše. Registravimo sąraše turi būti nurodytas kiekvieno dalyvio turimų balsų skaičius. Šį sąrašą pasirašo susirinkimo pirmininkas ir sekretorius.
>>> 5. Visuotinio akcininkų susirinkimo protokolą ne vėliau kaip per 3 darbo dienas pasirašo susirinkimo pirmininkas, sekretorius ir nors vienas susirinkimo įgaliotas akcininkas. Akcininkai, visuotiniame akcininkų susirinkime turintys ne mažiau kaip 1/20 balsų, turi teisę paskirti savo atstovą visuotinio akcininkų susirinkimo protokolui pasirašyti. Tam jie turi pateikti susirinkimo pirmininkui akcininkų pasirašytą pareiškimą. Įgaliotas (paskirtas) pasirašyti protokolą asmuo turi teisę raštu pateikti savo pastabas ar nuomonę dėl protokole išdėstytų faktų. Ginčai dėl visuotinių akcininkų susirinkimų protokolų arba protokolo dalių negaliojimo sprendžiami teisme. Prie visuotinio akcininkų susirinkimo protokolo turi būti pridedamas susirinkime dalyvavusių akcininkų sąrašas, įgaliojimai ir iš anksto raštu balsavusių akcininkų biuleteniai bei dokumentai, įrodantys, kad akcininkai yra informuoti apie visuotinio akcininkų susirinkimo sušaukimą. Visuotinio akcininkų susirinkimo, kuriame buvo priimti sprendimai, keičiantys Lietuvos Respublikos įmonių rejestro duomenis apie bendrovę, protokolas (nuorašas) su priedais per 15 dienų nuo šio susirinkimo turi būti pateikiamas Lietuvos Respublikos įmonių rejestro tvarkytojui. Visuotinių akcininkų susirinkimų protokolai yra oficialūs dokumentai, saugomi ir tvarkomi Archyvų įstatymo nustatyta tvarka. Šių protokolų klastojimas baudžiamas įstatymų nustatyta tvarka.

### 61a33357918f
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 1995-12-30: Lietuvos Respublikos archyvų įstatymas
Register: the cited law is not in force since 1995-12-30.

---

## Lietuvos Respublikos akcinių bendrovių įstatymas
Citing article, whole:
10 straipsnis. Bendrovės reorganizavimas
1. Reorganizavimas – tai bendrovės kaip juridinio asmens pertvarkymas be likvidavimo procedūros. Reorganizuotų bendrovių visų teisių ir prievolių perėmėjai yra reorganizuojant įsteigtos naujos ir po reorganizavimo tęsiančios veiklą bendrovės.
2. Bendrovės gali būti reorganizuojamos šiais būdais:
1) jungiant bendroves;
2) skaidant bendroves;
3) keičiant bendrovės rūšį ar statusą.
3. Reorganizavimas bendrovių jungimo būdu galimas:
1) prie bendrovės, kuri tęsia veiklą, prijungiant kitas (vieną ar kelias) bendroves, kurios kaip juridiniai asmenys baigia veiklą;
2) iš bendrovių, kurios kaip juridiniai asmenys baigia veiklą, įsteigiant naują bendrovę.
4. Reorganizavimas bendrovių skaidymo būdu galimas:
1) bendrovę, kuri baigia veiklą, išdalijant kitoms bendrovėms, kurios tęsia veiklą;
2) iš bendrovės, kuri baigia veiklą, steigiant naujas bendroves;
3) Neteko galios nuo 1998-04-17
5. Kai keičiama bendrovės rūšis, ji gali būti reorganizuojama:
1) iš uždarosios akcinės bendrovės į akcinę bendrovę – įregistruojant akcijas Vertybinių popierių komisijoje;
2) iš akcinės bendrovės į uždarąją akcinę bendrovę - panaikinant akcijų emisijos įregistravimą Vertybinių popierių komisijoje.
6. Reorganizavimas keičiant bendrovės statusą – tai bendrovės specialios paskirties statuso panaikinimas keičiant jos įstatus.
7. Reorganizuojamos bendrovės turi parengti reorganizavimo projektą, kuriame turi būti nurodyta:
1) kiekvienos reorganizuojamos bendrovės pavadinimas, rūšis, buveinė;
2) kiekvienos reorganizuojamos bendrovės turto įvertinimas, atliktas Vyriausybės nustatyta tvarka;
3) prievolių, įskaitant nesumokėtas į valstybinio socialinio draudimo fondo biudžetą, taip pat mokesčio administratoriaus pareigūnų ir kitų valstybės institucijų priskaičiuotas sumas, tarp jų baudas ir delspinigius, iki reorganizuojamos įmonės išregistravimo įstatymų nustatyta tvarka, perėmimas ir perėmimo terminai;
4) bendrovių, kurios susijusios su reorganizavimu, akcininkų ir jų akcijų skirstymo po reorganizavimo veiksiančioms bendrovėms kriterijai ir taisyklės. Jeigu akcininkų akcijos skirstomos veiksiančioms po reorganizavimo bendrovėms neproporcingai jų įstatiniam kapitalui, projekte turi būti nustatyta tvarka, sudaranti galimybę kiekvienam akcininkui pasirinkti bendroves, kuriose jis nori turėti akcijų. Jei iki bendrovės reorganizavimo valstybei ar savivaldybei nuosavybės teise priklausė akcijų, suteikiančių 2/3 visų balsų arba daugiau kaip 1/2 ar 1/3 visų balsų, tai bendrovę reorganizavus šio straipsnio ketvirtosios dalies 2 punkte nurodytu būdu, visose naujai įsteigtose bendrovėse valstybei ar savivaldybei nuosavybės teise turi priklausyti akcijų, suteikiančių atitinkamai ne mažiau kaip 2/3 visų balsų ar daugiau kaip 1/2 ar 1/3 visų balsų;
5) turimų akcijų keitimo į naujas, atkreipiant dėmesį į jų kainos skirtumą, santykis, naujų akcijų skaičius pagal klases bei jų nominali vertė;
6) akcininkų turimų ir gaunamų po reorganizavimo akcijų kainos skirtumas, išmokamas pinigais. Išmokos pinigais negali būti didesnės kaip 10 procentų akcijų nominalios vertės;
7) naujų akcijų išdavimo tvarka ir terminai;
8) turtinės ir neturtinės akcininkų ir kitų vertybinių popierių savininkų teisės po bendrovės reorganizavimo, jų įgijimo terminai;
9) po reorganizavimo veiksiančių bendrovių laukiami ūkinės veiklos rodikliai;
10) teisės, reorganizavimo laikotarpiu suteikiamos bendrovių valdymo organams, revizoriams ir ekspertams.
8. Kartu su reorganizavimo projektu turi būti parengti kiekvienos po reorganizavimo veiksiančios bendrovės įstatai.
9. Kiekvienos reorganizuojamos bendrovės valdyba parašo išsamų reorganizavimo projekto vertinimą, taip pat skiria vieną ar daugiau ekspertų reorganizavimo projektų ekspertizei. Ekspertai turi teisę gauti iš reorganizuojamų bendrovių bet kokią su tuo susijusią informaciją. Ekspertizės aktą, kuriame privalo būti išvados dėl turto įvertinimo, kreditavimo sąlygų ir akcijų kainos pasikeitimo, ekspertai pateikia valdybai raštu iki visuotinio akcininkų susirinkimo paskelbimo. Bendrovę reorganizuojant šio straipsnio antrosios dalies 3 punkte nurodytu būdu, turto įvertinimas reorganizavimo projekte ir projekto ekspertizė nėra privalomi, jeigu to nereikalauja akcininkai paprasta balsų dauguma.
9. Apie numatomą reorganizavimą kiekviena bendrovė privalo viešai paskelbti ir kiekvienam kreditoriui pranešti raštu ne vėliau kaip prieš 30 dienų iki visuotinio akcininkų susirinkimo, kurio darbotvarkėje numatyta svarstyti jos reorganizavimą. Kiekvienas akcininkas turi teisę per tą laikotarpį susipažinti su reorganizavimo projektu, jo vertinimais, reorganizuojamų įmonių veiklos rodikliais ir ekspertizės aktais bei kopijuoti šiuos dokumentus.
11. Priimti nutarimą reorganizuoti bendrovę ir kartu patvirtinti reorganizavimo projektą bei parengtus įstatus gali dalyvaujantys visuotiniame akcininkų susirinkime akcininkai ne mažiau kaip 2/3 kiekvienos klasės akcijų balsų. Patvirtintas reorganizavimo projektas ir jį patvirtinusio visuotinio akcininkų susirinkimo protokolas turi būti perduoti Lietuvos Respublikos įmonių rejestro tvarkytojui ne vėliau kaip per 15 dienų nuo susirinkimo, patvirtinusio projektą, dienos. Gavusių paskolas, laidavimus ar garantijas bendrovių, išskyrus bankus, visuotiniai akcininkų susirinkimai neturi teisės priimti sprendimų dėl bendrovių reorganizavimo, jei nėra gauti visų paskolas, laidavimus ar garantijas suteikusių subjektų ar jų įgaliotų atstovų raštiški sutikimai. Paskolą, laidavimą ar garantiją suteikęs ūkio subjektas sutikimą ar prieštaravimą dėl bendrovės reorganizavimo turi pateikti ne vėliau kaip per 30 dienų nuo pranešimo apie bendrovės reorganizavimą gavimo.
12. Bendrovė, kuriai iškelta bankroto byla arba kuriai taikoma neteisminė bankroto procedūra, gali būti reorganizuojama Lietuvos Respublikos įmonių bankroto įstatymo nustatyta tvarka.
13. Apie bendrovės reorganizavimą viešai skelbiama tris kartus su ne mažesniu kaip 2 mėnesių intervalu arba kiekvienam akcininkui ir kreditoriui pranešama raštu. Bendrovė privalo suteikti papildomas savo prievolių įvykdymo garantijas kiekvienam to pareikalavusiam kreditoriui.
14. Po reorganizavimo veikiančių bendrovių įstatai registruojami po pirmojo visuotinio akcininkų susirinkimo. Reorganizuojamų įmonių registravimą reglamentuoja Įmonių rejestro įstatymas. Bendrovės ar jos įstatų registravimui po reorganizavimo vietoj steigimo sutarties pateikiamas visuotinio akcininkų susirinkimo, patvirtinusio reorganizavimo projektą, protokolas.

### 1b4848496f9b
Tool says: two units in force carry the same number.
Details: level: part; number(s) printed twice: ['9']

---

## Lietuvos Respublikos aplinkos apsaugos įstatymas
Citing article, whole:
13^1^ straipsnis. Lietuvos Respublikos upių, ežerų ir tvenkinių kadastras
1. Lietuvos Respublikos upių, ežerų ir tvenkinių kadastras yra valstybės kadastras.
>>> 2. Lietuvos Respublikos upių, ežerų ir tvenkinių kadastras steigiamas, reorganizuojamas ir likviduojamas Lietuvos Respublikos valstybės registrų įstatymo ir Lietuvos Respublikos Vyriausybės nustatyta tvarka. Lietuvos Respublikos upių, ežerų ir tvenkinių kadastrą tvarko vadovaujančioji kadastro tvarkymo įstaiga – Lietuvos Respublikos aplinkos ministerija ir kadastro tvarkymo įstaiga – Aplinkos apsaugos agentūra.
3. Lietuvos Respublikos upių, ežerų ir tvenkinių kadastre Lietuvos Respublikos Vyriausybės nustatyta tvarka registruojami šie paviršiniai vandens telkiniai:
1) upės, kurių ilgis ne mažesnis kaip 3 kilometrai arba baseino plotas ne mažesnis kaip 5 kvadratiniai kilometrai;
2) ežerai ir tvenkiniai, kurių vandens paviršiaus plotas ne mažesnis kaip 0,5 hektaro;
3) upės, ežerai, tvenkiniai, kanalai ir dirbtiniai nepratekami paviršiniai vandens telkiniai, priskirti valstybinės reikšmės vidaus vandens telkiniams arba kuriuose vykdomas valstybinis aplinkos monitoringas;
4) paviršiniai vandens telkiniai, jungiantys Lietuvos Respublikos upių, ežerų ir tvenkinių kadastro objektus, nurodytus šios dalies 1–3 punktuose.
Įstatymas papildytas straipsniu:

### 9f40e9bcf5ce
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2012-01-01: Lietuvos Respublikos valstybės registrų įstatymas
Register: the cited law is not in force since 2012-01-01.

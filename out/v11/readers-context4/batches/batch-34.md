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

## LIETUVOS RESPUBLIKOS ELEKTROS ENERGETIKOS ĮSTATYMO NR. VIII-1881 2, 6, 7, 9, 16, 17, 21^1, 22, 22^1, 31, 35, 39, 39^1, 40^1, 41^1, 46, 46^2, 46^3, 47, 48, 48^2,
Citing article, whole:
21 straipsnis. 48 straipsnio pakeitimas
1. Pakeisti 48 straipsnio 7 dalį ir ją išdėstyti taip:
>>> „7. Išmaniosios apskaitos sistemos diegiamos vadovaujantis skirstomųjų tinklų operatoriaus parengtu planu laikotarpiui iki 10 metų dviem etapais. Pirmuoju etapu per išmaniųjų apskaitos sistemų ilgalaikių sąnaudų ir numatomos naudos rinkai ir atskiriems vartotojams ekonominiame vertinime numatytą laikotarpį išmaniosios apskaitos sistemos diegiamos vartotojų grupėms, atitinkančioms šiame vertinime nurodytus kriterijus, įskaitant kriterijus, susijusius su elektros energijos suvartojimu. Antruoju etapu išmaniosios apskaitos sistemos diegiamos likusiems vartotojams pagal skirstomųjų tinklų operatoriaus nustatytą planą, atitinkantį išmaniųjų apskaitos sistemų ilgalaikių sąnaudų ir numatomos naudos rinkai ir atskiriems vartotojams ekonominį vertinimą. Skirstomųjų tinklų operatorius savo interneto svetainėje paskelbia tvarkos aprašą, pagal kurį vartotojai gali susipažinti su išmaniųjų apskaitos sistemų diegimo planu, ir informaciją apie išmaniųjų apskaitos sistemų diegimo etapų pradžią ir pabaigą. Prieš įdiegiant išmaniąją apskaitos sistemą arba jos įrengimo metu skirstomųjų tinklų operatorius vartotojams teikia informaciją apie visas išmaniosios apskaitos sistemos galimybes, susijusias su išmaniojo apskaitos prietaiso rodmenų valdymu ir energijos vartojimo stebėjimu. Tarybai patvirtinus teigiamus išmaniųjų apskaitos sistemų ilgalaikių sąnaudų ir numatomos naudos rinkai ir atskiriems vartotojams ekonominio vertinimo rezultatus, išmaniosios apskaitos sistemos turi būti įdiegtos bent 80 procentų vartotojų per 7 metus po šio vertinimo atlikimo arba ne vėliau kaip iki 2024 m. gruodžio 31 d., jeigu išmaniosios apskaitos sistemos pradėtos diegti iki 2019 m. liepos 4 d.“
2. Pakeisti 48 straipsnio 8 dalį ir ją išdėstyti taip:
„8. Pirmuoju ir antruoju etapais išmaniosios apskaitos sistemos diegiamos be atskiro vartotojo sutikimo. Skirstomųjų tinklų operatoriui pabaigus išmaniųjų apskaitos sistemų diegimo pirmąjį etapą, vartotojas įgyja teisę prašyti įdiegti išmaniąją apskaitos sistemą anksčiau, negu nustoja galioti vartotojo apskaitos prietaiso, kuris nėra išmanusis apskaitos prietaisas, teisinis metrologinis patvirtinimas, tokiam vartotojui padengus Tarybos nustatytą išlaidų, susijusių su išmaniosios apskaitos sistemos diegimu, dalį, kuri negali būti mažesnė kaip 50 procentų, arba nemokamai, kai tokį prašymą pateikia pažeidžiamas vartotojas. Skirstomųjų tinklų operatorius užtikrina, kad išmanioji apskaitos sistema būtų įdiegiama per protingą terminą, ne ilgesnį kaip 4 mėnesiai nuo vartotojo prašymo gavimo dienos.“
3. Pripažinti netekusia galios 48 straipsnio 9 dalį.

### xe0101be0ccd
Tool says: a time limit has passed.
Details: terminas 2024-12-31 ankstesnis už priėmimo datą 2025-11-13 | limit: 2024-12-31, adopted: 2025-11-13
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ELEKTROS ENERGETIKOS ĮSTATYMO NR. VIII-1881 2, 6, 7, 9, 16, 17, 21^1, 22, 22^1, 31, 35, 39, 39^1, 40^1, 41^1, 46, 46^2, 46^3, 47, 48, 48^2, 48^3, 48^4, 51, 52, 52^1, 61, 61^1, 61^

### x15c98143c25
Tool says: a time limit has passed.
Details: terminas 2019-07-04 ankstesnis už priėmimo datą 2025-11-13 | limit: 2019-07-04, adopted: 2025-11-13
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ELEKTROS ENERGETIKOS ĮSTATYMO NR. VIII-1881 2, 6, 7, 9, 16, 17, 21^1, 22, 22^1, 31, 35, 39, 39^1, 40^1, 41^1, 46, 46^2, 46^3, 47, 48, 48^2, 48^3, 48^4, 51, 52, 52^1, 61, 61^1, 61^

---

## LIETUVOS RESPUBLIKOS REGLAMENTUOJAMŲ PROFESINIŲ KVALIFIKACIJŲ PRIPAŽINIMO ĮSTATYMAS 2008 m. balandžio 3 d. Nr. X-1478 Vilnius
Citing article, whole:
33 straipsnis. Gydytojų odontologų specialistų rengimas
1. Į gydytojų odontologų specialistų studijas priimami asmenys, baigę šio įstatymo 32 straipsnio 2 dalyje nurodytą pagrindinį gydytojų odontologų rengimą arba turintys šio įstatymo 21 ir 35 straipsniuose nurodytus dokumentus.
2. Gydytojų odontologų specialistų rengimą sudaro teorinis ir praktinis rengimas universiteto centre, gydymo mokymo ir tyrimų centre arba kompetentingos institucijos patvirtintoje sveikatos priežiūros įstaigoje.
3. Gydytojų odontologų specialistų rengimo pagal nuolatinę studijų formą trukmė turi būti ne trumpesnė kaip treji metai ir jas turi prižiūrėti kompetentingos institucijos ar įstaigos. Į gydytojų odontologų specialistų rengimą įeina rengiamo gydytojo odontologo asmeninis dalyvavimas atitinkamos institucijos veikloje ir atsakomybė už suteiktas paslaugas.
4. Lietuvos Respublikos kompetentinga institucija išduoda gydytojo odontologo specialisto formalios kvalifikacijos įrodymą asmenims, turintiems šio įstatymo 3 priedo 3.3.2 papunktyje nurodytą pagrindinio gydytojo odontologo formalios kvalifikacijos įrodymą.

### x969a0992121
Tool says: a time limit has passed.
Details: terminas 1984-12-31 ankstesnis už priėmimo datą 2008-04-03 | limit: 1984-12-31, adopted: 2008-04-03
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS REGLAMENTUOJAMŲ PROFESINIŲ KVALIFIKACIJŲ PRIPAŽINIMO ĮSTATYMAS 2008 m. balandžio 3 d. Nr. X-1478 Vilnius

### x88b9929cdbd
Tool says: a time limit has passed.
Details: terminas 1994-12-31 ankstesnis už priėmimo datą 2008-04-03 | limit: 1994-12-31, adopted: 2008-04-03
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS REGLAMENTUOJAMŲ PROFESINIŲ KVALIFIKACIJŲ PRIPAŽINIMO ĮSTATYMAS 2008 m. balandžio 3 d. Nr. X-1478 Vilnius

---

## Lietuvos Respublikos atliekų tvarkymo įstatymas
Citing article, whole:


### c17bcc126f19
Tool says: a number is skipped.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos atliekų tvarkymo įstatymas

---

## Lietuvos Respublikos katalikų bažnyčios nuosavybės teisės į kilnojamąsias kultūros vertybes atkūrimo įstatymas
Citing article, whole:
1 straipsnis. Įstatymo paskirtis
>>> ¶1 Šis įstatymas, įgyvendinant Lietuvos Respublikos ir Šventojo Sosto sutarties dėl bendradarbiavimo švietimo ir kultūros srityje 13 straipsnio 4 dalį ir atsižvelgiant į Lietuvos Respublikos įgaliotos institucijos ir Lietuvos Vyskupų Konferencijos susitarimą dėl Lietuvos Respublikos ir Šventojo Sosto sutarties dėl bendradarbiavimo švietimo ir kultūros srityje 13 straipsnio 4 dalies įgyvendinimo, nustato Katalikų bažnyčios nuosavybės teisės į kilnojamąsias kultūros vertybes, kurios nuo 1940 m. birželio 15 d. iki 1990 m. kovo 11 d. buvo nacionalizuotos ar kitaip nusavintos, atkūrimo tvarką ir sąlygas.

### x7a05123ebfe
Tool says: a time limit has passed.
Details: terminas 1990-03-11 ankstesnis už priėmimo datą 2005-02-15 | limit: 1990-03-11, adopted: 2005-02-15
Adopted / register number of the citing law: Lietuvos Respublikos katalikų bažnyčios nuosavybės teisės į kilnojamąsias kultūros vertybes atkūrimo įstatymas

---

## LIETUVOS RESPUBLIKOS KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO NR. VIII-723 PAKEITIMO ĮSTATYMAS
Citing article, whole:
22 straipsnis. 63 straipsnio pakeitimas
¶1 Pakeisti 63 straipsnio 11 dalį ir ją išdėstyti taip:
>>> ¶2 „12. Asmenys, kurie karo tarnybą krašto apsaugos sistemoje pradėjo iki 1991 m. rugpjūčio 23 d. ir su kuriais tarnybinių gyvenamųjų patalpų nuomos sutartys buvo sudarytos iki 2001 m. liepos 1 d., gali būti iškeldinti iš tarnybinių gyvenamųjų patalpų tik suteikus jiems kitas gyvenamąsias patalpas, atitinkančias techninius ir higienos reikalavimus, toje pačioje apskrityje.“

### x4bacc995d9a
Tool says: a time limit has passed.
Details: terminas 1991-08-23 ankstesnis už priėmimo datą 2022-06-28 | limit: 1991-08-23, adopted: 2022-06-28
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO NR. VIII-723 PAKEITIMO ĮSTATYMAS

### x5e118a16dbe
Tool says: a time limit has passed.
Details: terminas 2001-07-01 ankstesnis už priėmimo datą 2022-06-28 | limit: 2001-07-01, adopted: 2022-06-28
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO NR. VIII-723 PAKEITIMO ĮSTATYMAS

---

## LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 1, 12, 16, 20, 22, 24, 28, 29, 30, 31, 36, 37, 38, 39^1, 40, 44, 46, 47, 48, 48^1 STRAIPSNIŲ IR PRIEDO PAKEI
Citing article, long: the part in question whole, the rest shortened:
18 straipsnis. 44 straipsnio pakeitimas
Pakeisti 44 straipsnį ir jį išdėstyti taip:
„44 straipsnis. Parama darbo vietoms steigti
1. Darbo vietoms steigti teikiama ši parama:
1) darbo vietų steigimo (pritaikymo) subsidijavimas;
2) vietinių užimtumo iniciatyvų projektų įgyvendinimas;
3) parama verslui kurti.
2. Šio straipsnio 1 dalyje nurodyta parama teikiama Lietuvos Respublikos Vyriausybės ar jos įgaliotos institucijos nustatyta tvarka Užimtumo tarnybos atrinktiems darbdavi […]
3. Paramos vienai darbo vietai steigti dydis negali viršyti 31 Lietuvos Respublikos Vyriausybės patvirtintos minimaliosios mėnesinės algos dydžio. Šis dydis taikomas, kai […]
4. Panaikinę įsteigtą (pritaikytą) darbo vietą, subsidijos gavėjai, išskyrus mirusius darbo vietas įsisteigusius subsidijos gavėjus, turi Užimtumo tarnybai grąžinti:
1) visą subsidiją, jeigu darbo vieta panaikinama per 12 mėnesių nuo jos įsteigimo (pritaikymo) dienos;
2) 80 procentų subsidijos, jeigu darbo vieta panaikinama 13–24 mėnesį nuo jos įsteigimo (pritaikymo) dienos;
3) 50 procentų subsidijos, jeigu darbo vieta panaikinama 25–36 mėnesį nuo jos įsteigimo (pritaikymo) dienos.
5. Šio straipsnio 4 dalyje nurodytu darbo vietos panaikinimu laikomi atvejai, kai, nepraėjus 36 mėnesių laikotarpiui nuo darbo vietos įsteigimo dienos, atsiranda bent vie […]
1) darbo sutartis su įdarbintu asmeniu nutraukiama ir per 30 darbo dienų nuo jos nutraukimo dienos, į šį terminą neįskaičiuojant laikotarpio, kurį Lietuvos Respublikos Vy […]
2) prastova įdarbinto asmens darbo vietoje ne dėl jo kaltės tęsiasi ilgiau kaip 30 kalendorinių dienų iš eilės, išskyrus atvejus, kai prastova tęsiasi dėl Lietuvos Respub […]
3) keičiama įdarbinto asmens darbo sutartyje nustatyta darbo vieta ar funkcijos be Užimtumo tarnybos sutikimo (šiuo atveju darbo vieta laikoma panaikinta nuo darbo vietos […]
4) šio įstatymo 47 straipsnio 2 dalyje nurodytais atvejais asmenys, pradėję savo verslą įsteigtoje darbo vietoje, ilgiau kaip 120 dienų iš eilės arba daugiau kaip 140 die […]
5) įsiteisėja teismo nutartis iškelti bankroto bylą subsidijos gavėjui arba kreditorių susirinkimas priima nutarimą bankroto procedūras vykdyti ne teismo tvarka ir dėl ši […]
6) priimamas sprendimas subsidijos gavėją likviduoti – darbo vieta laikoma panaikinta nuo likviduojamos įmonės statuso įregistravimo Juridinių asmenų registre dienos;
7) subsidijos gavėjas per 20 darbo dienų be pateisinamos priežasties neatsako į Užimtumo tarnybos raštu ar elektroninių ryšių priemonėmis pateiktą kreipimąsi dėl informac […]
6. Subsidijos gavėjas privalo grąžinti Užimtumo tarnybai visą jam pervestą subsidiją, jeigu jis:
1) subsidiją panaudojo ne pagal paskirtį. Jeigu nustatoma, kad ne pagal paskirtį panaudota tik subsidijos dalis, privalo būti grąžinama ne pagal paskirtį panaudota subsid […]
2) neįsteigė (nepritaikė) darbo vietos iki vienos iš paramos darbo vietoms steigti priemonių įgyvendinimo ir finansavimo sutartyje nurodyto laikotarpio;
3) raštu ar elektroninių ryšių priemonėmis praneša Užimtumo tarnybai apie atsisakymą vykdyti sutartinius įsipareigojimus (nurodomas juridinio asmens pavadinimas ir kodas  […]
4) nevykdo šio straipsnio 7 ir 8 dalyse nustatytų reikalavimų;
5) nesudaro sąlygų Užimtumo tarnybai atlikti darbo vietos steigimo arba šioje darbo vietoje 36 mėnesius nuo jos įsteigimo (pritaikymo) vykdomos veiklos patikros vietoje a […]
6) pateikė žinomai klaidingą informaciją apie išlaidas ir tikslus, kuriems buvo prašoma konkreti subsidija;
7) nuslėpė aplinkybes, svarbias priimant sprendimą skirti konkrečią subsidiją.
7. Subsidijos gavėjas privalo:
>>> 1) apmokėti ne mažiau kaip 35 procentus, išskyrus atvejus, kai įdarbinami neįgalieji (už kiekvieną neįgalų darbuotoją, kuriam nustatytas sunkus neįgalumo lygis ar 25 procentų neviršijantis darbingumo lygis (iki 2005 m. liepos 1 d. – I grupės invalidą), – 20 procentų; už neįgalų darbuotoją, kuriam nustatytas vidutinis neįgalumo lygis ar 30–40 procentų darbingumo lygis (iki 2005 m. liepos 1 d. – II grupės invalidą), – 30 procentų), darbo vietų steigimo (pritaikymo) išlaidų ir įsteigtą (pritaikytą) darbo vietą išlaikyti ne mažiau kaip 36 mėnesius nuo Užimtumo tarnybos siųstų asmenų įdarbinimo. Darbdavys savo sprendimu gali nustatyti didesnę, negu nurodyta šioje dalyje, nuosavų lėšų dalį, skiriamą darbo vietų steigimo (pritaikymo) išlaidoms apmokėti;
2) iki vienos iš paramos darbo vietoms steigti priemonių įgyvendinimo sutarties pasirašymo dienos Užimtumo tarnybai pateikti šios sutarties galiojimo užtikrinimą, kurio d […]
3) valstybės ir nuosavoms lėšoms atsidaryti specialią sąskaitą Lietuvos Respublikoje ar kitoje Europos Sąjungos valstybėje narėje veikiančioje kredito, mokėjimo ir (ar) e […]
4) darbo vietą įsteigti (pritaikyti) ir Lietuvos Respublikos Vyriausybės ar jos įgaliotos institucijos nustatyta tvarka visiškai atsiskaityti su Užimtumo tarnyba už sutei […]
5) savo lėšomis apdrausti ilgalaikį materialųjį turtą, kuriam įsigyti steigiant darbo vietą ar ją pritaikant buvo naudota subsidija, maksimaliu turto atkuriamosios vertės […]
8. Subsidijos gavėjas per 36 mėnesių laikotarpį nuo darbo vietos įsteigimo (pritaikymo) dienos ir šio straipsnio 5 dalies 4 punkte nurodytais atvejais pratęstą įsteigtos  […]
1) parduoti, įkeisti, išnuomoti, dovanoti ar kitaip perleisti arba kitaip suvaržyti teises į turtą, įgytą už subsidiją darbo vietai steigti;
2) išvežti už Lietuvos Respublikos teritorijos ribų ilgalaikį materialųjį turtą, kurį įsigijo steigdamas (pritaikydamas) darbo vietas;
3) keisti įdarbinto asmens darbo vietą ar darbo funkcijas, nustatyti ne visą darbo laiką arba ne visą darbo savaitę, kaip nurodyta Lietuvos Respublikos darbo kodekse, jei […]
9. Darbo vietai steigti (pritaikyti) ir asmeniui įdarbinti vienu metu gali būti taikomas tik vienas iš šio straipsnio 1 dalyje nurodytų paramos būdų. Darbdavys negali į d […]
10. Jeigu Užimtumo tarnyba nustato, kad darbdavys pažeidė šio straipsnio 6, 7 ar 8 dalies nuostatas, toks darbdavys kreiptis dėl paramos gavimo iš naujo gali ne anksčiau  […]
11. Sprendimus dėl subsidijų grąžinimo priima Užimtumo tarnyba.“

### xa59218967f9
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2022-05-19 | limit: 2005-07-01, adopted: 2022-05-19
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 1, 12, 16, 20, 22, 24, 28, 29, 30, 31, 36, 37, 38, 39^1, 40, 44, 46, 47, 48, 48^1 STRAIPSNIŲ IR PRIEDO PAKEITIMO IR ĮSTATYMO PAPILDYMO 39^2, 39^3 IR

### x3cac241e68d
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2022-05-19 | limit: 2005-07-01, adopted: 2022-05-19
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 1, 12, 16, 20, 22, 24, 28, 29, 30, 31, 36, 37, 38, 39^1, 40, 44, 46, 47, 48, 48^1 STRAIPSNIŲ IR PRIEDO PAKEITIMO IR ĮSTATYMO PAPILDYMO 39^2, 39^3 IR

---

## Lietuvos Respublikos valstybės kontrolės įstatymas
Citing article, whole:
27 straipsnis. Kvalifikacijos tobulinimas
>>> 1. Valstybės kontrolierius nustato darbuotojų kvalifikacijos tobulinimo prioritetus.
2. Institucija turi sudaryti sąlygas savo darbuotojų kvalifikacijai tobulinti, o Valstybės kontrolės darbuotojai privalo nuolat tobulinti kvalifikaciją valstybės kontrolieriaus nustatyta tvarka.
3. Kvalifikacijos tobulinimas organizuojamas vadovaujantis metiniais Valstybės kontrolės planais Lietuvos Respublikos bei užsienio mokymo įstaigose (įmonėse), taip pat kitais būdais ir formomis.
IX SKYRIUS
DARBUOTOJŲ SOCIALINĖS GARANTIJOS

### c80d92c17a24
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos valstybės kontrolierius“, kuri paskutinį teisės aktą registre priėmė 2013-09-09
Register: „Lietuvos Respublikos valstybės kontrolierius“ adopted 10 acts, the first 2002-02-21, the last 2013-09-09.
Adopted / register number of the citing law: Lietuvos Respublikos valstybės kontrolės įstatymas

---

## Lietuvos Respublikos Konstitucinio Teismo įstatymas
Citing article, whole:
16 straipsnis. Konstitucinio Teismo teisėjų socialinis ir buitinis aprūpinimas
>>> ¶1 Konstitucinio Teismo pirmininko ir teisėjų atlyginimą nustato Lietuvos Respublikos teisėjų atlyginimų įstatymas.
¶2 Konstitucinio Teismo teisėjui, paliekančiam savo pareigas pasibaigus paskyrimo laikui ar atsistatydinus dėl pensinio amžiaus arba dėl sveikatos būklės, išmokama 6 mėnesių atlyginimų dydžio išeitinė pašalpa. Konstitucinio Teismo teisėjui mirus, tokio pat dydžio pašalpa išmokama jo šeimai. Kai Konstitucinio Teismo teisėjo įgaliojimai nutrūksta kitais pagrindais, jam išmokama 2 mėnesių atlyginimų dydžio išeitinė pašalpa. Teisėjui, pašalintam iš pareigų apkaltos proceso tvarka, išeitinė pašalpa nemokama.
¶3 Konstitucinio Teismo teisėjų socialinio draudimo garantijas ir pensinį aprūpinimą nustato Lietuvos Respublikos įstatymai.
¶4 Konstitucinio Teismo teisėjas, neturintis Vilniuje gyvenamosios patalpos, turi teisę į gyvenamosios patalpos nuompinigių kompensaciją Vyriausybės nustatyta tvarka.
¶5 Pasibaigus įgaliojimų laikui, išskyrus kai Konstitucinio Teismo teisėjas pašalinamas iš pareigų apkaltos proceso tvarka, teisėjui turi būti suteiktas iki tol turėtas darbas arba pareigos valstybinėse įstaigose, o jei galimybių nėra, – kitas tolygus darbas arba pareigos.

### 522c36ebcbe2
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos Konstitucinio Teismo įstatymas

---

## Dėl Lietuvos Respublikos Konstitucijos įsigaliojimo tvarkos
Citing article, whole:
7 straipsnis
>>> ¶1 Lietuvos Respublikos Konstitucinio Teismo teisėjai, o iš jų – Konstitucinio Teismo pirmininkas, turi būti paskirti ne vėliau kaip per vieną mėnesį po Respublikos Prezidento išrinkimo.
¶2 Pirmą kartą skiriant Konstitucinio Teismo teisėjus, trys iš jų skiriami trejiems metams, trys – šešeriems ir trys – devyneriems.
¶3 Respublikos Prezidentas, Seimo Pirmininkas ir Aukščiausiojo Teismo pirmininkas, siūlydami skirti Konstitucinio Teismo teisėjus, nurodo, kuriuos iš jų skirti trejiems, šešeriems ir devyneriems metams.
¶4 Konstitucinio Teismo teisėjai, kurie bus skiriami trejiems ir šešeriems metams, po ne mažesnės kaip trejų metų pertraukos gali užimti šias pareigas dar vieną kadenciją.

### e98e91dca03f
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Dėl Lietuvos Respublikos Konstitucijos įsigaliojimo tvarkos

---

## LIETUVOS RESPUBLIKOS IŠMOKŲ VAIKAMS ĮSTATYMO NR. I-621 1, 6, 7, 9, 11, 13, 14, 15, 17, 18, 21 IR 24 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, whole:
8 straipsnis. 15 straipsnio pakeitimas
Pakeisti 15 straipsnį ir jį išdėstyti taip:
„15 straipsnis. Išmokas skiriančios ir mokančios įstaigos
1. Išmokas skiria ir moka savivaldybių administracijos, vadovaudamosi šiuo įstatymu ir Išmokų vaikams skyrimo ir mokėjimo nuostatais:
1) išmokas, išskyrus globos (rūpybos) išmoką ir globos (rūpybos) išmokos tikslinį priedą, skiria ir moka savivaldybės, kurios teritorijoje asmuo, turintis teisę gauti šio įstatymo nustatytas išmokas, Lietuvos Respublikos gyvenamosios vietos deklaravimo įstatymo nustatyta tvarka deklaruoja gyvenamąją vietą arba yra įtrauktas į gyvenamosios vietos nedeklaravusių asmenų apskaitą, administracija. Asmeniui, nedeklaravusiam gyvenamosios vietos ir neįtrauktam į gyvenamosios vietos nedeklaravusių asmenų apskaitą, išmokas, išskyrus globos (rūpybos) išmoką ir globos (rūpybos) išmokos tikslinį priedą, skiria ir moka savivaldybės, kurios teritorijoje šis asmuo faktiškai gyvena, administracija, juridiniam asmeniui – savivaldybės, kurios teritorijoje įregistruota juridinio asmens buveinė, administracija;
>>> 2) vaiko, kuriam globa (rūpyba) nustatyta iki 2006 m. gruodžio 31 d. imtinai, išskyrus šio įstatymo 11 straipsnio 6 dalies 2 punkte nustatytą atvejį, globėjui (rūpintojui) globos (rūpybos) išmoką ir globos (rūpybos) išmokos tikslinį priedą skiria ir moka savivaldybės, kurios teritorijoje globėjas (rūpintojas) Gyvenamosios vietos deklaravimo įstatymo nustatyta tvarka deklaruoja gyvenamąją vietą arba yra įtrauktas į gyvenamosios vietos nedeklaravusių asmenų apskaitą, administracija. Globėjui (rūpintojui), nedeklaravusiam gyvenamosios vietos ir neįtrauktam į gyvenamosios vietos nedeklaravusių asmenų apskaitą, globos (rūpybos) išmoką ir globos (rūpybos) išmokos tikslinį priedą skiria ir moka savivaldybės, kurios teritorijoje šis asmuo faktiškai gyvena, administracija, o kai vaiko globėjas (rūpintojas) yra juridinis asmuo, –savivaldybės, kurios teritorijoje įregistruota globėjo (rūpintojo) buveinė, administracija;
3) vaiko, kuriam globa (rūpyba) nustatyta po 2007 m. sausio 1 d. imtinai, globėjui (rūpintojui) globos (rūpybos) išmoką ir globos (rūpybos) išmokos tikslinį priedą skiria ir moka savivaldybės administracija, kurios vaiko teisių apsaugos institucijos teikimu vaikui nustatyta globa (rūpyba);
4) globos (rūpybos) išmoką šio įstatymo 11 straipsnio 2 dalyje nurodytam asmeniui, kuris mokosi Lietuvos Respublikos bendrojo ugdymo mokykloje, profesinio mokymo įstaigoje ar aukštojoje mokykloje, skiria ir moka savivaldybės, kurios teritorijoje yra mokykla, administracija. Jeigu asmuo studijuoja užsienio valstybės bendrojo ugdymo mokykloje, profesinio mokymo įstaigoje ar aukštojoje mokykloje, globos (rūpybos) išmoką jam skiria ir moka savivaldybės, kurios teritorijoje asmuo Gyvenamosios vietos deklaravimo įstatymo nustatyta tvarka Lietuvos Respublikoje yra deklaravęs gyvenamąją vietą arba yra įtrauktas į gyvenamosios vietos nedeklaravusių asmenų apskaitą, administracija. Jeigu iki išvykstant mokytis ar studijuoti į užsienio valstybės mokymo įstaigą asmens gyvenamoji vieta nebuvo deklaruota ir jis nebuvo įtrauktas į gyvenamosios vietos nedeklaravusių asmenų apskaitą, išmoką skiria ir moka savivaldybės, kurios teritorijoje jis iki išvykimo faktiškai gyveno, administracija.
2. Jeigu išmokos gavėjas persikelia gyventi į kitą savivaldybę, išmokos mokėjimas ankstesnėje savivaldybėje nutraukiamas nuo mėnesio, kurį asmuo pakeitė gyvenamąją vietą, paskutinės dienos. Kitoje savivaldybėje ši išmoka skiriama ir mokama ne anksčiau kaip nuo kito mėnesio po to, kai asmens gyvenamoji vieta buvo pakeista.
3. Asmens, nedeklaravusio gyvenamosios vietos ir neįtraukto į gyvenamosios vietos nedeklaravusių asmenų apskaitą, faktinė gyvenamoji vieta nustatoma Išmokų vaikams skyrimo ir mokėjimo nuostatuose nustatyta tvarka.“

### xec5267a6933
Tool says: a time limit has passed.
Details: terminas 2006-12-31 ankstesnis už priėmimo datą 2018-12-06 | limit: 2006-12-31, adopted: 2018-12-06
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS IŠMOKŲ VAIKAMS ĮSTATYMO NR. I-621 1, 6, 7, 9, 11, 13, 14, 15, 17, 18, 21 IR 24 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## LIETUVOS RESPUBLIKOS SPORTO ĮSTATYMO NR. I-1151 PAKEITIMO ĮSTATYMAS
Citing article, whole:
25 straipsnis. Rentos buvusiems sportininkams mokėjimo sąlygos ir tvarka
>>> 1. Lietuvos Respublikos pilietis, baigęs sportininko karjerą, turi teisę šiame straipsnyje nurodytomis sąlygomis gauti rentą, jeigu jis turėdamas Lietuvos Respublikos pilietybę ir atstovaudamas Lietuvos Respublikai arba iki 2009 m. sausio 1 d. įgijęs Lietuvos Respublikos pilietybę ir iki pilietybės įgijimo yra tapęs:
1) olimpinių žaidynių 1–3 vietos laimėtoju;
2) į olimpinių žaidinių programą įtrauktos rungties pasaulio čempionatų 1 vietos laimėtoju;
3) paralimpinių, kurčiųjų žaidynių, kai yra organizuojamos atrankos varžybos ir yra nustatyta kvotų šalims sistema, 1, 2 vietos laimėtoju arba, kai nėra organizuojamos atrankos varžybos arba nėra taikoma kvotų šalims sistema, 1 vietos laimėtoju.
2. Sportininkas, pasiekęs šio straipsnio 1 dalyje nurodytą laimėjimą, turi teisę gauti 27 bazinių socialinių išmokų dydžio rentą per mėnesį.
3. Baigusiam sportininko karjerą asmeniui renta neskiriama, o paskirtoji nemokama, kai atsiranda bent viena iš šių aplinkybių:
1) jis netenka Lietuvos Respublikos pilietybės;
2) jis įsiteisėjusiu teismo nuosprendžiu yra pripažintas kaltu dėl tyčinio nusikaltimo padarymo ir turi neišnykusį ar nepanaikintą teistumą;
3) jis rentos gavimo metu manipuliuoja aukšto meistriškumo sporto varžybomis ir už šį pažeidimą jam buvo pritaikytos atitinkamos nevyriausybinės organizacijos, veikiančios aukšto meistriškumo sporto srityje, sankcijos arba šios sankcijos buvo taikytos kartu su baudžiamąja atsakomybe (jeigu už pažeidimą sportininkui buvo pritaikytos tik atitinkamos nevyriausybinės organizacijos, veikiančios aukšto meistriškumo sporto srityje, sankcijos, renta nemokama nuo šių sankcijų įsigaliojimo pradžios iki jų galiojimo termino pabaigos. Jeigu už pažeidimą sportininkui buvo pritaikyta tiek baudžiamoji atsakomybė, tiek ir atitinkamos nevyriausybinės organizacijos, veikiančios aukšto meistriškumo sporto srityje, sankcijos, rentos mokėjimas nutraukiamas atsižvelgiant į tai, kas įsiteisėjo anksčiau – teismo nuosprendis ar nevyriausybinės organizacijos, veikiančios aukšto meistriškumo sporto srityje, sankcijos, ir renta nemokama iki teistumo išnykimo ar panaikinimo arba atitinkamos nevyriausybinės organizacijos, veikiančios aukšto meistriškumo sporto srityje, sankcijų galiojimo termino pabaigos (atsižvelgiant į tai, kas iš jų baigia galioti vėliau));
4) jis gauna valstybinę pensiją (nuo sprendimo skirti valstybinę pensiją dienos);
5) jeigu laimėjimas, kurio pagrindu skirta renta, buvo anuliuotas dėl manipuliavimo aukšto meistriškumo sporto varžybomis, antidopingo taisyklių pažeidimo;
6) rentos gavimo metu sportininko karjerą baigusiam asmeniui buvo pritaikytos antidopingo organizacijos sankcijos už antidopingo taisyklių pažeidimus arba šios sankcijos buvo taikytos kartu su baudžiamąja atsakomybe (jeigu už pažeidimą asmeniui buvo pritaikytos tik antidopingo organizacijos sankcijos, renta nemokama nuo šių sankcijų įsigaliojimo pradžios iki jų galiojimo termino pabaigos. Jeigu už pažeidimą asmeniui buvo pritaikyta tiek baudžiamoji atsakomybė, tiek ir antidopingo organizacijos sankcijos, rentos mokėjimas nutraukiamas atsižvelgiant į tai, kas įsiteisėjo anksčiau – teismo nuosprendis ar antidopingo organizacijos sankcijos, ir renta nemokama iki teistumo išnykimo ar panaikinimo arba antidopingo organizacijos sankcijų galiojimo termino pabaigos (atsižvelgiant į tai, kas iš jų baigia galioti vėliau));
7) jis, pasiekdamas šio straipsnio 1 dalyje nurodytą laimėjimą, nurungė mažiau varžovų, negu nurodyta šio įstatymo 23 straipsnio 3 dalyje;
8) jis atnaujina sportininko karjerą, apie tai informuodamas švietimo, mokslo ir sporto ministro įgaliotą instituciją švietimo, mokslo ir sporto ministro nustatyta tvarka.
4. Švietimo, mokslo ir sporto ministro nustatyta tvarka rentas skiria švietimo, mokslo ir sporto ministro įgaliota institucija, moka Valstybinio socialinio draudimo fondo valdybos prie Lietuvos Respublikos socialinės apsaugos ir darbo ministerijos įgaliotos Valstybinio socialinio draudimo fondo administravimo įstaigos (toliau – Valstybinio socialinio draudimo fondo administravimo įstaigos) iš valstybės biudžeto lėšų.
5. Rentos gavėjas privalo pranešti šio straipsnio 1 dalyje nurodytą rentą mokančiai Valstybinio socialinio draudimo fondo administravimo įstaigai apie šio straipsnio 3 dalyje nurodytas aplinkybes per 5 darbo dienas nuo jų atsiradimo dienos.
6. Rentos gavėjas privalo atitinkamai Valstybinio socialinio draudimo fondo administravimo įstaigai grąžinti rentos sumą, kuri jam buvo išmokėta esant šio straipsnio 3 dalyje nurodytoms aplinkybėms.
7. Informacija apie asmenims skirtas rentas skelbiama švietimo, mokslo ir sporto ministro įgaliotos institucijos interneto svetainėje.

### xaf35db27803
Tool says: a time limit has passed.
Details: terminas 2009-01-01 ankstesnis už priėmimo datą 2022-01-18 | limit: 2009-01-01, adopted: 2022-01-18
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SPORTO ĮSTATYMO NR. I-1151 PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos Seimo nario priesaikos įstatymas
Citing article, whole:
3 straipsnis
¶1 Seimo nariai prisiekia Lietuvos Respublikos Seimo posėdžių salėje.
>>> ¶2 Seimo nario priesaiką priima Lietuvos Konstitucinio Teismo pirmininkas, o jeigu jo nėra – Lietuvos Aukščiausiojo Teismo pirmininkas.

### a9d3b20adbf4
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos Seimo nario priesaikos įstatymas

---

## Lietuvos Respublikos finansų rinkos priežiūros sistemos pertvarkos įstatymas
Citing article, whole:
2 straipsnis. Priežiūros institucijų likvidavimas
>>> 1. Lietuvos Respublikos draudimo priežiūros komisijos (toliau – Draudimo priežiūros komisija) likvidatorius yra Draudimo priežiūros komisijos pirmininkas. Lietuvos Respublikos vertybinių popierių komisijos (toliau – Vertybinių popierių komisija) likvidatorius yra Vertybinių popierių komisijos pirmininkas.
2. Priežiūros institucijų likvidatoriai yra atsakingi už sprendimo dėl priežiūros institucijų likvidavimo paskelbimą viešai, pranešimą Juridinių asmenų registrui ir visiems kreditoriams, kaip tai numatyta Lietuvos Respublikos biudžetinių įstaigų įstatymo 15 straipsnio 7 ir 8 dalyse, ir turi kitas įstatymuose ir kituose teisės aktuose nustatytas pareigas ir teises.
3. Nuo šio įstatymo įsigaliojimo Lietuvos Respublikos finansų ministerija įgyvendina priežiūros institucijų savininko ir priežiūros institucijų pirmininkų ir narių darbdavio teises ir pareigas, taip pat ir teisę pakeisti šio straipsnio 1 dalyje nurodytus likvidatorius.

### 2a7c0d07c7f7
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos vertybinių popierių komisija“, kuri paskutinį teisės aktą registre priėmė 2011-12-22
Register: „Lietuvos Respublikos vertybinių popierių komisija“ adopted 392 acts, the first 1996-11-04, the last 2011-12-22.
Adopted / register number of the citing law: Lietuvos Respublikos finansų rinkos priežiūros sistemos pertvarkos įstatymas

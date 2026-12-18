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

## Lietuvos Respublikos akcinės bendrovės Lietuvos akcinio inovacinio banko prievolių banko kreditoriams įvykdymo bei jo turto perėmimo įstatymas
Citing article, whole:
4 straipsnis. Atsiskaitymas su kreditoriais
1. Su valstybės garantijas turinčiais kreditoriais atsiskaitoma:
1) išmokant fiziniams asmenims pagal sąskaitas, nurodytas 2 straipsnio 1 dalies 1 punkte, iki 1997 m. gruodžio 31 d. visą sumą, bet ne daugiau kaip 4000 litų, o per 1998 m. - likusią neišmokėtą sumą;
2) išmokant daugiabučių namų savininkų bendrijoms, gyvenamojo namo statybos bendrijoms, gyvenamojo namo eksploatavimo bendrijoms, visuomeninėms organizacijoms, disponuojančioms iš gyventojų (fizinių asmenų) surinktomis bei kitaip iš jų gautomis ir banke šiuo metu įšaldytomis lėšomis, taip pat invalidų draugijoms, religinėms bendruomenėms, užsienio valstybių ambasadoms, labdaros ir paramos fondams, veikiantiems pagal Lietuvos Respublikos labdaros ir paramos fondų įstatymą ar pagal kitų valstybių atitinkamus įstatymus, pagal sąskaitas, nurodytas 2 straipsnio 1 dalies 4 punkte, visą lėšų sumą iki 1998 m. gruodžio 31 d.;
3) išperkant pagal 2 straipsnio 1 dalies 2 punktą išleistus VVP per 3 metus, pradedant 1999 metais, ir pagal 2 straipsnio 1 dalies 3 punktą išleistus VVP - ne vėliau kaip iki 2007 m. balandžio 25 d. Vyriausybės nustatytais terminais ir tvarka. Pagal 2 straipsnio 1 dalies 3 punktą išleisti VVP Vyriausybės nustatyta tvarka gali būti konvertuojami į kitus Vyriausybės išleidžiamus ilgalaikius vertybinius popierius, laikantis šiame punkte nustatytų išpirkimo terminų;
4) Vyriausybės nustatyta tvarka pagal 2 straipsnio 1 dalies 3 punktą perduotus VVP išperkant ne vėliau kaip iki 2001 m. gruodžio 31 d. iš asmenų, kurie pagal įsigaliojusius teismo sprendimus yra skolingi iš valstybės biudžeto finansuojamoms įstaigoms, atsiskaityti su šiomis įstaigomis.
2. Su kitais kreditoriais atsiskaitoma 5 straipsnio 2 dalyje nustatyta tvarka.
3 dalies redakcija iki 2006 m. liepos 28 d.:
>>> 3. Pasibaigus šio įstatymo 2 straipsnio 1 dalies 1 ir 4 punktuose nurodytose sąskaitose esančių lėšų išmokėjimui, taip pat šios dalies [[2 punkte]] nurodytų VVP išpirkimui, Vyriausybė paskelbia apie tai „Valstybės žiniose“ ir pakviečia valstybės garantijas turinčius kreditorius atsiimti jiems priklausančių lėšų. Jeigu pasibaigus lėšų išmokėjimo ir VVP išpirkimo terminui valstybės garantijas turinčių kreditorių buvimo vieta nežinoma, jiems priklausančios lėšos saugomos Finansų ministerijos specialiosiose sąskaitose. Jeigu valstybės garantijas turintys kreditoriai per 3 metus nuo paskelbimo „Valstybės žiniose“ neatsiėmė jiems priklausančių lėšų, jos išmokamos iš specialiųjų Finansų ministerijos sąskaitų, esančių akcinėje bendrovėje banke „Hansabankas“, iki 2006 m. balandžio 1 d. Vyriausybės nustatyta tvarka. Pasibaigus lėšų išmokėjimo terminui, specialiosios Finansų ministerijos sąskaitos uždaromos, o jose esantys lėšų likučiai pervedami į valstybės biudžetą.
3 dalies redakcija nuo 2006 m. liepos 28 d.:
3. Pasibaigus šio įstatymo 2 straipsnio 1 dalies 1 ir 4 punktuose nurodytose sąskaitose esančių lėšų išmokėjimui, taip pat šios dalies 2 punkte nurodytų VVP išpirkimui, Vyriausybė paskelbia apie tai „Valstybės žiniose“ ir pakviečia valstybės garantijas turinčius kreditorius atsiimti jiems priklausančių lėšų. Jeigu pasibaigus lėšų išmokėjimo ir VVP išpirkimo terminui valstybės garantijas turinčių kreditorių buvimo vieta nežinoma, jiems priklausančios lėšos saugomos Finansų ministerijos specialiosiose sąskaitose. Jeigu valstybės garantijas turintys kreditoriai per 3 metus nuo paskelbimo „Valstybės žiniose“ neatsiėmė jiems priklausančių lėšų, jos išmokamos iš specialiųjų Finansų ministerijos sąskaitų, esančių akcinėje bendrovėje banke „Hansabankas“, iki 2006 m. rugsėjo 1 d. Vyriausybės nustatyta tvarka. Pasibaigus lėšų išmokėjimo terminui, specialiosios Finansų ministerijos sąskaitos uždaromos, o jose esantys lėšų likučiai pervedami į valstybės biudžetą.
4. Šio įstatymo 2 straipsnio 1 dalies 3 punkte nurodytų VVP, kurie nepateko į antrinę apyvartą, išpirkimui pasibaigus, taikoma 4 straipsnio 3 dalyje nustatyta tvarka.
5. Asmenys, nepateikę reikalavimų per 2 straipsnio 5 dalyje nustatytą laiką, praranda teisę į reikalavimų patenkinimą.
6. Indėliai užsienio valiuta konvertuojami į litus pagal lito ir bazinės valiutos oficialų kursą ar Lietuvos banko nustatytą lito ir užsienio valiutos santykį, galiojusį šio įstatymo įsigaliojimo dieną.
7. Atsiskaitymo su kreditoriais tvarką nustato Vyriausybė.

Cited place: in the same article, shown above.

### c646c95876b7
Tool says: the cited place does not exist in the same law.
Details: „2 punkte“ → Lietuvos Respublikos akcinės bendrovės Lietuvos akcinio inovacinio banko prievolių banko kreditoriams įvykdymo 4 str. 3 d. 2 p.
Reference: „2 punkte“ at 4 str. 3 d.

### 1087bedb4881
Tool says: the cited place does not exist in the same law.
Details: „2 punkte“ → Lietuvos Respublikos akcinės bendrovės Lietuvos akcinio inovacinio banko prievolių banko kreditoriams įvykdymo 4 str. 3 d. 2 p.
Reference: „2 punkte“ at 4 str. 3 d.

---

## Lietuvos Respublikos sveikatos priežiūros įstaigų įstatymas
Citing article, whole:
37 straipsnis. Viešosios įstaigos likvidavimas
1. Viešosios įstaigos likvidavimo pagrindas gali būti:
1) pasibaigęs įstatuose nustatytas įstaigos veikimo laikas;
2) steigėjo (steigėjų) sprendimas likviduoti viešąją įstaigą, priimtas įstatymų ir įstaigos įstatų nustatyta tvarka;
3) teismo sprendimas likviduoti viešąją įstaigą už įstatymų nustatytus teisės pažeidimus.
2. Institucija, nutarusi likviduoti įstaigą, skiria likvidatorių, nustato likvidavimo terminus, inventorizacijos ir turto perėmimo tvarką. Nuo likvidatoriaus paskyrimo dienos įstaigos vadovas ir kolegialūs organai netenka įgaliojimų, jų funkcijas atlieka likvidatorius.
>>> 3. Likviduojamos viešosios įstaigos dokumentai saugomi Archyvų įstatymo nustatyta tvarka.
4. Likviduojant įstaigą, jos darbuotojai atleidžiami Darbo sutarties įstatymo nustatyta tvarka.
5. Sudarius viešosios įstaigos likvidavimo aktą, apie įstaigos likvidavimą viešai skelbiama du kartus ne mažesniu kaip vieno mėnesio intervalu.
6. Likęs turtas perduodamas steigėjams įstatuose nustatyta tvarka.

### 0b65cfd2c10c
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 1995-12-30: Lietuvos Respublikos archyvų įstatymas
Register: the cited law is not in force since 1995-12-30.

---

## Lietuvos Respublikos specialios paskirties akcinės bendrovės "Lietuvos energija" reorganizavimo įstatymas
Citing article, whole:
3 straipsnis. Reorganizavimo tvarka
1. Seimui pritarus Vyriausybės pateiktam įstatinio kapitalo ir prievolių (įsipareigojimų) paskirstymui tarp naujai steigiamų akcinių bendrovių, numatytam reorganizavimo projekte, ir Vyriausybei pritarus visam pateiktam reorganizavimo projektui, specialios paskirties akcinės bendrovės „Lietuvos energija“ visuotinis akcininkų susirinkimas ne mažiau kaip 2/3 balsų dauguma gali priimti nutarimą reorganizuoti bendrovę ir patvirtinti reorganizavimo projektą bei parengtus reorganizavimo metu steigiamų bendrovių įstatus.
2. Specialios paskirties akcinės bendrovės „Lietuvos energija“ nepagrindinės veiklos filialų ir padalinių (Kruonio HAE statybos valdyba, Šiaulių energetikos statyba, Elektros tinklų statyba, Gelžbetoninių atramų gamykla, viešbutis „Elektra“) turto pagrindu įkurtų bendrovių akcijos ne vėliau kaip iki 2002 m. gruodžio 31 d. turi būti perduotos po reorganizavimo įsikūrusių akcinių bendrovių akcininkams proporcingai jiems priklausančių šių bendrovių akcijų skaičiui, atitinkamai sumažinant akcinės bendrovės „Lietuvos energija“ įstatinį kapitalą ir valstybei priklausančias akcijas perduodant valstybės įmonei Valstybės turto fondui. Apie akcinės bendrovės „Lietuvos energija“ įstatinio kapitalo mažinimą viešai skelbiama du kartus ne mažesniu kaip 14 dienų intervalu. Dėl įstatinio kapitalo sumažinimo akcinės bendrovės „Lietuvos energija“ įstatų pakeitimai įmonių rejestre registruojami ne anksčiau kaip po 14 dienų po to, kai antrą kartą buvo viešai paskelbta apie įstatinio kapitalo mažinimą ir buvo suteiktos garantijos jų pareikalavusiems kreditoriams.
>>> 3. Reorganizavimo metu specialios paskirties akcinės bendrovės „Lietuvos energija“ turtas vertinamas ir apskaičiuojamas pagal likutinę balansinę vertę, vadovaujantis Buhalterinės apskaitos pagrindų įstatymu bei kitais teisės aktais.
4. Po specialios paskirties akcinės bendrovės „Lietuvos energija“ reorganizavimo specialios paskirties akcinės bendrovės „Lietuvos energija“ akcininkų akcijos skirstomos proporcingai po reorganizavimo veiklą tęsiančios akcinės bendrovės „Lietuvos energija“ ir reorganizuojant steigiamų bendrovių įstatiniams kapitalams.
5. Patvirtintas reorganizavimo projektas ir jį patvirtinusio visuotinio akcininkų susirinkimo protokolas turi būti perduoti įmonių rejestro tvarkytojui ne vėliau kaip per 5 darbo dienas nuo reorganizavimo projektą patvirtinusio susirinkimo dienos.
6. Apie specialios paskirties akcinės bendrovės „Lietuvos energija“ reorganizavimą viešai skelbiama du kartus ne mažesniu kaip 14 dienų intervalu.
7. Visos reorganizuojamos specialios paskirties akcinės bendrovės „Lietuvos energija“ teisės ir prievolės (įsipareigojimai) perduodami po reorganizavimo veiksiančioms bendrovėms. Reorganizuojama specialios paskirties akcinė bendrovė „Lietuvos energija“ privalo suteikti papildomas savo prievolių įvykdymo garantijas kiekvienam to pareikalavusiam kreditoriui. Klausimą dėl reikalavimo teisės Baltarusijos valstybiniam energetikos koncernui „Belenergo“ už pateiktą elektros energiją perdavimo sprendžia Lietuvos Respublikos Vyriausybė.
8. Specialios paskirties akcinės bendrovės „Lietuvos energija“ reorganizavimo metu steigiamos bendrovės ir jų įstatai registruojami po steigiamųjų akcininkų susirinkimų, vadovaujantis Juridinių asmenų registro įstatymu. Reorganizavimo metu steigiamos bendrovės vietoj steigimo sutarties pateikia specialios paskirties akcinės bendrovės „Lietuvos energija“ visuotinio akcininkų susirinkimo, patvirtinusio reorganizavimo projektą, protokolą.
9. Valstybės garantijos bankams dėl suteiktų paskolų specialios paskirties akcinei bendrovei „Lietuvos energija“ galioja ir po reorganizavimo veiksiančioms bendrovėms, perėmusioms prievoles pagal šias paskolas.
10. Specialios paskirties akcinės bendrovės „Lietuvos energija“ reorganizavimo projekte, suderinus su Finansų ministerija, turi būti nustatytas specialios paskirties akcinės bendrovės „Lietuvos energija“ prievolių pagal valstybės vardu ar su valstybės garantija gautas paskolas perėmimas.
11. Po specialios paskirties akcinės bendrovės „Lietuvos energija“ reorganizavimo veiklą tęsiančios akcinės bendrovės „Lietuvos energija“ ir reorganizavimo metu naujai įsteigtų bendrovių tarpusavio santykiai elektros energijos gamybos, perdavimo, paskirstymo ir kitose srityse, iki įsigalios Elektros energetikos įstatymas ir bus parengti su jo įgyvendinimu susiję teisės aktai, turi būti nustatyti specialios paskirties akcinės bendrovės „Lietuvos energija“ reorganizavimo projekte.
12. Reorganizuotos akcinės bendrovės „Lietuvos energija“ ir akcinės bendrovės Mažeikių elektrinės tarpusavio santykiai naudojant 110 kV įtampos uždarą skirstyklą turi būti nustatyti dvišale sutartimi, numatant laisvą ir neapmokestinamą akcinės bendrovės Mažeikių elektrinės generatorių pagamintos elektros energijos perdavimą per šią skirstyklą į uždarą šios elektrinės 6 kV įtampos skirstyklą.
13. Reorganizuojamos specialios paskirties akcinės bendrovės „Lietuvos energija“ mokestiniai nuostoliai, susidarę reorganizuojamai specialios paskirties akcinei bendrovei „Lietuvos energija“ iš bendrųjų pajamų atskaičius investicijai skirtas lėšas Juridinių asmenų pelno mokesčio įstatymo 21 straipsnio 1 dalies 2 punkte nustatytu apskaičiavimo būdu, proporcingai perkeliami atsižvelgiant į po reorganizavimo veiklą tęsiančios akcinės bendrovės „Lietuvos energija“ liekančio ir reorganizuojant steigiamoms bendrovėms perduodamo ilgalaikio materialiojo turto įsigijimo vertės dalį, kuriai buvo pritaikytas Juridinių asmenų pelno mokesčio įstatymo 21 straipsnio 1 dalies 2 punkte nustatytas investicijai skirtų lėšų apskaičiavimo būdas.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS VALDAS ADAMKUS
_______________
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
SPECIALIOS PASKIRTIES AKCINĖS BENDROVĖS „LIETUVOS ENERGIJA“ REORGANIZAVIMO ĮSTATYMO PAKEITIMO ĮSTATYMAS
*** Pabaiga ***
Redagavo: Aušra Petraitienė (2001-07-18)
[email protected]

### dc2cd0a48ae1
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2002-01-01: Lietuvos Respublikos buhalterinės apskaitos pagrindų įstatymas
Register: the cited law is not in force since 2002-01-01.

---

## Lietuvos Respublikos akcinių bendrovių "Būtingės nafta", "Mažeikių nafta" ir "Naftotiekis" reorganizavimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
3 straipsnis. Investavimo tvarka ir būdai
1. Vyriausybės teikimu Seimo sprendimu pripažintam strateginiam investuotojui bei jo teisių ir pareigų pagal atitinkamas sutartis perėmėjui – Seimo patvirtintam investuot […]
1) didinant po reorganizavimo tęsiančios veiklą akcinės bendrovės „Mažeikių nafta“ įstatinį kapitalą įsigyti naujai išleidžiamų akcijų, kurių bendra nominali vertė nevirš […]
2) kai jis pareikalauja bet kuriuo metu per 5 metus po to, kai jis įsigis šio straipsnio 1 dalies 1 punkte nurodytų akcijų, didinant akcinės bendrovės „Mažeikių nafta“ įs […]
3) kai strateginis investuotojas įsigis šio straipsnio 1 dalies 2 punkte nurodytų akcijų, pirkti iš valstybės jai nuosavybės teise priklausančių akcijų, kurių bendra nomi […]
2. Jeigu bet kuriuo metu iki tol, kol strateginis investuotojas įsigis akcijas pagal šio straipsnio 1 dalies 2 punktą, akcinės bendrovės „Mažeikių nafta“ įstatinis kapita […]
>>> 3. Strateginiam investuotojui įsigyjant akcijų pagal šio straipsnio 1 dalies 1 ir 2 punktus, akcinės bendrovės „Mažeikių nafta“ įstatinis kapitalas didinamas netaikant Valstybės ir savivaldybių turto privatizavimo įstatymo 18 straipsnio nuostatų. Parduodant strateginiam investuotojui arba akcinės bendrovės „Mažeikių nafta“ naftos tiekėjams ir (arba) finansų institucijoms šio straipsnio 1 dalies 3 punkte nurodytas valstybei nuosavybės teise priklausančias akcinės bendrovės akcijas, Valstybės ir savivaldybių turto privatizavimo įstatymo nuostatos bei Vertybinių popierių rinkos įstatymo reikalavimai pateikti privalomą oficialų pasiūlymą bei vertybinių popierių pirkimo–pardavimo sandorius sudaryti vertybinių popierių biržoje netaikomi. Išskyrus šio įstatymo 3 straipsnio 2 dalyje ir 4 straipsnio 2 dalyje numatytus atvejus, kitos valstybei nuosavybės teise priklausančios akcinės bendrovės „Mažeikių nafta“ akcijos bus privatizuojamos tik Valstybės ir savivaldybių turto privatizavimo įstatymo nustatyta tvarka, jeigu kiti įstatymai nenustato kitaip.
*4. Po to, kai strateginis investuotojas įsigis akcijų pagal šio straipsnio 1 dalies 1 punktą, valstybės ir savivaldybių institucijos akcinei bendrovei „Mažeikių nafta“ ir jos dukterinėms bendrovėms negalės kelti papildomų reikalavimų dėl akcinės bendrovės „Mažeikių nafta“ ar jos dukterinių bendrovių veiklos ar neveikimo ir kitų įvykių iki strateginiam investuotojui įsigyjant akcijų. Lietuvos Respublikos Vyriausybė sutartyse su strateginiu investuotoju ir akcine bendrove „Mažeikių nafta“ turi teisę valstybės vardu prisiimti esminius turtinius įsipareigojimus strateginiam investuotojui ir (ar) akcinei bendrovei „Mažeikių nafta“, tarp jų ir įsipareigojimus atlyginti nuostolius. Į šiuos nuostolius įeina ir atsiradę dėl to, kad Lietuvos Respublikos Vyriausybė negali įvykdyti savo sutartinių įsipareigojimų pasikeitus Lietuvos Respublikos įstatymams, ir dėl to, kad Lietuvos Respublikos Vyriausybės sudarytose sutartyse ir jų prieduose (įskaitant kartu su akcine bendrove „Mažeikių nafta“ pateiktus informacijos atskleidimo dokumentus) nurodyta informacija, pareiškimai ir (ar) patvirtinimai yra neteisingi ar netikslūs.
5. Pranešimas apie pirmąjį akcinės bendrovės „Mažeikių nafta“ akcininkų susirinkimą, vyksiantį po to, kai strateginis investuotojas įsigis šio straipsnio 1 dalies 1 punkt […]
6. Strateginiam investuotojui įsigyjant akcijas pagal šio straipsnio nuostatas, taip pat akcinei bendrovei „Mažeikių nafta“ sudarant sutartis dėl kontrolės teisės įgijimo […]
7. Lietuvos Respublikos Vyriausybei suteikiama teisė sutartyse su strateginiu investuotoju ir akcine bendrove „Mažeikių nafta“ savarankiškai nustatyti metodą ir tvarką, p […]
8. Pranešimas apie pirmąjį akcinės bendrovės „Mažeikių nafta“ akcininkų susirinkimą, vyksiantį po to, kai Lietuvos Respublikos Vyriausybės ir strateginio investuotojo sud […]
*Pastaba. Pripažinti, kad Lietuvos Respublikos akcinių bendrovių “Būtingės nafta”, “Mažeikių nafta” ir “Naftotiekis” reorganizavimo įstatymo 3 straipsnio 4 dalies nuostat […]
Pripažinti, kad Lietuvos Respublikos akcinių bendrovių “Būtingės nafta”, “Mažeikių nafta” ir “Naftotiekis” reorganizavimo įstatymo 3 straipsnio 4 dalies nuostata, kad Lie […]
Pripažinti, kad Lietuvos Respublikos akcinių bendrovių “Būtingės nafta”, “Mažeikių nafta” ir “Naftotiekis” reorganizavimo įstatymo 3 straipsnio 4 dalies nuostata, kad Lie […]
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2000.10.18, Žin., 2000, Nr.88-2724 (2000.10.20)
*Pastaba. Pripažinti, kad Lietuvos Respublikos akcinių bendrovių „Būtingės nafta“, „Mažeikių nafta“ ir „Naftotiekis“ reorganizavimo įstatymo 3 straipsnio 4 dalies nuostat […]
Pripažinti, kad Lietuvos Respublikos akcinių bendrovių „Būtingės nafta“, „Mažeikių nafta“ ir „Naftotiekis“ reorganizavimo įstatymo 3 straipsnio 4 dalies nuostata „po to,  […]
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2003-03-17, Žin., 2003, Nr. 27-1098 (2003-03-19)
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2000.10.18, Žin., 2000, Nr.88-2724 (2000.10.20)
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2003-03-17, Žin., 2003, Nr. 27-1098 (2003-03-19)
**4 straipsnis. Reikalavimai akcijų paketų savininkams
*1. Valstybė turi pirmumo teisę įsigyti kitų akcininkų, kuriems nuosavybės teise priklauso ne mažiau kaip 1 procentas po reorganizavimo tęsiančios veiklą akcinės bendrovė […]
***2. Vyriausybės ir strateginio investuotojo sutartyse, kurių šalimi taip pat gali būti asmuo, įsigysiantis akcinės bendrovės „Mažeikių nafta“ akcijų pagal šio įstatymo  […]
*Pastaba. Pripažinti, kad Lietuvos Respublikos akcinių bendrovių “Būtingės nafta”, “Mažeikių nafta” ir “Naftotiekis” reorganizavimo įstatymo **4 straipsnio 2 dalies nuost […]
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2000.10.18, Žin., 2000, Nr. 88-2724 (2000.10.20)
**Pastaba. 2001 m. rugpjūčio 2 d. Įstatymas Nr. IX-480 4 straipsnio 1 dalį pripažino netekusia galios, buvusias 4 straipsnio 2 ir 3 dalis laiko atitinkamai 1 ir 2 dalimis […]
***Pastaba. Pripažinti, kad Lietuvos Respublikos akcinių bendrovių „Būtingės nafta“, „Mažeikių nafta“ ir „Naftotiekis“ reorganizavimo įstatymo 4 straipsnio 2 dalis (2002  […]
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2005-12-12, Žin., 2005, Nr. 146-5332 (2005-12-15)
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2000.10.18, Žin., 2000, Nr.88-2724 (2000.10.20)
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2005-12-12, Žin., 2005, Nr. 146-5332 (2005-12-15)

### 635618d5f5eb
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2007-02-08: Lietuvos Respublikos vertybinių popierių rinkos įstatymas
Register: the cited law is not in force since 2007-02-08.

---

## Lietuvos bankas 2018-05-24 nutarimas Nr. 03-86: Dėl Duomenų subjektų teisių įgyvendinimo Lietuvos banke tvarkos aprašo patvirtinimo
Citing article, whole:
>>> o, Lietuvos bankas nedelsdamas perduoda informaciją apie galimai netikslius ar neišsamius duomenis duomenis tvarkančiam duomenų valdytojui.

### xbbc6addf8c6
Tool says: the same word twice.
Details: pasikartojantis žodis ar neįmanoma data | word: duomenis

---

## Lietuvos Respublikos viešųjų įstaigų įstatymas
Citing article, whole:
3 straipsnis. Viešosios įstaigos teisės ir pareigos
1. Viešoji įstaiga įgytas civilines teises ir prisiimtas civilines pareigas įgyvendina per savo valdymo organus. Viešosios įstaigos įgytos civilinės teisės ir prisiimtos civilinės pareigos negali prieštarauti jos steigimo dokumentams ir veiklos tikslams. Viešoji įstaiga negali įgyti civilinių teisių ir prisiimti civilinių pareigų per savo dalininkus.
2. Viešajai įstaigai draudžiama:
1) verstis savo veiklos tikslų neatitinkančia veikla;
2) gauto perviršio (pelno) skirti kitiems veiklos tikslams, negu nustatyta viešosios įstaigos įstatuose;
>>> 3) perduoti viešosios įstaigos turtą jos dalininkui ar su juo susijusiam asmeniui nuosavybėn už kainą, mažesnę nei turto rinkos vertė, nustatyta pagal Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymą, taip pat patikėjimo teise ar panaudos pagrindais, išskyrus šio įstatymo 27 straipsnio 8 dalyje numatytą atvejį ir atvejus, kai turtas perduodamas viešųjų įstaigų, kurių savininkė ar dalininkė yra valstybė ar savivaldybė, išskyrus atsinaujinančių išteklių energijos ar piliečių energetikos bendrijos statusą turinčias viešąsias įstaigas, kurių pagrindinė paskirtis – mažinti energijos nepriteklių ir (ar) teikti naudą pažeidžiamiems vartotojams, dalininkui – valstybei, savivaldybei arba su jomis susijusiam asmeniui. Viešųjų įstaigų, kurių savininkė ar dalininkė yra valstybė ar savivaldybė, išskyrus atsinaujinančių išteklių energijos ar piliečių energetikos bendrijos statusą turinčias viešąsias įstaigas, kurių pagrindinė paskirtis – mažinti energijos nepriteklių ir (ar) teikti naudą pažeidžiamiems vartotojams, turtas dalininkui – valstybei, savivaldybei arba su jomis susijusiam asmeniui perduodamas Lietuvos Respublikos Vyriausybės nustatyta tvarka;
4) skolintis pinigų už palūkanas iš savo dalininko ar su juo susijusio asmens;
5) užtikrinti kitų asmenų prievolių įvykdymą.
3. Šio straipsnio 2 dalies 3 ir 4 punktuose nurodytas su viešosios įstaigos dalininku susijęs asmuo yra:
1) viešosios įstaigos dalininko fizinio asmens artimas asmuo, kaip jis apibrėžiamas šio įstatymo 16 straipsnio 1 dalyje;
2) juridinis asmuo, kuris turi daugiau kaip 1/2 balsų viešosios įstaigos dalininko – juridinio asmens dalyvių susirinkime;
3) juridinis asmuo, kurio dalyvių susirinkime daugiau kaip 1/2 balsų turi viešosios įstaigos dalininkas, šios dalies 1 ir 2 punktuose nurodyti asmenys atskirai ar kartu.
4. Viešosios įstaigos interneto svetainėje, jeigu viešoji įstaiga ją turi, skelbiamas juridinio asmens pavadinimas, teisinė forma, buveinė, juridinio asmens kodas, registras, kuriame kaupiami ir saugomi duomenys apie viešąją įstaigą. Viešoji įstaiga, kurios savininkė ar dalininkė yra valstybė ar savivaldybė, privalo turėti interneto svetainę ir joje skelbti šioje dalyje nurodytą informaciją.
5. Viešoji įstaiga privalo turėti bent vieną sąskaitą kredito ar elektroninių pinigų įstaigoje.

### a72eff75ec17
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2026-05-01: Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas
Register: the cited law is not in force since 2026-05-01.

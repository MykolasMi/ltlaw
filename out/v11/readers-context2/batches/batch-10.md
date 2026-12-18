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

## Lietuvos Respublikos 2024 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
13 straipsnis. Vyriausybės ir kitų institucijų teisės vykdant biudžetą
1. Vyriausybei arba jos įgaliotai institucijai suteikiamos teisės:
1) paskirstyti pagal asignavimų valdytojus ir investicijų projektus (investicijų projektų įgyvendinimo programas) (toliau šiame punkte – projektai) Valstybės investicijų 2024–2025 metų programoje numatytas valstybės kapitalo investicijoms skirtas lėšas, esant papildomam lėšų poreikiui ir (ar) sutaupytoms lėšoms, perskirstyti Valstybės investicijų 2024–2025 metų programoje valstybės kapitalo investicijoms skirtas lėšas projektams įgyvendinti tarp investavimo sričių, prireikus tarp valstybės veiklos sričių, asignavimų valdytojų, jų programų ir projektų pagal Valstybės investicijų 2024–2025 metų programoje numatytą paskirtį, prireikus panaudoti valstybės biudžete numatytas pažangos lėšas į Valstybės investicijų 2024–2025 metų programą įtrauktiems projektams sparčiau įgyvendinti;
2) paskirstyti Finansų ministerijos asignavimuose iš Europos Sąjungos ir kitos tarptautinės finansinės paramos lėšų finansuojamoms tęstinės veiklos priemonėms įgyvendinti numatytas lėšas valstybės biudžeto asignavimų valdytojams ir (arba) savivaldybėms;
3) perskirstyti 2024 metų pažangos lėšas, numatytas Finansų ministerijos asignavimuose 2021–2030 metų nacionalinio pažangos plano plėtros programų pažangos priemonėms įgyvendinti, kai pažangos priemonės yra patvirtintos asignavimų valdytojų, taip pat iš Europos Sąjungos ir kitos tarptautinės finansinės paramos lėšų finansuojamoms tęstinės veiklos priemonėms įgyvendinti valstybės biudžete numatytus Europos Sąjungos ir kitos tarptautinės finansinės paramos, bendrojo finansavimo lėšų ir valstybės biudžeto lėšų asignavimus tarp asignavimų valdytojų, jų programų, investavimo sričių, atsižvelgiant į programų, projektų ir fondų įgyvendinimo duomenis;
4) perskirstyti Europos Sąjungos ir kitos tarptautinės finansinės paramos lėšas, bendrojo finansavimo lėšas ir valstybės biudžeto lėšas, skirtas bendrai finansuojamų iš Europos Sąjungos lėšų projektų netinkamam finansuoti Europos Sąjungos lėšomis pirkimo ir (arba) importo pridėtinės vertės mokesčiui apmokėti, tarp pažangos ir tęstinės veiklos priemonių bei asignavimų valdytojų Europos Sąjungos ir kitos tarptautinės finansinės paramos lėšomis finansuojamiems tęstinės veiklos projektams užbaigti;
5) perskirstyti pagal sudarytas finansinių priemonių finansavimo sutartis Europos Sąjungos struktūrinių fondų lėšomis finansuotų ar finansuojamų finansinių priemonių grįžusias ir (ar) grįšiančias lėšas, įvertinus atitinkamo asignavimų valdytojo pateiktą siūlymą dėl grįžusių ir (ar) grįšiančių lėšų panaudojimo ir atsižvelgiant į tai, kad grįžusios ir (ar) grįšiančios lėšos turi būti naudojamos pagal tas pačias arba kitas finansines priemones, vadovaujantis konkrečiais Europos Sąjungos teisės aktų, reglamentuojančių Europos Sąjungos struktūrinių fondų lėšų administravimą, reikalavimais;
>>> 6) perskirstyti asignavimus, naudojamus Lietuvos Respublikos laikinojo solidarumo įnašo įstatyme nustatytam laikinojo solidarumo įnašo lėšų panaudojimo tikslui pasiekti, tarp Lietuvos Respublikos krašto apsaugos ministerijos ir Lietuvos Respublikos susisiekimo ministerijos;
7) perskirstyti valstybės biudžeto asignavimus tarp asignavimų valdytojų, jų programų, investavimo sričių, valstybės funkcijų ir ekonominės klasifikacijos straipsnių, tarp valstybės biudžeto asignavimų valdytojų ir savivaldybių pagal priimtus teisės aktus dėl įstaigų pertvarkymo, reorganizavimo, likvidavimo, funkcijų konsolidavimo, funkcijų perdavimo arba biudžetinės ar kitos įstaigos savininko teisių ir pareigų perdavimo, naujų asignavimų valdytojų atsiradimo;
8) Teisėjų tarybos teikimu 2 kartus per metus perskirstyti šio įstatymo 2 priede teismams (išskyrus Lietuvos Respublikos Konstitucinį Teismą) numatytus valstybės biudžeto asignavimus tarp teismų (išskyrus Konstitucinį Teismą), atsižvelgiant į teismų programų įgyvendinimo duomenis;
9) skirti iš Kelių priežiūros ir plėtros programos finansavimo lėšų 40 000 tūkst. eurų magistralinio kelio A14 Vilnius–Utena rekonstravimo, kapitalinio remonto darbams finansuoti, netaikant Lietuvos Respublikos kelių priežiūros ir plėtros programos finansavimo įstatymo 9 straipsnio 5 ir 6 dalyse nustatytų procentinių dydžių.
2. Šio įstatymo 4 priede nurodytoms įstaigoms, kurių vadovai yra asignavimų valdytojai, suteikiama teisė perskirstyti specialias tikslines dotacijas tarp savivaldybių ir  […]
3. Finansų ministerijai suteikiamos teisės:
1) skolintis valstybės vardu, kai yra poreikis ir kai dėl to nėra pažeidžiamos šio įstatymo 11 ir 18 straipsnių nuostatos, šiems tikslams: su valstybės skola susijusioms  […]
2) leisti įmokėtų biudžetinių įstaigų pajamų, gautos Europos Sąjungos ir kitos tarptautinės finansinės paramos laikinai laisvas lėšas grąžintinai naudoti valstybės biudže […]
3) kompensuoti Lietuvos Respublikos atstovų kelionių į Europos Sąjungos Tarybos darbo organų susitikimus išlaidas iš Finansų ministerijos asignavimuose numatytų lėšų ir į […]
4) kompensuoti 2014–2021 metų Europos ekonominės erdvės ir Norvegijos finansinių mechanizmų programų partnerių, programų operatorių ir kitų susijusių institucijų atstovų  […]
5) paskirstyti tradicinių Lietuvos bažnyčių ir religinių organizacijų vadovybėms lėšas, numatytas Finansų ministerijos asignavimuose tradicinių Lietuvos religinių bendruo […]
6) asignavimų valdytojams patvirtinus pažangos priemones, paskirstyti šio įstatymo 9 priede numatytas pažangos lėšas pažangos priemonėms įgyvendinti šio įstatymo 9 priede […]
4. Švietimo, mokslo ir sporto ministerijai suteikiamos teisės:
1) paskirstyti pagal aukštąsias mokyklas Švietimo, mokslo ir sporto ministerijos asignavimuose numatytas lėšas, skirtas studentų, 2024 metais priimamų studijuoti pagal tr […]
2) paskirstyti pagal savivaldybes ir valstybines mokyklas, vykdančias ikimokyklinio, priešmokyklinio, bendrojo ugdymo ir profesinio mokymo programas, Švietimo, mokslo ir  […]
3) paskirstyti savivaldybėms Švietimo, mokslo ir sporto ministerijos asignavimuose profesiniam orientavimui, taip pat neformaliajam vaikų švietimui numatytas lėšas, kuria […]
4) paskirstyti pagal valstybines mokslo ir studijų institucijas Švietimo, mokslo ir sporto ministerijos asignavimuose numatytas lėšas, skirtas šių institucijų tinklui opt […]
5) paskirstyti pagal savivaldybes Švietimo, mokslo ir sporto ministerijos asignavimuose numatytas lėšas, skirtas socialinę riziką patiriančių vaikų ikimokykliniam ugdymui […]
5. Krašto apsaugos ministerijai, suderinus su Finansų ministerija, suteikiamos teisės:
1) perskirstyti asignavimus tarp Krašto apsaugos ministerijos tęstinės veiklos priemonių, skirtų turtui įsigyti, mažinant asignavimus į Valstybės investicijų 2024–2025 me […]
2) naudoti strateginėms ir neliečiamosioms atsargoms kaupti viršijant Seimo patvirtintas bendras asignavimų sumas 2023 metais nepanaudotus valstybės biudžeto asignavimus, […]
3) paskirstyti savivaldybėms Krašto apsaugos ministerijos asignavimuose numatytas lėšas, skirtas privažiuojamiesiems prie krašto apsaugos objektų vietinės reikšmės keliam […]
6. Lietuvos Respublikos kultūros ministerijai, Švietimo, mokslo ir sporto ministerijai ir Lietuvos Respublikos užsienio reikalų ministerijai suteikiama teisė teikti dotac […]
7. Kultūros ministerijai suteikiama teisė paskirstyti Kultūros ministerijos asignavimuose numatytas lėšas savivaldybių viešosioms bibliotekoms knygoms ir kitiems dokument […]
8. Lietuvos Respublikos ekonomikos ir inovacijų ministerijai suteikiamos teisės:
1) skirti lėšas investuotojams, vykdant įsipareigojimus, nustatytus investicijų sutartyse, sudarytose vadovaujantis Lietuvos Respublikos investicijų įstatymo 13 straipsni […]
2) įgalioti Informacinės visuomenės plėtros komitetą vykdyti pagal 2007–2013 metų Ekonomikos augimo veiksmų programos 3 prioritetą „Informacinė visuomenė visiems“ įgyvend […]
9. Asignavimų valdytojams suteikiama teisė, suderinus su Finansų ministerija, naudoti Europos Sąjungos ir kitos tarptautinės finansinės paramos lėšų viršplanines įmokas į […]

### f82372ab7d36
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2026-06-17: Lietuvos Respublikos laikinojo solidarumo įnašo įstatymas
Register: the cited law is not in force since 2026-06-17.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos laikinojo solidarumo įnašo įstatymas; būsena – negalioja; priimtas 2023-05-09; įsigaliojo 2023-05-16; nebegalioja nuo 2026-06-17 (https://e-tar.lt/portal/lt/legalAct/e463dc90f32611ed9978886e85107ab2). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos 2024 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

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
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos archyvų įstatymas; būsena – negalioja; priimtas 1990-02-13; įsigaliojo 1990-09-01; nebegalioja nuo 1995-12-30 (https://e-tar.lt/portal/lt/legalAct/TAR.F079527298F9). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos sveikatos priežiūros įstaigų įstatymas

---

## Lietuvos Respublikos Lietuvos valstybinio komercinio banko restruktūrizavimo įstatymas
Citing article, whole:
3 straipsnis. Lietuvos valstybinio komercinio banko restruktūrizavimas
>>> ¶1 Vyriausybė restruktūrizuoja Lietuvos valstybinį komercinį banką Vyriausybės vertybinių popierių emisijos bankams restruktūrizuoti įstatymo nustatyta tvarka, tik anuliavus pagal Komercinių bankų įstatymo 34 straipsnio 6 dalį šio banko akcinį kapitalą.

### 11c7a0f71622
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2009-08-04: Lietuvos Respublikos Vyriausybės vertybinių popierių emisijos bankams restruktūrizuoti įstatymas
Register: the cited law is not in force since 2009-08-04.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos Vyriausybės vertybinių popierių emisijos bankams restruktūrizuoti įstatymas; būsena – negalioja; priimtas 1996-06-18; įsigaliojo 1996-06-22; nebegalioja nuo 2009-08-04 (https://e-tar.lt/portal/lt/legalAct/TAR.E9A0FF83557A). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos Lietuvos valstybinio komercinio banko restruktūrizavimo įstatymas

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
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos buhalterinės apskaitos pagrindų įstatymas; būsena – negalioja; priimtas 1992-06-18; įsigaliojo 1993-01-01; nebegalioja nuo 2002-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.F15B67B048EB). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos specialios paskirties akcinės bendrovės "Lietuvos energija" reorganizavimo įstatymas

---

## Lietuvos Respublikos akcinių bendrovių įstatymas
Citing article, whole:
12 straipsnis. Likvidatoriaus įgaliojimai
1. Likvidatorius turi bendrovės valdybos teises ir pareigas. Jis atstovauja likviduojamai bendrovei teisme, santykiuose su valstybinėmis valdžios ir valdymo institucijomis, kitais juridiniais ir fiziniais asmenimis.
2. Bendrovės likvidatorius:
1) atlieka materialinių, finansinių vertybių inventorizaciją ir surašo jų priėmimo aktą, sudaro likvidavimo laikotarpio pradžios bendrovės finansinę atskaitomybę (likvidavimo balansą);
2) baigia vykdyti prievoles pagal anksčiau sudarytus sandorius ir sudaro naujus sandorius pagal savo kompetenciją;
3) baigia sandorius su bendrovės kreditoriais ir debitoriais;
4) paskirsto akcininkams likusį bendrovės turtą;
5) sudaro bendrovės likvidavimo aktą;
6) kreipiasi į Vertybinių popierių komisiją, kad ši išregistruotų akcijas (panaikintų akcijų įregistravimą), jei akcinė bendrovė likviduojama
>>> 7) perduoda likviduotos bendrovės dokumentus saugoti Archyvų įstatymo nustatyta tvarka
8) pateikia Lietuvos Respublikos įmonių rejestro tvarkytojui dokumentus, reikalingus likviduotą bendrovę išregistruoti iš Lietuvos Respublikos įmonių rejestro.
3. Jei bendrovės likvidavimas trunka keletą metų, po kiekvienų ūkinių metų pabaigos per 3 mėnesius likvidatorius sudaro metinę finansinę atskaitomybę ir likvidavimo ataskaitą. Su šiais dokumentais turi teisę susipažinti visi akcininkai ir tiesiogiai suinteresuoti tretieji asmenys.
4. Likvidatorius yra atsakingas bendrovei ir tretiesiems asmenims už nuostolius, kurie susidarė dėl jo kaltės.
5. Akcininkai, turintys akcijų, kurių nominali vertė sudaro ne mažiau kaip 1/10 įstatinio kapitalo, turi teisę kreiptis į teismą pakeisti likvidatorių.
III SKIRSNIS
BENDROVĖS BEI AKCININKŲ TEISĖS IR PAREIGOS

### 880fd024d903
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 1995-12-30: Lietuvos Respublikos archyvų įstatymas
Register: the cited law is not in force since 1995-12-30.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos archyvų įstatymas; būsena – negalioja; priimtas 1990-02-13; įsigaliojo 1990-09-01; nebegalioja nuo 1995-12-30 (https://e-tar.lt/portal/lt/legalAct/TAR.F079527298F9). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos akcinių bendrovių įstatymas

---

## Lietuvos banko valdyba 2008-01-24 nutarimas Nr. 7: Dėl Minimalių banko strateginio veiklos plano sudarymo reikalavimų patvirtinimo
Citing article, whole:
>>> 2.2. Lietuvos banko valdybos 2004 m. sausio 29 d. nutarimą Nr. 4 „Dėl Lietuvos banko valdybos

### x6eedf3f48a2
Tool says: the date of a cited EU act differs from other citations.
Details: cituojamo akto data ar numeris nesutampa | cited: 2004-01-29, key: ['LT', 'nutarim', '4', 2004], issuer: lietuvos banko valdybos, dates: {'2004-01-29': 1, '2004-02-12': 1}
Adopted / register number of the citing law: Lietuvos banko valdyba 2008-01-24 nutarimas Nr. 7: Dėl Minimalių banko strateginio veiklos plano sudarymo reikalavimų patvirtinimo

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
8 straipsnis. Seimo nario įgaliojimų nutrūkimas
1. Seimo nario įgaliojimai nutrūksta, kai:
1) pasibaigia įgaliojimų laikas arba susirenka į pirmąjį posėdį pirmalaikiuose rinkimuose išrinktas Seimas;
2) jis miršta;
3) jis atsistatydina rašytiniu pareiškimu;
4) teismas pripažįsta jį neveiksniu;
5) Seimas panaikina jo mandatą apkaltos proceso tvarka;
>>> 6) rinkimai pripažįstami negaliojančiais arba šiurkščiai pažeidžiamas Seimo rinkimų įstatymas;
7) jis išrinkus Europos Parlamento nariu, savivaldybės tarybos nariu ar meru neatsisako Europos Parlamento nario, savivaldybės tarybos nario ar mero mandato, pereina dirbti arba neatsisako darbo, nesuderinamo su Konstitucijos 60 straipsnio 1 dalies ir šio statuto 6 straipsnio 1 dalies reikalavimais.
8) jis netenka Lietuvos Respublikos pilietybės.
2. Seimo nutarimas nutraukti Seimo nario įgaliojimus Konstitucijos 63 straipsnio 7 punkte ir šio straipsnio 1 dalies 7 punkte numatytais pagrindais priimamas daugiau kaip pusės visų Seimo narių balsų dauguma.
ANTRASIS SKIRSNIS
SEIMO NARIO VEIKLA

### 8471a3c04943
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2022-09-01: Lietuvos Respublikos Seimo rinkimų įstatymas
Register: the cited law is not in force since 2022-09-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos Seimo rinkimų įstatymas; būsena – negalioja; priimtas 1992-07-09; įsigaliojo 1992-07-09; nebegalioja nuo 2022-09-01 (https://e-tar.lt/portal/lt/legalAct/TAR.06267D86738E). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

---

## Lietuvos Respublikos policijos rėmėjų įstatymas
Citing article, whole:
7 straipsnis. Priėmimas į policijos rėmėjus
1. Policijos rėmėju gali būti ne jaunesnis kaip 16 metų lietuvių kalbą mokantis Lietuvos Respublikos pilietis ar Lietuvos Respublikoje nuolat gyvenantis kitos Europos Sąjungos valstybės narės pilietis, turintis ne žemesnį kaip vidurinį išsilavinimą, pagal asmenines ir moralines savybes tinkantys būti policijos rėmėjais. Lietuvos Respublikoje nuolat gyvenantis kitos Europos Sąjungos valstybės narės pilietis yra asmuo, kuris yra deklaravęs gyvenamąją vietą Lietuvos Respublikoje ir kurio duomenys apie gyvenamąją vietą Lietuvos Respublikoje įrašyti Lietuvos Respublikos gyventojų registre.
2. Norintis tapti policijos rėmėju asmuo pateikia prašymą policijos įstaigos ar jos struktūrinio padalinio vadovui. Prašyme jis įsipareigoja vykdyti šiame įstatyme nustatytus policijos rėmėjui keliamus reikalavimus. Lietuvos šaulių sąjungos, kitų asociacijų, kurių įstatuose viena iš funkcijų numatyta teisės pažeidimų prevencija, vadovai gali pateikti rekomenduojamų būti policijos rėmėjais asmenų sąrašus kartu su sąraše esančių asmenų prašymais tapti policijos rėmėjais.
3. Prieš įrašant asmenį į policijos rėmėjų sąrašą, tikrinama, ar pretendentas atitinka policijos rėmėjams keliamus reikalavimus. Atitinkančiam policijos rėmėjams keliamus reikalavimus asmeniui organizuojamas mokymas, jį baigęs, šis asmuo laiko egzaminą.
4. Policijos rėmėju negali būti:
>>> 1) už tyčinį nusikaltimą nuteistas asmuo, kol nepraėjo 5 metai nuo teistumo išnykimo ar panaikinimo, už neatsargų nusikaltimą nuteistas asmuo, kol teistumas neišnyko arba nebuvo panaikintas, už baudžiamąjį nusižengimą nuteistas asmuo, jeigu nuo apkaltinamojo nuosprendžio įsiteisėjimo dienos nepraėjo 3 metai, taip pat asmuo, kuriam Lietuvos Respublikos organizuoto nusikalstamumo užkardymo įstatymo nustatyta tvarka taikomi teismo įpareigojimai;
2) asmuo, kuris anksčiau dirbo statutiniu valstybės tarnautoju, teisėju, notaru, prokuroru, advokatu, antstoliu ar krašto apsaugos sistemoje ir buvo atleistas atitinkamai už pareigūno vardo pažeminimą, teisėjo vardą žeminantį poelgį, notarų profesinės etikos ir tarnybinius nusižengimus, prokuroro vardo pažeminimą, advokato profesinės etikos bei profesinės veiklos pažeidimus, antstolio profesinės ar tarnybinės veiklos pažeidimus ar kario vardą arba krašto apsaugos sistemos institucijas žeminančius teisės pažeidimus ir nuo šio atleidimo dienos nepraėjo 5 metai;
3) asmuo, kuris yra įstatymų nustatyta tvarka uždraustos organizacijos narys.
5. Patenkinus šio straipsnio 2 dalyje nurodytą prašymą, norintis tapti policijos rėmėju asmuo policijos įstaigos vadovo įsakymu įrašomas į policijos rėmėjų sąrašą ir pasirašo 3 metų savanoriškos veiklos sutartį, kurioje raštu pasižada neatlygintinai padėti policijai šiame įstatyme ir Policijos rėmėjų nuostatuose nustatytomis sąlygomis ir pagrindais. Praėjus 3 metų laikotarpiui, jeigu policijos rėmėjas aktyviai ir be pažeidimų vykdė jam keliamas užduotis ir baigė kvalifikacijos tobulinimo kursus, sutarties galiojimas pratęsiamas tam pačiam laikotarpiui. Apie nepatenkintą prašymą tapti policijos rėmėju pranešama prašymo pateikėjui ir jį rekomendavusiai organizacijai.
6. Jaunųjų policijos rėmėjų priėmimo ir atleidimo tvarka reglamentuojama policijos generalinio komisaro įsakymu.

### 1f0f883a5f92
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2020-07-01: Lietuvos Respublikos organizuoto nusikalstamumo užkardymo įstatymas
Register: the cited law is not in force since 2020-07-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos organizuoto nusikalstamumo užkardymo įstatymas; būsena – negalioja; priimtas 1997-07-01; įsigaliojo 1997-07-23; nebegalioja nuo 2020-07-01 (https://e-tar.lt/portal/lt/legalAct/TAR.67E8ECAA4910). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos policijos rėmėjų įstatymas

---

## Lietuvos Respublikos finansinių priemonių rinkų įstatymas
Citing article, long: the part in question whole, the rest shortened:
102 straipsnis. Priežiūros institucijos teisės nagrinėjant finansinių priemonių rinką reglamentuojančių teisės aktų pažeidimus
1. Priežiūros institucija organizuoja ir atlieka patikrinimus, kad nustatytų, ar laikomasi šio įstatymo ir kitų teisės aktų, kurių laikymosi priežiūra priskirta priežiūro […]
2. Reikalavimai priežiūros institucijos rengiamiems patikrinimams nustatyti Lietuvos banko įstatymo 42^1 straipsnyje. Atlikdami patikrinimą, priežiūros institucijos tarna […]
3. Priežiūros institucija Lietuvos banko įstatymo nustatyta tvarka finansų maklerio įmonei, finansų patarėjo įmonei, trečiosios valstybės įmonės filialui, rinkos operator […]
1) laikinai sustabdyti arba nutraukti prekybą reguliuojamoje rinkoje ar kitoje prekybos vietoje arba finansinių priemonių įtraukimą į prekybą reguliuojamoje rinkoje ar ki […]
2) per jos nustatytą terminą pašalinti finansinių priemonių rinką reglamentuojančių teisės aktų pažeidimus ar veiklos trūkumus;
3) sustabdyti arba nutraukti konkrečios finansinės priemonės platinimą ar prekybą ja;
4) nutraukti ar sustabdyti profesinės veiklos, susijusios su investicinėmis ir (ar) papildomomis paslaugomis, teikimą;
5) atkurti iki finansinių priemonių rinką reglamentuojančių teisės aktų pažeidimo buvusią padėtį;
6) finansų maklerio įmonei turėti nuosavų lėšų, kurios viršytų šiame įstatyme ir Reglamente (ES) 2019/2033 nustatytus nuosavų lėšų reikalavimus;
7) pagerinti vidaus kontrolės ir (arba) rizikos valdymo procesus;
8) parengti ir įgyvendinti per jos nustatytą terminą jai priimtiną nustatytų pažeidimų ir (ar) trūkumų pašalinimo priemonių planą;
9) suformuoti papildomus specialiuosius atidėjinius arba tinkamai įvertinti turtą pagal kapitalo reikalavimus;
10) nevykdyti tam tikros veiklos, nesudaryti tam tikrų sandorių, sumažinti tokios veiklos arba sandorių apimtis arba sumažinti investicijas į veiklą, kuri kelia pernelyg  […]
11) sumažinti su finansų maklerio įmonės veikla, produktais ir sistemomis, įskaitant tretiesiems asmenims perduotą veiklą, susijusias rizikas;
12) sumažinti kintamąją atlygio dalį kaip procentinę grynųjų pajamų dalį, mokamą finansų maklerio įmonės vadovams ir darbuotojams, jeigu tai nesuderinama su patikimos kap […]
13) naudoti finansų maklerio įmonės grynąjį pelną nuosavoms lėšoms didinti;
14) apriboti arba nutraukti pelno paskirstymą finansų maklerio įmonės akcininkams arba palūkanų mokėjimą finansų maklerio įmonės išleistų ne nuosavybės vertybinių popieri […]
15) jai pateikti papildomą informaciją, reikalingą priežiūros funkcijoms atlikti, arba ją teikti dažniau;
16) vykdyti papildomus likvidumo reikalavimus;
17) viešai atskleisti papildomą informaciją;
18) vykdyti papildomus reikalavimus dėl veiklos rizikos ribojimo;
19) įpareigoti sumažinti tam tikrą poziciją arba riziką;
20) įpareigoti finansų maklerio įmonę ar rinkos operatorių pakeisti vadovą;
21) kai nustatoma, kad dėl pažeidimo buvo gautas pelnas ar išvengta nuostolių, nurodyti atlyginti nukentėjusiesiems padarytą žalą;
22) nutraukti Reglamente (ES) Nr. 1286/2014 nustatytų reikalavimų neatitinkančio pagrindinės informacijos investuotojams dokumento viešą skelbimą bei teikimą investuotoja […]
22^1) finansų maklerio įmonei naudoti didesnius multiplikatoriaus koeficientus, kaip tai nurodyta Reglamente (ES) 2019/2033;
22^2) sustiprinti tvarką, procesus, mechanizmus ir strategijas, įdiegtus pagal šio įstatymo 14^1 ir 16 straipsnius;
22^3) per vienus metus pateikti priežiūros reikalavimų pagal šį įstatymą ir Reglamentą (ES) 2019/2033 vykdymo planą, nustatyti galutinį to plano įgyvendinimo terminą ir p […]
22^4) sumažinti finansų maklerio įmonės tinklo ir informacinių sistemų saugumui kylančią riziką, kad būtų užtikrintas jų procesų, duomenų ir turto slaptumas, vientisumas  […]
22^5) sustabdyti finansų maklerio įmonių vykdomą bet kokių emitentų remiamų tyrimų, kurie buvo rengiami nesilaikant emitentų remiamiems tyrimams taikomo ES elgesio kodeks […]
22^6) sumažinti pozicijas pagrindinės sandorio šalies atžvilgiu arba jas perskirstyti savo tarpuskaitos sąskaitose pagal Reglamento (ES) Nr. 648/2012 7a straipsnį, jeigu  […]
23) pateikti priežiūros institucijai reikalavimų laikymosi atkūrimo planą, parengtą pagal šio įstatymo ir Reglamento (ES) Nr. 575/2013 reikalavimus, ir nustatyti galutinį […]
24) atlikti kitus veiksmus arba neatlikti tam tikrų veiksmų, kad būtų pašalinti teisės aktų pažeidimai ar veiklos trūkumai.
4. Šio straipsnio 3 dalyje nustatyti privalomi nurodymai gali būti duodami, kai yra bent vienas iš šių pagrindų:
1) priežiūros institucija nustato arba turi pagrindą įtarti teisės aktų, kurių laikymosi priežiūra priskirta jos kompetencijai, pažeidimus arba finansų maklerio įmonės, f […]
2) priežiūros institucija turi duomenų, kad per ateinančius 12 mėnesių teisės aktai, kurių laikymosi priežiūra priskirta jos kompetencijai, gali būti pažeisti;
3) kyla grėsmė finansų maklerio įmonės, finansų patarėjo įmonės, trečiosios valstybės įmonės filialo, rinkos operatoriaus, informacijos apie sandorius paslaugų teikėjo ar […]
5. Pagal šio straipsnio 3 dalies 6 ir 16 punktus nustatant tinkamą individualaus nuosavų lėšų reikalavimo dydį, taip pat papildomus likvidumo reikalavimus, atsižvelgiama  […]
6. Šio straipsnio 4 dalies 1 ir 3 punktuose nurodytais atvejais priežiūros institucija, mutatis mutandis vadovaudamasi Lietuvos banko įstatymo 42^1 straipsnyje teismo lei […]
7. Priežiūros institucija, nustačiusi, kad finansų maklerio įmonė, kuriai taikomas šio įstatymo 14 straipsnio 2 dalyje nurodytas reikalavimas, pažeidžia šio įstatymo, Reg […]
1) įgyvendinti vieną ar daugiau gaivinimo plane, parengtame pagal Finansinio tvarumo įstatymo 4–11 straipsnių nuostatas, nustatytų procedūrų ar priemonių arba gaivinimo p […]
2) parengti ir įgyvendinti per priežiūros institucijos nustatytą terminą jai priimtiną finansų maklerio įmonės veiklos pakeitimo priemonių planą;
3) sušaukti finansų maklerio įmonės visuotinį akcininkų susirinkimą ir jame svarstyti priežiūros institucijos pasiūlytus klausimus. Jeigu finansų maklerio įmonės organai  […]
4) nušalinti arba pakeisti vieną ar daugiau finansų maklerio įmonės vadovų ar asmenų, priklausančių finansų maklerio įmonės vyresniajai vadovybei, jeigu priežiūros instit […]
5) parengti derybų dėl skolos restruktūrizavimo su kai kuriais ar visais savo kreditoriais planą, vadovaujantis gaivinimo planu;
6) pakeisti finansų maklerio įmonės verslo strategiją;
7) pakeisti finansų maklerio įmonės teisinę ir organizacinę ar veiklos struktūrą.
8. Kai šio straipsnio 7 dalyje nustatyti privalomi nurodymai duodami finansų maklerio įmonei, kuriai taikomas šio įstatymo 14 straipsnio 2 dalyje nurodytas reikalavimas i […]
9. Finansų maklerio įmonė, finansų patarėjo įmonė, trečiosios valstybės įmonės filialas, rinkos operatorius, centrinis depozitoriumas, įgaliotas konsultantas, gyvybės dra […]
10. Priežiūros institucija, nustačiusi, kad finansų maklerio įmonė, kuriai taikomas šio įstatymo 14 straipsnio 2 dalyje nurodytas reikalavimas, atitinka šio straipsnio 7  […]
10^1. Taikydama šio straipsnio 3 dalies 15 punktą, priežiūros institucija gali nustatyti reikalavimus finansų maklerio įmonėms teikti papildomą informaciją arba ją teikti dažniau, nei nurodyta Reglamente (ES) 2019/2033, jeigu teiktina informacija nedubliuojama ir tenkinama viena iš šių sąlygų:
1) taikomas vienas iš šio straipsnio 4 dalies 1 ir 2 punktuose nurodytų pagrindų;
2) priežiūros institucijos vertinimu, būtina rinkti duomenis, kuriais būtų galima įrodyti, kad yra šio straipsnio 4 dalies 2 punkte nurodytas pagrindas;
>>> 3) papildomos informacijos reikalaujama atliekant šio įstatymo [[152 straipsnyje]] nurodytą priežiūrinį tikrinimą ir vertinimą.
10^2. Šio straipsnio 10^1 dalies tikslais informacija laikoma dubliuojama, kai priežiūros institucija jau turi tokią pat arba iš esmės tokią pat informaciją ar kai prieži […]
11. Jeigu pagal šį įstatymą pritaikomos finansų maklerio įmonės veiklą ribojančios priemonės ar iškeliama finansų maklerio įmonės likvidavimo byla, kaip jie suprantami pa […]
12. Priežiūros institucija gali prašyti, kad valstybių narių priežiūros institucijos atliktų reikalingus patikrinimus šių valstybių teritorijoje ir kad tokiuose patikrini […]
13. Priežiūros institucija gali kreiptis į Europos vertybinių popierių ir rinkų instituciją, kai kitos valstybės narės priežiūros institucija:
1) laiku neatsako į prašymą dėl informacijos pateikimo arba atsisako pateikti informaciją;
2) laiku neatsako į prašymą bendradarbiauti vykdant priežiūrą, atliekant patikrinimą, kaip nustatyta šio įstatymo 96 straipsnyje, arba šį prašymą atmeta;
3) laiku neatsako į prašymą leisti priežiūros institucijos tarnautojams dalyvauti atliekant patikrinimą šios valstybės narės teritorijoje arba jį atmeta.
14. Priežiūros institucija, spręsdama dėl privalomų nurodymų davimo pagal šio straipsnio 7 dalį, taip pat turi vadovautis taikytinais Europos Sąjungos teisės aktais.
15. Priežiūros institucija pertvarkymo instituciją informuoja apie papildomo kapitalo reikalavimo dydžius, nustatytus pagal šio straipsnio 3 dalies 6 punktą.

Cited law (Lietuvos Respublikos finansinių priemonių rinkų įstatymas): there is no heading „152 straipsnis“ in the law today.
Straipsnio „152 straipsnis“ antraštės puslapyje NĖRA. Gretimi rasti straipsniai: - (iš viso antraščių: 122).

### 463602c1a742
Tool says: the cited place does not exist in the same law.
Details: „152 straipsnyje“ → Lietuvos Respublikos finansinių priemonių rinkų įstatymas 152
Reference: „152 straipsnyje“ at 102 str. 10^1 d. 3 p.
COMPLETE list of the article numbers printed on the official page of the cited law (121), read to the end; 152 is not among them: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 14^1, 14^2, 15, 15^3, 15^4, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 29^1, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 41^1, 41^2, 41^3, 41^4, 42, 43, 44, 44^1, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 87, 88, 89, 90, 91, 91^1, 91^2, 91^3, 91^4, 91^5, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 107^1, 108, 109, 110, 111, 111^1, 112, 113, 114
Adopted / register number of the citing law: Lietuvos Respublikos finansinių priemonių rinkų įstatymas

---

## Baudžiamasis kodeksas
Citing article, whole:
81 straipsnis. Skyriaus nuostatų taikymas
1. Šio skyriaus nuostatos taikomos asmenims, kuriems nusikalstamos veikos padarymo metu nebuvo suėję aštuoniolika metų.
>>> 2. Šio kodekso [[90-94 straipsnių]] nuostatos, taip pat 82 straipsnio 1 dalies 1, 2, 3 ir 5 punktuose numatytos auklėjamojo poveikio priemonės gali būti taikomos asmeniui, kuriam nusikalstamos veikos padarymo metu buvo suėję aštuoniolika metų, tačiau nebuvo suėję dvidešimt vieneri metai, jeigu teismas, atsižvelgęs į padarytos nusikalstamos veikos pobūdį, motyvus bei kitas bylos aplinkybes, o prireikus – į specialisto paaiškinimus ar išvadą, nusprendžia, kad toks asmuo pagal socialinę brandą prilygsta nepilnamečiui ir baudžiamosios atsakomybės ypatumų taikymas jam atitiktų šio kodekso 80 straipsnyje numatytą paskirtį.

Cited law (Baudžiamasis kodeksas), 94 straipsnis today:
94 straipsnis. Neteko galios nuo 2012-07-01.
¶1 XII SKYRIUS
¶2 Baudžiamosios atsakomybės senatis

### 15987de52dd6
Tool says: the cited place of the same law has been repealed.
Details: „90-94 straipsnių“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas 94
Reference: „90-94 straipsnių“ at 81 str. 2 d.
The official page marks 94 as repealed from 2012-07-01.
Adopted / register number of the citing law: Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas

---

## Lietuvos Respublikos viešųjų ir privačių interesų derinimo įstatymas
Citing article, whole:
5 straipsnis. Deklaracijos pateikimas
1. Deklaruojantys asmenys privalo pateikti deklaraciją VTEK nustatyta tvarka elektroninėmis priemonėmis, išskyrus šiame straipsnyje numatytas išimtis.
2. Deklaracijos pateikiamos nedelsiant, bet ne vėliau kaip per 30 kalendorinių dienų, po deklaruojančio asmens išrinkimo, priėmimo ar paskyrimo į pareigas dienos arba po deklaruojančio asmens statuso įgijimo dienos.
3. Asmenys, pretenduojantys dirbti valstybinėje tarnyboje (išskyrus šio straipsnio 4 ir 5 dalyse nurodytus asmenis), kartu su pretendento dokumentais pateikia deklaraciją institucijos ar įstaigos, kurioje pretenduoja dirbti, reikalavimu. Pateikti deklaraciją gali būti reikalaujama, jei pareigoms, į kurias asmuo pretenduoja, priskirtos funkcijos yra susijusios su valstybės ar savivaldybių biudžetų ir valstybės pinigų fondų lėšų valdymu, valstybės ir savivaldybių turto valdymu, naudojimu ir disponavimu juo, administracinių sprendimų rengimu bei priėmimu ar viešųjų paslaugų teikimu.
>>> 4. Kandidatai į Seimo narius, Respublikos Prezidentus, Europos Parlamento narius, savivaldybių tarybų narius deklaraciją pateikia atitinkamai Lietuvos Respublikos Seimo rinkimų įstatymo, Lietuvos Respublikos Prezidento rinkimų įstatymo, Lietuvos Respublikos rinkimų į Europos Parlamentą įstatymo, Lietuvos Respublikos savivaldybių tarybų rinkimų įstatymo nustatytais atvejais per Privačių interesų registrą.
5. Asmenys, kurių duomenys įstatymų nustatyta tvarka yra įslaptinti ir (arba) kurie vykdo žvalgybą, kontržvalgybą arba kriminalinę žvalgybą, arba asmenys, pretenduojantys į šias pareigas, deklaraciją pateikia institucijos ar įstaigos, kurioje eina pareigas ar į kurią pretenduoja, vadovui ar jo įgaliotam asmeniui šios institucijos ar įstaigos nustatyta tvarka ir terminais.
6. Perkančiųjų subjektų pirkimų komisijų nariai, asmenys, perkančiųjų subjektų vadovų paskirti atlikti supaprastintus pirkimus, ir perkančiųjų subjektų atliekamų pirkimų procedūrose dalyvaujantys ekspertai, pirkimo iniciatoriai deklaraciją pateikia arba patikslina iki dalyvavimo pirkimų procedūrose pradžios, joje nurodydami savo pareigas, atliekamas pirkimų procedūrose, ir pagal šio įstatymo 6 straipsnio 1 ir 2 dalis deklaruotinus duomenis. Perkančiųjų subjektų pirkimų komisijų nariai, asmenys, perkančiųjų subjektų vadovų paskirti atlikti supaprastintus pirkimus, perkančiųjų subjektų atliekamų pirkimų procedūrose dalyvaujantys ekspertai, pirkimo iniciatoriai, nepateikę deklaracijos, neturi teisės dalyvauti pirkimų procedūrose ir turi būti atšaukti iš atitinkamų pareigų.
7. Su deklaruojančio asmens pateiktomis VTEK saugomomis deklaracijomis ir Privačių interesų registre tvarkomais duomenimis turi teisę susipažinti Valstybinė mokesčių inspekcija prie Lietuvos Respublikos finansų ministerijos, teisėsaugos, audito, kontrolės institucijos ir kiti asmenys, kurie pagal įstatymus turi teisę susipažinti su tokia informacija.

### 1e52d44501d8
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2022-09-01: Lietuvos Respublikos Seimo rinkimų įstatymas
Register: the cited law is not in force since 2022-09-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos Seimo rinkimų įstatymas; būsena – negalioja; priimtas 1992-07-09; įsigaliojo 1992-07-09; nebegalioja nuo 2022-09-01 (https://e-tar.lt/portal/lt/legalAct/TAR.06267D86738E). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos viešųjų ir privačių interesų derinimo įstatymas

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
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

---

## Lietuvos Respublikos geriamojo vandens tiekimo ir nuotekų tvarkymo įstatymas
Citing article, long: the part in question whole, the rest shortened:
16 straipsnis. Geriamojo vandens tiekimo ir nuotekų tvarkymo infrastruktūros statyba, priežiūra ir naudojimas
1. Geriamojo vandens tiekimo ir nuotekų tvarkymo, paviršinių nuotekų tvarkymo infrastruktūros ir jos objektų statyba savivaldybės teritorijoje vykdoma laikantis šio įstat […]
2. Geriamojo vandens tiekimo ir nuotekų tvarkymo infrastruktūros objektų statyba, jeigu objektų statytojas (užsakovas) nėra viešasis vandens tiekėjas, regioninis viešasis […]
3. Paviršinių nuotekų tvarkymo infrastruktūros objektų statyba, jeigu objektų statytojas (užsakovas) yra ne paviršinių nuotekų tvarkytojas ar ne savivaldybės institucija, […]
4. Geriamojo vandens tiekimo ir (arba) nuotekų tvarkymo infrastruktūra, skirta viešajam geriamojo vandens tiekimui ir nuotekų tvarkymui, nuosavybės teise turi priklausyti […]
5. Paviršinių nuotekų tvarkymo infrastruktūra nuosavybės teise turi priklausyti paviršinių nuotekų tvarkytojui.
6. Kai geriamojo vandens tiekimo ir (arba) nuotekų tvarkymo, paviršinių nuotekų tvarkymo infrastruktūra nuosavybės teise priklauso ne viešajam vandens tiekėjui arba regio […]
1) iki 2027 m. gruodžio 31 d. perimta arba išperkama viešojo vandens tiekėjo, regioninio viešojo vandens tiekėjo ar paviršinių nuotekų tvarkytojo vadovaujantis Geriamojo  […]
2) jeigu dėl geriamojo vandens tiekimo ir nuotekų tvarkymo infrastruktūros ar paviršinių nuotekų tvarkymo infrastruktūros išpirkimo arba perdavimo viešojo vandens tiekėjo […]
7. Asmenys, kurie nėra geriamojo vandens tiekėjai, tačiau jiems nuosavybės teise priklausanti geriamojo vandens tiekimo ir (arba) nuotekų tvarkymo infrastruktūra neperduo […]
8. Jeigu juridiniam asmeniui neišduodama licencija arba geriamojo vandens tiekėjo ir nuotekų tvarkytojo licencijos galiojimas panaikinamas ir dėl to abonentai ir (ar) var […]
9. Viešasis vandens tiekėjas, regioninis viešasis vandens tiekėjas ir (arba) paviršinių nuotekų tvarkytojas, vadovaudamiesi šio straipsnio 11 dalyje nurodytais tinkamumo  […]
10. Geriamojo vandens tiekimo ir (arba) nuotekų tvarkymo, paviršinių nuotekų tvarkymo infrastruktūros savininkas (ar jo įgaliotas atstovas) savo iniciatyva turi teisę tei […]
11. Geriamojo vandens tiekimo ir (arba) nuotekų tvarkymo, paviršinių nuotekų tvarkymo infrastruktūros tinkamumo kriterijai:
1) geriamojo vandens tiekimo ir (arba) nuotekų tvarkymo, paviršinių nuotekų tvarkymo infrastruktūra ir teisė į ją yra registruoti Lietuvos Respublikos nekilnojamojo turto […]
2) geriamojo vandens tiekimo ir (arba) nuotekų tvarkymo, paviršinių nuotekų tvarkymo infrastruktūros techninė būklė atitinka Statybos įstatyme ir jo įgyvendinamuosiuose t […]
3) geriamojo vandens tiekimo ir (arba) nuotekų tvarkymo, paviršinių nuotekų tvarkymo infrastruktūra prijungta prie savivaldybei ar viešajam vandens tiekėjui arba regionin […]
12. Geriamojo vandens tiekimo ir (arba) nuotekų tvarkymo, paviršinių nuotekų tvarkymo infrastruktūros reikalingumo kriterijai:
1) geriamojo vandens tiekimo ir (arba) nuotekų tvarkymo, paviršinių nuotekų tvarkymo infrastruktūra yra aglomeracijoje arba savivaldybės viešojoje geriamojo vandens tieki […]
2) viešasis vandens tiekėjas, regioninis viešasis vandens tiekėjas arba paviršinių nuotekų tvarkytojas įvertina geriamojo vandens tiekimo ir (arba) nuotekų tvarkymo, pavi […]
>>> 13. Išperkamų geriamojo vandens tiekimo ir (arba) nuotekų tvarkymo, paviršinių nuotekų tvarkymo infrastruktūros objektų vertę, išskyrus Geriamojo vandens tiekimo ir nuotekų tvarkymo infrastruktūros objektų perėmimo arba išpirkimo tvarkos apraše numatytus atvejus, nustato nepriklausomi turto arba verslo vertintojai (toliau – turto vertintojai) Turto ir verslo vertinimo pagrindų įstatymo nustatyta tvarka.
14. Turto vertintoją Viešųjų pirkimų įstatyme nustatyta tvarka parenka ir sutartį su turto vertintoju dėl geriamojo vandens tiekimo ir (arba) nuotekų tvarkymo, paviršinių […]
15. Jeigu dėl šio straipsnio 6 dalyje nurodytų geriamojo vandens tiekimo ir nuotekų tvarkymo, paviršinių nuotekų tvarkymo infrastruktūros perdavimo ir (arba) jos naudojim […]
16. Kai dėl šio straipsnio 6 dalyje nurodytų geriamojo vandens tiekimo ir (arba) nuotekų tvarkymo, paviršinių nuotekų tvarkymo infrastruktūros išpirkimo, perdavimo ir (ar […]
17. Prašymą nustatyti geriamojo vandens tiekimo ir (arba) nuotekų tvarkymo, paviršinių nuotekų tvarkymo infrastruktūros naudojimo sąlygas ir tvarką teismui teikia viešasi […]
18. Teismas, priėmęs sprendimą nustatyti geriamojo vandens tiekimo ir (arba) nuotekų tvarkymo, paviršinių nuotekų tvarkymo infrastruktūros naudojimo sąlygas ir tvarką, ka […]
19. Geriamojo vandens tiekimo ir nuotekų tvarkymo infrastruktūra, vandentiekio įvadai ir (arba) nuotekų išvadai įrengiami viešojo geriamojo vandens tiekimo teritorijoje ( […]
20. Geriamojo vandens tiekimo ir nuotekų tvarkymo infrastruktūra naudojama, geriamojo vandens naudojimo įrenginiai, geriamajam vandeniui tiekti reikalingos komunikacijos  […]
21. Geriamojo vandens tiekimo ir nuotekų tvarkymo, paviršinių nuotekų tvarkymo infrastruktūros objekto savininkas yra atsakingas už geriamojo vandens tiekimo ir nuotekų t […]
22. Bešeimininkės infrastruktūros, naudojamos viešosioms geriamojo vandens tiekimo ir (arba) nuotekų tvarkymo paslaugoms teikti, eksploatavimo ir remonto sąnaudas apmoka  […]
23. Asmenims, kurie savo geriamojo vandens naudojimo įrenginius, geriamajam vandeniui tiekti reikalingas komunikacijas ir (arba) nuotekų tvarkymo, paviršinių nuotekų tvar […]
24. Geriamojo vandens tiekimo ir nuotekų tvarkymo infrastruktūra prižiūrima, geriamojo vandens apskaitos prietaisai ir (arba) nuotekų apskaitos prietaisai įrengiami, priž […]
25. Jeigu geriamojo vandens tiekėjo įgaliotas atstovas, norėdamas atlikti geriamojo vandens apskaitos prietaisų ir (arba) nuotekų apskaitos prietaisų, geriamojo vandens t […]
26. Geriamojo vandens tiekimo ir nuotekų tvarkymo infrastruktūros priežiūros metu nustačius, kad geriamojo vandens apskaitos prietaisas ir (ar) nuotekų apskaitos prietais […]
27. Draudžiama nutraukti geriamojo vandens tiekimą ir (arba) nuotekų tvarkymą daugiabučiams namams dėl atskirų namo butų savininkų (nuomininkų) skolų už suvartotą geriamą […]
28. Prioritetinių patalpų valdytojai (savininkai) ar jų paskirti prižiūrėtojai yra atsakingi už šių patalpų vidaus vandentiekio sistemų rizikos vertinimą.

### 58ff64eebbb0
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2026-05-01: Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas
Register: the cited law is not in force since 2026-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas; būsena – negalioja; priimtas 1999-05-25; įsigaliojo 1999-07-01; nebegalioja nuo 2026-05-01 (https://e-tar.lt/portal/lt/legalAct/TAR.278D4FD8E838). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos geriamojo vandens tiekimo ir nuotekų tvarkymo įstatymas

---

## Dėl Lietuvos Respublikos Aukščiausiosios Tarybos deputatų ir jos sudarytos Vyriausybės narių socialinių garantijų
Citing article, whole:
1 straipsnis.
>>> ¶1 Lietuvos Respublikos Aukščiausiosios Tarybos deputatams bei jos sudarytos Vyriausybės nariams, kurių įgaliojimai nutrūko dėl Lietuvos Respublikos Laikinojo Pagrindinio Įstatymo 79 straipsnio antrosios dalies nuostatų įgyvendinimo ir kurie nėra Lietuvos Respublikos Seimo bei pirmosios po Seimo išrinkimo Lietuvos Respublikos Vyriausybės nariai, išmokama Lietuvos Respublikos darbo sutarties įstatymo [[40 straipsnio pirmojoje dalyje]] nustatyta dviejų pareiginių atlyginimų dydžio išeitinė pašalpa.
¶2 Aukščiausiosios Tarybos deputatams kompensacija už nepanaudotas atostogas išmokama už kiekvienų deputato darbo Aukščiausiojoje Taryboje metų vieną mėnesį.

### 7a98d526d8b7
Tool says: a law that is no longer in force is cited.
Details: „40 straipsnio pirmojoje dalyje“ → Lietuvos Respublikos darbo sutarties įstatymas darbo sutarties įstatymo
Reference: „40 straipsnio pirmojoje dalyje“ at 1 str. 1 d.
Register: the cited law is not in force since 2003-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos darbo sutarties įstatymas; būsena – negalioja; priimtas 1991-11-28; įsigaliojo 1992-01-01; nebegalioja nuo 2003-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.2CE9084B15DA). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl Lietuvos Respublikos Aukščiausiosios Tarybos deputatų ir jos sudarytos Vyriausybės narių socialinių garantijų

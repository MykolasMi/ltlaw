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

## Lietuvos Respublikos savivaldybių administracinės priežiūros įstatymas
Citing article, whole:
3 straipsnis. Vyriausybės atstovui keliami reikalavimai
>>> 1. Vyriausybės atstovu skiriamas nepriekaištingos reputacijos, kaip ji apibrėžta Lietuvos Respublikos valstybės tarnybos įstatyme, Lietuvos Respublikos pilietis, turintis aukštąjį universitetinį (ne žemesnį kaip magistro kvalifikacinį laipsnį) ar jam prilygintą universitetinį išsilavinimą ir ne mažesnį kaip 5 metų darbo viešojo administravimo srityje ar 5 metų teisinio darbo stažą.
2. Vyriausybės atstovai skiriami penkerių metų kadencijai. Vyriausybės atstovas gali būti skiriamas eiti šias pareigas ne daugiau kaip dvi kadencijas iš eilės.

### 585aee051210
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „Vyriausybės atstovu skiriamas nepriekaištingos reputacijos“ apibrėžiama pagal  valstybės tarnybos įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta
A possible definition in the cited law: ['heading', '5 str.']
Every line of the cited law that uses the term in a defining sentence: 4. Lietuvos Respublikos Seimo, Respublikos Prezidento ar Lietuvos Respublikos Vyriausybės paskirtiems valstybės institucijų ir įstaigų vadovams – valstybės pareigūnams, kitiems Seimo, Respublikos Prezidento, Vyriausybės ar Lietuvos Respublikos Ministro Pirmininko paskirtiems valstybės pareigūnams, valstybinių (nuolatinių) komisijų ir tarybų pirmininkams, jų pavaduotojams ir nariams, taip pat pagal specialiuosius įstatymus įsteigtų komisijų, tarybų, fondų valdybų pirmininkams ir nariams mutatis mutandis taikomi šio įstatymo 5 straipsnis (tiek, kiek jų nepriekaištingos reputacijos nereglamentuoj […] | 2. Valstybės tarnautojas arba asmuo, pretenduojantis tapti valstybės tarnautoju, nelaikomas nepriekaištingos reputacijos, jeigu jis: | 3. Įstaigų vadovams ar asmenims, pretenduojantiems tapti įstaigų vadovais, taikomi griežtesni nepriekaištingos reputacijos reikalavimai – šio straipsnio 2 dalyje nustatyti terminai pailginami vienais metais. | 1) jeigu iš Lietuvos Respublikos korupcijos prevencijos įstatymo nustatytais atvejais ir tvarka pateiktos informacijos, iš Viešojo sektoriaus darbuotojų registro informacinės sistemos gautos informacijos apie asmenis, atleistus iš valstybės tarnautojo pareigų už šiurkštų tarnybinį nusižengimą ar pripažintus padariusiais tarnybinį nusižengimą, už kurį jiems turėtų būti skirta tarnybinė nuobauda – atleidimas iš pareigų, iš asmens, siekiančio tapti valstybės tarnautoju, užpildytos deklaracijos ar kitų duomenų, gautų šio įstatymo 5 straipsnio 5 dalyje nustatyta tvarka, paaiškėja, kad jis neatitink […] | 1. Už nepriekaištingą tarnybinių pareigų atlikimą valstybės tarnautojus į pareigas priimantis asmuo, o kai valstybės tarnautoją į pareigas priima Vyriausybė arba savivaldybės taryba, – atitinkamai Ministras Pirmininkas arba savivaldybės taryba gali skatinti šio įstatymo ir kitų teisės aktų nustatyta tvarka. | 18) iš Korupcijos prevencijos įstatymo nustatytais atvejais ir tvarka pateiktos informacijos, iš Viešojo sektoriaus darbuotojų registro informacinės sistemos gautos informacijos apie asmenis, atleistus iš valstybės tarnautojo pareigų už šiurkštų tarnybinį nusižengimą ar pripažintus padariusiais tarnybinį nusižengimą, už kurį jiems turėtų būti skirta tarnybinė nuobauda – atleidimas iš pareigų, iš kitų duomenų, gautų šio įstatymo 5 straipsnio 5 dalyje nustatyta tvarka, paaiškėja, kad valstybės tarnautojas neatitinka nepriekaištingos reputacijos reikalavimų;
Adopted / register number of the citing law: Lietuvos Respublikos savivaldybių administracinės priežiūros įstatymas

---

## Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį
Citing article, whole:
7 straipsnis. Nusikaltimai, už kuriuos nuteistiems asmenims ribojamas amnestijos taikymas
>>> ¶1 Šio Įstatymo 1 straipsnio 1 dalies 2 punkte, 4 straipsnio 1 dalyje ir 5 straipsnyje nustatytais atvejais ir sąlygomis amnestija netaikoma asmenims, nuteistiems laisvės atėmimu už šiuos nusikaltimus: piktnaudžiavimą oficialiais įgaliojimais (Baudžiamojo kodekso 74^2 straipsnis); neteisėtą užsieniečių gabenimą per Lietuvos Respublikos valstybės sieną arba neteisėtai valstybės sieną perėjusių užsieniečių gabenimą Lietuvos Respublikos teritorijoje (Baudžiamojo kodekso 82^1 straipsnio 2 dalis); susisiekimo kelių ir transporto priemonių sugadinimą (Baudžiamojo kodekso 85 straipsnio 1 dalis); tyčinį sunkų kūno sužalojimą, užkrėtimą liga ar kitokį susargdinimą (Baudžiamojo kodekso 111 straipsnis); išžaginimą (Baudžiamojo kodekso 118 straipsnio 1 ir 3 dalys); tvirkinamuosius veiksmus (Baudžiamojo kodekso 121 straipsnis); įkaitų paėmimą (Baudžiamojo kodekso [[131^1 straipsnio 1 dalis]]); chuliganizmą (Baudžiamojo kodekso 225 straipsnio 3 dalis); nusikalstamą susivienijimą (Baudžiamojo kodekso 227^1 straipsnio 1 dalis); neteisėtą psichotropinių ar narkotinių medžiagų gaminimą, įsigijimą, laikymą, gabenimą, siuntimą, pardavimą ar kitokį platinimą (Baudžiamojo kodekso 232^1 straipsnio 3 dalis); psichotropinių ar narkotinių medžiagų grobimą (Baudžiamojo kodekso 232^2 straipsnio 1 dalis); lindynių psichotropinėms ar narkotinėms medžiagoms vartoti organizavimą ar laikymą (Baudžiamojo kodekso 232^4 straipsnis); lenkimą vartoti psichotropines ar narkotines medžiagas (Baudžiamojo kodekso 232^5 straipsnio 1 dalis); šaunamojo ginklo, šaudmenų, sprogmenų ar sprogstamųjų medžiagų grobimą (Baudžiamojo kodekso 234^1 straipsnis); vagystę (Baudžiamojo kodekso 271 straipsnio 4 dalis); plėšimą (Baudžiamojo kodekso 272 straipsnio 1 dalis); turto prievartavimą (Baudžiamojo kodekso 273 straipsnio 1 ir 2 dalys); sukčiavimą (Baudžiamojo kodekso 274 straipsnio 3 dalis); turto pasisavinimą arba iššvaistymą (Baudžiamojo kodekso 275 straipsnio 3 dalis); turto sunaikinimą ar sužalojimą tyčia (Baudžiamojo kodekso 278 straipsnio 2 dalis); kyšio priėmimą (Baudžiamojo kodekso 282 straipsnio 1 ir 2 dalys); kontrabandą (Baudžiamojo kodekso 312 straipsnio 2 dalis).

### 2b37e6ab0cd6
Tool says: the reference is older than the law that has this title today.
Details: „131^1 straipsnio 1 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas 131^1
Reference: „131^1 straipsnio 1 dalis“ at 7 str. 1 d.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį

---

## Dėl amnestijos
Citing article, whole:
11 straipsnis.
¶1 Amnestija turi būti įvykdyta (išskyrus tuos atvejus, kai ją taiko ir vykdo teismai) per tris mėnesius nuo šio įstatymo įsigaliojimo dienos.
¶2 Teismai, taikydami šį įstatymą, neatliktąjį bausmės dalies laiką skaičiuoja nuo šio įstatymo įsigaliojimo dienos.
>>> ¶3 Ginčus dėl amnestijos taikymo, kilusius po šio įstatymo įvykdymo, sprendžia Lietuvos Respublikos teismai Baudžiamojo proceso kodekso [[414 straipsnyje]] nustatyta tvarka.

### 8c06e99993d5
Tool says: the reference is older than the law that has this title today.
Details: „414 straipsnyje“ → Lietuvos Respublikos baudžiamojo proceso kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Baudžia baudžiamojo proceso kodekso
Reference: „414 straipsnyje“ at 11 str. 3 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo proceso kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Baudžiamojo proceso kodeksas; būsena – galioja; priimtas 2002-03-14; įsigaliojo 2002-04-09; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.EC588C321777). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

---

## Lietuvos Respublikos gyventojų indėlių bankrutuojančiuose bankuose dalinio kompensavimo laikinasis įstatymas
Citing article, whole:
3 straipsnis. Įstatymo taikymas
>>> ¶1 Įstatymas taikomas tiems gyventojų indėliams, kurie nėra apdrausti pagal Gyventojų indėlių draudimo įstatymą.
¶2 ANTRASIS SKIRSNIS
¶3 INDĖLIŲ KOMPENSAVIMAS

### ae357aeeddcc
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2001-03-16: Lietuvos Respublikos gyventojų indėlių draudimo įstatymas
Register: the cited law is not in force since 2001-03-16.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos gyventojų indėlių draudimo įstatymas; būsena – negalioja; priimtas 1995-12-21; įsigaliojo 1996-01-05; nebegalioja nuo 2001-03-16 (https://e-tar.lt/portal/lt/legalAct/TAR.172F280D69BC). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos gyventojų indėlių bankrutuojančiuose bankuose dalinio kompensavimo laikinasis įstatymas

---

## Lietuvos Respublikos finansinio užtikrinimo susitarimų įstatymas
Citing article, long: the part in question whole, the rest shortened:
2 straipsnis. Pagrindinės šio įstatymo sąvokos
1. Atpirkimo sandoris – sandoris, kuriuo viena šalis (pardavėjas) įsipareigoja parduoti finansines priemones ar pinigus kitai šaliai (pirkėjui), o ši sumoka pirkimo kainą […]
2. Atsiskaitymų tarpininkas – kaip ši sąvoka apibrėžta Lietuvos Respublikos atsiskaitymų baigtinumo mokėjimo ir vertybinių popierių atsiskaitymo sistemose įstatyme, taip  […]
3. Baigiamosios užskaitos sąlyga – finansinio užtikrinimo ar užskaitos susitarimo sąlyga arba teisės akto nuostata, pagal kurią įvykus finansinio įsipareigojimo priversti […]
4. Baigiamoji užskaita – procedūra, kurią atliekant:
1) šalių įsipareigojimai laikomi vykdytinais nedelsiant ir išreiškiami įsipareigojimu sumokėti sumą, atitinkančią esamą finansinių įsipareigojimų vertę, arba finansiniai  […]
2) įvertinama, kiek šalys turi sumokėti viena kitai pagal savo finansinius įsipareigojimus, ir nustatoma, kuri šalis, skolinga didesnę sumą, turi sumokėti skirtumą kitai  […]
5. Draudimo įmonė – įmonė, Lietuvos Respublikos draudimo įstatymo nustatyta tvarka gavusi draudimo ir (arba) perdraudimo veiklos licenciją, arba įmonė, pagal kitos valsty […]
6. Finansinės priemonės – akcijos, kiti joms prilyginami vertybiniai popieriai, skolos vertybiniai popieriai, kuriais galima prekiauti vertybinių popierių rinkose, ir kit […]
7. Finansinio įsipareigojimo priverstinio vykdymo įvykis – finansinio įsipareigojimo nevykdymas ar kitas šalių sutartas įvykis, dėl kurio pagal finansinio užtikrinimo, už […]
8. Finansinio užtikrinimo neperduodant užstato nuosavybės teisės susitarimas – susitarimas, kai užstato davėjas pateikia finansinį užstatą užstato gavėjui ar jo naudai už […]
9. Finansinio užtikrinimo perduodant užstato nuosavybės teisę susitarimas – susitarimas, įskaitant atpirkimo sandorius, sudaromas, kai užstato davėjas, siekdamas užtikrin […]
10. Finansinio užtikrinimo susitarimas – finansinio užtikrinimo neperduodant užstato nuosavybės teisės susitarimas arba finansinio užtikrinimo perduodant užstato nuosavyb […]
11. Finansinis užstatas – pinigai, finansinės priemonės ar kredito reikalavimas, pagal finansinio užtikrinimo susitarimą užtikrinantys užtikrinamojo finansinio įsipareigo […]
12. Finansinis užstatas nematerialiaisiais vertybiniais popieriais – pagal finansinio užtikrinimo susitarimą pateiktos finansinės priemonės, kuriomis užtikrinami užtikrin […]
>>> 13. Finansų įstaiga – kaip ši sąvoka apibrėžta Lietuvos Respublikos finansų įstaigų įstatyme, taip pat kitos valstybės narės įmonė, atitinkanti tos valstybės narės teisės aktuose nustatytą finansų įstaigos apibrėžimą.
14. Finansų maklerio įmonė – kaip ši sąvoka apibrėžta Lietuvos Respublikos finansinių priemonių rinkų įstatyme, taip pat kitos valstybės narės įmonė, atitinkanti tos vals […]
15. Investicinė kintamojo kapitalo bendrovė – kaip ši sąvoka apibrėžta Lietuvos Respublikos kolektyvinio investavimo subjektų įstatyme, taip pat kitos valstybės narės įmo […]
16. Investicinis fondas – kaip ši sąvoka apibrėžta Lietuvos Respublikos kolektyvinio investavimo subjektų įstatyme, taip pat kitos valstybės narės subjektas, atitinkantis […]
17. Juridinio asmens likvidavimo procedūra (toliau – likvidavimo procedūra) – juridinio asmens turto realizavimas ir gautų įplaukų paskirstymas kreditoriams, akcininkams  […]
18. Juridinio asmens reorganizavimo priemonės (toliau – reorganizavimo priemonės) – valstybės ar savivaldybių institucijų priemonės, kuriomis siekiama išlaikyti ar atkurt […]
19. Kita valstybė narė – Europos Sąjungos valstybė narė arba Europos ekonominės erdvės (EEE) valstybė, išskyrus Lietuvos Respubliką.
20. Kredito įstaiga – kaip ši sąvoka apibrėžta Lietuvos Respublikos finansų įstaigų įstatyme, įskaitant Finansų įstaigų įstatymo 1 straipsnio 3 dalyje nurodytas įstaigas  […]
21. Kredito reikalavimas – piniginis reikalavimas, atsirandantis iš susitarimo, pagal kurį kredito įstaiga suteikia kreditą kaip paskolą.
22. Kvalifikuota finansinė sutartis – šio įstatymo 3 straipsnio 2 dalyje nurodytų subjektų sudarytas susitarimas arba sandoris dėl finansinės priemonės arba užsienio vali […]
23. Lygiavertis finansinis užstatas:
1) kai finansinis užstatas yra pinigai – tokios pat pinigų sumos sumokėjimas ta pačia valiuta;
2) kai finansinis užstatas yra finansinės priemonės – to paties emitento išleistos finansinės priemonės, kurios yra tos pačios emisijos arba klasės, tokios pat nominalios […]
24. Nematerialiųjų vertybinių popierių sąskaita ar registras – sąskaita ar registras, kuriuose daromi įrašai apie nematerialiųjų vertybinių popierių pateikimą finansinio  […]
25. Pagrindinė sutarties šalis – kaip ši sąvoka apibrėžta Lietuvos Respublikos atsiskaitymų baigtinumo mokėjimo ir vertybinių popierių atsiskaitymo sistemose įstatyme, ta […]
26. Pateiktas finansinis užstatas – finansinis užstatas, kuris yra perduotas ar kitaip priskirtas valdyti ar kontroliuoti užstato gavėjui ar asmeniui, veikiančiam užstato […]
27. Pensijų fondas – kaip ši sąvoka apibrėžta Lietuvos Respublikos papildomo savanoriško pensijų kaupimo įstatyme, taip pat kitos valstybės narės subjektas, atitinkantis  […]
28. Pinigai – lėšos sąskaitose bet kuria valiuta ar kitos grąžintinos lėšos, pavyzdžiui, pinigų rinkos depozitai, išskyrus grynuosius pinigus.
29. Tarpininkas – atsiskaitymų tarpininkas arba vertybinių popierių viešosios apyvartos tarpininkas, kaip ši sąvoka apibrėžta Lietuvos Respublikos vertybinių popierių įst […]
30. Tarpuskaitos namai – kaip ši sąvoka apibrėžta Lietuvos Respublikos atsiskaitymų baigtinumo mokėjimo ir vertybinių popierių atsiskaitymo sistemose įstatyme, taip pat k […]
31. Užskaitos susitarimas – šio įstatymo 3 straipsnio 2 dalyje nurodytų subjektų sudarytas susitarimas dėl baigiamosios užskaitos taikymo jų finansiniams reikalavimams ir […]
32. Užtikrinamasis finansinis įsipareigojimas – įsipareigojimas, kurio įvykdymą užtikrina finansinio užtikrinimo susitarimas ir kuris suteikia teisę reikalauti sumokėti p […]
1) esamas, būsimas, sąlyginis arba numatomas įsipareigojimas (tarp jų įsipareigojimas, atsirandantis pagal pagrindinę (dėl bendrųjų principų) ar kitą panašią sutartį);
2) įsipareigojimas, kurį užstato gavėjui turi ne užstato davėjas, o kitas asmuo;
3) kartkartėmis atsirandantis tam tikro tipo ar rūšies įsipareigojimas.
33. Valdymo įmonė – kaip ši sąvoka apibrėžta Lietuvos Respublikos kolektyvinio investavimo subjektų įstatyme ir Lietuvos Respublikos papildomo savanoriško pensijų kaupimo […]

### bbabac60208d
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „Finansų įstaiga“ apibrėžiama pagal  finansų įstaigų įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta
A possible definition in the cited law: ['heading', '4 str.']
Every line of the cited law that uses the term in a defining sentence: 1. Šis Įstatymas nustato, kokios paslaugos yra laikomos finansinėmis paslaugomis, reikalavimus finansų įmonių ir kredito įstaigų, kurios verčiasi finansinių paslaugų teikimu, steigėjams, dalyviams bei vadovams, šių teises ir pareigas, finansų įstaigų steigimo, veiklos, jos pabaigos ir pertvarkymo sąlygas, tvarką bei ypatumus, taip pat finansų įstaigų, teikiančių licencines finansines paslaugas, veiklos priežiūros sąlygas, tvarką bei ypatumus. | 2. Šis Įstatymas taikomas visoms finansų įstaigoms – Lietuvos Respublikos juridiniams asmenims ir užsienio valstybių finansų įstaigų padaliniams, kurie veikia Lietuvos Respublikoje ir verčiasi finansinių paslaugų, nustatytų šio Įstatymo 3 straipsnyje, teikimu Lietuvos Respublikoje, jeigu Lietuvos Respublikos tarptautinės sutartys nenustato ko kita. | 4. Balansinis finansinis turtas – grynieji pinigai kasoje, pinigai sąskaitose bankuose ir kitose kredito įstaigose, reikalavimo teisės į finansų įstaigai mokėtinas pinigų sumas arba pagal paskolų sutartis grąžintiną kitokį turtą, įsigytus skolos vertybinius popierius, kitus finansų įstaigos kliento įsipareigojimus mokėti, grąžinti arba perleisti finansinį turtą, nuosavybės vertybiniai popieriai arba kitokios teisės. | 5. Bendrieji atidėjiniai (atidėjimai) – tam tikros sukauptos piniginės lėšos, sudaromos ir skirtos galimiems finansų įstaigos veiklos nuostoliams sumažinti (padengti). | 6. Finansinė garantija – finansų įstaigos įstatymų nustatyta tvarka suteikta garantija, kuria neatšaukiamai įsipareigojama išmokėti garantijoje nustatytą pinigų sumą, jeigu bus įvykdytos visos garantijoje nurodytos sąlygos. | 7. Finansų įmonė – Lietuvos Respublikos įmonė arba užsienio valstybės įmonės padalinys, kurie veikia Lietuvos Respublikoje įstatymų ar Europos Sąjungos teisės aktų, reglamentuojančių finansinių paslaugų teikimą ir finansų įstaigų veiklą, nustatyta tvarka ir kurių pagrindinę veiklos dalį sudaro vienos arba daugiau šio Įstatymo 3 straipsnio 1 dalyje, išskyrus 1 punktą, nurodytų finansinių paslaugų teikimas.
Adopted / register number of the citing law: Lietuvos Respublikos finansinio užtikrinimo susitarimų įstatymas

---

## Lietuvos Respublikos įmonių ir įmonių grupių atskaitomybės įstatymas
Citing article, whole:
31 straipsnis. Trečiosios valstybės įmonių pelno mokesčio informacijos ataskaitos reikalavimai ir jos prieinamumo visuomenei užtikrinimas
>>> 1. Trečiosios valstybės pagrindinės patronuojančiosios įmonės arba atskiros įmonės, tenkinančių šio straipsnio [[2 dalyje]] nurodytą sąlygą, pelno mokesčio informacijos ataskaita turi atitikti šiuos kriterijus:
1) joje turi būti pateikta šio įstatymo 32 straipsnio 1 dalyje nurodyta informacija;
2) ji turi tapti prieinama visuomenei nemokamai ir elektroniniu formatu, kuris nuskaitomas mašininiu būdu, pagrindinės patronuojančiosios įmonės arba atskiros įmonės interneto svetainėje lietuvių ir (arba) anglų kalbomis (kalba) ne vėliau kaip per 12 mėnesių nuo finansinių metų, už kuriuos pelno mokesčio informacijos ataskaita yra parengta, paskutinės dienos;
3) joje turi būti nurodomas pelno mokesčio informacijos ataskaitą interneto svetainėje paskelbusios bent vienos patronuojamosios įmonės arba bent vieno filialo, kuriems taikomi valstybės narės teisės aktai, pavadinimas ir buveinė (adresas).
2. Pareiga užtikrinti šio straipsnio 1 dalyje nurodytos pelno mokesčio informacijos ataskaitos prieinamumą visuomenei yra, kai trečiosios valstybės pagrindinės patronuojančiosios įmonės metinėse konsoliduotosiose finansinėse ataskaitose nurodytos pajamos arba trečiosios valstybės atskiros įmonės metinėse finansinėse ataskaitose nurodytos pajamos kiekvienais iš 2 finansinių metų iš eilės paskutinę finansinių metų dieną viršija 750 000 000 eurų.
3. Šio straipsnio 2 dalyje nurodytą pareigą turi:
>>> 1) vidutinės ir didelės patronuojamosios įmonės, kurių pagrindinė patronuojančioji įmonė yra šio straipsnio [[2 dalyje]] nurodyta įmonė;
2) šio straipsnio 2 dalyje nurodytų įmonių, neturinčių vidutinės arba didelės patronuojamosios įmonės, nurodytos šios dalies 1 punkte, įsteigti filialai, kurių pardavimo grynosios pajamos kiekvienais iš 2 finansinių metų iš eilės paskutinę finansinių metų dieną viršija 15 000 000 eurų;
3) šios dalies 1 punkte nenurodytos įmonės ir šios dalies 2 punkte nenurodyti filialai, jeigu tokios įmonės arba filialai veikia tik tam, kad būtų išvengta šiame skyriuje nustatytų atskaitomybės reikalavimų vykdymo.
4. Kai šio straipsnio 1 dalyje nurodytos pelno mokesčio informacijos ataskaitos trečiosios valstybės pagrindinė patronuojančioji įmonė arba atskira įmonė neparengia ar jos parengta ataskaita neatitinka šio straipsnio 1 dalyje nustatytų kriterijų, tokią ataskaitą turi parengti vidutinė arba didelė patronuojamoji įmonė arba šio straipsnio 3 dalies 2 punkte nurodytas filialas. Jeigu jie pelno mokesčio informacijos ataskaitai rengti reikalingos informacijos neturi, įmonė arba asmuo (asmenys), paskirtas (paskirti) vykdyti informacijos atskleidimo reikalavimus filiale, prašo savo pagrindinės patronuojančiosios įmonės arba atskiros įmonės pateikti informaciją, kuri reikalinga išsamiai pelno mokesčio informacijos ataskaitai parengti. Jeigu visa prašoma informacija nepateikiama, vidutinė arba didelė patronuojamoji įmonė arba filialas parengia pelno mokesčio informacijos ataskaitą, kurioje pateikiama visa turima arba gauta informacija, ir pareiškimą, kuriame nurodoma, kad jų pagrindinė patronuojančioji įmonė arba atskira įmonė nepateikė informacijos, kuri reikalinga išsamiai pelno mokesčio informacijos ataskaitai parengti, bei užtikrina jų prieinamumą visuomenei.
5. Šio straipsnio 2 ir 4 dalyse nustatytos pareigos nebetaikomos, kai 2 finansinius metus iš eilės netenkinamas šio straipsnio 2 dalyje nurodytas kriterijus.

Cited place: in the same article, shown above.

OLDER EDITION (2024-12-01) of the cited article:
31 straipsnis. Trečiosios valstybės įmonių pelno mokesčio informacijos ataskaitos prieinamumo visuomenei užtikrinimas
1. Pareiga užtikrinti trečiosios valstybės pagrindinės patronuojančiosios įmonės ir atskiros įmonės pelno mokesčio ataskaitos prieinamumą visuomenei yra, kai pagrindinės patronuojančiosios įmonės metinėse konsoliduotosiose finansinėse ataskaitose nurodytos pajamos ir atskiros įmonės metinėse finansinėse ataskaitose nurodytos pajamos kiekvienais iš 2 finansinių metų iš eilės paskutinę finansinių metų dieną viršija 750 000 000 eurų.
2. Šio straipsnio 1 dalyje nurodytą pareigą turi:
1) vidutinės ir didelės patronuojamosios įmonės, kurių pagrindinė patronuojančioji įmonė yra šio straipsnio 1 dalyje nurodyta įmonė;
2) šio straipsnio 1 dalyje nurodytų įmonių įsteigti filialai, kurių pardavimo grynosios pajamos kiekvienais iš 2 finansinių metų iš eilės paskutinę finansinių metų dieną viršija 8 000 000 eurų;
3) šios dalies 1 punkte nenurodytos įmonės ir 2 punkte nenurodyti filialai, jeigu tokios įmonės arba filialai veikia tik tam, kad būtų išvengta šiame skyriuje nustatytų atskaitomybės reikalavimų vykdymo.
3. Kai šio straipsnio 1 dalyje nurodyta pelno mokesčio informacijos ataskaita neparengiama ir vidutinė arba didelė patronuojamoji įmonė arba filialas pelno mokesčio informacijos ataskaitai rengti reikalingos informacijos neturi, įmonė arba asmuo (asmenys), paskirtas (paskirti) vykdyti informacijos atskleidimo reikalavimus filiale, prašo savo pagrindinės patronuojančiosios įmonės arba atskiros įmonės pateikti informaciją, kuri reikalinga išsamiai pelno mokesčio informacijos ataskaitai parengti. Jeigu visa prašoma informacija nepateikiama, vidutinė arba didelė patronuojamoji įmonė arba filialas parengia pelno mokesčio informacijos ataskaitą, kurioje pateikiama visa turima arba gauta informacija, ir pareiškimą, kuriame nurodoma, kad jos pagrindinė patronuojančioji įmonė arba atskira įmonė nepateikė informacijos, kuri reikalinga išsamiai pelno mokesčio informacijos ataskaitai parengti, bei užtikrina jų prieinamumą visuomenei.
4. Šio straipsnio 3 dalies nuostatos filialui taikomos, jeigu filialą įsteigusios įmonės pagrindinė patronuojančioji įmonė, tenkinanti šio straipsnio 1 dalyje nurodytas sąlygas, neturi vidutinės arba didelės patronuojamosios įmonės, kaip nurodyta šio straipsnio 2 dalies 1 punkte.
5. Šio straipsnio 1 ir 3 dalyse nustatytos pareigos nebetaikomos, kai 2 finansinius metus iš eilės netenkinamas šio straipsnio 1 dalyje nurodytas kriterijus.
6. Šio straipsnio 2 dalyje nurodyta vidutinė ir didelė patronuojamoji įmonė arba filialas neprivalo užtikrinti pelno mokesčio informacijos ataskaitos prieinamumo visuomenei, kai trečiosios valstybės pagrindinė patronuojančioji įmonė arba atskira įmonė yra parengusi pelno mokesčio informacijos ataskaitą, kuri atitinka šiuos kriterijus:
1) ataskaita prieinama visuomenei nemokamai ir elektroniniu formatu, kuris nuskaitomas mašininiu būdu, pagrindinės patronuojančiosios įmonės arba atskiros įmonės interneto svetainėje bent viena iš Europos Sąjungos oficialiųjų kalbų ne vėliau kaip per 12 mėnesių nuo finansinių metų, už kuriuos pelno mokesčio informacijos ataskaita yra parengta, paskutinės dienos;
2) ataskaitoje nurodomas pelno mokesčio informacijos ataskaitą interneto svetainėje paskelbusios bent vienos patronuojamosios įmonės arba vieno filialo, kuriems taikomi kitos valstybės narės teisės aktai, pavadinimas ir buveinė (adresas).

OLDER EDITION (2024-12-01) of the citing provision (31 str. 1 d.):
1. Pareiga užtikrinti trečiosios valstybės pagrindinės patronuojančiosios įmonės ir atskiros įmonės pelno mokesčio ataskaitos prieinamumą visuomenei yra, kai pagrindinės patronuojančiosios įmonės metinėse konsoliduotosiose finansinėse ataskaitose nurodytos pajamos ir atskiros įmonės metinėse finansinėse ataskaitose nurodytos pajamos kiekvienais iš 2 finansinių metų iš eilės paskutinę finansinių metų dieną viršija 750 000 000 eurų.

OLDER EDITION (2024-12-01) of the citing provision (31 str. 3 d. 1 p.):
2. Šio straipsnio 1 dalyje nurodytą pareigą turi:
1) vidutinės ir didelės patronuojamosios įmonės, kurių pagrindinė patronuojančioji įmonė yra šio straipsnio 1 dalyje nurodyta įmonė;
2) šio straipsnio 1 dalyje nurodytų įmonių įsteigti filialai, kurių pardavimo grynosios pajamos kiekvienais iš 2 finansinių metų iš eilės paskutinę finansinių metų dieną viršija 8 000 000 eurų;
3) šios dalies 1 punkte nenurodytos įmonės ir 2 punkte nenurodyti filialai, jeigu tokios įmonės arba filialai veikia tik tam, kad būtų išvengta šiame skyriuje nustatytų atskaitomybės reikalavimų vykdymo.

### d366b45454ff
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „2 dalyje“ veda į  įmonių ir įmonių grupių atskaitomybės įstatymas 31 str. 2 d., bet tekstas, kuris ten buvo 2024-12-01 redakcijoje, dabar yra 31 str. 3 d.
Reference: „2 dalyje“ at 31 str. 1 d.
Adopted / register number of the citing law: Lietuvos Respublikos įmonių ir įmonių grupių atskaitomybės įstatymas

### 69284fa814e8
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „2 dalyje“ veda į  įmonių ir įmonių grupių atskaitomybės įstatymas 31 str. 2 d., bet tekstas, kuris ten buvo 2024-12-01 redakcijoje, dabar yra 31 str. 3 d.
Reference: „2 dalyje“ at 31 str. 3 d. 1 p.
Adopted / register number of the citing law: Lietuvos Respublikos įmonių ir įmonių grupių atskaitomybės įstatymas

---

## Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusi
Citing article, whole:
7 straipsnis. Administracinių teisės pažeidimų kodekso pripažinimas netekusiu galios
>>> ¶1 Įsigaliojus Administracinių nusižengimų kodeksui, netenka galios Administracinių teisės pažeidimų kodeksas su visais pakeitimais ir papildymais.

### 4968454926be
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2017-01-01: Lietuvos Respublikos administracinių teisės pažeidimų kodeksas
Register: the cited law is not in force since 2017-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos administracinių teisės pažeidimų kodeksas; būsena – negalioja; priimtas 1984-12-13; įsigaliojo 1985-04-01; nebegalioja nuo 2017-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.FC2B71C84492). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusižengimų kodeksas

---

## Lietuvos Respublikos atsiskaitymo už žemės ūkio produkciją įstatymas
Citing article, long: the part in question whole, the rest shortened:
2 straipsnis. Pagrindinės šio įstatymo sąvokos
1. Atsiskaitymas už žemės ūkio produkciją – visiškas pirkėjo įsipareigojimų sumokėti pardavėjui ar reikalavimo teises į gautinas pinigų sumas perėmusiam asmeniui už patie […]
2. Greitai gendantys žemės ūkio ir maisto produktai – ši sąvoka suprantama taip, kaip ji apibrėžta Lietuvos Respublikos nesąžiningos prekybos praktikos žemės ūkio ir mais […]
3. Lygiavertis mokėjimo reikalavimo dokumentas – Lietuvos Respublikos finansinės apskaitos įstatyme nustatytus privalomus rekvizitus turintis apskaitos dokumentas (išskyr […]
4. Mokėjimas už žemės ūkio produkciją (toliau – mokėjimas) – žemės ūkio produkcijos pirkėjo grynųjų pinigų perdavimas tiesiogiai žemės ūkio produkcijos pardavėjui arba ne […]
5. Pavėluotas mokėjimas – mokėjimas praleidus teisės aktuose ar žemės ūkio produkcijos pirkimo–pardavimo sutartyje nustatytą terminą atsiskaityti už gautą žemės ūkio prod […]
6. Pavėluoto mokėjimo palūkanų norma – 8 procentiniais punktais padidinta vėliausiai pagrindinei Europos centrinio banko refinansavimo operacijai taikoma:
1) fiksuotoji palūkanų norma, jeigu vėliausia pagrindinė Europos centrinio banko refinansavimo operacija buvo vykdoma fiksuotųjų palūkanų konkurso būdu arba
2) ribinė palūkanų norma, jeigu vėliausia pagrindinė Europos centrinio banko refinansavimo operacija buvo vykdoma kintamųjų palūkanų konkurso būdu
7. Perkamos–parduodamos žemės ūkio produkcijos kiekis – žemės ūkio produkcijos pirkimo–pardavimo sutartyje ir (arba) jos prieduose (išankstiniuose užsakymuose ir (arba) t […]
8. Perkamos–parduodamos žemės ūkio produkcijos pobūdis – perkamai–parduodamai žemės ūkio produkcijai būdinga viena ar kelios ypatybės (gamybos sezoniškumas, pirminio perd […]
9. Perkamos žemės ūkio produkcijos gavimas – momentas, kai pagal žemės ūkio produkcijos pirkimo–pardavimo sutartį pardavėjas perduoda pirkėjui žemės ūkio produkciją valdy […]
10. Reguliariai parduodamo žalio pieno tiekimo laikotarpis – teisės aktuose arba žemės ūkio produkcijos pirkimo–pardavimo sutartyje nustatytas reguliarus laikotarpis (deš […]
11. Ūkio subjektas – Lietuvos Respublikoje, kitoje Europos Sąjungos valstybėje narėje, Europos ekonominės erdvės valstybėje ar trečiojoje šalyje įsteigtas juridinis asmuo […]
12. Už patiektą žemės ūkio produkciją apskaičiuota pinigų suma – pinigų suma, apskaičiuota pagal sutartą kainą, atsižvelgiant į patiektos žemės ūkio produkcijos kokybę, a […]
13. Už patiektą žemės ūkio produkciją mokėtina pinigų suma – už patiektą žemės ūkio produkciją apskaičiuota pinigų suma, kuri turėjo būti sumokėta per teisės aktuose ar ž […]
>>> 14. Viešasis subjektas – perkančioji organizacija, kaip tai apibrėžta Lietuvos Respublikos viešųjų pirkimų įstatyme.
15. Žalias pienas – natūralus karvių, ožkų ir kitų gyvūnų pienas, kuris nebuvo pašildytas iki aukštesnės kaip 40 °C temperatūros arba apdorotas kitu tolygaus efektyvumo m […]
16. Žemės ūkio ir maisto produktai – ši sąvoka suprantama taip, kaip ji apibrėžta Nesąžiningos prekybos praktikos žemės ūkio ir maisto produktų tiekimo grandinėje draudim […]
17. Žemės ūkio produkcija – žemės ūkio ir maisto produktai, kombinuotieji pašarai ir kiti tam tikru būdu apdoroti ar apdirbti žemės ūkio produktai.
18. Žemės ūkio produkcijos įkainojimo trukmė – laikotarpis, per kurį nustatoma patiektos žemės ūkio produkcijos kokybė ir pagal jos rodiklius apskaičiuojama pinigų suma.
19. Žemės ūkio produkcijos pardavėjas – ūkio subjektas, parduodantis žemės ūkio produktus, iš jų pagamintus maisto produktus, apdorotą, apdirbtą ar perdirbtą kitą žemės ū […]
20. Žemės ūkio produkcijos pardavėjo pareikštas reikalavimas – žemės ūkio produkcijos pardavėjo pagal žemės ūkio produkcijos pirkimo–pardavimo sutartį, į kurią įtrauktos  […]
21. Žemės ūkio produkcijos pirkėjas – prekybos ar žemės ūkio produktų perdirbimo įmonė ar kitas ūkio ar viešasis subjektas, perkantys žemės ūkio produkciją apdoroti, apdi […]
22. Žemės ūkio produkcijos pirkimo–pardavimo sutartis – ūkio subjektų (žemės ūkio produkcijos pirkėjo ir šios produkcijos pardavėjo) arba ūkio subjekto (žemės ūkio produk […]
23. Neteko galios nuo 2021-11-01.
24. Šiame įstatyme vartojamos sąvokos „kredito pervedimas“ ir „tiesioginis debetas“ suprantamos taip, kaip jos apibrėžtos Lietuvos Respublikos mokėjimų įstatyme.
ANTRASIS SKIRSNIS
ŽEMĖS ŪKIO PRODUKCIJOS PIRKIMO–PARDAVIMO SUTARTIES FORMA IR TIPINĖS SĄLYGOS

### ad07cfa5293f
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „Viešasis subjektas perkančioji organizacija“ apibrėžiama pagal  viešųjų pirkimų įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta
A possible definition in the cited law: ['heading', '8 str.']
Every line of the cited law that uses the term in a defining sentence: 3. Centrinė perkančioji organizacija – perkančioji organizacija, kuri vykdo centralizuotų viešųjų pirkimų veiklą ir gali vykdyti pagalbinę viešųjų pirkimų veiklą. | 5. Centrinių valstybinio administravimo subjektų sistemai nepriklausanti perkančioji organizacija (toliau – ne centrinės valdžios perkančioji organizacija) – perkančioji organizacija, neįrašyta į Lietuvos Respublikos Vyriausybės įgaliotos institucijos patvirtintą centrinių valstybinio administravimo subjektų sistemai priklausančių perkančiųjų organizacijų sąrašą. | 6. Centrinių valstybinio administravimo subjektų sistemai priklausanti perkančioji organizacija (toliau – centrinės valdžios institucija) – perkančioji organizacija, įrašyta į Lietuvos Respublikos Vyriausybės įgaliotos institucijos patvirtintą centrinių valstybinio administravimo subjektų sistemai priklausančių perkančiųjų organizacijų sąrašą. | 15. Konfidencialumo pasižadėjimas – viešojo pirkimo komisijos nario, eksperto ar kito asmens rašytinis pasižadėjimas neteikti tretiesiems asmenims informacijos, kurios atskleidimas prieštarautų šio įstatymo reikalavimams, visuomenės interesams ar pažeistų teisėtus viešuosiuose pirkimuose dalyvaujančių tiekėjų ir (arba) perkančiosios organizacijos interesus. | 20. Netinkama viešojo pirkimo paraiška – viešojo pirkimo paraiška, kurią pateikęs viešojo pirkimo kandidatas atitinka perkančiosios organizacijos viešojo pirkimo dokumentuose nustatytą tiekėjo pašalinimo pagrindą arba neatitinka minėtuose dokumentuose nustatytų kvalifikacijos reikalavimų, kokybės vadybos sistemos ir (arba) aplinkos apsaugos vadybos sistemos standartų. | 21. Netinkamas viešojo pirkimo pasiūlymas – viešojo pirkimo pasiūlymas, kuris neatitinka viešojo pirkimo objekto ir be esminių pakeitimų negalėtų patenkinti pirkimo dokumentuose nustatytų viešojo pirkimo objektui keliamų perkančiosios organizacijos poreikių ir reikalavimų.
Adopted / register number of the citing law: Lietuvos Respublikos atsiskaitymo už žemės ūkio produkciją įstatymas

---

## Lietuvos Respublikos vartojimo kredito įstatymas
Citing article, whole:
17 straipsnis. Registrai ir informacinės sistemos
1. Lietuvos Respublikoje įsisteigusių vartojimo kredito davėjų naudojamų vartojimo kredito gavėjų kreditingumui vertinti registrų ir informacinių sistemų tvarkytojai privalo nediskriminacinėmis sąlygomis teikti duomenis kitose valstybėse narėse įsisteigusiems vartojimo kredito davėjams.
2. Šio įstatymo įgyvendinimo tikslais priežiūros institucija, vadovaudamasi asmens duomenų teisinę apsaugą reglamentuojančiais teisės aktais, savo nustatyta tvarka turi teisę tvarkyti duomenis apie vartojimo kredito gavėjus. Vartojimo kredito davėjai privalo priežiūros institucijai teikti duomenis apie vartojimo kredito gavėjus ir turi teisę naudotis šiais duomenimis priežiūros institucijos teisės aktų nustatyta tvarka.
3. Šio straipsnio 1 dalyje nurodytuose registruose ir informacinėse sistemose, kuriuose laikoma informacija apie vartojimo kredito sutartis, turi būti saugomi duomenys apie vartojimo kredito gavėjų pradelstus mokėjimus, kredito rūšį ir vartojimo kredito davėjo tapatybę – vartojimo kredito davėjo pavadinimą ir juridinio asmens kodą.
4. Vartojimo kredito davėjai ir vartojimo kredito tarpininkai netvarko Reglamento (ES) 2016/679 9 straipsnio 1 dalyje nurodytų specialių kategorijų asmens duomenų ir socialiniuose tinkluose pateikiamų asmens duomenų, kurie gali būti laikomi šio straipsnio 1 dalyje nurodytuose registruose ir informacinėse sistemose.
5. Registrų ir informacinių sistemų valdytojai turi įdiegti procesus, kuriais užtikrinamas registruose ir informacinėse sistemose esančios informacijos apie vartojimo kredito sutartis tikslumas ir atnaujinimas.
6. Vartojimo kredito davėjai vartojimo kredito gavėjus turi informuoti apie:
>>> 1) bet kokių vartojimo kredito pradelstų įmokų mokėjimų įregistravimą registruose ir informacinėse sistemose, išskyrus šio straipsnio [[7 dalyje]] nurodytą atvejį, kai pradelstų įmokų mokėjimai įregistruojami Lietuvos banko tvarkomoje Paskolų rizikos duomenų bazėje, per 30 dienų nuo jų įregistravimo dienos;
2) jų teises pagal Reglamentą (ES) 2016/679.
7. Vartojimo kredito davėjai privalo informuoti per šio straipsnio 6 dalies 1 punkte nustatytą terminą vartojimo kredito gavėjus apie Lietuvos banko tvarkomoje Paskolų rizikos duomenų bazėje įregistruotus vartojimo kredito pradelstų įmokų mokėjimus, kai mokėjimai pradelsti ilgiau kaip 30 kalendorinių dienų, ir jų teises pagal Reglamentą (ES) 2016/679.
V SKYRIUS
VARTOJIMO KREDITO SUTARTIS

### 4cf5e5e56b32
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 17 str. 6 d. 1 p. siunčia į 17 str. 7 d., o 17 str. 7 d. ( vartojimo kredito įstatymas) siunčia atgal į 17 str. 6 d. 1 p.
Reference: „7 dalyje“ at 17 str. 6 d. 1 p.
The other provision (17 str. 7 d.): Vartojimo kredito davėjai privalo informuoti per šio straipsnio 6 dalies 1 punkte nustatytą terminą vartojimo kredito gavėjus apie Lietuvos banko tvarkomoje Paskolų rizikos duomenų bazėje įregistruotus vartojimo kredito pradelstų įmokų mokėjimus, kai mokėjimai pradelsti ilgiau kaip 30 kalendorinių dienų, ir jų teises pagal Reglamentą (ES) 2016/679.
Adopted / register number of the citing law: Lietuvos Respublikos vartojimo kredito įstatymas

---

## Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymas
Citing article, long: the part in question whole, the rest shortened:
67 straipsnis. Vienkartinės kompensacijos kario žūties (mirties) ar sveikatos sutrikimo atveju
1. Kariui žuvus (mirus) ar sutrikus jo sveikatai dėl priežasčių, susijusių su tarnybinių pareigų vykdymu, arba kai karys nužudytas ar jo sveikata sutrikdyta dėl priežasči […]
2. Kariui žuvus (mirus) dėl priežasčių, susijusių su kario statusu, išskyrus šio straipsnio 1 dalyje nustatytus atvejus, iš Krašto apsaugos ministerijai skirtų asignavimų […]
3. Šiame straipsnyje nustatytos vienkartinės kompensacijos nemokamos, jeigu karys žuvo (mirė) ar jo sveikata sutriko darant nusikalstamą veiką, nevykdant teisėto įsakymo, […]
4. Kario sveikatos sutrikimo sunkumo laipsnį nustato Lietuvos kariuomenės Karinės medicinos ekspertizės komisija, sudaroma ir veikianti Vyriausybės nustatyta tvarka. Kari […]
>>> 5. Kario žūties (mirties) ar sveikatos sutrikimo priežastinis ryšys su tarnybinių pareigų vykdymu ar kario statusu nustatomas, jeigu nuo kario mirties fakto ar sveikatos sutrikimo nustatymo nepraėjo daugiau kaip 3 metai. Tarnybinio tyrimo ir Lietuvos kariuomenės Karinės medicinos ekspertizės komisijų sprendimai gali būti skundžiami teismui per 10 dienų nuo jų įteikimo kariui arba kitiems šio straipsnio [[15 dalyje]] nurodytiems asmenims ar jų atstovams.
6. Dėl sveikatos sutrikimo netekusiam 75–100 procentų dalyvumo (iki 2023 m. gruodžio 31 d. – darbingumo) kariui mokama 46,55 sveikatos sutrikimo dieną turėto atitinkamo k […]
7. Dėl sveikatos sutrikimo netekusiam 60–70 procentų dalyvumo (iki 2023 m. gruodžio 31 d. – darbingumo) kariui mokama 37,24 sveikatos sutrikimo dieną turėto atitinkamo ka […]
8. Dėl sveikatos sutrikimo netekusiam 45–55 procentų dalyvumo (iki 2023 m. gruodžio 31 d. – darbingumo) kariui mokama 27,93 sveikatos sutrikimo dieną turėto atitinkamo ka […]
9. Jeigu sunkaus sveikatos sutrikimo atveju karys po gydymo (pasibaigus laikinojo nedarbingumo terminui) nėra pripažintas asmeniu su negalia, tačiau liko liekamųjų reiški […]
TAR pastaba: Kariams, kuriems iki įstatymo Nr. XIV-2368 įsigaliojimo (2024-01-01) dėl sveikatos sutrikimo nustatytas iki 40 procentų netektas darbingumas, iki šio įstatym […]
10. Jeigu apysunkio sveikatos sutrikimo atveju karys po gydymo (pasibaigus laikinojo nedarbingumo terminui) nėra pripažintas asmeniu su negalia, tačiau liko liekamųjų rei […]
11. Jeigu lengvo sveikatos sutrikimo atveju karys po gydymo (pasibaigus laikinojo nedarbingumo terminui) nėra pripažintas asmeniu su negalia, tačiau liko liekamųjų reiški […]
12. Jeigu sunkaus, apysunkio ar lengvo sveikatos sutrikimo atveju kariui po gydymo ir laikinojo nedarbingumo termino pabaigos neliko liekamųjų reiškinių (nėra motorinių i […]
13. Kariui žuvus (mirus) dėl priežasčių, susijusių su tarnybinių pareigų vykdymu, ar kai karys nužudytas dėl priežasčių, susijusių su kario statusu, mokama 93,1 atitinkam […]
14. Kariui žuvus (mirus) dėl priežasčių, susijusių su kario statusu, išskyrus šio straipsnio 1 dalyje numatytus atvejus, mokama 9,31 atitinkamo kario laipsnio profesinės  […]
15. Pagal šio straipsnio 13 ir 14 dalis vienkartinė kompensacija lygiomis dalimis išmokama žuvusiojo (mirusiojo) sutuoktiniui, tėvui, motinai ir kiekvienam kario išlaikytiniui. Išlaikytiniai yra nedarbingi asmenys, kurie buvo žuvusiojo (mirusiojo) išlaikomi arba jo žūties (mirties) dieną turėjo teisę gauti iš jo išlaikymą; taip pat žuvusiojo (mirusiojo) vaikai, gimę po jo žūties (mirties); vaikai, iki jiems sukaks 18 metų, o vaikai, kurie mokosi bendrojo ugdymo mokyklose, profesinio mokymo įstaigose, aukštosiose mokyklose pagal nuolatinės ar ištęstinės studijų formų programas, – iki jiems sukaks 24 metai, taip pat asmenys su negalia.
16. Krašto apsaugos ministerija gali drausti savo civilinę atsakomybę kario žūties (mirties) ir sveikatos sutrikimo atvejais.
17. Šiame straipsnyje nurodytų vienkartinių kompensacijų išmokėjimo tvarką nustato Vyriausybė arba jos įgaliota institucija.
18. Šiame straipsnyje nustatytos vienkartinių kompensacijų išmokėjimo sąlygos karo padėties ar ginkluotos gynybos nuo agresijos (karo) metu negalioja.

Cited place: in the same article, shown above.

OLDER EDITION (2023-07-01) of the cited article:
67 straipsnis. Vienkartinės kompensacijos kario žūties (mirties) ar sveikatos sutrikimo atveju
1. Kariui žuvus (mirus) ar sutrikus jo sveikatai dėl priežasčių, susijusių su tarnybinių pareigų vykdymu, arba kai karys nužudytas ar jo sveikata sutrikdyta dėl priežasči […]
2. Kariui žuvus (mirus) dėl priežasčių, susijusių su kario statusu, išskyrus šio straipsnio 1 dalyje nustatytus atvejus, iš Krašto apsaugos ministerijai skirtų asignavimų […]
3. Šiame straipsnyje nustatytos vienkartinės kompensacijos nemokamos, jeigu karys žuvo (mirė) ar jo sveikata sutriko darant nusikalstamą veiką, nevykdant teisėto įsakymo, […]
4. Kario sveikatos sutrikimo sunkumo laipsnį nustato Lietuvos kariuomenės Karinės medicinos ekspertizės komisija, sudaroma ir veikianti Vyriausybės nustatyta tvarka. Kari […]
5. Kario žūties (mirties) ar sveikatos sutrikimo priežastinis ryšys su tarnybinių pareigų vykdymu ar kario statusu nustatomas, jeigu nuo kario mirties fakto ar sveikatos  […]
6. Dėl sveikatos sutrikimo netekusiam 75–100 procentų darbingumo kariui mokama 46,55 atitinkamo kario laipsnio profesinės karo tarnybos kariui pirmaisiais tarnybos metais […]
7. Dėl sveikatos sutrikimo netekusiam 60–70 procentų darbingumo kariui mokama 37,24 atitinkamo kario laipsnio profesinės karo tarnybos kariui pirmaisiais tarnybos metais  […]
8. Dėl sveikatos sutrikimo netekusiam 45–55 procentų darbingumo kariui mokama 27,93 atitinkamo kario laipsnio profesinės karo tarnybos kariui pirmaisiais tarnybos metais  […]
9. Dėl sveikatos sutrikimo netekusiam iki 40 procentų darbingumo kariui mokama 23,28 atitinkamo kario laipsnio profesinės karo tarnybos kariui pirmaisiais tarnybos metais […]
10. Jeigu sunkaus sveikatos sutrikimo atveju karys po gydymo (pasibaigus laikinojo nedarbingumo terminui) netapo neįgalus, tačiau liko liekamųjų reiškinių (sutriko motori […]
11. Jeigu apysunkio sveikatos sutrikimo atveju karys po gydymo (pasibaigus laikinojo nedarbingumo terminui) netapo neįgalus, tačiau liko liekamųjų reiškinių (sutriko moto […]
12. Jeigu lengvo sveikatos sutrikimo atveju karys po gydymo netapo neįgalus, tačiau liko liekamųjų reiškinių (sutriko motorinės ir (ar) sensorinės, ir (ar) psichinės, ir  […]
13. Jeigu sunkaus, apysunkio ar lengvo sveikatos sutrikimo atveju kariui po gydymo ir laikinojo nedarbingumo termino pabaigos neliko liekamųjų reiškinių (nėra motorinių i […]
14. Kariui žuvus (mirus) dėl priežasčių, susijusių su tarnybinių pareigų vykdymu, ar kai karys nužudytas dėl priežasčių, susijusių su kario statusu, mokama 93,1 atitinkam […]
15. Kariui žuvus (mirus) dėl priežasčių, susijusių su kario statusu, išskyrus šio straipsnio 1 dalyje numatytus atvejus, mokama 9,31 atitinkamo kario laipsnio profesinės karo tarnybos kariui pirmaisiais tarnybos metais nustatyto dydžio tarnybinių atlyginimų vienkartinė kompensacija. Kariūnui žuvus (mirus) dėl priežasčių, susijusių su kario statusu, išskyrus šio straipsnio 1 dalyje numatytus atvejus, mokama 9,31 profesinės karo tarnybos eiliniui pirmaisiais tarnybos metais nustatyto dydžio tarnybinių atlyginimų vienkartinė kompensacija. Vienkartinė kompensacija krašto apsaugos ministro sprendimu gali būti išmokama dalimis, bet ne ilgiau kaip per 12 mėnesių nuo sprendimo dėl vienkartinės kompensacijos išmokėjimo priėmimo dienos.
16. Pagal šio straipsnio 14 ir 15 dalis vienkartinė kompensacija lygiomis dalimis išmokama žuvusiojo (mirusiojo) sutuoktiniui, tėvui, motinai ir kiekvienam kario išlaikyt […]
17. Krašto apsaugos ministerija gali drausti savo civilinę atsakomybę kario žūties (mirties) ir sveikatos sutrikimo atvejais.
18. Šiame straipsnyje nurodytų vienkartinių kompensacijų išmokėjimo tvarką nustato Vyriausybė arba jos įgaliota institucija.
19. Šiame straipsnyje nustatytos vienkartinių kompensacijų išmokėjimo sąlygos karo padėties ar ginkluotos gynybos nuo agresijos (karo) metu negalioja.

OLDER EDITION (2023-07-01) of the citing provision (67 str. 5 d.):
5. Kario žūties (mirties) ar sveikatos sutrikimo priežastinis ryšys su tarnybinių pareigų vykdymu ar kario statusu nustatomas, jeigu nuo kario mirties fakto ar sveikatos sutrikimo nustatymo nepraėjo daugiau kaip 3 metai. Tarnybinio tyrimo ir Lietuvos kariuomenės Karinės medicinos ekspertizės komisijų sprendimai gali būti skundžiami teismui per 10 dienų nuo jų įteikimo kariui arba kitiems šio straipsnio 15 dalyje nurodytiems asmenims ar jų atstovams.

### 9784b5cb2e34
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „15 dalyje“ veda į  krašto apsaugos sistemos organizavimo ir karo tarnybos įsta 67 str. 15 d., bet tekstas, kuris ten buvo 2023-07-01 redakcijoje, dabar yra 67 str. 14 d.
Reference: „15 dalyje“ at 67 str. 5 d.
Adopted / register number of the citing law: Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymas

---

## Lietuvos Respublikos finansinio tvarumo įstatymas
Citing article, whole:
126 straipsnis. Trečiųjų asmenų teisės
>>> 1. Lietuvos Respublikoje ar kitoje valstybėje narėje priimtas sprendimas taikyti įstaigos veiklą ribojančias priemones ar sprendimas pradėti įstaigos likvidavimo bylą neriboja įstaigos kreditorių ar kitų trečiųjų asmenų daiktinių teisių į įstaigai nuosavybės teise priklausantį ir priimant minėtus sprendimus kitoje valstybėje narėje, o ne toje, kurioje buvo priimti minėti sprendimai, esantį turtą. Viešame registre įregistruota trečiųjų asmenų teisė įsigyti šio straipsnio [[1 dalyje]] nurodytą daiktinę teisę taip pat laikoma daiktine teise.
2. Lietuvos Respublikoje ar kitoje valstybėje narėje priimtas sprendimas taikyti įstaigos veiklą ribojančias priemones ar sprendimas pradėti įstaigos likvidavimo bylą turtą perkančiajai įstaigai neriboja turto pardavėjo nuosavybės teisių, jeigu priimant minėtus sprendimus toks turtas buvo kitoje valstybėje narėje, o ne toje, kurioje buvo priimti minėti sprendimai.
3. Lietuvos Respublikoje ar kitoje valstybėje narėje priimtas sprendimas taikyti įstaigos veiklą ribojančias priemones ar sprendimas pradėti įstaigos likvidavimo bylą turtą parduodančiai įstaigai negali būti pagrindas nutraukti turto pirkimo–pardavimo sutartį ar jos nevykdyti ir neriboja turto pirkėjo teisių įsigyti turtą, jeigu minėtų sprendimų priėmimo metu toks turtas buvo kitoje ES valstybėje narėje, o ne toje, kurioje buvo priimti minėti sprendimai.
4. Lietuvos Respublikoje ar kitoje valstybėje narėje priimtas sprendimas taikyti įstaigos veiklą ribojančias priemones ar sprendimas pradėti įstaigos likvidavimo bylą neriboja įstaigos kreditorių teisės įskaityti savo reikalavimus į įstaigos reikalavimus, jeigu tai leidžia įstaigos reikalavimą reglamentuojantys įstatymai.
5. Šio straipsnio 1, 2, 3 ir 4 dalių nuostatos neriboja teisės Lietuvos Respublikos įstatymų nustatytais būdais teismo tvarka spręsti klausimus dėl sandorių, pažeidžiančių įstaigos kreditorių interesus, negaliojimo, pripažinimo negaliojančiais ar uždraudimo juos vykdyti.
6. Šio straipsnio 5 dalyje nurodyti sandoriai negali būti laikomi negaliojančiais, negali būti pripažįstami negaliojančiais ir negali būti uždraudžiama juos vykdyti, jeigu suinteresuotas asmuo pateikia įrodymus, kad:
1) tokiam sandoriui taikoma ne Lietuvos Respublikos, o kitos valstybės narės teisė ir
2) tokiam sandoriui taikoma teisė nesuteikia galimybės ginčyti tokį sandorį nagrinėjamoje byloje.

Cited place: in the same article, shown above.

### 33481bdabf53
Tool says: the provision refers to itself.
Details: 126 str. 1 d. nurodo pats save: „1 dalyje“ veda į 126 str. 1 d.
Reference: „1 dalyje“ at 126 str. 1 d.
Adopted / register number of the citing law: Lietuvos Respublikos finansinio tvarumo įstatymas

---

## Lietuvos Respublikos įstatymas dėl Europos Sąjungos valstybių narių sprendimų baudžiamosiose bylose tarpusavio pripažinimo ir vykdymo
Citing article, whole:
24^1 straipsnis. Sprendimo dėl laisvės atėmimo bausmės perdavimo vykdyti kitai Europos Sąjungos valstybei narei ypatumai, susiję su Europos arešto orderio vykdymu
>>> 1. Jeigu kitos Europos Sąjungos valstybės narės pilietis ar nuolat joje gyvenantis asmuo buvo perduotas baudžiamojo persekiojimo tikslais Europos arešto orderį išdavusiai Lietuvos Respublikai su sąlyga, kad nuteistasis bus grąžintas į jį perdavusią Europos Sąjungos valstybę narę atlikti jam paskirtos su laisvės atėmimu susijusios bausmės, priimtas sprendimas dėl laisvės atėmimo bausmės perduodamas vykdyti jį perdavusiai Europos Sąjungos valstybei narei šio įstatymo nustatyta tvarka, įskaitant šio straipsnio [[2 dalyje]] numatytus ypatumus.
2. Šio straipsnio 1 dalyje nurodytu atveju dėl Lietuvos Respublikos teismo sprendimo dėl laisvės atėmimo bausmės perdavimo vykdyti kitai Europos Sąjungos valstybei narei sprendžia sprendimą dėl laisvės atėmimo bausmės priėmęs Lietuvos Respublikos teismas. Teismas, priimdamas nutartį, nesprendžia, ar yra šio įstatymo 18 straipsnyje numatytos sąlygos perduoti vykdyti sprendimą dėl laisvės atėmimo bausmės kitai Europos Sąjungos valstybei narei.
IV SKYRIUS
SPRENDIMŲ DĖL SU LAISVĖS ATĖMIMU NESUSIJUSIOS BAUSMĖS AR SPRENDIMŲ DĖL PROBACIJOS PRIPAŽINIMAS IR VYKDYMAS LIETUVOS RESPUBLIKOJE

### c183b1ba8206
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 24^1 str. 1 d. siunčia į 24^1 str. 2 d., o 24^1 str. 2 d. ( įstatymas dėl Europos Sąjungos valstybių narių sp) siunčia atgal į 24^1 str. 1 d.
Reference: „2 dalyje“ at 24^1 str. 1 d.
The other provision (24^1 str. 2 d.): Šio straipsnio 1 dalyje nurodytu atveju dėl Lietuvos Respublikos teismo sprendimo dėl laisvės atėmimo bausmės perdavimo vykdyti kitai Europos Sąjungos valstybei narei sprendžia sprendimą dėl laisvės atėmimo bausmės priėmęs Lietuvos Respublikos teismas.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl Europos Sąjungos valstybių narių sprendimų baudžiamosiose bylose tarpusavio pripažinimo ir vykdymo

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

## Lietuvos Respublikos gyventojų pajamų mokesčio įstatymas
Citing article, long: the part in question whole, the rest shortened:
2 straipsnis. Pagrindinės Įstatymo sąvokos
1. Lietuvos Respublikos teritorija (toliau – Lietuva) – Lietuvos Respublikos teritorija ir greta Lietuvos Respublikos teritorinių vandenų esantis plotas, kuriame pagal Li […]
2. Gyventojas – nuolatinis ir nenuolatinis Lietuvos gyventojas.
3. Nuolatinis Lietuvos gyventojas – fizinis asmuo, kuris laikomas nuolatiniu Lietuvos gyventoju pagal šio Įstatymo 4 straipsnio nuostatas.
4. Nenuolatinis Lietuvos gyventojas – fizinis asmuo, kuris pagal šio Įstatymo 4 straipsnio nuostatas nelaikomas nuolatiniu Lietuvos gyventoju.
5. Honoraras – atlyginimas už autorine licencine sutartimi suteiktą teisę panaudoti kūrinį, atlyginimas už suteiktas gretutines teises, pajamos, gautos kaip atlyginimas u […]
6. Indėlis – indėlininko piniginės lėšos, laikomos komerciniame banke, skyriuje, kredito unijoje arba kitoje kredito įstaigoje pagal indėlio ir (ar) sąskaitos sutartis, i […]
7. Individuali veikla – savarankiška veikla, kuria versdamasis gyventojas siekia gauti pajamų ar kitokios ekonominės naudos per tęstinį laikotarpį:
1) savarankiška bet kokio pobūdžio komercinė arba gamybinė veikla, išskyrus nekilnojamųjų pagal prigimtį daiktų pardavimo ir (ar) nuomos veiklą, taip pat finansinių priem […]
2) savarankiška kūryba, mokslinė, profesinė ir kita panašaus pobūdžio savarankiška veikla;
3) savarankiška sporto veikla;
4) savarankiška atlikėjo veikla.
8. Sporto veikla – sportininko (gyventojo, kuris atlieka tam tikrą fizinę ar protinę veiklą, grindžiamą tam tikromis taisyklėmis ir organizuojamą tam tikra specialiai šia […]
9. Atlikėjo veikla – atlikėjo (aktoriaus, dainininko, muzikanto, dirigento, šokėjo ar kito vaidinančio, dainuojančio, skaitančio, deklamuojančio arba kitaip atliekančio l […]
10. Kūryba – kūrinių, kurie gali būti autorių teisių objektas, kūrimas ir turtinių teisių į savo sukurtus kūrinius perleidimas.
11. Išvestinės finansinės priemonės – Lietuvos Respublikos finansinių priemonių rinkų įstatymo 3 straipsnio 15 dalies 4, 5, 6, 7, 8, 9 ir 10 punktuose nurodytos finansinė […]
12. Nuolatinė buveinė – kaip ši sąvoka apibrėžta Lietuvos Respublikos pelno mokesčio įstatyme (toliau – Pelno mokesčio įstatymas).
13. Nuolatinė bazė – nenuolatinio Lietuvos gyventojo individualios veiklos, išskyrus sporto bei atlikėjo veiklą, (toliau šioje dalyje vadinama – veikla) Lietuvoje išraišk […]
14. Pajamos – pozityviosios pajamos, priskiriamos Europos ekonominių interesų grupės pajamos, nutraukus gyvybės draudimo sutartis ar išstojus iš pensijų fondo grąžinamos įmokos (ar jų dalis), atlygis už atliktus darbus, suteiktas paslaugas, už perduotas ar suteiktas teises, už parduotą ar kitaip perleistą, investuotą turtą ar lėšas ir (arba) kita nauda pinigais ir (arba) natūra, išskyrus:
1) dėl įstatinio kapitalo didinimo akcininkams proporcingai jų turimų akcijų skaičiui nemokamai išduotas akcijas arba anksčiau išleistų akcijų nominalios vertės padidinimo sumą, taip pat pajaus vertės ar dalies padidinimo sumą dėl pagrindinio kapitalo didinimo pajininkams ir nariams proporcingai jų turimai pajų vertei ar daliai, taip pat mažinant vieneto įstatinį kapitalą gaunamas lėšas (jų dalį) ir (arba) turtą (jo dalį), tenkančius įstatinio kapitalo, sudaryto iš vieneto dalyvių įnašų, sumažinimo daliai;
>>> 2) nekilnojamąjį daiktą, susigrąžintą pagal Lietuvos Respublikos piliečių nuosavybės teisių į išlikusį nekilnojamąjį turtą atkūrimo įstatymą, bei atkurtas santaupas pagal Lietuvos Respublikos gyventojų santaupų atkūrimo įstatymą;
3) gyventojo (Europos ekonominių interesų grupės dalyvio) gautą Europos ekonominių interesų grupės pelną ar jo dalį;
4) gyventojo (gyventojui) apskaičiuotą pardavimo pridėtinės vertės mokesčio sumą už patiektas prekes ir suteiktas paslaugas;
5) sumas (išskyrus asmens, susijusio su gyventoju darbo santykiais ar jų esmę atitinkančiais santykiais, kompensuojamas gyventojo išlaidas), skirtas nakvynės, maitinimo, registravimosi dalyvauti renginyje bei kelionės išlaidoms padengti, jeigu šios išlaidos susijusios su teisės aktų nustatyta tvarka organizuojama gyventojo savanoriška veikla ar darbo funkcijomis arba individualia veikla;
6) gyventojų gautą naudą, jeigu neįmanoma nustatyti konkretaus gyventojo gautos individualios naudos;
7) tarp Pelno mokesčio įstatymo 41 straipsnio 1 dalies 2 punkte nustatytų vienetų Pelno mokesčio įstatymo 41 straipsnio 2 dalyje nustatytais reorganizavimo ar perleidimo atvejais vykdomų operacijų metu susidariusį turto vertės skirtumą, kai gaunamos akcijos (dalys, pajai) vieneto dalyvių turimas šio vieneto akcijas (dalis, pajus) mainais keičiant į kito vieneto akcijas (dalis, pajus), išskyrus akcijų kainų skirtumo apmokėjimą pinigais;
8) tarp Pelno mokesčio įstatymo 41 straipsnio 1 dalies 1 punkte nustatytų vienetų Pelno mokesčio įstatymo 41 straipsnio 2 dalyje nustatytais reorganizavimo ar perleidimo atvejais vykdomų operacijų metu susidariusį turto vertės skirtumą, kai gaunamos akcijos (dalys, pajai) vieneto dalyvių turimas šio vieneto akcijas (dalis, pajus) mainais keičiant į kito vieneto akcijas (dalis, pajus), išskyrus akcijų kainų skirtumo apmokėjimą pinigais.
15. Pajamos natūra – neatlygintinai, mainais arba lengvatine kaina (konkrečiam gyventojui dėl tam tikrų interesų ar sandorių įtakos nustatyta mažesne negu tikroji rinkos  […]
16. Pajamos, kurių šaltinis yra Lietuvoje:
1) bet kokios veiklos Lietuvoje pajamos;
2) pajamos už nekilnojamojo pagal prigimtį daikto, esančio Lietuvoje, nuomą;
3) pajamos, gautos už parduotą ar kitokiu būdu perleistą nuosavybėn kilnojamąjį daiktą, jeigu šios rūšies daiktui pagal Lietuvos Respublikos teisės aktus privaloma teisin […]
4) kitos šios dalies 1–3 punktuose nenurodytos pajamos, gautos iš nuolatinių Lietuvos gyventojų, iš Lietuvos vienetų, iš užsienio vienetų per jų nuolatines buveines ir iš […]
17. Pajamos, kurių šaltinis yra ne Lietuvoje, – visos pajamos, išskyrus šio straipsnio 16 dalyje išvardytas pajamas.
18. Pozityviosios pajamos – kontroliuojamojo užsienio apmokestinamojo vieneto pajamos ar jų dalis, įskaitomos į nuolatinio Lietuvos gyventojo pajamas paskutinę kontroliuo […]
TAR pastaba. 18 dalies nuostatos taikomos apskaičiuojant ir deklaruojant 2019 metų ir vėlesnių mokestinių laikotarpių pajamas.
19. Susiję asmenys – asmenys laikomi susijusiais, jei bet kurią ataskaitinio mokestinio laikotarpio arba mokestinio laikotarpio, buvusio prieš ataskaitinį mokestinį laiko […]
1) gyventojas, esantis vieneto dalyviu, ir tas vienetas arba
2) gyventojas, esantis vieneto valdymo organų nariu, ir tas vienetas, arba
3) gyventojas, kurio sutuoktinis, sužadėtinis arba sugyventinis yra vieneto valdymo organų narys, ir tas vienetas, arba
4) gyventojas ir jo sutuoktinis, sužadėtinis, sugyventinis, taip pat gyventojas ir su juo giminystės ryšiais (tiesiąja giminystės linija iki antrojo laipsnio, šonine gimi […]
5) du gyventojai, kurie yra to paties vieneto dalyviai ir kiekvienas iš jų tiesiogiai ar netiesiogiai valdo daugiau kaip 25 procentus akcijų (dalių, pajų) tame vienete, a […]
6) du gyventojai, kurie yra to paties vieneto dalyviai ir kiekvienas jų tiesiogiai ar netiesiogiai valdo daugiau kaip 25 procentus to vieneto akcijų (dalių, pajų) kartu s […]
7) gyventojas ir jo nuolatinė bazė.
20. Tikroji rinkos kaina – suma, už kurią gali būti apsikeista turtu arba kuria, sudarius tiesioginį sandorį, gali būti įskaitytas nepriklausomų ir ketinančių pirkti arba […]
21. Tikslinė teritorija – kaip ši sąvoka apibrėžta Pelno mokesčio įstatyme.
22. Verslo liudijimas – šio Įstatymo ir jį įgyvendinančių teisės aktų nustatyta tvarka išduotas dokumentas, patvirtinantis nustatyto fiksuoto dydžio pajamų mokesčio sumok […]
23. Vienetas – Lietuvos vienetas ir užsienio vienetas.
24. Vieneto dalyvis – asmuo, kuris turi nuosavybės teisę į vieneto turtą, arba asmuo, kuris neišsaugo nuosavybės teisių į vieneto turtą, bet įgyja prievolinių teisių ir ( […]
25. Lietuvos vienetas – juridinis asmuo, įsteigtas Lietuvos Respublikos teisės aktų nustatyta tvarka, taip pat užsienio vieneto filialas arba atstovybė, įsteigti Lietuvos […]
26. Užsienio vienetas – užsienio valstybės juridinis asmuo ar organizacija, kurių buveinė yra užsienio valstybėje ir kurie įsteigti arba kitokiu būdu organizuoti pagal už […]
27. Kontroliuojamasis vienetas – vienetas, laikomas kontroliuojamu nuolatinio Lietuvos gyventojo (toliau – kontroliuojantis asmuo), jeigu:
1) jis yra kontroliuojančio asmens kontroliuojamas paskutinę mokestinio laikotarpio dieną ir
2) jame kontroliuojantis asmuo tiesiogiai ar netiesiogiai valdo daugiau kaip 50 procentų akcijų (dalių, pajų) ar kitų teisių į paskirstytinojo pelno dalį arba išimtinių t […]
3) jame kontroliuojantis asmuo kartu su susijusiais asmenimis valdo daugiau kaip 50 procentų akcijų (dalių, pajų) ar kitų teisių į paskirstytinojo pelno dalį arba išimtin […]
27^1. Kontroliuojamasis užsienio apmokestinamasis vienetas (toliau – kontroliuojamasis užsienio vienetas) – užsienio vienetas, kuriame nuolatinis Lietuvos gyventojas vien […]
TAR pastaba. 27^1 dalies nuostatos taikomos apskaičiuojant ir deklaruojant 2019 metų ir vėlesnių mokestinių laikotarpių pajamas.
28. Turtas – kilnojamieji ir nekilnojamieji daiktai, finansinės priemonės, kitas nematerialus turtas.
29. Individualios veiklos turtas – turtas (ar jo dalis), kurį (kurią) gyventojas naudoja tik savo individualiai veiklai, išskyrus individualią veiklą, kuria verčiamasi tu […]
30. Nuolatinė gyvenamoji vieta – bet kokia vieta, kurioje fizinis asmuo turi galimybę gyventi ir kurią jis įkuria, išlaiko ir naudojasi.
31. Darbo santykiai arba jų esmę atitinkantys santykiai – santykiai, kai darbas atliekamas pagal darbo sutartis, taip pat bet kokia kita veikla, vykdoma teisinių santykių […]
32. Asocijuoti asmenys – asmenys (vienetai arba fiziniai asmenys), kai jie atitinka bent vieną iš šių kriterijų:
1) yra susiję asmenys;
2) gali vienas kitam daryti įtaką, dėl kurios tarpusavio sandorių arba ūkinių operacijų sąlygos būtų kitokios negu tuo atveju, jeigu kiekvienas šių asmenų siektų sau maks […]
33. Pajamos iš žemės ūkio veiklos – pajamos iš žemės ūkio produktų gamybos, kaip tai apibrėžta Lietuvos Respublikos žemės ūkio, maisto ūkio ir kaimo plėtros įstatyme, paj […]
34. Su darbo santykiais ar jų esmę atitinkančiais santykiais susijusios pajamos – pajamos, gautos iš šio straipsnio 31 dalyje nurodytos veiklos, taip pat individualios įm […]
35. Netenka galios 2018-01-01.
36. Finansinė priemonė – kaip ši sąvoka apibrėžta Lietuvos Respublikos finansinių priemonių rinkų įstatyme, taip pat kiti vertybiniai popieriai.
37. Ne nuosavybės vertybiniai popieriai – kaip ši sąvoka apibrėžta Lietuvos Respublikos vertybinių popierių įstatyme, taip pat kiti vertybiniai popieriai.
38. Atliekos – kaip ši sąvoka apibrėžta Lietuvos Respublikos atliekų tvarkymo įstatyme.
38^1. Investicinė sąskaita – Europos ekonominės erdvės valstybėje, Ekonominio bendradarbiavimo ir plėtros organizacijos valstybėje narėje ar valstybėje, su kuria Lietuva  […]
39. Kitos šiame Įstatyme vartojamos sąvokos suprantamos taip, kaip apibrėžiamos Lietuvos Respublikos mokesčių administravimo įstatyme, Pelno mokesčio įstatyme, Lietuvos R […]

### 46414947698f
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2011-08-01: Lietuvos Respublikos gyventojų santaupų atkūrimo įstatymas
Register: the cited law is not in force since 2011-08-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos gyventojų santaupų atkūrimo įstatymas; būsena – negalioja; priimtas 1997-06-05; įsigaliojo 1997-06-20; nebegalioja nuo 2011-08-01 (https://e-tar.lt/portal/lt/legalAct/TAR.4977D85DEA99). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos gyventojų pajamų mokesčio įstatymas

---

## Lietuvos Respublikos advokatūros įstatymo įsigaliojimo ir įgyvendinimo įstatymas
Citing article, whole:
10 straipsnis. Netekę galios teisės aktai
¶1 Įsigaliojus Advokatūros įstatymui, netenka galios:
1) Lietuvos Respublikos advokatūros įstatymas (Žin., 1998, Nr. 64-1840);
>>> 2) Lietuvos Respublikos advokatūros įstatymo įgyvendinimo įstatymas (Žin., 1998, Nr. 64-1841);
3) Lietuvos Respublikos advokatūros įstatymo 7, 15 straipsnių pakeitimo ir papildymo ir Advokatūros įstatymo įgyvendinimo įstatymo 5 straipsnio pripažinimo netekusiu galios įstatymas (Žin., 1999, Nr. 19-508);
4) Lietuvos Respublikos advokatūros įstatymo 7 ir 24 straipsnių papildymo įstatymas (Žin., 1999, Nr. 57-1830);
5) Lietuvos Respublikos advokatūros įstatymo 35 straipsnio pakeitimo įstatymas (Žin., 1999, Nr. 102-2923);
6) Lietuvos Respublikos advokatūros įstatymo 44 straipsnio papildymo įstatymas (Žin., 1999, Nr. 104-2975);
7) Lietuvos Respublikos advokatūros įstatymo įgyvendinimo įstatymo 6 straipsnio pakeitimo įstatymas (Žin., 2000, Nr. 64-1925);
8) Lietuvos Respublikos advokatūros įstatymo 9 straipsnio papildymo įstatymas (Žin., 2000, Nr. 64-1926);
9) Lietuvos Respublikos advokatūros įstatymo 7 ir 18 straipsnių papildymo ir Įstatymo papildymo nauju dešimtuoju skirsniu įstatymas (Žin., 2001, Nr. 108-3903).

### f899976f6259
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2004-04-06: Lietuvos Respublikos advokatūros įstatymo įgyvendinimo įstatymas
Register: the cited law is not in force since 2004-04-06.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos advokatūros įstatymo įgyvendinimo įstatymas; būsena – negalioja; priimtas 1998-06-25; įsigaliojo 1998-07-17; nebegalioja nuo 2004-04-06 (https://e-tar.lt/portal/lt/legalAct/TAR.0427526E68A6). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos advokatūros įstatymo įsigaliojimo ir įgyvendinimo įstatymas

---

## Lietuvos Respublikos vienkartinio gyventojų turto deklaravimo įstatymas
Citing article, whole:
6 straipsnis. Įstatymų pripažinimas netekusiais galios
¶1 Įsigaliojus šiam Įstatymui, pripažįstami netekusiais galios:
1) Lietuvos Respublikos įstatymas „Dėl brangų turtą įsigijusių arba įsigyjančių Lietuvos Respublikos gyventojų pajamų deklaravimo“ (Žin., 1993, Nr. 70-1304);
2) Lietuvos Respublikos įstatymas „Dėl Lietuvos Respublikos įstatymo „Dėl brangų turtą įsigijusių arba įsigyjančių Lietuvos Respublikos gyventojų pajamų deklaravimo“ pakeitimo ir papildymo“ (Žin., 1995, Nr. 44-1075);
3) Lietuvos Respublikos įstatymo „Dėl Lietuvos Respublikos gyventojų pajamų brangiam turtui įsigyti arba kitų įsigytų bei perleidžiamų lėšų deklaravimo“ 12^(2) straipsnio pakeitimo ir papildymo įstatymas (Žin., 1996, Nr. 30-734);
4) Lietuvos Respublikos įstatymo „Dėl Lietuvos Respublikos gyventojų pajamų brangiam turtui įsigyti arba kitų įsigytų bei perleidžiamų lėšų deklaravimo“ 3 ir 12^(2) straipsnių pakeitimo įstatymas (Žin., 1997, Nr. 28-663);
5) Lietuvos Respublikos įstatymo „Dėl Lietuvos Respublikos gyventojų pajamų brangiam turtui įsigyti arba kitų įsigytų bei perleidžiamų lėšų deklaravimo“ 3, 8, 10 straipsnių pakeitimo ir papildymo įstatymas (Žin., 2000, Nr. 85-2582);
>>> 6) Lietuvos Respublikos azartinių lošimų įstatymo, Darbo sutarties įstatymo, Įstatymo „Dėl Lietuvos Respublikos gyventojų pajamų brangiam turtui įsigyti arba kitų įsigytų bei perleidžiamų lėšų deklaravimo“, Gyventojų turto ir pajamų deklaravimo įstatymo pakeitimo įstatymo trečiasis skirsnis (Žin., 2002, Nr. 116-5191).
¶2 Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
¶3 RESPUBLIKOS PREZIDENTAS ROLANDAS PAKSAS
¶4 _________________
¶5 Pakeitimai:
1.
¶6 Lietuvos Respublikos Seimas, Įstatymas
¶7 VIENKARTINIO GYVENTOJŲ TURTO DEKLARAVIMO ĮSTATYMO PAPILDYMO 4(1) STRAIPSNIU ĮSTATYMAS
¶8 *** Pabaiga ***
¶9 Redagavo: Aušrinė Trapinskienė (2004-03-30)
¶10 [email protected]

### 819dcaff546b
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2003-01-01: Lietuvos Respublikos darbo sutarties įstatymas
Register: the cited law is not in force since 2003-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos darbo sutarties įstatymas; būsena – negalioja; priimtas 1991-11-28; įsigaliojo 1992-01-01; nebegalioja nuo 2003-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.2CE9084B15DA). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos vienkartinio gyventojų turto deklaravimo įstatymas

---

## Lietuvos Respublikos kardomojo kalinimo įstatymo įgyvendinimo įstatymas
Citing article, whole:
1 straipsnis. Kardomojo kalinimo įstatymo reikalavimų taikymas
>>> 1. Nustatyti, kad Kardomojo kalinimo įstatymo, išskyrus 14 straipsnį, reikalavimai taikomi ir asmenims, sulaikytiems prevencine tvarka pagal Lietuvos Respublikos baudžiamojo proceso kodekso [[501 straipsnį]].
2. Nustatyti, kad Kardomojo kalinimo įstatymo, išskyrus 17 straipsnį, reikalavimai taikomi ir asmenims, nuteistiems mirties bausme, nuo nuosprendžio įsiteisėjimo iki bausmės įvykdymo momento.

### 862112933ad6
Tool says: the reference is older than the law that has this title today.
Details: „501 straipsnį“ → Lietuvos Respublikos baudžiamojo proceso kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Baudžia baudžiamojo proceso kodekso
Reference: „501 straipsnį“ at 1 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo proceso kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Baudžiamojo proceso kodeksas; būsena – galioja; priimtas 2002-03-14; įsigaliojo 2002-04-09; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.EC588C321777). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos kardomojo kalinimo įstatymo įgyvendinimo įstatymas

---

## Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusi
Citing article, whole:
3^1 straipsnis. Administracinė atsakomybė už veikas, kurios nuo 2017 m. sausio 1 d. užtraukia baudžiamąją atsakomybę
>>> ¶1 Už iki 2017 m. sausio 1 d. padarytas Administracinių teisės pažeidimų kodekse numatytų administracinių teisės pažeidimų požymių turinčias veikas, už kurias nuo 2017 m. sausio 1 d. atsakomybė nustatyta Lietuvos Respublikos baudžiamajame kodekse, skiriamos Administracinių teisės pažeidimų kodekso nustatytos nuobaudos Administracinių teisės pažeidimų kodekso nustatyta tvarka.

### 00a0b66485cc
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2017-01-01: Lietuvos Respublikos administracinių teisės pažeidimų kodeksas
Register: the cited law is not in force since 2017-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos administracinių teisės pažeidimų kodeksas; būsena – negalioja; priimtas 1984-12-13; įsigaliojo 1985-04-01; nebegalioja nuo 2017-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.FC2B71C84492). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusižengimų kodeksas

### 29a62240060a
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2017-01-01: Lietuvos Respublikos administracinių teisės pažeidimų kodeksas
Register: the cited law is not in force since 2017-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos administracinių teisės pažeidimų kodeksas; būsena – negalioja; priimtas 1984-12-13; įsigaliojo 1985-04-01; nebegalioja nuo 2017-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.FC2B71C84492). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusižengimų kodeksas

### efd683e12ce1
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2017-01-01: Lietuvos Respublikos administracinių teisės pažeidimų kodeksas
Register: the cited law is not in force since 2017-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos administracinių teisės pažeidimų kodeksas; būsena – negalioja; priimtas 1984-12-13; įsigaliojo 1985-04-01; nebegalioja nuo 2017-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.FC2B71C84492). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusižengimų kodeksas

---

## Lietuvos Respublikos kriminalinės žvalgybos įstatymas
Citing article, whole:
26 straipsnis. Netekę galios teisės aktai
¶1 Įsigaliojus šiam įstatymui, netenka galios:
>>> 1) Lietuvos Respublikos operatyvinės veiklos įstatymas (Žin., 2002, Nr. 65-2633);
2) Lietuvos Respublikos operatyvinės veiklos įstatymo 3, 7, 10, 23 straipsnių pakeitimo bei papildymo ir 24 straipsnio pripažinimo netekusiu galios įstatymas (Žin., 2002, Nr. 123-5515);
3) Lietuvos Respublikos operatyvinės veiklos įstatymo 3, 5, 9, 11, 17, 19 straipsnių pakeitimo ir 25 straipsnio pripažinimo netekusiu galios įstatymas (Žin., 2003, Nr. 47-2063);
4) Lietuvos Respublikos operatyvinės veiklos įstatymo 23 straipsnio pakeitimo įstatymas (Žin., 2003, Nr. 54-2369);
5) Lietuvos Respublikos operatyvinės veiklos įstatymo 10 ir 11 straipsnių pakeitimo įstatymas (Žin., 2009, Nr. 141-6202);
6) Lietuvos Respublikos operatyvinės veiklos įstatymo 15 straipsnio pakeitimo įstatymas (Žin., 2010, Nr. 86-4515);
>>> 7) Lietuvos Respublikos operatyvinės veiklos įstatymo [[3, 17 straipsnių]] ir penktojo skirsnio pavadinimo pakeitimo ir papildymo įstatymas (Žin., 2010, Nr. 86-4521);
8) Lietuvos Respublikos operatyvinės veiklos įstatymo 17 straipsnio papildymo ir pakeitimo įstatymas (Žin., 2011, Nr. 57-2704);
9) Lietuvos Respublikos operatyvinės veiklos įstatymo 3, 7, 9, 10, 11, 12, 13, 21, 23 straipsnių pakeitimo ir papildymo įstatymas (Žin., 2011, Nr. 65-3047);
10) Lietuvos Respublikos operatyvinės veiklos įstatymo 9 straipsnio pakeitimo įstatymas (Žin., 2012, Nr. 42-2043).
¶2 Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
¶3 RESPUBLIKOS PREZIDENTĖ DALIA GRYBAUSKAITĖ
¶4 Lietuvos Respublikos
¶5 kriminalinės žvalgybos įstatymo
¶6 priedas
¶7 ĮGYVENDINAMI EUROPOS SĄJUNGOS TEISĖS AKTAI
¶8 2024 m. balandžio 24 d. Europos Parlamento ir Tarybos direktyva (ES) 2024/1226 dėl nusikalstamų veikų apibrėžties ir sankcijų už Sąjungos ribojamųjų priemonių pažeidimą, kuria iš dalies keičiama Direktyva (ES) 2018/1673.
¶9 __________________
¶10 Papildyta priedu:
¶11 Pakeitimai:
1.
¶12 Lietuvos Respublikos Seimas, Įstatymas
¶13 Lietuvos Respublikos kriminalinės žvalgybos įstatymo 8 straipsnio pakeitimo įstatymas
2.
¶14 Lietuvos Respublikos Seimas, Įstatymas
¶15 Lietuvos Respublikos kriminalinės žvalgybos įstatymo 8 straipsnio pakeitimo įstatymas
3.
¶16 Lietuvos Respublikos Seimas, Įstatymas
¶17 Lietuvos Respublikos kriminalinės žvalgybos įstatymo 2, 5, 21 ir 22 straipsnių pakeitimo įstatymas
4.
¶18 Lietuvos Respublikos Seimas, Įstatymas
¶19 Lietuvos Respublikos kriminalinės žvalgybos įstatymo Nr. XI-2234 8 straipsnio pakeitimo
5.
¶20 Lietuvos Respublikos Seimas, Įstatymas
¶21 Lietuvos Respublikos kriminalinės žvalgybos įstatymo Nr. XI-2234 6 straipsnio pakeitimo įstatymas
6.
¶22 Lietuvos Respublikos Seimas, Įstatymas
¶23 Lietuvos Respublikos kriminalinės žvalgybos įstatymo Nr. XI-2234 8 straipsnio pakeitimo įstatymas
7.
¶24 Lietuvos Respublikos Seimas, Įstatymas
¶25 Lietuvos Respublikos kriminalinės žvalgybos įstatymo Nr. XI-2234 5 ir 22 straipsnių pakeitimo įstatymas
8.
¶26 Lietuvos Respublikos Seimas, Įstatymas
¶27 Lietuvos Respublikos kriminalinės žvalgybos įstatymo Nr. XI-2234 8 straipsnio pakeitimo įstatymas
9.
¶28 Lietuvos Respublikos Seimas, Įstatymas
¶29 Lietuvos Respublikos kriminalinės žvalgybos įstatymo Nr. XI-2234 8 straipsnio pakeitimo įstatymas
10.
¶30 Lietuvos Respublikos Seimas, Įstatymas
¶31 Lietuvos Respublikos kriminalinės žvalgybos įstatymo Nr. XI-2234 19 straipsnio pakeitimo įstatymas
11.
¶32 Lietuvos Respublikos Seimas, Įstatymas
¶33 Lietuvos Respublikos kriminalinės žvalgybos įstatymo Nr. XI-2234 2 straipsnio pakeitimo įstatymas
12.
¶34 Lietuvos Respublikos Seimas, Įstatymas
¶35 Lietuvos Respublikos kriminalinės žvalgybos įstatymo Nr. XI-2234 8 straipsnio pakeitimo įstatymas
13.
¶36 Lietuvos Respublikos Seimas, Įstatymas
¶37 Lietuvos Respublikos kriminalinės žvalgybos įstatymo Nr. XI-2234 8 straipsnio pakeitimo įstatymas
14.
¶38 Lietuvos Respublikos Seimas, Įstatymas
¶39 Lietuvos Respublikos kriminalinės žvalgybos įstatymo Nr. XI-2234 20 straipsnio pakeitimo įstatymas
15.
¶40 Lietuvos Respublikos Seimas, Įstatymas
¶41 Lietuvos Respublikos kriminalinės žvalgybos įstatymo Nr. XI-2234 2 straipsnio pakeitimo įstatymas
16.
¶42 Lietuvos Respublikos Seimas, Įstatymas
¶43 Lietuvos Respublikos kriminalinės žvalgybos įstatymo Nr. XI-2234 8 straipsnio pakeitimo įstatymas
17.
¶44 Lietuvos Respublikos Seimas, Įstatymas
¶45 Lietuvos Respublikos kriminalinės žvalgybos įstatymo Nr. XI-2234 6 ir 7 straipsnių pakeitimo įstatymas
18.
¶46 Lietuvos Respublikos Seimas, Įstatymas
¶47 Lietuvos Respublikos kriminalinės žvalgybos įstatymo Nr. XI-2234 8 straipsnio pakeitimo įstatymas
19.
¶48 Lietuvos Respublikos Seimas, Įstatymas
¶49 Lietuvos Respublikos kriminalinės žvalgybos įstatymo Nr. XI-2234 8 straipsnio pakeitimo ir Įstatymo papildymo priedu įstatymas
20.
¶50 Lietuvos Respublikos Seimas, Įstatymas
¶51 Lietuvos Respublikos kriminalinės žvalgybos įstatymo Nr. XI-2234 8 straipsnio pakeitimo įstatymas
21.
¶52 Lietuvos Respublikos Seimas, Įstatymas
¶53 Lietuvos Respublikos kriminalinės žvalgybos įstatymo Nr. XI-2234 8 straipsnio pakeitimo įstatymas

### 669084e46359
Tool says: a law that is no longer in force is cited.
Details: „3, 17 straipsnių“ → Lietuvos Respublikos operatyvinės veiklos įstatymas operatyvinės veiklos įstatymo
Reference: „3, 17 straipsnių“ at 26 str. 1 d. 7 p.
Register: the cited law is not in force since 2013-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos operatyvinės veiklos įstatymas; būsena – negalioja; priimtas 2002-06-20; įsigaliojo 2002-06-28; nebegalioja nuo 2013-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.AAC3F61596EE). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos kriminalinės žvalgybos įstatymas

### 85a063064d36
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2013-01-01: Lietuvos Respublikos operatyvinės veiklos įstatymas
Register: the cited law is not in force since 2013-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos operatyvinės veiklos įstatymas; būsena – negalioja; priimtas 2002-06-20; įsigaliojo 2002-06-28; nebegalioja nuo 2013-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.AAC3F61596EE). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos kriminalinės žvalgybos įstatymas

---

## Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymas
Citing article, whole:
3 straipsnis. Atsinaujinančių energijos išteklių naudojimo plėtros skatinimas
1. Atsinaujinančių energijos išteklių naudojimas skatinamas šio įstatymo ir kitų teisės aktų nustatyta tvarka ir sąlygomis.
2. Atsinaujinančių energijos išteklių naudojimas skatinamas taikant nustatytą paramos schemą, kurią sudaro viena ar kelios skatinimo priemonės. Skatinimo priemonėmis yra laikoma:
1) kainos priedas;
2) sandorio kaina;
3) energijos iš atsinaujinančių išteklių persiuntimas pirmumo teise;
4) elektros energijos gamintojų atleidimas nuo atsakomybės už pagamintos elektros energijos sukeltą disbalansą skatinimo laikotarpiu šio straipsnio 4 dalyje nustatytomis sąlygomis;
5) parama žemės ūkio produkcijos – biokuro, biodegalų, biotepalų ir bioalyvų gamybos žaliavos – gamybai ir perdirbimui;
6) privalomo atsinaujinančių energijos išteklių naudojimo energijai gaminti ir (ar) privalomo energijos iš atsinaujinančių išteklių vartojimo, taip pat biodegalų naudojimo reikalavimai;
7) parama investicijoms į atsinaujinančius energijos išteklius naudojančias technologijas;
8) kitos įstatymų nustatytos lengvatos.
3. Šio straipsnio 2 dalies 3 punkte nurodyta skatinimo priemonė asmenims, išskyrus atsinaujinančių išteklių energijos bendrijas, taikoma, kai jie šio įstatymo ir jo įgyvendinamųjų teisės aktų nustatyta tvarka įgyja ir turi teisę į šio straipsnio 2 dalies 1 punkte nurodytą skatinimo priemonę. Šio straipsnio 2 dalies 3 punkte nurodyta skatinimo priemonė atsinaujinančių išteklių energijos bendrijoms taikoma Elektros energetikos įstatymo 31 straipsnio 3 dalyje ir 39 straipsnio 3 dalyje nustatyta tvarka.
>>> 4. Šio straipsnio [[2 dalies 4 punkte]] nurodyta skatinimo priemonė taikoma elektros energijos gamintojams, kurie šio įstatymo ir jo įgyvendinamųjų teisės aktų nustatyta tvarka įgyja ir turi teisę į šio straipsnio 2 dalies 1 punkte nurodytą skatinimo priemonę ir kurių eksploatuojamos elektrinės įrengtoji galia yra mažesnė kaip:
1) 400 kW;
2) 200 kW, kai gamintojo elektrinė įrengta ir pradedama eksploatuoti po 2026 m. sausio 1 d., nepaisant teisės į šio straipsnio 2 dalies 1 punkte numatytą skatinimo priemonę įgijimo momento.
5. Dėl elektros energijos gamintojų atleidimo nuo atsakomybės už pagamintos elektros energijos sukeltą disbalansą po skatinimo laikotarpio sprendžia Lietuvos Respublikos Vyriausybė, atsižvelgdama į Reglamento (ES) 2019/943 5 straipsnio 2 dalies nuostatas, visiems gamintojams bendrai tam naudodama turimą infrastruktūrą ir įrenginius.
6. Gamintojas, kuriam taikomas fiksuotas tarifas, negali didinti turimos elektrinės įrengtosios galios skatinimo laikotarpiu, jeigu ją padidinus nėra galimybės įrengti atskiro elektros energijos apskaitos prietaiso elektros energijos kiekiui, generuojamam dėl elektrinės įrengtosios galios padidinimo, apskaičiuoti arba iš anksto iki elektrinės įrengtosios galios padidinimo su elektros tinklų operatoriumi, prie kurio valdomų tinklų yra prijungta elektrinė, Vyriausybės įgaliotos institucijos nustatyta tvarka nėra suderintas kitas technologiškai pagrįstas ir teisės aktų reikalavimus atitinkantis apskaitos būdas, leidžiantis tinklų operatoriui atskirai nustatyti elektros energijos kiekį, generuojamą dėl elektrinės įrengtosios galios padidinimo.
7. Skatinimo priemones taikančios institucijos ir įstaigos Valstybinės energetikos reguliavimo tarybos prašymu ir prašyme nustatytais terminais teikia Valstybinei energetikos reguliavimo tarybai informaciją apie atsinaujinančius išteklius naudojantiems įrenginiams, skirtiems elektros energijai savo reikmėms ir ūkio poreikiams gaminti, pritaikytas skatinimo priemones ir jų mastą.
8. Institucijos ir įstaigos, taikančios skatinimo priemones energiją iš atsinaujinančių išteklių gaminančioms technologijoms, prioritetą ir didesnį skatinimą teikia pažangioms energijos iš atsinaujinančių išteklių gamybos technologijoms.
9. Subjektas, nurodytas Energetikos įstatymo 13^1 straipsnyje, iš šio straipsnio 8 dalyje nurodytų institucijų ir įstaigų renka ir kiekvienais metais iki liepos 1 dienos viešai paskelbia informaciją, kokią dalį visų per praėjusius kalendorinius metus, pradedant 2026 metais, naujai įrengtų atsinaujinančių išteklių energijos gamybos pajėgumų sudarė pažangios energijos iš atsinaujinančių išteklių gamybos technologijos, siekiant šio įstatymo 1 straipsnio 5 dalies 5 punkte nurodyto uždavinio.
ANTRASIS SKIRSNIS
VEIKLOS ATSINAUJINANČIŲ IŠTEKLIŲ ENERGETIKOS SEKTORIUJE VALDYMAS

Cited place: in the same article, shown above.

OLDER EDITION (2022-07-01) of the cited article:
3 straipsnis. Atsinaujinančių energijos išteklių naudojimo plėtros skatinimas
1. Atsinaujinančių energijos išteklių naudojimas skatinamas šio įstatymo ir kitų teisės aktų nustatyta tvarka ir sąlygomis.
2. Atsinaujinančių energijos išteklių naudojimas skatinamas taikant nustatytą paramos schemą, kurią sudaro viena ar kelios skatinimo priemonės. Skatinimo priemonėmis yra laikoma:
1) kainos priedas;
2) sandorio kaina;
TAR pastaba. 2 dalis papildoma nauju 2 punktu, 2 dalies 2–7 punktai laikomi atitinkamai 3–8 punktais praėjus 2 mėnesiams po Europos Komisijos pritarimo pagal Sutarties dėl Europos Sąjungos veikimo 108 straipsnio 3 dalies nuostatas.
2) energijos iš atsinaujinančių išteklių persiuntimas pirmumo teise;
3) elektros energijos gamintojų atleidimas nuo atsakomybės už pagamintos elektros energijos sukeltą disbalansą skatinimo laikotarpiu šio straipsnio 4 dalyje nustatytomis sąlygomis;
4) parama žemės ūkio produkcijos – biokuro, biodegalų, biotepalų ir bioalyvų gamybos žaliavos – gamybai ir perdirbimui;
5) privalomo atsinaujinančių energijos išteklių naudojimo energijai gaminti ir (ar) privalomo energijos iš atsinaujinančių išteklių vartojimo, taip pat biodegalų naudojimo reikalavimai;
6) parama investicijoms į atsinaujinančius energijos išteklius naudojančias technologijas;
7) kitos įstatymų nustatytos lengvatos.
3. Šio straipsnio 2 dalies 2 punkte nurodyta skatinimo priemonė asmenims, išskyrus atsinaujinančių išteklių energijos bendrijas, taikoma tik tuo atveju, kai jie šio įstat […]
3 dalies redakcija, įsigaliojanti praėjus 2 mėnesiams po Europos Komisijos pritarimo pagal Sutarties dėl Europos Sąjungos veikimo 108 straipsnio 3 dalies nuostatas:
3. Šio straipsnio 2 dalies 3 punkte nurodyta skatinimo priemonė asmenims, išskyrus atsinaujinančių išteklių energijos bendrijas, taikoma tik tuo atveju, kai jie šio įstat […]
4. Šio straipsnio 2 dalies 3 punkte nurodyta skatinimo priemonė taikoma elektros energijos gamintojams, kurie šio įstatymo ir jo įgyvendinamųjų teisės aktų nustatyta tvar […]
4 dalies pirmosios pastraipos redakcija, įsigaliojanti praėjus 2 mėnesiams po Europos Komisijos pritarimo pagal Sutarties dėl Europos Sąjungos veikimo 108 straipsnio 3 da […]
4. Šio straipsnio 2 dalies 4 punkte nurodyta skatinimo priemonė taikoma elektros energijos gamintojams, kurie šio įstatymo ir jo įgyvendinamųjų teisės aktų nustatyta tvar […]
1) 400 kW;
2) 200 kW, kai leidimas gaminti elektros energiją gamintojui išduotas po 2026 m. sausio 1 d., nepaisant teisės į šio straipsnio 2 dalies 1 punkte numatytą skatinimo priem […]
5. Dėl elektros energijos gamintojų atleidimo nuo atsakomybės už pagamintos elektros energijos sukeltą disbalansą po skatinimo laikotarpio sprendžia Lietuvos Respublikos  […]
6. Gamintojas, kuriam taikomas fiksuotas tarifas, negali didinti turimos elektrinės įrengtosios galios skatinimo laikotarpiu, jeigu ją padidinus nėra galimybės įrengti at […]
7. Skatinimo priemones taikančios institucijos ir įstaigos Valstybinės energetikos reguliavimo tarybos prašymu ir prašyme nustatytais terminais teikia Valstybinei energet […]
ANTRASIS SKIRSNIS
VEIKLOS ATSINAUJINANČIŲ IŠTEKLIŲ ENERGETIKOS SEKTORIUJE VALDYMAS

OLDER EDITION (2022-07-01) of the citing provision (3 str. 4 d.):
4. Šio straipsnio 2 dalies 4 punkte nurodyta skatinimo priemonė taikoma elektros energijos gamintojams, kurie šio įstatymo ir jo įgyvendinamųjų teisės aktų nustatyta tvarka įgyja ir turi teisę į šio straipsnio 2 dalies 1 punkte nurodytą skatinimo priemonę ir kurių eksploatuojamos elektrinės įrengtoji galia yra mažesnė kaip:
1) 400 kW;
2) 200 kW, kai leidimas gaminti elektros energiją gamintojui išduotas po 2026 m. sausio 1 d., nepaisant teisės į šio straipsnio 2 dalies 1 punkte numatytą skatinimo priemonę įgijimo momento.

### 3f42d16fc2ec
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „2 dalies 4 punkte“ veda į  atsinaujinančių išteklių energetikos įstatymas 3 str. 2 d. 4 p., bet tekstas, kuris ten buvo 2022-07-01 redakcijoje, dabar yra 3 str. 2 d. 5 p.
Reference: „2 dalies 4 punkte“ at 3 str. 4 d.
Adopted / register number of the citing law: Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymas

---

## Lietuvos Respublikos bankų įstatymas
Citing article, whole:
56^5 straipsnis. Pranešimas apie reikšmingos įstatinio kapitalo ir (arba) balsavimo teisių dalies perleidimą
>>> ¶1 Bankas, finansų kontroliuojančioji bendrovė ar mišrios veiklos finansų kontroliuojančioji įmonė, kurioms taikomas Įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymo [[12^1 straipsnio 1 dalyje]] nustatytas reikalavimas dėl įrašymo į Finansų kontroliuojančiųjų bendrovių ir mišrios veiklos finansų kontroliuojančiųjų įmonių viešąjį sąrašą, ketinantys tiesiogiai arba netiesiogiai perleisti reikšmingą įstatinio kapitalo ir (arba) balsavimo teisių dalį, kaip ji apibrėžiama pagal šio Įstatymo 56^2 straipsnio 2 dalį, privalo apie tai raštu iš anksto pranešti priežiūros institucijai ir nurodyti ketinamos perleisti reikšmingos įstatinio kapitalo ir (arba) balsavimo teisių dalies dydį.
¶2 Papildyta skirsniu:
¶3 SEPTINTASIS^2 SKIRSNIS
¶4 REIKŠMINGAS TURTO IR (ARBA) ĮSIPAREIGOJIMŲ PERLEIDIMAS

### a815413fd960
Tool says: the reference is older than the law that has this title today.
Details: „12^1 straipsnio 1 dalyje“ → Lietuvos Respublikos įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymas įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymo
Reference: „12^1 straipsnio 1 dalyje“ at 56^5 str. 1 d.
Register: the law that has this title today is in force since 2004-08-11.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymas; būsena – galioja; priimtas 2004-07-15; įsigaliojo 2004-08-11; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2C94E75C224B). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos bankų įstatymas

---

## Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusi
Citing article, whole:
3 straipsnis. Administracinių teisės pažeidimų perkvalifikavimas ir atleidimas nuo atsakomybės
1. Jeigu asmuo iki 2017 m. sausio 1 d. padarė administracinį teisės pažeidimą, kuris atitinka Administracinių nusižengimų kodekse numatyto administracinio nusižengimo požymius, ši veika perkvalifikuojama pagal atitinkamą Administracinių nusižengimų kodekso straipsnį, kai jame nustatyta švelnesnė administracinė atsakomybė.
2. Perkvalifikuojant veiką pagal šio straipsnio 1 dalį, švelnesnė administracinė atsakomybė yra šiais atvejais:
1) Administracinių nusižengimų kodekso straipsnyje už administracinį nusižengimą nustatyta švelnesnė administracinė nuobauda negu Lietuvos Respublikos administracinių teisės pažeidimų kodekse, patvirtintame 1984 m. įstatymu Nr. X-4449 (toliau – Administracinių teisės pažeidimų kodeksas), arba švelnesnė administracinio poveikio priemonė negu Administracinių teisės pažeidimų kodekse nustatyta papildoma nuobauda, arba Administracinių nusižengimų kodekse nenustatyta administracinio poveikio priemonių, nors Administracinių teisės pažeidimų kodekse buvo nustatytos papildomos administracinės nuobaudos. Taikant šį punktą, laikoma, kad įspėjimas yra švelnesnė administracinė nuobauda negu bauda, o suteiktos specialiosios teisės atėmimas – švelnesnė administracinio poveikio priemonė (papildoma administracinė nuobauda) negu turto konfiskavimas;
2) kai pagal Administracinių teisės pažeidimų kodeksą už padarytą administracinį teisės pažeidimą buvo nustatytos administracinės nuobaudos – administracinis areštas ar nušalinimas nuo darbo (pareigų);
3) už padarytą veiką Administracinių nusižengimų kodekse nustatytų minimalios ir maksimalios baudų vidurkis yra daugiau negu dešimt eurų mažesnis, specialiosios teisės atėmimo trukmės vidurkis yra mažesnis negu Administracinių teisės pažeidimų kodekse;
>>> 4) pagal Administracinių nusižengimų kodekso straipsnį už administracinį nusižengimą gali būti paskirtas turto konfiskavimas ar specialiosios teisės atėmimas, o Administracinių teisės pažeidimų kodekse už šią veiką buvo nustatytas privalomas turto konfiskavimas ar specialiosios teisės atėmimas.
3. Administracinių teisės pažeidimų bylų teisena, kuri pradėta dėl iki 2017 m. sausio 1 d. padarytų veikų, pagal Administracinių nusižengimų kodeksą neturinčių administracinio nusižengimo požymių, nutraukiama vadovaujantis Administracinių nusižengimų kodekso 591 straipsnio 6 punktu.
4. Administracinių teisės pažeidimų, kuriuos iki 2017 m. sausio 1 d. padarė asmenys, kuriems iki administracinio teisės pažeidimo padarymo buvo sukakę keturiolika, bet nesukakę šešiolika metų, ir už kuriuos pagal Administracinių teisės pažeidimų kodekso 13 straipsnio 2 dalį atsako tėvai arba globėjai (rūpintojai), bylų teisena tokių asmenų tėvams ar globėjams (rūpintojams) nutraukiama vadovaujantis Administracinių nusižengimų kodekso 591 straipsnio 1 punktu ir taikomos Administracinių nusižengimų kodekso 6 straipsnio 2 dalies nuostatos.
5. Kai iki 2017 m. sausio 1 d. padaryta veika atitinka Administracinių nusižengimų kodekso 12 straipsnyje nurodytų administracinių nusižengimų požymius, teismas, institucija ar pareigūnas, kurių žinioje yra šio administracinio teisės pažeidimo byla, sprendžia klausimą dėl Administracinių nusižengimų kodekso 12 straipsnio taikymo. Pritaikius Administracinių nusižengimų kodekso 12 straipsnį, padaryta veika perkvalifikuojama pagal atitinkamą Administracinių nusižengimų kodekso straipsnį ir administracinio nusižengimo teisena nutraukiama pagal Administracinių nusižengimų kodekso 591 straipsnio 4 punktą.
6. Iki 2017 m. sausio 1 d. padarytas veikas, kurios turi Administracinių nusižengimų kodekso 13–21 straipsniuose nurodytų požymių, teismas, institucija ar pareigūnas, kurių žinioje yra to administracinio teisės pažeidimo byla, perkvalifikuoja pagal atitinkamą Administracinių nusižengimų kodekso straipsnį ir nutraukia teiseną pagal Administracinių nusižengimų kodekso 591 straipsnio 4 punktą arba pritaiko Administracinių nusižengimų kodekso 35 straipsnio 1 dalies 5 punktą.
7. Kai iki 2017 m. sausio 1 d. padarytas administracinis teisės pažeidimas, išskyrus Administracinių teisės pažeidimų kodekso 181 ir 181^1 straipsniuose numatytus pažeidimus, atitinka Administracinių nusižengimų kodekse numatyto administracinio nusižengimo, už kurį gali būti skiriamas įpareigojimas dalyvauti alkoholizmo ir narkomanijos prevencijos, ankstyvosios intervencijos, sveikatos priežiūros, resocializacijos, bendravimo su vaikais tobulinimo, smurtinio elgesio keitimo ar kitose programose (kursuose), požymius, teismas, institucija ar pareigūnas, kurių žinioje yra šio administracinio teisės pažeidimo byla, perkvalifikuoja veiką pagal atitinkamą Administracinių nusižengimų kodekso straipsnį. Šiuo atveju teismas, institucija ar pareigūnas, nagrinėsiantys bylą, turi teisę taikyti Administracinių nusižengimų kodekso 30 straipsnį, 35 straipsnio 1 dalies 10 punktą.
>>> 8. Iki 2017 m. sausio 1 d. padarytos Administracinių nusižengimų kodekse numatytų administracinių nusižengimų požymius atitinkančios veikos, už kurių padarymą Administracinių nusižengimų kodekse nustatyta tokia pati arba griežtesnė administracinė atsakomybė negu Administracinių teisės pažeidimų kodekse, pagal atitinkamą Administracinių nusižengimų kodekso straipsnį neperkvalifikuojamos ir skiriamos Administracinių teisės pažeidimų kodekse nustatytos nuobaudos.

### 3c755addafa4
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2017-01-01: Lietuvos Respublikos administracinių teisės pažeidimų kodeksas
Register: the cited law is not in force since 2017-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos administracinių teisės pažeidimų kodeksas; būsena – negalioja; priimtas 1984-12-13; įsigaliojo 1985-04-01; nebegalioja nuo 2017-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.FC2B71C84492). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusižengimų kodeksas

### 008ffc02ceab
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2017-01-01: Lietuvos Respublikos administracinių teisės pažeidimų kodeksas
Register: the cited law is not in force since 2017-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos administracinių teisės pažeidimų kodeksas; būsena – negalioja; priimtas 1984-12-13; įsigaliojo 1985-04-01; nebegalioja nuo 2017-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.FC2B71C84492). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusižengimų kodeksas

### bc49e603a0cb
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2017-01-01: Lietuvos Respublikos administracinių teisės pažeidimų kodeksas
Register: the cited law is not in force since 2017-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos administracinių teisės pažeidimų kodeksas; būsena – negalioja; priimtas 1984-12-13; įsigaliojo 1985-04-01; nebegalioja nuo 2017-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.FC2B71C84492). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusižengimų kodeksas

---

## Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį
Citing article, whole:
8 straipsnis. Nusikaltimai, už kuriuos nuteistiems asmenims amnestija netaikoma
>>> ¶1 Amnestija netaikoma asmenims, nuteistiems už: genocidą pagal Įstatymą „Dėl atsakomybės už Lietuvos gyventojų genocidą“ (nuteistiems iki Baudžiamojo kodekso 71 straipsnio įsigaliojimo), itin pavojingus valstybinius nusikaltimus (Baudžiamojo kodekso 62–71 straipsniai); banditizmą (Baudžiamojo kodekso 75 straipsnis); masines riaušes (Baudžiamojo kodekso 78 straipsnis); neteisėto užsieniečių gabenimo per Lietuvos Respublikos valstybės sieną arba neteisėtai valstybės sieną perėjusių užsieniečių slėpimo ar gabenimo Lietuvos Respublikoje organizavimą (Baudžiamojo kodekso 82^1 straipsnio 3 dalis); susisiekimo kelių ir transporto priemonių sugadinimą (Baudžiamojo kodekso 85 straipsnio 2 ir 3 dalys); tyčinį nužudymą (Baudžiamojo kodekso 104 straipsnis); tyčinį nužudymą sunkinančiomis aplinkybėmis (Baudžiamojo kodekso 105 straipsnis); išžaginimą (Baudžiamojo kodekso 118 straipsnio 2 ir 4 dalys); įkaitų paėmimą (Baudžiamojo kodekso 131^1 straipsnio 2 dalis); prekybą žmonėmis (Baudžiamojo kodekso 131^3 straipsnis); kėsinimąsi į policininko ar policijos rėmėjo gyvybę (Baudžiamojo kodekso 203^1 straipsnis); nusikalstamą susivienijimą (Baudžiamojo kodekso 227^1 straipsnio 2 dalis); teroro aktą (Baudžiamojo kodekso 227^3 straipsnis); neteisėtą stipriai veikiančių ar nuodingųjų medžiagų gaminimą arba realizavimą (Baudžiamojo kodekso 232 straipsnio 2 dalis); neteisėtą psichotropinių ar narkotinių medžiagų gaminimą, įsigijimą, laikymą, gabenimą, siuntimą, pardavimą ar kitokį platinimą (Baudžiamojo kodekso 232^1 straipsnio 4 ir 5 dalys); psichotropinių ar narkotinių medžiagų grobimą (Baudžiamojo kodekso [[232^2 straipsnio 2 ir 3 dalys]]); lenkimą vartoti psichotropines ar narkotines medžiagas (Baudžiamojo kodekso 232^5 straipsnio 2 ir 3 dalys); radioaktyviųjų medžiagų grobimą (Baudžiamojo kodekso 234^2 straipsnis); nusikalstamų grupių ginklavimą (Baudžiamojo kodekso 234^4 straipsnis); orlaivio nuvarymą (Baudžiamojo kodekso 249^2 straipsnis); plėšimą (Baudžiamojo kodekso 272 straipsnio 2 ir 3 dalys); turto prievartavimą (Baudžiamojo kodekso 273 straipsnio 3 dalis); kyšio priėmimą (Baudžiamojo kodekso 282 straipsnio 3 dalis); kontrabandą (Baudžiamojo kodekso 312 straipsnio 3 dalis); karo nusikaltimus (Baudžiamojo kodekso 333–339 straipsniai).

### 29dd573a34fb
Tool says: the reference is older than the law that has this title today.
Details: „232^2 straipsnio 2 ir 3 dalys“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas 232^2
Reference: „232^2 straipsnio 2 ir 3 dalys“ at 8 str. 1 d.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį

---

## Lietuvos Respublikos gyventojų indėlių bankrutuojančiuose bankuose dalinio kompensavimo laikinasis įstatymas
Citing article, whole:
2 straipsnis. Pagrindinės sąvokos
>>> ¶1 Šiame įstatyme vartojamos sąvokos:
¶2 gyventojas - Lietuvos Respublikos pilietis, asmuo, nuolat arba laikinai gyvenantis Lietuvos Respublikoje, kitos valstybės pilietis ar asmuo be pilietybės;
¶3 gyventojo indėlis - banko sąskaitų kredito likutis, susidedantis iš tame pačiame banke esančių sąskaitų ir (arba) lėšų, kurios vykdant bankines operacijas įskaitytos į to banko sąskaitas ir kurias bankas privalo grąžinti pagal galiojančius teisės aktus ir (arba) sutarties sąlygas, ir (arba) bet kokia kita banko skola gyventojui, kurią patvirtina banko išduotas sertifikatas;
¶4 indėlio dalinė kompensacija - suma, išmokama gyventojui iš dalies kompensuojant jo nuostolius, patirtus dėl banko, kuriame jis laikė savo indėlį, bankroto;
¶5 bankrutuojantis bankas - Lietuvos Respublikos komercinis bankas, veikiantis pagal Komercinių bankų įstatymą ir kuriam įstatymo nustatyta tvarka priimta nutartis iškelti bankroto bylą.

### 2ba3886ad0f3
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2004-05-01: Lietuvos Respublikos komercinių bankų įstatymas
Register: the cited law is not in force since 2004-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos komercinių bankų įstatymas; būsena – negalioja; priimtas 1994-12-21; įsigaliojo 1995-01-05; nebegalioja nuo 2004-05-01 (https://e-tar.lt/portal/lt/legalAct/TAR.A52415BA2085). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos gyventojų indėlių bankrutuojančiuose bankuose dalinio kompensavimo laikinasis įstatymas

---

## Lietuvos Respublikos advokatūros įstatymo įsigaliojimo ir įgyvendinimo įstatymas
Citing article, whole:
8 straipsnis. Asmenų, kuriems buvo išduotos licencijos verstis teisininko praktika, pripažinimas advokatais ir kitų teisininkų, kurie iki Advokatūros įstatymo įsigaliojimo teikė teisines paslaugas, teisinio darbo stažo pripažinimas
>>> 1. Asmenys, kuriems Lietuvos Respublikos teisingumo ministerija teisės aktų nustatyta tvarka buvo išdavusi licencijas verstis teisininko praktika, jų prašymu Lietuvos advokatų tarybos arba Lietuvos advokatūros advokatų tarybos sprendimu pripažįstami advokatais netaikant Advokatūros įstatymo [[7 straipsnio 3 punkto]], jeigu tokie asmenys pateikia įrodymus, kad ne mažiau kaip trejus metus per paskutinius penkerius metus iki Advokatūros įstatymo įsigaliojimo dienos vertėsi teisininko praktika ar dirbo teisinį darbą. Asmenys dėl pripažinimo advokatais turi teisę kreiptis į Lietuvos advokatų tarybą arba Lietuvos advokatūros advokatų tarybą iki 2004 m. gruodžio 31 d.
>>> 2. Advokatūros įstatymo [[7 straipsnio 3 punkte]] nurodytas teisinio darbo stažas pripažįstamas juridinių asmenų, teikusių teisines paslaugas, dalyviams bei darbuotojams, jeigu jie pateikia įrodymus, kad vertėsi teisininko praktika ar dirbo teisinį darbą.

### 511ab164215a
Tool says: the reference is older than the law that has this title today.
Details: „7 straipsnio 3 punkto“ → Lietuvos Respublikos advokatūros įstatymas advokatūros įstatymo
Reference: „7 straipsnio 3 punkto“ at 8 str. 1 d.
Register: the law that has this title today is in force since 2004-04-06.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos advokatūros įstatymas; būsena – galioja; priimtas 2004-03-18; įsigaliojo 2004-04-06; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.9F4371AB03A3). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos advokatūros įstatymo įsigaliojimo ir įgyvendinimo įstatymas

### 3e63fbe940d3
Tool says: the reference is older than the law that has this title today.
Details: „7 straipsnio 3 punkte“ → Lietuvos Respublikos advokatūros įstatymas advokatūros įstatymo
Reference: „7 straipsnio 3 punkte“ at 8 str. 2 d.
Register: the law that has this title today is in force since 2004-04-06.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos advokatūros įstatymas; būsena – galioja; priimtas 2004-03-18; įsigaliojo 2004-04-06; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.9F4371AB03A3). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos advokatūros įstatymo įsigaliojimo ir įgyvendinimo įstatymas

---

## Lietuvos Respublikos kontroliuojančiųjų investicinių bendrovių įstatymas
Citing article, whole:
19 straipsnis. Baigiamosios nuostatos
>>> 1. Investicinės akcinės bendrovės, įsteigtos valstybinio turto privatizavimo laikotarpiu įgyvendinant Valstybinio turto pirminio privatizavimo įstatymą, nepakeitusios savo įstatų ir nepersiregistravusios į investicines bendroves, turi būti likviduotos. Teismas Lietuvos banko siūlymu investicinės akcinės bendrovės likvidatoriumi paskiria centralizuotai valdomo valstybės turto valdytoją ir nustato likvidatoriaus atlyginimą. Asmenims, kurie buvo investicinės akcinės bendrovės likvidatoriai 2003 m. liepos 25 d., draudžiama atlikti sandorius dėl bendrovės turto tol, kol jos turtą perims centralizuotai valdomo valstybės turto valdytojas. Likvidavimas vyksta Vyriausybės nustatyta tvarka.
2. Jei iki 2004 m. gegužės 1 d. kontroliuojančiosios investicinės bendrovės likvidavimas nėra pradėtas arba jos veiklos leidimas nėra panaikintas šio Įstatymo 6 straipsnyje nustatyta tvarka, teismas Lietuvos banko siūlymu priima sprendimą šią investicinę bendrovę likviduoti, o likvidatoriumi paskiria centralizuotai valdomo valstybės turto valdytoją ir nustato likvidatoriaus atlyginimą.
3. Jei per dvejus metus nuo visuotinio akcininkų susirinkimo sprendimo likviduoti kontroliuojančiąją investicinę bendrovę priėmimo dienos jos likvidavimas nėra baigtas (ji neišregistruota iš Juridinių asmenų registro), teismas Lietuvos banko siūlymu pakeičia likvidatorių – juo paskiria centralizuotai valdomo valstybės turto valdytoją ir nustato likvidatoriaus atlyginimą. Toms kontroliuojančiosioms investicinėms bendrovėms, kuriose sprendimai dėl likvidavimo buvo priimti iki 2003 m. liepos 25 d., ši dalis taikoma nuo 2012 m. sausio 1 d.
4. Investicinėms akcinėms bendrovėms iki jų išregistravimo iš Juridinių asmenų registro galioja investicinių akcinių bendrovių įstatų nuostatos, jeigu jos neprieštarauja šiam Įstatymui ir Akcinių bendrovių įstatymui.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS ROLANDAS PAKSAS
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos kontroliuojančiųjų investicinių bendrovių įstatymo 4, 6, 9, 10, 11 ir 18 straipsnių pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos kontroliuojančiųjų investicinių bendrovių įstatymo 2, 3, 4, 7, 9, 15, 17, 18 ir 19 straipsnių pakeitimo įstatymas
3.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos kontroliuojančiųjų investicinių bendrovių įstatymo Nr. IX-1710 19 straipsnio pakeitimo
4.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos kontroliuojančiųjų investicinių bendrovių įstatymo Nr. IX-1710 13 straipsnio pakeitimo įstatymas

### a7b893a68be4
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 1997-12-01: Lietuvos Respublikos valstybinio turto pirminio privatizavimo įstatymas
Register: the cited law is not in force since 1997-12-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos valstybinio turto pirminio privatizavimo įstatymas; būsena – negalioja; priimtas 1991-02-28; įsigaliojo 1991-03-20; nebegalioja nuo 1997-12-01 (https://e-tar.lt/portal/lt/legalAct/TAR.A5A607AA8E29). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos kontroliuojančiųjų investicinių bendrovių įstatymas

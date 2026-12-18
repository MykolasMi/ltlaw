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

## Lietuvos Respublikos bankų įstatymas
Citing article, whole:
70 straipsnis. Europos Sąjungos valstybėse narėse licencijuotų užsienio bankų, teikiančių paslaugas Lietuvos Respublikoje neįsteigus filialo, ir Europos Sąjungos valstybėse narėse licencijuotų užsienio bankų Lietuvos Respublikoje įsteigtų filialų priežiūra
1. Europos Sąjungos valstybėse narėse licencijuotų užsienio bankų, teikiančių paslaugas Lietuvos Respublikoje neįsteigus filialo, ir Europos Sąjungos valstybėse narėse licencijuotų užsienio bankų Lietuvos Respublikoje įsteigtų filialų priežiūrą atlieka Europos Sąjungos valstybės narės, kurios jurisdikcijai priklauso užsienio bankas, priežiūros institucija. Tačiau tai neriboja Lietuvos priežiūros institucijos teisės reikalauti, kad Europos Sąjungos valstybėse narėse licencijuoti užsienio bankai, turintys filialų Lietuvos Respublikoje, periodiškai teiktų informaciją apie savo veiklą Lietuvos Respublikoje, reikalingą šio Įstatymo 70^1 straipsnio 1 dalyje nustatytų sąlygų vertinimui arba priežiūrai, atsižvelgiant į šio Įstatymo nuostatas, atlikti, taip pat atlikti Europos Sąjungos valstybėse narėse licencijuotų užsienio bankų, teikiančių paslaugas Lietuvos Respublikoje neįsteigus filialo, Europos Sąjungos valstybėse narėse licencijuotų užsienio bankų Lietuvos Respublikoje įsteigtų filialų priežiūrą atsižvelgiant į šio straipsnio nuostatas.
2. Priežiūros institucija inspektuoja (tikrina) Europos Sąjungos valstybėse narėse licencijuotų užsienio bankų filialus, įsteigtus Lietuvos Respublikoje, ir prašo, kad jie priežiūros tikslais pateiktų informaciją apie savo veiklą ir teisės aktais nustatytų reikalavimų laikymąsi, kai, priežiūros institucijos nuomone, tai svarbu Lietuvos finansų sistemos stabilumui ir patikimumui. Prieš atlikdama Europos Sąjungos valstybėse narėse licencijuotų užsienio bankų filialų, įsteigtų Lietuvos Respublikoje, patikrinimus, priežiūros institucija konsultuojasi su Europos Sąjungos valstybių narių, kurių jurisdikcijai priklauso bankų filialus įsteigę užsienio bankai, priežiūros institucijomis, o atlikusi patikrinimus perduoda joms gautą informaciją ir išvadas, kurios yra svarbios užsienio banko rizikos vertinimui ar Lietuvos finansų sistemos stabilumui ir patikimumui.
3. Jei priežiūros institucija, vadovaudamasi gauta informacija nustato, kad Europos Sąjungos valstybėse narėse licencijuoti užsienio bankai, teikiantys paslaugas Lietuvos Respublikoje neįsteigus filialo, Europos Sąjungos valstybėse narėse licencijuotų užsienio bankų Lietuvos Respublikoje įsteigti filialai nesilaiko arba yra pagrindas manyti, kad nesilaikys šio Įstatymo, priežiūros institucijos teisės aktų ar kitų teisės aktų, reglamentuojančių finansinių paslaugų teikimą, priežiūros institucija informuoja apie tai užsienio valstybės, kurios jurisdikcijai priklauso šis bankas ar šio banko Lietuvos Respublikoje įsteigtas filialas, priežiūros instituciją, prašydama imtis visų galimų veiksmų daromiems ar galimiems pažeidimams pašalinti.
4. Jei Europos Sąjungos valstybės narės, kurios jurisdikcijai priklauso užsienio bankas arba užsienio banko Lietuvos Respublikoje įsteigtas filialas, priežiūros institucija nesiima veiksmų arba, Lietuvos priežiūros institucijos nuomone, veiksmai yra nepakankami, kad būtų pašalinti šio straipsnio 3 dalyje nurodyti pažeidimai, Lietuvos priežiūros institucija gali perduoti šį klausimą nagrinėti Europos bankininkystės institucijai.
5. Jei, nepaisydamas užsienio valstybės priežiūros institucijos veiksmų, užsienio bankas ar užsienio banko Lietuvos Respublikoje įsteigtas filialas toliau nevykdo šio straipsnio 3 dalyje nurodytų Lietuvos Respublikos teisės aktų reikalavimų, priežiūros institucija, iš anksto apie tai informavusi užsienio valstybės priežiūros instituciją ir Europos bankininkystės instituciją, turi teisę taikyti šio Įstatymo nustatytas poveikio priemones.
>>> 6. Neatidėliotinais atvejais, kai kyla rimta grėsmė kolektyviniams indėlininkų ir kitų kreditorių interesams, priežiūros institucija turi teisę taikyti poveikio priemones ir neatsižvelgdama į šio straipsnio 3–5 dalių nuostatas. Šios poveikio priemonės turi būti proporcingos jų tikslui užtikrinti finansų sistemos stabilumą ir patikimumą. Apie šių poveikio priemonių taikymą priežiūros institucija nedelsdama praneša Europos Komisijai, Europos bankininkystės institucijai ir atitinkamai užsienio valstybės priežiūros institucijai. Priežiūros institucija nebetaiko poveikio priemonių, jei atitinkamų Europos Sąjungos valstybių narių institucijos pradeda taikyti priemones, nustatytas šio Įstatymo [[88 straipsnio 1 dalyje]].

Cited law (Lietuvos Respublikos bankų įstatymas): there is no heading „88 straipsnis“ in the law today.
Straipsnio „88 straipsnis“ antraštės puslapyje NĖRA. Gretimi rasti straipsniai: 87 (iš viso antraščių: 110).

### 97b401afebb2
Tool says: the cited place of the same law has been repealed.
Details: „88 straipsnio 1 dalyje“ → Lietuvos Respublikos bankų įstatymas 88
Reference: „88 straipsnio 1 dalyje“ at 70 str. 6 d.
COMPLETE list of the article numbers printed on the official page of the cited law (110), read to the end; 88 is not among them: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 36^1, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 56^1, 56^2, 56^3, 56^4, 56^5, 56^6, 56^7, 56^9, 56^10, 57, 58, 59, 60, 61, 62, 63, 64, 65, 65^1, 66, 67, 68, 68^1, 69, 70, 70^1, 70^2, 70^3, 71, 72, 73, 74, 75, 75^1, 75^2, 76, 76^1, 77, 77^1, 78, 79, 80, 81, 82, 83, 84, 85, 85^1, 86, 87, 95, 96, 97
The official page marks 88 as repealed from 2015-12-03.
Adopted / register number of the citing law: Lietuvos Respublikos bankų įstatymas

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
COMPLETE list of the article numbers printed on the official page of the cited law (27), read to the end; 148 is not among them: 242, 243, 244, 246, 247, 248, 249, 250, 251, 252, 253, 254, 255, 256, 257, 258, 259, 260, 261, 262, 263, 264, 265, 266, 267, 268, 269
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

---

## LIETUVOS RESPUBLIKOS Į S T A T Y M A S DĖL UŽSIENIEČIŲ TEISINĖS PADĖTIES
Citing article, long: the part in question whole, the rest shortened:
146 straipsnis. Įstatymo įgyvendinimas
1. Šio Įstatymo įgyvendinimo tvarką nustato Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ įgyvendinimo įstatymas.
2. Įsigaliojus šiam Įstatymui, netenka galios:
1) Lietuvos Respublikos įstatymas „Dėl pabėgėlių Lietuvos Respublikoje statuso“ (Žin., 1995, Nr. 63-1578);
2) Lietuvos Respublikos įstatymo „Dėl pabėgėlių Lietuvos Respublikoje statuso“ 15 straipsnio papildymo įstatymas (Žin., 1996, Nr. 29-707);
3) Lietuvos Respublikos įstatymo „Dėl pabėgėlių Lietuvos Respublikoje statuso“ 18 straipsnio pripažinimo netekusiu galios ir 19 straipsnio pakeitimo įstatymas (Žin., 1997 […]
4) Lietuvos Respublikos įstatymo „Dėl pabėgėlių Lietuvos Respublikoje statuso“ 5 straipsnio papildymo įstatymas (Žin., 1998, Nr. 65-1879);
5) Lietuvos Respublikos įstatymas „Dėl užsieniečių teisinės padėties“ (Žin., 1998, Nr. 115-3236);
6) Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ 5, 7, 10, 14 straipsnių pakeitimo ir papildymo įstatymas (Žin., 1999, Nr. 89-2618);
7) Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ 19 ir 26 straipsnių papildymo ir pakeitimo įstatymas (Žin., 2000, Nr. 5-125);
8) Lietuvos Respublikos įstatymo „Dėl pabėgėlių Lietuvos Respublikoje statuso“ pakeitimo įstatymas (Žin., 2000, Nr. 56-1651);
9) Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ 7 straipsnio pakeitimo įstatymas (Žin., 2000, Nr. 92-2865);
10) Lietuvos Respublikos įstatymo „Dėl pabėgėlių Lietuvos Respublikoje statuso“ pakeitimo įstatymas (Žin., 2000, Nr. 56-1651);
11) Lietuvos Respublikos įstatymo „Dėl pabėgėlių Lietuvos Respublikoje statuso“ 8, 9 ir 11 straipsnių pakeitimo įstatymas (Žin., 2000, Nr. 92-2859);
12) Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ pakeitimo ir papildymo įstatymas (Žin., 2001, Nr. 55-1944);
13) Lietuvos Respublikos įstatymo „Dėl pabėgėlio statuso“ 2, 4, 5, 6, 8, 9, 10, 11, 13, 14, 17, 18, 22, 26 straipsnių pakeitimo bei papildymo ir Įstatymo papildymo 12^(1) […]
14) Lietuvos Respublikos įstatymo „Dėl pabėgėlio statuso“ 4 ir 7 straipsnių pakeitimo įstatymas (Žin., 2003, Nr. 38-1688).
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
LAIKINAI EINANTIS
RESPUBLIKOS PREZIDENTO PAREIGAS ARTŪRAS PAULAUSKAS
Lietuvos Respublikos
įstatymo „Dėl užsieniečių
teisinės padėties“
priedas
ĮGYVENDINAMI EUROPOS SĄJUNGOS TEISĖS AKTAI
1. 1985 m. birželio 14 d. Šengeno susitarimas tarp Beniliukso ekonominės sąjungos valstybių, Vokietijos Federacinės Respublikos ir Prancūzijos Respublikos Vyriausybių dėl […]
2. 1990 m. birželio 19 d. Konvencija dėl 1985 m. birželio 14 d. Šengeno susitarimo, sudaryto tarp Beniliukso ekonominės sąjungos valstybių, Vokietijos Federacinės Respubl […]
3. 2001 m. gegužės 28 d. Tarybos direktyva 2001/40/EB dėl abipusio sprendimų dėl trečiųjų šalių piliečių išsiuntimo pripažinimo.
4. 2001 m. liepos 20 d. Tarybos direktyva 2001/55/EB dėl minimalių normų suteikiant perkeltiesiems asmenims laikiną apsaugą esant masiniam jų srautui ir dėl priemonių, sk […]
5. 2002 m. birželio 13 d. Tarybos reglamentas (EB) Nr. 1030/2002, nustatantis vienodą leidimų apsigyventi trečiųjų šalių piliečiams formą, su paskutiniais pakeitimais, pa […]
6. 2003 m. rugsėjo 22 d. Tarybos direktyva 2003/86/EB dėl teisės į šeimos susijungimą.
7. 2003 m. lapkričio 25 d. Tarybos direktyva 2003/109/EB dėl trečiųjų valstybių piliečių, kurie yra ilgalaikiai gyventojai, statuso su paskutiniais pakeitimais, padarytai […]
8. 2003 m. lapkričio 25 d. Tarybos direktyva 2003/110/EB dėl pagalbos tranzito, susijusio su išsiuntimu oro transportu, atvejais.
9. 2004 m. vasario 23 d. Tarybos sprendimas 2004/191/EB, nustatantis finansinių skirtumų, atsirandančių dėl Direktyvos 2001/40/EB dėl abipusio sprendimų dėl trečiųjų šali […]
10. 2004 m. balandžio 29 d. Europos Parlamento ir Tarybos direktyva 2004/38/EB dėl Sąjungos piliečių ir jų šeimos narių teisės laisvai judėti ir gyventi valstybių narių t […]
11. 2004 m. balandžio 29 d. Tarybos direktyva 2004/81/EB dėl leidimo gyventi šalyje išdavimo trečiųjų šalių piliečiams, kurie yra prekybos žmonėmis aukos arba kurie dalyv […]
12. 2004 m. gruodžio 13 d. Tarybos reglamentas (EB) Nr. 2252/2004 dėl valstybių narių išduodamų pasų ir kelionės dokumentų apsauginių savybių ir biometrikos standartų su  […]
13. 2006 m. gruodžio 20 d. Europos Parlamento ir Tarybos reglamentas (EB) Nr. 1987/2006 dėl antrosios kartos Šengeno informacinės sistemos (SIS II) sukūrimo, veikimo ir n […]
14. 2008 m. liepos 9 d. Europos Parlamento ir Tarybos reglamentas (EB) Nr. 767/2008 dėl Vizų informacinės sistemos (VIS) ir apsikeitimo duomenimis apie trumpalaikes vizas […]
15. 2008 m. gruodžio 16 d. Europos Parlamento ir Tarybos direktyva 2008/115/EB dėl bendrų nelegaliai esančių trečiųjų šalių piliečių grąžinimo standartų ir tvarkos valsty […]
16. Neteko galios nuo 2022-08-01
Punkto naikinimas:
17. 2009 m. birželio 18 d. Europos Parlamento ir Tarybos direktyva 2009/52/EB, kuria numatomi sankcijų ir priemonių nelegaliai esančių trečiųjų šalių piliečių darbdaviams […]
18. 2009 m. liepos 13 d. Europos Parlamento ir Tarybos reglamentas (EB) Nr. 810/2009, nustatantis Bendrijos vizų kodeksą (Vizų kodeksas), su paskutiniais pakeitimais, pad […]
19. 2011 m. gruodžio 13 d. Europos Parlamento ir Tarybos direktyva 2011/95/ES dėl trečiųjų šalių piliečių ar asmenų be pilietybės priskyrimo prie tarptautinės apsaugos ga […]
20. Neteko galios nuo 2026-05-22
Punkto naikinimas:
21. 2013 m. birželio 26 d. Europos Parlamento ir Tarybos reglamentas (ES) Nr. 603/2013 dėl Eurodac sistemos pirštų atspaudams lyginti sukūrimo siekiant veiksmingai taikyt […]
22. 2013 m. birželio 26 d. Europos Parlamento ir Tarybos reglamentas (ES) Nr. 604/2013, kuriuo išdėstomi valstybės narės, atsakingos už trečiosios šalies piliečio arba as […]
23. 2013 m. birželio 26 d. Europos Parlamento ir Tarybos direktyva 2013/32/ES dėl tarptautinės apsaugos suteikimo ir panaikinimo bendros tvarkos (nauja redakcija).
24. 2013 m. birželio 26 d. Europos Parlamento ir Tarybos direktyva 2013/33/ES, kuria nustatomos normos dėl tarptautinės apsaugos prašytojų priėmimo (nauja redakcija).
25. 2014 m. vasario 26 d. Europos Parlamento ir Tarybos direktyva 2014/36/ES dėl trečiųjų šalių piliečių atvykimo ir buvimo tikslu dirbti sezoniniais darbuotojais sąlygų.
26. 2014 m. balandžio 16 d. Europos Parlamento ir Tarybos direktyva 2014/54/ES dėl priemonių, kad darbuotojai galėtų lengviau naudotis laisvo darbuotojų judėjimo teisėmis […]
27. 2014 m. balandžio 16 d. Europos Parlamento ir Tarybos reglamentas (ES) Nr. 516/2014, kuriuo įsteigiamas Prieglobsčio, migracijos ir integracijos fondas ir iš dalies k […]
28. 2014 m. gegužės 15 d. Europos Parlamento ir Tarybos direktyva 2014/66/ES dėl bendrovės viduje perkeliamų trečiųjų šalių piliečių atvykimo ir apsigyvenimo sąlygų.
29. 2016 m. kovo 9 d. Europos Parlamento ir Tarybos reglamento (ES) 2016/399 dėl taisyklių, reglamentuojančių asmenų judėjimą per sienas, Sąjungos kodekso (Šengeno sienų  […]
30. 2016 m. gegužės 11 d. Europos Parlamento ir Tarybos direktyva (ES) 2016/801 dėl trečiųjų šalių piliečių atvykimo ir gyvenimo mokslinių tyrimų, studijų, stažavimosi, s […]
31. 2018 m. rugsėjo 12 d. Europos Parlamento ir Tarybos reglamentas (ES) 2018/1240, kuriuo sukuriama Europos kelionių informacijos ir leidimų sistema (ETIAS) ir iš dalies […]
32. 2018 m. lapkričio 14 d. Europos Parlamento ir Tarybos reglamentas (ES) 2018/1806, nustatantis trečiųjų šalių, kurių piliečiai, kirsdami išorines sienas, privalo turėt […]
33. 2018 m. lapkričio 28 d. Europos Parlamento ir Tarybos reglamentas (ES) 2018/1860 dėl Šengeno informacinės sistemos naudojimo neteisėtai esančių trečiųjų šalių pilieči […]
34. 2018 m. lapkričio 28 d. Europos Parlamento ir Tarybos reglamentas (ES) 2018/1861 dėl Šengeno informacinės sistemos (SIS) sukūrimo, eksploatavimo ir naudojimo patikrin […]
35. Neteko galios nuo 2026-05-22
36. 2021 m. spalio 20 d. Europos Parlamento ir Tarybos direktyva (ES) 2021/1883 dėl trečiųjų šalių piliečių atvykimo ir apsigyvenimo siekiant dirbti aukštos kvalifikacijo […]
37. 2024 m. balandžio 24 d. Europos Parlamento ir Tarybos direktyva (ES) 2024/1233 dėl vienos prašymų išduoti vieną leidimą trečiųjų valstybių piliečiams gyventi ir dirbt […]
38. 2024 m. birželio 13 d. Europos Parlamento ir Tarybos direktyva (ES) 2024/1712, kuria iš dalies keičiama Direktyva 2011/36/ES dėl prekybos žmonėmis prevencijos, kovos  […]
39. 2025 m. birželio 12 d. Tarybos reglamentas (ES) 2025/1208 dėl Sąjungos piliečių tapatybės kortelių ir Sąjungos piliečiams bei jų šeimos nariams, kurie naudojasi laisv […]
Priedo pakeitimai:
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
ĮSTATYMO „DĖL UŽSIENIEČIŲ TEISINĖS PADĖTIES“ 2, 6, 7, 8, 11, 17, 18, 21, 25, 26, 28, 33, 34, 35, 40, 43, 46, 50, 51, 53, 54, 55, 56, 64, 79, 88, 90, 93, 97, 99, 100, 101, […]
2.
Lietuvos Respublikos Seimas, Įstatymas
ĮSTATYMO „DĖL UŽSIENIEČIŲ TEISINĖS PADĖTIES“ 2, 5, 8, 26, 32, 35, 40, 43, 46, 50, 53, 71, 72, 90, 99, 104, 113, 124, 125, 126, 127, 131, 133, 134 STRAIPSNIŲ, III SKYRIAUS […]
Šio įstatymo 1 straipsnio 4–7 dalys, 2–6 ir 21–27 straipsniai įsigalioja nuo visiško 1990 m. birželio 19 d. Konvencijos dėl 1985 m. birželio 14 d. Šengeno susitarimo, sud […]
3.
Lietuvos Respublikos Seimas, Įstatymas
ĮSTATYMO „DĖL UŽSIENIEČIŲ TEISINĖS PADĖTIES“ 2, 4, 5, 8, 10, 11, 21, 26, 34, 35, 43, 45, 51, 53, 62, 63, 64, 80, 81, 93, 101, 102, 106, 125 IR 140(1) STRAIPSNIŲ PAKEITIMO […]
4.
Lietuvos Respublikos Seimas, Įstatymas
ĮSTATYMO "DĖL UŽSIENIEČIŲ TEISINĖS PADĖTIES" 2, 19, 77, 113, 114, 125, 126, 127, 128, 129, 132, 133, 139 STRAIPSNIŲ IR ĮSTATYMO PRIEDO PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šis įstatymas, išskyrus šio straipsnio 3 dalį, įsigalioja 2012 m. vasario 1 d.
Procedūros dėl neteisėtai į Lietuvos Respubliką atvykusių ar neteisėtai joje esančių užsieniečių, pradėtos iki šio įstatymo įsigaliojimo, užbaigiamos pagal iki šio įstaty […]
5.
Lietuvos Respublikos Seimas, Įstatymas
ĮSTATYMO "DĖL UŽSIENIEČIŲ TEISINĖS PADĖTIES" 1 STRAIPSNIO PAKEITIMO IR PAPILDYMO ĮSTATYMAS
6.
Lietuvos Respublikos Seimas, Įstatymas
ĮSTATYMO "DĖL UŽSIENIEČIŲ TEISINĖS PADĖTIES" 1, 2, 6, 9, 10, 11, 12(1), 17, 19, 21, 22, 24, 26, 33, 37, 38, 40, 43, 49(1), 50, 53, 54, 55, 57, 58, 89, 97, 98, 99, 100, 10 […]
Šis įstatymas, išskyrus šio straipsnio 4 dalį, įsigalioja 2013 m. sausio 1 d.
Prašymai, pateikti iki šio įstatymo įsigaliojimo dienos, baigiami nagrinėti pagal iki šio įstatymo įsigaliojimo dienos galiojusią tvarką.
Europos Sąjungos valstybės narės piliečio šeimos nario leidimai gyventi Lietuvos Respublikoje, išduoti iki šio įstatymo įsigaliojimo, galioja leidimuose nurodytą laiką.
7.
Lietuvos Respublikos Seimas, Įstatymas
ĮSTATYMO "DĖL UŽSIENIEČIŲ TEISINĖS PADĖTIES" 2, 53, 101 STRAIPSNIŲ IR PRIEDO PAKEITIMO IR PAPILDYMO ĮSTATYMAS
8.
Lietuvos Respublikos Seimas, Įstatymas
ĮSTATYMO "DĖL UŽSIENIEČIŲ TEISINĖS PADĖTIES" 26, 33, 40, 41, 53, 104, 109, 113, 125 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šis įstatymas, išskyrus 3, 4, 5, 6, 8, 9 straipsnius ir šio straipsnio 2 dalį, įsigalioja 2014 m. sausio 1 d.
9.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS ĮSTATYMO „DĖL UŽSIENIEČIŲ TEISINĖS PADĖTIES“ NR. IX-2206 2, 4, 19, 21, 26, 32, 33, 34, 35, 36, 40, 43, 44, 44-1, 45, 46, 49-2, 50, 51, 57, 58, 62, 64 […]
Šis įstatymas, išskyrus šio straipsnio 5 dalį, įsigalioja 2014 m. lapkričio 1 d.
Užsieniečių prašymai išduoti ar pakeisti leidimą laikinai gyventi Lietuvos Respublikoje, pateikti iki šio įstatymo įsigaliojimo, baigiami nagrinėti ir sprendimai išduoti  […]
Jeigu užsieniečiui leidimas laikinai gyventi Lietuvos Respublikoje buvo išduotas iki šio įstatymo įsigaliojimo galiojusio Lietuvos Respublikos įstatymo „Dėl užsieniečių t […]
Pagal prašymus, pateiktus iki šio įstatymo įsigaliojimo, Lietuvos darbo birža prie Socialinės apsaugos ir darbo ministerijos sprendimus dėl užsieniečio darbo atitikties L […]
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 45 straipsnio pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 pakeitimo įstatymas
3.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 11 straipsnio pakeitimo įstatymas
4.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 4, 24, 26, 35, 55, 90, 93, 106, 127, 140, 140-1 straipsnių, X skyriaus pavadinimo pakeitimo  […]
5.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 pakeitimo įstatymas
6.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 pakeitimo įstatymas
7.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 2, 12-1, 19, 44, 57, 61, 62, 63 straipsnių ir priedo pakeitimo ir Įstatymo papildymo 62-1 st […]
8.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 pakeitimo įstatymas
9.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 133 straipsnio pakeitimo įstatymas
10.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 44, 44-1, 45, 57, 58, 60, 62, 62-1, 101, 105 ir 106 straipsnių pakeitimo įstatymas
11.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 pakeitimo įstatymas
12.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 45 straipsnio pakeitimo įstatymas
13.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 pakeitimo įstatymas
14.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 2 ir 53 straipsnių pakeitimo įstatymas
15.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 1 straipsnio pakeitimo įstatymas
16.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 pakeitimo įstatymas
17.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 2, 58, 64, 71 ir 88 straipsnių pakeitimo įstatymas
18.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 pakeitimo įstatymo Nr. XIII-2338 28 straipsnio pakeitimo įstatymas
19.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 1, 2, 142 straipsnių pakeitimo ir Įstatymo papildymo X-1 skyriumi įstatymas
20.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 1 straipsnio pakeitimo įstatymas
21.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 pakeitimo įstatymas
22.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 133 straipsnio pakeitimo įstatymas
23.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 1 straipsnio pakeitimo įstatymas
24.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 5, 71, 76, 77, 79, 113, 131, 136, 138, 139, 140 straipsnių pakeitimo ir Įstatymo papildymo I […]
25.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 67 straipsnio pakeitimo įstatymas
26.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 2, 3, 5, 26, 32, 40, 50, 67, 71, 76, 77, 79, 113, 125, 126, 130-1, 136, 138, 139, 140 straip […]
27.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 2, 11, 19, 23, 26, 35, 53, 62, 98-1, 124, 125, 133, 140-3 straipsnių, III skyriaus pirmojo s […]
28.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 32, 64, 68 ir 108 straipsnių pakeitimo ir Įstatymo X-2 skyriaus papildymo ketvirtuoju skirsn […]
29.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 pakeitimo įstatymas
30.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 36 straipsnio pakeitimo įstatymas
31.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 32 straipsnio pakeitimo įstatymas
32.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 4, 67, 140-8, 140-12 straipsnių pakeitimo ir 140-11, 140-17 straipsnių pripažinimo netekusia […]
33.
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
Nr. KT53-A-N6/2023, 2023-06-07, paskelbta TAR 2023-06-07, i. k. 2023-11301
Dėl Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ nuostatų atitikties Lietuvos Respublikos Konstitucijai
34.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 140-1 straipsnio pakeitimo įstatymas
35.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 5, 79, 113, 115, 125, 126, 130-1, 140-8, 140-10, 140-13, 140-14 ir 140-19 straipsnių pakeiti […]
36.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 2, 3, 4, 5, 11, 21, 22-1, 26, 28, 32, 44, 58, 62, 67, 71, 79, 85, 94, 99, 100, 101, 102, 103 […]
37.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 5, 21-1, 26, 28, 33, 35, 36, 40, 44, 44-1, 49-5, 50, 53, 57, 57-1, 58, 59, 61, 62, 62-1, 63, […]
38.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 45 straipsnio pakeitimo įstatymas
39.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 62, 63 ir 94 straipsnių pakeitimo įstatymas
40.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 1 ir 44 straipsnių pakeitimo įstatymas
41.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 32 straipsnio pakeitimo įstatymas
42.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 pakeitimo įstatymas
43.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įstatymo „Dėl užsieniečių teisinės padėties“ Nr. IX-2206 57-1 straipsnio pakeitimo įstatymas

### x7716d2ff076
Tool says: the number of a cited EU act is written the wrong way.
Details: cituojamo akto data ar numeris nesutampa | cited: 1990-10-29, number: 93/96, number_year: 1993
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS Į S T A T Y M A S DĖL UŽSIENIEČIŲ TEISINĖS PADĖTIES

---

## Lietuvos bankas 2019-02-14 nutarimas Nr. 03-47: Dėl Kolektyvinio investavimo subjektų, kurie investuoja į kitą turtą nei finansinės priemonės, depozitoriumo pro
Citing article, whole:
>>> 5/2010 (OL 2011 L 174, p. 1), su paskutiniais pakeitimais, padarytais 2014 m. gegužės 15 d. Europos Parlamento ir Tarybos direktyva 2014/65/ES dėl finansinių priemonių rinkų, kuria iš dalies keičiamos D

### x63eea3c4889
Tool says: the date of a cited EU act differs from other citations.
Details: cituojamo akto data ar numeris nesutampa | cited: 2014-05-15, key: ['EU', 'direktyv', '2014/65'], issuer: su paskutiniais pakeitimais padarytais, dates: {'2014-05-14': 5, '2014-05-15': 3}
Adopted / register number of the citing law: Lietuvos bankas 2019-02-14 nutarimas Nr. 03-47: Dėl Kolektyvinio investavimo subjektų, kurie investuoja į kitą turtą nei finansinės priemonės, depozitoriumo profesinės 

---

## Lietuvos Respublikos žemės ūkio įmonių turto privatizavimo įstatymas
Citing article, whole:
7 straipsnis. Privatizavimo organų sistema
>>> ¶1 Žemės ūkio įmonių turto privatizavimo organų sistemą sudaro
¶2 apylinkių agrarinės reformos tarnybos, rajonų privatizavimo
¶3 komisijos, rajonų valdybos, Agrarinės reformos komisija prie
¶4 Lietuvos Respublikos Vyriausybės ir Centrinė privatizavimo
¶5 komisija. Šių organų funkcijas ir kompetenciją nustato Lietuvos
¶6 Respublikos Vyriausybė.

### b4c9b3e0b9b2
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Centrinė privatizavimo komisija“, kuri paskutinį teisės aktą registre priėmė 2013-12-20
Register: „Centrinė privatizavimo komisija“ adopted 76 acts, the first 1991-06-21, the last 2013-12-20.
Adopted / register number of the citing law: Lietuvos Respublikos žemės ūkio įmonių turto privatizavimo įstatymas

---

## Lietuvos Respublikos bankrutuojančių įmonių įsisenėjusių skolų biudžetui įstatymas
Citing article, whole:
1 straipsnis. Įstatymo paskirtis
>>> ¶1 Taikyti Lietuvos Respublikos įsisenėjusių skolų biudžetui įstatymą (Žin., 1996, Nr. 28-670) bankrutuojančioms įmonėms, gaminančioms mokslui imlią ir techniškai sudėtingą produkciją, pagal Vyriausybės patvirtintą sąrašą.
¶2 Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
¶3 RESPUBLIKOS PREZIDENTAS ALGIRDAS BRAZAUSKAS
¶4 ______________

### cb75ec73d0e7
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 1996-12-01: Lietuvos Respublikos įsisenėjusių skolų biudžetui įstatymas
Register: the cited law is not in force since 1996-12-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įsisenėjusių skolų biudžetui įstatymas; būsena – negalioja; priimtas 1996-03-14; įsigaliojo 1996-04-01; nebegalioja nuo 1996-12-01 (https://e-tar.lt/portal/lt/legalAct/TAR.CC8207FA7C59). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos bankrutuojančių įmonių įsisenėjusių skolų biudžetui įstatymas

---

## Lietuvos Respublikos laisvės gynėjo teisinio statuso įstatymas
Citing article, whole:
4 straipsnis. Laisvės gynėjo Lietuvos Respublikos Aukščiausiosios Tarybos Apsaugos skyriaus pareigūno teisinio statuso pripažinimas
1. Laisvės gynėjo Lietuvos Respublikos Aukščiausiosios Tarybos Apsaugos skyriaus pareigūno teisinis statusas pripažįstamas:
1) asmenims, kurie atitinka šio įstatymo 2 straipsnio 1 dalyje apibrėžiamą laisvės gynėjo sąvoką, prisiekę būti ištikimi Lietuvos Respublikai, nuo 1990 m. kovo 11 d. buvo Lietuvos Respublikos Aukščiausiosios Tarybos pirmininko ir pirmininko pavaduotojų asmens sargybiniai;
>>> 2) asmenims, kurie atitinka šio įstatymo 2 straipsnio 1 dalyje apibrėžiamą laisvės gynėjo sąvoką, prisiekę būti ištikimi Lietuvos Respublikai, tarnavo Lietuvos Respublikos Aukščiausiosios Tarybos Apsaugos skyriuje, įsteigtame Lietuvos Respublikos Aukščiausiosios Tarybos Prezidiumo 1990 m. balandžio 11 d. nutarimu Nr. I-132 „Dėl Lietuvos Respublikos vadovybės apsaugos tarnybos, jos struktūros, pagrindinių funkcijų ir nuostatų“, Lietuvos Respublikos Aukščiausiosios Tarybos 1990 m. birželio 5 d. nutarimu Nr. I-267 „Dėl Lietuvos Respublikos Aukščiausiąją Tarybą aptarnaujančių padalinių struktūros papildymo“ ir Lietuvos Respublikos Aukščiausiosios Tarybos Prezidiumo 1990 m. birželio 8 d. nutarimu Nr. I-276 „Dėl Lietuvos Respublikos Aukščiausiosios Tarybos Apsaugos skyriaus“, asmens sargybiniais, taip pat saugojo svarbius valstybinius objektus ir vykdė kitas specialias užduotis.
2. Laisvės gynėjo Lietuvos Respublikos Aukščiausiosios Tarybos Apsaugos skyriaus pareigūno teisinis statusas pripažįstamas asmeniui ir po jo mirties.

### x1ff96f70259
Tool says: the date or number of a cited act does not agree with the register.
Details: cituojamo akto data ar numeris nesutampa | cited: 1990-06-08, register: ['1993-10-14'], number: I-276
Adopted / register number of the citing law: Lietuvos Respublikos laisvės gynėjo teisinio statuso įstatymas

---

## Lietuvos Respublikos turto ir verslo vertintojų rūmų įstatymas
Citing article, whole:
22 straipsnis. Rūmų steigimas
1. Rūmai steigiami Rūmų steigiamajame susirinkime.
>>> 2. Rūmų steigėju ir steigiamojo susirinkimo dalyviu gali būti bet kuris pagal Turto ir verslo vertinimo pagrindų įstatymą išduotą galiojantį turto arba verslo vertintojo kvalifikacijos pažymėjimą turintis vertintojas.
3. Rūmų steigėjais siekiantys tapti vertintojai per 6 mėnesius nuo šio straipsnio įsigaliojimo dienos parengia ir pasirašo Rūmų steigimo sutartį, parengia Statuto projektą ir pateikia šiuos dokumentus Tarnybai. Tarnyba ne vėliau kaip per vieną mėnesį nuo šių dokumentų gavimo dienos paskelbia apie šaukiamą Rūmų steigiamąjį susirinkimą. Jeigu iki Tarnybai paskelbiant apie šaukiamą Rūmų steigiamąjį susirinkimą pateikiama daugiau kaip viena Rūmų steigimo sutartis, Rūmų steigiamasis susirinkimas organizuojamas pagal tą Rūmų steigimo sutartį, kurią yra pasirašę daugiau steigėjų.
4. Informacija apie šaukiamą Rūmų steigiamąjį susirinkimą, nurodant Rūmų steigiamojo susirinkimo datą, laiką ir vietą, taip pat paskelbiant steigėjų pasirašytą Rūmų steigimo sutartį ir Statuto projektą, Tarnybos interneto svetainėje ir kitose visuomenės informavimo priemonėse viešai paskelbiama likus ne mažiau kaip vienam mėnesiui ir ne daugiau kaip 2 mėnesiams iki numatomos Rūmų steigiamojo susirinkimo dienos.
5. Rūmų steigiamojo susirinkimo metu kiekvienas Rūmų steigimo sutarčiai pritariantis ir steigėju siekiantis tapti to dar nepadaręs galiojantį turto arba verslo vertintojo kvalifikacijos pažymėjimą turintis vertintojas turi teisę pasirašyti Rūmų steigimo sutartį ir tapti Rūmų steigėju.
6. Iki pradedant Rūmų steigiamąjį susirinkimą Rūmų steigimo sutartį siekiantiems pasirašyti ir to dar nepadariusiems į Rūmų steigiamąjį susirinkimą atvykusiems vertintojams sudaroma galimybė tai padaryti.
7. Rūmų steigiamojo surinkimo darbas pradedamas kvorumo, kurį sudaro daugiau kaip 1/2 Rūmų steigimo sutartį pasirašiusių vertintojų, patikrinimu ir balsų skaičiavimo komisijos bei Rūmų steigiamojo susirinkimo pirmininko išrinkimu. Iki Rūmų steigiamasis surinkimas išsirenka pirmininką, Rūmų steigiamajam susirinkimui pirmininkauja Tarnybos atstovas.
8. Rūmų steigiamajame susirinkime priimamas Statutas, išrenkami šiame įstatyme ir Statute numatyti Rūmų organai. Statutui priimti reikia ne mažiau kaip 2/3 Rūmų steigiamajame susirinkime dalyvaujančių narių balsų. Kiti Rūmų steigiamojo susirinkimo sprendimai priimami paprasta balsų dauguma, tai yra kai gaunama daugiau balsavimo metu dalyvaujančių narių balsų „už“ negu „prieš“. Rūmų steigiamojo susirinkimo pirmininkas ir Rūmų organų nariai renkami slaptu balsavimu. Sprendimai kitais klausimais Rūmų steigiamajame susirinkime priimami atviru balsavimu, jeigu Rūmų steigiamasis susirinkimas nenusprendžia kitaip.
9. Jeigu nustatoma, kad nėra Rūmų steigiamojo susirinkimo kvorumo, Rūmų steigiamajame susirinkime Statutas nepatvirtinamas arba neišrenkama Rūmų taryba, per 30 dienų nuo Rūmų steigiamojo susirinkimo sušaukimo dienos turi būti sušauktas pakartotinis susirinkimas, kurio metu tvirtinamas Statutas, renkama Rūmų taryba, Rūmų revizijos komisija ir Vertintojų garbės teismo nariai.

### 8b537a964431
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2026-05-01: Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas
Register: the cited law is not in force since 2026-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas; būsena – negalioja; priimtas 1999-05-25; įsigaliojo 1999-07-01; nebegalioja nuo 2026-05-01 (https://e-tar.lt/portal/lt/legalAct/TAR.278D4FD8E838). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos turto ir verslo vertintojų rūmų įstatymas

---

## Lietuvos Respublikos Lietuvos valstybinio komercinio banko restruktūrizavimo įstatymas
Citing article, whole:
7 straipsnis. Baigiamosios nuostatos
1. Vyriausybė turi teisę pratęsti pagal šio įstatymo 2 straipsnį išduotos paskolos ar jos dalies grąžinimo terminą, bet ne ilgiau kaip 12 mėnesių.
>>> 2. Lietuvos valstybiniam komerciniam bankui iki jo privatizavimo pabaigos netaikomi Komercinių bankų įstatymo [[39 straipsnio 3 dalyje]] nurodyti terminai bei 45 straipsnio nuostatos.
3. Didinant Lietuvos valstybinio komercinio banko akcinį kapitalą, netaikoma Akcinių bendrovių įstatymo 43 straipsnio 4 dalies 1 punkto nuostata.
4. Lietuvos valstybinis komercinis bankas turi įvykdyti visus Lietuvos banko nustatytus veiklos riziką ribojančius normatyvus iki 1998 m. kovo 31 d. Jeigu Lietuvos valstybinis komercinis bankas neįvykdo šio reikalavimo, Vyriausybė per 10 dienų pateikia Seimui svarstyti sprendimo dėl banko tolesnės veiklos projektą.
Įstatymas papildytas straipsniu:
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS ALGIRDAS BRAZAUSKAS

### 92c225a68f31
Tool says: a law that is no longer in force is cited.
Details: „39 straipsnio 3 dalyje“ → Lietuvos Respublikos komercinių bankų įstatymas komercinių bankų įstatymo
Reference: „39 straipsnio 3 dalyje“ at 7 str. 2 d.
Register: the cited law is not in force since 2004-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos komercinių bankų įstatymas; būsena – negalioja; priimtas 1994-12-21; įsigaliojo 1995-01-05; nebegalioja nuo 2004-05-01 (https://e-tar.lt/portal/lt/legalAct/TAR.A52415BA2085). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos Lietuvos valstybinio komercinio banko restruktūrizavimo įstatymas

---

## Lietuvos Respublikos pelno mokesčio įstatymas
Citing article, long: the part in question whole, the rest shortened:
2 straipsnis. Pagrindinės šio Įstatymo sąvokos
1. Apmokestinamasis vienetas (toliau – vienetas) – Lietuvos apmokestinamasis vienetas ir užsienio apmokestinamasis vienetas.
2. Lietuvos apmokestinamasis vienetas (toliau – Lietuvos vienetas) – juridinis asmuo, įregistruotas Lietuvos Respublikos teisės aktų nustatyta tvarka, Lietuvos Respubliko […]
TAR pastaba. 2 straipsnio 2 dalies nuostatos yra taikomos apskaičiuojant ir deklaruojant 2023 metų ir vėlesnių mokestinių laikotarpių pelno mokestį.
3. Užsienio apmokestinamasis vienetas (toliau – užsienio vienetas) – užsienio valstybės juridinis asmuo ar organizacija, kurių buveinė yra užsienio valstybėje ir kurie įs […]
4. Kontroliuojamasis apmokestinamasis vienetas (toliau – kontroliuojamasis vienetas) – vienetas, laikomas kontroliuojamu kito vieneto arba nuolatinio gyventojo (toliau –  […]
1) jis yra kontroliuojančio asmens kontroliuojamas paskutinę mokestinio laikotarpio dieną ir
2) jame kontroliuojantis asmuo tiesiogiai ar netiesiogiai valdo daugiau kaip 50 procentų akcijų (dalių, pajų) ar kitų teisių į paskirstytinojo pelno dalį arba išimtinių t […]
3) jame kontroliuojantis asmuo kartu su susijusiais asmenimis valdo daugiau kaip 50 procentų akcijų (dalių, pajų) ar kitų teisių į paskirstytinojo pelno dalį arba išimtin […]
4^1. Kontroliuojamasis užsienio apmokestinamasis subjektas (toliau – kontroliuojamasis užsienio subjektas):
1) kontroliuojamasis užsienio apmokestinamasis vienetas;
2) Lietuvos vieneto nuolatinė buveinė, kurios pajamos nepriskiriamos Lietuvos vieneto mokesčio bazei pagal šio Įstatymo 4 straipsnio 1 dalį.
4^2. Kontroliuojamasis užsienio apmokestinamasis vienetas (toliau – kontroliuojamasis užsienio vienetas) – užsienio vienetas, kuriame Lietuvos vienetas vienas arba kartu  […]
5. Pelno nesiekiantis vienetas – vienetas, kurio veiklos tikslas nėra pelno siekimas ir kuris pagal jo veiklą reglamentuojančius teisės aktus gauto pelno neturi teisės sk […]
6. Vieneto dalyvis – asmuo, kuris turi nuosavybės teisę į vieneto turtą, arba asmuo, kuris neišsaugo nuosavybės teisių į vieneto turtą, bet įgyja prievolinių teisių ir (a […]
7. Vienetų grupė – grupė, kurią sudaro patronuojantysis vienetas ir jo patronuojamasis (dukterinis) arba keli patronuojamieji (dukteriniai) vienetai, kuriuose patronuojan […]
8. Asocijuoti asmenys – asmenys (vienetai arba fiziniai asmenys), kai jie atitinka bent vieną iš šių kriterijų:
1) yra susiję asmenys;
2) gali vienas kitam daryti įtaką, dėl kurios tarpusavio sandorių arba ūkinių operacijų sąlygos būtų kitokios negu tuo atveju, jeigu kiekvienas šių asmenų siektų sau maks […]
9. Atlikėjo veikla – kaip ši sąvoka apibrėžta Lietuvos Respublikos gyventojų pajamų mokesčio įstatyme.
10. Fiksuotas pelno mokestis – pelno mokestis, kuris gali būti mokamas šio Įstatymo 38^(1) straipsnio nustatytais atvejais ir kurio bazė apskaičiuojama priklausomai nuo k […]
10^1. Filmo dalies gamyba – filmo kūrybinio sumanymo įgyvendinimo etapas, kurio metu filmuojant pagal Lietuvos Respublikos Vyriausybės įgaliotos institucijos nustatytus k […]
10^2. Finansinė priemonė – priemonė, lemianti finansavimo (lėšų skolinimo) arba nuosavybės vertybinių popierių grąžą, įskaitant išvestines finansines priemones.
11. Honoraras – atlyginimas už autorine licencine sutartimi suteiktą teisę panaudoti kūrinį, atlyginimas už suteiktas gretutines teises, pajamos, gautos kaip atlyginimas  […]
12. Indėlis – kredito įstaigoje laikomos piniginės lėšos, kai kredito įstaiga įsipareigoja jas grąžinti bei už jas mokėti palūkanas. Indėliu nelaikomos piniginės lėšos, į […]
12^1. Investicinis projektas – vieneto investicijos į šio Įstatymo 46^1 straipsnio 1 dalies 1 punkte nurodytą ilgalaikį turtą, skirtos naujų, papildomų produktų gamybai a […]
13. Išvestinė finansinė priemonė – finansinis instrumentas (būsimasis sandoris, išankstinis sandoris ar kitas), kurio vertė arba kaina susijusi su prekių, kuriomis šis in […]
14. Jūrų laivo naudingoji talpa (jūrų laivo grynoji talpa) (toliau – jūrų laivo NT) – naudingoji talpa, nurodyta jūrų laivo tarptautiniame tonažo sertifikate, išduotame p […]
15. Laivybos vienetas – Lietuvos apmokestinamasis vienetas arba užsienio apmokestinamasis vienetas, įregistruotas ar kitaip organizuotas Europos ekonominės erdvės valstyb […]
15^1. Kolektyvinio investavimo subjektas – kolektyvinio investavimo subjektas, kaip ši sąvoka apibrėžta Lietuvos Respublikos kolektyvinio investavimo subjektų įstatyme, i […]
16. Kompiuterio programa – kaip ši sąvoka apibrėžta Lietuvos Respublikos autorių teisių ir gretutinių teisių įstatyme.
16^1. Lietuvos filmo gamintojas – fizinis asmuo – nuolatinis Lietuvos gyventojas arba Europos ekonominės erdvės valstybės pilietis, veikiantis per nuolatinę bazę Lietuvoj […]
16^2. Lietuvos hibridinis subjektas – subjektas, išskyrus kolektyvinio investavimo subjektą, arba darinys, kuriame 50 procentų ar daugiau akcijų (dalių, pajų), balsavimo  […]
17. Lietuvos Respublikos teritorija – Lietuvos Respublikos teritorija ir greta Lietuvos Respublikos teritorinių vandenų esantis plotas, kuriame pagal Lietuvos Respublikos […]
17^1. Mokestinės tvarkos neatitikimas – situacija, kai dėl skirtingo finansinių priemonių, pagal jas atliktų mokėjimų ar jų perleidimo kvalifikavimo, taip pat vienetų, nu […]
17^2. Mokestinės tvarkos neatitikimas dėl finansinės priemonės perleidimo – mokestinės tvarkos neatitikimas, kai dėl finansinės priemonės perleidimo gauta grąža mokesčių  […]
18. Moksliniai tyrimai ir eksperimentinė plėtra – kaip šios sąvokos apibrėžtos Lietuvos Respublikos mokslo ir studijų įstatyme.
18^1. Nauda iš jūrų laivo perleidimo sutarties ar įsigijimo finansavimo sutarties – laivybos vieneto pajamos, gaunamos jūrų laivą perleidžiančiam asmeniui atsisakius visų […]
19. Neigiama prestižo vertė – dydis, kuriuo, įsigyjant kito vieneto veiklą kaip kompleksą ar jo veiklos dalį kaip teisių ir prievolių visumą, organizaciniu požiūriu sudar […]
20. Nekilnojamasis pagal prigimtį daiktas – daiktas, kuris yra nekilnojamas pagal prigimtį, t. y. žemė ar kitas daiktas, kurio negalima perkelti iš vienos vietos į kitą n […]
21. Nuolatinė bazė – kaip ši sąvoka apibrėžta Lietuvos Respublikos gyventojų pajamų mokesčio įstatyme.
22. Nuolatinė buveinė – užsienio vieneto veiklos Lietuvos Respublikoje arba Lietuvos vieneto veiklos užsienio valstybėje vieta, įskaitant veiklos vykdymą visoje arba tam  […]
23. Nuolatinis Lietuvos gyventojas – kaip ši sąvoka apibrėžta Lietuvos Respublikos gyventojų pajamų mokesčio įstatyme.
24. Pajamos – visos iš Lietuvos ir ne Lietuvos šaltinių uždirbtos ir (arba) gautos visų rūšių pajamos pinigais ir (arba) ne pinigais.
25. Pajamos iš paskirstytojo pelno – pajamos, įskaitant dividendus, gaunamos skirstant pelną vieneto dalyviams. Kai neribotos civilinės atsakomybės vieneto pelnas, apmoke […]
26. Pajamos, kurių šaltinis yra Lietuvos Respublikos teritorijoje (toliau – pajamos, kurių šaltinis yra Lietuvos Respublikoje):
1) iš nuolatinių Lietuvos gyventojų, nenuolatinių Lietuvos gyventojų per nuolatines bazes, Lietuvos vienetų bei užsienio vienetų per nuolatines buveines gautos palūkanos, […]
2) pajamos iš Lietuvos vienetų paskirstytojo pelno ir išmokos už stebėtojų tarybos narių veiklą;.
3) pajamos iš veiklos Lietuvos Respublikoje;
4) transportavimo, kuris prasideda Lietuvos Respublikos teritorijoje ir baigiasi užsienyje arba prasideda užsienyje ir baigiasi Lietuvos Respublikos teritorijoje, pajamos […]
5) tarptautinių telekomunikacijų pajamos.
27. Pajamos, kurių šaltinis yra ne Lietuvos Respublikos teritorijoje (toliau – pajamos, kurių šaltinis yra ne Lietuvos Respublikoje) – visos pajamos, išskyrus pajamas, ku […]
28. Palūkanos – atlyginimas už pinigų skolinimą.
28^1. Pajamos iš žemės ūkio veiklos – kaip ši sąvoka apibrėžta Lietuvos Respublikos gyventojų pajamų mokesčio įstatyme.
29. Pozityviosios pajamos – kontroliuojamojo užsienio subjekto pajamos ar jų dalis, įskaitomos į Lietuvos vieneto pajamas šio Įstatymo 39 straipsnyje nustatyta tvarka. Ko […]
30. Prestižo vertė – dydis, kuriuo, įsigyjant kito vieneto veiklą kaip kompleksą ar jo veiklos dalį kaip teisių ir prievolių visumą, organizaciniu požiūriu sudarančią aut […]
30^1. Rizikos ir privataus kapitalo subjektas – vienetas, kurio pagrindinė vykdoma veikla yra laikinas lėšų iš nesusijusių asmenų ir (arba) viešųjų lėšų pritraukimas ir š […]
31. Sąnaudos – visos išlaidos, patirtos uždirbant pajamas.
32. Sporto veikla – kaip ši sąvoka apibrėžta Lietuvos Respublikos gyventojų pajamų mokesčio įstatyme.
32^1. Struktūrinis susitarimas – susitarimas, kurio sąlygoms poveikį turi mokestinės tvarkos neatitikimas ir dėl jo gaunama mokestinė nauda, arba susitarimas, kuriuo siek […]
33. Susiję asmenys – asmenys laikomi susijusiais, jei bet kurią ataskaitinio mokestinio laikotarpio arba mokestinio laikotarpio, buvusio prieš ataskaitinį mokestinį laiko […]
1) vienetas ir jo dalyviai;
2) vienetas ir jo valdymo organų nariai;
3) vienetas ir jo dalyvių arba valdymo organų narių sutuoktiniai, sužadėtiniai, sugyventiniai, kiti fiziniai asmenys, susiję su šio vieneto dalyviais arba valdymo organų  […]
4) vienetų grupės narės;
5) vienetas ir kito vieneto dalyviai, turintys 25 procentus ar daugiau akcijų (pajų, dalių) tame kitame vienete, jei tie vienetai sudaro vieną vienetų grupę;
6) vienetas ir kito vieneto valdymo organų nariai, jei tie vienetai sudaro vieną vienetų grupę;
7) vienetas ir kito vieneto dalyvių, turinčių 25 procentus ar daugiau akcijų (pajų, dalių) tame kitame vienete, arba valdymo organų narių sutuoktiniai, sužadėtiniai, sugy […]
8) du vienetai, jei vienas jų tiesiogiai ar netiesiogiai (per vieną ar kelis vienetus ar fizinius asmenis) valdo 25 procentus ar daugiau kito akcijų (dalių, pajų) arba tu […]
9) du vienetai, jei tie patys dalyviai ar jų sutuoktiniai, sužadėtiniai, sugyventiniai, fiziniai asmenys, susiję giminystės ryšiais (tiesiąja giminystės linija iki antroj […]
10) vienetas ir jo nuolatinė buveinė, taip pat kito vieneto nuolatinė buveinė, jei tie vienetai sudaro vieną vienetų grupę;
11) vieneto nuolatinės buveinės;
12) vieneto nuolatinė buveinė ir kito vieneto nuolatinė buveinė, jei tie vienetai sudaro vieną vienetų grupę;
13) du vienetai, kai vienam iš jų priklauso sprendimų priėmimo teisė kitame.
34. Su tarptautiniu vežimu jūrų laivais tiesiogiai susijusi veikla – paslaugos, būtinos tarptautiniam vežimui jūrų laivais, ir (arba) kitos ekonomiškai svarbios priemonės […]
1) jūrų laivo valdymo, administracinės, eksploatavimo ir priežiūros paslaugos, tiesiogiai susijusios su tarptautiniu vežimu jūrų laivais (degalų įgijimas, įgulos, kuri ga […]
2) draudimo paslaugos, tiesiogiai susijusios su tarptautiniu vežimu jūrų laivais;
3) keleivių įlaipinimo į jūrų laivus ir (arba) išlaipinimo iš jų paslaugos;
4) krovinių pakrovimo į jūrų laivus ir (arba) iškrovimo iš jų paslaugos, įskaitant krovinių perkėlimą arba įpakavimą ir (arba) išpakavimą prieš pakrovimą arba netrukus po […]
5) konteinerių, būtinų prekėms vežti jūrų laive, išnuomojimas ar kitoks tiekimas užsakovui;
6) paslaugų, būtinų jūrų laive ir suteikiamų pačiame jūrų laive, teikimas ir prekių, reikalingų naudoti ar naudojamų jūrų laive, pardavimas tarptautinio keleivių vežimo m […]
7) gelbėjimo ir kitos pagalbos jūroje paslaugos, kai jas jūroje suteikia jūrų laivas;
8) laivybos vieneto nuosavybės teise valdomo jūrų laivo išnuomojimas pagal laivo nuomos be įgulos sutartį (bareboat charter out), kai pajamos pagal šią sutartį gaunamos n […]
9) trumpalaikės investicijos iš mokestinio laikotarpio pajamų, gautų iš tarptautinio vežimo jūrų laivais ir (arba) su tarptautiniu vežimu jūrų laivais tiesiogiai susijusi […]
10) reklamos ir rinkodaros paslaugos, kai ši veikla susijusi su reklaminės vietos jūrų laivuose išnuomojimu;
11) agentų ir laivų brokerių paslaugos, teikiamos laivybos vienetų nuosaviems jūrų laivams;
12) eksploatuojamo turto perleidimas, kai pagal pobūdį šis turtas priskiriamas jūrų transportui;
13) jūrų laivo įsigijimo finansavimas, įskaitant įsigijimo finansavimą per laivybos vieneto patronuojamąją įmonę, tarptautinio vežimo jūrų laivais arba tarptautinio vežim […]
14) naudos iš jūrų laivo perleidimo sutarties ar įsigijimo finansavimo sutarties, sudarytos siekiant vykdyti tarptautinio vežimo jūrų laivais arba tarptautinio vežimo jūr […]
35.^ Tarptautinis vežimas jūrų laivais – laivybos vieneto vykdomas keleivių ir (arba) krovinių vežimas jūrų laivais, kuriuos laivybos vienetas valdo nuosavybės teise arba […]
>>> 36. Tarptautinių telekomunikacijų pajamos – pajamos, gautos už telekomunikacijų paslaugas (kaip ši sąvoka apibrėžta Lietuvos Respublikos elektroninių ryšių įstatyme), jei teikiant šias paslaugas signalai perduodami, komutuojami ir programos siunčiamos iš Lietuvos Respublikos teritorijos į užsienį arba iš užsienio į Lietuvos Respublikos teritoriją.
37. Tikroji rinkos kaina – suma, už kurią gali būti apsikeista turtu arba kuria, sudarius tiesioginį sandorį, gali būti įskaitytas nepriklausomų ir ketinančių pirkti arba […]
38. Tikslinė teritorija – užsienio valstybė arba zona, įtraukta į finansų ministro nustatytą Tikslinių teritorijų sąrašą. Į šį sąrašą užsienio valstybė arba zona įtraukia […]
1) šioje teritorijoje analogiško mokesčio tarifas yra mažesnis kaip 75 procentai šio Įstatymo 5 straipsnio 1 dalies 1 punkte nustatyto tarifo;
2) šioje teritorijoje taikomos skirtingos apmokestinimo analogišku mokesčiu taisyklės – pagal tai, kokioje valstybėje yra įregistruotas ar kitaip organizuotas kontroliuoj […]
3) šioje teritorijoje taikomos skirtingos apmokestinimo analogišku mokesčiu taisyklės – pagal tai, kokioje valstybėje vykdoma veikla;
4) kontroliuojamasis apmokestinamasis vienetas yra sudaręs sutartį su tos valstybės mokesčio administratoriumi dėl mokesčio tarifo ar mokesčio bazės;
5) šioje teritorijoje nėra efektyvaus keitimosi informacija;
6) šioje teritorijoje nėra finansinio-administracinio skaidrumo: nevisiškai aiškios mokesčio administravimo taisyklės ir šių taisyklių taikymo tvarka nėra pateikiama kitų […]
39. Transportavimo pajamos – pajamos, gautos iš krovinių gabenimo geležinkelių, kelių, vandens, oro transportu naudojant nuosavus arba nuomojamus automobilius, laivus, or […]
39^1. Turto perkėlimas – operacija, kai vieneto turtas, naudojamas vieneto Lietuvos Respublikoje vykdomai veiklai, perkeliamas į užsienio valstybę ir pradedamas naudoti u […]
40. Veikla – bet kokio pobūdžio komercinė arba gamybinė veikla, kuria siekiama gauti ir (arba) uždirbti pajamų ar kokios kitos ekonominės naudos.
41. Kitos šiame Įstatyme vartojamos sąvokos suprantamos taip, kaip jos apibrėžtos Lietuvos Respublikos mokesčių administravimo įstatyme, Lietuvos Respublikos civiliniame  […]

### 82643514ffaf
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „pajamos gautos už telekomunikacijų paslaugas“ apibrėžiama pagal  elektroninių ryšių įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta
Every line of the cited law that uses the term in a defining sentence: 54. Radijo ryšio reglamentas – Tarptautinės telekomunikacijų sąjungos administracinis reglamentas, kuriuo papildomi Tarptautinės telekomunikacijų sąjungos įstatai bei Tarptautinės telekomunikacijų sąjungos konvencija ir kuriuo reglamentuojama telekomunikacijų naudojimo tvarka bei radijo ryšio valdymas.
Adopted / register number of the citing law: Lietuvos Respublikos pelno mokesčio įstatymas

---

## Lietuvos Respublikos kilnojamųjų kultūros vertybių apsaugos įstatymas
Citing article, whole:
5 straipsnis. Valstybinė kilnojamųjų kultūros vertybių apskaita
1. Šio įstatymo 3 straipsnyje išvardyti kilnojamieji daiktai teisės aktų nustatyta tvarka gali būti įtraukiami į valstybinę kilnojamųjų kultūros vertybių apskaitą, kurią sudaro:
1) muziejų ir bibliotekų kilnojamųjų kultūros vertybių apskaitos dokumentai;
2) Nacionalinio dokumentų fondo apskaitos dokumentai;
3) Kultūros vertybių registras.
2. Kilnojamųjų kultūros vertybių, saugomų muziejuose ir bibliotekose, apskaitos tvarką nustato kultūros ministras.
3. Dokumentų, kurie yra kilnojamosios kultūros vertybės ir priklauso Nacionaliniam dokumentų fondui, apskaitą ir saugojimą reglamentuoja Dokumentų ir archyvų įstatymas ir kiti teisės aktai.
>>> 4. Kultūros vertybių registras tvarkomas Valstybės registrų įstatymo, Nekilnojamojo kultūros paveldo apsaugos įstatymo, šio įstatymo, Kultūros vertybių registro nuostatų, kuriuos tvirtina Vyriausybė, ir kitų teisės aktų nustatyta tvarka. Vadovaujančioji Kultūros vertybių registro tvarkymo įstaiga yra Kultūros ministerija, o tvarkymo įstaiga – Kultūros paveldo departamentas.
5. Jeigu kilnojamoji kultūros vertybė negrąžinamai išvežama iš Lietuvos Respublikos pagal tarptautines sutartis šio įstatymo 14 straipsnyje nustatytais atvejais, iš valstybinės apskaitos ji neišbraukiama, tačiau jai nebetaikomi šio įstatymo apsaugos reikalavimai, o duomenys apie ją saugomi duomenų bazės archyve neterminuotai.

### 05985bd01611
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2012-01-01: Lietuvos Respublikos valstybės registrų įstatymas
Register: the cited law is not in force since 2012-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos valstybės registrų įstatymas; būsena – negalioja; priimtas 1996-08-13; įsigaliojo 1996-09-13; nebegalioja nuo 2012-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.65532A74E296). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos kilnojamųjų kultūros vertybių apsaugos įstatymas

---

## Lietuvos Respublikos finansinių priemonių rinkų įstatymas
Citing article, whole:
29^1 straipsnis. Subordinuotųjų tinkamų įsipareigojimų pardavimas neprofesionaliesiems klientams
1. Pardavėjas ‒ finansų maklerio įmonė, kredito įstaiga, valdymo įmonė, turinti valdymo įmonės licenciją pagal Kolektyvinio investavimo subjektų įstatymą ir (arba) Alternatyviųjų kolektyvinio investavimo subjektų valdytojų įstatymą, kurioje numatyta šios valdymo įmonės teisė teikti investicines paslaugas, taip pat kitose valstybėse narėse įsteigtos valdymo įmonės, turinčios valdymo įmonės licenciją pagal tų valstybių teisės aktus, perkeliančius 2009 m. liepos 13 d. Europos Parlamento ir Tarybos direktyvą 2009/65/EB dėl įstatymų ir kitų teisės aktų, susijusių su kolektyvinio investavimo į perleidžiamus vertybinius popierius subjektais (KIPVPS), derinimo (su visais pakeitimais), arba pagal 2011 m. birželio 8 d. Europos Parlamento ir Tarybos direktyvą 2011/61/ES dėl alternatyvaus investavimo fondų valdytojų, kuria iš dalies keičiami direktyvos 2003/41/EB ir 2009/65/EB bei reglamentai (EB) Nr. 1060/2009 ir (ES) Nr. 1095/2010, (su visais pakeitimais), kurioje (valdymo įmonės licencijoje) numatyta teisė teikti investicines paslaugas, (toliau kartu šiame straipsnyje – pardavėjas) – turi teisę parduoti neprofesionaliajam klientui Lietuvos Respublikoje įsteigtų Finansinio tvarumo įstatymo 1 straipsnio 2 dalyje nurodytų įstaigų išleistus tinkamus įsipareigojimus, tenkinančius visas Reglamento (ES) Nr. 575/2013 72a straipsnyje nurodytas sąlygas, išskyrus 72a straipsnio 1 dalies b punkte ir šio reglamento 72b straipsnio 3–5 dalyse nurodytas sąlygas, jeigu pardavėjas užtikrina, kad pirkimo metu neprofesionaliojo kliento pradinė minimali suma, investuojama į vieną ar kelias šioje dalyje nurodytas įsipareigojimų priemones, ne mažesnė kaip 10 000 eurų.
2. Pardavėjas turi teisę parduoti kitose valstybėse narėse įsteigtų Finansinio tvarumo įstatymo 1 straipsnio 2 dalyje nurodytų įstaigų išleistus šio straipsnio 1 dalyje nurodytus įsipareigojimus neprofesionaliajam klientui, jeigu tokių įsipareigojimų minimali nominalioji vertė ne mažesnė kaip 50 000 eurų.
TAR pastaba. 29^1 straipsnio redakcija, įsigaliojanti kitą darbo dieną po Lietuvos banko pranešimo Teisės aktų registro tvarkytojui, kad Lietuvos Respublikoje įsteigtų bankų ir centrinių kredito unijų, kurioms taikomas Lietuvos Respublikos finansinio tvarumo įstatymo 26 straipsnyje nurodytas reikalavimas, bendra turto vertė viršija 50 milijardų eurų, gavimo dienos:

### 2efd2ae641df
Tool says: two units in force carry the same number.
Details: level: article; number(s) printed twice: 29^1
Adopted / register number of the citing law: Lietuvos Respublikos finansinių priemonių rinkų įstatymas

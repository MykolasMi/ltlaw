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

## Lietuvos Respublikos farmacijos įstatymas
Citing article, long: the part in question whole, the rest shortened:
78 straipsnis. Teisės aktų pripažinimas netekusiais galios
Įsigaliojus šiam įstatymui, netenka galios:
>>> 1) Lietuvos Respublikos farmacinės veiklos įstatymas (Žin., 1991, Nr. 6-161);
>>> 2) Įstatymas „Dėl Lietuvos Respublikos farmacinės veiklos įstatymo pakeitimo ir papildymo“ (Žin., 1993, Nr. 29-666);
3) Lietuvos Respublikos farmacinės veiklos įstatymo 1, 5, 7, 10, 12, 14, 16, 17, 19, 21, 22, 23, 24 straipsnių pakeitimo ir papildymo 25 straipsniu įstatymas (Žin., 1996, […]
4) Lietuvos Respublikos farmacinės veiklos įstatymo 10, 14 straipsnių pakeitimo ir papildymo įstatymas (Žin., 1997, Nr. 58-1332);
5) Lietuvos Respublikos farmacinės veiklos įstatymo 17, 21, 22, 23, 24 straipsnių pakeitimo įstatymas (Žin., 2000, Nr. 61-1813);
6) Lietuvos Respublikos farmacinės veiklos įstatymo 1, 4, 5, 10, 11, 15, 17, 19, 20 straipsnių pakeitimo ir Įstatymo papildymo 10¹, 17¹ straipsniais įstatymas (Žin., 2002 […]
>>> 7) Lietuvos Respublikos farmacinės veiklos įstatymo preambulės, 1, 2, 4, 5, 6, 7, 8, 10¹, 13, 14, 16, 19, 20, 21, 22, 24, 25 straipsnių pakeitimo ir Įstatymo papildymo 10², 19¹, 20¹, 20², 20³ straipsniais bei priedu įstatymas (Žin., 2004, Nr. 73-2536);
8) Lietuvos Respublikos vaistų įstatymas (Žin., 1996, Nr. 116-2701);
9) Lietuvos Respublikos vaistų įstatymo 11 straipsnio pakeitimo įstatymas (Žin., 2000, Nr. 44-1246);
10) Lietuvos Respublikos vaistų įstatymo 3, 4, 5, 6, 8, 9, 10, 11, 12, 13, 14 straipsnių pakeitimo įstatymas (Žin., 2000, Nr. 61-1809);
11) Lietuvos Respublikos vaistų įstatymo 2, 3, 11 straipsnių pakeitimo ir Įstatymo papildymo priedu įstatymas (Žin., 2004, Nr. 68-2373).
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS VALDAS ADAMKUS
Lietuvos Respublikos
2006 m. birželio 22 d.
įstatymo Nr. X-709
priedas
ĮGYVENDINAMI EUROPOS SĄJUNGOS TEISĖS AKTAI
1. 1988 m. gruodžio 21 d. Tarybos direktyva 89/105/EEB dėl priemonių, reglamentuojančių žmonėms skirtų vaistų kainų nustatymą ir šių vaistų įtraukimą į nacionalinių sveikatos draudimo sistemų sritį, skaidrumo (OL 2004 m. specialusis leidimas, 5 skyrius, 1 tomas, p. 345).
2. Neteko galios.
3. 2001 m. lapkričio 6 d. Europos Parlamento ir Tarybos direktyva 2001/83/EB dėl Bendrijos kodekso, reglamentuojančio žmonėms skirtus vaistus (OL 2004 m. specialusis leid […]
4. 2003 m. spalio 8 d. Europos Komisijos direktyva 2003/94/EB, nustatanti žmonėms skirtų vaistų ir tiriamųjų vaistų geros gamybos praktikos principus ir taisykles (teksta […]
5. 2004 m. kovo 31 d. Europos Parlamento ir Tarybos direktyva 2004/24/EB, iš dalies pakeičianti tradiciškai vartojamų žolinių vaistų srityje Direktyvą 200*1/83/EB dėl Ben […]
6. 2004 m. kovo 31 d. Europos Parlamento ir Tarybos direktyva 2004/27/EB, iš dalies keičianti Direktyvą 2001/83/EB dėl Bendrijos kodekso, reglamentuojančio žmonėms skirtu […]
7. 2004 m. kovo 31 d. Europos Parlamento ir Tarybos reglamentas (EB) Nr. 726/2004, nustatantis Bendrijos leidimų dėl žmonėms skirtų ir veterinarinių vaistų išdavimo ir pr […]
8. 2005 m. balandžio 8 d. Europos Komisijos direktyva 2005/28/EB, nustatanti geros klinikinės praktikos, susijusios su tiriamaisiais žmonėms skirtais vaistais, principus  […]
9. 2008 m. lapkričio 24 d. Komisijos reglamentas (EB) Nr. 1234/2008 dėl žmonėms skirtų vaistų rinkodaros leidimų sąlygų keitimo nagrinėjimo su paskutiniais pakeitimais, p […]
10. 2011 m. kovo 9 d. Europos Parlamento ir Tarybos direktyva 2011/24/ES dėl pacientų teisių į tarpvalstybines sveikatos priežiūros paslaugas įgyvendinimo (OL 2011 L 88,  […]
11. 2014 m. balandžio 16 d. Europos Parlamento ir Tarybos reglamentas (ES) Nr. 536/2014 dėl žmonėms skirtų vaistų klinikinių tyrimų, kuriuo panaikinama Direktyva 2001/20/ […]
12. 2015 m. spalio 2 d. Komisijos deleguotasis reglamentas (ES) 2016/161, kuriuo nustatomos išsamios apsaugos priemonių ant žmonėms skirtų vaistų pakuotės naudojimo taisy […]
Priedo pakeitimai:
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
FARMACIJOS ĮSTATYMO 8 STRAIPSNIO PAPILDYMO ĮSTATYMAS
2.
Lietuvos Respublikos Seimas, Įstatymas
FARMACIJOS ĮSTATYMO 1, 2, 60, 62, 74 STRAIPSNIŲ, PENKIOLIKTOJO SKIRSNIO PAVADINIMO, ĮSTATYMO PRIEDO PAKEITIMO, ĮSTATYMO PAPILDYMO 24(1) STRAIPSNIU IR TRYLIKTOJO SKIRSNIO, […]
Šio įstatymo 1, 2, 4, 6, 7 ir 8 straipsniai įsigalioja po 6 mėnesių nuo šio įstatymo paskelbimo leidinyje „Valstybės žinios“.
Iki šio įstatymo įsigaliojimo išduoti medicininės paskirties produktų registracijos pažymėjimai galioja iki termino, kuriam jie išduoti, pabaigos arba kol jų galiojimas n […]
Šio įstatymo 3 straipsnyje išdėstytas 24^1 straipsnis, išskyrus jo 4 dalį, įsigalioja 2009 m. liepos 1 d.
3.
Lietuvos Respublikos Seimas, Įstatymas
FARMACIJOS ĮSTATYMO 2, 35, 36, 39, 46, 58 IR 59 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šio įstatymo atitaisymas skelbtas: Žin., 2010, Nr. 3 (2010-01-09)
4.
Lietuvos Respublikos Seimas, Įstatymas
FARMACIJOS ĮSTATYMO DVYLIKTOJO SKIRSNIO PAVADINIMO PAKEITIMO IR ĮSTATYMO PAPILDYMO 59(1) STRAIPSNIU ĮSTATYMAS
Šis įstatymas, išskyrus šio straipsnio 2 dalį, įsigalioja 2010 m. balandžio 1 d.
5.
Lietuvos Respublikos Seimas, Įstatymas
FARMACIJOS ĮSTATYMO 51 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šis įstatymas, išskyrus šio straipsnio 2 dalį, įsigalioja 2011 m. gegužės 1 d.
6.
Lietuvos Respublikos Seimas, Įstatymas
FARMACIJOS ĮSTATYMO 2, 4, 9, 12, 14, 17, 20, 23, 27, 33, 39, 55, 57, 62, 64 STRAIPSNIŲ PAKEITIMO IR ĮSTATYMO PRIEDO PAPILDYMO ĮSTATYMAS
Šis įstatymas, išskyrus šio straipsnio 2 dalį, įsigalioja 2012 m. sausio 1 d.
Galiojantys lygiagretaus vaistinio preparato importo leidimai, išduoti iki šio įstatymo įsigaliojimo datos, pripažįstami galiojančiais neterminuotai.
7.
Lietuvos Respublikos Seimas, Įstatymas
FARMACIJOS ĮSTATYMO 51 STRAIPSNIO PAPILDYMO IR PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2011 m. rugsėjo 1 d.
8.
Lietuvos Respublikos Seimas, Įstatymas
FARMACIJOS ĮSTATYMO 2, 19, 42, 43 STRAIPSNIŲ PAKEITIMO IR 44, 45, 46, 47 STRAIPSNIŲ PRIPAŽINIMO NETEKUSIAIS GALIOS ĮSTATYMAS
Šis įstatymas, išskyrus 10 straipsnį, įsigalioja 2012 m. sausio 1 d.
9.
Lietuvos Respublikos Seimas, Įstatymas
FARMACIJOS ĮSTATYMO 2, 4, 5, 7, 35, 39, 76 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šis įstatymas, išskyrus 5 straipsnio 1 dalį ir šio straipsnio 3 dalį, įsigalioja po trijų mėnesių nuo šio įstatymo paskelbimo leidinyje „Valstybės žinios“.
Šio įstatymo 5 straipsnio 1 dalis įsigalioja 2016 m. sausio 1 d.
10.
Lietuvos Respublikos Seimas, Įstatymas
FARMACIJOS ĮSTATYMO 57 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2014 m. sausio 1 d.
11.
Lietuvos Respublikos Seimas, Įstatymas
FARMACIJOS ĮSTATYMO 2, 8, 10, 12, 14, 15, 17, 18, 35, 62, 64, 66, 67, 69 STRAIPSNIŲ, VIENUOLIKTOJO SKIRSNIO, ĮSTATYMO PRIEDO PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šis įstatymas, išskyrus 9 straipsnį ir šio straipsnio 7 dalį, įsigalioja 2013 m. sausio 1 d.
Šio įstatymo 9 straipsnis įsigalioja 2013 m. gegužės 1 d.
12.
Lietuvos Respublikos Seimas, Įstatymas
FARMACIJOS ĮSTATYMO 2, 8, 15, 19, 24, 24(1), 25, 26, 27, 29, 30, 31, 32, 33, 34, 35, 39, 40, 66, 69, 73 STRAIPSNIŲ, SEPTINTOJO SKIRSNIO PAVADINIMO, KETURIOLIKTOJO SKIRSNI […]
Šis įstatymas įsigalioja 2013 m. liepos 1 d.
Įstatymo įgyvendinimas:
1. Šio įstatymo 2 straipsnio 1 dalyje išdėstytos Lietuvos Respublikos farmacijos įstatymo (toliau – Farmacijos įstatymas) 8 straipsnio 81 dalies, 12 straipsnyje išdėstyto […]
2. Lietuvos Respublikoje įsisteigę asmenys, kurie vykdė veikliųjų medžiagų gamybą, platinimą ar importą iš trečiųjų šalių iki šio įstatymo įsigaliojimo, turi pateikti pra […]
3. Šio įstatymo 6 straipsnyje išdėstytos Farmacijos įstatymo 241 straipsnio 4, 5, 6 dalių nuostatos ir 11 straipsnio 4 dalyje išdėstytos Farmacijos įstatymo 27 straipsnio […]
4. Šio įstatymo 14 straipsnio 2 dalyje išdėstytas Farmacijos įstatymo 30 straipsnio 1 dalies reikalavimas asmenims, kurie turi muitinės prižiūrimų prekių saugojimo vietas […]
5. Lietuvos Respublikoje veiklos vietą ir kontaktinius duomenis turintys asmenys, kurie vykdė vaistinių preparatų prekybos tarpininkavimo veiklą iki šio įstatymo įsigalio […]
6. Šio įstatymo 21 straipsnyje išdėstytos Farmacijos įstatymo 35(1) straipsnio nuostatos taikomos po vienų metų nuo Europos Komisijos įgyvendinamojo akto, nurodyto Direkt […]
7. Valstybinė vaistų kontrolės tarnyba prie Lietuvos Respublikos sveikatos apsaugos ministerijos iki 2013 m. liepos 22 d. praneša Europos Komisijai informaciją apie šio į […]
8. Sveikatos apsaugos ministras ne vėliau kaip per 3 metus nuo šio straipsnio 2 dalyje nurodyto Europos Komisijos deleguotojo akto paskelbimo parengia ir patvirtina teisė […]
9. Sveikatos apsaugos ministras ne vėliau kaip per vienus metus nuo šio straipsnio 7 dalyje nurodyto Europos Komisijos įgyvendinamojo akto paskelbimo parengia ir patvirti […]
10. Sveikatos apsaugos ministras iki šio įstatymo įsigaliojimo priima šio įstatymo įgyvendinamuosius teisės aktus.
13.
Lietuvos Respublikos Seimas, Įstatymas
FARMACIJOS ĮSTATYMO 15, 56(1), 69 STRAIPSNIŲ IR PRIEDO PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2013 m. gruodžio 1 d.
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 57 straipsnio pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 2, 15, 19, 23, 24, 51, 75 straipsnių pakeitimo ir Įstatymo papildymo šeštuoju-1 skirsniu įstatymas
3.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 1, 2, 8, 9, 11, 12, 13, 14, 15, 17, 18, 20, 25, 27, 29, 33, 34, 35, 35-1, 36, 40, 48, 49, 51, 52, 53, 54, 55, 55-1, 56, […]
4.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo 2, 4, 5, 7, 35, 39, 76 straipsnių pakeitimo ir papildymo įstatymo Nr. XI-2017 8 straipsnio pakeitimo įstatymas
5.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 2, 8, 36 ir 39 straipsnių pakeitimo įstatymas
6.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 2, 8, 10, 35 straipsnių ir Įstatymo priedo pakeitimo įstatymas
7.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 2, 7 ir 35 straipsnių pakeitimo įstatymas
8.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 58, 59 straipsnių pakeitimo ir Įstatymo papildymo 59-2 straipsniu įstatymas
9.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 2, 4, 5, 7, 8, 19, 20, 21, 22, 23, 24, 24-2, 25, 26, 27, 29, 29-3, 29-4, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41 […]
10.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 2, 8, 24, 25, 29-2, 29-3 ir 33 straipsnių pakeitimo įstatymas
11.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 2 ir 35 straipsnių pakeitimo įstatymas
12.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 57 straipsnio pakeitimo įstatymas
13.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 61 ir 63 straipsnių pakeitimo įstatymas
14.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 8, 15, 17 ir 33 straipsnių pakeitimo įstatymas
15.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 2, 57 ir 59 straipsnių pakeitimo įstatymas
16.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 38 straipsnio pakeitimo įstatymas
17.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 8 straipsnio pakeitimo įstatymas
18.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 50 ir 51 straipsnių pakeitimo įstatymas
19.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 2, 8, 19, 24, 25, 26, 27, 29, 33, 61, 62, 64, 65 straipsnių ir priedo pakeitimo ir ketvirtojo skirsnio pripažinimo nete […]
20.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 2, 8, 19, 24, 25, 26, 27, 29, 33, 61, 62, 64, 65 straipsnių ir priedo pakeitimo ir ketvirtojo skirsnio pripažinimo nete […]
21.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 2, 8, 19, 33, 35, 35-1, 59-1, 68-1 straipsnių pakeitimo ir Įstatymo papildymo aštuntuoju-1 skirsniu įstatymas
22.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 2, 8, 19, 24, 25, 26, 27, 29, 33, 61, 62, 64, 65 straipsnių ir priedo pakeitimo ir ketvirtojo skirsnio pripažinimo nete […]
23.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 2, 8, 19, 33, 35, 35-1, 59-1, 68-1 straipsnių pakeitimo ir Įstatymo papildymo aštuntuoju-1 skirsniu įstatymo Nr. XIII-1 […]
24.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 2, 8, 15, 17, 27, 33, 35, 36, 39, 48, 57 straipsnių ir priedo pakeitimo ir Įstatymo papildymo 65-1 straipsniu įstatymas
25.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 10 straipsnio pakeitimo įstatymas
26.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 58 straipsnio pakeitimo įstatymas
27.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 2, 51 straipsnių pakeitimo ir Įstatymo papildymo 51-1 straipsniu įstatymas
28.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 8 straipsnio pakeitimo įstatymas
29.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 20 straipsnio pakeitimo įstatymas
30.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 57 straipsnio pakeitimo įstatymas
31.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 2 ir 8 straipsnių pakeitimo įstatymas
32.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 2 ir 8 straipsnių pakeitimo įstatymo Nr. XIII-2763 3 straipsnio pakeitimo įstatymas
33.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo 2, 4, 5, 7, 35, 39, 76 straipsnių pakeitimo ir papildymo įstatymo Nr. XI-2017 8 straipsnio pakeitimo įstatymas
34.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 8, 57 ir 59 straipsnių pakeitimo įstatymas
35.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 1, 2, 42, 75 straipsnių pakeitimo ir septynioliktojo skirsnio pripažinimo netekusiu galios įstatymas
36.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 2, 8, 57 ir 59 straipsnių pakeitimo įstatymas
37.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 2 straipsnio pakeitimo įstatymas
38.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo 2, 4, 5, 7, 35, 39, 76 straipsnių pakeitimo ir papildymo įstatymo Nr. XI-2017 5 straipsnio pakeitimo įstatymas
39.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 35 straipsnio pakeitimo įstatymas
40.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 2, 8, 11, 15, 17, 24, 28, 30, 33, 39, 55-1, 57, 59, 59-2 ir 61 straipsnių pakeitimo įstatymas
41.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 2, 8 ir 59-2 straipsnių pakeitimo įstatymas
42.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 39 straipsnio pakeitimo įstatymas
43.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 2, 9, 56 straipsnių ir priedo pakeitimo įstatymas

### c546c5e1a4ef
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2006-07-18: Lietuvos Respublikos farmacinės veiklos įstatymas
Register: the cited law is not in force since 2006-07-18.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos farmacinės veiklos įstatymas; būsena – negalioja; priimtas 1991-01-31; įsigaliojo 1991-04-01; nebegalioja nuo 2006-07-18 (https://e-tar.lt/portal/lt/legalAct/TAR.5DE7219AB40C). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos farmacijos įstatymas

### 65b397719eca
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2006-07-18: Lietuvos Respublikos farmacinės veiklos įstatymas
Register: the cited law is not in force since 2006-07-18.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos farmacinės veiklos įstatymas; būsena – negalioja; priimtas 1991-01-31; įsigaliojo 1991-04-01; nebegalioja nuo 2006-07-18 (https://e-tar.lt/portal/lt/legalAct/TAR.5DE7219AB40C). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos farmacijos įstatymas

### e5409f906aac
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2006-07-18: Lietuvos Respublikos farmacinės veiklos įstatymas
Register: the cited law is not in force since 2006-07-18.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos farmacinės veiklos įstatymas; būsena – negalioja; priimtas 1991-01-31; įsigaliojo 1991-04-01; nebegalioja nuo 2006-07-18 (https://e-tar.lt/portal/lt/legalAct/TAR.5DE7219AB40C). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos farmacijos įstatymas

---

## Lietuvos Respublikos pasipriešinimo 1940-1990 metų okupacijoms dalyvių teisinio statuso įstatymo įgyvendinimo įstatymas
Citing article, whole:
1 straipsnis. Pasiūlymai Vyriausybei
¶1 Lietuvos Respublikos Vyriausybė, atsižvelgdama į Lietuvos gyventojų genocido ir rezistencijos tyrimo centro rekomendacijas:
1) iki 1997 m. balandžio 1 d. parengia ir pateikia Seimui Karių savanorių ir laisvės kovų dalyvių teisinio statuso, Partizanų karinių laipsnių ir apdovanojimų pripažinimo tvarkos, Socialinės rūpybos ir valstybės paramos bei kompensacijų už žuvusiuosius skyrimo įstatymų projektus;
>>> 2) iki 1997 m. balandžio 1 d. parengia ir pateikia Seimui Ordinų, medalių ir kitų pasižymėjimo ženklų įstatymo pakeitimo bei Krašto apsaugos tarnybos įstatymo pakeitimo projektus;
3) iki 1997 m. liepos 1 d. parengia bei patvirtina Pasipriešinimo 1940–1990 metų okupacijoms dalyvių teisinio statuso įstatymo įgyvendinimo programą ir numato atitinkamas biudžeto lėšas.
¶2 Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
¶3 RESPUBLIKOS PREZIDENTAS ALGIRDAS BRAZAUSKAS
¶4 ______________

### ee493b4589db
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2003-01-16: Lietuvos Respublikos ordinų, medalių ir kitų pasižymėjimo ženklų įstatymas
Register: the cited law is not in force since 2003-01-16.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos ordinų, medalių ir kitų pasižymėjimo ženklų įstatymas; būsena – negalioja; priimtas 1991-09-12; įsigaliojo 1991-09-12; nebegalioja nuo 2003-01-16 (https://e-tar.lt/portal/lt/legalAct/TAR.8E4050F57F92). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos pasipriešinimo 1940-1990 metų okupacijoms dalyvių teisinio statuso įstatymo įgyvendinimo įstatymas

---

## Lietuvos Respublikos dizaino įstatymas
Citing article, whole:
50 straipsnis. Pereinamojo laikotarpio nuostatos
>>> 1. Dizainas, kuriam registruoti paraiška buvo paduota iki šio Įstatymo įsigaliojimo dienos, registruojamas pagal Lietuvos Respublikos pramoninio dizaino įstatymą.
2. Dizaino, įregistruoto iki šio Įstatymo įsigaliojimo dienos, savininko teisės ginamos pagal šio Įstatymo nuostatas.

### ff61a42e22f4
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2003-01-01: Lietuvos Respublikos pramoninio dizaino įstatymas
Register: the cited law is not in force since 2003-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos pramoninio dizaino įstatymas; būsena – negalioja; priimtas 1995-07-04; įsigaliojo 1995-09-01; nebegalioja nuo 2003-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.0BF57F35FC82). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos dizaino įstatymas

---

## Lietuvos Respublikos Europos darbo tarybų įstatymas
Citing article, whole:
3 straipsnis. Pagrindinės šio įstatymo sąvokos
1. Centrinė vadovybė – Europos Sąjungos įmonės arba Europos Sąjungos įmonių grupės kontroliuojančiosios įmonės valdymo organas. Jeigu Europos Sąjungos įmonės arba Europos Sąjungos įmonių grupės kontroliuojančiosios įmonės buveinė yra ne valstybėje narėje, centrine vadovybe laikomas jos atstovu paskirto Europos Sąjungos įmonės padalinio vadovas arba atstovu paskirtos Europos Sąjungos įmonių grupės įmonės valdymo organas, o kai toks atstovas nė vienoje valstybėje narėje nepaskirtas – valstybėje narėje veikiančio įmonės padalinio, turinčio daugiausia darbuotojų, vadovas arba valstybėje narėje buveinę turinčios Europos Sąjungos įmonių grupės įmonės, turinčios daugiausia darbuotojų, valdymo organas.
>>> 2. Darbuotojų atstovai – Europos Sąjungos įmonės ar jos padalinių, taip pat Europos Sąjungos įmonių grupės įmonių ar jų padalinių darbuotojų atstovai; Lietuvos Respublikoje buveinę turinčios Europos Sąjungos įmonės ar jos padalinio, veikiančio Lietuvos Respublikoje, taip pat Lietuvos Respublikoje buveinę turinčios Europos Sąjungos įmonių grupės įmonės darbuotojų atstovai – kaip reglamentuota Lietuvos Respublikos darbo kodekso [[19 straipsnyje]]; kitoje valstybėje buveinę turinčių Europos Sąjungos įmonės ar Europos Sąjungos įmonių grupės įmonės, taip pat kitoje valstybėje veikiančių šių įmonių padalinių darbuotojų atstovai – kaip jie apibūdinti pagal tų valstybių teisės aktus ir (arba) nusistovėjusią tvarką. Darbuotojų atstovais laikomi ir Europos darbo taryba, Europos darbo tarybos komitetas, specialusis derybų komitetas, taip pat kiti darbuotojams atstovaujantys asmenys, jeigu nesudaroma Europos darbo taryba, bet parengiama darbuotojų informavimo ir konsultavimo tvarka.
3. Europos darbo taryba – šio įstatymo nustatyta tvarka sudaryta taryba, veikianti Europos Sąjungos įmonių grupės įmonių lygmeniu arba Europos Sąjungos įmonės lygmeniu, jeigu taip nustatyta susitarime tarp specialiojo derybų komiteto ir centrinės vadovybės dėl Europos darbo tarybos sudarymo, kurios paskirtis – informuoti ir konsultuotis su Europos Sąjungos įmonės, taip pat su Europos Sąjungos įmonių grupės darbuotojais.
4. Europos darbo tarybos komitetas – iš Europos darbo tarybos narių sudarytas komitetas, kuris, vadovaudamasis centrinės vadovybės ir specialiojo derybų komiteto susitarime nustatytomis darbo tvarkos taisyklėmis, atsako už Europos darbo tarybos funkcijų atlikimą tarp Europos darbo tarybos posėdžių.
5. Įmonė – turintis teisę vykdyti ūkinę komercinę veiklą juridinis asmuo ar kita organizacija.
6. Įmonės padalinio vadovas – pagal steigimo dokumentus turintis teisę padalinio vardu veikti asmuo.
7. Įmonės valdymo organas – pagal įstatymus ar steigimo dokumentus įmonės vardu turintis teisę veikti asmuo arba asmenys.
8. Įmonių grupė – grupė, kurią sudaro kontroliuojančioji valdančioji įmonė ir kontroliuojamosios įmonės, kaip nustatyta šiame įstatyme.
9. Informavimas – informacijos (duomenų) tarpvalstybinio lygmens klausimais perdavimas Europos darbo tarybai, Europos darbo tarybos komitetui ir (arba) kitiems darbuotojų atstovams, siekiant supažindinti juos su reikalo esme ir klausimus išnagrinėti, taip, kad darbuotojų atstovai, remdamiesi pateikta informacija ir nepažeisdami centrinės vadovybės teisių ir pareigų, galėtų atlikti išsamų poveikio vertinimą ir konsultuotis su centrine vadovybe.
10. Kito lygmens vadovybė – Europos Sąjungos įmonės padalinio vadovas arba Europos Sąjungos įmonių grupės kontroliuojamosios įmonės valdymo organas.
11. Konsultavimas – pasikeitimas nuomonėmis ir dialogo tarp Europos darbo tarybos, Europos darbo tarybos komiteto ir (arba) kitų darbuotojų atstovų ir centrinės vadovybės ar kito lygmens vadovybės užmezgimas bei plėtojimas tarpvalstybinio lygmens klausimais šiame įstatyme nustatyta tvarka ir (arba) terminais, kad darbuotojų atstovai, remdamiesi pateikta informacija ir nepažeisdami centrinės vadovybės teisių ir pareigų, galėtų pareikšti nuomonę dėl konsultavimo metu aptariamų priemonių, į kurias galėtų atsižvelgti Europos Sąjungos įmonė ar Europos Sąjungos įmonių grupė.
12. Pripažintos kompetentingomis Europos profesinių sąjungų ir darbdavių organizacijos – Europos profesinių sąjungų ir Europos darbdavių organizacijos, su kuriomis Europos Komisija konsultuojasi, vadovaudamasi Sutarties dėl Europos Sąjungos veikimo 138 straipsniu.
13. Specialusis derybų komitetas – šio įstatymo nustatyta tvarka sudarytas komitetas deryboms su centrine vadovybe dėl Europos darbo tarybos sudarymo arba darbuotojų informavimo ir konsultavimo tvarkos parengimo.
14. Tarpvalstybinio lygmens klausimai – klausimai, susiję arba su visa Europos Sąjungos įmone ar Europos Sąjungos įmonių grupės įmonėmis, arba ne mažiau kaip su dviem Europos Sąjungos įmonėmis, arba su Europos Sąjungos įmonės ar Europos Sąjungos įmonių grupės įmonių padaliniais, esančiais skirtingose valstybėse narėse.
15. Valstybė narė – Europos Sąjungos valstybė narė ir Europos ekonominės erdvės valstybė.

### d7ecf75e6c58
Tool says: the reference is older than the law that has this title today.
Details: „19 straipsnyje“ → Lietuvos Respublikos darbo kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas darbo kodekso
Reference: „19 straipsnyje“ at 3 str. 2 d.
Register: the law that has this title today is in force since 2017-07-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos darbo kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas; būsena – galioja; priimtas 2016-09-14; įsigaliojo 2017-07-01; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/f6d686707e7011e6b969d7ae07280e89). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos Europos darbo tarybų įstatymas

---

## Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymas
Citing article, long: the part in question whole, the rest shortened:
22 straipsnis. Atsinaujinančių energijos išteklių naudojimas elektros energijos gamybai jūrinėje teritorijoje ir šių išteklių naudojimo skatinimas
1. Vyriausybės įgaliota institucija, atsižvelgdama į šio įstatymo 5 straipsnio 2 dalies 17 punkte nurodytą tvarkos aprašą, atlieka jūrinės teritorijos tyrimus ir kitus ve […]
1) organizuoja specialiojo teritorijų planavimo dokumento parengimą;
2) organizuoja specialiojo teritorijų planavimo dokumento strateginį pasekmių aplinkai vertinimą;
3) organizuoja planuojamos ūkinės veiklos poveikio aplinkai vertinimą;
4) organizuoja kitų veiksmų, būtinų elektros energijos gamybos iš atsinaujinančių išteklių leistinumui ir galimybėms įvertinti, atlikimą.
2. Elektros tinklų galia ir pralaidumai rezervuojami 1,4 GW leistinos generuoti galios atsinaujinančius išteklius naudojančioms elektrinėms, numatomoms plėtoti jūrinėje t […]
3. Vyriausybės įgaliota institucija organizuoja atsinaujinančius išteklius naudojančių elektrinių, numatytų Vyriausybės nutarime dėl elektrinių plėtros jūrinėje teritorij […]
4. Jūrinės teritorijos dalis (dalys) atsinaujinančius energijos išteklius naudojančių elektrinių plėtrai ir eksploatacijai naudojama (naudojamos) tik turint Valstybinės e […]
5. Leidimus plėtrai ir eksploatacijai Valstybinė energetikos reguliavimo taryba išduoda konkurso būdu. Valstybinė energetikos reguliavimo taryba patikslina leidimą plėtra […]
6. Vyriausybės nutarimai dėl elektrinių plėtros jūrinėje teritorijoje rengiami kiekvienai jūrinės teritorijos daliai, kurioje tikslinga organizuoti konkursą (konkursus) a […]
7. Elektros energijos gamyba atsinaujinančius energijos išteklius naudojančiose elektrinėse jūrinės teritorijos dalyje (dalyse), vykdoma Vyriausybės ar jos įgaliotos inst […]
8. Elektrinių jūrinės teritorijos dalyje (dalyse) statyba ir elektros energijos gamyba gali būti vykdoma bendrai su kitomis valstybėmis narėmis, kaip tai numatyta šio įst […]
9. Konkursas naudoti jūrinę teritoriją Vyriausybės nutarime dėl elektrinių plėtros jūrinėje teritorijoje nustatytose dalyse, plėtojant ne didesnės, negu šiame nutarime nu […]
10. Konkursas laikomas neįvykusiu ir naują konkurso paskelbimo datą nustato Vyriausybė, kai:
1) dalyvauti konkurse užsiregistruoja mažiau negu du dalyviai;
2) į konkurso dalyvių sąrašą įrašyti mažiau negu du konkurso dalyviai;
3) į potencialių konkurso laimėtojų sąrašą neįrašomas nė vienas konkurso dalyvis;
4) potencialiu konkurso laimėtoju laikomas konkurso dalyvis, vadovaujantis Nacionaliniam saugumui užtikrinti svarbių objektų apsaugos įstatymu, nustatomas kaip neatitinka […]
11. Konkurse turi teisę dalyvauti Lietuvos Respublikos ir užsienio fiziniai ir (ar) juridiniai asmenys ir (ar) kitos organizacijos ar jų padaliniai, ar jungtinės veiklos sutarties pagrindu veikiančios asmenų grupės, atitinkantys šias sąlygas:
1) Valstybinei energetikos reguliavimo tarybai pateikę patvirtinimą, kad:
a) konkurso dalyvis atitinka europinės ir transatlantinės integracijos kriterijus, numatytus Lietuvos Respublikos Konstitucijos 47 straipsnio 3 dalies įgyvendinimo konsti […]
b) nuosavybės teise įsigiję konkurso dalyvio akcijų, teisių, pajų ar kapitalo dalių (toliau – akcijos) fiziniai ar juridiniai asmenys arba kiti ūkio subjektai (toliau – t […]
c) asmenys, kurie nėra konkurso dalyvio tiesioginiai akcininkai, netiesioginiai akcininkai ir (ar) galutiniai naudos gavėjai ir kuriems yra perleistos balsavimo teisės ši […]
d) kiekvienas jungtinės veiklos sutarties pagrindu veikiančios asmenų grupės asmuo atitinka šio punkto a, b ir c papunkčių nuostatas;
2) Valstybinei energetikos reguliavimo tarybai pateikę patvirtinimą, kad, konkurso dalyvį pripažinus konkurso laimėtoju, laimėtojas, įgyvendindamas elektrinių plėtros jūr […]
3) Valstybinei energetikos reguliavimo tarybai pateikę Konkursų organizavimo ir leidimų išdavimo tvarkos apraše nurodytus dokumentus, patvirtinančius dalyvio atitiktį Vyr […]
4) Valstybinei energetikos reguliavimo tarybai pateikę patvirtinimą, kad įsipareigoja prisiimti atsakomybę už prisijungimą prie elektros perdavimo tinklų sausumos teritor […]
5) pasirašę Elektros energetikos įstatymo 22 straipsnio 8 dalyje nurodytą ketinimų protokolą ir pateikę Elektros energetikos įstatymo 21^1 straipsnio 1 dalyje nurodytą as […]
6) Valstybinei energetikos reguliavimo tarybai pateikę patvirtinimą, kad statys naujas elektrines ar įrengs anksčiau neeksploatuotas elektrines, kurių statybai ar įrengim […]
7) Valstybinei energetikos reguliavimo tarybai sumokėję konkurso dalyvio mokestį, kuris Valstybinės energetikos reguliavimo tarybos nustatomas įvertinus konkurso organiza […]
8) įrenginiams įsigyti nėra pasinaudoję šio įstatymo 20 straipsnio 24 dalyje nurodytais paramos šaltiniais. Ši nuostata netaikoma asmenims, dalyvaujantiems šio įstatymo 2 […]
9) nėra iškelta bankroto byla arba kreditoriai nevykdo bankroto procedūrų ne teismo tvarka;
10) nėra iškelta restruktūrizavimo byla;
11) nėra priimtas teismo, kreditorių ar juridinio asmens dalyvių sprendimas likviduoti juridinį asmenį;
12) yra vykdomi įsipareigojimai, susiję su mokesčių mokėjimu. Asmuo laikomas įvykdžiusiu įsipareigojimus, susijusius su mokesčių mokėjimu, jeigu jo neįvykdytų įsipareigoj […]
13) yra įvykdyti įsipareigojimai, susiję su viešuosius interesus atitinkančių paslaugų lėšų mokėjimu, arba suderintas šių įsipareigojimų įvykdymo grafikas;
14) yra vykdomi įsipareigojimai, susiję su socialinio draudimo įmokų mokėjimu. Asmuo laikomas įvykdžiusiu įsipareigojimus, susijusius su socialinio draudimo įmokų mokėjim […]
15) per pastaruosius 5 metus nėra įsiteisėjęs apkaltinamasis teismo nuosprendis už nusikalstamas veikas nuosavybei, turtinėms teisėms ir turtiniams interesams, intelektin […]
16) juridinio asmens vadovas ar valdymo organo narys (nariai), ūkinės bendrijos tikrasis narys (nariai) ar fizinis asmuo neturi neišnykusio ar nepanaikinto teistumo arba  […]
>>> 17) pateikę informaciją apie pagrindinius planuojamo įgyvendinti elektrinių plėtros jūrinėje bei susijusios infrastruktūros statybos jūrinėje ir sausumos teritorijose projekto etapus, planuojamus statybų ir kitų susijusių darbų įgyvendinimo tvarkaraščius, kuriuose įtvirtinti terminai negali būti ilgesni negu šio straipsnio 29 dalyje, kai konkursas organizuojamas vadovaujantis šiuo straipsniu, ar 22^1 straipsnio 9 dalyje, kai konkursas organizuojamas vadovaujantis šio įstatymo [[22^1 straipsniu]], nustatyti terminai, planuojamus finansavimo šaltinius bei kitą Vyriausybės nustatytą su elektrinių plėtros jūrinėje teritorijoje projektu susijusią informaciją bei įsipareigojimą laiku ir tinkamai laikytis pateiktų elektrinių plėtros jūrinėje bei susijusios infrastruktūros statybos jūrinėje ir sausumos teritorijose projekto įgyvendinimo terminų bei kitų teisės aktuose nustatytų įsipareigojimų;
18) pateikę Valstybinei energetikos reguliavimo tarybai patvirtinimą, kad, laimėję konkursą, įsipareigoja per ne ilgesnį kaip 3 mėnesių laikotarpį, kai konkurso laimėtoja […]
12. Šio straipsnio 11 dalies 3 punkte nurodyti ūkio subjektai, kurių finansiniais pajėgumais remiasi konkurso dalyvis, prisiima solidariąją atsakomybę už elektrinių plėtr […]
13. Vertinant tiesioginių akcininkų, netiesioginių akcininkų, galutinių naudos gavėjų ir trečiųjų asmenų akcijų ir balsavimo teisių procentinę išraišką, taikomi šie princ […]
1) netiesioginis akcininkas ir (ar) galutinis naudos gavėjas neatitinka europinės ir transatlantinės integracijos kriterijų, jo turima akcijų paketo dalis nustatoma pagal […]
2) du ar daugiau tiesioginių akcininkų, netiesioginių akcininkų ir (ar) galutinių naudos gavėjų neatitinka europinės ir transatlantinės integracijos kriterijų, o jų kiekv […]
3) tiesioginiams akcininkams, netiesioginiams akcininkams, galutiniams naudos gavėjams ir (ar) tretiesiems asmenims yra perleistos kitų tiesioginių akcininkų, netiesiogin […]
4) konkurso dalyvis, jo tiesioginiai akcininkai ir (ar) jo netiesioginiai akcininkai yra bendrovės, kurių vertybiniais popieriais prekiaujama reguliuojamoje rinkoje, vert […]
14. Šio straipsnio 11 dalies 1, 8–16 punktuose numatytus reikalavimus privalo atitikti kiekvienas jungtinės veiklos sutarties pagrindu veikiančios asmenų grupės dalyvis.
15. Valstybinė energetikos reguliavimo taryba prieš vieną mėnesį iki didžiausios galimos sandorio kainos paskelbimo dienos parengia ir viešai skelbia informaciją, reikali […]
1) vidutinį metinį elektros energijos gamybos kiekį;
2) vidutines kintamąsias ir pastoviąsias veiklos sąnaudas;
3) vidutines santykines investicijas į elektrinių įrengimą ir jų prijungimą prie elektros tinklų, įskaitant transformatorių pastotės sausumos teritorijoje plėtros sąnauda […]
4) paramos taikymo laikotarpį;
5) diskonto normą;
6) elektrinės naudingo eksploatavimo laikotarpį.
15^1. Valstybinė energetikos reguliavimo taryba nuo konkurso laimėtojo patvirtinimo dienos iki kol konkurso laimėtojui bus išduotas leidimas gaminti elektros energiją, be […]
16. Elektros energijos gamyba skatinama 15 metų laikotarpiu elektros energija prekiaujant pagal atsinaujinančių išteklių elektros energijos pirkimo–pardavimo sutartis ir  […]
1) kai kitos paros prekybos elektros energijos biržoje Lietuvos zonoje valandinė kaina yra mažesnė už sandorio kainą, viešuosius interesus atitinkančių paslaugų lėšų admi […]
2) kai kitos paros prekybos elektros energijos biržoje Lietuvos zonoje valandinė kaina yra didesnė už sandorio kainą, gamintojas viešuosius interesus atitinkančių paslaug […]
3) šios dalies 1 ir 2 punktuose nurodytos lėšos už praėjusius kalendorinius metus mokamos iki einamųjų metų vasario 15 dienos už pagamintą ir į elektros tinklus patiektą  […]
17. Vyriausybės nustatyta tvarka gamintojui viešuosius interesus atitinkančių paslaugų lėšos nemokamos už laikotarpį, kurį kitos paros prekybos elektros energijos biržoje […]
17^1. Viešuosius interesus atitinkančių paslaugų administratorius, atsižvelgdamas į Valstybinės energetikos reguliavimo tarybos vadovaujantis šio straipsnio 15^1 dalimi p […]
17^2. Per 6 mėnesius nuo šio straipsnio 16 dalyje nurodyto skatinimo laikotarpio pabaigos Valstybinė energetikos reguliavimo taryba įvertina konkurso laimėtojui išmokėtą  […]
18. Konkurso dalyviai kartu su Konkursų organizavimo ir leidimų išdavimo tvarkos apraše nurodytais dokumentais privalo pateikti pasiūlymus dėl pageidaujamos sandorio kain […]
1) kai mažiausia pageidaujama metinė potencialaus skatinimo apimtis yra didesnė už nulį, potencialiu konkurso laimėtoju pripažįstamas konkurso dalyvis, pasiūlęs mažiausią […]
2) kai mažiausia pageidaujama metinė potencialaus skatinimo apimtis yra lygi nuliui, potencialiu konkurso laimėtoju pripažįstamas konkurso dalyvis, nurodęs didžiausią vys […]
19. Valstybinė energetikos reguliavimo taryba ne vėliau kaip per 5 darbo dienas nuo potencialaus konkurso laimėtojo nustatymo dienos inicijuoja jo patikrą dėl atitikties  […]
20. Konkurso laimėtojas įrengia, eksploatuoja, nuosavybės teise valdo infrastruktūrą, reikalingą atsinaujinančius išteklius naudojančioms elektrinėms prijungti prie elekt […]
21. Konkurso laimėtojas per 4 mėnesius nuo jo paskelbimo konkurso laimėtoju dienos privalo Valstybinei energetikos reguliavimo tarybai pateikti prašymą gauti leidimą plėt […]
22. Konkurso laimėtojo inžineriniams tinklams įrengti ir eksploatuoti reikalingais servitutais, suprojektuotais teritorijų planavimo dokumento (dokumentų), skirto (skirtų […]
23. Jeigu teritorijų planavimo dokumento (dokumentų), skirto (skirtų) atsinaujinančius energijos išteklius naudojančioms elektrinėms, planuojamoms plėtoti jūrinės teritor […]
24. Vyriausybės įgaliota institucija savo interneto svetainėje šio straipsnio 1 ir 3 dalyse numatytų veiksmų atlikimo išlaidas viešai paskelbia per 5 kalendorines dienas  […]
25. Atsiradus papildomų elektros energijos gamybos pajėgumų plėtros poreikiui, Vyriausybės įgaliota institucija įvertina jų įrengimo tikslingumą ir prireikus peržiūri ar  […]
26. Leidimai plėtrai ir eksploatacijai šio įstatymo nustatyta tvarka ir sąlygomis išduodami fiziniams asmenims arba Lietuvos Respublikoje įsteigtiems juridiniams asmenims […]
27. Konkurso laimėtojo laidavimas, pateiktas pagal šio straipsnio 26 dalį, galioja tol, kol galioja išduotas leidimas plėtrai ir eksploatacijai. Panaikinus leidimą plėtra […]
28. Konkurso laimėtojo atitikties šio straipsnio 26 dalyje nurodytiems reikalavimams įvertinimo tvarka ir įspėjimo apie leidimo plėtrai ir eksploatacijai galiojimo sustab […]
29. Asmuo, gavęs leidimą plėtrai ir eksploatacijai, neturi teisės įgalioti kitų asmenų verstis šiame leidime nurodyta veikla arba perduoti jiems šios teisės pagal sutartį […]
1) per 4 metus nuo leidimo plėtrai ir eksploatacijai gavimo dienos gauti statybą leidžiantį dokumentą, išskyrus atvejus, kai šį terminą įvykdyti vėluojama dėl valstybės,  […]
2) per 4 metus nuo leidimo plėtrai ir eksploatacijai gavimo dienos su perdavimo sistemos operatoriumi pasirašyti atsinaujinančius išteklius naudojančių elektrinių prijung […]
3) per 8 metus nuo leidimo plėtrai ir eksploatacijai gavimo dienos gauti leidimą gaminti elektros energiją ketinimų protokole nurodytai elektrinės leistinai generuoti gal […]
4) nedidinti leidime plėtrai ir eksploatacijai numatytos leistinos generuoti galios, nemažinti leidime plėtrai ir eksploatacijai numatytos įrengtosios galios ir neplėsti  […]
5) laiku ir tinkamai vykdyti pagal šio straipsnio 11 dalies 2 ir 17 punktus prisiimtus įsipareigojimus;
6) veiklai, vykdomai pagal leidimą plėtrai ir eksploatacijai, naudoti Lietuvos Respublikos uostus tais atvejais, kai tai yra ekonomiškai pagrįsta ir kai uosto valdytojas  […]
7) Vyriausybės nustatyta tvarka ir terminais subjektui, nurodytam Energetikos įstatymo 13^1 straipsnyje, teikti ataskaitas apie elektrinių plėtros jūrinėje teritorijoje p […]
30. Už leidimų plėtrai ir eksploatacijai reguliuojamos veiklos sąlygų pažeidimus Valstybinė energetikos reguliavimo taryba įspėja šio leidimo turėtoją apie galimą leidimo […]
31. Leidimo plėtrai ir eksploatacijai galiojimą Valstybinė energetikos reguliavimo taryba sustabdo, jeigu:
1) išdavus leidimą plėtrai ir eksploatacijai leidimo galiojimo laikotarpiu paaiškėja, kad konkursui pateiktuose dokumentuose pateikti netikslūs duomenys arba duomenys tur […]
2) leidimo plėtrai ir eksploatacijai turėtojas pažeidė šio straipsnio 29 dalies 3 ir 4 punktuose, kai konkursas organizuotas vadovaujantis šiuo straipsniu, ar šio įstatym […]
3) leidimo plėtrai ir eksploatacijai turėtojas ilgiau negu vienus metus nevykdo įsipareigojimų, susijusių su mokesčių, įskaitant socialinio draudimo įmokas, taip pat, kai […]
4) leidimo plėtrai ir eksploatacijai turėtojas leidimo galiojimo laikotarpiu neatitinka šio straipsnio 26 dalyje nurodyto reikalavimo dėl atitikties europinės ir transatl […]
32. Kai leidimo plėtrai ir eksploatacijai turėtojas per Valstybinės energetikos reguliavimo tarybos nustatytą laikotarpį pateikia dokumentus, įrodančius, kad šio straipsn […]
33. Leidimo plėtrai ir eksploatacijai galiojimą Valstybinė energetikos reguliavimo taryba panaikina, jeigu:
1) leidimo plėtrai ir eksploatacijai turėtojas, kurio leidimo galiojimas jau buvo sustabdytas, pakartotinai per 12 mėnesių nuo šio leidimo galiojimo sustabdymo dienos paž […]
2) leidimo plėtrai ir eksploatacijai turėtojas, kurio leidimo galiojimas sustabdytas šio straipsnio 31 dalies 1 punkte nurodytu pagrindu, per pažeidimams pašalinti nustat […]
3) leidimo plėtrai ir eksploatacijai turėtojas, kurio leidimo galiojimas sustabdytas šio straipsnio 31 dalies 2, 3 ar 4 punkte nurodytais pagrindais, per pažeidimams paša […]
4) leidimo plėtrai ir eksploatacijai turėtojas, kurio leidimo galiojimas sustabdytas, vykdo leidime nurodytą veiklą;
5) leidimą plėtrai ir eksploatacijai turintis juridinis asmuo pasibaigė jį likvidavus ar reorganizavus;
6) fizinis asmuo, turėjęs leidimą plėtrai ir eksploatacijai, miršta;
7) leidimo plėtrai ir eksploatacijai turėtojas Valstybinei energetikos reguliavimo tarybai pateikia prašymą panaikinti leidimo plėtrai ir eksploatacijai galiojimą.
34. Valstybinė energetikos reguliavimo taryba prižiūri, kaip laikomasi leidime plėtrai ir eksploatacijai nustatytų reguliuojamos veiklos sąlygų.
35. Šiame straipsnyje nurodyto konkurso dalyvis, pasiūlęs didesnį už nulį vystymo mokestį ir pagal šio straipsnio 19 dalį pripažintas konkurso laimėtoju, ne vėliau kaip p […]
36. Šio įstatymo 22^1 straipsnyje nurodyto konkurso dalyvis, pagal šio straipsnio 19 dalį pripažintas konkurso laimėtoju, per 60 kalendorinių dienų nuo paskelbimo konkurs […]
37. Kai perdavimo sistemos operatorius Elektros energetikos įstatymo 21^1 straipsnyje nustatyta tvarka ir sąlygomis pasinaudoja konkurso dalyvio pateiktu prievolių įvykdy […]
38. Leidimo plėtrai ir eksploatacijai turėtojas Vyriausybės nustatyta tvarka į atskirą valstybės iždo sąskaitą lėšas perveda šiais atvejais:
1) kai nesilaiko pagal šio straipsnio 11 dalies 2 punktą prisiimtų veiklos sąlygų ir įsipareigojimų, išskyrus atvejus, kai prisiimtas veiklos sąlygas ir įsipareigojimus į […]
2) kai nesilaiko šio straipsnio 29 dalies 1 ir (ar) 2 punktuose, kai konkursas organizuotas vadovaujantis šiuo straipsniu, ar šio įstatymo 22^1 straipsnio 9 dalies 1 ir ( […]
3) kai nesilaiko šio straipsnio 29 dalies 7 punkte nustatytų veiklos sąlygų ir neteikia ataskaitų apie elektrinių plėtros jūrinėje teritorijoje projekto įgyvendinimo eigą […]
4) kai vykdant šio straipsnio 11 dalies 2 punkte nustatytus reikalavimus konkurso laimėtojas yra įpareigojamas pervesti lėšas į valstybės iždo sąskaitą.
39. Pagal šio straipsnio 35–38 dalis gautos lėšos yra kaupiamos atskiroje valstybės iždo sąskaitoje, kuri skelbiama Energetikos ministerijos interneto svetainėje, ir Vyri […]
40. Elektros energija, pagaminta iš atsinaujinančių išteklių, taip pat elektros energija, pagaminta elektrinėse jų technologinių bandymų metu, kai elektrinė yra prijungta […]
41. Teritorijų, reikalingų prijungti atsinaujinančius energijos išteklius naudojančias elektrines, planuojamas plėtoti jūrinės teritorijos dalyje (dalyse), prie elektros  […]

### 52bd1a922c0e
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 22 str. 11 d. 17 p. siunčia į 22^1 str., o 22^1 str. 7 d. 2 p. ( atsinaujinančių išteklių energetikos įstatymas) siunčia atgal į 22 str. 11 d.
Reference: „22^1 straipsniu“ at 22 str. 11 d. 17 p.
The other provision (22^1 str. 7 d. 2 p.): 2) po kvalifikacijos tikrinimo etapo lieka mažiau kaip du konkurso dalyviai, atitinkantys šio įstatymo 22 straipsnio 11 dalyje nustatytas sąlygas;
Adopted / register number of the citing law: Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymas

---

## Lietuvos Respublikos akcinių bendrovių įstatymas
Citing article, long: the part in question whole, the rest shortened:
78 straipsnis. Baigiamosios nuostatos
>>> 1. Šio Įstatymo 16 straipsnio 1 dalies 6 punkto, 20 straipsnio 1 dalies 6 punkto, 22 straipsnio 3 ir 4 dalių, [[26^1, 26^2 straipsnių]], 28 straipsnio 1 dalies 14 punkto, 30^2, 30^3 straipsnių, 32 straipsnio 1 dalies 10 punkto, 34 straipsnio 1 dalies 4 punkto, 2^1, 3^1 ir 9^2 dalių, 37 straipsnio 12 dalies 5, 6 ir 7 punktų, 37^3 straipsnio nuostatos netaikomos Kolektyvinio investavimo subjektų įstatyme nurodytiems kolektyvinio investavimo subjektams, išskyrus uždaro tipo kolektyvinio investavimo subjektus. Šio Įstatymo 19 straipsnio 2 dalyje nustatytas reikalavimas sudaryti kolegialų organą, atliekantį priežiūros funkcijas, netaikomas Kolektyvinio investavimo subjektų įstatyme nurodytoms investicinėms bendrovėms, kurių teisinė forma yra akcinė bendrovė, kurios akcijomis leista prekiauti reguliuojamoje rinkoje.
2. Jeigu akcinės bendrovės išleidžiamų perleidžiamųjų vertybinių popierių ar uždarosios akcinės bendrovės obligacijų bendra pardavimo vertė yra 1 milijonas eurų ir didesn […]
3. Reguliuojamos rinkos operatorius, administruojantis reguliuojamą rinką, reguliuojamos rinkos operatoriai, administruojantys daugiašales prekybos sistemas, taip pat fin […]
4. Bendrovė, išleidusi daugiabalses akcijas ir ketinanti savo akcijas įtraukti į prekybą reguliuojamoje rinkoje, mažų ir vidutinių įmonių augimo rinkoje ar daugiašalėje p […]
1) bendrovės išleistų visų akcijų skaičių ir nurodyti akcijų, įskaitant į prekybą neįtraukiamas akcijas, klases. Taip pat turi būti nurodytos kiekvienos akcijų klasės sut […]
2) akcijų perleidimo apribojimus, taip pat bendrovei žinomus akcininkų tarpusavio susitarimus, galinčius lemti tokius apribojimus;
3) akcijų suteikiamų teisių apribojimus, taip pat bendrovei žinomus akcininkų tarpusavio susitarimus, galinčius lemti tokius apribojimus;
4) bendrovei žinomus akcininkus, kuriems priklausančios daugiabalsės akcijos suteikia daugiau kaip 5 procentus balsų visuotiniame akcininkų susirinkime, ir fizinius ar ju […]
5. Pasikeitus šio straipsnio 4 dalyje nurodytai informacijai, kuri buvo pateikta prospekte, Europos Sąjungos augimo prospekte arba informaciniame dokumente, bendrovė, kur […]
6. Finansų maklerio įmonės ir reguliuojamos rinkos operatoriai, valdantys daugiašales prekybos sistemas, privalo laikytis pagal Direktyvos (ES) 2024/2810 5 straipsnio 5 d […]
7. Uždarosios akcinės bendrovės, įsteigtos iki 2014 m. sausio 1 d., kuriose yra daugiau negu vienas akcininkas ir kurių akcininkai ar duomenys apie juos nesikeitė nuo 201 […]
8. Šio Įstatymo nuostatos dėl dividendų už trumpesnį negu finansiniai metai laikotarpį skyrimo netaikomos bankams, kitoms kredito ir finansų įstaigoms, elektroninių pinig […]
9. Jeigu bendrovės steigimo sutartis ar steigimo aktas sudaryti iki 2014 m. gruodžio 31 d., tačiau bendrovei įregistruoti juridinių asmenų registre reikalingus dokumentus […]
10. Jeigu visuotinio akcininkų susirinkimo sprendimas pakeisti bendrovės įstatus priimtas iki 2014 m. gruodžio 31 d., tačiau pakeisti įstatai juridinių asmenų registro tv […]
11. Bendrovių, įsteigtų iki 2014 m. gruodžio 31 d., įstatų keitimą, kai jie keičiami dėl įstatuose nurodyto įstatinio kapitalo dydžio ir akcijų nominalios vertės išraiško […]
12. Nuo 2015 m. sausio 1 d. juridinių asmenų registrui pateikiamuose bendrovių įstatuose įstatinio kapitalo dydis ir akcijų nominali vertė turi būti nurodyti eurais euro  […]
13. Šiame straipsnyje vartojamos sąvokos suprantamos taip, kaip apibrėžiamos Finansinių priemonių rinkų įstatyme, Vertybinių popierių įstatyme.

Cited law (Lietuvos Respublikos akcinių bendrovių įstatymas): there is no heading „26^1 straipsnis“ in the law today.
Straipsnio „26^1 straipsnis“ antraštės puslapyje NĖRA. Gretimi rasti straipsniai: 25, 26, 27 (iš viso antraščių: 95).

### 9a97a077b090
Tool says: the cited place does not exist in the same law.
Details: „26^1, 26^2 straipsnių“ → Lietuvos Respublikos akcinių bendrovių įstatymas 26^1
Reference: „26^1, 26^2 straipsnių“ at 78 str. 1 d.
COMPLETE list of the article numbers printed on the official page of the cited law (95), read to the end; 26^1 is not among them: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 16^1, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 30^1, 30^2, 30^3, 31, 32, 33, 34, 35, 36, 37, 37^1, 37^2, 38, 39, 40, 41, 41^1, 42, 42^1, 43, 44, 45, 45^2, 46, 46^1, 47, 47^1, 47^2, 48, 49, 50, 51, 52, 53, 53^1, 54, 55, 56, 57, 58, 59, 60, 60^1, 61, 62, 63, 64, 65, 65^1, 66, 67, 68, 69, 70, 70^1, 71, 72, 73, 74, 75, 76, 77, 78, 79
Article 16 of the same law, named earlier in the sentence:
16 straipsnis. Neturtinės akcininkų teisės
1. Akcininkai turi šias neturtines teises:
1) dalyvauti visuotiniuose akcininkų susirinkimuose;
2) iš anksto pateikti bendrovei klausimų, susijusių su visuotinių akcininkų susirinkimų darbotvarkės klausimais;
3) pagal akcijų suteikiamas teises balsuoti visuotiniuose akcininkų susirinkimuose;
4) gauti šio Įstatymo 18 straipsnio 1 dalyje nurodytą informaciją apie bendrovę;
5) kreiptis į teismą su ieškiniu, prašydami atlyginti bendrovei žalą, kuri susidarė dėl bendrovės vadovo ir valdybos narių pareigų, nustatytų šiame ir kituose įstatymuose, taip pat bendrovės įstatuose, nevykdymo ar netinkamo vykdymo, taip pat kitais įstatymų nustatytais atvejais;
6) gauti Finansinių priemonių rinkų įstatymo 89 straipsnio 6 dalyje nurodytą informaciją apie akcinę bendrovę, kurios akcijomis leista prekiauti reguliuojamoje rinkoje;
7) kitas šio ir kitų įstatymų nustatytas neturtines teises.
2. Bendrovės įstatuose gali būti nustatytos ir kitos neturtinės teisės.
3. Teisė balsuoti visuotiniuose akcininkų susirinkimuose gali būti uždrausta ar apribota šio ir kitų įstatymų nustatytais atvejais, taip pat kai ginčijama nuosavybės teisė į akciją ir teismas taiko laikinąsias apsaugos priemones, kuriomis apribota akcininko teisė balsuoti visuotiniuose akcininkų susirinkimuose.
Adopted / register number of the citing law: Lietuvos Respublikos akcinių bendrovių įstatymas

---

## Lietuvos Respublikos įstatymas dėl darbuotojų dalyvavimo priimant sprendimus Europos kooperatinėse bendrovėse
Citing article, whole:
23 straipsnis. Europos kooperatinės bendrovės darbo tarybos sudėtis ir sudarymas
1. Europos kooperatinės bendrovės darbo tarybos sudėčiai mutatis mutandis taikomos šio įstatymo 10 straipsnio 2 ir 5 dalių nuostatos.
2. Įsteigus Europos kooperatinę bendrovę, centrinė vadovybė ne vėliau kaip per 30 dienų privalo raštu informuoti darbuotojų atstovus bendrovėse ar padaliniuose, o kai jų nėra, – informuoti darbuotojus darbuotojų kolektyvo susirinkimuose ir (ar) kitomis bendrovėse ar padaliniuose įprastomis informavimo priemonėmis apie:
l)bendrą darbuotojų skaičių Europos kooperatinėje bendrovėje, darbuotojų skaičių kiekvienoje jos kontroliuojamojoje bendrovėje ir kiekviename Europos kooperatinės bendrovės padalinyje, taip pat bendrą darbuotojų skaičių kiekvienoje valstybėje narėje;
2) šio įstatymo 33 straipsnio nustatyta tvarka apskaičiuotą vietų skaičių, tenkantį kiekvienos bendrovės ir padalinio darbuotojų skiriamiems (renkamiems) nariams, taip pat jų paskirstymą pagal atskiras valstybes nares.
3. Jei Europos kooperatinės bendrovės, jos kontroliuojamosios bendrovės buveinė yra Lietuvos Respublikoje arba Lietuvos Respublikoje veikia Europos kooperatinės bendrovės arba jos kontroliuojamosios bendrovės padalinys, Europos kooperatinės bendrovės darbo tarybos narį (narius) iš Lietuvos Respublikos skiria atitinkamai tos bendrovės ar to padalinio darbuotojų atstovai. Jei Lietuvos Respublikoje buveinę turi kelios kontroliuojamosios bendrovės ir (ar) veikia vienas ar keli padaliniai, Europos kooperatinės bendrovės darbo tarybos narys (nariai) skiriamas visų tų bendrovių ir (ar) padalinių darbuotojų atstovų bendru sutarimu.
4. Jei Lietuvos Respublikoje buveinę turinčios Europos kooperatinės bendrovės, jos kontroliuojamosios bendrovės ar Lietuvos Respublikoje veikiančio susijusio Europos kooperatinės bendrovės arba jos kontroliuojamosios bendrovės padalinio darbuotojų atstovai per 30 dienų nuo šio straipsnio 2 dalyje numatytos informacijos pateikimo nepaskiria Europos kooperatinės bendrovės darbo tarybos nario (narių), šis narys (nariai) renkamas slaptu balsavimu visuotiniame darbuotojų kolektyvo susirinkime, o jį sušaukti gali bet kuris darbuotojų atstovas. Ta pati tvarka taikoma ir tada, jei toje bendrovėje ar padalinyje nėra darbuotojų atstovų. Šiuo atveju darbuotojų kolektyvo susirinkimą privalo sušaukti bendrovės administravimo ar valdymo organas arba susijusio padalinio vadovas.
5. Jei Lietuvos Respublikoje buveinę turi kelios bendrovės, kontroliuojamosios bendrovės ir (ar) joje veikia vienas ar keli susiję padaliniai ir šių bendrovių ir (ar) padalinių darbuotojų atstovai per 30 dienų nuo šio straipsnio 2 dalyje numatytos informacijos pateikimo nepaskyrė Europos kooperatinės bendrovės darbo tarybos nario (narių) iš Lietuvos Respublikos arba bent vienoje Lietuvos Respublikoje buveinę turinčioje Europos kooperatinėje bendrovėje ar bent vienoje Lietuvos Respublikoje buveinę turinčioje kontroliuojamojoje bendrovėje, ar bent viename Lietuvos Respublikoje veikiančiame Europos kooperatinės bendrovės susijusiame padalinyje ar jos kontroliuojamosios bendrovės padalinyje nėra darbuotojų atstovų, toks narys (nariai) renkamas slaptu balsavimu bendroje Europos kooperatinės bendrovės, jos kontroliuojamųjų bendrovių, juridinių asmenų ir (ar) padalinių darbuotojų delegatų konferencijoje. Joje kiekvienai dešimčiai bendrovės ar padalinio darbuotojų atstovauja vienas delegatas. Jeigu Europos kooperatinės bendrovės, jos kontroliuojamosios bendrovės, juridinio asmens ar padalinio darbuotojų yra mažiau nei dešimt, jiems taip pat atstovauja vienas delegatas. Konferenciją turi sušaukti atitinkamai tos bendrovės ar to padalinio, kuriame dirba daugiausia darbuotojų, administravimo ar valdymo organas arba padalinio vadovas.
>>> 6. Visuotiniam darbuotojų kolektyvo susirinkimui ir bendrai Europos kooperatinės bendrovės, jos kontroliuojamųjų bendrovių ir (ar) padalinių darbuotojų delegatų konferencijai mutatis mutandis taikomos Lietuvos Respublikos darbo kodekso [[62 straipsnio 5 dalies]] nuostatos.
7. Kito lygmens vadovybė privalo suteikti techninę pagalbą, numatytą šio įstatymo 13 straipsnio 3 dalyje, organizuojant visuotinį darbuotojų kolektyvo susirinkimą ar bendrą Europos kooperatinės bendrovės, jos kontroliuojamųjų bendrovių ir (ar) padalinių darbuotojų delegatų konferenciją.
8. Šiame straipsnyje nustatyta tvarka taikoma ir keičiant Europos kooperatinės bendrovės darbo tarybos narius.
9. Kitose valstybėse narėse buveinę turinčių kontroliuojamųjų bendrovių ar jose veikiančių Europos kooperatinės bendrovės padalinių arba jos kontroliuojamųjų bendrovių padalinių darbuotojams atstovaujantys Europos kooperatinės bendrovės darbo tarybos nariai yra skiriami (renkami) pagal tų valstybių narių teisės aktus ir (ar) nusistovėjusią tvarką.
10. Kai Europos kooperatinės bendrovės buveinė yra kitoje valstybėje narėje, skiriant (renkant) darbuotojų atstovus į Europos kooperatinės bendrovės darbo tarybą, mutatis mutandis taikomos šio straipsnio 3–9 dalių nuostatos.
11. Jei dėl Europos kooperatinės bendrovės struktūros ir darbuotojų skaičiaus valstybėse narėse ar kontroliuojamosiose bendrovėse, padaliniuose ar kontroliuojamųjų bendrovių padaliniuose pasikeitimų būtina padidinti Europos kooperatinės bendrovės darbo tarybos narių skaičių, Europos kooperatinės bendrovės darbo taryba, atsižvelgdama į centrinės vadovybės nuomonę, sprendžia dėl papildomo Europos kooperatinės bendrovės darbo tarybos nario skyrimo (rinkimo). Priėmusi tokį sprendimą, Europos kooperatinės bendrovės darbo taryba kreipiasi į centrinę vadovybę su prašymu inicijuoti naujo Europos kooperatinės bendrovės darbo tarybos nario (narių) skyrimo (rinkimo) procedūrą pagal šio įstatymo nuostatas.

### 489789a1cf21
Tool says: the reference is older than the law that has this title today.
Details: „62 straipsnio 5 dalies“ → Lietuvos Respublikos darbo kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas darbo kodekso
Reference: „62 straipsnio 5 dalies“ at 23 str. 6 d.
Register: the law that has this title today is in force since 2017-07-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos darbo kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas; būsena – galioja; priimtas 2016-09-14; įsigaliojo 2017-07-01; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/f6d686707e7011e6b969d7ae07280e89). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl darbuotojų dalyvavimo priimant sprendimus Europos kooperatinėse bendrovėse

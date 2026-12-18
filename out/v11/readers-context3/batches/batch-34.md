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

## Lietuvos Respublikos pelno mokesčio įstatymas
Citing article, long: the part in question whole, the rest shortened:
60 straipsnis. Netenkantys galios teisės aktai
Nuo 2003 m. sausio 1 d. netenka galios:
>>> 1) Lietuvos Respublikos juridinių asmenų pelno mokesčio įstatymas (Žin., 1990, Nr. 24-601, Nr. 30-715; 1991, Nr. 16-426, Nr. 20-520; 1992, Nr. 6-110; 1993, Nr. 16-404, Nr. 30-682, Nr. 70-1306; 1994, Nr. 15-251, Nr. 55-1052, Nr. 100-1999; 1995, Nr. 34-813; 1996, Nr. 1-3, Nr. 35-862, Nr. 46-1105, Nr. 62-1463, Nr. 66-1577, Nr. 71-1715, Nr. 73-1746; 1997, Nr. 28-661, Nr. 61-1442, Nr. 63-1473, Nr. 69-1745; 1998, Nr. 68-1977; 1999, Nr. 33-948, Nr. 55-1771, Nr. 64-2072, Nr. 98-2812, Nr. 113-3291; 2000, Nr. 36-988, Nr. 45-1291, Nr. 61-1819, Nr. 64-1912; 2001, Nr. 45-1572, Nr. 56-1979, Nr. 62-2235);
2) Lietuvos Respublikos žemės ūkio produkciją gaminančių ir paslaugas žemės ūkiui teikiančių įmonių atleidimo nuo juridinių asmenų pelno mokesčio įstatymas (Žin., 1997, N […]
3) Lietuvos Respublikos žemės ūkio produkciją gaminančių ir paslaugas žemės ūkiui teikiančių ūkinių bendrijų ir individualių (personalinių) įmonių atleidimo nuo fizinių a […]
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS VALDAS ADAMKUS
Lietuvos Respublikos
2001 m. gruodžio 20 d.
įstatymo Nr. IX-675
1 priedėlis
ILGALAIKIO TURTO NUSIDĖVĖJIMO ARBA AMORTIZACIJOS NORMATYVAI (METAIS)
Ilgalaikio turto grupė
Metodas
Normatyvas metais
Normatyvas metais, jei turtas yra skirtas naudoti ir naudojamas mokslinių tyrimų ir eksperimentinės plėtros veikloje
MATERIALUSIS TURTAS
Veiklai naudojami nauji pastatai ir pastatų, įtrauktų į Lietuvos Respublikos nekilnojamųjų kultūros vertybių registrą, rekonstravimas, jei pastatai pastatyti arba rekonst […]
tiesinis arba dvigubo balanso
8
8
Gyvenamieji namai
tiesinis
20
20
Kiti anksčiau neišvardyti pastatai
tiesinis
15
15
Mašinos ir įrengimai
tiesinis arba dvigubo balanso
5
2 (išskyrus taikant dvigubo balanso metodą)
Įrenginiai (statiniai, gręžiniai ir kt.)
tiesinis
8
2
Elektros perdavimo ir ryšių įtaisai (išskyrus kompiuterių tinklus)
tiesinis
8
8
Geležinkelio riedmenys (šilumvežiai, vagonai, cisternos), laivai
tiesinis
8
8
Vamzdynai, lėktuvai, ginklai
tiesinis
15
15
Baldai, išskyrus naudojamus viešbučių veiklai
tiesinis
6
6
Inventorius, baldai, naudojami viešbučių veiklai
tiesinis arba dvigubo balanso
6
6
Kompiuterinė technika ir ryšių priemonės (kompiuteriai, jų tinklai ir įranga)
tiesinis arba dvigubo balanso
3
2 (išskyrus taikant dvigubo balanso metodą)
Lengvieji automobiliai:
1) naudojami trumpalaikės automobilių nuomos
veiklai, vairavimo mokymo paslaugoms ar transporto paslaugoms teikti – ne senesni kaip
5 metų
tiesinis arba dvigubo balanso
4
4
2) kiti lengvieji automobiliai – ne senesni kaip 5 metų
tiesinis
6
6
3) kiti lengvieji automobiliai
tiesinis
10
10
Krovininiai automobiliai, priekabos ir puspriekabės, autobusai – ne senesni kaip 5 metų
tiesinis arba dvigubo balanso
4
4
Kiti krovininiai automobiliai, priekabos ir puspriekabės, autobusai
tiesinis
4
4
Kitas anksčiau neišvardytas materialusis turtas
tiesinis arba produkcijos
4 (išskyrus taikant produkcijos metodą)
2 (išskyrus taikant produkcijos metodą)
NEMATERIALUSIS TURTAS
Programinė įranga
tiesinis arba dvigubo balanso
3
2 (išskyrus taikant dvigubo balanso metodą)
Įsigytos teisės
tiesinis arba dvigubo balanso
3
2 (išskyrus taikant dvigubo balanso metodą)
Kitas nematerialusis turtas
tiesinis
4
2
PRESTIŽO VERTĖ
Prestižo vertė
tiesinis
15
15
Priedėlio pakeitimai:
Lietuvos Respublikos
2001m. gruodžio 20 d.
įstatymo Nr. IX-675
2 priedėlis
2 priedėlis neteko galios nuo 2004-09-02:
Lietuvos Respublikos
pelno mokesčio įstatymo
3 priedėlis
ĮGYVENDINAMI EUROPOS SĄJUNGOS TEISĖS AKTAI
1. 1985 m. liepos 25 d. Tarybos reglamentas (EEB) Nr. 2137/85 dėl Europos ekonominių interesų grupių (EEIG).
2. 1990 m. liepos 23 d. Tarybos direktyva 90/435/EEB dėl bendrosios mokesčių sistemos, taikomos įvairių valstybių narių patronuojančioms ir dukterinėms bendrovėms.
3. 1990 m. liepos 23 d. Tarybos direktyva 90/434/EEB dėl bendros mokesčių sistemos, taikomos įvairių valstybių narių įmonių jungimui, skaidymui, turto perleidimui ir keit […]
4. Belgijos Karalystės, Danijos Karalystės, Vokietijos Federacinės Respublikos, Graikijos Respublikos, Ispanijos Karalystės, Prancūzijos Respublikos, Airijos, Italijos Re […]
5. 2003 m. birželio 3 d. Tarybos direktyva 2003/49/EB dėl bendros apmokestinimo sistemos, taikomos palūkanų ir autorinių atlyginimų mokėjimams tarp skirtingų valstybių na […]
6. 2003 m. gruodžio 22 d. Tarybos direktyva 2003/123/EB, iš dalies keičianti Direktyvą 90/435/EEB dėl bendrosios mokesčių sistemos, taikomos įvairių valstybių narių patro […]
7. 2004 m. balandžio 26 d. Tarybos direktyva 2004/66/EB, adaptuojanti Europos Parlamento ir Tarybos direktyvas 1999/45/EB, 2002/83/EB, 2003/37/EB ir 2003/59/EB ir Tarybos […]
8. 2004 m. balandžio 29 d. Tarybos direktyva 2004/76/EB, iš dalies keičianti Direktyvą 2003/49/EB dėl galimybės tam tikroms valstybėms narėms nustatyti pereinamuosius lai […]
9. 2005 m. vasario 17 d. Tarybos direktyva 2005/19/EB, iš dalies keičianti Direktyvą 90/434/EEB dėl bendros mokesčių sistemos, taikomos įvairių valstybių narių įmonių jun […]
10. 2006 m. lapkričio 20 d. Tarybos direktyva 2006/98/EB dėl Bulgarijos ir Rumunijos stojimo, adaptuojanti tam tikras direktyvas mokesčių srityje (OL 2006 L 363, p. 129).
11. 2013 m. gegužės 13 d. Tarybos direktyva 2013/13/ES, kuria dėl Kroatijos Respublikos stojimo adaptuojamos tam tikros mokesčių srities direktyvos (OL 2013 L 141, p. 30) […]
12. 2014 m. liepos 8 d. Tarybos direktyva 2014/86/ES, kuria iš dalies keičiama Direktyva 2011/96/ES dėl bendrosios mokesčių sistemos, taikomos įvairių valstybių narių pat […]
13. 2015 m. sausio 27 d. Tarybos direktyva (ES) 2015/121, kuria iš dalies keičiama Direktyva 2011/96/ES dėl bendrosios mokesčių sistemos, taikomos įvairių valstybių narių […]
14. 2016 m. liepos 12 d. Tarybos direktyva (ES) 2016/1164, kuria nustatomos kovos su mokesčių vengimo praktika, tiesiogiai veikiančia vidaus rinkos veikimą, taisyklės (OL […]
Įstatymas papildytas priedėliu:
Priedėlio pakeitimai:
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 3 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šis Įstatymas įsigalioja nuo 2002 m. liepos 1 d.
2.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 33, 58, 59 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šio Įstatymo 1 straipsnis įsigalioja nuo 2003 m. sausio 1 d.
3.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 11 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šio Įstatymo 1 straipsnio nuostata taikoma apskaičiuojant pelno mokestį už 2002 metų mokestinį laikotarpį.
4.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 2, 4, 5, 12, 13, 18, 19, 20, 27, 31, 33, 35, 38, 41, 55, 57, 58, 59 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šio Įstatymo 3, 5, 6, 7, 8, 10, 13, 14, 16 straipsnių ir 17 straipsnio 2 ir 3 dalių nuostatos taikomos apskaičiuojant 2002 metais prasidėjusio ir vėlesnių mokestinių laik […]
Šio Įstatymo 17 straipsnio 1 dalies nuostatos taikomos apskaičiuojant 2002 metais prasidėjusio mokestinio laikotarpio apmokestinamąjį pelną.
Šio Įstatymo 1 straipsnio 1 dalies, 4 straipsnio 2 dalies, 9, 11, 12 ir 15 straipsnių nuostatos taikomos apskaičiuojant 2003 metais prasidėjusio ir vėlesnių mokestinių la […]
Šio Įstatymo 1 straipsnio 2 dalies ir 4 straipsnio 1 dalies nuostatos taikomos apskaičiuojant 2004 metais prasidėjusio ir vėlesnių mokestinių laikotarpių apmokestinamąjį  […]
Šio įstatymo atitaisymas skelbtas: Žin., 2003, Nr. 81(1) (2003-08-22)
5.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 28 IR 58 STRAIPSNIŲ PAPILDYMO IR PAKEITIMO ĮSTATYMAS
Šis Įstatymas įsigalioja nuo 2004 m. sausio 1 d.
Pakeitimai:
5.1.
PELNO MOKESČIO ĮSTATYMO 2, 58 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO BEI PELNO MOKESČIO ĮSTATYMO 28 IR 58 STRAIPSNIŲ PAPILDYMO IR PAKEITIMO ĮSTATYMO 2 STRAIPSNIO PRIPAŽINIMO N […]
Šio Įstatymo pirmojo skirsnio 2 straipsnio 1 dalies nuostata – išbraukti žodžius „pinigines ir pinigines-daiktines loterijas rengiančių įmonių“ ir 3 dalis įsigalioja nuo  […]
6.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 12 IR 26 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šio Įstatymo nuostatos dėl dividendų ir kito paskirstytojo pelno nepriskyrimo neapmokestinamosioms pajamoms taikomos apskaičiuojant 2004 metais prasidėjusio ir vėlesnių m […]
7.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 2, 58 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO BEI PELNO MOKESČIO ĮSTATYMO 28 IR 58 STRAIPSNIŲ PAPILDYMO IR PAKEITIMO ĮSTATYMO 2 STRAIPSNIO PRIPAŽINIMO N […]
Šio Įstatymo pirmojo skirsnio 2 straipsnio 1 dalies nuostata – išbraukti žodžius „pinigines ir pinigines-daiktines loterijas rengiančių įmonių“ ir 3 dalis įsigalioja nuo  […]
Šis Įstatymas, išskyrus pirmojo skirsnio 2 straipsnio 1 dalies nuostatą – išbraukti žodžius „pinigines ir pinigines-daiktines loterijas rengiančių įmonių“ ir 3 dalį, taik […]
8.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 2, 15, 16, 31, 40, 50, 59 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
9.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 34 IR 58 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šis Įstatymas įsigalioja nuo 2004 m. gegužės 1 d.
10.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 1, 3, 4 STRAIPSNIŲ PAPILDYMO IR ĮSTATYMO PAPILDYMO 39(1) STRAIPSNIU BEI 3 PRIEDĖLIU ĮSTATYMAS
Šis Įstatymas įsigalioja nuo Lietuvos Respublikos įstojimo į Europos Sąjungą dienos.
11.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 3 IR 5 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šio Įstatymo 2 straipsnio 1 dalies nuostatos taikomos apskaičiuojant 2004 metais prasidėjusio mokestinio laikotarpio ir vėlesnių mokestinių laikotarpių apmokestinamąjį pe […]
Šio Įstatymo 1 straipsnio ir 2 straipsnio 2 dalies nuostatos taikomos apskaičiuojant 2005 metais prasidėjusio mokestinio laikotarpio ir vėlesnių mokestinių laikotarpių ap […]
12.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 5, 12, 26, 35, 36, 37, 53 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO, ĮSTATYMO PAPILDYMO 37(1) BEI 37(2) STRAIPSNIAIS IR ĮSTATYMO 3 PRIEDĖLIO PAPILDYMO ĮST […]
Šio Įstatymo 5 ir 6 straipsniai įsigalioja nuo 2005 m. sausio 1 d.
Šio Įstatymo 7, 8 ir 10 straipsniai įsigalioja praėjus šešeriems kalendoriniams metams nuo 2003 m. birželio 3 d. Tarybos direktyvos 2003/48/EB dėl palūkanų, gautų iš taup […]
Šio Įstatymo 9 straipsnis įsigalioja praėjus ketveriems kalendoriniams metams nuo 2003 m. birželio 3 d. Tarybos direktyvos 2003/48/EB dėl palūkanų, gautų iš taupymo pajam […]
Pakeitimai:
12.1.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 2, 4, 5, 7, 12, 16, 18, 21, 27, 28, 30, 31, 32, 41, 42, 43, 47, 51, 55 STRAIPSNIŲ, 1, 3 PRIEDĖLIŲ PAKEITIMO BEI PAPILDYMO, ĮSTATYMO PAPILDYMO 37(3 […]
12.2.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 5, 12, 26, 35, 36, 37, 53 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO, ĮSTATYMO PAPILDYMO 37(1) BEI 37(2) STRAIPSNIAIS IR ĮSTATYMO 3 PRIEDĖLIO PAPILDYMO ĮST […]
Šis įstatymas įsigalioja 2009 m. sausio 1 d.
12.3.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 5, 12, 26, 35, 36, 37, 53 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO, ĮSTATYMO PAPILDYMO 37(1) BEI 37(2) STRAIPSNIAIS IR ĮSTATYMO 3 PRIEDĖLIO PAPILDYMO ĮST […]
12.4.
Įstatymo 9 straipsnio galiojimo pakeitimas:
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 5, 12, 26, 35, 36, 37, 53 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO, ĮSTATYMO PAPILDYMO 37(1) BEI 37(2) STRAIPSNIAIS IR ĮSTATYMO 3 PRIEDĖLIO PAPILDYMO ĮST […]
13.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO, VALSTYBĖS IR SAVIVALDYBIŲ TURTO VALDYMO, NAUDOJIMO IR DISPONAVIMO JUO ĮSTATYMO IR VIEŠŲJŲ PIRKIMŲ ĮSTATYMO PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šio įstatymo nuostatos taikomos apskaičiuojant 2005 metais prasidėjusio ir vėlesnių mokestinių laikotarpių apmokestinamąjį pelną.
14.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 42 STRAIPSNIO PAKEITIMO, ĮSTATYMO 2 PRIEDĖLIO PRIPAŽINIMO NETEKUSIU GALIOS IR 3 PRIEDĖLIO PAKEITIMO ĮSTATYMAS
15.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 18 IR 20 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šio įstatymo nuostatos taikomos apskaičiuojant pelno mokestį už 2004 metų ir vėlesnių metų mokestinius laikotarpius.
16.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 31 STRAIPSNIO PAPILDYMO ĮSTATYMAS
Šis įstatymas taikomas apskaičiuojant 2006 metų ir 2007 metų mokestinių laikotarpių apmokestinamąjį pelną.
17.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 2, 11, 12 IR 31 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šio įstatymo 1, 3 ir 4 straipsnių nuostatos taikomos apskaičiuojant 2005 metais prasidėjusio mokestinio laikotarpio ir vėlesnių mokestinių laikotarpių apmokestinamąjį pel […]
18.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 12 STRAIPSNIO PAPILDYMO ĮSTATYMAS
Šio įstatymo nuostatos taikomos apskaičiuojant 2005 metais prasidėjusio ir vėlesnių mokestinių laikotarpių apmokestinamąjį pelną.
19.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 13 IR 26 STRAIPSNIŲ PAPILDYMO ĮSTATYMAS
Šio įstatymo nuostatos taikomos apskaičiuojant 2005 metais prasidėjusio ir vėlesnių mokestinių laikotarpių apmokestinamąjį pelną.
20.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 2, 4, 5, 7, 12, 16, 18, 21, 27, 28, 30, 31, 32, 41, 42, 43, 47, 51, 55 STRAIPSNIŲ, 1, 3 PRIEDĖLIŲ PAKEITIMO BEI PAPILDYMO, ĮSTATYMO PAPILDYMO 37(3 […]
Šis įstatymas įsigalioja nuo 2006-01-01.
Šio įstatymo pirmojo skirsnio nuostatos taikomos apskaičiuojant 2006 metais prasidėjusio mokestinio laikotarpio ir vėlesnių mokestinių laikotarpių apmokestinamąjį pelną.
Šio įstatymo pirmojo skirsnio 13 straipsnis įsigalioja nuo 2007 m. sausio 1 d.
Iki 2006 metais prasidedančio mokestinio laikotarpio pradžios sukauptos ir pagal Lietuvos Respublikos pelno mokesčio įstatymo nuostatas neatskaitytos formavimo savikainos […]
21.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 1 PRIEDĖLIO PAKEITIMO ĮSTATYMAS
22.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 12, 13, 14, 30 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šio įstatymo 1 ir 4 straipsnių nuostatos taikomos apskaičiuojant 2007 metų ir vėlesnių metų mokestinių laikotarpių pelno mokestį.
23.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 21 STRAIPSNIO PAKEITIMO ĮSTATYMAS
24.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 2, 4, 7, 11, 12, 18, 19, 26, 31, 43, 50, 51, 53, 58 STRAIPSNIŲ, 1 PRIEDĖLIO PAKEITIMO BEI PAPILDYMO IR ĮSTATYMO PAPILDYMO 38(1), 38(2) STRAIPSNIAI […]
Šio įstatymo nuostatos, išskyrus 1 straipsnio 2, 5, 6, 7, 8 ir 9 dalių, 3 straipsnio, 6 straipsnio 1, 4, 5 ir 6 dalių, 7 straipsnio, 16 straipsnio ir 17 straipsnio 2 dali […]
Šio įstatymo 1 straipsnio 2, 5, 6, 7, 8 ir 9 dalių, 3 straipsnio, 6 straipsnio 1, 4, 5 ir 6 dalių, 7 straipsnio, 16 straipsnio ir 17 straipsnio 2 dalies nuostatos taikomo […]
Laivybos vienetas, Lietuvos Respublikos pelno mokesčio įstatymo nustatyta tvarka 2007 metais prasidėjusį mokestinį laikotarpį pasirinkęs apmokestinimo fiksuotu pelno moke […]
Laivybos vieneto, Lietuvos Respublikos pelno mokesčio įstatymo nustatyta tvarka 2007 metais prasidėjusį mokestinį laikotarpį pasirinkusio apmokestinimo fiksuotu pelno mok […]
25.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 53 IR 59 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja nuo 2008 m. sausio 1 d.
26.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 12 STRAIPSNIO PAKEITIMO
Šis įstatymas įsigalioja nuo 2008 m. gegužės 1 d.
27.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 3, 33, 34, 35, 55 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šis įstatymas įsigalioja 2009 m. sausio 1 d.
Šio įstatymo pakeitimas:
27.1.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 3, 33, 34, 35, 55 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMO 2, 3 IR 4 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
28.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 2, 12, 13, 17, 18, 21, 23, 26, 28, 30, 31, 38(1), 47, 50 STRAIPSNIŲ, 1, 3 PRIEDĖLIŲ PAKEITIMO BEI PAPILDYMO IR ĮSTATYMO PAPILDYMO 17(1) STRAIPSNIU […]
Šio įstatymo 14 straipsnio nuostatos įsigalioja 2009 m. sausio 1 d.
Šio įstatymo 6 straipsnio 2 dalies nuostatos taikomos apskaičiuojant 2007 metais prasidėjusio mokestinio laikotarpio ir vėlesnių mokestinių laikotarpių apmokestinamąjį pe […]
Šio įstatymo 3, 4, 5 straipsnių, 6 straipsnio 1 dalies, 7, 8, 9, 10, 11, 12, 16 straipsnių nuostatos taikomos apskaičiuojant 2008 metais prasidėjusio mokestinio laikotarp […]
Iki 2008 metais prasidedančio mokestinio laikotarpio pradžios vieneto Europos ekonominės erdvės valstybių ir užsienio valstybių, kurios nepriklauso Europos ekonominei erd […]
Vienetai mokslinių tyrimų ir eksperimentinės plėtros veikloje naudojamo iki 2008 metais prasidėjusio mokestinio laikotarpio pradžios nebaigto nudėvėti ar amortizuoti ilga […]
Vienetai nebaigto nudėvėti ar amortizuoti naudojamo ilgalaikio turto, kuris bus pradėtas naudoti mokslinių tyrimų ir eksperimentinės plėtros veikloje, nusidėvėjimą ar amo […]
29.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 21 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šio įstatymo 1 straipsnio nuostatos taikomos apskaičiuojant 2008 metais prasidėjusio mokestinio laikotarpio ir vėlesnių mokestinių laikotarpių apmokestinamąjį pelną.
30.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 2, 4, 5, 26, 41, 43, 54 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šis įstatymas, išskyrus 3 straipsnio 2 dalies ir 4, 5 straipsnių nuostatas, įsigalioja 2009 m. sausio 1 d.
Šio įstatymo 3 straipsnio 2 dalies ir 4 straipsnio nuostatos taikomos apskaičiuojant 2009 metais prasidėjusio mokestinio laikotarpio ir vėlesnių mokestinių laikotarpių ap […]
Šio įstatymo 5 straipsnio nuostatos taikomos apskaičiuojant 2008 metais prasidėjusio mokestinio laikotarpio ir vėlesnių mokestinių laikotarpių apmokestinamąjį pelną.
Šio įstatymo pakeitimas:
30.1.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 2, 4, 5, 26, 41, 43, 54 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMO 1, 3 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
31.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 2, 5, 12, 34, 38(2), 41, 58 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO IR ĮSTATYMO PAPILDYMO 40(1) STRAIPSNIU IR IX(1) SKYRIUMI ĮSTATYMAS
Šio įstatymo 2 straipsnio 1, 3, 4, 5, 6 dalių, 3 straipsnio 2 dalies, 5 straipsnio, 7 straipsnio 1 ir 2 dalių, 8 ir 9 straipsnių nuostatos taikomos apskaičiuojant 2009 me […]
Šio įstatymo 2 straipsnio 2 dalis, 4 ir 6 straipsniai, 7 straipsnio 3 ir 4 dalys įsigalioja 2009 m. sausio 1 d.
Apskaičiuojant 2009 metais prasidedančio mokestinio laikotarpio avansinio pelno mokesčio sumą pagal numatomą mokestinio laikotarpio pelno mokesčio sumą, neatsižvelgiama į […]
Apskaičiuodamas avansinį pelno mokestį, mokesčio mokėtojas privalo atsižvelgti į pasikeitusį pelno mokesčio tarifą. Ši nuostata taikoma ir iki šio įstatymo 9 straipsnio n […]
Žemės ūkio veiklą vykdančių vienetų, kooperatinių bendrovių (kooperatyvų), kuriems iki šio įstatymo 9 straipsnio nuostatų taikymo pradžios buvo taikomas 0 procentų pelno  […]
1) per mokestinį laikotarpį daugiau kaip 50 procentų kooperatinės bendrovės (kooperatyvo) pajamų sudaro pajamos iš žemės ūkio veiklos arba
2) per mokestinį laikotarpį daugiau kaip 85 procentus kooperatinės bendrovės (kooperatyvo) pajamų sudaro pajamos iš žemės ūkio veiklos ir (arba) pajamos už parduotus įsig […]
Įstatymo taikymo pakeitimas:
31.1.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 2, 5, 12, 34, 38(2), 41, 58 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO IR ĮSTATYMO PAPILDYMO 40(1) STRAIPSNIU IR IX(1) SKYRIUMI ĮSTATYMO 10 STRAIPSNIO PAKE […]
32.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 12, 40(1) STRAIPSNIŲ PAPILDYMO IR PAKEITIMO ĮSTATYMAS
Šio įstatymo 1 straipsnio nuostatos taikomos apskaičiuojant 2009 metų ir vėlesnių metų mokestinių laikotarpių pelno mokestį.
33.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 5 IR 17 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šio įstatymo 1 straipsnis įsigalioja 2010 m. sausio 1 d.; 2 straipsnio nuostatos taikomos apskaičiuojant 2010 metais prasidėjusio mokestinio laikotarpio ir vėlesnių mokes […]
Šio įstatymo pakeitimas:
32.1.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 5 IR 17 STRAIPSNIŲ PAKEITIMO ĮSTATYMO 1 STRAIPSNIO PAKEITIMO ĮSTATYMAS
34.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 4, 5, 12, 13, 17, 18, 26, 31, 33, 34, 35, 38(2), 40(1), 41, 55 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO IR ĮSTATYMO PAPILDYMO X(1) SKYRIUMI ĮSTATYMAS
Šio įstatymo 2 straipsnio 2 dalies, 9 straipsnio 1 dalies, 10 straipsnio 1 dalies, 11 straipsnio 1 dalies ir 13 straipsnio nuostatos įsigalioja 2010 m. sausio 1 d.
Šio įstatymo 6 straipsnio nuostatos taikomos apskaičiuojant 2009 metų ir vėlesnių metų mokestinių laikotarpių pelno mokestį.
Šio įstatymo 1 straipsnio, 2 straipsnio 1, 3, 4, 5 dalių ir 3, 4, 5, 7, 8, 12, 14, 15, 16 straipsnių nuostatos taikomos apskaičiuojant 2010 metų ir vėlesnių metų mokestin […]
Šio įstatymo 16 straipsnyje nustatyta tvarka gali būti perduodami tik už 2010 metų mokestinį laikotarpį ir už vėlesnius mokestinius laikotarpius apskaičiuoti mokestiniai  […]
Apskaičiuodamas avansinį pelno mokestį, mokesčio mokėtojas gali atsižvelgti į pasikeitusį pelno mokesčio tarifą.
Šio įstatymo 2 straipsnio 4 dalies nuostatos taikomos ir žemės ūkio veiklą vykdantiems vienetams.
35.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 5, 25, 31, 32, 40(1), 51 IR 53 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šio įstatymo 1, 2, 3 straipsnių nuostatos taikomos apskaičiuojant 2010 metų ir vėlesnių metų mokestinių laikotarpių pelno mokestį.
Šio įstatymo 4 straipsnio nuostatos taikomos apskaičiuojant 2011 metų ir vėlesnių metų mokestinių laikotarpių pelno mokestį.
Šio įstatymo 5 straipsnio nuostatos taikomos paskirstant 2010 metų ir vėlesnių metų pelną (ar jo dalis).
Šio įstatymo 6 straipsnio nuostatos taikomos deklaruojant 2010 metų ir vėlesnių metų mokestinių laikotarpių pelno mokestį.
36.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 27 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2012 m. sausio 1 d.
37.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 5, 12, 46(1), 51, 57 IR 58 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šio įstatymo 1 ir 6 straipsnių nuostatos taikomos apskaičiuojant 2012 metų ir vėlesnių metų mokestinių laikotarpių pelno mokestį.
Šio įstatymo 2 ir 3 straipsnių nuostatos taikomos apskaičiuojant 2011 metų ir vėlesnių metų mokestinių laikotarpių pelno mokestį.
38.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 59 STRAIPSNIO PAPILDYMO ĮSTATYMAS
39.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 17 IR 21 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2012 m. rugsėjo 1 d.
40.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 24 STRAIPSNIO PAKEITIMO ĮSTATYMAS
48.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 2 STRAIPSNIO, IX(1) SKYRIAUS PAVADINIMO PAKEITIMO IR PAPILDYMO IR ĮSTATYMO PAPILDYMO 17(2), 46(2) STRAIPSNIAIS ĮSTATYMAS
Šis įstatymas įsigalioja 2014 m. sausio 1 d.
49.
Lietuvos Respublikos Seimas, Įstatymas
PELNO MOKESČIO ĮSTATYMO 2, 4, 12, 42, 46(1) IR 53 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šio įstatymo 1 ir 2 straipsniai įsigalioja 2014 m. sausio 1 d.
Šio įstatymo 3, 4 straipsnių, 5 straipsnio 1 dalies nuostatos taikomos apskaičiuojant 2014 metų ir vėlesnių metų mokestinių laikotarpių pelno mokestį.
Šio įstatymo 6 straipsnio nuostatos taikomos deklaruojant 2013 metų ir vėlesnių metų mokestinių laikotarpių pelno mokestį.
50.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS PELNO MOKESČIO ĮSTATYMO 12, 30, 43 STRAIPSNIŲ IR 3 PRIEDĖLIO PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šio įstatymo 1 straipsnio 1 dalies nuostatos taikomos apskaičiuojant 2013 metų ir vėlesnių metų mokestinių laikotarpių pelno mokestį.
Šio įstatymo 1 straipsnio 2 dalies, 2 straipsnio 1 ir 2 dalių ir 3 straipsnio nuostatos taikomos apskaičiuojant 2014 metų ir vėlesnių metų mokestinių laikotarpių pelno mo […]
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pelno mokesčio įstatymo Nr. IX-675 5, 9, 17-2, 18, 38-2, 39-1, 46-1 ir 47 straipsnių pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pelno mokesčio įstatymo Nr. IX-675 2 ir 31 straipsnių pakeitimo įstatymas
3.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pelno mokesčio įstatymo Nr. IX-675 13 ir 26 straipsnių pakeitimo įstatymas
4.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pelno mokesčio įstatymo Nr. IX-675 51 straipsnio pakeitimo įstatymas
5.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pelno mokesčio įstatymo Nr. IX-675 32, 33, 34, 35, 36, 40-1, 47, 51, 53 straipsnių ir 3 priedėlio pakeitimo įstatymas
6.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pelno mokesčio įstatymo Nr. IX-675 40-1 straipsnio pripažinimo netekusiu galios įstatymas
7.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pelno mokesčio įstatymo Nr. IX-675 58 straipsnio pakeitimo įstatymas
8.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pelno mokesčio įstatymo Nr. IX-675 2, 4, 11, 31, 38-1 ir 38-2 straipsnių pakeitimo įstatymas
9.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pelno mokesčio įstatymo Nr. IX-675 2, 4, 5, 12, 22, 30, 33, 46-1 ir 58 straipsnių pakeitimo įstatymas
10.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pelno mokesčio įstatymo Nr. IX-675 58 straipsnio pakeitimo įstatymas
11.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pelno mokesčio įstatymo Nr. IX-675 5 straipsnio pakeitimo įstatymas
12.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pelno mokesčio įstatymo Nr. IX-675 5 straipsnio pakeitimo ir Įstatymo papildymo 46-3 straipsniu įstatymas
13.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pelno mokesčio įstatymo Nr. IX-675 2, 4, 5, 11, 17, 30, 39, 55 straipsnių, 3 priedėlio pakeitimo ir Įstatymo papildymo 30-1 straipsniu įstatymas
14.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pelno mokesčio įstatymo Nr. IX-675 17-2 straipsnio pakeitimo įstatymas
15.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pelno mokesčio įstatymo Nr. IX-675 2 straipsnio pakeitimo įstatymas
16.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pelno mokesčio įstatymo Nr. IX-675 papildymo 59-1 straipsniu įstatymas
17.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pelno mokesčio įstatymo Nr. IX-675 2, 4, 12, 14, 30, 31, 55, 56-1 straipsnių, 3 priedėlio pakeitimo ir Įstatymo papildymo 38-3, 40-2, 56-2 straipsnia […]
18.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pelno mokesčio įstatymo Nr. IX-675 2 ir 58 straipsnių pakeitimo įstatymas
19.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pelno mokesčio įstatymo Nr. IX-675 5 ir 30 straipsnių pakeitimo įstatymas
20.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pelno mokesčio įstatymo Nr. IX-675 7, 11, 12, 31, 39-1 ir 57 straipsnių pakeitimo įstatymas
21.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pelno mokesčio įstatymo Nr. IX-675 2, 4, 38-3 ir 58 straipsnių pakeitimo įstatymas
22.
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
Nr. KT67-N6/2021, 2021-05-13, paskelbta TAR 2022-07-01, i. k. 2022-14281
Dėl Lietuvos Respublikos įstatymų nuostatų, susijusių su mokesčių teisinio reguliavimo pakeitimais, atitikties Lietuvos Respublikos Konstitucijai
23.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pelno mokesčio įstatymo Nr. IX-675 12 straipsnio pakeitimo įstatymas
24.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pelno mokesčio įstatymo Nr. IX-675 31 straipsnio pakeitimo įstatymas
25.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pelno mokesčio įstatymo Nr. IX-675 31 straipsnio pakeitimo įstatymas
26.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pelno mokesčio įstatymo Nr. IX-675 2 straipsnio pakeitimo įstatymas
27.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pelno mokesčio įstatymo Nr. IX-675 17-2 ir 46-1 straipsnių pakeitimo įstatymas
28.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pelno mokesčio įstatymo Nr. IX-675 58 straipsnio pakeitimo įstatymas
29.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pelno mokesčio įstatymo Nr. IX-675 5, 12, 17, 30, 33, 34, 35, 38-2, 41 ir 43 straipsnių pakeitimo ir Įstatymo papildymo 30-2 straipsniu įstatymas
30.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pelno mokesčio įstatymo Nr. IX-675 3 straipsnio pakeitimo įstatymas
31.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pelno mokesčio įstatymo Nr. IX-675 5, 17, 18, 30, 33, 34, 35, 38-2, 41, 43, 56-1 straipsnių pakeitimo ir Įstatymo papildymo 30-3 straipsniu įstatymas
32.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pelno mokesčio įstatymo Nr. IX-675 58 straipsnio pakeitimo įstatymas
33.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos pelno mokesčio įstatymo Nr. IX-675 12 straipsnio pakeitimo įstatymas

### 014b8cfea067
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2003-01-01: Lietuvos Respublikos juridinių asmenų pelno mokesčio įstatymas
Register: the cited law is not in force since 2003-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos juridinių asmenų pelno mokesčio įstatymas; būsena – negalioja; priimtas 1990-07-31; įsigaliojo 1991-01-01; nebegalioja nuo 2003-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.84CB75BE0C44). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos pelno mokesčio įstatymas

---

## Lietuvos Respublikos valstybinio socialinio draudimo fondo biudžeto 2017 metų rodiklių patvirtinimo įstatymas
Citing article, whole:
6 straipsnis. Lėšos Lietuvos Respublikos užimtumo rėmimo įstatymo (įsigaliojus Lietuvos Respublikos užimtumo įstatymui – Lietuvos Respublikos užimtumo įstatymo) nustatytoms aktyvios darbo rinkos politikos priemonėms įgyvendinti
>>> ¶1 Lietuvos Respublikos užimtumo rėmimo įstatymo (įsigaliojus Lietuvos Respublikos užimtumo įstatymui – Lietuvos Respublikos užimtumo įstatymo) nustatytoms aktyvios darbo rinkos politikos priemonėms įgyvendinti 2017 metais skirti 28 962 002 eurus nedarbo socialinio draudimo lėšų.

### 63de7791711e
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2017-07-01: Lietuvos Respublikos užimtumo rėmimo įstatymas
Register: the cited law is not in force since 2017-07-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos užimtumo rėmimo įstatymas; būsena – negalioja; priimtas 2006-06-15; įsigaliojo 2006-08-01; nebegalioja nuo 2017-07-01 (https://e-tar.lt/portal/lt/legalAct/TAR.4C18D17F9BA5). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos valstybinio socialinio draudimo fondo biudžeto 2017 metų rodiklių patvirtinimo įstatymas

---

## Lietuvos Respublikos aplinkos oro apsaugos įstatymas
Citing article, whole:
24 straipsnis. Teisės aktų pripažinimas netekusiais galios
Pripažįstami netekusiais galios:
1) Atmosferos oro apsaugos įstatymas (Žin., 1981, Nr. 17-216);
>>> 2) Aukščiausiosios Tarybos Prezidiumo 1984 m. lapkričio 28 d. įsako Nr. X-4418 „Dėl pakeitimų ir papildymų kai kuriuose Lietuvos TSR įstatymų aktuose“ (Žin., 1984, Nr. 34-391) 8 punktas;
3) Lietuvos Respublikos teritorijoje galiojančių įstatymų, priimtų iki 1990 m. kovo 11 d., galiojimo laikino pratęsimo įstatymo (Žin., 1997, Nr. 118-3046; 1998, Nr. 59-1657) 1 straipsnio 9 punktas.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS VALDAS ADAMKUS
Lietuvos Respublikos
aplinkos oro apsaugos įstatymo
priedas
ĮGYVENDINAMI EUROPOS SĄJUNGOS TEISĖS AKTAI
1. 2008 m. gegužės 21 d. Europos Parlamento ir Tarybos direktyva 2008/50/EB dėl aplinkos oro kokybės ir švaresnio oro Europoje (OL 2008 L 152, p. 1).
2. 2016 m. gruodžio 14 d. Europos Parlamento ir Tarybos direktyva (ES) 2016/2284 dėl tam tikrų valstybėse narėse į atmosferą išmetamų teršalų kiekio mažinimo, kuria iš dalies keičiama Direktyva 2003/35/EB ir panaikinama Direktyva 2001/81/EB (OL 2016 L 344, p. 1).
Papildyta priedu:
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos aplinkos oro apsaugos įstatymo 13 straipsnio pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos aplinkos oro apsaugos įstatymo 2, 4, 5, 7, 9, 10, 11, 18, 19, 21 ir 22 straipsnių pakeitimo ir papildymo įstatymas
3.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos aplinkos oro apsaugos įstatymo 4 ir 7 straipsnių pakeitimo įstatymas
4.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos aplinkos oro apsaugos įstatymo Nr. VIII-1392 2 ir 20 straipsnių pakeitimo įstatymas
5.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos aplinkos oro apsaugos įstatymo Nr. VIII-1392 1 ir 2 straipsnių pakeitimo ir Įstatymo papildymo priedu įstatymas
6.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos aplinkos oro apsaugos įstatymo Nr. VIII-1392 2, 3, 4, 10 straipsnių ir priedo pakeitimo įstatymas
7.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos aplinkos oro apsaugos įstatymo Nr. VIII-1392 2 straipsnio pakeitimo ir 12 straipsnio pripažinimo netekusiu galios įstatymas
8.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos aplinkos oro apsaugos įstatymo Nr. VIII-1392 10 straipsnio pakeitimo įstatymas
9.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos aplinkos oro apsaugos įstatymo Nr. VIII-1392 2, 4, 5, 7, 9, 10, 13 ir 17 straipsnių pakeitimo ir Įstatymo papildymo 5-1 straipsniu įstatymas

### f2716df0bfaf
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Aukščiausiosios Tarybos Prezidiumas“, kuri paskutinį teisės aktą registre priėmė 1992-11-18
Register: „Lietuvos Respublikos Aukščiausiosios Tarybos Prezidiumas“ adopted 455 acts, the first 1980-09-24, the last 1992-11-18.
Adopted / register number of the citing law: Lietuvos Respublikos aplinkos oro apsaugos įstatymas

---

## Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį
Citing article, whole:
7 straipsnis. Nusikaltimai, už kuriuos nuteistiems asmenims ribojamas amnestijos taikymas
>>> ¶1 Šio Įstatymo 1 straipsnio 1 dalies 2 punkte, 4 straipsnio 1 dalyje ir 5 straipsnyje nustatytais atvejais ir sąlygomis amnestija netaikoma asmenims, nuteistiems laisvės atėmimu už šiuos nusikaltimus: piktnaudžiavimą oficialiais įgaliojimais (Baudžiamojo kodekso 74^2 straipsnis); neteisėtą užsieniečių gabenimą per Lietuvos Respublikos valstybės sieną arba neteisėtai valstybės sieną perėjusių užsieniečių gabenimą Lietuvos Respublikos teritorijoje (Baudžiamojo kodekso 82^1 straipsnio 2 dalis); susisiekimo kelių ir transporto priemonių sugadinimą (Baudžiamojo kodekso 85 straipsnio 1 dalis); tyčinį sunkų kūno sužalojimą, užkrėtimą liga ar kitokį susargdinimą (Baudžiamojo kodekso 111 straipsnis); išžaginimą (Baudžiamojo kodekso 118 straipsnio 1 ir 3 dalys); tvirkinamuosius veiksmus (Baudžiamojo kodekso 121 straipsnis); įkaitų paėmimą (Baudžiamojo kodekso 131^1 straipsnio 1 dalis); chuliganizmą (Baudžiamojo kodekso 225 straipsnio 3 dalis); nusikalstamą susivienijimą (Baudžiamojo kodekso 227^1 straipsnio 1 dalis); neteisėtą psichotropinių ar narkotinių medžiagų gaminimą, įsigijimą, laikymą, gabenimą, siuntimą, pardavimą ar kitokį platinimą (Baudžiamojo kodekso 232^1 straipsnio 3 dalis); psichotropinių ar narkotinių medžiagų grobimą (Baudžiamojo kodekso 232^2 straipsnio 1 dalis); lindynių psichotropinėms ar narkotinėms medžiagoms vartoti organizavimą ar laikymą (Baudžiamojo kodekso 232^4 straipsnis); lenkimą vartoti psichotropines ar narkotines medžiagas (Baudžiamojo kodekso 232^5 straipsnio 1 dalis); šaunamojo ginklo, šaudmenų, sprogmenų ar sprogstamųjų medžiagų grobimą (Baudžiamojo kodekso 234^1 straipsnis); vagystę (Baudžiamojo kodekso [[271 straipsnio 4 dalis]]); plėšimą (Baudžiamojo kodekso 272 straipsnio 1 dalis); turto prievartavimą (Baudžiamojo kodekso 273 straipsnio 1 ir 2 dalys); sukčiavimą (Baudžiamojo kodekso 274 straipsnio 3 dalis); turto pasisavinimą arba iššvaistymą (Baudžiamojo kodekso 275 straipsnio 3 dalis); turto sunaikinimą ar sužalojimą tyčia (Baudžiamojo kodekso 278 straipsnio 2 dalis); kyšio priėmimą (Baudžiamojo kodekso 282 straipsnio 1 ir 2 dalys); kontrabandą (Baudžiamojo kodekso 312 straipsnio 2 dalis).

### f0c0549c2932
Tool says: the reference is older than the law that has this title today.
Details: „271 straipsnio 4 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas 271 str. 4 d.
Reference: „271 straipsnio 4 dalis“ at 7 str. 1 d.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį

---

## Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymas
Citing article, long: the part in question whole, the rest shortened:
67 straipsnis. Įstatymo įsigaliojimas
1. Šis įstatymas, išskyrus 3, 16, 17, 19, 23, 24, 25, 32, 36, 39, 41, 44, 45, 48, 49 ir 50 straipsnius, įsigalioja nuo paskelbimo leidinyje „Valstybės žinios“ dienos.
>>> 2. Šio įstatymo [[3, 16, 17, 19, 23, 24, 25, 32, 36, 39, 41, 44, 48, 49 ir 50 straipsniai]] įsigalioja 2011 m. gruodžio 31 d.
3. Šio įstatymo 45 straipsnis įsigalioja 2012 m. gruodžio 31 d.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTĖ DALIA GRYBAUSKAITĖ
Lietuvos Respublikos
atsinaujinančių išteklių
energetikos įstatymo
priedas
ĮGYVENDINAMI EUROPOS SĄJUNGOS TEISĖS AKTAI
1. 2009 m. liepos 13 d. Europos Parlamento ir Tarybos direktyva 2009/73/EB dėl gamtinių dujų vidaus rinkos bendrųjų taisyklių, panaikinanti Direktyvą 2003/55/EB.
2. 2014 m. spalio 22 d. Europos Parlamento ir Tarybos direktyva 2014/94/ES dėl alternatyviųjų degalų infrastruktūros diegimo.
3. 2015 m. rugsėjo 9 d. Europos Parlamento ir Tarybos direktyva (ES) 2015/1513, kuria iš dalies keičiamos Direktyva 98/70/EB dėl benzino ir dyzelinių degalų (dyzelino) ko […]
4. 2018 m. gruodžio 11 d. Europos Parlamento ir Tarybos direktyva (ES) 2018/2001 dėl skatinimo naudoti atsinaujinančiųjų išteklių energiją.
5. 2019 m. birželio 5 d. Europos Parlamento ir Tarybos reglamentas (ES) 2019/943 dėl elektros energijos vidaus rinkos.
6. 2019 m. birželio 5 d. Europos Parlamento ir Tarybos direktyva (ES) 2019/944 dėl elektros energijos vidaus rinkos bendrųjų taisyklių, kuria iš dalies keičiama Direktyva […]
7. 2023 m. spalio 18 d. Europos Parlamento ir Tarybos direktyva (ES) 2023/2413, kuria iš dalies keičiami Direktyva (ES) 2018/2001, Reglamentas (ES) 2018/1999 ir Direktyva […]
8. 2024 m. birželio 13 d. Europos Parlamento ir Tarybos direktyva (ES) 2024/1711, kuria dėl Sąjungos elektros energijos rinkos modelio tobulinimo iš dalies keičiamos dire […]
Priedo pakeitimai:
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
ATSINAUJINANČIŲ IŠTEKLIŲ ENERGETIKOS ĮSTATYMO 6, 65 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
2.
Lietuvos Respublikos Seimas, Įstatymas
ATSINAUJINANČIŲ IŠTEKLIŲ ENERGETIKOS ĮSTATYMO 16 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2012-07-01.
3.
Lietuvos Respublikos Seimas, Įstatymas
ATSINAUJINANČIŲ IŠTEKLIŲ ENERGETIKOS ĮSTATYMO 2, 11, 13, 14, 16, 20, 21 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šio įstatymo 5 straipsnio 2 dalis įsigalioja 2013 m. kovo 1 d.
4.
Lietuvos Respublikos Seimas, Įstatymas
ATSINAUJINANČIŲ IŠTEKLIŲ ENERGETIKOS ĮSTATYMO 20 STRAIPSNIO PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šis įstatymas, išskyrus šio straipsnio 2 dalį, įsigalioja 2013 m. liepos 1 d.
5.
Lietuvos Respublikos Seimas, Įstatymas
ATSINAUJINANČIŲ IŠTEKLIŲ ENERGETIKOS ĮSTATYMO 5, 12, 13, 36, 40, 41, 42, 57 IR 58 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šio įstatymo 6 straipsnis įsigalioja 2014 m. sausio 1 d.
6.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS ATSINAUJINANČIŲ IŠTEKLIŲ ENERGETIKOS ĮSTATYMO NR. XI-1375 49 IR 51 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šis įstatymas, išskyrus šio straipsnio 2 dalį, įsigalioja 2014 m. liepos 1 d.
7.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS ATSINAUJINANČIŲ IŠTEKLIŲ ENERGETIKOS ĮSTATYMO NR. XI-1375 49 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 15 ir 49 straipsnių pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 39 straipsnio pakeitimo įstatymas
3.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 20 straipsnio pakeitimo įstatymas
4.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 6, 13, 14, 15, 16 ir 22 straipsnių pakeitimo įstatymas
5.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 20 straipsnio pakeitimo įstatymas
6.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 2, 4, 6, 11, 20, 46 straipsnių pakeitimo ir Įstatymo papildymo 11-1 straipsniu įstatymas
7.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 1, 2, 6, 38, 58 straipsnių ir priedo pakeitimo įstatymas
8.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 2, 3, 5, 6, 11, 13, 14, 15, 17, 18, 19, 20, 21, 30, 40, 41, 42, 49, 54, 56, 58, 65 straipsn […]
9.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 2, 5, 13, 16 ir 22 straipsnių pakeitimo įstatymas
10.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 20 straipsnio pakeitimo ir Įstatymo papildymo 20-1 straipsniu įstatymas
11.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 22 ir 51 straipsnių pakeitimo įstatymas
12.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 1, 2, 3, 5, 11, 13, 14, 17, 20, 20-1, 21 straipsnių pakeitimo, Įstatymo papildymo 63-1 stra […]
13.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 5, 8, 10, 26, 28, 29, 36, 37, 39, 54, 57 straipsnių pakeitimo ir aštuntojo skirsnio pripaži […]
14.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 13, 14, 20 ir 20-1 straipsnių pakeitimo įstatymas
15.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 49 ir 51 straipsnių pakeitimo įstatymas
16.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 1, 2, 3, 4, 5, 6, 11, 13, 14, 16, 17, 20, 20-1, 22, 25, 28, 29, 35, 37, 38, 39, 46, 48, 49, […]
17.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 2, 4, 5, 6, 13, 20, 20-1, 22, 50, 51 ir 52 straipsnių pakeitimo įstatymas
18.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 20-1 straipsnio pakeitimo įstatymas
19.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 2, 4, 5, 6, 7, 9, 11, 12, 32, 35, 37, 51 straipsnių pakeitimo ir 8, 36, 39 straipsnių pripa […]
20.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 2, 3, 11, 14, 20, 20-2, 22, 52 straipsnių ir priedo pakeitimo įstatymas
21.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 1, 2, 3, 5, 11, 13, 14, 16, 18, 20, 20-1, 21, 22, 23, 26, 29, 49, 50, 55, 56, 57, 63 straip […]
22.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 1, 2, 3, 5, 11, 13, 14, 16, 18, 20, 20-1, 21, 22, 23, 26, 29, 49, 50, 55, 56, 57, 63 straip […]
23.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 2, 3, 5, 6, 11, 13, 14, 20-1, 20-2, 22, 30, 32, 48, 49, 51 straipsnių pakeitimo ir Įstatymo […]
24.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 1, 2, 3, 5, 11, 13, 14, 16, 18, 20, 20-1, 21, 22, 23, 26, 29, 49, 50, 55, 56, 57, 63 straip […]
25.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 2, 3, 5, 6, 11, 13, 14, 20-1, 20-2, 22, 30, 32, 48, 49, 51 straipsnių pakeitimo ir Įstatymo […]
26.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 5 straipsnio pakeitimo ir įstatymo papildymo 22-1 straipsniu įstatymas
27.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 2 straipsnio pakeitimo ir Įstatymo papildymo septintuoju-1 skirsniu įstatymas
28.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 1, 2, 5, 11, 13, 14, 20-1, 20-2, 22, 22-1, 26, 49, 64 straipsnių pakeitimo ir Įstatymo papi […]
29.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 2, 3, 5, 6, 11, 13, 14, 20-1, 20-2, 22, 30, 32, 48, 49, 51 straipsnių pakeitimo ir Įstatymo […]
30.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 22 straipsnio pakeitimo įstatymas
31.
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
Nr. KT7-N1/2025, 2025-01-23, paskelbta TAR 2025-01-23, i. k. 2025-00899
Dėl Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo 64 straipsnio (2023 m. gruodžio 19 d. redakcija) 8 dalies atitikties Lietuvos Respublikos Konstituc […]
32.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 3, 22 ir 22-1 straipsnių pakeitimo įstatymas
33.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 1, 2, 3, 5, 6, 7, 11, 12, 13-1, 14, 14-1, 15-1, 16, 19, 20, 20-1, 20-2, 22, 22-1, 23, 28, 2 […]
34.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 2, 3, 5, 6, 11, 13, 14, 20-1, 20-2, 22, 30, 32, 48, 49, 51 straipsnių pakeitimo ir Įstatymo […]
35.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 13-1 ir 22 straipsnių pakeitimo įstatymas
36.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 1, 2, 3, 5, 6, 7, 11, 12, 13-1, 14, 14-1, 15-1, 16, 19, 20, 20-1, 20-2, 22, 22-1, 23, 28, 2 […]
37.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 20-1 ir 20-4 straipsnių pakeitimo įstatymas
38.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 13-1 ir 20-2 straipsnių pakeitimo įstatymas

Cited law (Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymas), 39 straipsnis today:
39 straipsnis. Neteko galios nuo 2022-01-01
¶1 Straipsnio naikinimas:
¶2 SEPTINTASIS^1 SKIRSNIS
¶3 TVARUS BIOMASĖS KURO NAUDOJIMAS ATSINAUJINANČIŲ IŠTEKLIŲ ENERGIJOS GAMYBAI

### 6d97feac1436
Tool says: the cited place of the same law has been repealed.
Details: „3, 16, 17, 19, 23, 24, 25, 32, 36, 39, 41, 44, 48, 49 ir 50 straipsniai“ → Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymas 39
Reference: „3, 16, 17, 19, 23, 24, 25, 32, 36, 39, 41, 44, 48, 49 ir 50 straipsniai“ at 67 str. 2 d.
The official page marks 39 as repealed from 2022-01-01.
Adopted / register number of the citing law: Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymas

---

## Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį
Citing article, whole:
7 straipsnis. Nusikaltimai, už kuriuos nuteistiems asmenims ribojamas amnestijos taikymas
>>> ¶1 Šio Įstatymo 1 straipsnio 1 dalies 2 punkte, 4 straipsnio 1 dalyje ir 5 straipsnyje nustatytais atvejais ir sąlygomis amnestija netaikoma asmenims, nuteistiems laisvės atėmimu už šiuos nusikaltimus: piktnaudžiavimą oficialiais įgaliojimais (Baudžiamojo kodekso 74^2 straipsnis); neteisėtą užsieniečių gabenimą per Lietuvos Respublikos valstybės sieną arba neteisėtai valstybės sieną perėjusių užsieniečių gabenimą Lietuvos Respublikos teritorijoje (Baudžiamojo kodekso 82^1 straipsnio 2 dalis); susisiekimo kelių ir transporto priemonių sugadinimą (Baudžiamojo kodekso 85 straipsnio 1 dalis); tyčinį sunkų kūno sužalojimą, užkrėtimą liga ar kitokį susargdinimą (Baudžiamojo kodekso 111 straipsnis); išžaginimą (Baudžiamojo kodekso 118 straipsnio 1 ir 3 dalys); tvirkinamuosius veiksmus (Baudžiamojo kodekso 121 straipsnis); įkaitų paėmimą (Baudžiamojo kodekso 131^1 straipsnio 1 dalis); chuliganizmą (Baudžiamojo kodekso 225 straipsnio 3 dalis); nusikalstamą susivienijimą (Baudžiamojo kodekso 227^1 straipsnio 1 dalis); neteisėtą psichotropinių ar narkotinių medžiagų gaminimą, įsigijimą, laikymą, gabenimą, siuntimą, pardavimą ar kitokį platinimą (Baudžiamojo kodekso 232^1 straipsnio 3 dalis); psichotropinių ar narkotinių medžiagų grobimą (Baudžiamojo kodekso [[232^2 straipsnio 1 dalis]]); lindynių psichotropinėms ar narkotinėms medžiagoms vartoti organizavimą ar laikymą (Baudžiamojo kodekso 232^4 straipsnis); lenkimą vartoti psichotropines ar narkotines medžiagas (Baudžiamojo kodekso 232^5 straipsnio 1 dalis); šaunamojo ginklo, šaudmenų, sprogmenų ar sprogstamųjų medžiagų grobimą (Baudžiamojo kodekso 234^1 straipsnis); vagystę (Baudžiamojo kodekso 271 straipsnio 4 dalis); plėšimą (Baudžiamojo kodekso 272 straipsnio 1 dalis); turto prievartavimą (Baudžiamojo kodekso 273 straipsnio 1 ir 2 dalys); sukčiavimą (Baudžiamojo kodekso 274 straipsnio 3 dalis); turto pasisavinimą arba iššvaistymą (Baudžiamojo kodekso 275 straipsnio 3 dalis); turto sunaikinimą ar sužalojimą tyčia (Baudžiamojo kodekso 278 straipsnio 2 dalis); kyšio priėmimą (Baudžiamojo kodekso 282 straipsnio 1 ir 2 dalys); kontrabandą (Baudžiamojo kodekso 312 straipsnio 2 dalis).

### d6cde2c3ce24
Tool says: the reference is older than the law that has this title today.
Details: „232^2 straipsnio 1 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas 232^2
Reference: „232^2 straipsnio 1 dalis“ at 7 str. 1 d.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį

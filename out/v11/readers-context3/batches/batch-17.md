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
1) Lietuvos Respublikos juridinių asmenų pelno mokesčio įstatymas (Žin., 1990, Nr. 24-601, Nr. 30-715; 1991, Nr. 16-426, Nr. 20-520; 1992, Nr. 6-110; 1993, Nr. 16-404, Nr […]
>>> 2) Lietuvos Respublikos žemės ūkio produkciją gaminančių ir paslaugas žemės ūkiui teikiančių įmonių atleidimo nuo juridinių asmenų pelno mokesčio įstatymas (Žin., 1997, Nr. 117-2998);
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

### c628918ce741
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2003-01-01: Lietuvos Respublikos žemės ūkio produkciją gaminančių ir paslaugas žemės ūkiui teikiančių įmonių atleidimo nuo
Register: the cited law is not in force since 2003-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos žemės ūkio produkciją gaminančių ir paslaugas žemės ūkiui teikiančių įmonių atleidimo nuo juridinių asmenų pelno mokesčio įstatymas; būsena – negalioja; priimtas 1997-12-09; įsigaliojo 1997-12-24; nebegalioja nuo 2003-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.5DD32EDAD3A4). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos pelno mokesčio įstatymas

---

## Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusi
Citing article, whole:
3 straipsnis. Administracinių teisės pažeidimų perkvalifikavimas ir atleidimas nuo atsakomybės
1. Jeigu asmuo iki 2017 m. sausio 1 d. padarė administracinį teisės pažeidimą, kuris atitinka Administracinių nusižengimų kodekse numatyto administracinio nusižengimo požymius, ši veika perkvalifikuojama pagal atitinkamą Administracinių nusižengimų kodekso straipsnį, kai jame nustatyta švelnesnė administracinė atsakomybė.
2. Perkvalifikuojant veiką pagal šio straipsnio 1 dalį, švelnesnė administracinė atsakomybė yra šiais atvejais:
>>> 1) Administracinių nusižengimų kodekso straipsnyje už administracinį nusižengimą nustatyta švelnesnė administracinė nuobauda negu Lietuvos Respublikos administracinių teisės pažeidimų kodekse, patvirtintame 1984 m. įstatymu Nr. X-4449 (toliau – Administracinių teisės pažeidimų kodeksas), arba švelnesnė administracinio poveikio priemonė negu Administracinių teisės pažeidimų kodekse nustatyta papildoma nuobauda, arba Administracinių nusižengimų kodekse nenustatyta administracinio poveikio priemonių, nors Administracinių teisės pažeidimų kodekse buvo nustatytos papildomos administracinės nuobaudos. Taikant šį punktą, laikoma, kad įspėjimas yra švelnesnė administracinė nuobauda negu bauda, o suteiktos specialiosios teisės atėmimas – švelnesnė administracinio poveikio priemonė (papildoma administracinė nuobauda) negu turto konfiskavimas;
>>> 2) kai pagal Administracinių teisės pažeidimų kodeksą už padarytą administracinį teisės pažeidimą buvo nustatytos administracinės nuobaudos – administracinis areštas ar nušalinimas nuo darbo (pareigų);
>>> 3) už padarytą veiką Administracinių nusižengimų kodekse nustatytų minimalios ir maksimalios baudų vidurkis yra daugiau negu dešimt eurų mažesnis, specialiosios teisės atėmimo trukmės vidurkis yra mažesnis negu Administracinių teisės pažeidimų kodekse;
4) pagal Administracinių nusižengimų kodekso straipsnį už administracinį nusižengimą gali būti paskirtas turto konfiskavimas ar specialiosios teisės atėmimas, o Administracinių teisės pažeidimų kodekse už šią veiką buvo nustatytas privalomas turto konfiskavimas ar specialiosios teisės atėmimas.
3. Administracinių teisės pažeidimų bylų teisena, kuri pradėta dėl iki 2017 m. sausio 1 d. padarytų veikų, pagal Administracinių nusižengimų kodeksą neturinčių administracinio nusižengimo požymių, nutraukiama vadovaujantis Administracinių nusižengimų kodekso 591 straipsnio 6 punktu.
>>> 4. Administracinių teisės pažeidimų, kuriuos iki 2017 m. sausio 1 d. padarė asmenys, kuriems iki administracinio teisės pažeidimo padarymo buvo sukakę keturiolika, bet nesukakę šešiolika metų, ir už kuriuos pagal Administracinių teisės pažeidimų kodekso [[13 straipsnio 2 dalį]] atsako tėvai arba globėjai (rūpintojai), bylų teisena tokių asmenų tėvams ar globėjams (rūpintojams) nutraukiama vadovaujantis Administracinių nusižengimų kodekso 591 straipsnio 1 punktu ir taikomos Administracinių nusižengimų kodekso 6 straipsnio 2 dalies nuostatos.
5. Kai iki 2017 m. sausio 1 d. padaryta veika atitinka Administracinių nusižengimų kodekso 12 straipsnyje nurodytų administracinių nusižengimų požymius, teismas, institucija ar pareigūnas, kurių žinioje yra šio administracinio teisės pažeidimo byla, sprendžia klausimą dėl Administracinių nusižengimų kodekso 12 straipsnio taikymo. Pritaikius Administracinių nusižengimų kodekso 12 straipsnį, padaryta veika perkvalifikuojama pagal atitinkamą Administracinių nusižengimų kodekso straipsnį ir administracinio nusižengimo teisena nutraukiama pagal Administracinių nusižengimų kodekso 591 straipsnio 4 punktą.
6. Iki 2017 m. sausio 1 d. padarytas veikas, kurios turi Administracinių nusižengimų kodekso 13–21 straipsniuose nurodytų požymių, teismas, institucija ar pareigūnas, kurių žinioje yra to administracinio teisės pažeidimo byla, perkvalifikuoja pagal atitinkamą Administracinių nusižengimų kodekso straipsnį ir nutraukia teiseną pagal Administracinių nusižengimų kodekso 591 straipsnio 4 punktą arba pritaiko Administracinių nusižengimų kodekso 35 straipsnio 1 dalies 5 punktą.
>>> 7. Kai iki 2017 m. sausio 1 d. padarytas administracinis teisės pažeidimas, išskyrus Administracinių teisės pažeidimų kodekso [[181 ir 181^1 straipsniuose]] numatytus pažeidimus, atitinka Administracinių nusižengimų kodekse numatyto administracinio nusižengimo, už kurį gali būti skiriamas įpareigojimas dalyvauti alkoholizmo ir narkomanijos prevencijos, ankstyvosios intervencijos, sveikatos priežiūros, resocializacijos, bendravimo su vaikais tobulinimo, smurtinio elgesio keitimo ar kitose programose (kursuose), požymius, teismas, institucija ar pareigūnas, kurių žinioje yra šio administracinio teisės pažeidimo byla, perkvalifikuoja veiką pagal atitinkamą Administracinių nusižengimų kodekso straipsnį. Šiuo atveju teismas, institucija ar pareigūnas, nagrinėsiantys bylą, turi teisę taikyti Administracinių nusižengimų kodekso 30 straipsnį, 35 straipsnio 1 dalies 10 punktą.
8. Iki 2017 m. sausio 1 d. padarytos Administracinių nusižengimų kodekse numatytų administracinių nusižengimų požymius atitinkančios veikos, už kurių padarymą Administracinių nusižengimų kodekse nustatyta tokia pati arba griežtesnė administracinė atsakomybė negu Administracinių teisės pažeidimų kodekse, pagal atitinkamą Administracinių nusižengimų kodekso straipsnį neperkvalifikuojamos ir skiriamos Administracinių teisės pažeidimų kodekse nustatytos nuobaudos.

### 26cd37a7816b
Tool says: a law that is no longer in force is cited.
Details: „13 straipsnio 2 dalį“ → Lietuvos Respublikos administracinių teisės pažeidimų kodeksas administracinių teisės pažeidimų kodekso
Reference: „13 straipsnio 2 dalį“ at 3 str. 4 d.
Register: the cited law is not in force since 2017-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos administracinių teisės pažeidimų kodeksas; būsena – negalioja; priimtas 1984-12-13; įsigaliojo 1985-04-01; nebegalioja nuo 2017-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.FC2B71C84492). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusižengimų kodeksas

### f9f4d7f6f0a2
Tool says: a law that is no longer in force is cited.
Details: „181 ir 181^1 straipsniuose“ → Lietuvos Respublikos administracinių teisės pažeidimų kodeksas administracinių teisės pažeidimų kodekso
Reference: „181 ir 181^1 straipsniuose“ at 3 str. 7 d.
Register: the cited law is not in force since 2017-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos administracinių teisės pažeidimų kodeksas; būsena – negalioja; priimtas 1984-12-13; įsigaliojo 1985-04-01; nebegalioja nuo 2017-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.FC2B71C84492). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusižengimų kodeksas

### 0babf1f33c54
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2017-01-01: Lietuvos Respublikos administracinių teisės pažeidimų kodeksas
Register: the cited law is not in force since 2017-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos administracinių teisės pažeidimų kodeksas; būsena – negalioja; priimtas 1984-12-13; įsigaliojo 1985-04-01; nebegalioja nuo 2017-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.FC2B71C84492). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusižengimų kodeksas

### 1d82ce272211
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2017-01-01: Lietuvos Respublikos administracinių teisės pažeidimų kodeksas
Register: the cited law is not in force since 2017-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos administracinių teisės pažeidimų kodeksas; būsena – negalioja; priimtas 1984-12-13; įsigaliojo 1985-04-01; nebegalioja nuo 2017-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.FC2B71C84492). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusižengimų kodeksas

### 21ce08dc335f
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2017-01-01: Lietuvos Respublikos administracinių teisės pažeidimų kodeksas
Register: the cited law is not in force since 2017-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos administracinių teisės pažeidimų kodeksas; būsena – negalioja; priimtas 1984-12-13; įsigaliojo 1985-04-01; nebegalioja nuo 2017-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.FC2B71C84492). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusižengimų kodeksas

### 60eb82d38460
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2017-01-01: Lietuvos Respublikos administracinių teisės pažeidimų kodeksas
Register: the cited law is not in force since 2017-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos administracinių teisės pažeidimų kodeksas; būsena – negalioja; priimtas 1984-12-13; įsigaliojo 1985-04-01; nebegalioja nuo 2017-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.FC2B71C84492). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusižengimų kodeksas

### 5596d6e3c6c5
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2017-01-01: Lietuvos Respublikos administracinių teisės pažeidimų kodeksas
Register: the cited law is not in force since 2017-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos administracinių teisės pažeidimų kodeksas; būsena – negalioja; priimtas 1984-12-13; įsigaliojo 1985-04-01; nebegalioja nuo 2017-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.FC2B71C84492). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusižengimų kodeksas

### 13d0eee03c0c
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2017-01-01: Lietuvos Respublikos administracinių teisės pažeidimų kodeksas
Register: the cited law is not in force since 2017-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos administracinių teisės pažeidimų kodeksas; būsena – negalioja; priimtas 1984-12-13; įsigaliojo 1985-04-01; nebegalioja nuo 2017-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.FC2B71C84492). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusižengimų kodeksas

---

## Lietuvos Respublikos civilinio kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Civilinis kodeksas
Citing article, whole:
51 straipsnis. Teisės aktų pripažinimas netekusiais galios
¶1 Įsigaliojus Civiliniam kodeksui, netenka galios šie teisės aktai:
1) Lietuvos Respublikos civilinis kodeksas (Žin., 1964, Nr.19-138; 1966, Nr.9-65, Nr.33-237; 1967, Nr.36-348; 1969, Nr.6-61, Nr.15-132; 1970, Nr.24-177; 1972, Nr.30-241; 1973, Nr.12-107, Nr.36-332; 1974, Nr.12-107, Nr.30-310, 311; 1975, Nr.9-72; 1976, Nr.19-167; 1977, Nr.6-69, Nr.15-182, Nr.30-396; 1980, Nr.3-33; 1983, Nr.34-363; 1985, Nr.8-73; 1986, Nr.18-184; 1987, Nr.36-429; 1990, Nr.20-511, Nr.35-838; 1991, Nr.5-134, Nr.23-603, Nr.33-891; 1992, Nr.29-840, Nr.32-977, 979; 1994, Nr.8-120, Nr.44-805, Nr.91-1765; 1995, Nr.3-39, Nr.7-141, Nr.55-1357, Nr.59-1467, Nr.61-1535, Nr.103-2300; 1996, Nr.73-1745, Nr.93-2185, Nr.105-2394; 1997, Nr.17-363, 364, Nr.65-1535, Nr.67-1657, Nr.99-2502, Nr.104-2620, Nr.118-3043; 1998, Nr.9-200, Nr.16-378, Nr.20-503, Nr.29-763, Nr.57-1582, Nr.59-1651, Nr.115-3233; 1999, Nr.36-1064; 2000, Nr.54-1556);
2) Lietuvos Respublikos santuokos ir šeimos kodeksas (Žin., 1969, Nr.21-186; 1973, Nr.31-275; 1976, Nr.6-55, Nr.28-248; 1980, Nr.33-473; 1983, Nr.30-322; 1984, Nr.6-68; 1985, Nr.8-73; 1989, Nr.19-213; 1991, Nr.13-333; 1993, Nr.16-403, Nr.56-1077; 1994, Nr.89-1715; 1995, Nr.55-1359; 1997, Nr.19-409, Nr.99-2507; 1999, Nr.33-944; 2000, Nr.1-1, Nr.58-1713);
3) Lietuvos Respublikos žemės nuomos įstatymas (Žin., 1994, Nr.3-41; 1998, Nr.32-855, Nr.47-1293; 1999, Nr.64-2074);
>>> 4) Lietuvos Respublikos vaiko globos įstatymas (Žin., 1998, Nr.35-933; 2000, Nr.58-1702).
¶2 Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
¶3 RESPUBLIKOS PREZIDENTAS VALDAS ADAMKUS
¶4 PATVIRTINTAS
¶5 2000 m. liepos 18 d.
¶6 įstatymu Nr. VIII-1864
¶7 LIETUVOS RESPUBLIKOS
¶8 CIVILINIS KODEKSAS
¶9 PIRMOJI KNYGA
¶10 BENDROSIOS NUOSTATOS
¶11 I DALIS
¶12 CIVILINIAI ĮSTATYMAI IR JŲ TAIKYMAS
¶13 I SKYRIUS
¶14 CIVILINIAI ĮSTATYMAI IR JŲ REGLAMENTUOJAMI SANTYKIAI

### 4130bc2c5207
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2001-07-01: Lietuvos Respublikos vaiko globos įstatymas
Register: the cited law is not in force since 2001-07-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos vaiko globos įstatymas; būsena – negalioja; priimtas 1998-03-24; įsigaliojo 1998-07-01; nebegalioja nuo 2001-07-01 (https://e-tar.lt/portal/lt/legalAct/TAR.1A3930C74FBF). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos civilinio kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Civilinis kodeksas

---

## Lietuvos Respublikos įstatymas dėl dalinės amnestijos akto
Citing article, whole:
2 straipsnis. Paskirtos laisvės atėmimo bausmės sumažinimas moterims, vyresniems kaip 65 metų vyrams, I ir II grupių invalidams bei nepilnamečiams
1. Sumažinama paskirta laisvės atėmimo bausmė moterims, vyresniems kaip 65 metų vyrams, I ir II grupių invalidams bei nepilnamečiams:
>>> 1) pusiau – nuteistiems laisvės atėmimo bausme už nesunkaus nusikaltimo padarymą (nusikaltimo, kuris jo padarymo metu nebuvo įtrauktas į Baudžiamojo kodekso [[8^1 straipsnį]]);
>>> 2) vienu ketvirtadaliu – nuteistiems laisvės atėmimo bausme už sunkaus nusikaltimo padarymą (nusikaltimo, kuris jo padarymo metu buvo įtrauktas į Baudžiamojo kodekso [[8^1 straipsnį]]).
2. Nepilnamečiais pagal šį įstatymą laikomi asmenys, gimę po 1980 m. kovo 31 d., o vyresniais kaip 65 metų vyrais – asmenys, kuriems 65 metai sukako iki šio įstatymo įsigaliojimo dienos.
3. Šio straipsnio nuostatos taikomos asmenims, kurie nėra atlikę šio įstatymo 1 straipsnyje nurodytos laisvės atėmimo bausmės dalies.

### 993bf669a233
Tool says: the reference is older than the law that has this title today.
Details: „8^1 straipsnį“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „8^1 straipsnį“ at 2 str. 1 d. 1 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl dalinės amnestijos akto

### 60cb28562c97
Tool says: the reference is older than the law that has this title today.
Details: „8^1 straipsnį“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „8^1 straipsnį“ at 2 str. 1 d. 2 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl dalinės amnestijos akto

---

## Lietuvos Respublikos papildomo socialinio draudimo pensijų ir valstybinių pensijų indeksavimo 2022 metais įstatymas
Citing article, whole:
4 straipsnis. Pensijų apskaičiavimo, taikant papildomą indeksavimą, ir mokėjimo tvarka
1. Valstybinio socialinio draudimo fondo valdybos prie Socialinės apsaugos ir darbo ministerijos direktoriaus įgaliota (-os) Valstybinio socialinio draudimo fondo administravimo įstaiga (-os) (toliau – Valstybinio socialinio draudimo fondo administravimo įstaiga):
1) skirdama šio įstatymo 1 straipsnio 2 dalies 1 punkte nurodytas pensijas, išskyrus šio straipsnio 1 dalies 2 punkte nurodytas pensijas (pensijų dalis), už laikotarpį nuo 2022 m. birželio 1 d. iki 2022 m. gruodžio 31 d. ir mokėdama anksčiau paskirtas šias pensijas, jų dydžiams (pensijų dalims) apskaičiuoti taiko pagal šio įstatymo 3 straipsnio 1 dalyje nurodytą papildomo socialinio draudimo pensijų indeksavimo koeficientą indeksuotus socialinio draudimo bazinės pensijos ir pensijų apskaitos vieneto vertės dydžius;
2) mokėdama pensijas, nurodytas Socialinio draudimo pensijų įstatymo 49 straipsnio 7 dalyje, 53 straipsnio 5 dalyje, 58 straipsnio 1 dalyje, 60 straipsnio 1 ir 2 dalyse, taip pat pensijų dalis, nurodytas Socialinio draudimo pensijų įstatymo 45 straipsnio 5 ir 6 dalyse, 46 straipsnio 6 dalyje ir 48 straipsnio 3 dalyje, už laikotarpį nuo 2022 m. birželio 1 d. iki 2022 m. gruodžio 31 d., pensijos dydį (pensijos dalį) papildomai indeksuoja pagal šio įstatymo 3 straipsnio 1 dalyje nurodytą papildomo socialinio draudimo pensijų indeksavimo koeficientą. Mokėdama šiame punkte nurodytas socialinio draudimo netekto darbingumo ar invalidumo pensijas, kurios buvo paskirtos iki 2017 m. gruodžio 31 d. ir kurių dydžiai atnaujinti pagal Socialinio draudimo pensijų įstatymo 59 straipsnio 1 ir 2 dalis, jų dydžiams apskaičiuoti taiko pagal šio įstatymo 3 straipsnio 1 dalyje nurodytą papildomo socialinio draudimo pensijų indeksavimo koeficientą indeksuotą pensijų apskaitos vieneto vertės dydį;
3) skirdama Valstybinių pensijų įstatymo 1 straipsnio 1 dalies 1, 2 ir 4 punktuose nurodytas valstybines pensijas už laikotarpį nuo 2022 m. birželio 1 d. iki 2022 m. gruodžio 31 d. ir mokėdama anksčiau paskirtas šias pensijas, jų dydžiams apskaičiuoti taiko pagal šio įstatymo 3 straipsnio 2 dalies 1 punkte nurodytą papildomo valstybinių pensijų bazės dydžio indeksavimo koeficientą indeksuotą valstybinių pensijų bazės dydį;
4) skirdama pareigūnų ir karių valstybinę netekto darbingumo pensiją, nurodytą Pareigūnų ir karių valstybinių pensijų įstatymo 9 straipsnio 3 dalyje, ir (ar) pareigūnų ir karių valstybinės pensijos priedą už laikotarpį nuo 2022 m. birželio 1 d. iki 2022 m. gruodžio 31 d., taip pat mokėdama anksčiau paskirtą šią pensiją ir (ar) priedą, jų dydžiams apskaičiuoti taiko pagal šio įstatymo 3 straipsnio 1 dalyje nurodytą papildomo socialinio draudimo pensijų indeksavimo koeficientą indeksuotą socialinio draudimo bazinės pensijos dydį.
>>> 2. Valstybinio socialinio draudimo fondo administravimo įstaiga ir Nacionalinė teismų administracija, skirdamos Valstybinių pensijų įstatymo [[1 straipsnio 1 dalies 3 ir 5 punktuose]] nurodytas valstybines pensijas, išskyrus Pareigūnų ir karių valstybinių pensijų įstatymo 9 straipsnio 3 dalyje nurodytas pareigūnų ir karių valstybines netekto darbingumo pensijas ir pareigūnų ir karių valstybinės pensijos priedą, už laikotarpį nuo 2022 m. birželio 1 d. iki 2022 m. gruodžio 31 d. ir mokėdamos anksčiau paskirtas šias pensijas, jų dydžius papildomai indeksuoja pagal šio įstatymo 3 straipsnio 2 dalies 2 punkte nurodytą papildomo valstybinių pensijų indeksavimo koeficientą, pagal kurį indeksuojamos valstybinės pensijos, nurodytos Valstybinių pensijų įstatymo 1 straipsnio 1 dalies 3 ir 5 punktuose.
3. Papildomai indeksuotos pensijos, nurodytos šio įstatymo 1 straipsnio 2 dalies 1 punkte, ir papildomai indeksuotos valstybinės pensijos, nurodytos šio įstatymo 1 straipsnio 2 dalies 2 punkte, kurios mokamos už einamąjį mėnesį, jų gavėjams pradedamos mokėti ne vėliau kaip 2022 m. liepos mėnesį, kartu išmokant nuo 2022 m. birželio 1 d. susidariusią jų nepriemoką (jeigu tokia susidarė). Papildomai indeksuotos pensijos, nurodytos šio įstatymo 1 straipsnio 2 dalies 1 punkte, ir papildomai indeksuotos valstybinės pensijos, nurodytos šio įstatymo 1 straipsnio 2 dalies 2 punkte, kurios mokamos už praėjusį mėnesį, bei pareigūnų ir karių valstybinės pensijos priedas pradedami mokėti nuo 2022 m. liepos mėnesio (už 2022 m. birželio mėnesį).

Cited law (Lietuvos Respublikos valstybinių pensijų įstatymas), 1 straipsnis today:
1 straipsnis. Įstatymo paskirtis
1. Šis įstatymas nustato:
1) Lietuvos Respublikos pirmojo ir antrojo laipsnių valstybinių pensijų, nukentėjusiųjų asmenų valstybinių pensijų, Lietuvos Respublikos Prezidento (toliau – Respublikos Prezidentas) sutuoktinio valstybinių pensijų rūšis ir jų skyrimo, apskaičiavimo, mokėjimo sąlygas, tvarką bei dydžio matą;
2) mokslininkų valstybinių pensijų, skiriamų pagal Lietuvos Respublikos mokslininkų valstybinių pensijų laikinąjį įstatymą, (toliau – mokslininkų valstybinės pensijos) dydžio matą;
3) pareigūnų ir karių valstybinių pensijų, skiriamų pagal Lietuvos Respublikos pareigūnų ir karių valstybinių pensijų įstatymą, (toliau – pareigūnų ir karių valstybinės pensijos), mokslininkų valstybinių pensijų ir teisėjų valstybinių pensijų, skiriamų pagal Lietuvos Respublikos teisėjų valstybinių pensijų įstatymą, (toliau – teisėjų valstybinės pensijos) indeksavimą ir šių valstybinių pensijų mokėjimo su kita valstybine pensija tvarką;
4) pirmojo ir antrojo laipsnių valstybinių pensijų, nukentėjusiųjų asmenų valstybinių pensijų, Respublikos Prezidento sutuoktinio valstybinių pensijų, pareigūnų ir karių valstybinių pensijų ir mokslininkų valstybinių pensijų dydžio ribojimą.
2. Šiame įstatyme vartojamos sąvokos suprantamos taip, kaip apibrėžiamos Lietuvos Respublikos valstybinio socialinio draudimo įstatyme, Lietuvos Respublikos socialinio draudimo pensijų įstatyme, Lietuvos Respublikos asmens su negalia teisių apsaugos pagrindų įstatyme ir Lietuvos Respublikos socialinių paslaugų įstatyme.

### c319f11a4065
Tool says: the cited place does not exist in the other law.
Details: „1 straipsnio 1 dalies 3 ir 5 punktuose“ → Lietuvos Respublikos valstybinių pensijų įstatymas 1 str. 1 d. 5 p.
Reference: „1 straipsnio 1 dalies 3 ir 5 punktuose“ at 4 str. 2 d.
Adopted / register number of the citing law: Lietuvos Respublikos papildomo socialinio draudimo pensijų ir valstybinių pensijų indeksavimo 2022 metais įstatymas

### 695d08d3b171
Tool says: the cited place does not exist in the other law.
Details: „1 straipsnio 1 dalies 3 ir 5 punktuose“ → Lietuvos Respublikos valstybinių pensijų įstatymas 1 str. 1 d. 5 p.
Reference: „1 straipsnio 1 dalies 3 ir 5 punktuose“ at 4 str. 2 d.
Adopted / register number of the citing law: Lietuvos Respublikos papildomo socialinio draudimo pensijų ir valstybinių pensijų indeksavimo 2022 metais įstatymas

---

## Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį
Citing article, whole:
8 straipsnis. Nusikaltimai, už kuriuos nuteistiems asmenims amnestija netaikoma
>>> ¶1 Amnestija netaikoma asmenims, nuteistiems už: genocidą pagal Įstatymą „Dėl atsakomybės už Lietuvos gyventojų genocidą“ (nuteistiems iki Baudžiamojo kodekso 71 straipsnio įsigaliojimo), itin pavojingus valstybinius nusikaltimus (Baudžiamojo kodekso 62–71 straipsniai); banditizmą (Baudžiamojo kodekso 75 straipsnis); masines riaušes (Baudžiamojo kodekso 78 straipsnis); neteisėto užsieniečių gabenimo per Lietuvos Respublikos valstybės sieną arba neteisėtai valstybės sieną perėjusių užsieniečių slėpimo ar gabenimo Lietuvos Respublikoje organizavimą (Baudžiamojo kodekso 82^1 straipsnio 3 dalis); susisiekimo kelių ir transporto priemonių sugadinimą (Baudžiamojo kodekso 85 straipsnio 2 ir 3 dalys); tyčinį nužudymą (Baudžiamojo kodekso 104 straipsnis); tyčinį nužudymą sunkinančiomis aplinkybėmis (Baudžiamojo kodekso 105 straipsnis); išžaginimą (Baudžiamojo kodekso 118 straipsnio 2 ir 4 dalys); įkaitų paėmimą (Baudžiamojo kodekso 131^1 straipsnio 2 dalis); prekybą žmonėmis (Baudžiamojo kodekso 131^3 straipsnis); kėsinimąsi į policininko ar policijos rėmėjo gyvybę (Baudžiamojo kodekso 203^1 straipsnis); nusikalstamą susivienijimą (Baudžiamojo kodekso 227^1 straipsnio 2 dalis); teroro aktą (Baudžiamojo kodekso 227^3 straipsnis); neteisėtą stipriai veikiančių ar nuodingųjų medžiagų gaminimą arba realizavimą (Baudžiamojo kodekso 232 straipsnio 2 dalis); neteisėtą psichotropinių ar narkotinių medžiagų gaminimą, įsigijimą, laikymą, gabenimą, siuntimą, pardavimą ar kitokį platinimą (Baudžiamojo kodekso 232^1 straipsnio 4 ir 5 dalys); psichotropinių ar narkotinių medžiagų grobimą (Baudžiamojo kodekso 232^2 straipsnio 2 ir 3 dalys); lenkimą vartoti psichotropines ar narkotines medžiagas (Baudžiamojo kodekso 232^5 straipsnio 2 ir 3 dalys); radioaktyviųjų medžiagų grobimą (Baudžiamojo kodekso 234^2 straipsnis); nusikalstamų grupių ginklavimą (Baudžiamojo kodekso 234^4 straipsnis); orlaivio nuvarymą (Baudžiamojo kodekso 249^2 straipsnis); plėšimą (Baudžiamojo kodekso 272 straipsnio 2 ir 3 dalys); turto prievartavimą (Baudžiamojo kodekso 273 straipsnio 3 dalis); kyšio priėmimą (Baudžiamojo kodekso 282 straipsnio 3 dalis); kontrabandą (Baudžiamojo kodekso 312 straipsnio 3 dalis); karo nusikaltimus (Baudžiamojo kodekso [[333–339 straipsniai]]).

### 69a108cda7e8
Tool says: the reference is older than the law that has this title today.
Details: „333–339 straipsniai“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas 333
Reference: „333–339 straipsniai“ at 8 str. 1 d.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį

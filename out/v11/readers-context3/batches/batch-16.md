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
2) Lietuvos Respublikos žemės ūkio produkciją gaminančių ir paslaugas žemės ūkiui teikiančių įmonių atleidimo nuo juridinių asmenų pelno mokesčio įstatymas (Žin., 1997, N […]
>>> 3) Lietuvos Respublikos žemės ūkio produkciją gaminančių ir paslaugas žemės ūkiui teikiančių ūkinių bendrijų ir individualių (personalinių) įmonių atleidimo nuo fizinių asmenų pajamų mokesčio įstatymas (Žin., 1997, Nr. 117-2999).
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

### adc35b580786
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2003-01-01: Lietuvos Respublikos žemės ūkio produkciją gaminančių ir paslaugas žemės ūkiui teikiančių ūkinių bendrijų ir i
Register: the cited law is not in force since 2003-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos žemės ūkio produkciją gaminančių ir paslaugas žemės ūkiui teikiančių ūkinių bendrijų ir individualių (personalinių) įmonių atleidimo nuo fizinių asmenų pajamų mokesčio įstatymas; būsena – negalioja; priimtas 1997-12-09; įsigaliojo 1997-12-24; nebegalioja nuo 2003-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.519867075547). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos pelno mokesčio įstatymas

---

## Lietuvos Respublikos valstybės įmonės Ignalinos atominės elektrinės darbuotojų papildomų užimtumo ir socialinių garantijų įstatymas
Citing article, whole:
8 straipsnis. Išeitinės išmokos ir papildomos išeitinės išmokos skyrimas
>>> 1. Pagal Darbo kodekso [[57 straipsnio 1 dalies 1 punktą]] iš darbo atleistiems darbuotojams skiriamos ir išmokamos Darbo kodekso [[57 straipsnio 8 ir 9 dalyse]] numatytos išeitinės išmokos bei papildomos išeitinės išmokos Vyriausybės arba jos įgaliotos institucijos nustatyta tvarka. Papildomų išeitinių išmokų dydis, atsižvelgiant į darbuotojų nepertraukiamąjį darbo stažą Ignalinos AE:
1) kai darbo stažas nuo 5 iki 10 metų, – trijų darbuotojo vidutinių darbo užmokesčių dydžio;
2) kai darbo stažas nuo 10 iki 15 metų, – keturių darbuotojo vidutinių darbo užmokesčių dydžio;
3) kai darbo stažas nuo 15 iki 20 metų, – penkių darbuotojo vidutinių darbo užmokesčių dydžio;
4) kai darbo stažas didesnis kaip 20 metų, – šešių darbuotojo vidutinių darbo užmokesčių dydžio.
2. Jeigu atleistam iš darbo darbuotojui buvo išmokėta papildoma išeitinė išmoka ir jis vėl buvo priimtas dirbti į Ignalinos AE, vėl jį atleidus iš darbo, papildoma išeitinė išmoka neskiriama.

### 22ccd38c7c6b
Tool says: the reference is older than the law that has this title today.
Details: „57 straipsnio 1 dalies 1 punktą“ → Lietuvos Respublikos darbo kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas darbo kodekso
Reference: „57 straipsnio 1 dalies 1 punktą“ at 8 str. 1 d.
Register: the law that has this title today is in force since 2017-07-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos darbo kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas; būsena – galioja; priimtas 2016-09-14; įsigaliojo 2017-07-01; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/f6d686707e7011e6b969d7ae07280e89). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos valstybės įmonės Ignalinos atominės elektrinės darbuotojų papildomų užimtumo ir socialinių garantijų įstatymas

### 9553f8dfc452
Tool says: the reference is older than the law that has this title today.
Details: „57 straipsnio 8 ir 9 dalyse“ → Lietuvos Respublikos darbo kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas darbo kodekso
Reference: „57 straipsnio 8 ir 9 dalyse“ at 8 str. 1 d.
Register: the law that has this title today is in force since 2017-07-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos darbo kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas; būsena – galioja; priimtas 2016-09-14; įsigaliojo 2017-07-01; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/f6d686707e7011e6b969d7ae07280e89). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos valstybės įmonės Ignalinos atominės elektrinės darbuotojų papildomų užimtumo ir socialinių garantijų įstatymas

---

## Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį
Citing article, whole:
7 straipsnis. Nusikaltimai, už kuriuos nuteistiems asmenims ribojamas amnestijos taikymas
>>> ¶1 Šio Įstatymo 1 straipsnio 1 dalies 2 punkte, 4 straipsnio 1 dalyje ir 5 straipsnyje nustatytais atvejais ir sąlygomis amnestija netaikoma asmenims, nuteistiems laisvės atėmimu už šiuos nusikaltimus: piktnaudžiavimą oficialiais įgaliojimais (Baudžiamojo kodekso 74^2 straipsnis); neteisėtą užsieniečių gabenimą per Lietuvos Respublikos valstybės sieną arba neteisėtai valstybės sieną perėjusių užsieniečių gabenimą Lietuvos Respublikos teritorijoje (Baudžiamojo kodekso 82^1 straipsnio 2 dalis); susisiekimo kelių ir transporto priemonių sugadinimą (Baudžiamojo kodekso 85 straipsnio 1 dalis); tyčinį sunkų kūno sužalojimą, užkrėtimą liga ar kitokį susargdinimą (Baudžiamojo kodekso 111 straipsnis); išžaginimą (Baudžiamojo kodekso 118 straipsnio 1 ir 3 dalys); tvirkinamuosius veiksmus (Baudžiamojo kodekso 121 straipsnis); įkaitų paėmimą (Baudžiamojo kodekso 131^1 straipsnio 1 dalis); chuliganizmą (Baudžiamojo kodekso 225 straipsnio 3 dalis); nusikalstamą susivienijimą (Baudžiamojo kodekso 227^1 straipsnio 1 dalis); neteisėtą psichotropinių ar narkotinių medžiagų gaminimą, įsigijimą, laikymą, gabenimą, siuntimą, pardavimą ar kitokį platinimą (Baudžiamojo kodekso 232^1 straipsnio 3 dalis); psichotropinių ar narkotinių medžiagų grobimą (Baudžiamojo kodekso 232^2 straipsnio 1 dalis); lindynių psichotropinėms ar narkotinėms medžiagoms vartoti organizavimą ar laikymą (Baudžiamojo kodekso [[232^4 straipsnis]]); lenkimą vartoti psichotropines ar narkotines medžiagas (Baudžiamojo kodekso 232^5 straipsnio 1 dalis); šaunamojo ginklo, šaudmenų, sprogmenų ar sprogstamųjų medžiagų grobimą (Baudžiamojo kodekso 234^1 straipsnis); vagystę (Baudžiamojo kodekso 271 straipsnio 4 dalis); plėšimą (Baudžiamojo kodekso 272 straipsnio 1 dalis); turto prievartavimą (Baudžiamojo kodekso 273 straipsnio 1 ir 2 dalys); sukčiavimą (Baudžiamojo kodekso 274 straipsnio 3 dalis); turto pasisavinimą arba iššvaistymą (Baudžiamojo kodekso 275 straipsnio 3 dalis); turto sunaikinimą ar sužalojimą tyčia (Baudžiamojo kodekso 278 straipsnio 2 dalis); kyšio priėmimą (Baudžiamojo kodekso 282 straipsnio 1 ir 2 dalys); kontrabandą (Baudžiamojo kodekso 312 straipsnio 2 dalis).

### e09644afb81f
Tool says: the reference is older than the law that has this title today.
Details: „232^4 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas 232^4
Reference: „232^4 straipsnis“ at 7 str. 1 d.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį

---

## Lietuvos Respublikos įstatymas dėl darbuotojų dalyvavimo priimant sprendimus Europos bendrovėse
Citing article, whole:
11 straipsnis. Specialiojo derybų komiteto sudarymas
1. Jei steigime dalyvaujančios bendrovės, susijusios kontroliuojamosios bendrovės buveinė yra Lietuvos Respublikoje ar Lietuvos Respublikoje veikia susijęs padalinys, specialiojo derybų komiteto narį (narius) iš Lietuvos Respublikos skiria atitinkamai tos bendrovės ar to padalinio darbuotojai ar jų atstovai. Jei Lietuvos Respublikoje buveinę turi kelios steigime dalyvaujančios bendrovės, susijusios kontroliuojamosios bendrovės ir (ar) veikia vienas ar keli susiję padaliniai, specialiojo derybų komiteto narys (nariai) skiriamas visų tų bendrovių ir (ar) padalinių darbuotojų ar jų atstovų bendru sutarimu.
2. Jei Lietuvos Respublikoje buveinę turinčios steigime dalyvaujančios bendrovės, susijusios bendrovės ar joje veikiančio susijusio padalinio darbuotojų atstovai per 30 dienų nuo šio įstatymo 9 straipsnio 2 dalyje numatytos informacijos pateikimo nepaskiria specialiojo derybų komiteto nario (narių), specialiojo derybų komiteto narys (nariai) renkamas slaptu balsavimu visuotiniame darbuotojų kolektyvo susirinkime. Jį sušaukti gali bet kuris darbuotojų atstovas. Ta pati tvarka taikoma ir tada, jei tame padalinyje arba toje bendrovėje nėra darbuotojų atstovų, bet tokiu atveju sušaukti darbuotojų kolektyvo susirinkimą privalo bendrovės valdymo ar administravimo organas arba padalinio vadovas.
3. Jei Lietuvos Respublikoje buveinę turi kelios steigime dalyvaujančios bendrovės, susijusios kontroliuojamosios bendrovės ir (ar) Lietuvos Respublikoje veikia vienas ar keli susiję padaliniai, ir šių bendrovių ir (ar) padalinių darbuotojų atstovai tarpusavyje per 30 dienų nuo šio įstatymo 9 straipsnio 2 dalyje numatytos informacijos pateikimo nesusitarė dėl specialiojo derybų komiteto nario (narių) iš Lietuvos Respublikos skyrimo arba jei bent vienoje kurioje buveinę Lietuvos Respublikoje turinčioje steigime dalyvaujančioje bendrovėje, susijusioje kontroliuojamojoje bendrovėje ar Lietuvos Respublikoje veikiančiame susijusiame padalinyje nėra darbuotojų atstovų, toks narys (nariai) renkamas slaptu balsavimu bendrojoje bendrovių ir (ar) padalinių darbuotojų delegatų konferencijoje. Joje kiekvienai dešimčiai bendrovės ar padalinio darbuotojų atstovauja vienas delegatas. Konferenciją turi sušaukti atitinkamai bendrovės valdymo arba administravimo organas ar padalinio, kuriame dirba didžiausias darbuotojų skaičius, apskaičiuotas šio įstatymo nustatyta tvarka, valdymo ar administravimo organas arba padalinio vadovas.
>>> 4. Visuotiniam darbuotojų kolektyvo susirinkimui ir bendrajai bendrovių ir (ar) padalinių darbuotojų delegatų konferencijai mutatis mutandis taikomos Lietuvos Respublikos darbo kodekso [[62 straipsnio 5 dalies]] nuostatos.
5. Steigime dalyvaujančių bendrovių, susijusių kontroliuojamųjų bendrovių administravimo ar valdymo organai bei susijusių padalinių vadovai privalo suteikti techninę pagalbą organizuojant visuotinį darbuotojų kolektyvo susirinkimą ar bendrąją bendrovių ir (ar) padalinių darbuotojų delegatų konferenciją.
6. Specialiojo derybų komiteto nariai nuo kitose valstybėse narėse buveinę turinčių steigime dalyvaujančių bendrovių, susijusių kontroliuojamųjų bendrovių ar jose veikiančių susijusių padalinių darbuotojų yra skiriami ar renkami pagal tų valstybių narių teisės aktus ir (ar) nusistovėjusią tvarką.
7. Šiame straipsnyje nustatyta tvarka taikoma ir skiriant ar renkant naujus specialiojo derybų komiteto narius.

### a45550d863af
Tool says: the reference is older than the law that has this title today.
Details: „62 straipsnio 5 dalies“ → Lietuvos Respublikos darbo kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas darbo kodekso
Reference: „62 straipsnio 5 dalies“ at 11 str. 4 d.
Register: the law that has this title today is in force since 2017-07-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos darbo kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas; būsena – galioja; priimtas 2016-09-14; įsigaliojo 2017-07-01; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/f6d686707e7011e6b969d7ae07280e89). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl darbuotojų dalyvavimo priimant sprendimus Europos bendrovėse

---

## Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį
Citing article, whole:
8 straipsnis. Nusikaltimai, už kuriuos nuteistiems asmenims amnestija netaikoma
>>> ¶1 Amnestija netaikoma asmenims, nuteistiems už: genocidą pagal Įstatymą „Dėl atsakomybės už Lietuvos gyventojų genocidą“ (nuteistiems iki Baudžiamojo kodekso 71 straipsnio įsigaliojimo), itin pavojingus valstybinius nusikaltimus (Baudžiamojo kodekso 62–71 straipsniai); banditizmą (Baudžiamojo kodekso 75 straipsnis); masines riaušes (Baudžiamojo kodekso 78 straipsnis); neteisėto užsieniečių gabenimo per Lietuvos Respublikos valstybės sieną arba neteisėtai valstybės sieną perėjusių užsieniečių slėpimo ar gabenimo Lietuvos Respublikoje organizavimą (Baudžiamojo kodekso [[82^1 straipsnio 3 dalis]]); susisiekimo kelių ir transporto priemonių sugadinimą (Baudžiamojo kodekso 85 straipsnio 2 ir 3 dalys); tyčinį nužudymą (Baudžiamojo kodekso 104 straipsnis); tyčinį nužudymą sunkinančiomis aplinkybėmis (Baudžiamojo kodekso 105 straipsnis); išžaginimą (Baudžiamojo kodekso 118 straipsnio 2 ir 4 dalys); įkaitų paėmimą (Baudžiamojo kodekso 131^1 straipsnio 2 dalis); prekybą žmonėmis (Baudžiamojo kodekso 131^3 straipsnis); kėsinimąsi į policininko ar policijos rėmėjo gyvybę (Baudžiamojo kodekso 203^1 straipsnis); nusikalstamą susivienijimą (Baudžiamojo kodekso 227^1 straipsnio 2 dalis); teroro aktą (Baudžiamojo kodekso 227^3 straipsnis); neteisėtą stipriai veikiančių ar nuodingųjų medžiagų gaminimą arba realizavimą (Baudžiamojo kodekso 232 straipsnio 2 dalis); neteisėtą psichotropinių ar narkotinių medžiagų gaminimą, įsigijimą, laikymą, gabenimą, siuntimą, pardavimą ar kitokį platinimą (Baudžiamojo kodekso 232^1 straipsnio 4 ir 5 dalys); psichotropinių ar narkotinių medžiagų grobimą (Baudžiamojo kodekso 232^2 straipsnio 2 ir 3 dalys); lenkimą vartoti psichotropines ar narkotines medžiagas (Baudžiamojo kodekso 232^5 straipsnio 2 ir 3 dalys); radioaktyviųjų medžiagų grobimą (Baudžiamojo kodekso 234^2 straipsnis); nusikalstamų grupių ginklavimą (Baudžiamojo kodekso 234^4 straipsnis); orlaivio nuvarymą (Baudžiamojo kodekso 249^2 straipsnis); plėšimą (Baudžiamojo kodekso 272 straipsnio 2 ir 3 dalys); turto prievartavimą (Baudžiamojo kodekso 273 straipsnio 3 dalis); kyšio priėmimą (Baudžiamojo kodekso 282 straipsnio 3 dalis); kontrabandą (Baudžiamojo kodekso 312 straipsnio 3 dalis); karo nusikaltimus (Baudžiamojo kodekso 333–339 straipsniai).

### d07d8faf96e4
Tool says: the reference is older than the law that has this title today.
Details: „82^1 straipsnio 3 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas 82^1
Reference: „82^1 straipsnio 3 dalis“ at 8 str. 1 d.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį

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

## Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymas
Citing article, long: the part in question whole, the rest shortened:
79 straipsnis. Netekę galios įstatymai
Įsigaliojus šiam įstatymui, pripažinti netekusiais galios:
1) Lietuvos Respublikos savanoriškosios krašto apsaugos tarnybos įstatymas (Žin., 1991, Nr.4-106);
>>> 2) Lietuvos Respublikos krašto apsaugos tarnybos įstatymas (Žin., 1996, Nr. 101-2302);
3) Lietuvos Respublikos krašto apsaugos tarnybos įstatymo 6 straipsnio pakeitimo įstatymas (Žin., 1997, Nr.30-705);
>>> 4) Lietuvos Respublikos krašto apsaugos tarnybos įstatymo [[40 straipsnio]] įgyvendinimo įstatymas (Žin., 1997, Nr.41-990).
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS VALDAS ADAMKUS
Lietuvos Respublikos
krašto apsaugos sistemos organizavimo
ir karo tarnybos įstatymo
1 priedas
profesinės karo tarnybos karių tarnybiniO atlyginimO KOEFICIENTAI
Eil. Nr.
Karių laipsniai
Koeficientas (pareiginės algos (atlyginimo) baziniais dydžiais)
tarnybos metai pagal laipsnį
1-ieji
2-ieji
3-ieji
4-ieji
5-ieji ir tolesni
1.
Generolas, admirolas
3,72
3,72
3,72
3,72
3,72
2.
Generolas leitenantas, viceadmirolas
3,48
3,51
3,51
3,51
3,51
3.
Generolas majoras, kontradmirolas
3,16
3,19
3,19
3,19
3,19
4.
Brigados generolas, flotilės admirolas
2,86
2,89
2,89
2,89
2,89
5.
Pulkininkas, jūrų kapitonas
2,49
2,52
2,55
2,58
2,58
6.
Pulkininkas leitenantas, komandoras
2,13
2,16
2,19
2,22
2,25
7.
Majoras, komandoras leitenantas
1,87
1,90
1,93
1,96
1,99
8.
Kapitonas, kapitonas leitenantas
1,63
1,65
1,67
1,69
1,69
9.
Vyresnysis leitenantas
1,46
1,48
1,50
1,50
1,50
10.
Leitenantas
1,22
1,24
1,24
1,24
1,24
11.
Seržantas majoras, vyresnysis laivūnas
1,81
1,84
1,87
1,87
1,87
12.
Viršila, laivūnas
1,52
1,54
1,56
1,56
1,56
13.
Štabo seržantas, štabo laivūnas, štabo seržantas specialistas, štabo laivūnas specialistas
1,36
1,38
1,40
1,40
1,40
14.
Vyresnysis seržantas, vyresnysis seržantas specialistas
1,25
1,27
1,29
1,29
1,29
15.
Seržantas, seržantas specialistas
1,12
1,14
1,14
1,14
1,14
16.
Grandinis
1,06
1,08
1,08
1,08
1,08
17.
Vyresnysis eilinis, vyresnysis jūreivis
0,97
0,97
0,97
0,97
0,97
18.
Eilinis, jūreivis
0,89
0,89
0,89
0,89
0,89
19.
Jaunesnysis eilinis, jaunesnysis jūreivis
0,87
0,87
0,87
0,87
0,87
_______________________
Priedo pakeitimai:
Lietuvos Respublikos
krašto apsaugos sistemos organizavimo
ir karo tarnybos įstatymo
2 priedas
PROFESINĖS KARO TARNYBOS KARIŲ TIESIOGIAI VYKDOMOS PAREIGOS, SUSIJUSIOS SU YPATINGA SPECIFIKA, UŽDUOTYS, KURIOMS ATLIKTI REIKIA YPATINGOS PSICHOLOGINĖS IR FIZINĖS IŠTVERM […]
1. Profesinės karo tarnybos karių tiesiogiai vykdomos pareigos, susijusios su ypatinga specifika
Koeficientas (pareiginės algos (atlyginimo) baziniais dydžiais)
1.1. Specialiosios operacijos ir karinis rengimasis joms
0,27– 0,57
1.2. Specialiosios žvalgybos ir karinis rengimasis joms
0,27–0,32
1.3. Skrydžiai orlaivio įgulos sudėtyje
0,11–0,21
1.4. Pratybos ir kovinis budėjimas kartu su laivo įgula
0,11–0,21
1.5. Nardymas ir kiti veiksmai po vandeniu
0,11–0,21
1.6. Išminavimo ir sprogdinimo darbai
0,11–0,21
1.7. Šuoliai parašiutu
0,11–0,21
1.8. Nusileidimas iš sraigtasparnių virve
0,11–0,21
1.9. Nusileidimas virve nuo aukštų objektų / kopimas virve į juos
0,11–0,21
1.10. Laivų šturmas (iš vandens)
0,11–0,21
1.11. Persikėlimas per gilias (nuo 2 m) vandens kliūtis
0,11–0,21
1.12. Tiesioginis Lietuvos Respublikos oro erdvės stebėjimas, ginkluotės valdymas ir kontroliavimas kovinio budėjimo metu
0,11–0,21
2. Užduotys, kurioms atlikti reikia ypatingos psichologinės ir fizinės ištvermės
Koeficientas
(pareiginės algos (atlyginimo) baziniais dydžiais)
2.1. Lauko pratybos kareivinių režimu
0,8
2.2. Pagalba kitoms valstybės ir savivaldybių institucijoms
0,32
2.3. Tarnyba kareivinių režimu aukštesniu negu įprastiniu budrumo lygiu
0,27
2.4. Budėjimas greitojo reagavimo pajėgose
0,11
2.5. Budėjimas taikos meto užduočių vykdymo pajėgose
0,11
2.6. Tarnybinių užduočių vykdymas ne trumpiau nei 5 tarnybos dienas kitoje tarnybos vietovėje Lietuvos Respublikoje
0,11
_______________________
Papildyta priedu:
Priedo pakeitimai:
Lietuvos Respublikos
krašto apsaugos sistemos organizavimo
ir karo tarnybos įstatymo
3 priedas
PROFESINĖS KARO TARNYBOS KARIŲ, KARIŲ SAVANORIŲ AR KITŲ SAVANORIŠKOS NENUOLATINĖS KARO TARNYBOS KARIŲ KIEKVIENŲ
5 METŲ TARNYBOS IŠMOKŲ DYDŽIAI
Eil.
Nr.
Ištarnauta metų pagal profesinės karo tarnybos arba kario savanorio ir kitą savanoriškos nenuolatinės karo tarnybos sutartį
Paskutinių 5 metų profesinės karo tarnybos karių, karių savanorių ar kitų savanoriškos nenuolatinės karo tarnybos karių išmokų koeficientai (baziniais dydžiais), priklaus […]
profesinės karo tarnybos karių išmokų dydžiai
karių savanorių ir kitų savanoriškos nenuolatinės karo tarnybos karių išmokų dydžiai
puikiai
labai gerai
gerai
puikiai
labai gerai
gerai
1.
5 metai
3,13
2,09
1,05
0,63
0,42
0,21
2.
10 metų
3,34
2,30
1,26
0,84
0,63
0,42
3.
15 metų
3,55
2,51
1,46
1,05
0,84
0,63
4.
20 metų
3,76
2,71
1,67
1,26
1,05
0,84
5.
25 metai
3,96
2,92
1,88
1,46
1,26
1,05
6.
30 metų
4,17
3,13
2,09
1,67
1,46
1,26
7.
35 metai
4,38
3,34
2,30
1,88
1,67
1,46
8.
40 metų
4,59
3,55
2,51
2,09
1,88
1,67
____________________
Papildyta priedu:
Priedo pakeitimai:
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 14, 36, 55 STRAIPSNIŲ PAPILDYMO ĮSTATYMAS
2.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 2, 3, 10, 11, 13, 25, 26, 28, 31, 34, 38, 39, 40, 43, 45, 46, 48, 50, 53, 54, 55, 56, […]
3.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 11, 20, 21, 25, 36, 38, 39, 40, 42, 63, 71, 72, 73, 74, 75, 77(1) STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATY […]
4.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 3, 14 IR 18 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja nuo 2000 m. lapkričio 1 d.
5.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 38 STRAIPSNIO PAKEITIMO ĮSTATYMAS
6.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 9 STRAIPSNIO PAPILDYMO ĮSTATYMAS
7.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 2, 5, 7, 9, 10, 18, 31, 42, 48, 59, 60, 61, 68, 72 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
8.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 66 IR 67 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šis Įstatymas įsigalioja kartu su Lietuvos Respublikos baudžiamuoju kodeksu (Žin., 2000, Nr. 89-2741) ir Lietuvos Respublikos baudžiamojo proceso kodeksu (Žin., 2002, Nr. […]
9.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 10, 13, 25, 55, 60, 71, 72, 73, 74, 75, 77(1) STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
10.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 2 STRAIPSNIO PAKEITIMO ĮSTATYMAS
11.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBĖS TARNYBOS ĮSTATYMO, VIDAUS TARNYBOS STATUTO, BIUDŽETINIŲ ĮSTAIGŲ ĮSTATYMO, DIPLOMATINĖS TARNYBOS ĮSTATYMO, KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS […]
Šis įstatymas įsigalioja nuo 2005 m. sausio 1 d.
12.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 2, 3, 5, 7, 9, 10, 11, 12, 13, 14, 16, 20, 21, 28, 34, 36, 38, 39, 42, 44, 45, 49, 52, 53, 54, 55, 62, 67, […]
13.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 68 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja nuo 2005 m. kovo 1 d.
Jeigu profesinės karo tarnybos kariams, esantiems vaiko priežiūros, kol jam sueis vieni metai, atostogose, pagal šio įstatymo nuostatas apskaičiuota 70 procentų vidutinio […]
14.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 59 STRAIPSNIO PAKEITIMO IR PAPILDYMO ĮSTATYMAS
15.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 13, 23 IR 24 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
16.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 77(1) STRAIPSNIO PAKEITIMO ĮSTATYMAS
17.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 2, 7, 10, 16, 18, 21, 24, 28, 36, 46, 49, 50, 52, 53, 56, 59, 65, 67, 68, 77(1) STRAIPSNIŲ, PENKTOJO SKIRS […]
Šis įstatymas įsigalioja nuo 2006 m. liepos 1 d., išskyrus šio straipsnio 2 dalyje nurodytas nuostatas.
Šio įstatymo 5 straipsnis įsigalioja nuo 2006 m. spalio 1 d.
Įsigaliojus šiam įstatymui, profesinės karo tarnybos kariams, esantiems vaiko priežiūros, kol jam sueis vieni metai, atostogose, apskaičiuotos sumos perskaičiuojamos vado […]
18.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 77(1) STRAIPSNIO PAKEITIMO ĮSTATYMAS
19.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 22, 72 IR 73 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
20.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 68 STRAIPSNIO PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šis įstatymas įsigalioja 2008 m. sausio 1 d.
Įsigaliojus šiam įstatymui, profesinės karo tarnybos kariams iki tol mokama išmoka pagal Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstat […]
Profesinės karo tarnybos kariams, esantiems vaiko priežiūros atostogose (nepaisant to, ar vaiko priežiūros atostogos tęsiamos, ar suteikiamos iš naujo), kuriems išmokos m […]
21.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 28, 34 IR 41 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
22.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 9, 10, 11, 13, 14, 15, 16, 52, 54 IR 57 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
23.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 2, 5, 12, 18 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO BEI ĮSTATYMO PAPILDYMO 18(1) STRAIPSNIU ĮSTATYMAS
Šis įstatymas įsigalioja 2009 m. sausio 1 d.
24.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 68 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2008 m. liepos 1 d.
Profesinės karo tarnybos kariams, kuriems išmokų mokėjimas vaiko priežiūros atostogų laikotarpiu buvo nutrauktas dėl to, kad jiems buvo paskirta tokia išmoka už kitą vaik […]
25.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 7, 9, 10 IR 15 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2009 m. liepos 1 d.
26.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 3, 9, 14 IR 42 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2010 m sausio 1 d.
28.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 18 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2010 m. liepos 1 d.
29.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 2, 3, 10, 11, 16, 17, 18, 21, 22, 28, 29, 31, 32, 33, 34, 36, 38, 42, 44, 45, 50, 52, 53, 54, 55, 59, 62,  […]
Šio įstatymo 12, 14, 20, 22, 23, 24 straipsniai, 25 straipsnio 1 dalis, 34 ir 35 straipsniai įsigalioja 2011 m. sausio 1 d.
Šio įstatymo 31 straipsnis įsigalioja 2012 m. sausio 1 d.
30.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 68 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šio įstatymo nuostatos dėl nėštumo ir gimdymo atostogų, tėvystės atostogų ir vaiko priežiūros atostogų laikotarpiais pareigūnams mokamų išmokų įsigalioja 2011 m. liepos 1 […]
Šio įstatymo nuostatos dėl laikinojo nedarbingumo laikotarpiu pareigūnams mokamų išmokų įsigalioja 2010 m. rugpjūčio 1 d.
Šio įstatymo nuostatos taikomos po šio įstatymo įsigaliojimo skiriamoms išmokoms.
31.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 48 STRAIPSNIO PAKEITIMO ĮSTATYMAS
32.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 9, 10, 13, 14, 54, 57 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO IR 15 STRAIPSNIO PRIPAŽINIMO NETEKUSIU GALIOS ĮSTA […]
33.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 9 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2011 m. liepos 1 d.
34.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 2, 10, 11, 13, 17, 21, 22, 23, 28, 29, 30, 31, 32, 34, 36, 37, 38, 44, 47, 48, 49, 50, 54, 55, 59, 60, 62, […]
Šis įstatymas, išskyrus 38 straipsnį, įsigalioja 2011 m. rugsėjo 1 d.
35.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 38 IR 43 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
36.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 68 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šio įstatymo nuostatos taikomos apskaičiuojant ligos pašalpas nuo 2012 m. sausio 1 d.
37.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 2, 3, 9, 10, 25, 60, 63, 72, 73, 74 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO BEI 77(1) STRAIPSNIO PRIPAŽINIMO NET […]
Šio įstatymas įsigalioja 2013 m. sausio 1 d.
38.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 2, 9, 20, 36, 50, 55, 59, 60, 63, 64, 65, 68, 71, 72, 77, 77(2) STRAIPSNIŲ PAKEITIMO IR PAPILDYMO IR ĮSTAT […]
Šis įstatymas, išskyrus 19 straipsnio 3 ir 4 dalis, įsigalioja 2013 m. sausio 1 d.
Šio įstatymo 19 straipsnio 3 dalis įsigalioja įsigaliojus šio įstatymo 19 straipsnio 4 dalyje numatytam (numatytiems) įstatymui (įstatymams).
39.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 68 STRAIPSNIO PAKEITIMO ĮSTATYMAS
40.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 36 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Profesinės karo tarnybos kariai, kuriems iki šio įstatymo įsigaliojimo, vadovaujantis Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo […]
41.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 42 IR 43 STRAIPSNIŲ PAPILDYMO IR PAKEITIMO ĮSTATYMAS
42.
Lietuvos Respublikos Seimas, Įstatymas
KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 69 STRAIPSNIO PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šis įstatymas, išskyrus 3 straipsnį, įsigalioja 2014 m. sausio 1 d.
43.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO NR. VIII-723 8 STRAIPSNIO PAKEITIMO ĮSTATYMAS
*** Pabaiga ***
Konstitucinio Teismo nutarimai:
1.
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2002-07-02, Žin., 2002, Nr. 69-2832 (2002-07-05)
DĖL LIETUVOS RESPUBLIKOS KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO 48 STRAIPSNIO 2 DALIES ATITIKTIES LIETUVOS RESPUBLIKOS KONSTITUCIJAI
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 38, 45, 70 ir 73 straipsnių pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 67 straipsnio pakeitimo įstatymas
3.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 3 ir 14 straipsnių pakeitimo įstatymas
4.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 10, 18 ir 25 straipsnių pakeitimo įstatymas
5.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 73, 74 ir 75 straipsnių pakeitimo ir 77 straipsnio pripažinimo netekusiu […]
6.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 67 straipsnio pakeitimo įstatymas
7.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 64 ir 68 straipsnių pakeitimo įstatymas
8.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 46 straipsnio pakeitimo įstatymas
9.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 26 ir 72 straipsnių pakeitimo įstatymas
10.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 13, 18, 20, 28, 29, 31, 35, 38, 54, 56, 59, 60, 61, 62, 63, 65, 65-1, 67 […]
11.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 65 ir 65-1 straipsnių pakeitimo įstatymas
12.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 56 straipsnio pakeitimo įstatymas
13.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 42 straipsnio pakeitimo įstatymas
14.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 2, 35, 42, 44, 49, 59, 60, 61, 62, 63, 64, 65-1, 69 straipsnių pakeitimo […]
15.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 10-1, 11 ir 59 straipsnių pakeitimo įstatymas
16.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 65, 66, 67, 68, 70 ir 72 straipsnių pakeitimo įstatymas
17.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 2, 12, 13, 18, 20, 21, 28, 29, 44, 53, 55, 59, 62, 65, 65-1, 67, 68 ir 7 […]
18.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 65, 66, 67, 68, 70 ir 72 straipsnių pakeitimo įstatymo Nr. XII-2510 7 st […]
19.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 2, 31, 32, 32-1, 35, 36, 45, 47, 53, 54, 60, 63-1, 64 straipsnių pakeiti […]
20.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 3, 9, 10, 11, 13, 14, 54 ir 57 straipsnių pakeitimo įstatymas
21.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 10 straipsnio pakeitimo įstatymas
22.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 3 straipsnio pakeitimo įstatymas
23.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 1, 10, 42, 58, 59, 60, 61, 63, 65, 65-1, 67, 68, 69, 70, 72, 77-2 straip […]
24.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 63 straipsnio pakeitimo įstatymas
25.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 1, 10, 42, 58, 59, 60, 61, 63, 65, 65-1, 67, 68, 69, 70, 72, 77-2 straip […]
26.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 60, 61-1 ir 67 straipsnių pakeitimo įstatymas
27.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 1, 2, 5, 9, 10, 25, 60, 61-1, 63, 65, 65-1 straipsnių ir šeštojo skirsni […]
28.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 42 straipsnio pakeitimo įstatymas
29.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 2 ir 18 straipsnių pakeitimo įstatymas
30.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 10, 10-1 ir 11 straipsnių pakeitimo įstatymas
31.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 2, 8, 10, 10-1, 13, 21, 22, 23, 28, 29, 32-1, 34, 35, 36, 37, 38, 43, 44 […]
32.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr.VIII-723 3, 14 ir 18 straipsnių pakeitimo įstatymas
33.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 papildymo 5-1 straipsniu ir 65 straipsnio pakeitimo įstatymas
34.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 3, 9, 59, 60 ir 69 straipsnių pakeitimo ir Įstatymo papildymo 10-2 strai […]
35.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 3, 12, 13, 14, 17, 21, 23 ir 67 straipsnių pakeitimo įstatymas
36.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 40 ir 48 straipsnių pakeitimo įstatymas
37.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 3 ir 12 straipsnių pakeitimo įstatymas
38.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 2, 9, 20, 35, 43, 51, 63, 63-1, 64, 67 ir 68 straipsnių pakeitimo įstaty […]
39.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 18 straipsnio pakeitimo įstatymas
40.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 2, 10, 21 ir 22 straipsnių pakeitimo įstatymas
41.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 20 straipsnio pakeitimo įstatymas
42.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 61 straipsnio pakeitimo įstatymas
43.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 pakeitimo įstatymas
44.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 42 straipsnio pakeitimo įstatymas
45.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 2, 18 ir 42 straipsnių pakeitimo įstatymas
46.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 13, 52, 54 straipsnių ir 1 priedo pakeitimo įstatymas
47.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 pakeitimo įstatymo Nr. XIV-1179 28 ir 29 straipsnių pakeitimo įstatymas
48.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 pakeitimo įstatymas
49.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 pakeitimo įstatymo Nr. XIV-1179 19, 28, 29, 31 ir 32 straipsnių pakeitim […]
50.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 32 ir 47 straipsnių pakeitimo įstatymas
51.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 2, 10, 10-1, 11, 13, 21, 36, 47, 60, 63, 64, 65 ir 68 straipsnių pakeiti […]
52.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 pakeitimo įstatymo Nr. XIV-2368 36 straipsnio pakeitimo įstatymas
53.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 2, 23, 28, 29, 38, 54, 61, 63-1 ir 65-1 straipsnių pakeitimo įstatymas
54.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 61 straipsnio pakeitimo įstatymas
55.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 10, 10-1, 20, 38, 47, 54, 60 straipsnių ir 1, 2 priedų pakeitimo ir Įsta […]
56.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo Nr. VIII-723 61 straipsnio pakeitimo įstatymas

### a5417c411943
Tool says: a law that is no longer in force is cited.
Details: „40 straipsnio“ → Lietuvos Respublikos krašto apsaugos tarnybos įstatymas krašto apsaugos tarnybos įstatymo
Reference: „40 straipsnio“ at 79 str. 1 d. 4 p.
Register: the cited law is not in force since 1998-05-27.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos krašto apsaugos tarnybos įstatymas; būsena – negalioja; priimtas 1996-09-25; įsigaliojo 1996-10-18; nebegalioja nuo 1998-05-27 (https://e-tar.lt/portal/lt/legalAct/TAR.E5AEF6420B16). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymas

### 371490b8d8d9
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 1998-05-27: Lietuvos Respublikos krašto apsaugos tarnybos įstatymas
Register: the cited law is not in force since 1998-05-27.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos krašto apsaugos tarnybos įstatymas; būsena – negalioja; priimtas 1996-09-25; įsigaliojo 1996-10-18; nebegalioja nuo 1998-05-27 (https://e-tar.lt/portal/lt/legalAct/TAR.E5AEF6420B16). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymas

---

## Lietuvos Respublikos akcinių bendrovių įstatymas
Citing article, whole:
59 straipsnis. Pelno (nuostolių) paskirstymas
1. Eilinis visuotinis akcininkų susirinkimas, patvirtinęs metinių finansinių ataskaitų rinkinį, turi paskirstyti paskirstytinąjį bendrovės pelną (nuostolius).
2. Visuotinio akcininkų susirinkimo sprendime paskirstyti bendrovės pelną (nuostolius) nurodoma:
1) ankstesnių finansinių metų nepaskirstytasis pelnas (nuostoliai) ataskaitinių finansinių metų pabaigoje;
2) grynasis ataskaitinių finansinių metų pelnas (nuostoliai);
3) pelno (nuostolių) ataskaitoje nepripažintas ataskaitinių finansinių metų pelnas (nuostoliai);
4) pervedimai iš rezervų;
5) akcininkų įnašai bendrovės nuostoliams padengti (jeigu visus ar dalį nuostolių nusprendė padengti akcininkai);
6) paskirstytinasis pelnas (nuostoliai) iš viso;
7) pelno dalis, paskirta į privalomąjį rezervą;
8) pelno dalis, paskirta į savų akcijų rezervą;
9) pelno dalis, paskirta į rezervą akcijoms suteikti;
10) pelno dalis, paskirta į išperkamųjų akcijų rezervą;
11) pelno dalis, paskirta į finansinės pagalbos rezervą;
12) pelno dalis, paskirta į rezervus, naudojamus metinėms išmokoms (tantjemoms) valdybos ir stebėtojų tarybos nariams, darbuotojų premijoms ir panašiems tikslams;
13) pelno dalis, paskirta į kitus rezervus;
14) pelno dalis, paskirta dividendams išmokėti. Atskirai nurodoma per ataskaitinius finansinius metus akcininkams už trumpesnį negu finansiniai metai laikotarpį išmokėtų dividendų suma, jeigu jie buvo paskirti;
12) Neteko galios nuo 2026-07-01
16) nepaskirstytasis pelnas (nuostoliai) ataskaitinių finansinių metų pabaigoje, perkeliamas į kitus finansinius metus.
3. Bendrovės paskirstytinąjį pelną (nuostolius) sudaro ataskaitinių finansinių metų pelno (nuostolių) ir ankstesnių finansinių metų nepaskirstytojo pelno (nuostolių) ataskaitinių finansinių metų pabaigoje, pervedimų iš rezervų bei akcininkų įnašų nuostoliams padengti suma. Po pelno paskirstymo likusi paskirstytinojo pelno (nuostolių) suma turi būti ne mažesnė negu pagal taikomus finansinės atskaitomybės standartus nematerialiajam turtui priskirtų plėtros darbų balansinės vertės ataskaitinių finansinių metų pabaigoje suma.
4. Jeigu šio straipsnio 3 dalyje nurodytų dydžių suma yra teigiama, visuotinis akcininkų susirinkimas turi paskirstyti paskirstytinąjį pelną šiame straipsnyje nustatyta tvarka.
5. Jei privalomasis rezervas yra mažesnis kaip 1/10 įstatinio kapitalo, atskaitymai į šį rezervą yra privalomi ir negali būti mažesni kaip 1/20 grynojo ataskaitinių finansinių metų pelno, kol bus pasiektas šio Įstatymo nustatytas privalomojo rezervo dydis.
6. Visuotinis akcininkų susirinkimas negali priimti sprendimo skirti ir išmokėti dividendus, jei tenkinama bent viena iš šių sąlygų:
1) bendrovė turi neįvykdytų prievolių, kurių terminai yra suėję iki sprendimo priėmimo;
2) bendrovės nuosavas kapitalas yra mažesnis arba išmokėjus dividendus taptų mažesnis už bendrovės įstatinio kapitalo ir rezervų, išskyrus šio Įstatymo 38 straipsnio 1 dalies 9 punkte nurodytus kitus rezervus, sumą.
7. Bendrovė šio straipsnio 2 dalies 12 punkte nurodytiems tikslams gali skirti ne daugiau kaip 1/5 grynojo ataskaitinių finansinių metų pelno. Metinėms išmokoms (tantjemoms) valdybos ir stebėtojų tarybos nariams skiriama ataskaitinių finansinių metų pelno dalis negali būti didesnė kaip1/3 pelno dalies, skirtos dividendams išmokėti.
8. Bendrovė, per nustatytus terminus nesumokėjusi įstatymų nustatytų mokesčių, negali mokėti dividendų, metinių išmokų (tantjemų) valdybos ir stebėtojų tarybos nariams ir premijų darbuotojams. Tantjemas stebėtojų tarybos ir valdybos nariams mokėti avansu draudžiama.
9. Jeigu ankstesnių finansinių metų nepaskirstytojo pelno (nuostolių) ataskaitinių finansinių metų pabaigoje ir ataskaitinių finansinių metų pelno (nuostolių) suma yra neigiama, t. y. susidaro nuostoliai, visuotinis akcininkų susirinkimas turi priimti sprendimą padengti šiuos nuostolius − į paskirstytinąjį pelną (nuostolius) pervedamas sumas įtraukti tokia seka:
1) pervedamas iš rezervų, nepanaudotų ataskaitiniais finansiniais metais;
2) pervedamas iš privalomojo rezervo;
3) pervedamas iš akcijų priedų.
10. Jeigu šio straipsnio 9 dalyje nustatytų pervedamų sumų nuostoliams padengti nepakanka:
1) likę nepaskirstytieji nuostoliai perkeliami į kitus finansinius metus, jeigu bendrovės nuosavas kapitalas sudaro ne mažiau kaip 1/2 įstatuose nurodyto įstatinio kapitalo dydžio;
2) akcininkai gali padengti nuostolius akcininkų įnašais − bendrovės nuosavas kapitalas turi būti atkurtas taip, kad jis nebūtų mažesnis kaip 1/2 įstatuose nurodyto įstatinio kapitalo dydžio.
11. Visuotiniam akcininkų susirinkimui nepriėmus sprendimo padengti nuostolius akcininkų įnašais arba priėmus tokį sprendimą, tačiau neatkūrus nuosavo kapitalo iki 1/2 įstatuose nurodyto įstatinio kapitalo dydžio, visuotinis akcininkų susirinkimas turi svarstyti klausimą dėl:
1) įstatinio kapitalo sumažinimo, tačiau sumažintas įstatinis kapitalas negali būti mažesnis už šio Įstatymo 2 straipsnyje nustatytą minimalų įstatinio kapitalo dydį, arba
2) pertvarkymo į šio Įstatymo 72 straipsnyje numatytą juridinį asmenį arba
3) bendrovės likvidavimo.

### 7d05fa828b58
Tool says: two units in force carry the same number.
Details: level: point; number(s) printed twice: ['12']
Adopted / register number of the citing law: Lietuvos Respublikos akcinių bendrovių įstatymas

---

## Lietuvos Respublikos antstolių įstatymo įsigaliojimo ir įgyvendinimo įstatymas
Citing article, whole:
1 straipsnis. Antstolių įstatymo įsigaliojimas
1. Antstolių įstatymas įsigalioja nuo 2003 m. sausio 1 d., išskyrus 2 straipsnio 2 ir 3 dalis, 4, 5, 8, 9, 17, 18, 20, 26, 41, 42, 50 straipsnius. Šie straipsniai ir dalys įsigalioja nuo Antstolių įstatymo paskelbimo ir taikomi su Antstolių įstatymo įsigaliojimo ir įgyvendinimo įstatyme numatytomis išlygomis.
2. 2003 m. sausio 1 d. netenka galios:
1) Teismo antstolių įstatymas (Žin., 2000, Nr. 92-2846);
>>> 2) Teismo antstolių įstatymo įgyvendinimo įstatymas (Žin., 2000, Nr. 92-2847).

### dd246001f966
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2003-01-01: Lietuvos Respublikos teismo antstolių įstatymo įgyvendinimo įstatymas
Register: the cited law is not in force since 2003-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos teismo antstolių įstatymo įgyvendinimo įstatymas; būsena – negalioja; priimtas 2000-10-10; įsigaliojo 2000-10-31; nebegalioja nuo 2003-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.11884DFA7938). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos antstolių įstatymo įsigaliojimo ir įgyvendinimo įstatymas

---

## Lietuvos Respublikos civilinio kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Civilinis kodeksas
Citing article, whole:
17 straipsnis. Civilinio kodekso 2.79 straipsnio 4 dalies normų įsigaliojimas
>>> ¶1 Civilinio kodekso [[2.79 straipsnio 4 dalies]] normos įsigalioja nuo juridinių asmenų registro veiklos pradžios.

### 9a65c135a05b
Tool says: the reference is older than the law that has this title today.
Details: „2.79 straipsnio 4 dalies“ → Lietuvos Respublikos civilinio kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Civilinis kodeksa 2.79 str. 4 d.
Reference: „2.79 straipsnio 4 dalies“ at 17 str. 1 d.
Register: the law that has this title today is in force since 2020-06-15.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos civilinio kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Civilinis kodeksas; būsena – galioja; priimtas 2000-07-18; įsigaliojo 2000-09-06; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.8A39C83848CB). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos civilinio kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Civilinis kodeksas

---

## Lietuvos Respublikos baudžiamojo kodekso, patvirtinto 2000 m. rugsėjo 26 d. įstatymu Nr. VIII-1968, Baudžiamojo proceso kodekso, patvirtinto 2002 m. kovo 14 d. 
Citing article, whole:
35 straipsnis. Pagal Operatyvinės veiklos įstatymą surinktos informacijos panaudojimas baudžiamajame procese
>>> ¶1 Pagal Operatyvinės veiklos įstatymą surinkta informacija, kuri baudžiamojoje byloje gali turėti įrodomosios reikšmės, po naujojo Baudžiamojo proceso kodekso įsigaliojimo gali būti procese naudojama, jei ta informacija užfiksuota dokumente, kuris atitinka naujojo Baudžiamojo proceso kodekso 95 straipsnyje nurodyto dokumento požymius, ir to dokumento rūšis yra numatyta naujojo Baudžiamojo proceso kodekso 96 straipsnyje.

### b452b486caf8
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2013-01-01: Lietuvos Respublikos operatyvinės veiklos įstatymas
Register: the cited law is not in force since 2013-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos operatyvinės veiklos įstatymas; būsena – negalioja; priimtas 2002-06-20; įsigaliojo 2002-06-28; nebegalioja nuo 2013-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.AAC3F61596EE). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos baudžiamojo kodekso, patvirtinto 2000 m. rugsėjo 26 d. įstatymu Nr. VIII-1968, Baudžiamojo proceso kodekso, patvirtinto 2002 m. kovo 14 d. įstatymu Nr. IX-785, ir Bausmių vykdymo 

---

## Lietuvos Respublikos asmens sveikatos priežiūros praktikos įstatymas
Citing article, long: the part in question whole, the rest shortened:
5 straipsnis. Teisės verstis asmens sveikatos priežiūros praktika įgijimas ir įgyvendinimas
1. Verstis asmens sveikatos priežiūros praktika Lietuvos Respublikoje turi teisę asmens sveikatos priežiūros specialistas, turintis šio įstatymo nustatyta tvarka išduotą  […]
2. Licenciją asmens sveikatos priežiūros specialistui išduoda, atsisako ją išduoti, tikslina licencijos duomenis, vykdo jos sąlygų laikymosi priežiūrą – tikrina, ar nėra  […]
3. Licencijas išduodanti institucija, siekdama patikrinti, ar yra įvykdytos licencijos išdavimo sąlygos, ar licencijos turėtojas laikosi šio įstatymo 12 straipsnyje nurod […]
4. Valstybės ir savivaldybių institucijos ir įstaigos, kiti juridiniai ir fiziniai asmenys, tvarkantys duomenis, susijusius su šiuo įstatymu reglamentuojama asmens sveika […]
5. Licencija išduodama pagal asmens sveikatos priežiūros specialisto įgytą profesinę kvalifikaciją.
6. Licencija išduodama neterminuotam laikui, jeigu yra įvykdytos licencijos išdavimo sąlygos:
1) asmens sveikatos priežiūros specialistas turi teisę dirbti Lietuvos Respublikoje;
2) asmens sveikatos priežiūros specialisto valstybinės kalbos mokėjimo lygis atitinka Lietuvos Respublikos Vyriausybės nustatytus reikalavimus;
3) asmens sveikatos priežiūros specialistas yra įgijęs profesinę kvalifikaciją šio įstatymo 3 ar 4 straipsnyje nustatyta tvarka;
4) asmens sveikatos priežiūros specialistas neserga trukdančiomis verstis asmens sveikatos priežiūros praktika ligomis, kurių sąrašą nustato sveikatos apsaugos ministras (toliau – ligų sąrašas);
5) asmens sveikatos priežiūros specialistui įsiteisėjusiu teismo nuosprendžiu nėra atimta teisė verstis asmens sveikatos priežiūros praktika;
6) teismas nėra pripažinęs asmens (asmens sveikatos priežiūros specialisto) neveiksniu asmens sveikatos priežiūros srityje ar ribotai veiksniu asmens sveikatos priežiūros srityje arba asmuo (asmens sveikatos priežiūros specialistas) nėra sudaręs pagalbos priimant sprendimus asmens sveikatos priežiūros srityje sutarties Lietuvos Respublikos civilinio kodekso 3.279^1 straipsnyje nustatyta tvarka;
7) asmens sveikatos priežiūros specialistas sveikatos apsaugos ministro nustatyta tvarka tobulino savo profesinę kvalifikaciją, jeigu po profesinės kvalifikacijos įgijimo praėjo daugiau kaip dveji metai;
>>> 8) asmens sveikatos priežiūros specialistas įvykdė šio įstatymo [[7 straipsnyje]] nustatytus reikalavimus, jeigu licencijos galiojimas jam buvo panaikintas;
9) išplėstinės praktikos vaistininkas, siekiantis gauti licenciją, turi galiojančią vaistininko praktikos licenciją.
7. Asmens sveikatos priežiūros specialistas, siekiantis gauti licenciją, licencijas išduodančiai institucijai pateikia deklaraciją apie ketinimą verstis asmens sveikatos  […]
8. Šio straipsnio 7 dalyje nurodytu atveju laikoma, kad licencija yra išduota kitą dieną nuo deklaracijos pateikimo licencijas išduodančiai institucijai dienos arba nuo d […]
9. Pateikdamas deklaraciją, asmens sveikatos priežiūros specialistas deklaruoja, kad asmens sveikatos priežiūros specialisto profesinę kvalifikaciją įgijo ne anksčiau kai […]
10. Asmens sveikatos priežiūros specialistas, siekiantis gauti licenciją, licencijas išduodančiai institucijai pateikia paraišką išduoti licenciją (toliau – paraiška), je […]
1) ne vėliau kaip per 3 mėnesius, jeigu asmens sveikatos priežiūros specialistui taikytina užsienyje įgytos profesinės kvalifikacijos pripažinimo procedūra;
2) ne vėliau kaip per 30 dienų, jeigu asmens sveikatos priežiūros specialistui netaikytina užsienyje įgytos profesinės kvalifikacijos pripažinimo procedūra.
11. Į šio straipsnio 10 dalies 1 ir 2 punktuose nurodytus terminus neįskaičiuojamas šio įstatymo 6 straipsnio 1 dalies 1 punkte nurodytas laikotarpis.
12. Licencijos registruojamos Sveikatos priežiūros ir farmacijos specialistų praktikos licencijų registre šio registro nuostatuose nustatyta tvarka.
13. Licencijos duomenys tikslinami licencijavimo taisyklėse nustatyta tvarka, kai pasikeičia asmens sveikatos priežiūros specialisto licencijoje nurodyti fizinio asmens d […]
14. Licencijas išduodanti institucija informaciją apie išduotas licencijas, licencijų patikslinimą, licencijų galiojimo sustabdymą, licencijų galiojimo sustabdymo panaiki […]
15. Pareiškėjų ir licencijų turėtojų asmens duomenys (įskaitant ir asmens kodą bei sveikatos duomenis) tvarkomi šio įstatymo ir licencijavimo taisyklėse nustatyta tvarka  […]
16. Licencijas išduodanti institucija, siekdama užtikrinti pacientų teisę į tinkamas ir kokybiškas asmens sveikatos priežiūros paslaugas ir informuoti visuomenę bei asmen […]
17. Šio straipsnio 16 dalyje nurodyti duomenys, išskyrus duomenis apie licencijos galiojimo panaikinimą, skelbiami iki licencijos galiojimo panaikinimo dienos.
18. Duomenys apie licencijos galiojimo panaikinimą skelbiami vienus metus nuo jos galiojimo panaikinimo dienos.
19. Už asmens sveikatos priežiūros praktikos licencijos išdavimą imama nustatyto dydžio valstybės rinkliava.
20. Licencijas išduodančios institucijos sprendimai atsisakyti išduoti licenciją, sustabdyti licencijos galiojimą, atsisakyti panaikinti licencijos galiojimo sustabdymą,  […]

### 48e7ed9f40e6
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 5 str. 6 d. 8 p. siunčia į 7 str., o 7 str. 1 d. ( asmens sveikatos priežiūros praktikos įstatymas) siunčia atgal į 5 str. 6 d.
Reference: „7 straipsnyje“ at 5 str. 6 d. 8 p.
The other provision (7 str. 1 d.): Asmens sveikatos priežiūros specialistas, kurio licencijos galiojimas buvo panaikintas, dėl naujos licencijos pagal tą pačią šiame įstatyme reglamentuotą profesinę kvalifikaciją išdavimo gali kreiptis licencijavimo taisyklėse nustatyta tvarka pateikdamas paraišką ir licencijai gauti reikalingus dokumentus, patvirtinančius atitiktį šio įstatymo 5 straipsnio 6 dalyje nurodytoms licencijos išdavimo sąlygoms:
Adopted / register number of the citing law: Lietuvos Respublikos asmens sveikatos priežiūros praktikos įstatymas

---

## Lietuvos Respublikos ginklų ir šaudmenų kontrolės įstatymas
Citing article, whole:
18 straipsnis. Nepriekaištingos reputacijos asmuo
1. Šiame įstatyme nepriekaištingos reputacijos asmeniu laikomas asmuo, kuriam netaikomos šio straipsnio 2 dalies nuostatos.
2. Nepriekaištingos reputacijos asmeniu nelaikomas asmuo:
1) kuriam įsiteisėjusiu teismo nuosprendžiu už Baudžiamajame kodekse numatyto tyčinio smurtinio nusikaltimo padarymą realiai paskirtos bausmės dydis viršija 6 metus laisvės atėmimo;
Nr. KT30-N3/2023, 2023-03-15, paskelbta TAR 2023-12-31, i. k. 2023-26122
2) įsiteisėjusiu teismo nuosprendžiu pripažintas padaręs tyčinį smurtinį nusikaltimą, už kurį Baudžiamajame kodekse numatyta didžiausia bausmė viršija 3 metus laisvės atėmimo, ir po asmens teistumo išnykimo arba panaikinimo nepraėjo 15 metų;
3) įsiteisėjusiu teismo nuosprendžiu pripažintas padaręs nusikaltimą, už kurį Baudžiamajame kodekse numatyta didžiausia bausmė viršija 3 metus laisvės atėmimo ir kurį padarė būdamas apsvaigęs nuo alkoholio, narkotinių, psichotropinių ar kitų psichiką veikiančių medžiagų, ir po asmens teistumo išnykimo arba panaikinimo nepraėjo 15 metų;
4) įsiteisėjusiu teismo nuosprendžiu pripažintas padaręs nusikaltimą, už kurį Baudžiamajame kodekse numatyta didžiausia bausmė viršija 3 metus laisvės atėmimo ir kurį padarė naudodamas sprogmenis, sprogstamąsias medžiagas arba šaunamuosius ginklus, ir po asmens teistumo išnykimo arba panaikinimo nepraėjo 15 metų;
5) įsiteisėjusiu teismo nuosprendžiu pripažintas padaręs nusikaltimą, susijusį su disponavimu ginklais, šaudmenimis, sprogmenimis, sprogstamosiomis ar radioaktyviosiomis medžiagomis arba karine įranga, už kurį Baudžiamajame kodekse numatyta didžiausia bausmė viršija 3 metus laisvės atėmimo, ir po asmens teistumo išnykimo arba panaikinimo nepraėjo 15 metų;
6) turintis teistumą dėl Baudžiamajame kodekse nurodyto nusikaltimo ar dėl nusikaltimo pagal užsienio valstybių baudžiamuosius įstatymus, kuris atitinka Baudžiamajame kodekse nurodyto nusikaltimo sudėties požymius;
7) dėl padarytų šios dalies 2–5 punktuose nurodytų nusikaltimų arba dėl padaryto tyčinio nusikaltimo panaudojant fizinį smurtą ar grasinimus, už kurį Baudžiamajame kodekse numatyta didžiausia bausmė neviršija 3 metų laisvės atėmimo, atleistas nuo baudžiamosios atsakomybės Baudžiamajame kodekse nustatytais pagrindais ir nuo atleidimo nuo baudžiamosios atsakomybės dienos nepraėjo 3 metai;
8) per pastaruosius metus įsiteisėjusiu teismo nuosprendžiu pripažintas padaręs baudžiamąjį nusižengimą;
9) įtariamas arba kaltinamas padaręs nusikalstamą veiką, nurodytą šios dalies 2–5 punktuose;
10) kuriam Lietuvos Respublikos organizuoto nusikalstamumo prevencijos įstatymo nustatyta tvarka taikomi teismo įpareigojimai ar per pastaruosius 5 metus Organizuoto nusikalstamumo prevencijos įstatymo nustatyta tvarka buvo skirtas vienas ar keli teismo įpareigojimai;
11) per metus pakartotinai padarė administracinį nusižengimą, kuriuo buvo šiurkščiai pažeisti medžioklę reglamentuojantys teisės aktai;
12) kuris, būdamas apsvaigęs nuo alkoholio, narkotinių, psichotropinių ar kitų psichiką veikiančių medžiagų, per metus pakartotinai padarė teisės pažeidimą;
>>> 13) kuriam leidimo nešiotis ginklus, leidimo laikyti ginklus galiojimas buvo panaikintas ar nepratęstas šio straipsnio [[2 dalyje]], išskyrus šios dalies 9 punktą, ar Lietuvos Respublikos apsaugos nuo smurto artimoje aplinkoje įstatymo 4 straipsnio 8 dalies 2 punkte nustatytu pagrindu, taip pat už kitus ginklų, ginklų priedėlių, šaudmenų, jų dalių apyvartos pažeidimus, ir nuo to laiko nėra praėję 3 metai.
VI SKYRIUS
ūkinė VEIKLA, susijusi su ginklais, ginklų priedėliais, šaudmenimis IR JŲ DALIMIS

Cited place: in the same article, shown above.

### 6cdb989a76c5
Tool says: the provision refers to itself.
Details: 18 str. 2 d. 13 p. nurodo pats save: „2 dalyje“ veda į 18 str. 2 d. (į dalį, kurioje pats yra)
Reference: „2 dalyje“ at 18 str. 2 d. 13 p.
Adopted / register number of the citing law: Lietuvos Respublikos ginklų ir šaudmenų kontrolės įstatymas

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
{"id": "0123456789ab", "fact": "yes", "defect": "no", "quote": "...", "why": "...", "other": "any OTHER broken reference, wrong number, contradiction or drafting mistake you notice in the text shown: article, copied words, what is wrong; empty if none", "more": ""}

---

## Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymas
Citing article, long: the part in question whole, the rest shortened:
36 straipsnis. Karių tarnybai taikomi apribojimai
1. Kariams savanoriams ir kitiems savanoriškos nenuolatinės karo tarnybos kariams, aktyviojo kariuomenės personalo rezervo kariams, rezervo kariams pratybų, mokymų ar tar […]
1) narystę politinėje organizacijoje;
2) aktyvų karių dalyvavimą politinių organizacijų organizuojamuose susirinkimuose ar kitokiuose viešuose veiksmuose, kuriais reiškiamos politinės nuostatos ar politiniai  […]
3) karių politinius pareiškimus, straipsnius ar kalbas, kuriuose viešai reiškiamas nesutikimas su demokratiškai išrinktos valstybės valdžios (Seimo, Respublikos Prezident […]
2. Karys, pradėdamas privalomąją pradinę ar profesinę karo tarnybą, tarnybos laikotarpiui nutraukia narystę ir veiklą politinėje partijoje ar politinėje organizacijoje.
3. Kariai gali dalyvauti asociacijų ir kitų nepolitinių susivienijimų veikloje, taip pat kitokioje nepolitinėje veikloje, kuria siekiama puoselėti moralines, tautines, pa […]
4. Atsargos, dimisijos kariai, kariai savanoriai ir kiti savanoriškos nenuolatinės karo tarnybos kariai, taip pat aktyviojo kariuomenės personalo rezervo kariai, dalyvaud […]
5. Karys negali eiti valstybės tarnautojo pareigų, išskyrus šio įstatymo 42 straipsnio 5 dalyje nurodytą atvejį.
6. Profesinės karo tarnybos karys pagal einamas pareigas negali būti susijęs tiesioginiais pavaldumo santykiais su savo sutuoktiniu, artimuoju giminaičiu ar svainystės ry […]
7. Profesinės karo tarnybos kariai negali būti renkamais ar skiriamais įmonių valdymo organų nariais, išskyrus krašto apsaugos sistemos įmones, įstaigas ar organizacijas, […]
8. Priimdamas sprendimus, karys privalo teikti pirmenybę tarnybos interesams ir užtikrinti sprendimų nešališkumą. Profesinės karo tarnybos karys pats ar per kitus asmenis […]
1) tvarkydamas reikalus su fiziniais ar juridiniais asmenimis, iš kurių jis ar asmenys, nurodyti šio straipsnio 7 dalyje, gauna bet kurios rūšies pajamų;
2) tvarkydamas reikalus su visų rūšių įmonėmis, kuriose jis ar asmenys, nurodyti šio straipsnio 7 dalyje, turi daugiau kaip 10 procentų įstatinio kapitalo arba akcijų.
9. Karys negali priimti dovanų ar paslaugų, tiesiogiai ar netiesiogiai susijusių su jo pareigų ėjimu, išskyrus krašto apsaugos sistemos ar kitų valstybės institucijų ofic […]
10. Profesinės karo tarnybos kariai, kurie krašto apsaugos sistemoje eina karo medicinos gydytojo, jo padėjėjo, paramediko ar psichologo, turinčio medicinos psichologo pr […]
11. Profesinėje karo tarnyboje negali tarnauti Lietuvos Respublikos piliečiai, kurie gauna kitų šalių valstybines pensijas už tarnybą tų šalių karinėse ar joms prilyginto […]
12. Laisvu nuo tarnybos metu profesinės karo tarnybos kariai turi teisę užsiimti kūryba, įskaitant ir turtinių teisių į savo sukurtus kūrinius perleidimą. Krašto apsaugos […]
12^1. Profesinės karo tarnybos kariams ne tarnybos tikslais draudžiama vykti į užsienio valstybes ar teritorijas, kurių sąrašą, įvertinusi Nacionalinio saugumo strategijo […]
13. Krašto apsaugos ministerija ar kita įgaliota krašto apsaugos sistemos institucija ar jos padalinys turi teisę gauti iš valstybės ir savivaldybių institucijų ir įstaig […]
*Nr. XII-491, 2013-07-02, Žin., 2013, Nr. 76-3856 (2013-07-16)

### a84f35641023
Tool says: a number is skipped.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymas

---

## Lietuvos Respublikos teisėkūros pagrindų įstatymas
Citing article, whole:
24^6 straipsnis. Konstitucinio Teismo aktų ir Konstitucinio Teismo pirmininko pranešimų paskelbimas ir įsigaliojimas, kitų teismų sprendimų skelbimas nepaprastosios ar karo padėties metu
>>> 1. Nepaprastosios ar karo padėties metu, kai nėra galimybių Teisės aktų registro informacinėje sistemoje skelbti Konstitucinio Teismo nutarimų ir sprendimų dėl Konstitucinio Teismo nutarimo išaiškinimo, taip pat Konstitucinio Teismo pirmininko pranešimų dėl ginčijamo akto galiojimo sustabdymo ir dėl sustabdyto akto galiojimo atnaujinimo, šie Konstitucinio Teismo aktai ir Konstitucinio Teismo pirmininko pranešimai ne vėliau kaip per 3 kalendorines dienas po pasirašymo oficialiai paskelbiami visuomenės informavimo priemonėse ir įsigalioja oficialaus paskelbimo dieną.
2. Nepaprastosios ar karo padėties metu, kai nėra galimybių Teisės aktų registro informacinėje sistemoje skelbti Lietuvos Aukščiausiojo Teismo ir Lietuvos vyriausiojo administracinio teismo sprendimų, nutarčių, nutarimų, taip pat visų įsiteisėjusių Regionų administracinio teismo sprendimų dėl norminių administracinių aktų teisėtumo, šie sprendimai, nutartys ir nutarimai skelbiami visuomenės informavimo priemonėse.
Papildyta skirsniu:
PENKTASIS SKIRSNIS
BAIGIAMOSIOS NUOSTATOS

### 0d33bc487384
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos teisėkūros pagrindų įstatymas

---

## LIETUVOS RESPUBLIKOS REGLAMENTUOJAMŲ PROFESINIŲ KVALIFIKACIJŲ PRIPAŽINIMO ĮSTATYMAS 2008 m. balandžio 3 d. Nr. X-1478 Vilnius
Citing article, whole:
55 straipsnis. Mokslo vardų naudojimas
1. Lietuvos Respublikos institucijos, nepažeisdamos šio įstatymo 9 ir 52 straipsnių, užtikrina suinteresuotų asmenų teisę naudoti mokslo vardus, suteiktus kilmės valstybėje narėje. Mokslo vardai gali būti nurodomi sutrumpinta forma kilmės valstybės narės kalba.
2. Jeigu kilmės valstybės narės mokslo vardas Lietuvos Respublikoje gali būti painiojamas su vardu, kuriam reikia papildomo rengimo, kurio asmuo neturi, turi būti naudojamas kilmės valstybės narės mokslo vardas Lietuvos Respublikos Vyriausybės arba jos įgaliotos institucijos nustatyta tvarka.

### xb08e67e2796
Tool says: a time limit has passed.
Details: terminas 1994-03-31 ankstesnis už priėmimo datą 2008-04-03 | limit: 1994-03-31, adopted: 2008-04-03
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS REGLAMENTUOJAMŲ PROFESINIŲ KVALIFIKACIJŲ PRIPAŽINIMO ĮSTATYMAS 2008 m. balandžio 3 d. Nr. X-1478 Vilnius

### x068cbb88e49
Tool says: a time limit has passed.
Details: terminas 2005-09-01 ankstesnis už priėmimo datą 2008-04-03 | limit: 2005-09-01, adopted: 2008-04-03
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS REGLAMENTUOJAMŲ PROFESINIŲ KVALIFIKACIJŲ PRIPAŽINIMO ĮSTATYMAS 2008 m. balandžio 3 d. Nr. X-1478 Vilnius

### x6824f91598e
Tool says: a time limit has passed.
Details: terminas 2002-12-31 ankstesnis už priėmimo datą 2008-04-03 | limit: 2002-12-31, adopted: 2008-04-03
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS REGLAMENTUOJAMŲ PROFESINIŲ KVALIFIKACIJŲ PRIPAŽINIMO ĮSTATYMAS 2008 m. balandžio 3 d. Nr. X-1478 Vilnius

### x1d60c1f22c0
Tool says: a time limit has passed.
Details: terminas 1973-01-01 ankstesnis už priėmimo datą 2008-04-03 | limit: 1973-01-01, adopted: 2008-04-03
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS REGLAMENTUOJAMŲ PROFESINIŲ KVALIFIKACIJŲ PRIPAŽINIMO ĮSTATYMAS 2008 m. balandžio 3 d. Nr. X-1478 Vilnius

### x5c578abe800
Tool says: a time limit has passed.
Details: terminas 1985-08-05 ankstesnis už priėmimo datą 2008-04-03 | limit: 1985-08-05, adopted: 2008-04-03
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS REGLAMENTUOJAMŲ PROFESINIŲ KVALIFIKACIJŲ PRIPAŽINIMO ĮSTATYMAS 2008 m. balandžio 3 d. Nr. X-1478 Vilnius

### xb55048cdf5d
Tool says: a time limit has passed.
Details: terminas 1985-08-05 ankstesnis už priėmimo datą 2008-04-03 | limit: 1985-08-05, adopted: 2008-04-03
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS REGLAMENTUOJAMŲ PROFESINIŲ KVALIFIKACIJŲ PRIPAŽINIMO ĮSTATYMAS 2008 m. balandžio 3 d. Nr. X-1478 Vilnius

---

## Lietuvos Respublikos paramos būstui įsigyti ar išsinuomoti įstatymas
Citing article, whole:
31 straipsnis. Įstatymo taikymas
>>> 1. Asmenims ir šeimoms, iki 2002 m. gruodžio 31 d. išsinuomojusiems savivaldybės gyvenamąsias patalpas pagal Lietuvos Respublikos gyventojų apsirūpinimo gyvenamosiomis patalpomis įstatymą, šiame įstatyme nustatyti socialinio būsto naudingojo ploto normatyvai bei šio būsto nuomos sąlygos nekeičiami ir dėl to galiojanti nuomos sutartis nekeičiama, išskyrus Civiliniame kodekse nustatytus atvejus arba atvejus, kai, esant asmenų ar šeimų, nuomojančių šias patalpas, prašymui, galiojančios sutartys keičiamos į socialinio būsto nuomos sutartis, jeigu šie asmenys ir šeimos atitinka šio įstatymo 9 straipsnio 1 dalyje nustatytus reikalavimus.
>>> 2. Asmenims ir šeimoms, iki 2002 m. gruodžio 31 d. lengvatinėmis sąlygomis gavusiems kreditus pagal Gyventojų apsirūpinimo gyvenamosiomis patalpomis įstatymą, apmokama 20 procentų kredito likučio sumos, jeigu asmeniui ar šeimos nariui po 2003 m. sausio 1 d. yra nustatyta I ar II invalidumo grupė arba Lietuvos Respublikos neįgaliųjų socialinės integracijos įstatyme nustatyta tvarka jam yra nustatytas 0–40 procentų darbingumo lygis, arba jis sukako senatvės pensijos amžių ir jam nustatyta specialiųjų poreikių tenkinimo reikmė, arba šeimos narys yra pripažintas vaiku invalidu, arba Neįgaliųjų socialinės integracijos įstatyme nustatyta tvarka jam yra nustatytas neįgalumo lygis.
>>> 3. Asmenims ir šeimoms, iki 2002 m. gruodžio 31 d. lengvatinėmis sąlygomis gavusiems kreditus pagal Gyventojų apsirūpinimo gyvenamosiomis patalpomis įstatymą, jeigu asmuo ar šeimos narys po 2003 m. sausio 1 d. susirgo sunkia lėtinės ligos, įrašytos į Vyriausybės ar jos įgaliotos institucijos patvirtintą sąrašą, forma, ir šeimoms, kuriose po 2003 m. sausio 1 d. gimė arba buvo įvaikintas ketvirtas ar daugiau vaikų, apmokama 10 procentų kredito likučio sumos.
>>> 4. Asmenims ir šeimoms, iki 2002 m. gruodžio 31 d. lengvatinėmis sąlygomis gavusiems kreditus pagal Gyventojų apsirūpinimo gyvenamosiomis patalpomis įstatymą, jeigu jame nurodyta tvarka nustatytos papildomos lengvatos nebuvo suteiktos ir jeigu asmeniui ar šeimos nariui iki 2002 m. gruodžio 31 d. yra nustatyta I ar II invalidumo grupė arba šeimos narys yra pripažintas vaiku invalidu, apmokama 20 procentų kredito likučio sumos.
>>> 5. Asmenims ir šeimoms, iki 2002 m. gruodžio 31 d. lengvatinėmis sąlygomis gavusiems kreditus pagal Gyventojų apsirūpinimo gyvenamosiomis patalpomis įstatymą, jeigu jame nurodyta tvarka nustatytos papildomos lengvatos nebuvo suteiktos ir jeigu asmuo ar šeimos narys iki 2002 m. gruodžio 31 d. susirgo sunkia lėtinės ligos, įrašytos į Vyriausybės ar jos įgaliotos institucijos patvirtintą sąrašą, forma arba jeigu šeimoje iki 2002 m. gruodžio 31 d. gimė arba buvo įvaikintas ketvirtas ar daugiau vaikų, apmokama 10 procentų kredito likučio sumos.
6. Šio straipsnio 3, 4 ir 5 dalyse numatytais atvejais nurodyto dydžio kredito likučio suma apmokama, jeigu šia teise asmenys ir šeimos nepasinaudojo pagal Lietuvos Respublikos valstybės paramos būstui įsigyti ar išsinuomoti ir daugiabučiams namams atnaujinti (modernizuoti) įstatymo įgyvendinimo įstatymą.
7. Asmenims ir šeimoms, nenurodytiems šio straipsnio 2, 3, 4 ir 5 dalyse, iki 2002 m. gruodžio 31 d. lengvatinėmis sąlygomis gavusiems kreditus pagal Gyventojų apsirūpinimo gyvenamosiomis patalpomis įstatymą, šio įstatymo 13 straipsnyje numatytos subsidijos neteikiamos.
8. Asmenims ir šeimoms, kuriems parama būstui išsinuomoti teikiama nuo 2003 m. sausio 1 d., ji teikiama šiame įstatyme nustatytomis sąlygomis ir tvarka.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
Respublikos Prezidentė Dalia Grybauskaitė
Lietuvos Respublikos
paramos būstui įsigyti ar
išsinuomoti įstatymo
priedas
ĮGYVENDINAMI EUROPOS SĄJUNGOS TEISĖS AKTAI
1. 2001 m. liepos 20 d. Tarybos direktyva 2001/55/EB dėl minimalių normų suteikiant perkeltiesiems asmenims laikiną apsaugą esant masiniam jų srautui ir dėl priemonių, skatinančių valstybių narių tarpusavio pastangų priimant tokius asmenis ir atsakant už tokio veiksmo padarinius pusiausvyrą.
Papildyta priedu:
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos paramos būstui įsigyti ar išsinuomoti įstatymo Nr. XII-1215 8, 9, 11, 16, 18, 19, 20, 22 ir 26 straipsnių pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos paramos būstui įsigyti ar išsinuomoti įstatymo Nr. XII-1215 20 straipsnio pakeitimo įstatymas
3.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos paramos būstui įsigyti ar išsinuomoti įstatymo Nr. XII-1215 pakeitimo įstatymas
4.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos paramos būstui įsigyti ar išsinuomoti įstatymo Nr. XII-1215 14 straipsnio pakeitimo įstatymas
5.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos paramos būstui įsigyti ar išsinuomoti įstatymo Nr. XII-1215 2, 5, 10, 12, 14, 16, 17, 18 ir 29 straipsnių pakeitimo įstatymas
6.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos paramos būstui įsigyti ar išsinuomoti įstatymo Nr. XII-1215 25 straipsnio pakeitimo įstatymas
7.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos paramos būstui įsigyti ar išsinuomoti įstatymo Nr. XII-1215 5 straipsnio pakeitimo įstatymas
8.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos paramos būstui įsigyti ar išsinuomoti įstatymo Nr. XII-1215 8, 9, 10, 11, 12, 13, 14, 16, 18, 20, 21 ir 25 straipsnių pakeitimo įstatymas
9.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos paramos būstui įsigyti ar išsinuomoti įstatymo Nr. XII-1215 1 straipsnio pakeitimo ir Įstatymo papildymo priedu įstatymas
10.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos paramos būstui įsigyti ar išsinuomoti įstatymo Nr. XII-1215 2, 5, 10, 12, 14, 16, 17, 18 ir 29 straipsnių pakeitimo įstatymo Nr. XIII-2885 3, 6 ir 8 straipsnių pakeitimo įstatymas
11.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos paramos būstui įsigyti ar išsinuomoti įstatymo Nr. XII-1215 10, 17, 18 ir 19 straipsnių pakeitimo įstatymas
12.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos paramos būstui įsigyti ar išsinuomoti įstatymo Nr. XII-1215 10, 17 ir 18 straipsnių pakeitimo įstatymas
13.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos paramos būstui įsigyti ar išsinuomoti įstatymo Nr. XII-1215 12, 13 ir 16 straipsnių pakeitimo įstatymas
14.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos paramos būstui įsigyti ar išsinuomoti įstatymo Nr. XII-1215 12 ir 13 straipsnių pakeitimo įstatymas

### x7b58c9f23cf
Tool says: a time limit has passed.
Details: terminas 2002-12-31 ankstesnis už priėmimo datą 2014-10-09 | limit: 2002-12-31, adopted: 2014-10-09
Adopted / register number of the citing law: Lietuvos Respublikos paramos būstui įsigyti ar išsinuomoti įstatymas

### xce06eb1728e
Tool says: a time limit has passed.
Details: terminas 2002-12-31 ankstesnis už priėmimo datą 2014-10-09 | limit: 2002-12-31, adopted: 2014-10-09
Adopted / register number of the citing law: Lietuvos Respublikos paramos būstui įsigyti ar išsinuomoti įstatymas

### xd493e11a85e
Tool says: a time limit has passed.
Details: terminas 2002-12-31 ankstesnis už priėmimo datą 2014-10-09 | limit: 2002-12-31, adopted: 2014-10-09
Adopted / register number of the citing law: Lietuvos Respublikos paramos būstui įsigyti ar išsinuomoti įstatymas

### xaff418e5b29
Tool says: a time limit has passed.
Details: terminas 2002-12-31 ankstesnis už priėmimo datą 2014-10-09 | limit: 2002-12-31, adopted: 2014-10-09
Adopted / register number of the citing law: Lietuvos Respublikos paramos būstui įsigyti ar išsinuomoti įstatymas

### x3f16cdc8c6c
Tool says: a time limit has passed.
Details: terminas 2002-12-31 ankstesnis už priėmimo datą 2014-10-09 | limit: 2002-12-31, adopted: 2014-10-09
Adopted / register number of the citing law: Lietuvos Respublikos paramos būstui įsigyti ar išsinuomoti įstatymas

### x4775cc2cbf3
Tool says: a time limit has passed.
Details: terminas 2002-12-31 ankstesnis už priėmimo datą 2014-10-09 | limit: 2002-12-31, adopted: 2014-10-09
Adopted / register number of the citing law: Lietuvos Respublikos paramos būstui įsigyti ar išsinuomoti įstatymas

### x2960fff3f90
Tool says: a time limit has passed.
Details: terminas 2002-12-31 ankstesnis už priėmimo datą 2014-10-09 | limit: 2002-12-31, adopted: 2014-10-09
Adopted / register number of the citing law: Lietuvos Respublikos paramos būstui įsigyti ar išsinuomoti įstatymas

### x3eb340cf073
Tool says: a time limit has passed.
Details: terminas 2002-12-31 ankstesnis už priėmimo datą 2014-10-09 | limit: 2002-12-31, adopted: 2014-10-09
Adopted / register number of the citing law: Lietuvos Respublikos paramos būstui įsigyti ar išsinuomoti įstatymas

---

## Lietuvos Respublikos pirkimų, atliekamų vandentvarkos, energetikos, transporto ar pašto paslaugų srities perkančiųjų subjektų, įstatymas
Citing article, whole:
42 straipsnis. Reguliarus orientacinis skelbimas
1. Perkantysis subjektas, norėdamas iš anksto pranešti apie planuojamus pirkimus, gali paskelbti reguliarų orientacinį skelbimą.
2. Laikotarpis, kuriam skelbiamas reguliarus orientacinis skelbimas, negali būti ilgesnis kaip 12 mėnesių nuo jo išsiuntimo paskelbti dienos.
3. Perkantysis subjektas reguliariu orientaciniu skelbimu gali pakviesti tiekėjus dalyvauti ribotame konkurse ar skelbiamose derybose. Toks skelbimas turi atitikti šiuos reikalavimus:
1) jame nurodytos prekės, paslaugos ar darbai, dėl kurių numatyta sudaryti pirkimo sutartį;
2) jame nurodyta, kad bus vykdomas ribotas konkursas ar skelbiamos derybos papildomai neskelbiant skelbimo apie pirkimą, o suinteresuoti tiekėjai bus kviečiami išreikšti susidomėjimą pirkimu;
3) jame pateikta visa informacija pagal šio įstatymo 47 straipsnio 2 dalyje nustatytus reikalavimus;
4) jis išsiųstas paskelbti likus ne mažiau kaip 35 dienoms (supaprastintų pirkimų atveju – likus ne mažiau kaip 15 dienų) ir ne daugiau kaip 12 mėnesių iki kvietimo patvirtinti susidomėjimą išsiuntimo dienos.
>>> 4. Paskelbęs reguliarų orientacinį skelbimą apie atvirą konkursą, perkantysis subjektas gali sutrumpinti pasiūlymų pateikimo terminus, kaip nustatyta šio įstatymo [[70 straipsnio 2 dalyje]], jeigu šis skelbimas paskelbtas ne mažiau kaip prieš 35 dienas (supaprastintų pirkimų atveju – ne mažiau kaip prieš 15 dienų) ir ne daugiau kaip prieš 12 mėnesių iki skelbimo apie pirkimą išsiuntimo iš Viešųjų pirkimų tarnybos dienos ir jame pateikta informacija apie pirkimą, kuri buvo žinoma paskelbimo metu, pagal šio įstatymo 47 straipsnio 2 dalyje nustatytus reikalavimus. Šios dalies nuostatos taikomos tik tais atvejais, kai reguliariu orientaciniu skelbimu nebuvo kviečiama dalyvauti pirkime, kaip nustatyta šio straipsnio 3 dalyje.

### 51edb8eb0fd8
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 42 str. 4 d. siunčia į 70 str. 2 d., o 70 str. 2 d. ( pirkimų, atliekamų vandentvarkos, energetikos, tr) siunčia atgal į 42 str. 4 d.
Reference: „70 straipsnio 2 dalyje“ at 42 str. 4 d.
The other provision (70 str. 2 d.): Jeigu perkantysis subjektas paskelbė reguliarų orientacinį skelbimą, kaip nustatyta šio įstatymo 42 straipsnio 4 dalyje, šio straipsnio 1 dalies 1 punkte nurodytas terminas gali būti sutrumpintas iki 15 dienų, šio straipsnio 1 dalies 2 punkte nurodytas terminas – iki 7 dienų.
Adopted / register number of the citing law: Lietuvos Respublikos pirkimų, atliekamų vandentvarkos, energetikos, transporto ar pašto paslaugų srities perkančiųjų subjektų, įstatymas

---

## Lietuvos Respublikos sveikatos draudimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
28 straipsnis. Privalomojo sveikatos draudimo taryba
1. Privalomojo sveikatos draudimo taryba yra trišalio atstovavimo pagrindu sudaryta kolegiali patariamoji institucija. Privalomojo sveikatos draudimo tarybą sudaro, jos s […]
2. Privalomojo sveikatos draudimo taryba atlieka šias funkcijas:
1) svarsto perspektyvinius ir einamuosius privalomojo sveikatos draudimo uždavinius;
2) teikia siūlymus sveikatos apsaugos ministrui dėl asmens sveikatos priežiūros paslaugų, apmokamų iš Privalomojo sveikatos draudimo fondo biudžeto, sąrašo;
3) teikia išvadą dėl Privalomojo sveikatos draudimo fondo biudžeto projekto, Privalomojo sveikatos draudimo fondo metinių ataskaitų rinkinio;
4) teikia siūlymus sveikatos apsaugos ministrui dėl privalomąjį sveikatos draudimą reglamentuojančių teisės aktų;
5) teikia siūlymus sveikatos apsaugos ministrui dėl Valstybinės ligonių kasos ir asmens sveikatos priežiūros įstaigų sutarčių, Valstybinės ligonių kasos ir vaistinių ar V […]
6) nagrinėja Valstybinės ligonių kasos finansinę ir ekonominę veiklą;
7) nagrinėja kitus privalomojo sveikatos draudimo klausimus.
3. Privalomojo sveikatos draudimo tarybą sudaro 15 narių. Privalomojo sveikatos draudimo taryba sudaroma taip, kad būtų vienodai ir lygiateisiškai atstovaujama valstybės  […]
1) penki valstybės institucijų atstovai – po vieną Sveikatos apsaugos ministerijos, Socialinės apsaugos ir darbo ministerijos, Finansų ministerijos, Vyriausybės kanceliar […]
2) penki draudėjų (darbdavių) atstovai, iš kurių:
a) du darbdavių organizacijų atstovai, kurie deleguojami bendru Lietuvos pramonininkų konfederacijos, Lietuvos darbdavių konfederacijos, Lietuvos verslo konfederacijos, L […]
Papunkčio pakeitimai:
b) vienas Lietuvos savivaldybių asociacijos deleguotas atstovas;
c) vienas asmens sveikatos priežiūros įstaigų organizacijų atstovas, kuris deleguojamas bendru Lietuvos gydytojų vadovų sąjungos, Lietuvos ligoninių asociacijos, Lietuvos […]
Papunkčio pakeitimai:
d) vienas asmens sveikatos priežiūros įstaigų darbuotojų atstovas, kuris deleguojamas bendru Lietuvos gydytojų sąjungos, Jaunųjų gydytojų asociacijos, Lietuvos slaugos sp […]
3) penki apdraustųjų atstovai, iš kurių:
a) vienas pacientų interesus ginančių organizacijų atstovas, atrenkamas šio straipsnio 4 dalyje nustatyta tvarka;
b) vienas sveiką gyvenseną propaguojančių organizacijų atstovas, atrenkamas šio straipsnio 4 dalyje nustatyta tvarka;
c) vienas vyresnio amžiaus žmonių ir asmenų su negalia interesus ginančių organizacijų atstovas, deleguojamas bendru Vyresnio amžiaus žmonių reikalų tarybos ir Asmens su  […]
Papunkčio pakeitimai:
d) vienas Lietuvos jaunimo organizacijų tarybos deleguotas atstovas;
e) vienas Lietuvos profesinių sąjungų konfederacijos deleguotas atstovas.
4. Likus ne mažiau kaip 40 dienų iki Privalomojo sveikatos draudimo tarybos kadencijos pabaigos, sveikatos apsaugos ministras kreipiasi į šio straipsnio 3 dalies 1, 2 pun […]
>>> 5. Privalomojo sveikatos draudimo taryba sudaroma dvejų metų kadencijai. Privalomojo sveikatos draudimo tarybos nariu asmuo gali būti ne ilgiau kaip dvi kadencijas iš eilės.
>>> 6. Privalomojo sveikatos draudimo tarybos darbui vadovauja pirmininkas. Sveikatos apsaugos ministrui patvirtinus Privalomojo sveikatos draudimo tarybos sudėtį, ne vėliau kaip per 10 darbo dienų pradedami pirmininko rinkimai. Privalomojo sveikatos draudimo taryba, dalyvaujant ne mažiau kaip 4/5 Privalomojo sveikatos draudimo tarybos narių, iš šio straipsnio 3 dalies 1 punkte nurodytų subjektų renka Privalomojo sveikatos draudimo tarybos pirmininką. Išrinktu laikomas asmuo, surinkęs ne mažiau kaip pusę visų Privalomojo sveikatos draudimo tarybos narių balsų. Jeigu nė vienas kandidatas nesurenka reikiamo balsų skaičiaus, Privalomojo sveikatos draudimo taryba, dalyvaujant ne mažiau kaip 4/5 Privalomojo sveikatos draudimo tarybos narių, Privalomojo sveikatos draudimo tarybos pirmininką renka pakartotiniuose rinkimuose, kuriuose dalyvauja du daugiausia balsų surinkę kandidatai. Išrinktu Privalomojo sveikatos draudimo tarybos pirmininku laikomas asmuo, surinkęs posėdyje dalyvaujančių Privalomojo sveikatos draudimo tarybos narių balsų daugumą.
>>> 7. Privalomojo sveikatos draudimo tarybos nariu gali būti tvirtinamas tik nepriekaištingos reputacijos, turintis aukštąjį universitetinį arba jam prilygintą išsilavinimą Lietuvos Respublikos pilietis. Privalomojo sveikatos draudimo tarybos nariu, atstovaujančiu valstybės institucijoms, gali būti tvirtinamas tik asmuo, turintis ne trumpesnę kaip dvejų metų darbo (valstybės tarnybos) patirtį šio straipsnio 3 dalies 1 punkte nurodytose Privalomojo sveikatos draudimo tarybos narius deleguojančiose valstybės institucijose, o Privalomojo sveikatos draudimo tarybos nariu, atstovaujančiu draudėjų (darbdavių) ir apdraustųjų interesams, – ne trumpesnę kaip dvejų metų narystės (atstovavimo) šio straipsnio 3 dalies 2 ir 3 punktuose nurodytose organizacijose patirtį. Kriterijai, kuriais remiantis asmuo negali būti laikomas nepriekaištingos reputacijos, taikomi tokie patys, kokie yra nustatyti Lietuvos Respublikos valstybės tarnybos įstatyme valstybės tarnautojams.
>>> 8. Privalomojo sveikatos draudimo tarybos nariais negali būti:
>>> 1) įstaigų, įmonių ir organizacijų, kurios verčiasi farmacine veikla, išskyrus asmens sveikatos priežiūros įstaigas, kuriose veikia ligoninės vaistinės, ortopedijos įmonių, medicinos priemonių rinkos subjektų valdymo organų nariai ir darbuotojai bei asmenys, ėję šias pareigas paskutinius vienus metus iki jų patvirtinimo Privalomojo sveikatos draudimo tarybos nariais dienos;
2) asmenys, pagal pareigas susiję tarpusavyje tiesioginio pavaldumo santykiais.
>>> 9. Privalomojo sveikatos draudimo taryba gali turėti visuomeninių patarėjų. Jų skaičius, funkcijos, kompetencija ir skyrimo (atrankos) tvarka nustatyta Tarybos nuostatuose.
10. Privalomojo sveikatos draudimo tarybos nariai ir visuomeniniai patarėjai privalo deklaruoti privačius interesus Lietuvos Respublikos viešųjų ir privačių interesų deri […]
11. Privalomojo sveikatos draudimo tarybos posėdžiai yra teisėti, jeigu juose dalyvauja ne mažiau kaip 1/2 Privalomojo sveikatos draudimo tarybos narių. Privalomojo sveik […]
12. Privalomojo sveikatos draudimo tarybos nario įgaliojimai nutrūksta, kai:
1) pasibaigia Privalomojo sveikatos draudimo tarybos kadencijos laikas ir sveikatos apsaugos ministras patvirtina naują Privalomojo sveikatos draudimo tarybos sudėtį;
2) jis miršta;
3) jis atsistatydina ir sveikatos apsaugos ministras Tarybos nuostatuose nustatyta tvarka išbraukia jį iš Privalomojo sveikatos draudimo tarybos;
4) jį atšaukia deleguojanti institucija ar organizacija ir sveikatos apsaugos ministras Tarybos nuostatuose nustatyta tvarka išbraukia jį iš Privalomojo sveikatos draudim […]
5) teismas pripažįsta jį neveiksniu;
6) jis neatitinka šio straipsnio 7, 8 ir 10 dalyse nustatytų reikalavimų ir sveikatos apsaugos ministras Tarybos nuostatuose nustatyta tvarka išbraukia jį iš Privalomojo  […]
13. Privalomojo sveikatos draudimo tarybos nario įgaliojimams nutrūkus šio straipsnio 12 dalies 2–6 punktuose nurodytais pagrindais, likusiam Privalomojo sveikatos draudi […]
14. Tarybos nuostatuose nustatyta tvarka Privalomojo sveikatos draudimo tarybos nario įgaliojimai stabdomi, jeigu jam įstatymų nustatyta tvarka yra pradėtas ikiteisminis  […]

### 2a5315c65e2f
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Privalomojo sveikatos draudimo taryba“, kuri paskutinį teisės aktą registre priėmė 2002-04-23
Register: „Privalomojo sveikatos draudimo taryba“ adopted 36 acts, the first 1999-02-11, the last 2002-04-23.
Adopted / register number of the citing law: Lietuvos Respublikos sveikatos draudimo įstatymas

### 73a86a8147b7
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Privalomojo sveikatos draudimo taryba“, kuri paskutinį teisės aktą registre priėmė 2002-04-23
Register: „Privalomojo sveikatos draudimo taryba“ adopted 36 acts, the first 1999-02-11, the last 2002-04-23.
Adopted / register number of the citing law: Lietuvos Respublikos sveikatos draudimo įstatymas

### b5202ae07896
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Privalomojo sveikatos draudimo taryba“, kuri paskutinį teisės aktą registre priėmė 2002-04-23
Register: „Privalomojo sveikatos draudimo taryba“ adopted 36 acts, the first 1999-02-11, the last 2002-04-23.
Adopted / register number of the citing law: Lietuvos Respublikos sveikatos draudimo įstatymas

### ece4551f5d06
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Privalomojo sveikatos draudimo taryba“, kuri paskutinį teisės aktą registre priėmė 2002-04-23
Register: „Privalomojo sveikatos draudimo taryba“ adopted 36 acts, the first 1999-02-11, the last 2002-04-23.
Adopted / register number of the citing law: Lietuvos Respublikos sveikatos draudimo įstatymas

### 57f2786f03f4
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Privalomojo sveikatos draudimo taryba“, kuri paskutinį teisės aktą registre priėmė 2002-04-23
Register: „Privalomojo sveikatos draudimo taryba“ adopted 36 acts, the first 1999-02-11, the last 2002-04-23.
Adopted / register number of the citing law: Lietuvos Respublikos sveikatos draudimo įstatymas

### eb272bc5f50e
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Privalomojo sveikatos draudimo taryba“, kuri paskutinį teisės aktą registre priėmė 2002-04-23
Register: „Privalomojo sveikatos draudimo taryba“ adopted 36 acts, the first 1999-02-11, the last 2002-04-23.
Adopted / register number of the citing law: Lietuvos Respublikos sveikatos draudimo įstatymas

---

## Lietuvos Respublikos 2011 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas
Citing article, whole:
6 straipsnis. Valstybės biudžeto asignavimų perskirstymas, asmeniui keičiant studijų programą
1. Asmeniui, kurio studijos yra valstybės finansuojamos, Lietuvos Respublikos mokslo ir studijų įstatymo ir kitų teisės aktų nustatyta tvarka keičiant studijų programą, valstybės biudžeto asignavimų sumos perskirstomos tarp valstybės biudžeto asignavimų valdytojų aukštosioms mokykloms suderinus tarpusavyje.
2. Finansų ministerija perskirsto tarp:
1) valstybinių universitetų, kai asmuo pereina iš vieno valstybinio universiteto į kitą;
>>> 2) valstybinių universitetų ir Švietimo ir mokslo ministerijos, kai asmuo pereina iš valstybinio universiteto į nevalstybinę aukštąją mokyklą ar atvirkščiai.
>>> 3. Švietimo ir mokslo ministerija perskirsto tarp:
1) kolegijų, kai asmuo pereina iš vienos kolegijos į kitą;
2) nevalstybinių aukštųjų mokyklų, kai asmuo pereina iš vienos nevalstybinės aukštosios mokyklos į kitą.

### 9856b6888be8
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2011 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

### 995f3f6eeac7
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2011 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

---

## LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 PAKEITIMO ĮSTATYMO NR. XII-2512 1 IR 3 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, whole:
28 straipsnis. 1 straipsnyje išdėstyto Lietuvos Respublikos socialinio draudimo pensijų įstatymo papildymas nauju 61 straipsniu
1. Papildyti 1 straipsnyje išdėstytą Lietuvos Respublikos socialinio draudimo pensijų įstatymą nauju 61 straipsniu:
>>> „61 straipsnis. Socialinio draudimo senatvės pensijų skyrimas vietoj pensijų, paskirtų iki 1994 m. gruodžio 31 d.
>>> Asmenys, kurie gauna iki 1994 m. gruodžio 31 d. paskirtas senatvės pensijas, turi teisę kreiptis dėl pensijų skyrimo pagal šio įstatymo nuostatas. Šiems asmenims senatvės pensijos bendroji dalis apskaičiuojama šio įstatymo 45 straipsnio 1 dalyje, o individualioji dalis – šio įstatymo 18 straipsnyje nustatyta tvarka.“
2. Buvusį 1 straipsnyje išdėstyto Lietuvos Respublikos socialinio draudimo pensijų įstatymo 61 straipsnį laikyti 62 straipsniu.

### xbdbb14f228b
Tool says: a time limit has passed.
Details: terminas 1994-12-31 ankstesnis už priėmimo datą 2017-12-12 | limit: 1994-12-31, adopted: 2017-12-12
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 PAKEITIMO ĮSTATYMO NR. XII-2512 1 IR 3 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### xfd3d20a78fd
Tool says: a time limit has passed.
Details: terminas 1994-12-31 ankstesnis už priėmimo datą 2017-12-12 | limit: 1994-12-31, adopted: 2017-12-12
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 PAKEITIMO ĮSTATYMO NR. XII-2512 1 IR 3 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos vienkartinių kompensacijų asmenims, kurių sveikatai padaryta žala likviduojant Černobylio atominės elektrinės avarijos padarinius, ir jų še
Citing article, whole:
7 straipsnis. Asmenys, turintys teisę į vienkartinę kompensaciją už priverstinius darbus
¶1 Teisę į vienkartinę kompensaciją už priverstinius darbus turi asmenys, atitinkantys visas šias sąlygas:
1) jie Antrojo pasaulinio karo ir okupacijų metais buvo išvežti priverstiniams darbams ir (arba) buvo getuose, įkalinimo įstaigose ir (arba) kitose laisvės atėmimo vietose ir jiems pagal Lietuvos Respublikos asmenų, represuotų už pasipriešinimą okupaciniams režimams, teisių atkūrimo įstatymą yra atkurtos visos pilietinės jų teisės arba buvo mažamečių fašistinių prievartinio įkalinimo vietų kaliniai;
>>> 2) jiems nebuvo išmokėtos vienkartinės kompensacijos už priverstinius darbus pagal Lietuvos Ministrų Tarybos 1989 m. liepos 24 d. nutarimą Nr. 160 „Dėl žalos atlyginimo reabilituotiems asmenims, suimtiems arba nuteistiems nuo 1940 m. birželio 15 d. iki 1981 m. birželio 1 d.“, Lietuvos Respublikos Vyriausybės 1994 m. kovo 31 d. nutarimą Nr. 222 „Dėl kompensacijų, mokamų kai kuriems reabilituotiems asmenims, padidinimo“ ir Lietuvos Respublikos Vyriausybės 1991 m. rugpjūčio 12 d. nutarimą Nr. 327 „Dėl žalos atlyginimo asmenims, Antrojo pasaulinio karo ir okupacijų metais išvežtiems priverstiniams darbams, buvusiems getuose, įkalinimo įstaigose ir kitose laisvės atėmimo vietose“.

### x7ab720fb6c8
Tool says: a time limit has passed.
Details: terminas 1981-06-01 ankstesnis už priėmimo datą 2024-10-17 | limit: 1981-06-01, adopted: 2024-10-17
Adopted / register number of the citing law: Lietuvos Respublikos vienkartinių kompensacijų asmenims, kurių sveikatai padaryta žala likviduojant Černobylio atominės elektrinės avarijos padarinius, ir jų šeimos nariams, taip pat asmenims, Antrojo

---

## Lietuvos Respublikos teisėkūros pagrindų įstatymas
Citing article, whole:
21 straipsnis. Konstitucinio Teismo aktų registravimas, oficialus paskelbimas ir įsigaliojimas. Konstitucinio Teismo pirmininko pranešimų registravimas ir oficialus paskelbimas
>>> 1. Konstitucinio Teismo nutarimai ir sprendimai dėl Konstitucinio Teismo nutarimo išaiškinimo, taip pat Konstitucinio Teismo pirmininko pranešimai dėl ginčijamo akto galiojimo sustabdymo ir dėl sustabdyto akto galiojimo atnaujinimo registruojami ir oficialiai skelbiami Teisės aktų registro informacinėje sistemoje.
2. Pasirašyti Konstitucinio Teismo nutarimai ir sprendimai dėl Konstitucinio Teismo nutarimo išaiškinimo ne vėliau kaip kitą darbo dieną pateikiami Teisės aktų registro informacinei sistemai. Šie Konstitucinio Teismo aktai Teisės aktų registro informacinėje sistemoje turi būti įregistruoti ir oficialiai paskelbti ne vėliau kaip kitą darbo dieną po jų pateikimo Teisės aktų registro informacinei sistemai, jeigu pačiuose aktuose nenustatyta kita paskelbimo data.
>>> 3. Konstitucinio Teismo pirmininko pranešimai dėl ginčijamo akto galiojimo sustabdymo ir dėl sustabdyto akto galiojimo atnaujinimo Teisės aktų registro informacinėje sistemoje turi būti įregistruoti ir oficialiai paskelbti jų pateikimo Teisės aktų registro informacinei sistemai dieną.
>>> 4. Konstitucinio Teismo nutarimai ir sprendimai dėl Konstitucinio Teismo nutarimo išaiškinimo, taip pat Konstitucinio Teismo pirmininko pranešimai dėl ginčijamo akto galiojimo sustabdymo ir dėl sustabdyto akto galiojimo atnaujinimo įsigalioja jų oficialaus paskelbimo Teisės aktų registro informacinėje sistemoje dieną.

### 86a267bef5df
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos teisėkūros pagrindų įstatymas

### 26873d519808
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos teisėkūros pagrindų įstatymas

### 9fa84d31d23c
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos teisėkūros pagrindų įstatymas

---

## Lietuvos Respublikos 2016 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas
Citing article, whole:
5 straipsnis. Valstybės biudžeto asignavimų perskirstymas, asmeniui keičiant studijų programą
1. Asmeniui, kurio studijos yra valstybės finansuojamos, Lietuvos Respublikos mokslo ir studijų įstatymo (toliau – Mokslo ir studijų įstatymas) ir studijų programos keitimo tvarką reglamentuojančių kitų teisės aktų nustatyta tvarka keičiant studijų programą, valstybės biudžeto asignavimų sumos perskirstomos tarp valstybės biudžeto asignavimų valdytojų aukštosioms mokykloms suderinus tarpusavyje.
2. Finansų ministerija valstybės biudžeto asignavimų sumas perskirsto tarp:
1) valstybinių universitetų, kai asmuo pereina iš vieno valstybinio universiteto į kitą;
>>> 2) valstybinių universitetų ir Lietuvos Respublikos švietimo ir mokslo ministerijos (toliau – Švietimo ir mokslo ministerija), kai asmuo pereina iš valstybinio universiteto į nevalstybinę aukštąją mokyklą ar atvirkščiai.
>>> 3. Švietimo ir mokslo ministerija asignavimų sumas perskirsto tarp:
1) kolegijų, kai asmuo pereina iš vienos kolegijos į kitą;
2) nevalstybinių aukštųjų mokyklų, kai asmuo pereina iš vienos nevalstybinės aukštosios mokyklos į kitą.

### 76a37da4bd6a
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2016 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

### df2412be4ee3
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2016 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
200 straipsnis. Kandidatų į skiriamas pareigas pristatymas
>>> 1. Seimo nutarimų dėl siūlomų kandidatų paskyrimo Lietuvos Respublikos Konstitucinio Teismo teisėjais projektai Seimo posėdžių sekretoriate registruojami ne vėliau kaip prieš šešis mėnesius iki Konstitucinio Teismo teisėjų kadencijos pabaigos.
>>> 2. Jeigu šio statuto 202 straipsnio nustatyta tvarka apsvarsčius kandidatūrą į Konstitucinio Teismo teisėjus teisėjas nepaskiriamas, naujas Seimo nutarimo dėl siūlomo kandidato paskyrimo Lietuvos Respublikos Konstitucinio Teismo teisėju projektas Seimo posėdžių sekretoriate turi būti įregistruotas ne vėliau kaip per dvi savaites nuo tokio sprendimo priėmimo dienos.
>>> 3. Kandidatai į Konstitucinio Teismo teisėjus Seimo posėdyje pristatomi ne vėliau kaip per dvi savaites nuo atitinkamų Seimo nutarimų projektų įregistravimo Seimo posėdžių sekretoriate dienos.
4. Apie Konstitucinio Teismo ir Aukščiausiojo Teismo teisėjų kandidatūras turi būti paskelbta Seimo interneto svetainėje ne vėliau kaip prieš 10 dienų iki kandidatų pristatymo Seimo posėdyje.
5. Kandidatų biografijų duomenys iki pristatymo Seimo posėdyje turi būti pateikti Seimo nariams.
6. Kandidatus į Seimo skiriamas pareigas ar pareigas, į kurias skiriant reikia Seimo pritarimo, Seimo posėdyje pristato asmuo, teikiantis tas kandidatūras ar kolegialios institucijos (in corpore) sudėtį.
7. Seimo posėdyje kandidatui pristatyti skiriama iki 10 minučių, o kolegialios institucijos nariams pristatyti – iki 20 minučių.
8. Kandidatai, įskaitant kolegialių institucijų (in corpore) narius, turi dalyvauti Seimo posėdyje, kuriame jie pristatomi.
9. Kandidatams į Konstitucinio Teismo ir Aukščiausiojo Teismo teisėjus, taip pat kandidatams į valstybės institucijų vadovų pareigas Seimo posėdyje po pristatymo suteikiamas žodis (iki 10 minučių).
10. Kandidatai turi atsakyti į Seimo narių klausimus: iki 15 minučių skiriama kiekvienam kandidatui į Konstitucinio Teismo ir Aukščiausiojo Teismo teisėjus, taip pat kiekvienam kitam kandidatui ir iki 30 minučių – visiems kandidatams į kolegialias institucijas.

### 06aba4f631af
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Seimo posėdžių sekretoriatas“, kuri paskutinį teisės aktą registre priėmė 2012-06-15
Register: „Lietuvos Respublikos Seimo posėdžių sekretoriatas“ adopted 131 acts, the first 2008-05-28, the last 2012-06-15.
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

### 3aacaed5a3d0
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Seimo posėdžių sekretoriatas“, kuri paskutinį teisės aktą registre priėmė 2012-06-15
Register: „Lietuvos Respublikos Seimo posėdžių sekretoriatas“ adopted 131 acts, the first 2008-05-28, the last 2012-06-15.
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

### 0d1afcf8a692
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Seimo posėdžių sekretoriatas“, kuri paskutinį teisės aktą registre priėmė 2012-06-15
Register: „Lietuvos Respublikos Seimo posėdžių sekretoriatas“ adopted 131 acts, the first 2008-05-28, the last 2012-06-15.
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

---

## LIETUVOS RESPUBLIKOS KREDITO UNIJŲ ĮSTATYMO NR. I-796 5, 10, 21, 29, 40, 45, 51, 52 STRAIPSNIŲ PAKEITIMO IR 52, 53 STRAIPSNIŲ PRIPAŽINIMO NETEKUSIAIS GALIOS ĮST
Citing article, whole:
11 straipsnis. Įstatymo įsigaliojimas ir taikymas
1. Šio įstatymo 7 straipsnis, išskyrus 1 dalyje išdėstytos Lietuvos Respublikos kredito unijų įstatymo 51 straipsnio 4 dalies 2 punktą, 9 ir 10 straipsniai įsigalioja 2023 m. sausio 1 d.
>>> 2. Lietuvos Respublikos kredito unijų įstatymo 51, 52 ir 53 straipsnių nuostatos dėl finansinių ataskaitų rinkinių audito iki 2023 m. sausio 1 d. taikomos tik centrinių kredito unijų narėmis nesančioms kredito unijoms, kurios pagal Lietuvos Respublikos kredito unijų įstatymo 71 straipsnio nuostatas iki 2018 m. sausio 1 d. yra gavusios Lietuvos banko sutikimą vykdyti pertvarkymą.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
Respublikos Prezidentė Dalia Grybauskaitė

### x213f56872db
Tool says: a time limit has passed.
Details: terminas 2018-01-01 ankstesnis už priėmimo datą 2019-05-28 | limit: 2018-01-01, adopted: 2019-05-28
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS KREDITO UNIJŲ ĮSTATYMO NR. I-796 5, 10, 21, 29, 40, 45, 51, 52 STRAIPSNIŲ PAKEITIMO IR 52, 53 STRAIPSNIŲ PRIPAŽINIMO NETEKUSIAIS GALIOS ĮSTATYMAS

---

## LIETUVOS RESPUBLIKOS ŽEMĖS ĮSTATYMO NR. I-446 2, 7, 10, 11, 12, 13, 22, 27, 30, 34, 35, 37, 39, 40, 41, 43, 45, 46, 47, 48, 49, 50, 51, 52 STRAIPSNIŲ PAKEITIMO 
Citing article, whole:
1 straipsnis. 5 straipsnio pakeitimas
Pakeisti 5 straipsnį ir jį išdėstyti taip:
„5 straipsnis. 11 straipsnio pakeitimas
Pakeisti 11 straipsnį ir jį išdėstyti taip:
„11 straipsnis. Valstybinės žemės nuosavybės teisės perleidimas
1. Valstybinės žemės sklypus kitų asmenų nuosavybėn įstatymų ir kitų teisės aktų nustatyta tvarka perleidžia:
1) centralizuotai valdomo valstybės turto valdytojas – kai valstybinės žemės sklypai pagal teritorijų planavimo dokumentus ar žemės valdos projektus yra priskirti įstatymų nustatyta tvarka, pritarus Nacionalinei žemės tarnybai Vyriausybės nustatyta tvarka, parduodamam valstybei arba savivaldybei nuosavybės teise priklausančiam nekilnojamajam turtui arba viešųjų įstaigų, kurių savininkė ar dalininkė, turinti pusę ar daugiau balsų visuotiniame dalininkų susirinkime, yra valstybė, nuosavybės teise priklausantiems statiniams, patalpoms ar jų dalims ir kitų viešųjų įstaigų nuosavybės teise priklausantiems statiniams, patalpoms ar jų dalims, kurių pardavimui centralizuotai valdomo valstybės turto valdytojas konkurencingos procedūros būdu buvo atrinktas kaip atitinkamų paslaugų teikėjas. Valstybinės žemės pirkimo–pardavimo sutartį sudaro centralizuotai valdomo valstybės turto valdytojo vadovas;
2) Vyriausybė – kai šio ir kitų įstatymų nustatytais atvejais valstybinės žemės sklypai yra perduodami neatlygintinai savivaldybių nuosavybėn;
3) Nacionalinė žemės tarnyba – visais kitais atvejais. Sprendimą parduoti valstybinės žemės sklypą priima ir valstybinės žemės pirkimo–pardavimo sutartį sudaro Nacionalinės žemės tarnybos vadovas arba jo įgaliotas viešojo administravimo funkcijas vykdančiame Nacionalinės žemės tarnybos padalinyje vadovaujamas pareigas einantis valstybės tarnautojas.
2. Valstybinės žemės pirkimo–pardavimo sutartyje turi būti numatoma, kad pirkėjas savo lėšomis per 3 mėnesius nuo žemės sklypo perdavimo privalo įregistruoti nuosavybės teisę į žemės sklypą Nekilnojamojo turto registre. Jeigu per nustatytą 3 mėnesių laikotarpį pirkėjas neįregistruoja nuosavybės teisės perėjimo fakto, valstybinės žemės pardavėjas turi kreiptis į teismą su prašymu dėl valstybinės žemės pirkimo–pardavimo sutarties įregistravimo ir dėl nuostolių, patirtų dėl sutarties neįregistravimo, atlyginimo.
3. Pagal Žemės reformos įstatymą suformuoti valstybinės žemės sklypai parduodami Žemės reformos įstatymo nustatyta tvarka.
4. Valstybinės žemės sklypai, išskyrus šio straipsnio 5 dalyje nustatytus atvejus, parduodami aukciono būdu asmeniui, kuris už parduodamą žemės sklypą pasiūlo didžiausią kainą.
5. Valstybinės žemės sklypai parduodami be aukciono:
1) jeigu jie užstatyti fiziniams ir juridiniams asmenims nuosavybės teise priklausančiais statiniais ar įrenginiais ir naudojami bei būtini jiems eksploatuoti pagal pagrindinę žemės naudojimo paskirtį ir (ar) naudojimo būdą, išskyrus valstybinės žemės sklypus, kuriuose pastatyti laikini statiniai, nutiesti tik inžineriniai tinklai ir (ar) pastatyti tik neturintys aiškios funkcinės priklausomybės ar apibrėžto naudojimo arba ūkinės veiklos pobūdžio statiniai, kurie tarnauja pagrindiniam statiniui ar įrenginiui arba jo priklausiniui, išskyrus valstybinės žemės sklypus, kurie yra reikalingi viešosioms įstaigoms nuosavybės teise priklausantiems statiniams, patalpoms ar jų dalims eksploatuoti ir yra Vyriausybės nustatyta tvarka, pritarus Nacionalinei žemės tarnybai Vyriausybės nustatyta tvarka, parduodami centralizuotai valdomo valstybės turto valdytojo organizuojamuose viešuose aukcionuose, taip pat išskyrus šio straipsnio 11 dalyje nurodytą išimtį. Valstybinės žemės sklypai parduodami tokio dydžio, kuris yra naudojamas ir būtinas statiniams ar įrenginiams eksploatuoti pagal Nekilnojamojo turto kadastre įrašytą jų tiesioginę paskirtį;
>>> 2) jeigu teisės aktų nustatyta tvarka jie suteikti sodininkų bendrijoms, – šių bendrijų nariams, taip pat kiti mėgėjų sodo teritorijoje esantys žemės sklypai – jų naudotojams. Sodo sklypai, sodininkų bendrijos valdybos sprendimais suteikti bendrijų nariams ir naudotojams iki 1995 m. gegužės 18 d., prilyginami suteiktiems teisės aktų nustatyta tvarka;
3) jeigu teisės aktų nustatyta tvarka jie suteikti individualiems gyvenamiesiems namams statyti miesto ir kaimo gyvenamosiose vietovėse ir už šiuos valstybinės žemės sklypus nustatyta tvarka įmokėtos įmokos pinigais ar valstybės vienkartinėmis išmokomis;
4) jeigu jie įsiterpę tarp privačių žemės sklypų ir neviršija šio įstatymo 9 straipsnio 7 dalyje ar Saugomų teritorijų įstatyme, ar Žemės reformos įstatyme, ar Žemės ūkio paskirties žemės įsigijimo įstatyme, ar Miškų įstatyme nustatyto dydžio, – šių sklypų savininkams;
5) jeigu jie yra su įrengtais akvakultūros tvenkiniais (įskaitant užtvankos įrenginių užimtą žemę), – tvenkiniuose akvakultūrai naudojamų statinių ar įrenginių savininkams. Iš valstybės įsigyto žemės sklypo pagrindinė žemės naudojimo paskirtis ir veiklos žemės sklype pobūdis (žuvų veisimas, auginimas ir žvejyba akvakultūros tvenkiniuose) keičiami ne anksčiau kaip po 5 metų nuo šio žemės sklypo įsigijimo dienos;
6) jeigu žemės sklypas valstybei priklauso bendrosios dalinės nuosavybės teise su kitais bendraturčiais – privačiais asmenimis, – šiems bendraturčiams, kai nėra galimybės atidalyti valstybei nuosavybės teise priklausančios žemės sklypo dalies ir suformuoti atskiro žemės sklypo ir išskyrus atvejus, kai sklypas užstatytas statiniais ir (ar) įrenginiais;
7) kitais valstybinės žemės nuosavybės teisės perleidimą reglamentuojančių įstatymų nustatytais atvejais.
6. Parduodamų valstybinės žemės sklypų dydis nustatomas pagal teritorijų planavimo dokumentus ar žemės valdos projektus. Didžiausius parduodamų valstybinės žemės sklypų dydžius nustato Žemės reformos įstatymas ir kiti įstatymai.
7. Valstybinės žemės sklypų pardavimo aukciono būdu ir be aukciono tvarką nustato Vyriausybė.
8. Žemės ūkio paskirties ir miškų ūkio paskirties valstybinės žemės, taip pat gamtos ir kultūros paveldo objektų teritorijose bei kitose saugomose teritorijose esančios valstybinės žemės perleidimo ypatumus gali nustatyti kiti įstatymai.
9. Vandens telkiniai, išskyrus priskirtus valstybinės reikšmės paviršiniams vandens telkiniams, šio įstatymo ir Žemės reformos įstatymo nustatyta tvarka ir sąlygomis gali būti perleidžiami fizinių ir juridinių asmenų nuosavybėn.
10. Valstybinės žemės sklypų, reikalingų naujos branduolinės (atominės) elektrinės, nurodytos Lietuvos Respublikos branduolinės (atominės) elektrinės įstatyme, projektui įgyvendinti, perleidimo tvarką ir sąlygas nustato Branduolinės (atominės) elektrinės įstatymas.
11. Valstybinė žemė negali būti parduodama privačion nuosavybėn, jeigu pagal teritorijų planavimo dokumentus nustatyta, kad statiniai ir (ar) įrenginiai, esantys valstybinėje žemėje, turi būti nugriauti (nukelti ar pašalinti).“.“

### xa59503c0ee4
Tool says: a time limit has passed.
Details: terminas 1995-05-18 ankstesnis už priėmimo datą 2023-12-14 | limit: 1995-05-18, adopted: 2023-12-14
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ŽEMĖS ĮSTATYMO NR. I-446 2, 7, 10, 11, 12, 13, 22, 27, 30, 34, 35, 37, 39, 40, 41, 43, 45, 46, 47, 48, 49, 50, 51, 52 STRAIPSNIŲ PAKEITIMO IR ĮSTATYMO PAPILDYMO 30^1, 35^1, 35^2 I

---

## Lietuvos Respublikos teisėjams nesumokėtos darbo užmokesčio dalies grąžinimo įstatymas
Citing article, whole:
1 straipsnis. Įstatymo paskirtis
>>> ¶1 Šio įstatymo paskirtis – grąžinti teisėjams nesumokėtą teisėjų darbo užmokesčio ir kitų neišmokėtų išmokų, kurių dydis priklauso nuo teisėjų darbo užmokesčio, dalį, kurią sudaro per šio įstatymo 2 straipsnyje nustatytą laikotarpį pagal teisės aktus, reglamentavusius teisėjų darbo užmokestį iki 1999 m. gruodžio 31 d., teisėjams išmokėtino ir per tą patį laikotarpį jiems išmokėto darbo užmokesčio dydžių ir kitų neišmokėtų išmokų skirtumas (toliau – nesumokėta darbo užmokesčio dalis).

### x630f6502d31
Tool says: a time limit has passed.
Details: terminas 1999-12-31 ankstesnis už priėmimo datą 2008-10-28 | limit: 1999-12-31, adopted: 2008-10-28
Adopted / register number of the citing law: Lietuvos Respublikos teisėjams nesumokėtos darbo užmokesčio dalies grąžinimo įstatymas

---

## Lietuvos Respublikos pasipriešinimo 1940-1990 metų okupacijoms dalyvių teisinio statuso įstatymas
Citing article, whole:
5 straipsnis. Asmenys, prilyginami laisvės kovų dalyviams
¶1 Laisvės kovų dalyviams prilygintais asmenimis pripažįstami:
>>> 1) Lietuvos Respublikos atsargos karininkai, buvę vidaus reikalų sistemos pareigūnai, sukarintų organizacijų nariai, taip pat valstybės civilinių įstaigų pareigūnai ir tarnautojai, mokslo ir kultūros veikėjai, visuomeninių ir politinių organizacijų nariai bei kiti Lietuvos Respublikos piliečiai, kurie iki 1940 m. birželio 15 d. veikė stiprindami Lietuvos valstybės nepriklausomybę, teritorijos vientisumą ir konstitucinę santvarką ir dėl šios veiklos sovietų okupacijos metais buvo suimti, įkalinti, nuteisti mirties bausme ir mirties bausmė buvo įvykdyta arba buvo nužudyti, žuvo, mirė įkalinimo metu;
2) asmenys, kurie organizavo ar dalyvavo GULAG’o politinių kalinių masiniuose streikuose ir streikų malšinimo metu žuvo arba po numalšinimo buvo nuteisti papildoma bausme ar perkelti į uždaruosius kalėjimus ar kitus ypatinguosius lagerius;
3) žydų gelbėtojai holokausto metu.

### xb03bf691529
Tool says: a time limit has passed.
Details: terminas 1940-06-15 ankstesnis už priėmimo datą 1997-01-23 | limit: 1940-06-15, adopted: 1997-01-23
Adopted / register number of the citing law: Lietuvos Respublikos pasipriešinimo 1940-1990 metų okupacijoms dalyvių teisinio statuso įstatymas

---

## Lietuvos Respublikos individualių (personalinių) įmonių ir ūkinių bendrijų atleidimo nuo nesumokėtų privalomojo sveikatos draudimo įmokų, baudų ir delspinigių į
Citing article, whole:
2 straipsnis. Atleidimas nuo nesumokėtų privalomojo sveikatos draudimo įmokų ir baudų bei delspinigių
>>> 1. Individualios (personalinės) įmonės ir ūkinės bendrijos, nevykdžiusios komercinės ūkinės veiklos ir dėl šios priežasties negavusios bet kurios rūšies pajamų laikotarpiu nuo 2000 m. sausio 1 d. iki 2000 m. spalio 31 d., ir tai deklaravusios teisės aktų nustatyta tvarka, atleidžiamos nuo nesumokėtų privalomojo sveikatos draudimo įmokų už šių įmonių savininkus bei ūkinių bendrijų narius ir baudų bei delspinigių už laikotarpį nuo 2000 m. sausio 1 d. iki 2000 m. spalio 31 d.
2. Atleidimo nuo nesumokėtų privalomojo sveikatos draudimo įmokų, baudų ir delspinigių, nurodytų šio straipsnio 1 dalyje už laikotarpį nuo 2000 m. sausio 1 d. iki 2000 m. spalio 31 d., tvarką nustato Vyriausybė.
3. Iki šio Įstatymo įsigaliojimo sumokėtos privalomojo sveikatos draudimo įmokų, delspinigių ir baudų sumos negrąžinamos.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS VALDAS ADAMKUS
______________

### x4b1c32e6186
Tool says: a time limit has passed.
Details: terminas 2000-10-31 ankstesnis už priėmimo datą 2002-09-24 | limit: 2000-10-31, adopted: 2002-09-24
Adopted / register number of the citing law: Lietuvos Respublikos individualių (personalinių) įmonių ir ūkinių bendrijų atleidimo nuo nesumokėtų privalomojo sveikatos draudimo įmokų, baudų ir delspinigių įstatymas

### xa4817aa4d49
Tool says: a time limit has passed.
Details: terminas 2000-10-31 ankstesnis už priėmimo datą 2002-09-24 | limit: 2000-10-31, adopted: 2002-09-24
Adopted / register number of the citing law: Lietuvos Respublikos individualių (personalinių) įmonių ir ūkinių bendrijų atleidimo nuo nesumokėtų privalomojo sveikatos draudimo įmokų, baudų ir delspinigių įstatymas

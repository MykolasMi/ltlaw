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

## Lietuvos Respublikos viešųjų pirkimų, atliekamų gynybos ir saugumo srityje, įstatymas
Citing article, long: the part in question whole, the rest shortened:
19 straipsnis. Pirkimo būdai ir jų pasirinkimo sąlygos
1. Pirkimo būdai:
1) ribotas konkursas;
2) skelbiamos derybos;
3) neskelbiamos derybos;
4) konkurencinis dialogas;
5) atviras konkursas.
2. Perkančioji organizacija riboto konkurso būdą ar skelbiamų derybų būdą gali pasirinkti be apribojimų, atsižvelgdama į konkretaus pirkimo ypatumus. Perkančioji organiza […]
3. Ypač sudėtingų pirkimų atvejais, kai perkančioji organizacija mano, kad atliekant pirkimą riboto konkurso būdu arba skelbiamų derybų būdu pirkimo sutarties sudaryti ne […]
1) pagal šio įstatymo 40 straipsnio 3 dalies 2, 3 ir 4 punktų nuostatas negali objektyviai nustatyti pirkimo objekto techninių reikalavimų, kurie tenkintų jos poreikius a […]
2) negali objektyviai apibrėžti pirkimo finansinių ir (arba) teisinių sąlygų.
4. Prekių, paslaugų ir darbų pirkimas neskelbiamų derybų būdu galimas, jeigu yra bent viena iš šių sąlygų:
1) kai paskelbus atvirą ar ribotą konkursą, skelbiamas derybas ar konkurencinį dialogą iš viso nebuvo gauta arba nebuvo gauta nė vieno tinkamo (atitinkančio keliamus reikalavimus, kurie būtini perkančiosios organizacijos poreikiams patenkinti) pasiūlymo arba paraiškos, jeigu šiuo pagrindu pasirinkus neskelbiamų derybų būdą iš esmės nepakeičiamos pradinės pirkimo sutarties sąlygos ir jeigu Europos Komisijos prašymu jai pateikiama ataskaita šio įstatymo 48 straipsnyje nustatyta tvarka;
>>> 2) jeigu atviram ar ribotam konkursui, skelbiamoms deryboms ar konkurenciniam dialogui pateikti pasiūlymai nesuderinami su šio įstatymo 7, 20 straipsniuose, 21 straipsnio 1, 2, 3, 4 dalyse, 22 straipsnio 2, 3, 4, 5, 6, 14 dalyse, 23 straipsnio 2, 3, 4, 5, 10 dalyse, 24 straipsnio 4 dalyje, 28 straipsnio 1, 2 dalyse, 29 straipsnyje, [[33 straipsnio 1, 2, 3, 4, 5 dalyse]], 34, 35, 36, 37, 39, 41, 42, 43, 44, 50 straipsniuose nustatytais reikalavimais arba juose buvo nurodytos perkančiajai organizacijai nepriimtinos kainos, o pirkimo sąlygos iš esmės nekeičiamos, ir į neskelbiamas derybas kviečiami visi pasiūlymus pateikę tiekėjai, atitinkantys perkančiosios organizacijos pirkimo dokumentuose nustatytus minimalius kvalifikacinius ir pasiūlymų pateikimo reikalavimus;
3) jeigu dėl krizės susidarius ekstremaliajai situacijai riboto konkurso ar skelbiamų derybų nustatytų terminų, įskaitant šio įstatymo 27 straipsnio 9 dalyje nurodytus sutrumpintus terminus, laikytis neįmanoma;
4) jeigu neišvengiamai pirkimą būtina atlikti ypač skubiai, kai dėl įvykių, kurių perkančioji organizacija negalėjo numatyti, neįmanoma atlikti pirkimo riboto konkurso būdu arba skelbiamų derybų būdu laikantis šiame įstatyme nustatytų terminų, įskaitant šio įstatymo 27 straipsnio 9 dalyje nurodytus sutrumpintus terminus. Aplinkybės, kuriomis pateisinama ypatinga skuba, jokiu būdu negali priklausyti nuo perkančiosios organizacijos;
5) jeigu dėl techninių priežasčių arba dėl priežasčių, susijusių su išimtinių teisių apsauga, pirkimo sutartis gali būti sudaroma tik su konkrečiu tiekėju.
5. Prekių ir paslaugų pirkimas neskelbiamų derybų būdu taip pat galimas, jeigu yra bent viena iš šių sąlygų:
1) perkant mokslinių tyrimų ir eksperimentinės plėtros paslaugas, išskyrus šio įstatymo 3 straipsnyje nurodytas paslaugas;
2) jeigu perkamos prekės gaminamos tik mokslinių tyrimų ir eksperimentinės plėtros tikslais ir jeigu nesiekiama įsigyjamų prekių masine gamyba sustiprinti tiekėjo komerci […]
6. Prekių pirkimas neskelbiamų derybų būdu galimas, jeigu yra bent viena iš šių sąlygų:
1) kai pirkimo sutarties pagrindu su tuo pačiu tiekėju yra sudaroma papildoma pirkimo sutartis, kuria siekiama iš dalies pakeisti pradinėje pirkimo sutartyje numatytų tie […]
2) kai prekės kotiruojamos ir perkamos prekių rinkoje;
3) kai ypač palankiomis sąlygomis perkama iš tiekėjo, kuris yra likviduojamas, restruktūrizuojamas, bankrutuojantis, bankrutavęs ar su kreditoriais sudaręs taikos sutartį […]
7. Paslaugų ir darbų pirkimas neskelbiamų derybų būdu galimas, jeigu yra bent viena iš šių sąlygų:
1) kai dėl aplinkybių, kurių nebuvo galima numatyti, paaiškėja, kad yra reikalingi papildomi darbai arba paslaugos, kurie nebuvo įrašyti į pradinį projektą ar sudarytą pi […]
2) perkant iš to paties tiekėjo naujas paslaugas ar darbus, panašius į tuos, kokie buvo pirkti pagal ankstesnę pirkimo sutartį, jeigu ankstesnioji pirkimo sutartis buvo s […]
8. Oro ir jūrų transporto paslaugos kitoje valstybėje narėje ar trečiojoje valstybėje dislokuojamų ar dislokuotų Lietuvos kariuomenės karinių vienetų ar saugumo pajėgų re […]
9. Tarptautinis pirkimas neskelbiamų derybų būdu gali būti pradedamas tik gavus Viešųjų pirkimų tarnybos sutikimą dėl tokio pirkimo būdo pasirinkimo, išskyrus atvejus, ka […]
10. Perkančioji organizacija, atlikusi pirkimą neskelbiamų derybų būdu, šio įstatymo 45 straipsnyje nurodytame skelbime apie sudarytą pirkimo sutartį nurodo šio straipsni […]

Cited law (Lietuvos Respublikos viešųjų pirkimų, atliekamų gynybos ir saugumo srityje, įstatymas), 33 straipsnis today:
33 straipsnis. Tiekėjų kvalifikacija
1. Perkančioji organizacija privalo nustatyti, ar tiekėjas yra kompetentingas, patikimas ir pajėgus įvykdyti pirkimo sąlygas, todėl ji skelbime apie pirkimą ar kituose pi […]
1) nustatyti, kurias iš šio įstatymo 34 straipsnio 2 dalyje nurodytų sąlygų atitinkančių tiekėjų pateiktos paraiškos ir pasiūlymai bus atmetami;
2) pareikalauti, kad kandidatai ar dalyviai turėtų teisę verstis ta veikla, kuri reikalinga pirkimo sutarčiai įvykdyti, ir šią teisę įrodytų šio įstatymo 35 straipsnyje n […]
3) nustatyti minimalius kandidatų ar dalyvių ekonominės ir finansinės būklės, techninio ir profesinio pajėgumo reikalavimus ir pareikalauti, kad kandidatai ar dalyviai pa […]
4) nustatyti kandidatų ar dalyvių ekonominės ir finansinės būklės bei techninio ir profesinio pajėgumo vertinimo taisykles ir kriterijus, kuriais vadovaujantis bus atrenk […]
5) reikalauti, kad kandidatas ar dalyvis pateiktų nepriklausomos sertifikavimo įstaigos išduotus sertifikatus, patvirtinančius jo taikomos kokybės vadybos sistemos ir (ar […]
6) su įslaptinta informacija susijusių pirkimų atvejais nustatyti, kad nebus kviečiami pateikti pasiūlymų kandidatai, kurie yra registruoti ir veikia valstybėse, su kurio […]
2. Perkančiosios organizacijos nustatyti minimalūs kandidatų ar dalyvių kvalifikaciniai reikalavimai negali dirbtinai riboti konkurencijos. Jie turi būti pagrįsti ir prop […]
3. Jeigu reikia, konkretaus pirkimo atveju kandidatas ar dalyvis gali remtis kitų ūkio subjektų ekonominiais, finansiniais, techniniais ir profesiniais pajėgumais, neatsi […]
4. Jeigu kandidatas ar dalyvis dėl pateisinamų priežasčių negali pateikti perkančiosios organizacijos reikalaujamų dokumentų, jis turi teisę vietoj jų pateikti kitus perk […]
5. Neteko galios nuo 2023-01-01
6. Perkančioji organizacija turi atmesti kandidato ar dalyvio paraišką ar pasiūlymą, jeigu kandidato ar dalyvio kvalifikacija neatitinka pirkimo dokumentuose nustatytų mi […]
7. Kandidatų ir dalyvių kvalifikaciniai duomenys vertinami vadovaujantis pirkimo dokumentuose nustatytais kriterijais ir procedūromis. Komisija priima sprendimą dėl kiekv […]
8. Atliekant supaprastinto pirkimo procedūras, vietoj kvalifikaciją patvirtinančių dokumentų perkančioji organizacija gali prašyti tiekėjų pateikti pirkimo dokumentuose n […]
9. Mobilizacijos, karo, nepaprastosios padėties atveju ar kai Vyriausybė, įvertinusi riziką, kad veiksniai, dėl kurių buvo ar gali būti paskelbta mobilizacija, įvesta kar […]
1) tiekėjas, jo subtiekėjas, ūkio subjektai, kurių pajėgumais remiamasi, tiekėjo siūlomų prekių (įskaitant jų sudedamąsias dalis, pakuotes) gamintojas ar juos kontroliuoj […]
2) tiekėjas, jo subtiekėjas, ūkio subjektas, kurio pajėgumais remiamasi, tiekėjo siūlomų prekių (įskaitant jų sudedamąsias dalis, pakuotes) gamintojas ar juos kontroliuoj […]
3) prekių (įskaitant jų sudedamąsias dalis, pakuotes) kilmė yra ar paslaugos teikiamos iš Viešųjų pirkimų įstatymo 92 straipsnio 15 dalyje numatytame sąraše nurodytų vals […]
4) Vyriausybė, vadovaudamasi Nacionaliniam saugumui užtikrinti svarbių objektų apsaugos įstatyme įtvirtintais kriterijais, yra priėmusi sprendimą, patvirtinantį, kad šios […]
5) perkančioji organizacija turi kompetentingų institucijų informacijos, kad šios dalies 1 ir 2 punktuose nurodyti subjektai turi interesų, galinčių kelti grėsmę nacional […]
6) tiekėjas, jo subtiekėjas, ūkio subjektas, kurio pajėgumais remiamasi, vykdo veiklą Viešųjų pirkimų įstatymo 92 straipsnio 15 dalyje numatytame sąraše nurodytose valsty […]
10. Perkančioji organizacija, tikrindama paraiškos ar pasiūlymo atitiktį šio straipsnio 9 dalies 1, 2, 3 ir 6 punktuose nurodytiems reikalavimams, iš tiekėjo reikalauja p […]

### 962e0a85f24e
Tool says: the cited place of the same law has been repealed.
Details: „33 straipsnio 1, 2, 3, 4, 5 dalyse“ → Lietuvos Respublikos viešųjų pirkimų, atliekamų gynybos ir saugumo srityje, įstatymas 33 str. 5 d.
Reference: „33 straipsnio 1, 2, 3, 4, 5 dalyse“ at 19 str. 4 d. 2 p.

---

## Lietuvos Respublikos teritorijoje galiojančių įstatymų, priimtų iki 1990 m. kovo 11 d., galiojimo laikino pratęsimo įstatymas
Citing article, whole:
1 straipsnis. Įstatymų, kurių galiojimas laikinai pratęsiamas, sąrašas
¶1 Patvirtinti Lietuvos Respublikos teritorijoje galiojančių įstatymų, kurie buvo priimti iki 1990 m. kovo 11 d. ir kurių galiojimas laikinai pratęsiamas, sąrašą ir į jį įrašyti šiuos įstatymus bei pratęsti jų galiojimą:
1) Lietuvos Respublikos baudžiamąjį kodeksą, priimtą 1961 m. birželio 26 d., (Žin., 1961, Nr. 18-147) su vėlesniais pakeitimais ir papildymais – iki 2003 m. gegužės 1 d.
2) Lietuvos Respublikos baudžiamojo proceso kodeksą, priimtą 1961 m. birželio 26 d., (Žin., 1961, Nr. 18-148) su vėlesniais pakeitimais ir papildymais – iki 2003 m. gegužės 1 d.
3) Neteko galios nuo 2001-12-29
4) Neteko galios nuo 2001-07-01
5) Neteko galios nuo 2001-12-29
6) Lietuvos Respublikos pataisos darbų kodeksą, priimtą 1971 m. liepos 15 d., (Žin., 1971, Nr. 20-142) su vėlesniais pakeitimais ir papildymais – iki 2003 m. gegužės 1 d.
7) Lietuvos Respublikos darbo įstatymų kodeksą, priimtą 1972 m. birželio 1 d. (Žin., 1972, Nr. 18-137), su vėlesniais pakeitimais ir papildymais – iki 2003 m. sausio 1 d.;
8) Lietuvos Respublikos administracinių teisės pažeidimų kodeksą, priimtą 1984 m. gruodžio 13 d., (Žin., 1985, Nr. 1-1) su vėlesniais pakeitimais ir papildymais – iki bus priimtas ir įsigalios naujos redakcijos įstatymas, keičiantis visą Lietuvos Respublikos administracinių teisės pažeidimų kodeksą;
>>> 9) Lietuvos Respublikos referendumo įstatymą, priimtą 1989 m. lapkričio 3 d. (Žin., 1989, Nr. 33-445), su vėlesniais pakeitimais ir papildymais – iki 2003 m. sausio 1 d.;
10) Lietuvos Respublikos tautinių mažumų įstatymą, priimtą 1989 m. lapkričio 23 d., (Žin., 1989, Nr. 34-485; 1991, Nr. 4-117) – iki 2010 m. sausio 1 d.
¶2 Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
¶3 RESPUBLIKOS PREZIDENTAS ALGIRDAS BRAZAUSKAS
¶4 Pakeitimai:
1.
¶5 Lietuvos Respublikos Seimas, Įstatymas
¶6 Lietuvos Respublikos teritorijoje galiojančių įstatymų, priimtų iki 1990 m. kovo 11 d., galiojimo laikino pratęsimo įstatymo 1 straipsnio pakeitimo įstatymas
2.
¶7 Lietuvos Respublikos Seimas, Įstatymas
¶8 Lietuvos Respublikos aplinkos oro apsaugos įstatymas
3.
¶9 Lietuvos Respublikos Seimas, Įstatymas
¶10 Lietuvos Respublikos teritorijoje galiojančių įstatymų, priimtų iki 1990 m. kovo 11 d., galiojimo laikino pratęsimo įstatymo 1 straipsnio pakeitimo įstatymas
4.
¶11 Lietuvos Respublikos Seimas, Įstatymas
¶12 Lietuvos Respublikos teritorijoje galiojančių įstatymų, priimtų iki 1990 m. kovo 11 d., galiojimo laikino pratęsimo įstatymo 1 straipsnio pakeitimo įstatymas
5.
¶13 Lietuvos Respublikos Seimas, Įstatymas
¶14 Lietuvos Respublikos teritorijoje galiojančių įstatymų, priimtų iki 1990 m. kovo 11 d., galiojimo laikino pratęsimo įstatymo 1 straipsnio pakeitimo įstatymas
6.
¶15 Lietuvos Respublikos Seimas, Įstatymas
¶16 Lietuvos Respublikos civilinio proceso kodekso pakeitimo ir papildymo įstatymas
7.
¶17 Lietuvos Respublikos Seimas, Įstatymas
¶18 Lietuvos Respublikos teritorijoje galiojančių įstatymų, priimtų iki 1990 m. kovo 11 d., galiojimo laikino pratęsimo įstatymo 1 straipsnio pakeitimo įstatymas
8.
¶19 Lietuvos Respublikos Seimas, Įstatymas
¶20 Lietuvos Respublikos teritorijoje galiojančių įstatymų, priimtų iki 1990 m. kovo 11 d., galiojimo laikino pratęsimo įstatymo 1 straipsnio pakeitimo įstatymas
9.
¶21 Lietuvos Respublikos Seimas, Įstatymas
¶22 Lietuvos Respublikos teritorijoje galiojančių įstatymų, priimtų iki 1990 m. kovo 11 d., galiojimo laikino pratęsimo įstatymo 1 straipsnio pakeitimo įstatymas
10.
¶23 Lietuvos Respublikos Seimas, Įstatymas
¶24 Lietuvos Respublikos teritorijoje galiojančių įstatymų, priimtų iki 1990 m. kovo 11 d., galiojimo laikino pratęsimo įstatymo 1 straipsnio pakeitimo įstatymas
11.
¶25 Lietuvos Respublikos Seimas, Įstatymas
¶26 Lietuvos Respublikos teritorijoje galiojančių įstatymų, priimtų iki 1990 m. kovo 11 d., galiojimo laikino pratęsimo įstatymo 1 straipsnio pakeitimo įstatymas
12.
¶27 Lietuvos Respublikos Seimas, Įstatymas
¶28 Lietuvos Respublikos teritorijoje galiojančių įstatymų, priimtų iki 1990 m. kovo 11 d., galiojimo laikino pratęsimo įstatymo 1 straipsnio pakeitimo įstatymas
13.
¶29 Lietuvos Respublikos Seimas, Įstatymas
¶30 Lietuvos Respublikos teritorijoje galiojančių įstatymų, priimtų iki 1990 m. kovo 11 d., galiojimo laikino pratęsimo įstatymo 1 straipsnio pakeitimo įstatymas
14.
¶31 Lietuvos Respublikos Seimas, Įstatymas
¶32 Lietuvos Respublikos teritorijoje galiojančių įstatymų, priimtų iki 1990 m. kovo 11 d., galiojimo laikino pratęsimo įstatymo 1 straipsnio pakeitimo įstatymas
15.
¶33 Lietuvos Respublikos Seimas, Įstatymas
¶34 Lietuvos Respublikos teritorijoje galiojančių įstatymų, priimtų iki 1990 m. kovo 11 d., galiojimo laikino pratęsimo įstatymo 1 straipsnio pakeitimo įstatymas
16.
¶35 Lietuvos Respublikos Seimas, Įstatymas
¶36 Lietuvos Respublikos teritorijoje galiojančių įstatymų, priimtų iki 1990 m. kovo 11 d., galiojimo laikino pratęsimo įstatymo 1 straipsnio pakeitimo įstatymas
17.
¶37 Lietuvos Respublikos Seimas, Įstatymas
¶38 Lietuvos Respublikos teritorijoje galiojančių įstatymų, priimtų iki 1990 m. kovo 11 d., galiojimo laikino pratęsimo įstatymo 1 straipsnio pakeitimo įstatymas
18.
¶39 Lietuvos Respublikos Seimas, Įstatymas
¶40 Lietuvos Respublikos teritorijoje galiojančių įstatymų, priimtų iki 1990 m. kovo 11 d., galiojimo laikino pratęsimo įstatymo 1 straipsnio pakeitimo įstatymas
19.
¶41 Lietuvos Respublikos Seimas, Įstatymas
¶42 Lietuvos Respublikos teritorijoje galiojančių įstatymų, priimtų iki 1990 m. kovo 11 d., galiojimo laikino pratęsimo įstatymo 1 straipsnio pakeitimo įstatymas
20.
¶43 Lietuvos Respublikos Seimas, Įstatymas
¶44 Lietuvos Respublikos teritorijoje galiojančių įstatymų, priimtų iki 1990 m. kovo 11 d., galiojimo laikino pratęsimo įstatymo 1 straipsnio pakeitimo įstatymas
21.
¶45 Lietuvos Respublikos Seimas, Įstatymas
¶46 Lietuvos Respublikos teritorijoje galiojančių įstatymų, priimtų iki 1990 m. kovo 11 d., galiojimo laikino pratęsimo įstatymo 1 straipsnio pakeitimo įstatymas

### be071b5e039f
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2022-09-01: Lietuvos Respublikos referendumo įstatymas
Register: the cited law is not in force since 2022-09-01.

---

## Lietuvos Respublikos akcinės bendrovės "Naftos terminalas" įstatinio kapitalo mažinimo įstatymas
Citing article, whole:
3 straipsnis. Įstatinio kapitalo mažinimo tvarka
1. Akcinės bendrovės „Naftos terminalas“ visuotinis akcininkų susirinkimas ne mažiau kaip 2/3 balsų dauguma gali priimti nutarimą mažinti bendrovės įstatinį kapitalą.
2. Akcinės bendrovės „Naftos terminalas“ įstatinis kapitalas mažinamas suma, kuri yra lygi jai nuosavybės teise priklausančių akcinės bendrovės „Klaipėdos nafta“ akcijų nominalių verčių sumai.
>>> 3. Įstatinio kapitalo mažinimo metu kiekvieno bendrovės akcininko anuliuojamų akcinės bendrovės „Naftos terminalas“ akcijų skaičius yra proporcingas visuotinio akcininkų susirinkimo, kuris priims nutarimą mažinti įstatinį kapitalą, dieną jam priklausančių akcinės bendrovės „Naftos terminalas“ akcijų skaičiui. Vietoj akcinės bendrovės „Naftos terminalas“ anuliuojamos vienos 1 lito nominalios vertės paprastosios vardinės akcijos akcininkui perduodama viena 1 lito nominalios vertės akcinės bendrovės „Klaipėdos nafta“ akcija. Valstybei, po šio perdavimo įgijus daugiau kaip 40 procentų balsų akcinės bendrovės „Klaipėdos nafta“ akcininkų susirinkime, netaikomi Vertybinių popierių rinkos įstatymo [[19 straipsnio]] reikalavimai.
4. Apie akcinės bendrovės „Naftos terminalas“ įstatinio kapitalo mažinimą kiekvienam bendrovės kreditoriui pranešama registruotu laišku bei viešai skelbiama du kartus darant ne mažesnę kaip 14 dienų pertrauką. Visuotinio akcininkų susirinkimo, priėmusio nutarimą mažinti akcinės bendrovės „Naftos terminalas“ įstatinį kapitalą, protokolas turi būti perduotas Lietuvos Respublikos įmonių rejestro tvarkytojui ne vėliau kaip per 5 darbo dienas nuo šio susirinkimo dienos.
5. Mažindama įstatinį kapitalą, akcinė bendrovė „Naftos terminalas“ privalo savo prievolių įvykdymą papildomai užtikrinti kiekvienam to pareikalavusiam savo kreditoriui, išskyrus Akcinių bendrovių įstatymo 54 straipsnio 9 dalyje numatytus atvejus. Papildomai užtikrinti prievolių įvykdymą gali reikalauti kreditorius, kurio teisės atsirado iki nutarimo dėl bendrovės įstatinio kapitalo mažinimo atskleidimo dienos.
6. Dėl įstatinio kapitalo sumažinimo akcinės bendrovės „Naftos terminalas“ įstatų pakeitimai Įmonių rejestre registruojami ne anksčiau kaip po 14 dienų po to, kai antrą kartą buvo viešai paskelbta apie įstatinio kapitalo mažinimą ir buvo suteiktos papildomos garantijos jų pareikalavusiems kreditoriams.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS VALDAS ADAMKUS
______________

### cc306bd8f91a
Tool says: a law that is no longer in force is cited.
Details: „19 straipsnio“ → Lietuvos Respublikos vertybinių popierių rinkos įstatymas vertybinių popierių rinkos įstatymo
Reference: „19 straipsnio“ at 3 str. 3 d.
Register: the cited law is not in force since 2007-02-08.

---

## Lietuvos Respublikos smulkiojo ir vidutinio verslo plėtros įstatymas
Citing article, long: the part in question whole, the rest shortened:
3 straipsnis. Vidutinės, mažos ir labai mažos įmonės
1. Vidutinė įmonė – įmonė, kurioje dirba mažiau kaip 250 darbuotojų ir kurios finansiniai duomenys atitinka bent vieną iš šių sąlygų:
1) įmonės metinės pajamos neviršija 50 mln. eurų;
2) įmonės balanse nurodyto turto vertė neviršija 43 mln. eurų.
2. Maža įmonė – įmonė, kurioje dirba mažiau kaip 50 darbuotojų ir kurios finansiniai duomenys atitinka bent vieną iš šių sąlygų:
1) įmonės metinės pajamos neviršija 10 mln. eurų;
2) įmonės balanse nurodyto turto vertė neviršija 10 mln. eurų.
3. Labai maža įmonė – įmonė, kurioje dirba mažiau kaip 10 darbuotojų ir kurios finansiniai duomenys atitinka bent vieną iš šių sąlygų:
1) įmonės metinės pajamos neviršija 2 mln. eurų;
2) įmonės balanse nurodyto turto vertė neviršija 2 mln. eurų.
4. Socialinio verslo subjektas – labai maža, maža ar vidutinė įmonė, kuri vykdo ekonominę veiklą siekdama teigiamo socialinio ir (ar) aplinkosauginio poveikio ir atitinka visas šias sąlygas:
1) Vyriausybės ar jos įgaliotos institucijos nustatyta pelno dalis naudojama socialiniam ir (ar) aplinkosauginiam poveikiui kurti;
2) neatlygintinai galima susipažinti su socialinio verslo subjekto finansinės atskaitomybės dokumentais;
>>> 3) atitinka šio straipsnio [[13 dalyje]] nustatytus nepriklausomumo reikalavimus
5. Socialinio verslo statuso įgijimo ir netekimo tvarką, nepriklausomumo reikalavimus, skatinimo formas ir socialinio ir (ar) aplinkosauginio poveikio matavimo metodiką n […]
6. Įmonės gali deklaruoti esančios vidutinės, mažos ar labai mažos įmonės nuo jų įregistravimo Juridinių asmenų registro informacinėje sistemoje.
7. Įmonės darbuotojų skaičių atitinka vidutinis metinis darbuotojų skaičius. Vidutinis metinis darbuotojų skaičius nustatomas pagal paskutinių metų arba, jeigu įmonė veik […]
8. Vidutinės, mažos ar labai mažos įmonės statuso (toliau – statusas) deklaravimo dieną (toliau – deklaravimo diena) įmonės finansiniai duomenys turi patvirtinti įmonės a […]
9. Įmonės finansiniai duomenys nustatomi pagal paskutinių metų arba, jeigu įmonė veikia daugiau kaip dvejus metus, – pagal paskutinių dvejų metų patvirtintų įmonės metini […]
>>> 10. Įmonės atitiktis šio straipsnio 1, 2 ar 3 dalyse nurodytoms sąlygoms fiksuojama nuo metinių finansinių ataskaitų, metinių konsoliduotųjų finansinių ataskaitų ar kitų finansinių dokumentų patvirtinimo dienos, išskyrus atvejus, kai įmonė turi patvirtinusi trumpesnio kaip 12 mėnesių laikotarpio finansines ataskaitas ar kitus finansinius dokumentus arba kai nustatomas naujos įsteigtos įmonės, kurios metinės finansinės ataskaitos, metinės konsoliduotosios finansinės ataskaitos ar kiti finansiniai dokumentai dar nepatvirtinti, statusas. Įmonė, turinti patvirtintas trumpesnio kaip 12 mėnesių laikotarpio finansines ataskaitas ar kitus finansinius dokumentus, ir nauja įsteigta įmonė, kurios metinės finansinės ataskaitos, metinės konsoliduotosios finansinės ataskaitos ar kiti finansiniai dokumentai dar nepatvirtinti, priskiriama vidutinei, mažai ar labai mažai įmonei šio straipsnio [[9 dalyje]] nustatyta tvarka nustačius, kad ji atitinka šio straipsnio 1, 2 ir 3 dalyse nustatytas sąlygas.
11. Įmonės, turinčios patvirtintas trumpesnio kaip 12 mėnesių laikotarpio finansines ataskaitas ar kitus finansinius dokumentus, ir naujos įsteigtos įmonės, kurios metinė […]
12. Deklaruodamos savo statusą, įmonės privalo nurodyti ir šio straipsnio 1, 2 ir 3 dalyse nustatytus duomenis. Už deklaracijoje pateikiamų duomenų teisingumą ir tikrumą  […]
13. Įmonė nepriskiriama vidutinei, mažai ar labai mažai įmonei, jeigu 25 procentus ir daugiau įmonės akcijų, pajų ar kitokių dalyvavimą įmonės kapitale žyminčių kapitalo  […]
14. Savarankiškos įmonės darbuotojų skaičiumi laikomas tik šios įmonės darbuotojų skaičius, o įmonės finansiniai duomenys nustatomi vadovaujantis tik šios įmonės metinėmi […]
>>> 15. Įmonės, laikotarpiu, pagal kurį nustatomi įmonės finansiniai duomenys, kaip nurodyta šio straipsnio [[9 dalyje]], turinčios partnerinių įmonių ir (ar) susijusių įmonių, šio straipsnio 1, 2 ir 3 dalyse nurodyti duomenys (darbuotojų skaičius ir įmonės finansiniai duomenys) apskaičiuojami pagal formulę DAg = DA + ∑kn DPn + ∑DSn, čia:
1) DAg – šio straipsnio 1, 2 ir 3 dalyse nurodyti duomenys, skaičiuojami statusą deklaruojančiai įmonei;
2) DA – statusą deklaruojančios įmonės duomenys;
3) DPn – n-tosios partnerinės įmonės duomenys;
4) DSn – n-tosios susijusios įmonės duomenys (jeigu nebuvo įtraukti į statusą deklaruojančios įmonės metinę konsoliduotąją finansinę ataskaitą);
5) kn – koeficientas, parodantis, kokia dalis n-tosios partnerinės įmonės duomenų sumuojama su statusą deklaruojančios įmonės duomenimis. Jis nustatomas imant didžiausią  […]
16. Partnerinės įmonės duomenys (DPn) nustatomi pagal šioje įmonėje dirbančių darbuotojų skaičių, o finansiniai duomenys – vadovaujantis šios įmonės paskutinių finansinių […]
>>> 17. Nustatant partnerinės įmonės duomenis (DPn), šio straipsnio [[15 dalyje]] nurodytas koeficientas kn laikomas lygiu nuliui, jeigu 25 procentus ir daugiau įmonės akcijų, pajų ar kitokių dalyvavimą įmonės kapitale žyminčių kapitalo dalių arba 25 procentus ir daugiau visų įmonės dalyvių balsų tiesiogiai ar netiesiogiai (pagal balsavimo sutartį, balsavimo teisės perleidimo sutartį, įgaliojimą ir pan.) turi šie investuotojai, jeigu jie tarpusavyje nėra susiję:
1) neformalieji investuotojai, jeigu šių investuotojų bendra investicijų į tą pačią įmonę suma ne didesnė kaip 1,25 mln. eurų;
2) mokslo ir studijų institucijos, kurios gali investuoti turtą;
3) profesionalieji investuotojai;
4) savivaldybės, kurių metinis biudžetas mažesnis kaip 10 mln. eurų ir kurių teritorijoje gyvenamąją vietą yra deklaravę mažiau kaip 5 tūkstančiai gyventojų.
18. Įmonės, kurios atitinka bent vieną toliau nurodytų kriterijų, yra laikomos susijusiomis:
1) įmonės, kurias sieja kuris nors iš šių ryšių:
a) viena įmonė turi daugumą dalyvių balsų kitoje įmonėje;
b) viena įmonė turi teisę skirti ir atšaukti daugumą kitos įmonės valdymo, priežiūros ar administravimo organo narių;
c) įmonei suteikta teisė daryti lemiamą poveikį kitai įmonei dėl sutarčių, sudarytų su ta kita įmone, arba dėl šios įmonės steigimo dokumentų nuostatų;
d) įmonė, turinti dalyvių balsų kitoje įmonėje, kuri dėl su tos kitos įmonės dalyviais sudarytų sutarčių kontroliuoja daugumą šios įmonės dalyvių balsų;
2) kai dėl to paties fizinio asmens ar kartu veikiančių fizinių asmenų veiklos susiformavę bent vienas iš šios dalies 1 punkte nurodytų įmonių ryšių, jeigu šios įmonės ve […]
3) kai tarp įmonių yra susiformavę bent vienas iš šios dalies 1 punkte nurodytų įmonių ryšių per vieną ar kelias įmones arba per šio straipsnio 17 dalies 1–4 punktuose nu […]
3 straipsnio 18 dalies 3 punkto pakeitimai:
>>> 19. Susijusios įmonės duomenys (DSn) nustatomi pagal šioje įmonėje dirbančių darbuotojų skaičių, o finansiniai duomenys – vadovaujantis šios įmonės paskutinių finansinių metų patvirtintomis metinėmis finansinėmis arba konsoliduotosiomis finansinėmis ataskaitomis ar kitais finansiniais dokumentais. Prie šių duomenų pridedami susijusios įmonės visų susijusių įmonių darbuotojų skaičius ir finansiniai duomenys, jeigu jie nebuvo įtraukti į metines konsoliduotąsias finansines ataskaitas. Taip pat prie šių duomenų proporcingai pridedamas visų šios susijusios įmonės partnerinių įmonių darbuotojų skaičius ir finansiniai duomenys pagal šio straipsnio [[15 dalyje]] apibrėžiant koeficientą kn nustatytas proporcijas.
>>> 20. Jeigu įmonė ir vienas iš šio straipsnio 17 dalyje išvardytų investuotojų yra laikomi susijusiomis įmonėmis, nes vienai įmonei suteikta teisė daryti lemiamą poveikį kitai įmonei dėl sutarčių, sudarytų su šia įmone, arba dėl šios įmonės steigimo dokumentų nuostatų, tačiau šie investuotojai patys tiesiogiai ar netiesiogiai statusą deklaruojančios įmonės, į kurią investavo, valdyme nedalyvauja (nėra priežiūros, administravimo ar valdymo organo nariai arba neturi teisės rinkti ar atšaukti daugumą priežiūros, administravimo ar valdymo organo narių), nustatant susijusios įmonės duomenis (DSn), šio straipsnio [[15 dalyje]] nurodytas dydis DSn laikomas lygiu nuliui.
21. Susijusių įmonių ir partnerinių įmonių ryšiai nustatomi pagal deklaravimo dieną galiojančius įmonių tarpusavio ryšius.

Cited place: in the same article, shown above.

OLDER EDITION (2022-03-31) of the cited article:
3 straipsnis. Vidutinės, mažos ir labai mažos įmonės
1. Vidutinė įmonė – įmonė, kurioje dirba mažiau kaip 250 darbuotojų ir kurios finansiniai duomenys atitinka bent vieną iš šių sąlygų:
1) įmonės metinės pajamos neviršija 50 mln. eurų;
2) įmonės balanse nurodyto turto vertė neviršija 43 mln. eurų.
2. Maža įmonė – įmonė, kurioje dirba mažiau kaip 50 darbuotojų ir kurios finansiniai duomenys atitinka bent vieną iš šių sąlygų:
1) įmonės metinės pajamos neviršija 10 mln. eurų;
2) įmonės balanse nurodyto turto vertė neviršija 10 mln. eurų.
3. Labai maža įmonė – įmonė, kurioje dirba mažiau kaip 10 darbuotojų ir kurios finansiniai duomenys atitinka bent vieną iš šių sąlygų:
1) įmonės metinės pajamos neviršija 2 mln. eurų;
2) įmonės balanse nurodyto turto vertė neviršija 2 mln. eurų.
4. Įmonės gali deklaruoti esančios vidutinės, mažos ar labai mažos įmonės nuo jų įregistravimo Juridinių asmenų registre.
5. Įmonės darbuotojų skaičių atitinka vidutinis metinis darbuotojų skaičius. Vidutinis metinis darbuotojų skaičius nustatomas pagal paskutinių metų arba, jeigu įmonė veik […]
6. Vidutinės, mažos ar labai mažos įmonės statuso (toliau – statusas) deklaravimo dieną (toliau – deklaravimo diena) įmonės finansiniai duomenys turi patvirtinti įmonės a […]
7. Įmonės finansiniai duomenys nustatomi pagal paskutinių metų arba, jeigu įmonė veikia daugiau kaip dvejus metus, – pagal paskutinių dvejų metų patvirtintų įmonės metini […]
8. Įmonės atitiktis šio straipsnio 1, 2 ar 3 dalyse nurodytoms sąlygoms fiksuojama nuo metinių finansinių ataskaitų, metinių konsoliduotųjų finansinių ataskaitų ar kitų f […]
9. Įmonės, turinčios patvirtintas trumpesnio kaip 12 mėnesių laikotarpio finansines ataskaitas ar kitus finansinius dokumentus, ir naujos įsteigtos įmonės, kurios metinės finansinės ataskaitos, metinės konsoliduotosios finansinės ataskaitos ar kiti finansiniai dokumentai dar nėra patvirtinti, šio straipsnio 1, 2 ir 3 dalyse nustatytų sąlygų atitiktis nustatoma pagal vidutinį metinį darbuotojų skaičių, finansinius duomenis (pasirinktinai – balanse nurodyto turto vertę arba metines pajamas) nuo įmonės įregistravimo Juridinių asmenų registre ir planuojamus finansinių metų duomenis.
10. Deklaruodamos savo statusą, įmonės privalo nurodyti ir šio straipsnio 1, 2 ir 3 dalyse nustatytus duomenis. Už deklaracijoje pateikiamų duomenų teisingumą ir tikrumą  […]
11. Įmonė nepriskiriama vidutinei, mažai ar labai mažai įmonei, jeigu 25 procentus ir daugiau įmonės akcijų, pajų ar kitokių dalyvavimą įmonės kapitale žyminčių kapitalo  […]
12. Savarankiškos įmonės darbuotojų skaičiumi laikomas tik šios įmonės darbuotojų skaičius, o įmonės finansiniai duomenys nustatomi vadovaujantis tik šios įmonės metinėmi […]
13. Įmonės, laikotarpiu, pagal kurį nustatomi įmonės finansiniai duomenys, kaip nurodyta šio straipsnio 7 dalyje, turinčios partnerinių įmonių ir (ar) susijusių įmonių, š […]
1) DAg – šio straipsnio 1, 2 ir 3 dalyse nurodyti duomenys, skaičiuojami statusą deklaruojančiai įmonei;
2) DA – statusą deklaruojančios įmonės duomenys;
3) DPn – n-tosios partnerinės įmonės duomenys;
4) DSn – n-tosios susijusios įmonės duomenys (jeigu nebuvo įtraukti į statusą deklaruojančios įmonės metinę konsoliduotąją finansinę ataskaitą);
5) kn – koeficientas, parodantis, kokia dalis n-tosios partnerinės įmonės duomenų sumuojama su statusą deklaruojančios įmonės duomenimis. Jis nustatomas imant didžiausią  […]
14. Partnerinės įmonės duomenys (DPn) nustatomi pagal šioje įmonėje dirbančių darbuotojų skaičių, o finansiniai duomenys – vadovaujantis šios įmonės paskutinių finansinių […]
15. Nustatant partnerinės įmonės duomenis (DPn), šio straipsnio 13 dalyje nurodytas koeficientas kn laikomas lygiu nuliui, jeigu 25 procentus ir daugiau įmonės akcijų, pa […]
1) neformalieji investuotojai, jeigu šių investuotojų bendra investicijų į tą pačią įmonę suma ne didesnė kaip 1,25 mln. eurų;
2) mokslo ir studijų institucijos, kurios gali investuoti turtą;
3) profesionalieji investuotojai;
4) savivaldybės, kurių metinis biudžetas mažesnis kaip 10 mln. eurų ir kurių teritorijoje gyvenamąją vietą yra deklaravę mažiau kaip 5 tūkstančiai gyventojų.
16. Įmonės, kurios atitinka bent vieną toliau nurodytų kriterijų, yra laikomos susijusiomis:
1) įmonės, kurias sieja kuris nors iš šių ryšių:
a) viena įmonė turi daugumą dalyvių balsų kitoje įmonėje;
b) viena įmonė turi teisę skirti ir atšaukti daugumą kitos įmonės valdymo, priežiūros ar administravimo organo narių;
c) įmonei suteikta teisė daryti lemiamą poveikį kitai įmonei dėl sutarčių, sudarytų su ta kita įmone, arba dėl šios įmonės steigimo dokumentų nuostatų;
d) įmonė, turinti dalyvių balsų kitoje įmonėje, kuri dėl su tos kitos įmonės dalyviais sudarytų sutarčių kontroliuoja daugumą šios įmonės dalyvių balsų;
2) kai dėl to paties fizinio asmens ar kartu veikiančių fizinių asmenų veiklos susiformavę bent vienas iš šios dalies 1 punkte nurodytų įmonių ryšių, jeigu šios įmonės ve […]
3) kai tarp įmonių yra susiformavę bent vienas iš šios dalies 1 punkte nurodytų įmonių ryšių per vieną ar kelias įmones arba per šio straipsnio 15 dalies 1–4 punktuose nu […]
17. Susijusios įmonės duomenys (DSn) nustatomi pagal šioje įmonėje dirbančių darbuotojų skaičių, o finansiniai duomenys – vadovaujantis šios įmonės paskutinių finansinių  […]
18. Jeigu įmonė ir vienas iš šio straipsnio 15 dalyje išvardytų investuotojų yra laikomi susijusiomis įmonėmis, nes vienai įmonei suteikta teisė daryti lemiamą poveikį ki […]
19. Susijusių įmonių ir partnerinių įmonių ryšiai nustatomi pagal deklaravimo dieną galiojančius įmonių tarpusavio ryšius.

OLDER EDITION (2022-03-31) of the citing provision (3 str. 10 d.):
8. Įmonės atitiktis šio straipsnio 1, 2 ar 3 dalyse nurodytoms sąlygoms fiksuojama nuo metinių finansinių ataskaitų, metinių konsoliduotųjų finansinių ataskaitų ar kitų finansinių dokumentų patvirtinimo dienos, išskyrus atvejus, kai įmonė turi patvirtinusi trumpesnio kaip 12 mėnesių laikotarpio finansines ataskaitas ar kitus finansinius dokumentus arba kai nustatomas naujos įsteigtos įmonės, kurios metinės finansinės ataskaitos, metinės konsoliduotosios finansinės ataskaitos ar kiti finansiniai dokumentai dar nepatvirtinti, statusas. Įmonė, turinti patvirtintas trumpesnio kaip 12 mėnesių laikotarpio finansines ataskaitas ar kitus finansinius dokumentus, ir nauja įsteigta įmonė, kurios metinės finansinės ataskaitos, metinės konsoliduotosios finansinės ataskaitos ar kiti finansiniai dokumentai dar nepatvirtinti, priskiriama vidutinei, mažai ar labai mažai įmonei šio straipsnio 9 dalyje nustatyta tvarka nustačius, kad ji atitinka šio straipsnio 1, 2 ir 3 dalyse nustatytas sąlygas.

OLDER EDITION (2022-03-31) of the citing provision (3 str. 15 d.):
13. Įmonės, laikotarpiu, pagal kurį nustatomi įmonės finansiniai duomenys, kaip nurodyta šio straipsnio 7 dalyje, turinčios partnerinių įmonių ir (ar) susijusių įmonių, šio straipsnio 1, 2 ir 3 dalyse nurodyti duomenys (darbuotojų skaičius ir įmonės finansiniai duomenys) apskaičiuojami pagal formulę DAg = DA + ∑kn DPn + ∑DSn, čia:
1) DAg – šio straipsnio 1, 2 ir 3 dalyse nurodyti duomenys, skaičiuojami statusą deklaruojančiai įmonei;
2) DA – statusą deklaruojančios įmonės duomenys;
3) DPn – n-tosios partnerinės įmonės duomenys;
4) DSn – n-tosios susijusios įmonės duomenys (jeigu nebuvo įtraukti į statusą deklaruojančios įmonės metinę konsoliduotąją finansinę ataskaitą);
5) kn – koeficientas, parodantis, kokia dalis n-tosios partnerinės įmonės duomenų sumuojama su statusą deklaruojančios įmonės duomenimis. Jis nustatomas imant didžiausią iš šių koeficientų, parodančių, kokią dalį statusą deklaruojančios įmonės akcijų, pajų ar kitokių dalyvavimą įmonės kapitale žyminčių kapitalo dalių turi partnerinė įmonė arba kokią dalį partnerinės įmonės akcijų, pajų ar kitokių dalyvavimą įmonės kapitale žyminčių kapitalo dalių turi statusą deklaruojanti įmonė, arba kokią dalį statusą deklaruojančios įmonės dalyvių balsų turi partnerinė įmonė, arba kokią dalį partnerinės įmonės dalyvių balsų turi statusą deklaruojanti įmonė.

OLDER EDITION (2022-03-31) of the cited article:
3 straipsnis. Vidutinės, mažos ir labai mažos įmonės
1. Vidutinė įmonė – įmonė, kurioje dirba mažiau kaip 250 darbuotojų ir kurios finansiniai duomenys atitinka bent vieną iš šių sąlygų:
1) įmonės metinės pajamos neviršija 50 mln. eurų;
2) įmonės balanse nurodyto turto vertė neviršija 43 mln. eurų.
2. Maža įmonė – įmonė, kurioje dirba mažiau kaip 50 darbuotojų ir kurios finansiniai duomenys atitinka bent vieną iš šių sąlygų:
1) įmonės metinės pajamos neviršija 10 mln. eurų;
2) įmonės balanse nurodyto turto vertė neviršija 10 mln. eurų.
3. Labai maža įmonė – įmonė, kurioje dirba mažiau kaip 10 darbuotojų ir kurios finansiniai duomenys atitinka bent vieną iš šių sąlygų:
1) įmonės metinės pajamos neviršija 2 mln. eurų;
2) įmonės balanse nurodyto turto vertė neviršija 2 mln. eurų.
4. Įmonės gali deklaruoti esančios vidutinės, mažos ar labai mažos įmonės nuo jų įregistravimo Juridinių asmenų registre.
5. Įmonės darbuotojų skaičių atitinka vidutinis metinis darbuotojų skaičius. Vidutinis metinis darbuotojų skaičius nustatomas pagal paskutinių metų arba, jeigu įmonė veik […]
6. Vidutinės, mažos ar labai mažos įmonės statuso (toliau – statusas) deklaravimo dieną (toliau – deklaravimo diena) įmonės finansiniai duomenys turi patvirtinti įmonės a […]
7. Įmonės finansiniai duomenys nustatomi pagal paskutinių metų arba, jeigu įmonė veikia daugiau kaip dvejus metus, – pagal paskutinių dvejų metų patvirtintų įmonės metini […]
8. Įmonės atitiktis šio straipsnio 1, 2 ar 3 dalyse nurodytoms sąlygoms fiksuojama nuo metinių finansinių ataskaitų, metinių konsoliduotųjų finansinių ataskaitų ar kitų f […]
9. Įmonės, turinčios patvirtintas trumpesnio kaip 12 mėnesių laikotarpio finansines ataskaitas ar kitus finansinius dokumentus, ir naujos įsteigtos įmonės, kurios metinės […]
10. Deklaruodamos savo statusą, įmonės privalo nurodyti ir šio straipsnio 1, 2 ir 3 dalyse nustatytus duomenis. Už deklaracijoje pateikiamų duomenų teisingumą ir tikrumą  […]
11. Įmonė nepriskiriama vidutinei, mažai ar labai mažai įmonei, jeigu 25 procentus ir daugiau įmonės akcijų, pajų ar kitokių dalyvavimą įmonės kapitale žyminčių kapitalo  […]
12. Savarankiškos įmonės darbuotojų skaičiumi laikomas tik šios įmonės darbuotojų skaičius, o įmonės finansiniai duomenys nustatomi vadovaujantis tik šios įmonės metinėmi […]
13. Įmonės, laikotarpiu, pagal kurį nustatomi įmonės finansiniai duomenys, kaip nurodyta šio straipsnio 7 dalyje, turinčios partnerinių įmonių ir (ar) susijusių įmonių, š […]
1) DAg – šio straipsnio 1, 2 ir 3 dalyse nurodyti duomenys, skaičiuojami statusą deklaruojančiai įmonei;
2) DA – statusą deklaruojančios įmonės duomenys;
3) DPn – n-tosios partnerinės įmonės duomenys;
4) DSn – n-tosios susijusios įmonės duomenys (jeigu nebuvo įtraukti į statusą deklaruojančios įmonės metinę konsoliduotąją finansinę ataskaitą);
5) kn – koeficientas, parodantis, kokia dalis n-tosios partnerinės įmonės duomenų sumuojama su statusą deklaruojančios įmonės duomenimis. Jis nustatomas imant didžiausią  […]
14. Partnerinės įmonės duomenys (DPn) nustatomi pagal šioje įmonėje dirbančių darbuotojų skaičių, o finansiniai duomenys – vadovaujantis šios įmonės paskutinių finansinių […]
15. Nustatant partnerinės įmonės duomenis (DPn), šio straipsnio 13 dalyje nurodytas koeficientas kn laikomas lygiu nuliui, jeigu 25 procentus ir daugiau įmonės akcijų, pajų ar kitokių dalyvavimą įmonės kapitale žyminčių kapitalo dalių arba 25 procentus ir daugiau visų įmonės dalyvių balsų tiesiogiai ar netiesiogiai (pagal balsavimo sutartį, balsavimo teisės perleidimo sutartį, įgaliojimą ir pan.) turi šie investuotojai, jeigu jie tarpusavyje nėra susiję:
1) neformalieji investuotojai, jeigu šių investuotojų bendra investicijų į tą pačią įmonę suma ne didesnė kaip 1,25 mln. eurų;
2) mokslo ir studijų institucijos, kurios gali investuoti turtą;
3) profesionalieji investuotojai;
4) savivaldybės, kurių metinis biudžetas mažesnis kaip 10 mln. eurų ir kurių teritorijoje gyvenamąją vietą yra deklaravę mažiau kaip 5 tūkstančiai gyventojų.
16. Įmonės, kurios atitinka bent vieną toliau nurodytų kriterijų, yra laikomos susijusiomis:
1) įmonės, kurias sieja kuris nors iš šių ryšių:
a) viena įmonė turi daugumą dalyvių balsų kitoje įmonėje;
b) viena įmonė turi teisę skirti ir atšaukti daugumą kitos įmonės valdymo, priežiūros ar administravimo organo narių;
c) įmonei suteikta teisė daryti lemiamą poveikį kitai įmonei dėl sutarčių, sudarytų su ta kita įmone, arba dėl šios įmonės steigimo dokumentų nuostatų;
d) įmonė, turinti dalyvių balsų kitoje įmonėje, kuri dėl su tos kitos įmonės dalyviais sudarytų sutarčių kontroliuoja daugumą šios įmonės dalyvių balsų;
2) kai dėl to paties fizinio asmens ar kartu veikiančių fizinių asmenų veiklos susiformavę bent vienas iš šios dalies 1 punkte nurodytų įmonių ryšių, jeigu šios įmonės ve […]
3) kai tarp įmonių yra susiformavę bent vienas iš šios dalies 1 punkte nurodytų įmonių ryšių per vieną ar kelias įmones arba per šio straipsnio 15 dalies 1–4 punktuose nu […]
17. Susijusios įmonės duomenys (DSn) nustatomi pagal šioje įmonėje dirbančių darbuotojų skaičių, o finansiniai duomenys – vadovaujantis šios įmonės paskutinių finansinių  […]
18. Jeigu įmonė ir vienas iš šio straipsnio 15 dalyje išvardytų investuotojų yra laikomi susijusiomis įmonėmis, nes vienai įmonei suteikta teisė daryti lemiamą poveikį ki […]
19. Susijusių įmonių ir partnerinių įmonių ryšiai nustatomi pagal deklaravimo dieną galiojančius įmonių tarpusavio ryšius.

OLDER EDITION (2022-03-31) of the citing provision (3 str. 17 d.):
15. Nustatant partnerinės įmonės duomenis (DPn), šio straipsnio 13 dalyje nurodytas koeficientas kn laikomas lygiu nuliui, jeigu 25 procentus ir daugiau įmonės akcijų, pajų ar kitokių dalyvavimą įmonės kapitale žyminčių kapitalo dalių arba 25 procentus ir daugiau visų įmonės dalyvių balsų tiesiogiai ar netiesiogiai (pagal balsavimo sutartį, balsavimo teisės perleidimo sutartį, įgaliojimą ir pan.) turi šie investuotojai, jeigu jie tarpusavyje nėra susiję:
1) neformalieji investuotojai, jeigu šių investuotojų bendra investicijų į tą pačią įmonę suma ne didesnė kaip 1,25 mln. eurų;
2) mokslo ir studijų institucijos, kurios gali investuoti turtą;
3) profesionalieji investuotojai;
4) savivaldybės, kurių metinis biudžetas mažesnis kaip 10 mln. eurų ir kurių teritorijoje gyvenamąją vietą yra deklaravę mažiau kaip 5 tūkstančiai gyventojų.

OLDER EDITION (2022-03-31) of the citing provision (3 str. 19 d.):
17. Susijusios įmonės duomenys (DSn) nustatomi pagal šioje įmonėje dirbančių darbuotojų skaičių, o finansiniai duomenys – vadovaujantis šios įmonės paskutinių finansinių metų patvirtintomis metinėmis finansinėmis arba konsoliduotosiomis finansinėmis ataskaitomis ar kitais finansiniais dokumentais. Prie šių duomenų pridedami susijusios įmonės visų susijusių įmonių darbuotojų skaičius ir finansiniai duomenys, jeigu jie nebuvo įtraukti į metines konsoliduotąsias finansines ataskaitas. Taip pat prie šių duomenų proporcingai pridedamas visų šios susijusios įmonės partnerinių įmonių darbuotojų skaičius ir finansiniai duomenys pagal šio straipsnio 13 dalyje apibrėžiant koeficientą kn nustatytas proporcijas.

OLDER EDITION (2022-03-31) of the citing provision (3 str. 20 d.):
18. Jeigu įmonė ir vienas iš šio straipsnio 15 dalyje išvardytų investuotojų yra laikomi susijusiomis įmonėmis, nes vienai įmonei suteikta teisė daryti lemiamą poveikį kitai įmonei dėl sutarčių, sudarytų su šia įmone, arba dėl šios įmonės steigimo dokumentų nuostatų, tačiau šie investuotojai patys tiesiogiai ar netiesiogiai statusą deklaruojančios įmonės, į kurią investavo, valdyme nedalyvauja (nėra priežiūros, administravimo ar valdymo organo nariai arba neturi teisės rinkti ar atšaukti daugumą priežiūros, administravimo ar valdymo organo narių), nustatant susijusios įmonės duomenis (DSn), šio straipsnio 13 dalyje nurodytas dydis DSn laikomas lygiu nuliui.

OLDER EDITION (2022-03-31) of the cited article:
3 straipsnis. Vidutinės, mažos ir labai mažos įmonės
1. Vidutinė įmonė – įmonė, kurioje dirba mažiau kaip 250 darbuotojų ir kurios finansiniai duomenys atitinka bent vieną iš šių sąlygų:
1) įmonės metinės pajamos neviršija 50 mln. eurų;
2) įmonės balanse nurodyto turto vertė neviršija 43 mln. eurų.
2. Maža įmonė – įmonė, kurioje dirba mažiau kaip 50 darbuotojų ir kurios finansiniai duomenys atitinka bent vieną iš šių sąlygų:
1) įmonės metinės pajamos neviršija 10 mln. eurų;
2) įmonės balanse nurodyto turto vertė neviršija 10 mln. eurų.
3. Labai maža įmonė – įmonė, kurioje dirba mažiau kaip 10 darbuotojų ir kurios finansiniai duomenys atitinka bent vieną iš šių sąlygų:
1) įmonės metinės pajamos neviršija 2 mln. eurų;
2) įmonės balanse nurodyto turto vertė neviršija 2 mln. eurų.
4. Įmonės gali deklaruoti esančios vidutinės, mažos ar labai mažos įmonės nuo jų įregistravimo Juridinių asmenų registre.
5. Įmonės darbuotojų skaičių atitinka vidutinis metinis darbuotojų skaičius. Vidutinis metinis darbuotojų skaičius nustatomas pagal paskutinių metų arba, jeigu įmonė veik […]
6. Vidutinės, mažos ar labai mažos įmonės statuso (toliau – statusas) deklaravimo dieną (toliau – deklaravimo diena) įmonės finansiniai duomenys turi patvirtinti įmonės a […]
7. Įmonės finansiniai duomenys nustatomi pagal paskutinių metų arba, jeigu įmonė veikia daugiau kaip dvejus metus, – pagal paskutinių dvejų metų patvirtintų įmonės metini […]
8. Įmonės atitiktis šio straipsnio 1, 2 ar 3 dalyse nurodytoms sąlygoms fiksuojama nuo metinių finansinių ataskaitų, metinių konsoliduotųjų finansinių ataskaitų ar kitų f […]
9. Įmonės, turinčios patvirtintas trumpesnio kaip 12 mėnesių laikotarpio finansines ataskaitas ar kitus finansinius dokumentus, ir naujos įsteigtos įmonės, kurios metinės […]
10. Deklaruodamos savo statusą, įmonės privalo nurodyti ir šio straipsnio 1, 2 ir 3 dalyse nustatytus duomenis. Už deklaracijoje pateikiamų duomenų teisingumą ir tikrumą  […]
11. Įmonė nepriskiriama vidutinei, mažai ar labai mažai įmonei, jeigu 25 procentus ir daugiau įmonės akcijų, pajų ar kitokių dalyvavimą įmonės kapitale žyminčių kapitalo  […]
12. Savarankiškos įmonės darbuotojų skaičiumi laikomas tik šios įmonės darbuotojų skaičius, o įmonės finansiniai duomenys nustatomi vadovaujantis tik šios įmonės metinėmi […]
13. Įmonės, laikotarpiu, pagal kurį nustatomi įmonės finansiniai duomenys, kaip nurodyta šio straipsnio 7 dalyje, turinčios partnerinių įmonių ir (ar) susijusių įmonių, šio straipsnio 1, 2 ir 3 dalyse nurodyti duomenys (darbuotojų skaičius ir įmonės finansiniai duomenys) apskaičiuojami pagal formulę DAg = DA + ∑kn DPn + ∑DSn, čia:
1) DAg – šio straipsnio 1, 2 ir 3 dalyse nurodyti duomenys, skaičiuojami statusą deklaruojančiai įmonei;
2) DA – statusą deklaruojančios įmonės duomenys;
3) DPn – n-tosios partnerinės įmonės duomenys;
4) DSn – n-tosios susijusios įmonės duomenys (jeigu nebuvo įtraukti į statusą deklaruojančios įmonės metinę konsoliduotąją finansinę ataskaitą);
5) kn – koeficientas, parodantis, kokia dalis n-tosios partnerinės įmonės duomenų sumuojama su statusą deklaruojančios įmonės duomenimis. Jis nustatomas imant didžiausią iš šių koeficientų, parodančių, kokią dalį statusą deklaruojančios įmonės akcijų, pajų ar kitokių dalyvavimą įmonės kapitale žyminčių kapitalo dalių turi partnerinė įmonė arba kokią dalį partnerinės įmonės akcijų, pajų ar kitokių dalyvavimą įmonės kapitale žyminčių kapitalo dalių turi statusą deklaruojanti įmonė, arba kokią dalį statusą deklaruojančios įmonės dalyvių balsų turi partnerinė įmonė, arba kokią dalį partnerinės įmonės dalyvių balsų turi statusą deklaruojanti įmonė.
14. Partnerinės įmonės duomenys (DPn) nustatomi pagal šioje įmonėje dirbančių darbuotojų skaičių, o finansiniai duomenys – vadovaujantis šios įmonės paskutinių finansinių […]
15. Nustatant partnerinės įmonės duomenis (DPn), šio straipsnio 13 dalyje nurodytas koeficientas kn laikomas lygiu nuliui, jeigu 25 procentus ir daugiau įmonės akcijų, pa […]
1) neformalieji investuotojai, jeigu šių investuotojų bendra investicijų į tą pačią įmonę suma ne didesnė kaip 1,25 mln. eurų;
2) mokslo ir studijų institucijos, kurios gali investuoti turtą;
3) profesionalieji investuotojai;
4) savivaldybės, kurių metinis biudžetas mažesnis kaip 10 mln. eurų ir kurių teritorijoje gyvenamąją vietą yra deklaravę mažiau kaip 5 tūkstančiai gyventojų.
16. Įmonės, kurios atitinka bent vieną toliau nurodytų kriterijų, yra laikomos susijusiomis:
1) įmonės, kurias sieja kuris nors iš šių ryšių:
a) viena įmonė turi daugumą dalyvių balsų kitoje įmonėje;
b) viena įmonė turi teisę skirti ir atšaukti daugumą kitos įmonės valdymo, priežiūros ar administravimo organo narių;
c) įmonei suteikta teisė daryti lemiamą poveikį kitai įmonei dėl sutarčių, sudarytų su ta kita įmone, arba dėl šios įmonės steigimo dokumentų nuostatų;
d) įmonė, turinti dalyvių balsų kitoje įmonėje, kuri dėl su tos kitos įmonės dalyviais sudarytų sutarčių kontroliuoja daugumą šios įmonės dalyvių balsų;
2) kai dėl to paties fizinio asmens ar kartu veikiančių fizinių asmenų veiklos susiformavę bent vienas iš šios dalies 1 punkte nurodytų įmonių ryšių, jeigu šios įmonės ve […]
3) kai tarp įmonių yra susiformavę bent vienas iš šios dalies 1 punkte nurodytų įmonių ryšių per vieną ar kelias įmones arba per šio straipsnio 15 dalies 1–4 punktuose nu […]
17. Susijusios įmonės duomenys (DSn) nustatomi pagal šioje įmonėje dirbančių darbuotojų skaičių, o finansiniai duomenys – vadovaujantis šios įmonės paskutinių finansinių  […]
18. Jeigu įmonė ir vienas iš šio straipsnio 15 dalyje išvardytų investuotojų yra laikomi susijusiomis įmonėmis, nes vienai įmonei suteikta teisė daryti lemiamą poveikį ki […]
19. Susijusių įmonių ir partnerinių įmonių ryšiai nustatomi pagal deklaravimo dieną galiojančius įmonių tarpusavio ryšius.

### b9aafeb1ee14
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „9 dalyje“ veda į  smulkiojo ir vidutinio verslo plėtros įstatymas 3 str. 9 d., bet tekstas, kuris ten buvo 2022-03-31 redakcijoje, dabar yra 3 str. 11 d.
Reference: „9 dalyje“ at 3 str. 10 d.

### dc1d3014ad5b
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „9 dalyje“ veda į  smulkiojo ir vidutinio verslo plėtros įstatymas 3 str. 9 d., bet tekstas, kuris ten buvo 2022-03-31 redakcijoje, dabar yra 3 str. 11 d.
Reference: „9 dalyje“ at 3 str. 15 d.

### f68fb5275a36
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „15 dalyje“ veda į  smulkiojo ir vidutinio verslo plėtros įstatymas 3 str. 15 d., bet tekstas, kuris ten buvo 2022-03-31 redakcijoje, dabar yra 3 str. 17 d.
Reference: „15 dalyje“ at 3 str. 17 d.

### 46581880cd88
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „15 dalyje“ veda į  smulkiojo ir vidutinio verslo plėtros įstatymas 3 str. 15 d., bet tekstas, kuris ten buvo 2022-03-31 redakcijoje, dabar yra 3 str. 17 d.
Reference: „15 dalyje“ at 3 str. 19 d.

### bfbe5df18829
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „15 dalyje“ veda į  smulkiojo ir vidutinio verslo plėtros įstatymas 3 str. 15 d., bet tekstas, kuris ten buvo 2022-03-31 redakcijoje, dabar yra 3 str. 17 d.
Reference: „15 dalyje“ at 3 str. 20 d.

### 1381225af476
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „13 dalyje“ veda į  smulkiojo ir vidutinio verslo plėtros įstatymas 3 str. 13 d., bet tekstas, kuris ten buvo 2022-03-31 redakcijoje, dabar yra 3 str. 15 d.
Reference: „13 dalyje“ at 3 str. 4 d. 3 p.

---

## Lietuvos Respublikos biudžeto sandaros įstatymas
Citing article, whole:
27 straipsnis. Asignavimų naudojimas ir grąžinimas
1. Europos Sąjungos ir kitos tarptautinės finansinės paramos ir bendrojo finansavimo lėšos gali būti panaudotos tik Europos Sąjungos ir kitos tarptautinės finansinės paramos programoms ir projektams bei Europos Sąjungos tiesioginėms išmokoms ir Europos Sąjungos teisės aktais numatytai ir (ar) su Europos Komisija suderintai paramai žemės ūkio subjektams teikti.
2. Pažangos lėšos gali būti naudojamos tik pažangos priemonėms finansuoti, išskyrus Europos Sąjungos ir kitos tarptautinės finansinės paramos ir bendrojo finansavimo lėšas.
3. Ministerijoms, išskyrus Lietuvos Respublikos užsienio reikalų ministeriją ir Lietuvos Respublikos krašto apsaugos ministeriją, ir kitoms valstybės institucijoms ar įstaigoms paliekami mėnesio išlaidų dydžio, o Užsienio reikalų ministerijai ir Krašto apsaugos ministerijai – 3 mėnesių išlaidų dydžio pereinamieji lėšų likučiai, esantys Lietuvos Respublikos diplomatinių ir kitų atstovybių, konsulinių įstaigų, specialiųjų bei gynybos atašė ir Lietuvos atstovų, perkeltų į tarptautines ir užsienio institucijas, tarptautinių operacijų karinio vieneto, dislokuoto užsienio valstybėje, sąskaitose užsienio kredito įstaigose ar pas Krašto apsaugos ministerijai ir Užsienio reikalų ministerijai atskaitingus asmenis.
4. Metams pasibaigus, asignavimų valdytojai, biudžetinės įstaigos, kurių savininko teises ir pareigas įgyvendina valstybės biudžeto asignavimų valdytojai arba savivaldybių merai, išskyrus tas biudžetinės įstaigos savininko teises ir pareigas, kurios yra priskirtos savivaldybės tarybos išimtinei ir paprastajai kompetencijai (jeigu savivaldybės tarybos paprastosios kompetencijos įgyvendinimo savivaldybės taryba nėra perdavusi savivaldybės merui), ir (arba) kurios yra atskaitingos valstybės biudžeto asignavimų valdytojams, ir (arba) ministrų valdymo sričių įstaigos, vykdančios atitinkamo asignavimų valdytojo programas, biudžetinės įstaigos, kurių savininko teises ir pareigas įgyvendina ministrų valdymo sričių įstaigos, ir kiti subjektai disponuojamose sąskaitose esančias biudžeto lėšas, skirtas programoms finansuoti, grąžina ne vėliau kaip iki sausio 10 dienos:
1) valstybės biudžeto lėšas pervesdami į valstybės iždo pagrindinę sąskaitą;
2) savivaldybės biudžeto lėšas pervesdami į savivaldybės iždo sąskaitą.
>>> 5. Šio straipsnio 4 dalis netaikoma šio įstatymo 28 straipsnio 1 dalyje nurodytiems nepanaudotiems valstybės biudžeto asignavimams, skirtiems programoms finansuoti, politinėms partijoms paskirstytiems valstybės biudžeto asignavimams, Lietuvos Respublikos nacionalinio plėtros banko įstatyme apibrėžtoms skatinamosioms finansinėms priemonėms, kai fondų fondas nesteigiamas, įgyvendinti ir (arba) fondų fondams valdyti pagal finansavimo sutartis, kurių šalys yra asignavimų valdytojai, skatinamųjų finansinių priemonių ir (arba) fondų fondų valdytojai ir (arba) Finansų ministerija. Lėšos, grąžintos iš investicijų įgyvendinant skatinamąsias finansines priemones, įskaitant nepanaudotas garantijoms skirtas lėšas, pelną ir kitas pajamas iš šių investicijų, Vyriausybės sprendimu Vyriausybės nustatyta tvarka gali būti panaudotos nacionalinio plėtros banko įstatiniam kapitalui didinti.
6. Metų pabaigoje likusios nepanaudotos valstybės biudžeto dotacijos, nustatytos savivaldybių biudžetams tam tikrų metų biudžeto patvirtinimo įstatyme, išskyrus nepanaudotą Europos Sąjungos ir kitos tarptautinės finansinės paramos ir bendrojo finansavimo lėšų dalį, lėšos, kurios per metus buvo paskirtos savivaldybių biudžetams pagal atskirus įstatymus ar Vyriausybės nutarimus arba panaudotos ne pagal savo paskirtį, iki sausio 10 dienos grąžinamos į valstybės biudžetą – pervedamos iš savivaldybių biudžetų sąskaitų į valstybės iždo pagrindinę sąskaitą, jeigu tam tikrų metų biudžeto patvirtinimo įstatyme nenustatyta kitaip.
7. Asignavimų valdytojai ir biudžetinės įstaigos, kurių savininko teises ir pareigas įgyvendina valstybės biudžeto asignavimų valdytojai arba savivaldybių merai, išskyrus tas biudžetinės įstaigos savininko teises ir pareigas, kurios yra priskirtos savivaldybės tarybos išimtinei ir paprastajai kompetencijai (jeigu savivaldybės tarybos paprastosios kompetencijos įgyvendinimo savivaldybės taryba nėra perdavusi savivaldybės merui), ir (arba) kurios yra atskaitingos valstybės biudžeto asignavimų valdytojams, ir (arba) ministrų valdymo sričių įstaigos, vykdančios atitinkamo asignavimų valdytojo programas, biudžetinės įstaigos, kurių savininko teises ir pareigas įgyvendina ministrų valdymo sričių įstaigos, ir kiti subjektai į pridėtinės vertės mokesčio (toliau – PVM) atskaitą įtrauktas iš valstybės biudžeto ir (arba) savivaldybių biudžetų apmokėtas pirkimo (importo) PVM sumas privalo grąžinti:
1) valstybės biudžeto lėšas pervesdami į valstybės iždo pagrindinę sąskaitą;
2) savivaldybės biudžeto lėšas pervesdami į savivaldybės iždo sąskaitą.

### x707f808e67c
Tool says: the same word twice.
Details: pasikartojantis žodis ar neįmanoma data | word: fondų

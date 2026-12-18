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

## Lietuvos Respublikos finansų įstaigų įstatymas
Citing article, whole:
31 straipsnis. Verslo rizikos prisiėmimas
1. Finansų įstaiga privalo turėti rašytines vidaus taisykles, kurios užtikrintų, kad:
1) finansų įstaiga, sudarydama sandorius dėl finansinių paslaugų teikimo ir investuodama lėšas, veiktų saugiai bei patikimai;
2) finansų įstaiga galėtų laiku pastebėti iš sudaromų sandorių kylančią galimą riziką, tinkamai ją įvertinti bei sumažinti, nuolat ją stebėti bei valdyti.
2. Finansų įstaigos sandoriai, turintys galimos rizikos požymių, turi būti sudaryti raštiškai. Finansų įstaiga, veikdama kapitalo ir pinigų rinkose, gali sudaryti sandorius ir žodžiu, tačiau informacija apie tokių sandorių sudarymą vėliau turi būti išdėstyta raštiškai arba kita leidžiančia atskleisti sandorius forma.
3. Finansų įstaiga, prieš priimdama sprendimą įsigyti kapitalo arba pinigų rinkos priemonių, skolinti, prisiimti įsipareigojimus už savo klientą, privalo įsitikinti, kad:
1) įsigyjamas finansinis turtas, įkeičiamas arba kitas turtas, iš kurio ateityje gali būti tenkinamas finansų įstaigos reikalavimas, tikrai yra ir iš jo gali būti tenkinamas įgytas finansų įstaigos reikalavimas;
2) kliento finansinė bei ekonominė būklė ir jos prognozės leidžia tikėtis, kad klientas sugebės įvykdyti įsipareigojimus;
3) klientas vykdė ir vykdo savo finansinius įsipareigojimus finansų įstaigoms.
>>> 4. Finansų įstaiga privalo Lietuvos Respublikos archyvų įstatymo nustatyta tvarka, be kitų teisės aktuose nustatytų dokumentų, saugoti visus dokumentus, kurių pagrindu buvo priimtas sprendimas sudaryti sandorį.
5. Finansų įstaiga kliento įsipareigojimų įvykdymui užtikrinti negali priimti:
1) kliento arba trečiojo asmens turto, kuris jau įkeistas pagal kitą sandorį, įkeitimo, išskyrus atvejį, kai šio turto įkeitimas yra įregistruotas priklausomai nuo įkeisto turto – Nekilnojamojo turto registre arba Sutarčių ir teisių suvaržymų registre;
2) kliento arba trečiojo asmens turto, kurio įkeitimas yra įregistruotas priklausomai nuo įkeisto turto – Nekilnojamojo turto registre arba Sutarčių ir teisių suvaržymų registre, įkeitimo, kai šiuo įkeitimu užtikrinta kliento prievolė kitiems kreditoriams (kreditoriaus reikalavimas) yra didesnė kaip 70 procentų įkeisto turto vertės;
3) pačios finansų įstaigos įstatinio kapitalo ir (arba) balsavimo teisių dalies įkeitimo;
4) pačios finansų įstaigos kontroliuojamos arba ją globojančios (patronuojančios) finansų įstaigos įstatinio kapitalo ir (arba) balsavimo teisių dalies įkeitimo.
5) Neteko galios nuo 2003-09-26
6. Finansų įstaiga, sudariusi sandorį, privalo nuolat stebėti ir dokumentuose fiksuoti, ar klientas vykdo sutartinius įsipareigojimus, ar jo finansinė ir ekonominė būklė nekelia grėsmės tinkamam sutartinių įsipareigojimų finansų įstaigai vykdymui.
7. Finansų įstaiga, sudarydama su klientu sandorį, turintį galimos rizikos požymių, turi reikalauti, kad sutartyje būtų aiškiai nurodyta:
1) sutarties dėl finansinių paslaugų teikimo objektas, finansinės paslaugos teikimo paskirtis (jei ji yra);
2) duomenys apie klientą;
3) sutartį sudarančių šalių teisės, įsipareigojimai, įsipareigojimų įvykdymo užtikrinimo priemonės, jeigu jos yra;
4) finansų įstaigos teisė, jeigu klientas nevykdo sutartinių įsipareigojimų arba netinkamai juos vykdo, prieš terminą nutraukti sutartį arba pareikalauti iš kliento arba trečiojo asmens, prisiimančio įsipareigojimus už klientą, įvykdyti įsipareigojimus prieš terminą, arba pareikalauti suteikti papildomas prievolių įvykdymo užtikrinimo priemones;
5) kitos įstatymų nedraudžiamos priemonės, kurios leistų finansų įstaigai sumažinti prisiimamą riziką.

### 2becbe05aec3
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 1995-12-30: Lietuvos Respublikos archyvų įstatymas
Register: the cited law is not in force since 1995-12-30.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos archyvų įstatymas; būsena – negalioja; priimtas 1990-02-13; įsigaliojo 1990-09-01; nebegalioja nuo 1995-12-30 (https://e-tar.lt/portal/lt/legalAct/TAR.F079527298F9). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos finansų įstaigų įstatymas

---

## Lietuvos Respublikos nekilnojamojo turto kadastro įstatymas
Citing article, whole:
22 straipsnis. Nekilnojamojo turto kadastro reorganizavimas ir likvidavimas
>>> ¶1 Nekilnojamojo turto kadastras reorganizuojamas ir likviduojamas įstatymu. Likvidavus nekilnojamojo turto kadastrą, dokumentai, pagal kuriuos buvo įrašyti ar pakeisti nekilnojamųjų daiktų kadastro duomenys, Archyvų įstatymo nustatyta tvarka perduodami Valstybės archyvui, o reorganizavus nekilnojamojo turto kadastrą – naujajam kadastrui.
¶2 Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
¶3 RESPUBLIKOS PREZIDENTAS VALDAS ADAMKUS
¶4 Pakeitimai:
1.
¶5 Lietuvos Respublikos Seimas, Įstatymas
¶6 NEKILNOJAMOJO TURTO KADASTRO ĮSTATYMO 3, 13, 14, 15, 20, 27, 41 STRAIPSNIŲ PAKEITIMO IR 17 STRAIPSNIO BEI VIII SKYRIAUS PRIPAŽINIMO NETEKUSIAIS GALIOS ĮSTATYMAS
2.
¶7 Lietuvos Respublikos Seimas, Įstatymas
¶8 NEKILNOJAMOJO TURTO KADASTRO ĮSTATYMO PAKEITIMO ĮSTATYMAS
¶9 Nauja įstatymo redakcija
¶10 Šis Įstatymas įsigalioja nuo 2004 m. sausio 1 d.
3.
¶11 Lietuvos Respublikos Seimas, Įstatymas
¶12 NEKILNOJAMOJO TURTO KADASTRO ĮSTATYMO 1, 2, 8, 11 IR 17 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
¶13 Šio įstatymo 2 ir 4 straipsniai įsigalioja po 9 mėnesių nuo šio įstatymo įsigaliojimo, t.y. nuo 2007 m. spalio 11 d.
¶14 Šio įstatymo 3 straipsnio 2 dalis įsigalioja nuo 2008 m. sausio 1 d.
¶15 Žemės reformos metu atliekant žemės sklypų kadastrinius matavimus Žemės reformos įstatymo ir kitų teisės aktų nustatyta tvarka, žemės sklypų ribų posūkio taškų koordinatės nustatomos grafiškai pagal paskiausiai atnaujintą kartografinę medžiagą Kadastro nuostatų nustatyta tvarka. Ši nuostata taikoma iki 2008 m. sausio 1 d.
4.
¶16 Lietuvos Respublikos Seimas, Įstatymas
¶17 NEKILNOJAMOJO TURTO KADASTRO ĮSTATYMO 8 STRAIPSNIO PAKEITIMO ĮSTATYMAS
5.
¶18 Lietuvos Respublikos Seimas, Įstatymas
¶19 NEKILNOJAMOJO TURTO KADASTRO ĮSTATYMO 2, 8, 11 IR 20 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
¶20 Šis įstatymas, išskyrus 2 straipsnį ir 5 straipsnio 2, 3 ir 4 dalis, įsigalioja 2010 m. liepos 1 d., 2 straipsnis įsigalioja 2012 m. sausio 1 d., o 3 straipsnyje išdėstyto Lietuvos Respublikos nekilnojamojo turto kadastro įstatymo 11 straipsnio 2 dalis galioja iki 2011 m. gruodžio 31 d.
6.
¶21 Lietuvos Respublikos Seimas, Įstatymas
¶22 NEKILNOJAMOJO TURTO KADASTRO ĮSTATYMO 5, 10, 12 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
¶23 Šis įstatymas įsigalioja 2010 m. spalio 1 d.
7.
¶24 Lietuvos Respublikos Seimas, Įstatymas
¶25 NEKILNOJAMOJO TURTO KADASTRO ĮSTATYMO 6, 7, 8, 11 IR 13 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
¶26 Šis įstatymas, išskyrus šio straipsnio 2 dalį, įsigalioja 2014 m. sausio 1 d.
¶27 Pakeitimai:
1.
¶28 Lietuvos Respublikos Seimas, Įstatymas
¶29 Lietuvos Respublikos nekilnojamojo turto kadastro įstatymo Nr. VIII-1764 6, 10, 13 ir 17 straipsnių pakeitimo įstatymas
2.
¶30 Lietuvos Respublikos Seimas, Įstatymas
¶31 Lietuvos Respublikos nekilnojamojo turto kadastro įstatymo Nr. VIII-1764 5, 9, 11 ir 13 straipsnių pakeitimo įstatymas
3.
¶32 Lietuvos Respublikos Seimas, Įstatymas
¶33 Lietuvos Respublikos nekilnojamojo turto kadastro įstatymo Nr. VIII-1764 8, 11 ir 17 straipsnių pakeitimo įstatymas
4.
¶34 Lietuvos Respublikos Seimas, Įstatymas
¶35 Lietuvos Respublikos nekilnojamojo turto kadastro įstatymo Nr. VIII-1764 4, 6 ir 13 straipsnių pakeitimo įstatymas
5.
¶36 Lietuvos Respublikos Seimas, Įstatymas
¶37 Lietuvos Respublikos nekilnojamojo turto kadastro įstatymo Nr. VIII-1764 1, 2, 6, 8, 11 ir 17 straipsnių pakeitimo įstatymas
6.
¶38 Lietuvos Respublikos Seimas, Įstatymas
¶39 Lietuvos Respublikos nekilnojamojo turto kadastro įstatymo Nr. VIII-1764 2, 3, 4, 6, 8, 11, 12, 13, 14, 17 ir 19 straipsnių pakeitimo įstatymas
7.
¶40 Lietuvos Respublikos Seimas, Įstatymas
¶41 Lietuvos Respublikos nekilnojamojo turto kadastro įstatymo Nr. VIII-1764 4 straipsnio pakeitimo įstatymas
8.
¶42 Lietuvos Respublikos Seimas, Įstatymas
¶43 Lietuvos Respublikos nekilnojamojo turto kadastro įstatymo Nr. VIII-1764 2, 3, 6, 8, 9, 10, 11, 12, 15, 15-1 ir 17 straipsnių pakeitimo įstatymas
9.
¶44 Lietuvos Respublikos Seimas, Įstatymas
¶45 Lietuvos Respublikos nekilnojamojo turto kadastro įstatymo Nr. VIII-1764 4, 7, 9, 10, 13, 15 ir 17 straipsnių pakeitimo įstatymas
10.
¶46 Lietuvos Respublikos Seimas, Įstatymas
¶47 Lietuvos Respublikos nekilnojamojo turto kadastro įstatymo Nr. VIII-1764 2, 4, 7, 9, 10, 11, 12 ir 17 straipsnių pakeitimo įstatymas
11.
¶48 Lietuvos Respublikos Seimas, Įstatymas
¶49 Lietuvos Respublikos nekilnojamojo turto kadastro įstatymo Nr. VIII-1764 1 ir 2 straipsnių pakeitimo ir Įstatymo papildymo 17-1 straipsniu įstatymas
12.
¶50 Lietuvos Respublikos Seimas, Įstatymas
¶51 Lietuvos Respublikos nekilnojamojo turto kadastro įstatymo Nr. VIII-1764 2 ir 8 straipsnių pakeitimo įstatymas
13.
¶52 Lietuvos Respublikos Seimas, Įstatymas
¶53 Lietuvos Respublikos nekilnojamojo turto kadastro įstatymo Nr. VIII-1764 pakeitimo įstatymas

### 9ee93117310e
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 1995-12-30: Lietuvos Respublikos archyvų įstatymas
Register: the cited law is not in force since 1995-12-30.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos archyvų įstatymas; būsena – negalioja; priimtas 1990-02-13; įsigaliojo 1990-09-01; nebegalioja nuo 1995-12-30 (https://e-tar.lt/portal/lt/legalAct/TAR.F079527298F9). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos nekilnojamojo turto kadastro įstatymas

---

## Lietuvos Respublikos valstybės paramos ginkluoto pasipriešinimo (rezistencijos) dalyviams įstatymas
Citing article, whole:
3 straipsnis. Kario savanorio laidojimo išlaidų kompensacija
>>> 1. Kariai savanoriai laidojami Lietuvos Respublikos valstybės biudžeto lėšomis, juos laidojančiam asmeniui, kaip ši sąvoka apibrėžiama Lietuvos Respublikos paramos mirties atveju įstatyme, skiriant 20 bazinių socialinių išmokų dydžio kario savanorio laidojimo išlaidų kompensaciją.
2. Kario savanorio laidojimo išlaidų kompensacijos dydis apskaičiuojamas pagal kario savanorio mirties mėnesį galiojusį bazinės socialinės išmokos dydį.

### 3ca3ccbd77c3
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „biudžeto lėšomis juos laidojančiam asmeniui“ apibrėžiama pagal  paramos mirties atveju įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta
Every line of the cited law that uses the term in a defining sentence: none found in the whole law
Adopted / register number of the citing law: Lietuvos Respublikos valstybės paramos ginkluoto pasipriešinimo (rezistencijos) dalyviams įstatymas

---

## Lietuvos Respublikos specialios paskirties akcinės bendrovės "Lietuvos energija" reorganizavimo bei šilumos ūkio ir jo valdymo perdavimo savivaldybėms įstatymas
Citing article, whole:
3 straipsnis. Specialios paskirties akcinės bendrovės “Lietuvos energija” reorganizavimo
papildomos nuostatos
1. Naujai steigiamoms specialios paskirties akcinėms bendrovėms priskiriamas ilgalaikis ir trumpalaikis turtas, sukauptas atskiriamuose nuo specialios paskirties akcinės bendrovės “Lietuvos energija” padaliniuose, išskyrus bendraregioninį turtą, kuris reorganizavimo projekte tarpusavio susitarimu paskirstomas naujai įsteigtoms bendrovėms ir specialios paskirties akcinei bendrovei “Lietuvos energija”. Naujai įsteigtų specialios paskirties akcinių bendrovių perimto turto vertei specialios paskirties akcinė bendrovė “Lietuvos energija” perduoda atitinkamą įstatinio kapitalo dalį ir teisiškai pagrįstus finansinius įsipareigojimus, susijusius su specialios paskirties akcinės bendrovės “Lietuvos energija” veikla atitinkamos savivaldybės teritorijoje.
2. Įstatinis kapitalas specialios paskirties akcinei bendrovei “Lietuvos energija” ir naujai steigiamoms šilumos tiekimo specialios paskirties akcinėms bendrovėms paskirstomas proporcingai priskirto ilgalaikio turto likutinei vertei.
3. Atskirtų šilumos tiekimo specialios paskirties akcinių bendrovių valstybei priklausančios akcijos paskirstomos miestų ir rajonų savivaldybėms proporcingai reorganizavimo metu priskirto ilgalaikio šilumos ūkio turto likutinei vertei, o fizinių ir juridinių asmenų akcijos - pagal akcininkų pageidavimą.
>>> 4. Reorganizavimo ir perdavimo metu bendrovės turtas apskaitomas ir inventorizuojamas pagal balansinę vertę, vadovaujantis Buhalterinės apskaitos pagrindų įstatymu bei kitais teisės aktais (netaikant Akcinių bendrovių įstatymo 10 straipsnio 7 dalies 2 punkto reikalavimų).
5. Apie specialios paskirties akcinės bendrovės “Lietuvos energija” reorganizavimą viešai skelbiama 2 kartus su ne mažesniu kaip 14 dienų intervalu (netaikomi Akcinių bendrovių įstatymo 10 straipsnio 12 dalies reikalavimai).
6. Steigiamose šilumos tiekimo specialios paskirties akcinėse bendrovėse bendra savivaldybėms priklausančių akcijų dalis turi būti ne mažesnė negu 70% (netaikomi Akcinių bendrovių įstatymo 5 straipsnio 2 dalies reikalavimai).
7. Nuostoliai, susidarę specialios paskirties akcinei bendrovei “Lietuvos energija” realizuojant šilumos energiją nustatytomis lengvatinėmis kainomis nuo 1996 m. spalio 1 d. iki šilumos ūkio ir jo valdymo funkcijų perdavimo savivaldybėms, priskiriami specialios paskirties akcinei bendrovei “Lietuvos energija”.
8. Įgalioti savivaldybių atstovai turi teisę dalyvauti rengiant specialios paskirties akcinės bendrovės “Lietuvos energija” reorganizavimo projektą, kurį tvirtina ūkio ministras (netaikomi Akcinių bendrovių įstatymo 10 straipsnio 10 dalies reikalavimai).

### 56d6f4b2def6
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2002-01-01: Lietuvos Respublikos buhalterinės apskaitos pagrindų įstatymas
Register: the cited law is not in force since 2002-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos buhalterinės apskaitos pagrindų įstatymas; būsena – negalioja; priimtas 1992-06-18; įsigaliojo 1993-01-01; nebegalioja nuo 2002-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.F15B67B048EB). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos specialios paskirties akcinės bendrovės "Lietuvos energija" reorganizavimo bei šilumos ūkio ir jo valdymo perdavimo savivaldybėms įstatymas

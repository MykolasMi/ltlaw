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

## Lietuvos Respublikos teritorijoje galiojančių įstatymų, priimtų iki 1990 m. kovo 11 d., galiojimo laikino pratęsimo įstatymas
Citing article, whole:
1 straipsnis. Įstatymų, kurių galiojimas laikinai pratęsiamas, sąrašas
>>> ¶1 Patvirtinti Lietuvos Respublikos teritorijoje galiojančių įstatymų, kurie buvo priimti iki 1990 m. kovo 11 d. ir kurių galiojimas laikinai pratęsiamas, sąrašą ir į jį įrašyti šiuos įstatymus bei pratęsti jų galiojimą:
1) Lietuvos Respublikos baudžiamąjį kodeksą, priimtą 1961 m. birželio 26 d., (Žin., 1961, Nr. 18-147) su vėlesniais pakeitimais ir papildymais – iki 2003 m. gegužės 1 d.
2) Lietuvos Respublikos baudžiamojo proceso kodeksą, priimtą 1961 m. birželio 26 d., (Žin., 1961, Nr. 18-148) su vėlesniais pakeitimais ir papildymais – iki 2003 m. gegužės 1 d.
3) Neteko galios nuo 2001-12-29
4) Neteko galios nuo 2001-07-01
5) Neteko galios nuo 2001-12-29
6) Lietuvos Respublikos pataisos darbų kodeksą, priimtą 1971 m. liepos 15 d., (Žin., 1971, Nr. 20-142) su vėlesniais pakeitimais ir papildymais – iki 2003 m. gegužės 1 d.
7) Lietuvos Respublikos darbo įstatymų kodeksą, priimtą 1972 m. birželio 1 d. (Žin., 1972, Nr. 18-137), su vėlesniais pakeitimais ir papildymais – iki 2003 m. sausio 1 d.;
8) Lietuvos Respublikos administracinių teisės pažeidimų kodeksą, priimtą 1984 m. gruodžio 13 d., (Žin., 1985, Nr. 1-1) su vėlesniais pakeitimais ir papildymais – iki bus priimtas ir įsigalios naujos redakcijos įstatymas, keičiantis visą Lietuvos Respublikos administracinių teisės pažeidimų kodeksą;
9) Lietuvos Respublikos referendumo įstatymą, priimtą 1989 m. lapkričio 3 d. (Žin., 1989, Nr. 33-445), su vėlesniais pakeitimais ir papildymais – iki 2003 m. sausio 1 d.;
10) Lietuvos Respublikos tautinių mažumų įstatymą, priimtą 1989 m. lapkričio 23 d., (Žin., 1989, Nr. 34-485; 1991, Nr. 4-117) – iki 2010 m. sausio 1 d.
¶2 Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
¶3 RESPUBLIKOS PREZIDENTAS ALGIRDAS BRAZAUSKAS
¶4 Pakeitimai:
1.
¶5 Lietuvos Respublikos Seimas, Įstatymas
>>> ¶6 Lietuvos Respublikos teritorijoje galiojančių įstatymų, priimtų iki 1990 m. kovo 11 d., galiojimo laikino pratęsimo įstatymo 1 straipsnio pakeitimo įstatymas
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

### x7e4584a2f96
Tool says: a time limit has passed.
Details: terminas 1990-03-11 ankstesnis už priėmimo datą 1997-12-23 | limit: 1990-03-11, adopted: 1997-12-23
Adopted / register number of the citing law: Lietuvos Respublikos teritorijoje galiojančių įstatymų, priimtų iki 1990 m. kovo 11 d., galiojimo laikino pratęsimo įstatymas

### x118256f01f2
Tool says: a time limit has passed.
Details: terminas 1990-03-11 ankstesnis už priėmimo datą 1997-12-23 | limit: 1990-03-11, adopted: 1997-12-23
Adopted / register number of the citing law: Lietuvos Respublikos teritorijoje galiojančių įstatymų, priimtų iki 1990 m. kovo 11 d., galiojimo laikino pratęsimo įstatymas

---

## Lietuvos Respublikos Konstitucinio Teismo įstatymas
Citing article, whole:
10 straipsnis. Konstitucinio Teismo teisėjo įgaliojimų sustabdymas
¶1 Konstitucinio Teismo teisėjo įgaliojimai gali būti sustabdyti Konstitucinio Teismo sprendimu, kai:
1) šio įstatymo nustatyta tvarka yra duotas sutikimas patraukti Konstitucinio Teismo teisėją baudžiamojon atsakomybėn;
2) Seimo nutarimu po specialiosios tyrimo komisijos išvados pradedamas Seime apkaltos procesas Konstitucinio Teismo teisėjui;
3) įsiteisėjusiu teismo sprendimu teisėjas pripažįstamas nežinia kur esančiu.
¶2 Sustabdžius teisėjo įgaliojimus, jis netenka teisių, nustatytų šio įstatymo 9 ir 15 straipsniuose.
>>> ¶3 Kai nebelieka pagrindo Konstitucinio Teismo teisėjo įgaliojimams sustabdyti, Konstitucinis Teismas ne vėliau kaip per 3 dienas priima sprendimą dėl teisėjo įgaliojimų atstatymo. Jeigu nurodytu laiku sprendimas nepriimamas, laikoma, kad Konstitucinio Teismo teisėjo įgaliojimai atstatyti nuo tos dienos, kai jis faktiškai pradeda eiti savo pareigas, pareiškimu pranešdamas apie tai Konstitucinio Teismo pirmininkui.

### f0e166dc6a40
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos Konstitucinio Teismo įstatymas

---

## LIETUVOS RESPUBLIKOS STATYBOS ĮSTATYMO NR. I-1240 1, 2, 3, 4, 5, 6, 11^1, 12, 14, 15, 17, 18, 22, 24, 26, 27, 27^1, 28, 34, 37, 39, 47, 49, 51, 52^1, 53, 55, 56
Citing article, whole:
4 straipsnis. 15 straipsnio pakeitimas
1. Pakeisti 15 straipsnio 3 dalį ir ją išdėstyti taip:
„3. Papildyti 24 straipsnį 2^2 dalimi:
>>> „2^2. Nekilnojamojo turto registre registruotiems statiniams (jų dalims), kurie, turint statybą leidžiantį dokumentą, pradėti statyti iki 2010 m. sausio 1 d. ir neužbaigti ir kurių statybą leidžiantis dokumentas nebegalioja, leidžiama parengti statinių (jų dalių) rekonstravimo arba remonto projektus, aprašus ir pagal juos gauti statybą leidžiančius dokumentus. Statinių (jų dalių), kurie pradėti statyti iki 2010 m. sausio 1 d., statybos pradžia nustatoma vadovaujantis aplinkos ministro nustatyta tvarka.“.“
2. Papildyti 15 straipsnį 3^1 dalimi:
„3^1. Papildyti 24 straipsnį 2^3 ir 2^4 dalimis:
„2^3. Kai projektiniuose pasiūlymuose numatyta atskirus statinius statyti etapais, galima rengti atskirų statinių techninius darbo projektus.
2^4. Kai rengiamas šio straipsnio 1 dalies 1–5 punktuose nurodytas statinio projektas ir šio įstatymo nustatyta tvarka privaloma gauti statybą leidžiantį dokumentą, statinio projektas rengiamas dviem etapais: pirma rengiami projektiniai pasiūlymai, pagal kuriuos išduodamas statybą leidžiantis dokumentas, vėliau – techninis darbo projektas. Kai rengiamas šio straipsnio 1 dalies 6–13 punktuose nurodytas statinio projektas ar kai statybą leidžiantis dokumentas neprivalomas, statinio projektą galima rengti vienu etapu, kuris atitinka abu statinio projekto rengimo etapus ir šiems etapams taikomus reikalavimus. Jeigu statinio projektas rengiamas vienu etapu, kartu su prašymu išduoti statybą leidžiantį dokumentą, pranešant apie statybos pradžią arba atliekant statybos užbaigimo procedūras pateikiamas šio straipsnio 1 dalies 6–13 punktuose nurodytas statinio projektas ar aprašas. Statinio projekto ir jo rengimo etapų sudėtį nustato aplinkos ministras.“.“

### xe3df27b927f
Tool says: a time limit has passed.
Details: terminas 2010-01-01 ankstesnis už priėmimo datą 2024-03-28 | limit: 2010-01-01, adopted: 2024-03-28
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS STATYBOS ĮSTATYMO NR. I-1240 1, 2, 3, 4, 5, 6, 11^1, 12, 14, 15, 17, 18, 22, 24, 26, 27, 27^1, 28, 34, 37, 39, 47, 49, 51, 52^1, 53, 55, 56, 57, 59 STRAIPSNIŲ, ŠEŠTOJO SKIRSNIO PA

### xa1fd8b0e0b7
Tool says: a time limit has passed.
Details: terminas 2010-01-01 ankstesnis už priėmimo datą 2024-03-28 | limit: 2010-01-01, adopted: 2024-03-28
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS STATYBOS ĮSTATYMO NR. I-1240 1, 2, 3, 4, 5, 6, 11^1, 12, 14, 15, 17, 18, 22, 24, 26, 27, 27^1, 28, 34, 37, 39, 47, 49, 51, 52^1, 53, 55, 56, 57, 59 STRAIPSNIŲ, ŠEŠTOJO SKIRSNIO PA

---

## Lietuvos Respublikos Seimo statutas
Citing article, long: the part in question whole, the rest shortened:
180^25 straipsnis. Seimo kreipimasis į Europos Sąjungos Teisingumo Teismą dėl ieškinio, kuriuo ginčijamas subsidiarumo principui prieštaraujančio pagal teisėkūros procedūrą priimto akto teisėtumas, pareiškimo
1. Seimo kreipimosi į Europos Sąjungos Teisingumo Teismą dėl ieškinio, kuriuo ginčijamas subsidiarumo principui prieštaraujančio pagal teisėkūros procedūrą priimto akto t […]
>>> 2. Teikiamas Seimo kreipimosi į Europos Sąjungos Teisingumo Teismą projektas registruojamas Seimo posėdžių sekretoriate. Šis projektas paprastai turi būti pateiktas per 3 savaites nuo pagal teisėkūros procedūrą priimto akto paskelbimo Europos Sąjungos oficialiajame leidinyje. Ieškinys, kuriuo ginčijamas subsidiarumo principui prieštaraujančio pagal teisėkūros procedūrą priimto akto teisėtumas, pateikiamas Seimo kreipimosi į Europos Sąjungos Teisingumo Teismą projekto priede.
3. Seimo kreipimosi į Europos Sąjungos Teisingumo Teismą projektas turi būti pateiktas Seimo posėdyje ne vėliau kaip per vieną savaitę po jo įregistravimo Seimo sesijos m […]
4. Dėl pateikto Seimo kreipimosi į Europos Sąjungos Teisingumo Teismą projekto Seimas priima vieną iš šių sprendimų:
1) pradėti šio projekto svarstymo procedūrą;
2) atmesti šį projektą nurodant motyvus.
5. Jeigu Seimas nusprendžia pradėti svarstymo procedūrą, Seimo kreipimosi į Europos Sąjungos Teisingumo Teismą projektas toliau nagrinėti perduodamas Europos reikalų komi […]
6. Specializuotas komitetas, išskyrus Teisės ir teisėtvarkos komitetą, gavęs Seimo kanceliarijos Teisės departamento išvadas, Teisingumo ministerijos išvadas ir Vyriausyb […]
7. Teisės ir teisėtvarkos komitetas, gavęs kitų specializuotų komitetų išvadas, Seimo kanceliarijos Teisės departamento išvadas, Teisingumo ministerijos išvadas ir Vyriau […]
8. Europos reikalų komitetas arba Užsienio reikalų komitetas, gavę specializuotų komitetų ir Teisės ir teisėtvarkos komiteto išvadas dėl Seimo kreipimosi į Europos Sąjung […]
9. Jeigu Europos reikalų komitetas arba Užsienio reikalų komitetas, Teisės ir teisėtvarkos komitetas ir kiti specializuoti komitetai nusprendė, kad pagal teisėkūros proce […]
10. Jeigu Europos reikalų komitetas arba Užsienio reikalų komitetas, Teisės ir teisėtvarkos komitetas ir kiti specializuoti komitetai nusprendė, kad pagal teisėkūros proc […]
11. Jeigu Europos reikalų komiteto arba Užsienio reikalų komiteto, Teisės ir teisėtvarkos komiteto ir kitų specializuotų komitetų išvados dėl pagal teisėkūros procedūrą p […]
12. Neteko galios nuo 2021-05-26
13. Vyriausybė nustatyta tvarka parengia būtinus procesinius dokumentus ir ieškinį Seimo vardu pareiškia Europos Sąjungos Teisingumo Teismui.
14. Seimo narių, savo ar kitų komitetų ir frakcijų iniciatyva Europos reikalų komitetas arba Užsienio reikalų komitetas gali net tais atvejais, kai svarstomas Seimo kreip […]
15. Seimo įgalioti asmenys ar Vyriausybės atstovai ataskaitas dėl Seimo kreipimosi į Europos Sąjungos Teisingumo Teismą ir šio straipsnio 14 dalyje nurodytų Europos reika […]
DVIDEŠIMT AŠTUNTASIS SKIRSNIS
PRIIMTŲ EUROPOS SĄJUNGOS TEISĖS AKTŲ TVIRTINIMAS. TARPTAUTINIŲ SUTARČIŲ RATIFIKAVIMAS IR DENONSAVIMAS

### 11c702d1f684
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Seimo posėdžių sekretoriatas“, kuri paskutinį teisės aktą registre priėmė 2012-06-15
Register: „Lietuvos Respublikos Seimo posėdžių sekretoriatas“ adopted 131 acts, the first 2008-05-28, the last 2012-06-15.
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

---

## Dėl Lietuvos Respublikos 1995 metų valstybės ir savivaldybių biudžetų patikslinimo
Citing article, long: the part in question whole, the rest shortened:
8 straipsnis. Padidinti 1995 metų valstybės biudžeto deficitą 106 113 tūkst. litų.
¶1 Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
¶2 RESPUBLIKOS PREZIDENTAS ALGIRDAS BRAZAUSKAS
¶3 ______________
¶4 Lietuvos Respublikos 1995 m. lapkričio 28 d.
¶5 įstatymo Nr. I-1097
¶6 1 priedėlis
¶7 Netekę paskirties Lietuvos Respublikos
¶8 1995 metų valstybės biudžeto asignavimai
¶9 (tūkst. Lt)
¶10 Ministerijų, departamentų, valstybinių tarnybų, įmonių, įstaigų ir organizacijų-asignavimų valdytojų pavadinimas
¶11 Iš jų
¶12 paprastosios
¶13 nepapras- tosios
¶14 Iš viso
¶15 vis
¶16 darbo užmokestis
¶17 Lietuvos Respublikos Seimas
¶18 490
¶19 490
¶20 MINISTERIJOS
¶21 Finansų ministerija
¶22 1700
¶23 1300
¶24 400
¶25 Ryšių ir informatikos ministerija
¶26 2000
¶27 2000
¶28 Užsienio reikalų ministerija
¶29 5000
¶30 5000
¶31 DEPARTAMENTAI, TARNYBOS IR INSPEKCIJOS
¶32 Valstybės saugumo departamentas
¶33 265
¶34 265
¶35 205
¶36 ĮMONĖS IR ORGANIZACIJOS
¶37 Finansų ministerijos reguliavimo sritis
¶38 Valstybės vertybinių popierių
¶39 apsaugos tarnyba
¶40 1076
¶41 489
¶42 239
¶43 587
¶44 Ryšių ir informatikos ministerijos reguliavimo sritis
¶45 Valstybės įmonė
¶46 „Lietuvos telekomas“
¶47 1000
¶48 1000
¶49 ŠVIETIMO, KULTŪROS IR KITOS ĮSTAIGOS BEI ORGANIZACIJOS
¶50 Lietuvos gyventojų genocido ir rezistencijos tyrimo centras
¶51 2130
¶52 2130
¶53 Bendrasis paramos gyvenamiesiems namams, butams statyti arba pirkti fondas
¶54 30000
¶55 30000
¶56 Iš viso
¶57 43661
¶58 40544
¶59 444
¶60 3117
¶61 ______________
¶62 Lietuvos Respublikos 1995 m. lapkričio 28 d.
¶63 įstatymo Nr. I-1097 2 priedėlis
¶64 Lietuvos Respublikos valstybės biudžeto darbo užmokesčio fondo padidinimas 1995 metams
¶65 (tūkst. Lt)
¶66 Ministerijų, departamentų, valstybinių tarnybų, įmonių, įstaigų ir organizacijų- asignavimų valdytojų pavadinimas
¶67 Darbo užmokesčio fondas
¶68 Lietuvos Respublikos Prezidentūra
¶69 180
¶70 Konstitucinis Teismas
¶71 80
¶72 Lietuvos Respublikos Vyriausybės kanceliarija
¶73 311
¶74 MINISTERIJOS
¶75 Energetikos ministerija
¶76 36
¶77 Krašto apsaugos ministerija
¶78 1615
¶79 iš jų – programai „Partnerystė vardan taikos“
¶80 265
¶81 Miškų ūkio ministerija
¶82 118
¶83 Pramonės ir prekybos ministerija
¶84 177
¶85 Socialinės apsaugos ir darbo ministerija
¶86 54
¶87 Susisiekimo ministerija
¶88 143
¶89 Teisingumo ministerija
¶90 163
¶91 Užsienio reikalų ministerija
¶92 155
¶93 Vidaus reikalų ministerija
¶94 10900
¶95 DEPARTAMENTAI, TARNYBOS IR INSPEKCIJOS
¶96 Kūno kultūros ir sporto departamentas
¶97 44
¶98 Pataisos reikalų departamentas prie
¶99 Vidaus reikalų ministerijos
¶100 1221
¶101 Priešgaisrinės apsaugos departamentas prie Vidaus reikalų ministerijos
¶102 1557
¶103 Regioninių problemų ir tautinių mažumų departamentas prie Lietuvos Respublikos Vyriausybė
¶104 39
¶105 Valstybės saugumo departamentas
¶106 218
¶107 Valstybinis turizmo departamentas prie Valdymo reformų ir savivaldybių reikalų ministerijos
¶108 12
¶109 Vaikų teisių apsaugos tarnyba prie Socialinės apsaugos ir darbo ministerijos
¶110 4
¶111 Valstybinė žemėtvarkos ir geodezijos tarnyba prie Žemės ūkio ministerijos
¶112 110
¶113 Lietuvos geologijos tarnyba prie Statybos ir urbanistikos ministerijos
¶114 49
¶115 Technikos priežiūros tarnyba prie Socialinės apsaugos ir darbo ministerijos
¶116 24
¶117 Valstybinė veterinarijos tarnyba
¶118 390
¶119 Valstybinė atominės energetikos saugos inspekcija
¶120 24
¶121 Valstybinė darbo inspekcija prie Socialinės apsaugos ir darbo ministerijos
¶122 117
¶123 ĮMONĖS IR ORGANIZACIJOS
¶124 Aplinkos apsaugos ministerijos reguliavimo sritis
¶125 Lietuvos hidrometeorologijos valdyba
¶126 166
¶127 Statybos ir urbanistikos ministerijos reguliavimo
¶128 sritis
¶129 Komunalinio ūkio ir paslaugų departamentas prie Statybos ir urbanistikos ministerijos
¶130 21
¶131 TEISĖSAUGOS INSTITUCIJOS
¶132 Lietuvos Aukščiausiasis Teismas
¶133 86
¶134 Generalinė prokuratūra ir teritorinės prokuratūros Teismai
¶135 676 1597
¶136 ŠVIETIMO, KULTŪROS IR KITOS ĮSTAIGOS BEI ORGANIZACIJOS
¶137 Lietuvos investicijų agentūra
¶138 5
¶139 Valstybinis patentų biuras
¶140 36
¶141 Mokslininkų rūmai
¶142 2
¶143 Kompozitorių sąjunga
¶144 2
¶145 Rašytojų sąjunga
¶146 2
¶147 Lietuvos ginklų fondas
¶148 4
¶149 Lietuvos invalidų reikalų taryba
¶150 100
¶151 Globos ir rūpybos fondas
¶152 4
¶153 Iš viso
¶154 20442
¶155 ______________
¶156 Lietuvos Respublikos 1995 m. lapkričio 28 d.
¶157 įstatymo Nr. I-1097
¶158 3 priedėlis
¶159 Lietuvos Respublikos valstybės biudžeto papildomų asignavimų skyrimas 1995 metams
¶160 (tūkst. Lt)
¶161 Ministerijų, departamentų, valstybinių tarnybų, įmonių, įstaigų ir organizacijų-asignavimų valdytojų pavadinimas
¶162 Iš jų
¶163 paprastosios išlaidos
¶164 nepapras tosios išlaidos
¶165 iš viso
¶166 iš jų darbo užmokestis
¶167 Iš viso
¶168 Valstybinė paminklosaugos komisija
¶169 14
¶170 14
¶171 11
¶172 Lietuvos Respublikos Vyriausybės kanceliarija
¶173 174
¶174 120
¶175 54
¶176 MINISTERIJOS
¶177 Aplinkos apsaugos ministerija
¶178 893
¶179 893
¶180 425
¶181 Ekonomikos ministerija
¶182 230
¶183 230
¶184 230
¶185 Kultūros ministerija
¶186 2950
¶187 2950
¶188 439
¶189 Ryšių ir informatikos ministerija
¶190 55
¶191 55
¶192 42
¶193 Socialinės apsaugos ir darbo ministerija
¶194 41188
¶195 41188
¶196 1137
¶197 Statybos ir urbanistikos ministerija
¶198 72
¶199 72
¶200 55
¶201 Susisiekimo ministerija
¶202 5000
¶203 5000
¶204 Sveikatos apsaugos ministerija
¶205 17576
¶206 14576
¶207 11184
¶208 3000
¶209 Švietimo ir mokslo ministerija
¶210 21925
¶211 21925
¶212 6947
¶213 Teisingumo ministerija
¶214 150
¶215 150
¶216 Valdymo reformų ir savivaldybių reikalų ministerija
¶217 39
¶218 39
¶219 30
¶220 Vidaus reikalų ministerija
¶221 462
¶222 462
¶223 Žemės ūkio ministerija
¶224 4797
¶225 4797
¶226 2331
¶227 APSKRITYS
¶228 Alytaus apskritis
¶229 278
¶230 228
¶231 96
¶232 50
¶233 Kauno apskritis
¶234 426
¶235 326
¶236 92
¶237 100
¶238 Klaipėdos apskritis
¶239 408
¶240 408
¶241 184
¶242 Marijampolės apskritis
¶243 251
¶244 251
¶245 124
¶246 Panevėžio apskritis
¶247 309
¶248 309
¶249 156
¶250 Šiaulių apskritis
¶251 452
¶252 394
¶253 197
¶254 58
¶255 Tauragės apskritis
¶256 181
¶257 181
¶258 93
¶259 Telšių apskritis
¶260 242
¶261 242
¶262 114
¶263 Utenos apskritis
¶264 338
¶265 318
¶266 167
¶267 20
¶268 Vilniaus apskritis
¶269 643
¶270 613
¶271 356
¶272 30
¶273 DEPARTAMENTAI, TARNYBOS IR INSPEKCIJOS
¶274 Kūno kultūros ir sporto departamentas
¶275 2200
¶276 1000
¶277 1200
¶278 Pataisos reikalų departamentas prie Vidaus reikalų ministerijos
¶279 1825
¶280 1825
¶281 1060
¶282 Pasienio policijos departamentas prie Vidaus reikalų ministerijos
¶283 8100
¶284 8100
¶285 5000
¶286 Lietuvos Respublikos Prezidento, Seimo Pirmininko, Ministro Pirmininko ir oficialių svečių apsaugos departamentas prie Vidaus reikalų ministerijos
¶287 218
¶288 218
¶289 179
¶290 Valstybės saugumo departamentas
¶291 174
¶292 174
¶293 134
¶294 Statistikos departamentas prie Lietuvos Respublikos Vyriausybės
¶295 277
¶296 277
¶297 213
¶298 Valstybinė žemėtvarkos ir geodezijos tarnyba prie Žemės ūkio ministerijos
¶299 200
¶300 200
¶301 Kultūros ministerijos Kultūros vertybių apsaugos departamentas
¶302 1572
¶303 1572
¶304 171
¶305 Valstybinė konkurencijos ir vartotojų teisių gynimo tarnyba prie Lietuvos Respublikos Vyriausybės
¶306 70
¶307 70
¶308 54
¶309 iš jų – Komisijai privalomam registruoti brangiam turtui įvertinti
¶310 9
¶311 9
¶312 7
¶313 Vyriausybinių ryšių centras prie Lietuvos Respublikos saugumo departamento
¶314 109
¶315 109
¶316 89
¶317 Lietuvos standartizacijos departamentas prie Valdymo reformų ir savivaldybių reikalų ministerijos
¶318 129
¶319 99
¶320 22
¶321 30
¶322 Lietuvos valstybinė kokybės inspekcija prie Valstybinės konkurencijos ir vartotojų teisių gynimo tarnybos
¶323 379
¶324 119
¶325 119
¶326 260
¶327 ĮMONĖS IR ORGANIZACIJOS
¶328 Aplinkos apsaugos ministerijos reguliavimo
¶329 sritis
¶330 Lietuvos hidrometeorologijos valdyba
¶331 216
¶332 216
¶333 166
¶334 Energetikos ministerijos reguliavimo
¶335 sritis
¶336 Akcinė bendrovė „Būtingės nafta“
¶337 10200
¶338 10200
¶339 Finansų ministerijos reguliavimo
¶340 sritis
¶341 Muitinės departamentas prie Finansų ministerijos
¶342 6749
¶343 1877
¶344 1444
¶345 4872
¶346 Vertybinių popierių komisija prie Finansų ministerijos
¶347 68
¶348 68
¶349 52
¶350 Valstybės dokumentų technologinės apsaugos tarnyba prie Finansų ministerijos
¶351 723
¶352 555
¶353 317
¶354 168
¶355 Statybos ir urbanistikos ministerijos reguliavimo sritis Vilniaus pilių direkcija
¶356 1800
¶357 1800
¶358 Ryšių ir informatikos ministerijos reguliavimo sritis
¶359 Valstybės įmonė „Lietuvos paštas“
¶360 1000
¶361 1000
¶362 1000
¶363 ŠVIETIMO, KULTŪROS IR KITOS ĮSTAIGOS BEI ORGANIZACIJOS
¶364 Lietuvos archyvų departamentas prie Lietuvos Respublikos Vyriausybės
¶365 186
¶366 186
¶367 143
¶368 Technikos biblioteka
¶369 36
¶370 36
¶371 28
¶372 Lietuvos radijas ir televizija
¶373 2171
¶374 2171
¶375 362
¶376 Visuomenės informavimo priemonių valdyba prie Teisingumo ministerijos
¶377 8
¶378 8
¶379 6
¶380 Valstybinė lietuvių kalbos komisija prie Lietuvos Respublikos Seimo
¶381 16
¶382 16
¶383 12
¶384 Mokslas ir studijos
¶385 10699
¶386 10505
¶387 1763
¶388 194
¶389 Valstybinė privatizavimo agentūra
¶390 60
¶391 60
¶392 42
¶393 Subsidijos ir kompensacijos gyventojams už šiluminę energiją (Finansų ministerija)
¶394 62000
¶395 62000
¶396 Valstybės skolos aptarnavimo išlaidos (Finansų ministerija)
¶397 42790
¶398 42790
>>> ¶399 Gyventojų santaupų ir draudimo įmokų, sukauptų iki 1991 m. vasario 26 d., kompensacijoms išmokėti (Finansų ministerija)
¶400 18000
¶401 18000
¶402 Lietuvos banko įstatiniam kapitalui padidinti
¶403 12754
¶404 12754
¶405 Iš viso
¶406 283782
¶407 271946
¶408 36786
¶409 11836
¶410 ______________
¶411 Lietuvos Respublikos 1995 m. lapkričio 28 d.
¶412 įstatymo Nr. I-1097
¶413 4 priedėlis
¶414 Lietuvos Respublikos valstybės biudžeto papildomi asignavimai savivaldybių biudžetams 1995 metams
¶415 (tūkst. Lt)
¶416 Suma
¶417 Suma
¶418 MIESTAI
¶419 Vilnius
¶420 17104
¶421 Marijampolės
¶422 1935
¶423 Alytus
¶424 3611
¶425 Mažeikių
¶426 7541
¶427 Birštonas
¶428 150
¶429 Molėtų
¶430 2113
¶431 Druskininkai
¶432 924
¶433 Pakruojo
¶434 1327
¶435 Kaunas
¶436 11505
¶437 Panevėžio
¶438 2333
¶439 Klaipėda
¶440 5940
¶441 Pasvalio
¶442 1116
¶443 Marijampolė
¶444 4232
¶445 Plungės
¶446 2290
¶447 Neringa
¶448 1428
¶449 Prienų
¶450 1866
¶451 Palanga
¶452 839
¶453 Radviliškio
¶454 2885
¶455 Panevėžys
¶456 3270
¶457 Raseinių
¶458 1335
¶459 Šiauliai
¶460 4009
¶461 Rokiškio
¶462 1471
¶463 Visaginas
¶464 3319
¶465 Skuodo
¶466 1076
¶467 RAJONAI
¶468 Šakių
¶469 1788
¶470 Akmenės
¶471 1206
¶472 Šalčininkų
¶473 2742
¶474 Alytaus
¶475 1752
¶476 Šiaulių
¶477 1630
¶478 Anykščių
¶479 2303
¶480 Šilalės
¶481 3879
¶482 Biržų
¶483 1240
¶484 Šilutės
¶485 3098
¶486 Ignalinos
¶487 3890
¶488 Širvintų
¶489 1867
¶490 Jonavos
¶491 2371
¶492 Švenčionių
¶493 1478
¶494 Joniškio
¶495 2003
¶496 Tauragės
¶497 1866
¶498 Jurbarko
¶499 1857
¶500 Telšių
¶501 4348
¶502 Kaišiadorių
¶503 1143
¶504 Trakų
¶505 3713
¶506 Kauno
¶507 5948
¶508 Ukmergės
¶509 1611
¶510 Kėdainių
¶511 1993
¶512 Utenos
¶513 3582
¶514 Kelmės
¶515 1416
¶516 Varėnos
¶517 1353
¶518 Klaipėdos
¶519 1427
¶520 Vilkaviškio
¶521 1627
¶522 Kretingos
¶523 1567
¶524 Vilniaus
¶525 2816
¶526 Kupiškio
¶527 877
¶528 Zarasų
¶529 736
¶530 Lazdijų
¶531 1246
¶532 Iš viso
¶533 153992
¶534 ______________
¶535 Lietuvos Respublikos 1995 m. lapkričio 28 d.
¶536 įstatymo Nr. I-1097
¶537 5 priedėlis
¶538 Lietuvos Respublikos valstybės biudžeto paprastųjų ir nepaprastųjų išlaidų 1995 metams pakeitimai
¶539 (tūkst. Lt)
¶540 Ministerijų, departamentų, valstybinių tarnybų, įmonių, įstaigų ir organizacijų – asignavimų valdytojų pavadinimas
¶541 Padidinti paprastąsias išlaidas
¶542 Sumažinti nepaprastąsias išlaidas
¶543 Lietuvos Respublikos Prezidentūra
¶544 234
¶545 234
¶546 MINISTERIJOS
¶547 Krašto apsaugos ministerija
¶548 1710
¶549 1710
¶550 iš jų – programai „Partnerystė vardan taikos“
¶551 330
¶552 330
¶553 Miškų ūkio ministerija
¶554 36
¶555 36
¶556 Susisiekimo ministerija
¶557 5
¶558 5
¶559 DEPARTAMENTAI, TARNYBOS IR INSPEKCIJOS
¶560 Kūno kultūros ir sporto departamentas
¶561 57
¶562 57
¶563 Pataisos reikalų departamentas prie Vidaus reikalų ministerijos
¶564 1221
¶565 1221
¶566 Regioninių problemų ir tautinių mažumų departamentas prie Lietuvos Respublikos Vyriausybės
¶567 51
¶568 51
¶569 TEISĖSAUGOS INSTITUCIJOS
¶570 Lietuvos Aukščiausiasis Teismas
¶571 46
¶572 46
¶573 Generalinė prokuratūra ir teritorinės prokuratūros
¶574 879
¶575 879
¶576 MINISTERIJOS
¶577 Užsienio reikalų ministerija
¶578 6000
¶579 6000
¶580 Vidaus reikalų ministerija
¶581 450
¶582 450
¶583 APSKRITYS
¶584 Marijampolės apskritis
¶585 400
¶586 400
¶587 Sumažinti Miškų ūkio ministerijai Teritorinio planavimo darbų programai skirtus asignavimus 47 tūkst. Lt ir šia suma padidinti paprastąsias išlaidas.
¶588 Sumažinti Žemės ūkio ministerijai Nacionalinei žemės ūkio veiklos programai skirtus asignavimus 400 tūkst. Lt ir šia suma padidinti asignavimus prekėms ir paslaugoms apmo […]
¶589 Sumažinti Komunalinio ūkio ir paslaugų departamento prie Statybos ir urbanistikos ministerijos socialinei ekonominei programai „Komunalinio ūkio veiklos koncepcijos paren […]
¶590 Sumažinti Lietuvos geologijos tarnybos prie Statybos ir urbanistikos ministerijos socialinei ekonominei programai skirtus asignavimus 64 tūkst. Lt ir šia suma padidinti T […]
¶591 Sumažinti mokslui ir studijoms skirtus asignavimus darbo užmokesčiui 800 tūkst. litų.
¶592 ______________

### x67aabc9339a
Tool says: a time limit has passed.
Details: terminas 1991-02-26 ankstesnis už priėmimo datą 1995-11-28 | limit: 1991-02-26, adopted: 1995-11-28
Adopted / register number of the citing law: Dėl Lietuvos Respublikos 1995 metų valstybės ir savivaldybių biudžetų patikslinimo

---

## Lietuvos Respublikos kriptoturto rinkų įstatymas
Citing article, whole:
9 straipsnis. Ginčų ir skundų (prašymų) nagrinėjimo tvarka
1. Asmens, viešai siūlančio ar prašančio įtraukti į prekybą kriptoturtą, kuris nėra su turtu susieti žetonai arba elektroninių pinigų žetonai, klientas, su turtu susietų žetonų ar elektroninių pinigų žetonų turėtojas, kriptoturto paslaugų teikėjo klientas, manydami, kad asmuo, kuris viešai siūlo ar prašo įtraukti į prekybą kriptoturtą, kuris nėra su turtu susieti žetonai arba elektroninių pinigų žetonai, su turtu susietų žetonų ar elektroninių pinigų žetonų emitentas ar kriptoturto paslaugų teikėjas pažeidė jo teises ar teisėtus interesus, turi teisę kreiptis į teismą arba jeigu asmens, viešai siūlančio ar prašančio įtraukti į prekybą kriptoturtą, kuris nėra su turtu susieti žetonai arba elektroninių pinigų žetonai, klientas, su turtu susietų žetonų ar elektroninių pinigų žetonų turėtojas ar kriptoturto paslaugų teikėjo klientas yra vartotojas – į vartojimo ginčus ne teismo tvarka nagrinėjančią instituciją Lietuvos banko įstatymo ir Lietuvos Respublikos vartotojų teisių apsaugos įstatymo nustatyta tvarka.
>>> 2. Su turtu susietų žetonų emitentas ir kriptoturto paslaugų teikėjas privalo Reglamento (ES) 2023/1114, šio įstatymo, jo įgyvendinamųjų teisės aktų ir priežiūros institucijos nustatyta tvarka nagrinėti klientų ir kitų susijusių asmenų skundus (prašymus), susijusius su su turtu susietų žetonų leidimu arba su teikiamomis kriptoturto paslaugomis (toliau šioje dalyje – skundai). Su turtu susietų žetonų emitentas ir kriptoturto paslaugų teikėjas privalo išnagrinėti rašytinį kliento ar kito susijusio asmens skundą ir ne vėliau kaip per 15 darbo dienų nuo skundo gavimo dienos pateikti išsamų, motyvuotą, dokumentais pagrįstą atsakymą raštu popieriuje ar naudodama kitą patvariąją laikmeną, jeigu dėl to susitarė klientas ar kitas susijęs asmuo ir bendrovė. Išskirtiniais atvejais, kai dėl priežasčių, kurių bendrovė negali kontroliuoti, atsakymo neįmanoma pateikti per 15 darbo dienų, ji turi išsiųsti klientui ar kitam susijusiam asmeniui negalutinį atsakymą aiškiai nurodydama atsakymo į skundą vėlavimo priežastis ir terminą, iki kurio klientas ar kitas susijęs asmuo gaus galutinį atsakymą. Bet kuriuo atveju galutinio atsakymo pateikimo terminas negali būti ilgesnis negu 35 darbo dienos nuo skundo gavimo dienos. Bendrovė klientų ir kitų susijusių asmenų skundus nagrinėja neatlygintinai.
III SKYRIUS
PRIEŽIŪROS INSTITUCIJOS TEISĖS IR ĮGALIOJIMAI

### ef768eddc364
Tool says: the same word twice.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos kriptoturto rinkų įstatymas

---

## Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas
Citing article, whole:
35 straipsnis. Gydytojų odontologų įgytos teisės
>>> 1. Lietuvos Respublikos kompetentinga institucija, siedama su gydytojų odontologų profesine veikla pagal šio įstatymo 3 priedo 3.3.2 papunktyje nurodytą kvalifikaciją, pripažįsta gydytojo formalios kvalifikacijos įrodymą, išduotą Austrijoje, Čekijoje, Ispanijoje, Italijoje, Rumunijoje ir Slovakijoje asmenims, kurie pradėjo medicininį rengimą ne vėliau kaip minėtame priede atitinkamai valstybei narei nurodytą atskaitos datą, jeigu turimas tos valstybės narės kompetentingų institucijų išduotas pažymėjimas.
2. Šio straipsnio 1 dalyje nurodytas pažymėjimas turi patvirtinti, kad laikomasi tokių reikalavimų:
1) atitinkami asmenys veiksmingai, teisėtai ir iš esmės užsiėmė toje valstybėje šio įstatymo 34 straipsnyje nurodyta veikla ne trumpiau kaip trejus metus iš eilės per penkerius metus iki pažymėjimo išdavimo;
2) tiems asmenims leista užsiimti minėta veikla tomis pačiomis sąlygomis kaip ir šio įstatymo 3 priedo 3.3.2 papunktyje tai valstybei narei išvardytų formalios kvalifikacijos įrodymų turėtojams.
3. Iš asmenų, nurodytų šio straipsnio 1 dalyje, sėkmingai baigusių bent trejų metų studijas, kurios atitinkamos valstybės narės kompetentingų institucijų patvirtintos kaip lygiavertės šio įstatymo 32 straipsnyje nurodytam rengimui, nereikalaujama šio straipsnio 2 dalies 1 punkte minimos trejų metų praktinio darbo patirties.
4. Buvusioje Čekoslovakijoje įgytos formalios kvalifikacijos įrodymas pripažįstamas taip pat kaip ir Čekijos ir Slovakijos formalios kvalifikacijos įrodymas ir tokiomis pačiomis sąlygomis, kurios nustatytos šio straipsnio 1, 2 ir 3 dalyse.
>>> 5. Lietuvos Respublikos kompetentinga institucija pripažįsta gydytojo formalios kvalifikacijos įrodymą, išduotą Italijoje asmenims, kurie pradėjo universitetines medicinos studijas po 1980 m. sausio 28 d. ir ne vėliau kaip 1984 m. gruodžio 31 d., jeigu kartu pateikiamas Italijos kompetentingų institucijų išduotas pažymėjimas.
6. Šio straipsnio 5 dalyje nurodytas pažymėjimas turi patvirtinti, kad laikomasi tokių reikalavimų:
1) atitinkami asmenys išlaikė profesinio tinkamumo testą, organizuotą Italijos kompetentingų institucijų, siekiant nustatyti, ar tų asmenų žinių ir įgūdžių lygis toks pat kaip asmenų, turinčių šio įstatymo 3 priedo 3.3.2 papunktyje Italijai nurodytą formalios kvalifikacijos įrodymą;
2) atitinkami asmenys veiksmingai, teisėtai ir iš esmės užsiėmė Italijoje šio įstatymo 34 straipsnyje nurodyta veikla ne trumpiau kaip trejus metus iš eilės per penkerius metus iki pažymėjimo išdavimo;
3) atitinkamiems asmenims leista užsiimti šio įstatymo 34 straipsnyje nurodyta veikla arba jeigu veiksmingai, teisėtai ir iš esmės užsiima ja tomis pačiomis sąlygomis kaip ir šio įstatymo 3 priedo 3.3.2 papunktyje Italijai išvardytų formalios kvalifikacijos įrodymų turėtojai.
7. Iš asmenų, nurodytų šio straipsnio 5 dalyje, sėkmingai baigusių bent trejų metų studijas, kurios atitinkamos valstybės narės kompetentingų institucijų patvirtintos kaip lygiavertės šio įstatymo 32 straipsnyje nurodytam rengimui, nereikalaujama šio straipsnio 2 dalies 1 punkte minimos trejų metų praktinio darbo patirties.
>>> 8. Asmenys, kurie pradėjo universitetines medicinos studijas po 1984 m. gruodžio 31 d., traktuojami taip pat kaip šio straipsnio 5, 6 ir 7 dalyse nurodyti asmenys, jeigu šio straipsnio 7 dalyje minimos trejų metų studijos prasidėjo iki 1994 m. gruodžio 31 d.
9. Lietuvos Respublikos kompetentinga institucija pripažįsta gydytojų odontologų formalios kvalifikacijos įrodymus pagal šio įstatymo 18 straipsnį, jeigu asmuo studijas pradėjo iki 2016 m. sausio 18 d.
>>> 10. Lietuvos Respublikos kompetentinga institucija pripažįsta gydytojo formalios kvalifikacijos įrodymą, išduotą Ispanijoje specialistams, kurie pradėjo universitetines medicinos studijas nuo 1986 m. sausio 1 d. iki 1997 m. gruodžio 31 d., jeigu kartu pateikiamas Ispanijos kompetentingų institucijų išduotas pažymėjimas.
11. Šio straipsnio 10 dalyje nurodytas pažymėjimas patvirtina, kad įvykdytos šios sąlygos:
1) asmuo sėkmingai užbaigė ne trumpesnes kaip trejų metų studijas ir Ispanijos kompetentingos institucijos išduotu pažymėjimu pripažino, kad jos lygiavertės šio įstatymo 32 straipsnyje nurodytam rengimui;
2) asmuo veiksmingai, teisėtai ir iš esmės užsiėmė Ispanijoje šio įstatymo 34 straipsnyje nurodyta veikla ne trumpiau kaip trejus metus iš eilės per penkerius metus iki pažymėjimo išdavimo;
3) asmuo gali užsiimti šio įstatymo 34 straipsnyje nurodyta veikla arba jis veiksmingai, teisėtai ir iš esmės užsiima ja tokiomis pačiomis sąlygomis kaip ir šio įstatymo 3 priedo 3.3.2 papunktyje Ispanijai išvardytų formalios kvalifikacijos įrodymų turėtojai.
PENKTASIS SKIRSNIS
VETERINARIJOS GYDYTOJAI

### x2902d5abef0
Tool says: a time limit has passed.
Details: terminas 1984-12-31 ankstesnis už priėmimo datą 2008-04-03 | limit: 1984-12-31, adopted: 2008-04-03
Adopted / register number of the citing law: Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas

### x1be78cf0158
Tool says: a time limit has passed.
Details: terminas 1994-12-31 ankstesnis už priėmimo datą 2008-04-03 | limit: 1994-12-31, adopted: 2008-04-03
Adopted / register number of the citing law: Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas

### xc696fa8c7c1
Tool says: a time limit has passed.
Details: terminas 1997-12-31 ankstesnis už priėmimo datą 2008-04-03 | limit: 1997-12-31, adopted: 2008-04-03
Adopted / register number of the citing law: Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas

### x04711db1f4e
Tool says: a time limit has passed.
Details: terminas 2004-05-01 ankstesnis už priėmimo datą 2008-04-03 | limit: 2004-05-01, adopted: 2008-04-03
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS REGLAMENTUOJAMŲ PROFESINIŲ KVALIFIKACIJŲ PRIPAŽINIMO ĮSTATYMAS 2008 m. balandžio 3 d. Nr. X-1478 Vilnius

---

## Lietuvos Respublikos valstybinių pensijų įstatymas
Citing article, whole:
7 straipsnis. Pirmojo laipsnio valstybinių pensijų skyrimo asmenims, ėjusiems Seimo Pirmininko, Ministro Pirmininko, Konstitucinio Teismo pirmininko, Lietuvos Aukščiausiojo Teismo pirmininko pareigas, sąlygos
>>> 1. Seimo Pirmininko, Ministro Pirmininko, Konstitucinio Teismo pirmininko, Lietuvos Aukščiausiojo Teismo pirmininko pareigas bent 2 metus ėjusiems asmenims pirmojo laipsnio valstybinės pensijos skiriamos, kai nutrūksta jų įgaliojimai arba jie atleidžiami iš Seimo Pirmininko, Ministro Pirmininko, Konstitucinio Teismo pirmininko ar Lietuvos Aukščiausiojo Teismo pirmininko pareigų.
>>> 2. Pirmojo laipsnio valstybinės pensijos Seimo Pirmininko, Ministro Pirmininko, Konstitucinio Teismo Pirmininko, Lietuvos Aukščiausiojo Teismo pirmininko pareigas ėjusiems asmenims neskiriamos, jeigu jie iš Seimo Pirmininko, Ministro Pirmininko, Konstitucinio Teismo pirmininko ar Lietuvos Aukščiausiojo Teismo pirmininko pareigų atleisti apkaltos tvarka.

### 3ebc3e152838
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos valstybinių pensijų įstatymas

### 66ffcf6746ae
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos valstybinių pensijų įstatymas

---

## Lietuvos Respublikos Konstitucinio Teismo įstatymas
Citing article, whole:
24 straipsnis. Išankstinis medžiagos tyrimas
>>> ¶1 Konstituciniam Teismui svarstyti teikiami klausimai turi būti iš anksto ištirti. Konstitucinio Teismo pirmininkas tai atlikti paveda vienam ar keliems teisėjams, nustatydamas šio darbo terminą.
>>> ¶2 Konstitucinio Teismo pirmininkas parengiamuosius darbus tolygiai paskirsto teisėjams.
¶3 Teisėjas, pradėdamas tirti jam perduotą medžiagą:
1) išsiaiškina, ar nėra šio įstatymo 69 ir 80 straipsniuose nustatytų pagrindų atsisakyti nagrinėti prašymą ar paklausimą;
2) išsiaiškina, ar nėra šio įstatymo 70 ir 81 straipsniuose nustatytų pagrindų sugrąžinti prašymą ar paklausimą pareiškėjui;
3) nustato, kokius klausimus būtina išsiaiškinti iki bylos rengimo posėdžiui;
4) nustato, ar šio įstatymo 67^1 straipsnyje nurodytas prašymas ir (ar) jo priedai atitinka šio įstatymo 67^1 straipsnyje, išskyrus pirmosios dalies 6 ir 7 punktus ir trečiąją dalį, nustatytus reikalavimus.
>>> ¶4 Jeigu teisėjas pradėdamas tirti jam perduotą medžiagą nustato, kad šio įstatymo 67^1 straipsnyje nurodytas prašymas ir (ar) jo priedai neatitinka šio įstatymo 67^1 straipsnyje, išskyrus pirmosios dalies 6 ir 7 punktus ir trečiąją dalį, nustatytų reikalavimų, jis surašo pažymą Konstitucinio Teismo pirmininkui, kurioje siūlo nustatyti pakankamą, bet ne trumpesnį kaip 7 dienų ir ne ilgesnį kaip 30 dienų terminą trūkumams pašalinti. Spręsdamas šį klausimą, Konstitucinio Teismo pirmininkas priima potvarkį. Pasibaigus Konstitucinio Teismo pirmininko nustatytam terminui šio įstatymo 67^1 straipsnyje nurodyto prašymo ir (ar) jo priedų trūkumams pašalinti, pradėtas išankstinis tyrimas tęsiamas toliau.

### 9e6e78218fa1
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos Konstitucinio Teismo įstatymas

### fad766427291
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos Konstitucinio Teismo įstatymas

### 747c93fe162d
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos Konstitucinio Teismo įstatymas

---

## Lietuvos Respublikos specialiųjų žemės naudojimo sąlygų įstatymas
Citing article, whole:
77 straipsnis. Specialiosios žemės naudojimo sąlygos ornitologiniuose draustiniuose
1. Ornitologiniuose draustiniuose draudžiama:
1) apsodinti mišku miško laukymes ir aikštes;
2) tiesti antžemines elektroninių ryšių tinklų laidines linijas, elektros tinklų oro linijas ir oro kabelių linijas, statyti vėjo elektrines, įrengti automobilių stovėjimo aikšteles;
3) skraidyti orlaiviais su varikliu (varikliais) žemesniame kaip vieno kilometro aukštyje, išskyrus:
a) ekstremaliųjų įvykių ir (ar) avarijų padarinių likvidavimo, žmonių paieškos ir gelbėjimo, nusikalstamų veikų užkardymo ir jas padariusių asmenų nustatymo bei sulaikymo ir karinės jėgos naudojimo taikos metu atvejais;
b) nustatyto užkrėtimo kenksmingaisiais organizmais atvejais;
c) aplinkos ministro nustatyta tvarka nustatytų masinio miško kenkėjų išplitimo židinių naikinimo atvejais;
4) medžioti paukščius, o kitus gyvūnus – nuo balandžio 1 d. iki rugpjūčio 1 d., išskyrus atvejus, kai varninių paukščių ar kitų žalingų gyvūnų gausą reguliuoti numatyta saugomų teritorijų planavimo dokumentuose;
5) žvejoti nuo balandžio l d. iki rugpjūčio l d.;
6) lankytis nuo balandžio 1 d. iki rugpjūčio 1 d., išskyrus atvejus, kai:
a) atliekami žemės ūkio, miškų ūkio darbai, aplinkos ministro nustatyta tvarka suderintuose įveisimo planuose numatyti vandens telkinių įžuvinimo darbai;
>>> b) vykdomi draustinio tvarkymo darbai ir jiems vykdyti yra gautas už ornitologinio draustinio apsaugą atsakingos institucijos pritarimas šio straipsnio [[2 dalyje]] nurodyta tvarka;
c) vykdomi aplinkos tyrimo, aplinkos monitoringo, mokslo tiriamieji darbai ir jiems vykdyti yra gautas už ornitologinio draustinio apsaugą atsakingos institucijos pritarimas šio straipsnio 2 dalyje nurodyta tvarka;
d) vykdoma aplinkos apsaugos valstybinė kontrolė, valstybinė saugomų teritorijų kontrolė;
e) lankomi ir (ar) eksploatuojami šiuose draustiniuose esantys statiniai, taip pat atliekami ekstremaliųjų įvykių ir (ar) avarijų padarinių likvidavimo darbai;
f) nustatytas draudimo lankytis laikotarpis aplinkos ministro įsakymu dėl draustinio geografinės padėties ir (ar) saugomų gyvūnų rūšių ypatybių paankstintas arba pratęstas ne ilgiau kaip 30 dienų;
7) sakinti mišką, neįšalus gruntui vykdyti miškų ūkio darbus, kurių metu pažeidžiama paklotė ir (ar) paviršinis dirvožemio sluoksnis, nuo kovo 1 d. iki rugpjūčio 1 d., išskyrus:
a) miško atkūrimo ir (ar) įveisimo darbus;
b) sanitarinius miško kirtimus atvejais, kai nustatomas užkrėtimas kenksmingaisiais organizmais arba aplinkos ministro nustatyta tvarka masinis miško kenkėjų išplitimas;
c) kai atliekami ekstremaliųjų įvykių ir (ar) avarijų padarinių likvidavimo darbai.
2. Šio straipsnio 1 dalies 6 punkto b ir c papunkčiuose nurodytą veiklą vykdyti draudžiama, aplinkos ministro nustatyta tvarka negavus už ornitologinio draustinio apsaugą atsakingos institucijos pritarimo šiai veiklai. Už ornitologinio draustinio apsaugą atsakinga institucija nepritaria numatomai veiklai, jeigu nurodyti darbai sunaikins ir (ar) sužalos ornitologiniame draustinyje saugomas gamtos vertybes arba neleis jų atkurti, eksponuoti ar tvarkyti.
SEPTYNIOLIKTASIS SKIRSNIS
TERIOLOGINIUOSE, HERPETOLOGINIUOSE IR ENTOMOLOGINIUOSE DRAUSTINIUOSE TAIKOMOS SPECIALIOSIOS ŽEMĖS NAUDOJIMO SĄLYGOS

### 9b777deab970
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 77 str. 1 d. 6 p. siunčia į 77 str. 2 d., o 77 str. 2 d. ( specialiųjų žemės naudojimo sąlygų įstatymas) siunčia atgal į 77 str. 1 d. 6 p.
Reference: „2 dalyje“ at 77 str. 1 d. 6 p.
The other provision (77 str. 2 d.): Šio straipsnio 1 dalies 6 punkto b ir c papunkčiuose nurodytą veiklą vykdyti draudžiama, aplinkos ministro nustatyta tvarka negavus už ornitologinio draustinio apsaugą atsakingos institucijos pritarimo šiai veiklai.
Adopted / register number of the citing law: Lietuvos Respublikos specialiųjų žemės naudojimo sąlygų įstatymas

---

## LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 ST
Citing article, whole:
20 straipsnis. 42 straipsnio pakeitimas
Pakeisti 42 straipsnį ir jį išdėstyti taip:
„42 straipsnis. Įdarbinimas subsidijuojant
1. Įdarbinimas subsidijuojant, kurio tikslas – įdarbinti Užimtumo tarnybos siųstą asmenį arba išlaikyti šio įstatymo 25 straipsnio 11, 12 ir 13 punktuose nurodytų asmenų darbo vietas, negrąžintinai kompensuojant darbdaviui dalį šio asmens darbo užmokesčio išlaidų, taip pat išlaikyti užimtų asmenų, kuriems Lietuvos Respublikos darbo kodekso 47 straipsnio 1 dalies 2 punkte nustatytu atveju paskelbta prastova arba ji nutraukta šio įstatymo 41 straipsnio 11 dalies 1 punkte nustatytu atveju, darbo vietas, organizuojamas siekiant:
1) šio įstatymo 25 straipsnio 2–9 punktuose nurodytiems bedarbiams padėti įsitvirtinti darbo rinkoje;
2) šio įstatymo 25 straipsnio 1 punkte nurodytiems bedarbiams ir šio įstatymo 25 straipsnio 10, 11, 12 ir 13 punktuose nurodytiems asmenims sudaryti specialias sąlygas išlikti darbo rinkoje.
2. Subsidijos darbo užmokesčiui, mokamos darbdaviams įdarbinant šio straipsnio 1 dalies 1 punkte nurodytus asmenis, taip pat išlaikant šio straipsnio 1 dalies 2 punkte nurodytų užimtų asmenų darbo vietas, dydis apskaičiuojamas vadovaujantis šio įstatymo 41 straipsnio 2, 3 ir 4 dalių nuostatomis.
3. Subsidija darbo užmokesčiui mokama:
1) iki 6 mėnesių per nepertraukiamą 18 mėnesių laikotarpį nuo pirmos įdarbinimo subsidijuojant dienos šio įstatymo 41 straipsnio 2 dalyje nustatytu atveju, jeigu darbo sutartis sudaryta su asmenimis, nurodytais šio įstatymo 25 straipsnio 3–9 punktuose, arba jeigu darbo sutartis sudaryta su asmenimis, nurodytais šio įstatymo 25 straipsnio 13 punkte, arba jeigu, nepasibaigus šiam subsidijos darbo užmokesčiui mokėjimo terminui, pasikeitė asmens dalyvumo lygis (iki 2023 m. gruodžio 31 d. – darbingumo lygis) arba neįgalumo lygis – jam nustatytas 45–55 procentų dalyvumo lygis (iki 2023 m. gruodžio 31 d. – 45–55 procentų darbingumo lygis) arba lengvo neįgalumo lygis (iki 2023 m. gruodžio 31 d. – lengvas neįgalumo lygis). Į nurodytą subsidijos mokėjimo terminą neįskaičiuojamas laikotarpis, kai subsidija darbo užmokesčiui buvo mokama šio įstatymo 41 straipsnio 3 dalyje nustatytu atveju;
2) iki 36 mėnesių per nepertraukiamą 48 mėnesių laikotarpį nuo pirmos įdarbinimo subsidijuojant dienos šio įstatymo 41 straipsnio 2 dalyje nustatytu atveju, jeigu darbo sutartis sudaryta su asmenimis, nurodytais šio įstatymo 25 straipsnio 2 punkte, arba jeigu darbo sutartis sudaryta su asmenimis, nurodytais šio įstatymo 25 straipsnio 12 punkte, arba jeigu, nepasibaigus šiam subsidijos darbo užmokesčiui mokėjimo terminui, pasikeitė asmens dalyvumo lygis (iki 2023 m. gruodžio 31 d. – darbingumo lygis) arba neįgalumo lygis – jam nustatytas 30–40 procentų dalyvumo lygis (iki 2023 m. gruodžio 31 d. – 30–40 procentų darbingumo lygis) arba vidutinio neįgalumo lygis (iki 2023 m. gruodžio 31 d. – vidutinis neįgalumo lygis). Į nurodytą subsidijos mokėjimo terminą neįskaičiuojamas laikotarpis, kai subsidija darbo užmokesčiui buvo mokama šio įstatymo 41 straipsnio 3 dalyje nustatytu atveju;
>>> 3) neterminuotai per visą darbo laikotarpį, jeigu šio įstatymo 41 straipsnio 2 dalyje nustatytu atveju įdarbinami asmenys, nurodyti šio įstatymo 25 straipsnio 1 punkte, arba jeigu darbo sutartis sudaryta su asmenimis, nurodytais šio įstatymo 25 straipsnio 11 punkte, arba jeigu subsidijos darbo užmokesčiui mokėjimo laikotarpiu pasikeitė asmens dalyvumo lygis (iki 2023 m. gruodžio 31 d. – darbingumo lygis) arba neįgalumo lygis – jam nustatytas iki 25 procentų dalyvumo lygis (iki 2023 m. gruodžio 31 d. – 0–25 procentų darbingumo lygis) arba sunkaus neįgalumo lygis (iki 2023 m. gruodžio 31 d. – sunkus neįgalumo lygis);
4) už laikotarpį, kurį Lietuvos Respublikos Vyriausybė buvo paskelbusi ekstremaliąją situaciją ir karantiną šio įstatymo 41 straipsnio 3 dalyje nustatytu atveju.“

### x280b68cfc6d
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-05-16 | limit: 2023-12-31, adopted: 2024-05-16
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 STRAIPSNIŲ, IV SKYRIAUS PAKEITIMO IR ĮSTAT

---

## Lietuvos Respublikos nepilnamečių apsaugos nuo neigiamo viešosios informacijos poveikio įstatymas
Citing article, whole:
9 straipsnis. Institucijos, atsakingos už šio įstatymo nuostatų įgyvendinimą
1. Šio įstatymo nuostatų įgyvendinimo priežiūrą atlieka Inspektorius.
2. Inspektorius:
1) prižiūri, kaip įgyvendinamos šio įstatymo nuostatos, nagrinėja skundus (pareiškimus) dėl šio įstatymo nuostatų pažeidimų;
2) siekdamas užtikrinti šio įstatymo nuostatų įgyvendinimą, bendradarbiauja su valstybės ir savivaldybių institucijomis ir įstaigomis, nevyriausybinėmis ir kitomis organizacijomis;
3) viešosios informacijos rengėjų, skleidėjų, jų dalyvių, žurnalistų ir kitų suinteresuotų asmenų prašymu per 10 darbo dienų nuo prašymo gavimo dienos teikia jiems rekomendacijas dėl konkrečios jų ketinamos rengti ir (ar) skleisti viešosios informacijos priskyrimo neigiamą poveikį nepilnamečiams darančios informacijos kategorijai, jos žymėjimo ir skleidimo apribojimų;
4) kartu su Lietuvos radijo ir televizijos komisija parengia ir viešai skelbia šio įstatymo 4, 5 ir 6 straipsniuose pateiktų kriterijų ir šio įstatymo 7 straipsnyje nustatytų ribojimų taikymo rekomendacinio pobūdžio gaires;
5) ne rečiau kaip kartą per metus rengia ir viešai skelbia Inspektoriaus, kitų už šio įstatymo nuostatų įgyvendinimo priežiūrą atsakingų institucijų veiklos ir teismų praktikos taikant šį įstatymą apibendrinimus;
6) rengia ir teikia atsakingoms institucijoms teisės aktų, susijusių su šio įstatymo nuostatų įgyvendinimu, projektus.
3. Inspektorius, atlikdamas šio straipsnio 2 dalyje nurodytas funkcijas, turi teisę priimti sprendimą:
1) įspėti viešosios informacijos rengėjus, skleidėjus ir kitus už visuomenės informavimo priemonių turinį atsakingus asmenis dėl šio įstatymo pažeidimų ir reikalauti laikytis šio įstatymo ir su juo susijusių kitų teisės aktų nuostatų;
2) viešai paskelbti, kad konkretūs viešosios informacijos rengėjai, skleidėjai ar kiti už visuomenės informavimo priemonių turinį atsakingi asmenys nesilaiko šio įstatymo nuostatų;
3) Lietuvos Respublikos administracinių nusižengimų kodekso nustatytais atvejais pradėti administracinio nusižengimo teiseną, nagrinėti administracinių nusižengimų bylas ir skirti administracines nuobaudas už šio įstatymo pažeidimus;
4) kreiptis į atitinkamas institucijas, kad jos pagal savo kompetenciją šio įstatymo pažeidėjams taikytų atsakomybės priemones;
5) esant nusikalstamos veikos, susijusios su šio įstatymo nuostatomis, požymių, kreiptis į teisėsaugos institucijas, kad būtų pradėtas ikiteisminis tyrimas;
6) nemokamai gauti iš viešosios informacijos rengėjų, skleidėjų, valstybės ir savivaldybių institucijų bei įstaigų, už šio įstatymo nuostatų įgyvendinimo priežiūrą atsakingų institucijų informaciją, būtiną Inspektoriaus funkcijoms atlikti, taip pat naudotis Lietuvos radijo ir televizijos komisijos informacijos stebėsenos (monitoringo) duomenimis.
4. Inspektoriaus sprendimai priimami, skelbiami ir skundžiami Visuomenės informavimo įstatymo nustatyta tvarka.
5. Į Inspektorių su skundu (pareiškimu) dėl šio įstatymo pažeidimų gali kreiptis visi suinteresuoti asmenys.
>>> 6. Prie Inspektoriaus veikia nepriekaištingos reputacijos, specialių žinių turinčių ekspertų grupė (iki 9 asmenų). Ji vertina viešosios informacijos poveikį nepilnamečiams ir teikia savo išvadas Inspektoriui. Ekspertus skiria Inspektorius, atsižvelgdamas į institucijų, išvardytų šio straipsnio 7 dalyje, siūlymus. Ekspertų grupė veikia rotacijos principu pagal Inspektoriaus patvirtintą veiklos reglamentą. Ekspertų veikla finansuojama iš Žurnalistų etikos inspektoriaus tarnybai skirtų valstybės biudžeto asignavimų.
7. Už šio įstatymo nuostatų įgyvendinimo priežiūrą pagal savo kompetenciją taip pat yra atsakingi:
1) Lietuvos nacionalinio radijo ir televizijos taryba;
2) Lietuvos radijo ir televizijos komisija;
3) Kultūros ministerija;
4) Visuomenės informavimo etikos komisija;
5) Vaiko teisių apsaugos kontrolieriaus įstaiga;
6) savivaldybių vykdomosios institucijos;
7) Ryšių reguliavimo tarnyba;
8) Policijos departamentas prie Vidaus reikalų ministerijos.
8. Šio straipsnio 7 dalyje išvardytos institucijos gali kreiptis į Inspektorių dėl viešosios informacijos priskyrimo kategorijai informacijos, kuri daro neigiamą poveikį nepilnamečių vystymuisi, bendradarbiauti, keistis informacija ir pagal savo kompetenciją taikyti atsakomybę šio įstatymo nuostatų nesilaikantiems asmenims.

### 794bf9902f59
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Žurnalistų etikos inspektorius“, kuri paskutinį teisės aktą registre priėmė 2013-12-18
Register: „Žurnalistų etikos inspektorius“ adopted 169 acts, the first 2001-03-07, the last 2013-12-18.
Adopted / register number of the citing law: Lietuvos Respublikos nepilnamečių apsaugos nuo neigiamo viešosios informacijos poveikio įstatymas

---

## Lietuvos Respublikos kriptoturto rinkų įstatymas
Citing article, long: the part in question whole, the rest shortened:
17 straipsnis. Laikinasis administratorius
1. Priežiūros institucija turi teisę su turtu susietų žetonų emitentui ar kriptoturto paslaugų teikėjui paskirti vieną ar daugiau laikinųjų administratorių. Laikinuoju ad […]
2. Laikinuoju administratoriumi skiriamam fiziniam asmeniui ar juridinio asmens vadovui mutatis mutandis taikomi šio įstatymo 4 straipsnio 3 dalyje nustatyti nepriekaišti […]
3. Laikinojo administratoriaus veiklos sąlygos, funkcijos ir jų apribojimai nustatomi laikinojo administravimo paslaugų sutartyje, sudarytoje tarp priežiūros institucijos […]
4. Laikinasis administratorius neatsako už žalą, atsiradusią dėl veiksmų, atliktų vadovaujantis priežiūros institucijos duotais nurodymais. Tokiu atveju už padarytą žalą, […]
5. Laikinasis administratorius savo nuožiūra turi teisę pasitelkti paslaugų teikėjų (įskaitant teisės, apskaitos, audito, valdymo, informacinių technologijų konsultantus) […]
6. Priežiūros institucija, priimdama sprendimą skirti laikinąjį administratorių, gali nustatyti, kad:
1) laikinai sustabdomi su turtu susietų žetonų emitento ar kriptoturto paslaugų teikėjo vadovų įgaliojimai ir juos laikinai perima paskirtas laikinasis administratorius.  […]
2) su turtu susietų žetonų emitento ar kriptoturto paslaugų teikėjo vadovų įgaliojimai nėra sustabdomi, o paskirtas laikinasis administratorius laikinai veikia kartu su š […]
7. Priežiūros institucija sprendime dėl laikinojo administratoriaus paskyrimo turi nustatyti laikinojo administratoriaus paskyrimo terminą, įgaliojimus, funkcijas ir veik […]
8. Jeigu laikinasis administratorius skiriamas pagal šio straipsnio 6 dalies 1 punktą, jam gali būti suteikiami kai kurie arba visi Lietuvos Respublikos akcinių bendrovių […]
>>> 9. Jeigu laikinasis administratorius skiriamas pagal šio straipsnio 6 dalies 2 punktą, priežiūros institucija sprendime dėl laikinojo administratoriaus paskyrimo turi nurodyti, kokiems sprendimams priimti ir kokių veiksmų imdamiesi su turtu susietų žetonų emitento ar kriptoturto paslaugų teikėjo vadovai turi gauti laikinojo administratoriaus pritarimą. Laikinasis administratorius nesutinka su su turtu susietų žetonų emitento ar kriptoturto paslaugų teikėjo vadovų sprendimais, jeigu jis motyvuotai pagrindžia, kad tokie sprendimai prieštarauja patikimą ir riziką ribojančią su turtu susietų žetonų emitento ar kriptoturto paslaugų teikėjo veiklą reglamentuojantiems teisės aktams ar dėl kitų priežasčių kelia grėsmę su turtu susietų žetonų emitento ar kriptoturto paslaugų teikėjo veiklos stabilumui ir patikimumui arba su turtu susietų žetonų turėtojų ar kriptoturto paslaugų teikėjo klientų interesams.
10. Laikinasis administratorius skiriamas ne ilgesniam negu vienų metų laikotarpiui. Išimtiniais atvejais, kai nustatoma, kad laikinojo administratoriaus skyrimo priežast […]
11. Priežiūros institucija, atsižvelgdama į šio straipsnio nuostatas, bet kuriuo metu gali pakeisti sprendimo dėl laikinojo administratoriaus paskyrimo nuostatas, taip pa […]
12. Priežiūros institucija apie pagal šio straipsnio 6 dalies 1 punktą priimtą sprendimą dėl laikinojo administratoriaus paskyrimo arba jo atšaukimo ne vėliau kaip kitą d […]
13. Laikinasis administratorius gali sušaukti su turtu susietų žetonų emitento ar kriptoturto paslaugų teikėjo visuotinį akcininkų susirinkimą ir nustatyti tokio susirink […]
14. Priežiūros institucija gali reikalauti, kad laikinasis administratorius priežiūros institucijos nustatytais terminais jai teiktų informaciją apie su turtu susietų žet […]
15. Laikinasis administratorius privalo savo funkcijas atlikti apdairiai ir sąžiningai. Laikinasis administratorius negali jam suteiktų teisių panaudoti savo asmeniniams  […]

### 6a779e6c07af
Tool says: the same word twice.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos kriptoturto rinkų įstatymas

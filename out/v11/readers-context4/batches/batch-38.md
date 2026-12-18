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

## Lietuvos Respublikos elektroninių ryšių įstatymas
Citing article, long: the part in question whole, the rest shortened:
16 straipsnis. Elektroninių ryšių rinkos tyrimas
1. Elektroninių ryšių rinkos tyrimą atlieka Ryšių reguliavimo tarnyba. Ryšių reguliavimo tarnybos atliekamo elektroninių ryšių rinkos tyrimo tikslas – siekti, kad elektro […]
2. Elektroninių ryšių rinkos tyrimo procedūrą sudaro šie etapai:
1) atitinkamos rinkos (produktų (paslaugų) ir geografinės), kurios charakteristikos gali pateisinti įpareigojimų, nurodytų šio įstatymo 17 straipsnyje, taikymą, apibrėžim […]
2) tyrimas, ar konkurencija atitinkamoje rinkoje yra veiksminga, ir, jeigu konkurencija nėra veiksminga, didelę įtaką atitinkamoje rinkoje turinčių ūkio subjektų įvardiji […]
3) šio įstatymo 17 straipsnyje nurodytų įpareigojimų nustatymas, pakeitimas ir (arba) panaikinimas didelę įtaką atitinkamoje rinkoje turintiems ūkio subjektams.
3. Ryšių reguliavimo tarnyba atlieka elektroninių ryšių rinkos tyrimą Europos Komisijai priėmus rekomendaciją, nustatančią atitinkamas produktų ir paslaugų rinkas, arba s […]
4. Ryšių reguliavimo tarnyba taip pat turi teisę atlikti elektroninių ryšių rinkos tyrimą:
1) suinteresuotų ūkio subjektų prašymu;
2) valstybės ar savivaldybių institucijų prašymu;
3) savo iniciatyva.
5. Elektroninių ryšių rinkos tyrimas pradedamas Ryšių reguliavimo tarnybos sprendimu. Ryšių reguliavimo tarnyba turi teisę atlikti ne visą elektroninių ryšių rinkos tyrim […]
6. Ryšių reguliavimo tarnyba, tirdama elektroninių ryšių rinkas, vadovaujasi Lietuvos Respublikos teisės aktais, Europos Sąjungos teise ir atsižvelgia į Europos Komisijos […]
7. Ryšių reguliavimo tarnyba, atlikdama elektroninių ryšių rinkos tyrimą, turi teisę konsultuotis su Konkurencijos taryba. Ryšių reguliavimo tarnyba privalo gauti Konkure […]
8. Jeigu elektroninių ryšių rinkos tyrimas atliekamas Europos Komisijai priėmus sprendimą, apibrėžiantį Europos Sąjungos rinką, Ryšių reguliavimo tarnyba atlieka elektron […]
9. Ryšių reguliavimo tarnyba privalo atlikti atitinkamos rinkos tyrimą ne rečiau kaip vieną kartą per 5 metus nuo ankstesnio galutinio sprendimo dėl šios rinkos tyrimo re […]
10. Jeigu Ryšių reguliavimo tarnyba nustato, kad nepabaigs atitinkamos rinkos tyrimo ir tuo neužtikrins šio straipsnio 9 dalyje nurodyto atitinkamos rinkos tyrimo atlikim […]
11. Ryšių reguliavimo tarnyba elektroninių ryšių rinkos tyrimo procedūrą atlieka per 4 mėnesius nuo sprendimo pradėti elektroninių ryšių rinkos tyrimą priėmimo dienos, ne […]
12. Ryšių reguliavimo tarnyba, prieš priimdama sprendimą, kuriuo būtų apibrėžta atitinkama produktų ar paslaugų rinka arba nustatyti, arba nenustatyti ūkio subjektai, tur […]
13. Jeigu šio straipsnio 12 dalyje nurodytu sprendimo projektu siekiama apibrėžti atitinkamą rinką kitaip, negu ji apibrėžta šio straipsnio 3 dalyje nurodytoje Europos Ko […]
14. Jeigu šio straipsnio 12 dalyje nurodytu sprendimo projektu siekiama nustatyti, pakeisti ir (arba) panaikinti vieną ar kelis šio įstatymo 17 straipsnyje nurodytus įpar […]
15. Jeigu Ryšių reguliavimo tarnyba pakeičia savo sprendimo projektą arba palieka jį nepakeistą, ji negali priimti galutinio sprendimo dar vieną mėnesį nuo šio straipsnio […]
16. Ryšių reguliavimo tarnyba galutinį sprendimą šio straipsnio 14 dalyje nurodytu atveju priima per vieną mėnesį nuo šio straipsnio 15 dalyje nurodyto vieno mėnesio term […]
17. Ryšių reguliavimo tarnyba, priimdama galutinį sprendimą, įvertina gautas Europos Komisijos, Europos elektroninių ryšių reguliuotojų institucijos ir Europos Sąjungos v […]
18. Ryšių reguliavimo tarnyba, kai, siekiant užtikrinti konkurenciją ir apsaugoti paslaugų gavėjų interesus, yra būtina imtis skubių veiksmų, turi teisę, nedelsdama ir ne […]
19. Atitinkamų rinkų, kuriose nustatyti didelę įtaką turintys ūkio subjektai, sąrašą ir didelę įtaką šiose rinkose turinčių ūkio subjektų sąrašą bei jiems nustatytus įpar […]
>>> 20. Atlikdama rinkos tyrimą, kurio metu sprendžia, ar ūkio subjektas turi didelę įtaką atitinkamoje rinkoje, ir nustato įpareigojimus didelę įtaką atitinkamoje rinkoje turintiems ūkio subjektams, Ryšių reguliavimo tarnyba atsižvelgia į atitinkamas tarptautinių sutarčių ir (arba) susitarimų nuostatas ir pagal kompetenciją užtikrina šių sutarčių ir (arba) susitarimų laikymąsi ir įgyvendinimą Lietuvos Respublikoje. Ryšių reguliavimo tarnyba, siekdama įgyvendinti tarptautines sutartis ir (arba) susitarimus ir užtikrinti jų laikymąsi, turi teisę, pasikonsultavusi su Europos Komisija, mutatis mutandis taikydama šio straipsnio 14–18 dalyse nustatytą tvarką ir sąlygas, nustatyti, pakeisti ar panaikinti šio įstatymo [[17 straipsnyje]] nustatytus įpareigojimus ūkio subjektams, neturintiems didelės įtakos atitinkamoje rinkoje.
21. Jeigu Ryšių reguliavimo tarnyba, vertindama pokyčių, įskaitant naujus bendro investavimo susitarimus, atitinkamose rinkose galimą poveikį konkurencijos elektroninių r […]

### 4e506e1d1cfa
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 16 str. 20 d. siunčia į 17 str., o 17 str. 12 d. ( elektroninių ryšių įstatymas) siunčia atgal į 16 str.
Reference: „17 straipsnyje“ at 16 str. 20 d.
The other provision (17 str. 12 d.): Ryšių reguliavimo tarnyba, nustačiusi, kad ūkio subjektas, turintis didelę įtaką atitinkamoje didmeninėje rinkoje, nebeatitinka šio straipsnio 9 dalyje nurodytų kriterijų, peržiūri tokiam ūkio subjektui pagal šio straipsnio 10 dalį nustatytus įpareigojimus šio įstatymo 16 straipsnyje ir šiame straipsnyje nustatyta tvarka ir sąlygomis ir turi teisę nustatyti šio straipsnio 4 dalyje bei šio įstatymo 18–22 ir 24straipsniuose nurodytus įpareigojimus.
Adopted / register number of the citing law: Lietuvos Respublikos elektroninių ryšių įstatymas

---

## Lietuvos Respublikos laisvės gynėjo teisinio statuso įstatymas
Citing article, whole:
>>> iki 1991 m. sausio 13 d. Lietuvos Respublikos valstybės gynyba rėmėsi individualiu gynybos principu, kai, nesant valstybės gynimo tarybos ar atitinkamos institucijos, nesant nuostatų dėl karo padėties ar mobilizacijos paskelbimo, piliečiai įvairiomis nesmurtinio pasipriešinimo formomis priešinosi agresyviems SSRS ekonominiams ir kariniams veiksmams;

### xba92698da32
Tool says: a time limit has passed.
Details: terminas 1991-01-13 ankstesnis už priėmimo datą 2021-06-10 | limit: 1991-01-13, adopted: 2021-06-10
Adopted / register number of the citing law: Lietuvos Respublikos laisvės gynėjo teisinio statuso įstatymas

---

## Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą
Citing article, whole:


### 8659f24cec3f
Tool says: a number is skipped.
Details: 
Adopted / register number of the citing law: Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą

---

## LIETUVOS RESPUBLIKOS VYRIAUSIOSIOS TARNYBINĖS ETIKOS KOMISIJOS ĮSTATYMO NR. X-1666 5, 6, 12, 13, 15, 16, 18, 20, 23, 24^1 IR 25 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, whole:
12 straipsnis. Įstatymo įsigaliojimas ir taikymas
1. Šio įstatymo 2 straipsnis ir 4 straipsnio 5 dalis įsigalioja 2024 m. sausio 1 d.
2. Iki šio įstatymo įsigaliojimo dienos VTEK pradėti tyrimai baigiami pagal iki šio įstatymo įsigaliojimo dienos galiojusį teisinį reguliavimą.
3. 2024 m. sausio 1 d. įsigalioja tokia šio įstatymo 5 straipsnyje išdėstyto Lietuvos Respublikos Vyriausiosios tarnybinės etikos komisijos įstatymo 15 straipsnio 2 dalies redakcija:
>>> „2. VTEK nariui, kurio kadencija pasibaigia (jeigu jis nepaskiriamas antrai kadencijai) arba įgaliojimai nutrūksta šio įstatymo 14 straipsnio 1 dalies 3 punkte nustatytu pagrindu, išmokama trijų mėnesių jo vidutinio darbo užmokesčio dydžio išeitinė išmoka. VTEK nariui mirus jo šeimos nariams (sutuoktiniui, partneriui, sugyventiniui, jeigu jis nurodytas VTEK nario privačių interesų deklaracijoje, nepilnamečiams vaikams (įvaikiams), iki jiems sukaks 18 metų, taip pat vaikams (įvaikiams), jeigu jie mokosi pagal bendrojo ugdymo programą, pagal formaliojo profesinio mokymo programą pirmajai kvalifikacijai įgyti ar studijuoja aukštojoje mokykloje pagal nuolatinės studijų formos programą (įskaitant ir akademinių atostogų laikotarpį), iki jiems sukaks 24 metai, mirusiojo vaikams (įvaikiams), vyresniems kaip 18 metų, jeigu jie yra asmenys su negalia (iki 2023 m. gruodžio 31 d. pripažinti neįgaliaisiais ar iki 2005 m. liepos 1 d. – invalidais) iki 18 metų, mirusiojo vaikams, gimusiems po jo mirties, tėvui (įtėviui), motinai (įmotei)) išmokama lygiomis dalimis VTEK nario trijų mėnesių vidutinio darbo užmokesčio dydžio kompensacija.“
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
Respublikos Prezidentas Gitanas Nausėda
part_77d87c66e30d4738a7c41005113a7a04_end

### x1db1e0fb006
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2023-09-19 | limit: 2005-07-01, adopted: 2023-09-19
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VYRIAUSIOSIOS TARNYBINĖS ETIKOS KOMISIJOS ĮSTATYMO NR. X-1666 5, 6, 12, 13, 15, 16, 18, 20, 23, 24^1 IR 25 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 ST
Citing article, whole:
23 straipsnis. 45 straipsnio pakeitimas
¶1 Pakeisti 45 straipsnio 2 punktą ir jį išdėstyti taip:
>>> ¶2 „2) darbingo amžiaus užimtų asmenų, kuriems nustatytas iki 25 procentų dalyvumo lygis (iki 2023 m. gruodžio 31 d. – 0–25 procentų darbingumo lygis) ar sunkaus neįgalumo lygis (iki 2023 m. gruodžio 31 d. – sunkus neįgalumo lygis) arba 30–40 procentų dalyvumo lygis (iki 2023 m. gruodžio 31 d. – 30–40 procentų darbingumo lygis) ar vidutinio neįgalumo lygis (iki 2023 m. gruodžio 31 d. – vidutinis neįgalumo lygis), išlikimui darbo rinkoje remti.“

### xc00ded47d19
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-05-16 | limit: 2023-12-31, adopted: 2024-05-16
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 STRAIPSNIŲ, IV SKYRIAUS PAKEITIMO IR ĮSTAT

### x99a427db75f
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-05-16 | limit: 2023-12-31, adopted: 2024-05-16
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 STRAIPSNIŲ, IV SKYRIAUS PAKEITIMO IR ĮSTAT

### xa1cd43f0fa5
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-05-16 | limit: 2023-12-31, adopted: 2024-05-16
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 STRAIPSNIŲ, IV SKYRIAUS PAKEITIMO IR ĮSTAT

### x0fd99914985
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-05-16 | limit: 2023-12-31, adopted: 2024-05-16
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 STRAIPSNIŲ, IV SKYRIAUS PAKEITIMO IR ĮSTAT

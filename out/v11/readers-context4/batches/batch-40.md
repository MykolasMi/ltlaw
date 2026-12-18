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

## Lietuvos Respublikos Konstitucinio Teismo įstatymas
Citing article, whole:
13 straipsnis. Konstitucinio Teismo pirmininkas
>>> ¶1 Konstitucinio Teismo pirmininkas greta teisėjo pareigų:
1) vadovauja Konstitucinio Teismo darbui;
2) vadovauja klausimų, teikiamų svarstyti Konstituciniam Teismui, rengimui;
3) šaukia Konstitucinio Teismo posėdžius ir jiems pirmininkauja;
4) siūlo Konstituciniam Teismui svarstytinus klausimus;
5) paskirsto darbus Konstitucinio Teismo teisėjams;
6) teikia Konstituciniam Teismui tvirtinti jo kanceliarijos struktūrą, tvirtina Konstitucinio Teismo kanclerio pareigybės aprašymą;
7) leidžia įsakymus ir potvarkius;
8) vykdo kitus šio įstatymo nustatytus įgaliojimus.
¶2 Įsakymai leidžiami sprendžiant Konstitucinio Teismo kanceliarijos darbo ir kitus vidaus klausimus, o potvarkiais pirmininkas realizuoja jam suteiktas procesines teises.

### af588158ad7f
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos Konstitucinio Teismo įstatymas

---

## Lietuvos Respublikos Prezidento įstatymas
Citing article, whole:
5 straipsnis. Respublikos Prezidento priesaikos priėmimo tvarka
1. Respublikos Prezidentas prisiekia Lietuvos Respublikos Seimo rūmuose, Seimo posėdyje.
>>> 2. Respublikos Prezidentas prisiekia stovėdamas priešais priesaiką priimantį Konstitucinio Teismo pirmininką, o kai jo nėra, – vieną iš Konstitucinio Teismo teisėjų ir skaitydamas priesaikos tekstą padėjęs ranką ant Lietuvos Respublikos Konstitucijos.
>>> 3. Baigęs skaityti priesaiką, Respublikos Prezidentas pasirašo priesaikos aktą. Po to Respublikos Prezidento priesaikos aktą pasirašo Konstitucinio Teismo pirmininkas, o kai jo nėra, – vienas iš Konstitucinio Teismo teisėjų, kuris priėmė priesaiką. Respublikos Prezidento priesaikos aktas įteikiamas Seimo Pirmininkui ir saugomas Seimo kanceliarijoje.
4. Respublikos Prezidento priesaikos tekstas netaisomas ir nekeičiamas. Šios nuostatos nesilaikymas, kaip ir atsisakymas prisiekti Seimo posėdyje, pasirašyti priesaikos aktą arba pasirašymas su išlygomis reiškia, kad Respublikos Prezidentas neprisiekė ir todėl negali eiti savo pareigų.
5. Kai Respublikos Prezidento priesaikos aktas pasirašytas, giedamas valstybės himnas.
6. Respublikos Prezidento priesaikos priėmimo ceremoniją tiesiogiai transliuoja Lietuvos nacionalinis radijas ir televizija.
7. Respublikos Prezidento priesaikos priėmimo ceremonijoje kviečiami dalyvauti Lietuvos Respublikos Aukščiausiosios Tarybos – Atkuriamojo Seimo deputatai 1990 m. kovo 11 d. Akto „Dėl Lietuvos nepriklausomos valstybės atstatymo“ signatarai, Lietuvos Respublikos Vyriausybės nariai, Lietuvoje akredituoti užsienio valstybių diplomatai, tradicinių ir kitų valstybės pripažintų religinių bendruomenių ir bendrijų aukščiausieji hierarchai, politinių partijų ir politinių organizacijų, asociacijų atstovai.
TREČIASIS SKIRSNIS
RESPUBLIKOS PREZIDENTO PAREIGŲ VYKDYMAS

### 054073c654cf
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos Prezidento įstatymas

### c99e61b1d0e2
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos Prezidento įstatymas

---

## Lietuvos Respublikos 2010 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas
Citing article, whole:
6 straipsnis. Valstybės biudžeto asignavimų perskirstymas, asmeniui keičiant studijų programą
1. Nustatyti, kad, asmeniui, kurio studijos yra valstybės finansuojamos, keičiant studijų programą Lietuvos Respublikos mokslo ir studijų įstatymo ir kitų teisės aktų nustatyta tvarka, aukštosioms mokykloms sutarus Finansų ministerija perskirsto aukštųjų mokyklų tarpusavyje suderintas valstybės biudžeto asignavimų sumas tarp valstybės biudžeto asignavimų valdytojų:
1) valstybinių universitetų, kai asmuo pereina iš vieno valstybinio universiteto į kitą;
>>> 2) valstybinių universitetų ir Švietimo ir mokslo ministerijos, kai asmuo pereina iš valstybinio universiteto į nevalstybinę aukštąją mokyklą ar atvirkščiai.
>>> 2. Tais atvejais, kai asmuo pereina iš vienos kolegijos į kitą arba iš vienos nevalstybinės aukštosios mokyklos į kitą, aukštųjų mokyklų tarpusavyje suderintas valstybės biudžeto asignavimų sumas tarp aukštųjų mokyklų perskirsto Švietimo ir mokslo ministerija.

### a8a1331535df
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2010 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

### e0fe607e7c78
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2010 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

---

## Lietuvos Respublikos Lietuvos banko įstatymas
Citing article, long: the part in question whole, the rest shortened:
43 straipsnis. Finansų rinkos priežiūros tikslais gautos informacijos apsauga
1. Informacijai, kurią Lietuvos bankas gauna finansų rinkos priežiūros tikslais, apsaugoti taikomos šio straipsnio ir šio įstatymo 19 straipsnio nuostatos.
2. Informacija, gauta finansų rinkos priežiūros tikslais, negali būti skelbiama viešai, kam nors perduodama arba kitokiu būdu padaroma prieinama, išskyrus šiame įstatyme  […]
3. Šio straipsnio 2 dalyje nustatyto reikalavimo privalo laikytis Lietuvos bankas, jo esami arba buvę tarnautojai, Lietuvos banko vardu veikiantys auditoriai ar kiti asme […]
4. Šio straipsnio 2 dalis netaikoma informacijai, kuri jau yra viešai paskelbta ar prieinama arba iš kurios tiesiogiai ar netiesiogiai negalima nustatyti duomenų apie kon […]
5. Lietuvos bankas turi teisę finansų rinkos priežiūros tikslais gautą informaciją, įskaitant ir informaciją, gautą iš užsienio valstybių priežiūros institucijų, naudoti  […]
1) tikrindamas, kaip laikomasi finansų rinką reglamentuojančių teisės aktų reikalavimų;
2) taikydamas poveikio priemones;
3) administracinėse bylose dėl priežiūros institucijos sprendimų;
4) kitose bylose dėl teisinių santykių, kuriuos reguliuoja finansų rinką reglamentuojantys teisės aktai.
6. Lietuvos bankas turi teisę viešai paskelbti savo teisės aktų arba 2010 m. lapkričio 24 d. Europos Parlamento ir Tarybos reglamento (ES) Nr. 1093/2010, kuriuo įsteigiam […]
7. Priežiūros tikslu gauta informacija gali būti perduota:
1) Lietuvos Respublikos baudžiamojo proceso kodekse nustatytais pagrindais, jeigu ji reikalinga ikiteisminiam tyrimui atlikti arba baudžiamajai bylai teisme nagrinėti, ta […]
2) teismui, kai ji reikalinga nagrinėjant bylas dėl prižiūrimo finansų rinkos dalyvio bankroto arba priverstinio likvidavimo;
3) Lietuvos Respublikos Seimo laikinosioms tyrimo komisijoms, veikiančioms pagal Lietuvos Respublikos Seimo laikinųjų tyrimo komisijų įstatymą, jeigu informacija būtina j […]
4) valstybės įmonei „Indėlių ir investicijų draudimas“, kitos Europos Sąjungos valstybės narės ir Europos ekonominės erdvės valstybės narės (toliau kartu šiame straipsnyj […]
5) Europos Komisijai, užsienio valstybių kredito įstaigų ir kitų finansinių paslaugų teikimo veiklos, draudimo veiklos ir finansų rinkų priežiūros institucijoms, jeigu ji […]
6) Europos bankininkystės institucijai, Europos vertybinių popierių ir rinkų institucijai, Europos sisteminės rizikos valdybai, Europos Centriniam Bankui, Europos centrin […]
7) Europos Sąjungos valstybių narių institucijoms, kurioms pavesta vykdyti makroprudencinę politiką, jeigu ši informacija reikalinga jų funkcijoms atlikti;
8) Europos bankininkystės institucijai, kaip numatyta Reglamente (ES) Nr. 1093/2010;
9) Europos vertybinių popierių ir rinkų institucijai, kaip numatyta 2010 m. lapkričio 24 d. Europos Parlamento ir Tarybos reglamente (ES) Nr. 1095/2010, kuriuo įsteigiama […]
10) Europos draudimo ir profesinių pensijų institucijai, kaip nustatyta Lietuvos Respublikos draudimo įstatyme ir 2010 m. lapkričio 24 d. Europos Parlamento ir Tarybos re […]
11) Europos sisteminės rizikos valdybai, kai ši informacija reikšminga jos funkcijoms, vykdomoms pagal 2010 m. lapkričio 24 d. Europos Parlamento ir Tarybos reglamentą (E […]
12) Lietuvos ir kitos Europos Sąjungos valstybės narės asmenims, atsakingiems už prižiūrimų finansų rinkos dalyvių likvidavimo arba bankroto ir kitų panašių procedūrų kon […]
13) centrinėms kredito unijoms, taip pat sutartinėms arba institucinėms užtikrinimo sistemoms, nurodytoms 2013 m. birželio 26 d. Europos Parlamento ir Tarybos reglamento  […]
14) subjektams, vykdantiems prižiūrimų finansų rinkos dalyvių pertvarkymo, reorganizavimo, bankroto, likvidavimo procedūras, jeigu ji būtina jų funkcijoms atlikti;
>>> 15) kritinėmis situacijomis, kaip nustatyta Lietuvos Respublikos bankų įstatymo [[59 straipsnio 10 dalyje]] ir 70^1 straipsnio 5 dalyje, Lietuvos Respublikos finansų ministerijai ir kitų Europos Sąjungos valstybių narių centrinės valdžios institucijoms, dalyvaujančioms rengiant teisės aktus, susijusius su pensijų asociacijų, kredito įstaigų, finansų įstaigų, investicines ir draudimo paslaugas teikiančių bendrovių priežiūra, jeigu ji reikalinga jų funkcijoms atlikti;
16) prižiūrimo finansų rinkos dalyvio arba finansinės grupės, kuriai priklauso prižiūrimas finansų rinkos dalyvis, įmonių auditoriams, taip pat Lietuvos ir kitos Europos  […]
17) Lietuvos ir kitos Europos Sąjungos valstybės narės draudimo arba perdraudimo įmonių, pensijų asociacijų nepriklausomiems aktuarams ir institucijoms, atsakingoms už ši […]
18) kitoms valstybės institucijoms, jeigu ši informacija reikalinga jų funkcijoms atlikti ir jeigu tai būtina dėl finansų rinkos priežiūros, pažeidimų prevencijos arba pr […]
19) Tarptautiniam valiutos fondui ir Pasaulio bankui, jeigu ji reikalinga konkrečioms jų funkcijoms, susijusioms su finansų sektoriaus vertinimo programai parengti atliek […]
20) Tarptautinių atsiskaitymų bankui, jeigu ji reikalinga konkrečioms jo funkcijoms, susijusioms su kiekybiniais poveikio tyrimais, atlikti;
21) Finansinio stabilumo tarybai, jeigu ji reikalinga jos vykdomai priežiūrai atlikti.
22) Europos Sąjungos Kovos su pinigų plovimu ir teroristų finansavimu institucijai, jeigu ji reikalinga Reglamente (ES) 2024/1620 nustatytoms funkcijoms atlikti.
8. Šio straipsnio 7 dalies 3–7, 12, 14, 16–21 punktuose nurodytoms institucijoms priežiūros tikslais gauta informacija gali būti perduodama, jeigu joms taikomi reikalavim […]
9. Pagal šio straipsnio 7 dalies 5 punktą informacija gali būti perduota užsienio valstybės, kuri nėra Europos Sąjungos valstybė narė, priežiūros institucijai, jeigu su j […]
10. Pagal šio straipsnio 7 dalies 19–21 punktus informacija perduodama tik pateikus prašymą, kuriame prašymą teikianti įstaiga nurodo konkrečias užduotis, kurioms atlikti […]
11. Priežiūros tikslais iš užsienio valstybės, kuri yra Europos Sąjungos valstybė narė, finansinių paslaugų teikimo veiklos, draudimo veiklos ir finansų rinkų priežiūros  […]
12. Jeigu priežiūros tikslais gautą informaciją sudaro asmens duomenys, Lietuvos bankas ir kiti asmenys, kuriems ši informacija perduota, juos tvarko asmens duomenų apsau […]
13. Šio straipsnio nuostatos mutatis mutandis taikomos ir informacijai, gautai informavimo ar statistikos tikslais pagal Bankų įstatymo 70 straipsnio 1 ir 2 dalis.

### 2d392f998d10
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 43 str. 7 d. 15 p. siunčia į 59 str. 10 d., o 59 str. 10 d. ( bankų įstatymas) siunčia atgal į 43 str.
Reference: „59 straipsnio 10 dalyje“ at 43 str. 7 d. 15 p.
The other provision (59 str. 10 d.): 1093/2010 18 straipsnyje nurodytą atvejį arba neigiamus pokyčius finansų rinkose, kuri kelia galimą grėsmę rinkos likvidumui ir finansų sistemos stabilumui bet kurioje kitoje Europos Sąjungos valstybėje narėje, kurioje yra licencijuoti finansinei grupei priklausantys subjektai arba kurioje yra įsteigti pagal šio Įstatymo 70^1 straipsnį svarbiais paskelbti filialai, priežiūros institucija, jeigu ji atlieka finansinės grupės jungtinę (konsoliduotą) priežiūrą, iš karto, kai tik praktiškai įmanoma t
Adopted / register number of the citing law: Lietuvos Respublikos Lietuvos banko įstatymas

---

## Lietuvos Respublikos valstybinio socialinio draudimo fondo biudžeto 2014 metų rodiklių patvirtinimo ĮSTATYMAS
Citing article, whole:
7 straipsnis. Įstatymo įsigaliojimas
Šis įstatymas įsigalioja 2014 m. sausio 1 d.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTĖ DALIA GRYBAUSKAITĖ
Lietuvos Respublikos
valstybinio socialinio draudimo
fondo biudžeto 2014 metų rodiklių
patvirtinimo įstatymo
1 priedėlis
LIETUVOS RESPUBLIKOS VALSTYBINIO SOCIALINIO DRAUDIMO FONDO
2014 METŲ BIUDŽETAS
tūkst. Lt
1. Pajamos
9 974 046
1.1. Draudėjų valstybinio socialinio draudimo įmokos
8 795 057
1.2. Apdraustųjų valstybinio socialinio draudimo įmokos
931 973
1.3. Savarankiškai dirbančių asmenų valstybinio socialinio draudimo įmokos
204 021
1.4. Valstybinio savanoriškojo socialinio draudimo įmokos
1 944
1.5. Delspinigiai, palūkanos ir baudos
5 950
1.6. Asignavimai iš Lietuvos Respublikos valstybės biudžeto ir (ar) kitų
valstybės piniginių išteklių
0
1.7. Atgautos į ankstesnių metų išlaidas iškeltos abejotinai atgautinos sumos
0
1.8. Veiklos pajamos ir iš įtraukto į Fondo apskaitą turto gaunamos pajamos
35 101
1.9. Sveikatos draudimo įmokos iš socialinio draudimo pašalpų
0
1.10. Lėšos už Europos Sąjungos institucijų pensijų sistemoje įgytas pensines
teises
0
2. Išlaidos
11 200 180
2.1. Pensijų socialiniam draudimui
8 133 382
2.2. Ligos ir motinystės socialiniam draudimui
1 238 668
2.3. Nedarbo socialiniam draudimui
398 288
2.3.1. Nedarbo draudimo išmokoms
226 800
2.3.2. Užimtumo rėmimo priemonėms
100 000
2.3.3. Užimtumo rėmimo politiką įgyvendinančioms įstaigoms išlaikyti ir
darbo rinkos paslaugoms teikti
71 488
2.4. Nelaimingų atsitikimų darbe ir profesinių ligų socialiniam draudimui
62 549
2.5. Lėšos, pervedamos į Privalomojo sveikatos draudimo fondą
0
2.6. Lėšos, pervedamos į pensijų fondus
454 400
2.7. Neatgautinos ir abejotinai atgautinos sumos
50 000
2.8. Veiklos sąnaudos
862 893
2.8.1. Fondo administravimo įstaigų finansavimo sąnaudos
255 493
2.8.2. Ilgalaikio turto nusidėvėjimas ir amortizacija
22 000
2.8.3. Kitos Fondo veiklos sąnaudos
585 400
3. Einamųjų metų rezultatas
-1 226 134
Lietuvos Respublikos
valstybinio socialinio draudimo
fondo biudžeto 2014 metų rodiklių
patvirtinimo įstatymo
2 priedėlis
LIETUVOS RESPUBLIKOS VALSTYBINIO SOCIALINIO DRAUDIMO FONDO BIUDŽETO 2014 METŲ PINIGŲ SRAUTAI
tūkst. Lt
1. Įprastinė veikla
-1 283 551
1.1. Fondo įprastinė veikla
-1 283 551
1.1.1. Pinigų įplaukos
9 845 429
1.1.1.1. Draudėjų valstybinio socialinio draudimo įmokos
8 681 072
1.1.1.1.1. Pensijų socialiniam draudimui
7 144 228
1.1.1.1.2. Ligos ir motinystės socialiniam draudimui
1 004 632
1.1.1.1.3. Ligos ir motinystės socialiniam draudimui, kai draudžiama
motinystės, tėvystės ir motinystės (tėvystės) pašalpoms
174
1.1.1.1.4. Nedarbo socialiniam draudimui
336 700
1.1.1.1.5. Nelaimingų atsitikimų darbe ir profesinių ligų socialiniam
draudimui
59 075
1.1.1.1.6. Iki 2012 m. gruodžio 31 d. sveikatos draudimui
0
1.1.1.1.7. Pensijų ir nedarbo socialiniam draudimui valstybės lėšomis
132 620
1.1.1.1.7.1. Pensijų socialiniam draudimui valstybės lėšomis
127 403
1.1.1.1.7.2. Nedarbo socialiniam draudimui valstybės lėšomis
5 217
1.1.1.1.8. Nelaimingų atsitikimų darbe ir profesinių ligų socialiniam
draudimui valstybės lėšomis
79
1.1.1.1.9. Pensijų, ligos ir motinystės socialiniam draudimui valstybės
>>> lėšomis, iki 2012 m. gruodžio 31 d. sveikatos draudimui
valstybės lėšomis
3 564
1.1.1.1.9.1. Pensijų socialiniam draudimui valstybės lėšomis
3 156
1.1.1.1.9.2. Ligos ir motinystės socialiniam draudimui valstybės lėšomis
408
1.1.1.1.9.3. Iki 2012 m. gruodžio 31 d. sveikatos draudimui valstybės
lėšomis
0
1.1.1.2. Apdraustųjų valstybinio socialinio draudimo įmokos
919 857
1.1.1.2.1. Pensijų socialiniam draudimui
919 857
1.1.1.2.2. Iki 2012 m. gruodžio 31 d. sveikatos draudimui
0
1.1.1.3. Savarankiškai dirbančių asmenų valstybinio socialinio draudimo
įmokos
201 981
1.1.1.3.1. Pensijos pagrindinės ir papildomos dalių draudimui
188 498
1.1.1.3.2. Ligos ir motinystės socialiniam draudimui, kai draudžiama
motinystės, tėvystės ir motinystės (tėvystės) pašalpoms
13 483
1.1.1.4. Valstybinio savanoriškojo socialinio draudimo įmokos
1 944
1.1.1.5. Delspinigiai, palūkanos ir baudos
5 474
1.1.1.6. Asignavimai iš Lietuvos Respublikos valstybės biudžeto ir (ar)
kitų valstybės piniginių išteklių
0
1.1.1.7. Veiklos pajamos ir iš įtraukto į Fondo apskaitą turto gaunamos
pajamų įplaukos
35 101
1.1.1.8. Iki 2012 m. gruodžio 31 d. įmokų sveikatos draudimui įplaukos
iš socialinio draudimo pašalpų
0
1.1.1.9. Lėšos už Europos Sąjungos institucijų pensijų sistemoje įgytas
pensines teises
0
1.1.2. Pinigų išlaidos
-11 128 980
1.1.2.1. Pensijų socialiniam draudimui
-8 133 382
1.1.2.2. Ligos ir motinystės socialiniam draudimui
-1 238 668
1.1.2.3. Nedarbo socialiniam draudimui
-398 288
1.1.2.3.1. Nedarbo draudimo išmokoms
-266 800
1.1.2.3.2. Užimtumo rėmimo priemonėms
-100 000
1.1.2.3.3. Užimtumo rėmimo politiką įgyvendinančioms įstaigoms
išlaikyti ir darbo rinkos paslaugoms teikti
-71 488
1.1.2.4. Nelaimingų atsitikimų darbe ir profesinių ligų socialiniam
draudimui
-62 549
1.1.2.5. Iki 2012 m. gruodžio 31 d. lėšos, pervedamos į Privalomojo
sveikatos draudimo fondą
0
1.1.2.6. Lėšos, pervedamos į pensijų fondus
-469 600
1.1.2.7. Fondo administravimo įstaigų finansavimas
-255 493
1.1.2.8. Kitos Fondo veiklos sąnaudos
-571 000
1.2. Kita Fondui pavesta veikla
0
1.2.1. Pinigų įplaukos
3 356 322
1.2.1.1. Valstybės biudžeto lėšos, skirtos išmokoms finansuoti
290 201
1.2.1.2. Sveikatos draudimo lėšos
2 917 121
2.1.1.3. Pensijų kaupimo dalyvių mokamos papildomos kaupiamosios
pensijų įmokos
59 000
2.1.1.4. Iš valstybės biudžeto lėšų už pensijų kaupimo dalyvį mokamos
papildomos kaupiamosios pensijų įmokos
90 000
2.1.1.5. Kitos pinigų įplaukos
0
1.2.2. Pinigų išlaidos
-3 356 322
1.2.2.1. Valstybės biudžeto išmokos
-290 201
1.2.2.2. Lėšos, pervedamos į Privalomojo sveikatos draudimo fondą
-2 917 121
1.2.2.3. Pervedamos pensijų kaupimo dalyvių mokamos papildomos
kaupiamosios pensijų įmokos
-59 000
1.2.2.4. Pervedamos iš valstybės biudžeto lėšų už pensijų kaupimo
dalyvį mokamos papildomos kaupiamosios įmokos
-90 000
1.2.2.5. Kitos pinigų išlaidos
0
2. Investicinė veikla
-16 893
2.1. Išlaidos nematerialiajam turtui įsigyti
-9 879
2.2. Įplaukos, gautos pardavus nematerialųjį turtą
0
2.3. Išlaidos ilgalaikiam materialiajam turtui įsigyti
-8 979
2.4. Įplaukos, gautos pardavus ilgalaikį materialųjį turtą
1 965
2.5. Išlaidos akcijoms, obligacijoms, kitiems vertybiniams popieriams
įsigyti
0
2.6. Įplaukos, gautos pardavus akcijas, obligacijas, kitus vertybinius
popierius
0
3. Finansinė veikla
1 299 444
3.1. Gautos trumpalaikės paskolos
0
3.2. Grąžintos trumpalaikės paskolos
0
3.3. Gautos ilgalaikės paskolos
2 599 861
3.4. Grąžintos ilgalaikės paskolos
-1 300 417
3.5. Įsipareigojimų pagal lizingo (finansinės nuomos) sutartis
padengimas
0
4. Grynųjų pinigų ir jų ekvivalentų pokytis
-1 000
5. Grynųjų pinigų ir jų ekvivalentų cirkuliacija
5.1. Metų pradžioje
167 000
5.2. Pokytis
-1 000
5.3. Metų pabaigoje
166 000
6. Kasos apyvartos lėšos
166 000

### x665ed180eab
Tool says: a time limit has passed.
Details: terminas 2012-12-31 ankstesnis už priėmimo datą 2013-12-17 | limit: 2012-12-31, adopted: 2013-12-17
Adopted / register number of the citing law: Lietuvos Respublikos valstybinio socialinio draudimo fondo biudžeto 2014 metų rodiklių patvirtinimo ĮSTATYMAS

---

## Lietuvos Respublikos pluoštinių kanapių įstatymas
Citing article, whole:
3 straipsnis. Pluoštinių kanapių auginimo ir auginimo priežiūros reikalavimai
1. Pluoštines kanapes leidžiama auginti pluoštinių kanapių produktų ir pluoštinių kanapių gaminių gamybai, sodininkystei, kaip tarpinius pasėlius arba mokslinių tyrimų ir eksperimentinės plėtros tikslais, taip pat selekcijos tikslais, kai siekiama jas įrašyti į Nacionalinį augalų veislių sąrašą, bei naujai sukurtų veislių ūkinio vertingumo tyrimo tikslais, šiame straipsnyje bei žemės ūkio ministro nustatyta tvarka.
>>> 2. Pluoštinių kanapių auginimą prižiūri Valstybinė augalininkystės tarnyba prie Žemės ūkio ministerijos (toliau – Tarnyba).
3. Pluoštinių kanapių augintojai privalo:
1) auginti pluoštines kanapes tik atvirame grunte. Mokslo ir studijų institucijos ir pluoštinių kanapių augintojai pluoštines kanapes, auginamas mokslinių tyrimų ir eksperimentinės plėtros ir (arba) selekcijos tikslais, siekiant jas įrašyti į Nacionalinį augalų veislių sąrašą, gali auginti uždaruose gruntuose ar laboratorijose turėdami Lietuvos Respublikos narkotinių ir psichotropinių medžiagų kontrolės įstatyme nustatyta tvarka išduotą leidimą;
2) auginti tik įtrauktų į Bendrąjį žemės ūkio augalų rūšių veislių katalogą, paskelbtą pagal Direktyvos 2002/53/EB 17 straipsnį, veislių augalus, sėjai naudodami tik žemės ūkio ministro patvirtintus aliejinių ir pluoštinių augalų sėklos privalomuosius kokybės reikalavimus atitinkančią pluoštinių kanapių sėklą. Ši nuostata netaikoma mokslo ir studijų institucijoms, auginančioms pluoštines kanapes mokslinių tyrimų ir eksperimentinės plėtros tikslais, ir pluoštinių kanapių augintojams, auginantiems pluoštines kanapes selekcijos tikslais ir Tarnybos atliekamo naujai sukurtų veislių ūkinio vertingumo tyrimo, siekiant jas įrašyti į Nacionalinį augalų veislių sąrašą, bei EBPO sėklos sertifikato išdavimo tikslais;
3) žemės ūkio ministro patvirtintame Pluoštinių kanapių auginimo priežiūros tvarkos apraše (toliau – Auginimo priežiūros tvarkos aprašas) nustatyta tvarka teikti informaciją Tarnybai apie numatomą pluoštinių kanapių auginimą, pasėtus plotus ir informuoti apie pluoštinių kanapių žydėjimą;
4) deklaruoti pluoštinių kanapių pasėlių plotus žemės ūkio ministro nustatyta žemės ūkio naudmenų deklaravimo tvarka;
5) vadovaudamiesi Auginimo priežiūros tvarkos aprašu, pluoštinių kanapių produktus, išskyrus perdirbant žaliavines pluoštinių kanapių dalis ir sėklas susidarančias medžiagas, laikyti tik deklaruotuose sandėliuose, laikymo ar klojėjimo vietose arba, pluoštinių kanapių pasėlius palikę žiemoti laukuose nenupjautus, informuoti apie tai Tarnybą;
6) vadovaudamiesi Auginimo priežiūros tvarkos aprašu, teikti Tarnybai išaugintų ir parduotų pluoštinių kanapių ar jų dalių kiekių ataskaitas;
7) vadovaudamiesi Auginimo priežiūros tvarkos aprašu, teikti Tarnybai informaciją apie pluoštinių kanapių sėklos ir sėjai neskirtų pluoštinių kanapių sėklų panaudojimą.
4. Tarnyba, vadovaudamasi Auginimo priežiūros tvarkos aprašu, apie nustatytas auginamų pluoštinių kanapių pasėlių plotų duomenų neatitiktis, laboratoriniais tyrimais nustatytą viršytą leidžiamą 0,3 procento THC kiekio pluoštinėse kanapėse ribą, kai nevykdomas pluoštinių kanapių sunaikinimo reikalavimas, privalo teikti informaciją Policijos departamentui prie Vidaus reikalų ministerijos (toliau – Policijos departamentas).
5. Mėginius THC kiekiui pluoštinėse kanapėse nustatyti, vadovaudamasi THC kiekio nustatymo tyrimo metodu, išdėstytu Deleguotojo reglamento (ES) 2022/126 I priede, tiria Nacionalinio maisto ir veterinarijos rizikos vertinimo instituto laboratorija arba kita Lietuvos Respublikos laboratorija, veikianti pagal standartą LST EN ISO/IEC 17025 „Tyrimų, bandymų ir kalibravimo laboratorijų kompetencijai keliami bendrieji reikalavimai“ ir pagal šį standartą akredituota nacionalinės akreditacijos įstaigos, veikiančios pagal 2008 m. liepos 9 d. Europos Parlamento ir Tarybos reglamentą (EB) Nr. 765/2008, nustatantį su gaminių prekyba susijusius akreditavimo ir rinkos priežiūros reikalavimus ir panaikinantį Reglamentą (EEB) Nr. 339/93, su visais pakeitimais, ar Europos Sąjungos valstybės narės laboratorija, veikianti pagal standartą EN ISO/IEC 17025 „Tyrimų, bandymų ir kalibravimo laboratorijų kompetencijai keliami bendrieji reikalavimai“ ir pagal šį standartą akredituota nacionalinės akreditacijos įstaigos, veikiančios pagal Reglamentą (EB) Nr. 765/2008, (toliau – kita akredituota laboratorija).
6. Tarnyba žemės ūkio ministro nustatyta tvarka privalo iš ne mažiau kaip 30 procentų deklaruotų pluoštinių kanapių pasėlių plotų, išskyrus pluoštines kanapes sodininkystei, imti mėginius THC kiekiui pluoštinėse kanapėse nustatyti, vadovaudamasi mėginių ėmimo metodika, nustatyta Deleguotojo reglamento (ES) 2022/126 I priede.
7. Pluoštinių kanapių augintojas sodininkystei gali auginti pluoštinių kanapių augalus ne didesniame kaip 0,1 ha žemės plote, sėdamas iki 20 šių augalų vienetų į 0,01 ha, turi pateikti Tarnybai sėklos pakuotės etiketes, laikytis šio straipsnio 3 dalies 1, 2, 3 ir 7 punktuose nustatytų reikalavimų.
8. Tarpinius pluoštinių kanapių pasėlius auginantys augintojai šiuos pasėlius turi auginti ne trumpiau kaip iki pluoštinių kanapių tarpinio pasėlio vegetacijos laikotarpio pabaigos ir laikytis šio straipsnio 3 dalies 1, 2, 3 ir 4 punktuose nustatytų reikalavimų.
9. Tarnyba pluoštinių kanapių vegetacinius bandymus turi atlikti pagal šio straipsnio 3 dalies 1, 2 ir 4 punktuose nustatytus reikalavimus, o naujai sukurtų veislių ūkinio vertingumo tyrimus, siekiant jas įrašyti į Nacionalinį augalų veislių sąrašą, – pagal šio straipsnio 3 dalies 1 ir 4 punktuose nustatytus reikalavimus.

### d36cdd494a7c
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Valstybinės augalininkystės tarnyba prie Žemės ūkio ministerijos“, kuri paskutinį teisės aktą registre priėmė 2013-12-02
Register: „Valstybinės augalininkystės tarnyba prie Žemės ūkio ministerijos“ adopted 232 acts, the first 2010-07-02, the last 2013-12-02.
Adopted / register number of the citing law: Lietuvos Respublikos pluoštinių kanapių įstatymas

---

## Lietuvos Respublikos informacinės visuomenės paslaugų įstatymas
Citing article, whole:
18 straipsnis. Elgesio kodeksų rengimas
1. Verslo, profesinės ir vartotojų asociacijos, atstovaujančios paslaugų teikėjams ir (ar) paslaugos gavėjams, turi teisę rengti ir tvirtinti elgesio kodeksus, reglamentuojančius paslaugų teikėjų veiklą. Paslaugų teikėjai savanoriškai pasirenka elgesio kodeksus ir deklaruoja, kad jų veikla atitinka šių kodeksų normas. Pagal reglamentuojamą profesiją dirbantiems asmenims įstatymų nustatytais atvejais yra privalomos elgesio kodeksų normos. Paslaugų teikėjams, savanoriškai pasirinkusiems elgesio kodeksus ir deklaravusiems, kad jų veikla atitinka pasirinktą elgesio kodeksą, deklaruoto kodekso nuostatos yra privalomos.
2. Šio straipsnio 1 dalyje nurodytos asociacijos, rengdamos paslaugų teikėjų veiklą reglamentuojančias elgesio kodeksų normas, ir reglamentuojamos profesijos savivaldos institucijos, nustatydamos elgesio kodeksų normas, reglamentuojančias komercinės informacijos apie reglamentuojamą profesiją teikimą, turi atsižvelgti į kitose Europos Sąjungos valstybėse narėse taikomus atitinkamus elgesio kodeksus, ypač į asociacijų, jungiančių asmenis, kurie dirba pagal reglamentuojamą profesiją Europos Sąjungos valstybėse narėse, parengtus elgesio kodeksus ir į Europos Sąjungos institucijų parengtas gaires bei rekomendacijas.
3. Paslaugų teikėjams atstovaujančios verslo ir profesinės asociacijos privalo viešai skelbti informaciją apie šio straipsnio 1 dalyje nurodytų elgesio kodeksų rengimą ir įgyvendinimą ir sudaryti galimybes vartotojų asociacijoms, kompetentingoms institucijoms ir priežiūros institucijoms pateikti savo pastabų ir pasiūlymų dėl šių kodeksų ir jų taikymo. Kai rengiami elgesio kodeksai gali turėti įtakos asmenims, turintiems regėjimo ar kitą negalią, elgesio kodeksų rengėjai privalo konsultuotis su vartotojų asociacijomis ir kitais juridiniais asmenimis, atstovaujančiais asmenims, turintiems regėjimo ar kitą negalią, kad būtų nustatyti šių asmenų specifiniai poreikiai.
4. Šio straipsnio 1 dalyje nurodytos asociacijos privalo elektroninėmis priemonėmis pateikti savo parengtus elgesio kodeksus Ryšių reguliavimo tarnybai. Elgesio kodeksai turi būti pateikiami lietuvių ir anglų kalbomis. Ryšių reguliavimo tarnyba šiuos elgesio kodeksus skelbia savo interneto svetainėje.
>>> 5. Žurnalistų etikos inspektoriaus tarnyba skatina rengti elgesio kodeksus dėl nepilnamečių ir žmogaus orumo apsaugos.
6. Kompetentingų institucijų ir (ar) priežiūros institucijų iniciatyva šio straipsnio 1 dalyje nurodytos asociacijos teikia elgesio kodeksų projektus, elgesio kodeksų taikymo ir jų įtakos praktikai, susijusiai su elektronine komercija, įvertinimus Europos Komisijai, kompetentingai institucijai ir (ar) priežiūros institucijai.
7. Kompetentingos institucijos ir (ar) priežiūros institucijos turi teisę kreiptis į verslo, profesines ir vartotojų asociacijas, atstovaujančias paslaugų teikėjams ar paslaugos gavėjams, kad šios asociacijos pakeistų savo parengtus paslaugų teikėjų veiklą reglamentuojančius elgesio kodeksus, jei jie neatitinka reglamentuotos srities. Jei verslo, profesinės ir vartotojų asociacijos, atstovaujančios paslaugų teikėjams ar paslaugų gavėjams, nepataiso elgesio kodekso nuostatų, prieštaraujančių reglamentuotos srities teisės normoms, kompetentingos institucijos ir (ar) priežiūros institucijos atleidžia paslaugų teikėjus nuo pareigos laikytis šio elgesio kodekso.
VII SKYRIUS
GINČŲ SPRENDIMAS

### d517c1d0abfe
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Žurnalistų etikos inspektorius“, kuri paskutinį teisės aktą registre priėmė 2013-12-18
Register: „Žurnalistų etikos inspektorius“ adopted 169 acts, the first 2001-03-07, the last 2013-12-18.
Adopted / register number of the citing law: Lietuvos Respublikos informacinės visuomenės paslaugų įstatymas

---

## Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymas
Citing article, whole:
7 straipsnis. Aplinkos ministerijos kompetencija
¶1 Aplinkos ministerija:
1) nustato biokurą ar biodegalus naudojančių įrenginių taršos normatyvus;
2) rengia ir tvirtina metano, išmetamo į atmosferą, kiekio įvertinimo metodiką;
5) vertina miškų ūkio ir komunalinių atliekų, iš kurių gali būti gaminamas biokuras, biologiškai skaidžios dalies panaudojimo potencialą;
6) teisės aktų nustatyta tvarka ir sąlygomis pagal kompetenciją kartu su Energetikos ministerija koordinuoja darnios hidroenergijos naudojimo energijai gaminti skatinimo priemonių įgyvendinimą, atlieka jų įgyvendinimo stebėseną ir užtikrina valstybinę priežiūrą ir kontrolę;
7) rengia ir tvirtina pramoninių ir komunalinių atliekų biologiškai skaidžios dalies atskyrimo, atsižvelgiant į energijos, pagamintos iš pramoninių ir komunalinių atliekų, atsinaujinančią dalį, metodiką;
8) kartu su Energetikos ministerija rengia ir viešai skelbia rekomendacijas projektuotojams, architektams ir kitiems specialistams dėl atsinaujinančių energijos išteklių technologijų, didelio energinio efektyvumo technologijų ir centralizuoto šilumos ir (ar) vėsumos energijos tiekimo sistemų integravimo, planuojant, projektuojant, statant ir atnaujinant (modernizuojant) visuomeninės, pramoninės ar gyvenamosios paskirties teritorijas;
9) pagal kompetenciją kartu su Energetikos ministerija, Ekonomikos ir inovacijų ministerija ir Susisiekimo ministerija skatina savanoriškas pramonės gaminių, pagamintų naudojant atsinaujinančių išteklių energiją ir iš atsinaujinančių energijos išteklių pagamintą nebiologinės kilmės kurą, ženklinimo sistemas, kai nurodomas atsinaujinančių išteklių energijos arba iš atsinaujinančių energijos išteklių pagaminto nebiologinės kilmės kuro, naudojamo žaliavų įsigijimo, parengiamojo apdorojimo, gamybos ir skirstymo etapais, procentinis dydis, apskaičiuotas, vadovaujantis 2021 m. gruodžio 15 d. Europos Komisijos rekomendacijoje (ES) 2021/2279 dėl aplinkosauginio pėdsako metodų naudojimo produktų ir organizacijų gyvavimo ciklo aplinkosauginiam veiksmingumui matuoti ir apie jį informuoti arba ISO 14067:2018 standarte nustatyta metodika;
10) atlieka kitas šio ir kitų įstatymų nustatytas ar Vyriausybės pavestas funkcijas.
¶2 TAR pastaba. Šio įstatymo 7 straipsnyje nurodytos atsinaujinančių išteklių elektros energijos gamybos įmokos mokėjimas taikomas gamintojams, leidimą gaminti elektros energiją (taip pat ir išduodamą anksčiau galiojusio leidimo gaminti elektros energiją pagrindu) gaunantiems po 2023 m. liepos 1 d. Kai leidimas gaminti elektros energiją nereikalingas, šio įstatymo 7 straipsnyje nurodytos atsinaujinančių išteklių elektros energijos gamybos įmokos mokėjimas iki 2025 m. gruodžio 31 d. taikomas gamintojams, elektros įrenginius įrengusio rangovo deklaraciją tinklų operatoriui apie iki 100 kW įrengtosios galios elektrinės, hibridinės elektrinės įrengimą gaunantiems po 2023 m. liepos 1 d. Gamintojams, kurie leidimą gaminti elektros energiją (taip pat ir išduodamą anksčiau galiojusio leidimo gaminti elektros energiją pagrindu) yra gavę iki 2023 m. liepos 1 d., šio įstatymo 7 straipsnyje nurodytos atsinaujinančių išteklių elektros energijos gamybos įmokos mokėjimas taikomas pasibaigus 10 metų laikotarpiui skaičiuojant nuo leidimo gaminti elektros energiją išdavimo dienos. Gamintojams, kurie leidimą gaminti elektros energiją (taip pat ir išduodamą anksčiau galiojusio leidimo gaminti elektros energiją pagrindu) yra gavę iki 2023 m. liepos 1 d. ir kuriems skaičiuojamas 10 metų laikotarpis sueina iki 2025 m. gruodžio 31 d., šio įstatymo 7 straipsnyje nurodytas gamybos įmokos mokėjimas taikomas už laikotarpius po 2025 m. gruodžio 31 d. Gamintojams, kuriems taikomas fiksuotas tarifas ir skaičiuojamas 10 metų pereinamasis laikotarpis sueina iki 2025 m. gruodžio 31 d., šio įstatymo 7 straipsnyje nurodytos atsinaujinančių išteklių elektros energijos gamybos įmokos mokėjimas taikomas už laikotarpius, einančius pasibaigus skatinimo laikotarpiui, bet ne anksčiau kaip nuo 2026 m. sausio 1 d.

### 3e62dc0e3e2d
Tool says: a number is skipped.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymas

---

## LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 PAKEITIMO ĮSTATYMO NR. XII-2512 1 IR 3 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, whole:
27 straipsnis. 1 straipsnyje išdėstyto Lietuvos Respublikos socialinio draudimo pensijų įstatymo 60 straipsnio pakeitimas
¶1 Pakeisti 1 straipsnyje išdėstyto Lietuvos Respublikos socialinio draudimo pensijų įstatymo 60 straipsnio 1 dalį ir ją išdėstyti taip:
>>> ¶2 „1. Asmeniui mokama pensija, paskirta iki 1994 m. gruodžio 31 d. ir neperskaičiuota pagal nuo 1995 m. sausio 1 d. galiojusį Pensijų įstatymą (toliau – neperskaičiuota pensija), kiekvienais metais nuo sausio 1 d. indeksuojama šio įstatymo 8 straipsnyje nustatyta tvarka.“

### x23d3b2cee3d
Tool says: a time limit has passed.
Details: terminas 1994-12-31 ankstesnis už priėmimo datą 2017-12-12 | limit: 1994-12-31, adopted: 2017-12-12
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 PAKEITIMO ĮSTATYMO NR. XII-2512 1 IR 3 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## LIETUVOS RESPUBLIKOS ĮSTATYMO „DĖL UŽSIENIEČIŲ TEISINĖS PADĖTIES“ NR. IX-2206 5, 21^1, 26, 28, 33, 35, 36, 40, 44, 44^1, 49^5, 50, 53, 57, 57^1, 58, 59, 61, 62,
Citing article, whole:
14 straipsnis. 53 straipsnio pakeitimas
1. Papildyti 53 straipsnio 2 dalį 6 punktu:
„6) leidimas nuolat gyventi buvo panaikintas ir paskelbtas negaliojančiu, tačiau, apskundus sprendimą panaikinti leidimą nuolat gyventi, teismas pritaikė reikalavimo užtikrinimo priemones dėl apskųsto sprendimo vykdymo sustabdymo.“
2. Pakeisti 53 straipsnio 4 dalį ir ją išdėstyti taip:
„4. Leidimas nuolat gyventi užsieniečiui išduodamas ir keičiamas 5 metams, išskyrus šio straipsnio 2 dalies 6 punkte nurodytą atvejį – leidimas nuolat gyventi keičiamas užsieniečio turėto leidimo nuolat gyventi galiojimo laikotarpiui.“
3. Pakeisti 53 straipsnio 8 dalį ir ją išdėstyti taip:
>>> „8. Asmenims, kuriems sukako 65 metai, asmenims, kuriems nustatytas 0–55 procentų dalyvumo lygis (iki 2023 m. gruodžio 31 d. – 0–55 procentų darbingumo lygis), ir asmenims, kuriems Lietuvos Respublikos asmens su negalia teisių apsaugos pagrindų įstatymo nustatyta tvarka yra nustatyti individualieji pagalbos poreikiai (iki 2023 m. gruodžio 31 d. – specialieji poreikiai), taip pat sunkių lėtinių psichikos ir elgesio sutrikimų turintiems asmenims, vaikams ir užsieniečiams, kurių anksčiau turėtas leidimas nuolat gyventi buvo panaikintas šio Įstatymo 54 straipsnio 1 dalies 3 ar 4 punkte nustatytais pagrindais, šio straipsnio 6 dalyje nustatyti reikalavimai netaikomi.“

### x70a693aebfc
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-06-20 | limit: 2023-12-31, adopted: 2024-06-20
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ĮSTATYMO „DĖL UŽSIENIEČIŲ TEISINĖS PADĖTIES“ NR. IX-2206 5, 21^1, 26, 28, 33, 35, 36, 40, 44, 44^1, 49^5, 50, 53, 57, 57^1, 58, 59, 61, 62, 62^1, 63, 94, 95, 100, 103, 105^2, 128,

### xb3771054a37
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-06-20 | limit: 2023-12-31, adopted: 2024-06-20
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ĮSTATYMO „DĖL UŽSIENIEČIŲ TEISINĖS PADĖTIES“ NR. IX-2206 5, 21^1, 26, 28, 33, 35, 36, 40, 44, 44^1, 49^5, 50, 53, 57, 57^1, 58, 59, 61, 62, 62^1, 63, 94, 95, 100, 103, 105^2, 128,

---

## Lietuvos Respublikos žemės paėmimo visuomenės poreikiams įgyvendinant ypatingos valstybinės svarbos projektus įstatymas
Citing article, whole:
10 straipsnis. Žemės paėmimo projekto viešumas
1. Žemės paėmimo projekto rengimo procese užtikrinamas visuomenės informavimas ir dalyvavimas supaprastinta tvarka, nustatyta šiame straipsnyje.
2. Projektą įgyvendinanti institucija apie parengtą žemės paėmimo projektą skelbia savivaldybės (-ių), kurios (-ių) teritorijoje yra planuojamas visuomenės poreikiams paimti žemės sklypas (-ai), interneto svetainėje ir šio įstatymo 16 straipsnyje nustatyta tvarka praneša žemės savininkui ir (ar) kitam naudotojui bei planuojamos teritorijos gretimų žemės sklypų savininkams ir (ar) kitiems naudotojams. Pranešime nurodoma, kur galima susipažinti su žemės paėmimo projektu, ir nustatomas 15 darbo dienų terminas nuo pranešimo įteikimo dienos susipažinti su šiuo projektu ir pasiūlymams dėl šio projekto pateikti.
3. Projektą įgyvendinanti institucija šio straipsnio 2 dalyje nurodytų asmenų pasiūlymus, gautus per susipažinti su žemės paėmimo projektu nustatytą terminą, registruoja, juos išnagrinėja ir raštu atsako pasiūlymus pateikusiems asmenims per 10 darbo dienų nuo susipažinimo termino pabaigos. Projektą įgyvendinanti institucija turi teisę neatsižvelgti į pasiūlymus, jeigu jie pasunkintų ypatingos valstybinės svarbos projekto įgyvendinimą arba jie nėra tiesiogiai susiję su šiuo projektu.
>>> 4. Asmenys šiame straipsnyje nustatyta tvarka yra supažindinami ir su žemės paėmimo projekto sprendinių pakeitimais (jeigu tokių yra), padarytais atlikus šio įstatymo [[11 straipsnyje]] nustatytas žemės paėmimo projekto derinimo procedūras.

### 764d994b35bd
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 10 str. 4 d. siunčia į 11 str., o 11 str. 1 d. ( žemės paėmimo visuomenės poreikiams įgyvendinant ) siunčia atgal į 10 str.
Reference: „11 straipsnyje“ at 10 str. 4 d.
The other provision (11 str. 1 d.): Parengtas ir šio įstatymo 10 straipsnyje nustatyta tvarka viešai apsvarstytas žemės paėmimo projektas derinamas su:
Adopted / register number of the citing law: Lietuvos Respublikos žemės paėmimo visuomenės poreikiams įgyvendinant ypatingos valstybinės svarbos projektus įstatymas

---

## Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį
Citing article, whole:
10 straipsnis. Amnestijos taikymas
>>> 1. Asmenims, kuriems šio Įstatymo įsigaliojimo dieną dar nėra įsiteisėjęs apkaltinamasis nuosprendis, amnestija taikoma, jei nusikaltimas yra padarytas iki 2002 m. spalio 25 d. imtinai. Asmenims, padariusiems trunkamuosius ar tęstinius nusikaltimus, amnestija taikoma tik tada, jei šie nusikaltimai buvo baigti iki 2002 m. spalio 25 d. imtinai.
2. Nuteistiesiems, atliekantiems laisvės atėmimo bausmę, neatlikta bausmės dalis, kuri sumažinama pritaikius amnestiją, nustatoma šio Įstatymo įsigaliojimo dienai.

### x1b1361b92c5
Tool says: a time limit has passed.
Details: terminas 2002-10-25 ankstesnis už priėmimo datą 2002-11-07 | limit: 2002-10-25, adopted: 2002-11-07
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį

### x0466cb07156
Tool says: a time limit has passed.
Details: terminas 2002-10-25 ankstesnis už priėmimo datą 2002-11-07 | limit: 2002-10-25, adopted: 2002-11-07
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį

---

## Lietuvos Respublikos sveikatos draudimo įstatymas
Citing article, whole:
26 straipsnis. Valstybinės ligonių kasos sutartys su asmens sveikatos priežiūros įstaigomis dėl asmens sveikatos priežiūros paslaugų išlaidų apmokėjimo ir sutartys su vaistinėmis dėl kompensuojamųjų vaistų ir medicinos pagalbos priemonių įsigijimo išlaidų apmokėjimo
1. Apdraustiesiems suteiktų asmens sveikatos priežiūros paslaugų išlaidos apmokamos vadovaujantis Valstybinės ligonių kasos ir asmens sveikatos priežiūros įstaigų sutartimis, o vaistinių išduoti kompensuojamieji vaistai ir medicinos pagalbos priemonės – vadovaujantis Valstybinės ligonių kasos ir vaistinių sutartimis.
2. Sveikatos apsaugos ministras tvirtina standartines šio straipsnio 1 dalyje nurodytų sutarčių sąlygas (išskyrus sutarčių dėl asmens sveikatos priežiūros paslaugų išlaidų apmokėjimo priedus, kuriuose nustatoma asmens sveikatos priežiūros įstaigos teikiamų paslaugų nomenklatūra ir Privalomojo sveikatos draudimo fondo biudžeto lėšų suma asmens sveikatos priežiūros paslaugų išlaidoms apmokėti). Ne vėliau kaip kitą darbo dieną po patvirtinimo dienos standartinės sutarčių sąlygos paskelbiamos Sveikatos apsaugos ministerijos interneto svetainėje. Standartinėse šio straipsnio 1 dalyje nurodytų sutarčių sąlygose nurodomos esminės sutarties sąlygos: sutarties šalių teisės ir pareigos, vaistinėse išduodamų kompensuojamųjų vaistų ir medicinos pagalbos priemonių įsigijimo išlaidų kompensavimo reikalavimai, kainodaros taisyklės, atsiskaitymų tvarka, sutarties šalių atsakomybė, ginčų sprendimo tvarka, sutarties nutraukimo tvarka, sutarties galiojimas, papildymas ar sustabdymas.
3. Vaistinės, pageidaujančios sudaryti šio straipsnio 1 dalyje nurodytas sutartis, privalo turėti vaistinės veiklos licenciją.
4. Sutartys su asmens sveikatos priežiūros įstaigomis dėl šio Įstatymo 9 straipsnio nuostatas atitinkančių asmens sveikatos priežiūros paslaugų sudaromos pagal Lietuvos Respublikos sveikatos priežiūros įstaigų įstatymo 11 straipsnio 5 dalyje nurodytu pagrindu nustatytą asmens sveikatos priežiūros paslaugų poreikį ir, atsižvelgiant į šį poreikį, Sveikatos sistemos įstatymo 12 straipsnio 5 ir 9 dalyse nurodytu pagrindu nustatytą sveikatos priežiūros mastą. Asmens sveikatos priežiūros įstaigos, pageidaujančios sudaryti šias sutartis, privalo:
1) turėti galiojančią asmens sveikatos priežiūros veiklos licenciją;
2) atitikti Sveikatos priežiūros įstaigų įstatymo 11 straipsnio 1 ir 4 dalyse nurodytu pagrindu nustatytus įstaigų išdėstymo reikalavimus (jeigu asmens sveikatos priežiūros įstaigoms tokie reikalavimai nustatyti), išskyrus šio straipsnio 5 dalyje nurodytą atvejį;
3) teikti asmens sveikatos priežiūros paslaugas, dėl kurių pageidaujama sudaryti sutartis ir kurios atitinka šių paslaugų teikimo kokybės reikalavimus. Atitikties kokybės reikalavimams vertinimo metodiką nustato sveikatos apsaugos ministras;
4) užtikrinti Privalomojo sveikatos draudimo fondo biudžeto lėšomis kompensuojamų asmens sveikatos priežiūros paslaugų teikimą pacientams bazinėmis kainomis.
5. Sutartys su asmens sveikatos priežiūros įstaigomis, su kuriomis Valstybinė ligonių kasa nėra sudariusi sutarčių dėl tam tikrų asmens sveikatos priežiūros paslaugų teikimo ir apmokėjimo Privalomojo sveikatos draudimo fondo biudžeto lėšomis, sudaromos tais atvejais, kai asmens sveikatos priežiūros įstaigos, su kuriomis Valstybinė ligonių kasa yra sudariusi sutartis dėl šių paslaugų, nepatenkina Sveikatos priežiūros įstaigų įstatymo 11 straipsnio 5 dalyje nurodytu pagrindu nustatyto šių paslaugų poreikio ir, atsižvelgiant į šį poreikį, neužtikrina Sveikatos sistemos įstatymo 12 straipsnio 5 ir 9 dalyse nurodytu pagrindu nustatyto sveikatos priežiūros masto. Sutartys sudaromos vadovaujantis šiais kriterijais:
1) asmens sveikatos priežiūros įstaigos teikiamų paslaugų kompleksiškumu;
2) kokia dalimi sveikatos apsaugos ministro nustatyti paslaugos teikimo reikalavimai užtikrinami tuo pačiu asmens sveikatos priežiūros paslaugos teikimo adresu;
3) per praėjusius kalendorinius metus suteiktų asmens sveikatos priežiūros paslaugų, dėl kurių sudaroma sutartis, skaičiumi;
4) per praėjusius 3 metus vykdant ūkio subjektų priežiūrą šioje asmens sveikatos priežiūros įstaigoje nustatyti privalomąjį sveikatos draudimą ir sveikatos priežiūrą reglamentuojančių teisės aktų pažeidimai.
>>> 6. Šio straipsnio 1 dalyje nurodytų sutarčių sudarymo tvarkos aprašą tvirtina sveikatos apsaugos ministras, įvertinęs Valstybinės ligonių kasos ir Privalomojo sveikatos draudimo tarybos nuomones.
7. Šio straipsnio 5 dalyje nurodytus kriterijus, taikomus atitinkamoms asmens sveikatos priežiūros paslaugoms, dėl kurių sudaroma sutartis, detalizuoja, kriterijų reikšmes ir vertinimo pagal šiuos kriterijus tvarką nustato Vyriausybė.

### c82f2660c53d
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Privalomojo sveikatos draudimo taryba“, kuri paskutinį teisės aktą registre priėmė 2002-04-23
Register: „Privalomojo sveikatos draudimo taryba“ adopted 36 acts, the first 1999-02-11, the last 2002-04-23.
Adopted / register number of the citing law: Lietuvos Respublikos sveikatos draudimo įstatymas

---

## LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 1, 2, 5, 6, 10, 13, 20, 23, 35, 36, 38, 39, 40, 41, 58, 59 STRAIPSNIŲ, III SKYRIAUS IR ĮSTAT
Citing article, whole:
13 straipsnis. 39 straipsnio pakeitimas
Pakeisti 39 straipsnį ir jį išdėstyti taip:
„39 straipsnis. Našlaičių pensijos apskaičiavimas ir dydis
1. Asmeniui, turinčiam teisę gauti našlaičių pensiją, ši pensija apskaičiuojama pagal mirusio (paskelbto mirusiu) asmens gautos ar galėjusios priklausyti pensijos bendrosios ir individualiosios dalių dydį:
1) mirus (paskelbus mirusiu) senatvės, negalios, netekto darbingumo (invalidumo) ar išankstinės senatvės pensijos gavėjui (gavėją), našlaičių pensija apskaičiuojama pagal mirusio (paskelbto mirusiu) asmens gautos pensijos bendrosios ir individualiosios dalių dydžius;
2) mirus asmeniui (asmenį paskelbus mirusiu), kuris jau buvo sukakęs senatvės pensijos amžių, bet negavo senatvės pensijos, našlaičių pensija apskaičiuojama pagal mirusiam (paskelbtam mirusiu) asmeniui galėjusios priklausyti senatvės pensijos bendrosios ir individualiosios dalių dydžius;
>>> 3) mirus asmeniui (asmenį paskelbus mirusiu), kuris nebuvo sukakęs senatvės pensijos amžiaus, našlaičių pensija apskaičiuojama pagal mirusiam (paskelbtam mirusiu) asmeniui galėjusios priklausyti negalios pensijos bendrosios ir individualiosios dalių dydžius, apskaičiuotus asmenims, netekusiems 65 procentų dalyvumo, jeigu asmuo mirė (paskelbtas mirusiu) iki 2023 m. gruodžio 31 d. – pagal netekto darbingumo pensijos bendrosios ir individualiosios dalių dydžius, apskaičiuotus asmenims, netekusiems 65 procentų darbingumo, o jeigu asmuo mirė (paskelbtas mirusiu) iki 2005 m. liepos 1 d., – II grupės invalidumo pensijos dydį;
>>> 4) mirus (paskelbus mirusiu) negalios pensijos gavėjui, kuris buvo pripažintas netekusiu 45–60 procentų dalyvumo, našlaičių pensija apskaičiuojama pagal mirusiam (paskelbtam mirusiu) asmeniui galėjusios priklausyti negalios pensijos bendrosios ir individualiosios dalių dydžius, apskaičiuotus asmenims, netekusiems 65 procentų dalyvumo, o mirus (paskelbus mirusiu) netekto darbingumo (invalidumo) pensijos gavėjui, kuris buvo pripažintas netekusiu 45–60 procentų darbingumo (iki 2005 m. liepos 1 d. – III grupės invalidu), našlaičių pensija apskaičiuojama pagal mirusiam (paskelbtam mirusiu) asmeniui galėjusios priklausyti netekto darbingumo pensijos bendrosios ir individualiosios dalių dydžius, apskaičiuotus asmenims, netekusiems 65 procentų darbingumo (II grupės invalidumo pensijos dydį).
2. Našlaičių pensijos dydis yra 50 procentų šio straipsnio 1 dalyje nurodytų pensijų bendrosios ir individualiosios dalių dydžio. Jeigu našlaičių pensijos skiriamos dviem ir daugiau vaikų (įvaikių), kiekvienam skiriama po lygiai, bet ne daugiau kaip 100 procentų viso apskaičiuotos negalios, netekto darbingumo (invalidumo) ar senatvės pensijos bendrosios ir individualiosios dalių dydžio. Jeigu, paskyrus našlaičių pensiją, dėl jos skyrimo ar mokėjimo atnaujinimo kreipiasi kitas našlaitis (kiti našlaičiai) ir dėl to mažėja negalios, netekto darbingumo (invalidumo) ar senatvės pensijos dalis, tenkanti vienam našlaičiui, našlaičių pensija perskaičiuojama nuo mėnesio, einančio po to mėnesio, kurį gautas naujas prašymas su visais reikiamais dokumentais, pirmos dienos.
>>> 3. Mirus asmeniui (paskelbus mirusiu asmenį), kuris išankstinę senatvės pensiją buvo gavęs anksčiau, našlaičių pensija apskaičiuojama atsižvelgiant į mirusio (paskelbto mirusiu) asmens gautos negalios, senatvės, netekto darbingumo ar invalidumo pensijos dydį arba į mirusiam (paskelbtam mirusiu) asmeniui galėjusios priklausyti negalios (jeigu asmuo mirė (buvo paskelbtas mirusiu) iki 2023 m. gruodžio 31 d. – netekto darbingumo, o jeigu asmuo mirė (buvo paskelbtas mirusiu) iki 2005 m. liepos 1 d. – invalidumo) ar senatvės pensijos dydį (atsižvelgiant į mirusio (paskelbto mirusiu) asmens amžių), apskaičiuotą šio įstatymo 23 straipsnyje nustatyta tvarka.
4. Našlaičių pensijos abiejų tėvų (įtėvių) netekusiems našlaičiams skiriamos už kiekvieną iš mirusių (paskelbtų mirusiais) tėvų (įtėvių).
5. Indeksavus bazinės pensijos dydį ir apskaitos vieneto vertę, našlaičių pensijos yra atitinkamai apskaičiuojamos pagal naujus šių rodiklių dydžius.“

### x1d5591a2181
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2023-12-14 | limit: 2005-07-01, adopted: 2023-12-14
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 1, 2, 5, 6, 10, 13, 20, 23, 35, 36, 38, 39, 40, 41, 58, 59 STRAIPSNIŲ, III SKYRIAUS IR ĮSTATYMO 3, 6 PRIEDŲ PAKEITIMO ĮSTATYMAS

### x3792a832f46
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2023-12-14 | limit: 2005-07-01, adopted: 2023-12-14
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 1, 2, 5, 6, 10, 13, 20, 23, 35, 36, 38, 39, 40, 41, 58, 59 STRAIPSNIŲ, III SKYRIAUS IR ĮSTATYMO 3, 6 PRIEDŲ PAKEITIMO ĮSTATYMAS

### x3264084a26b
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2023-12-14 | limit: 2005-07-01, adopted: 2023-12-14
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 1, 2, 5, 6, 10, 13, 20, 23, 35, 36, 38, 39, 40, 41, 58, 59 STRAIPSNIŲ, III SKYRIAUS IR ĮSTATYMO 3, 6 PRIEDŲ PAKEITIMO ĮSTATYMAS

---

## LIETUVOS RESPUBLIKOS TRANSPORTO LENGVATŲ ĮSTATYMO NR. VIII-1605 5, 7 STRAIPSNIŲ PAKEITIMO IR ĮSTATYMO PAPILDYMO 7^1 STRAIPSNIU ĮSTATYMAS
Citing article, whole:
2 straipsnis. 7 straipsnio pakeitimas
Pakeisti 7 straipsnį ir jį išdėstyti taip:
„7 straipsnis. Teisė į lengvojo automobilio įsigijimo ir jo techninio pritaikymo išlaidų kompensaciją
1. Asmenys, kuriems nustatytas specialusis lengvojo automobilio įsigijimo ir jo techninio pritaikymo išlaidų kompensacijos poreikis, turi teisę vieną kartą per 6 metus gauti iki 32 bazinių socialinių išmokų (toliau – BSI) dydžio lengvojo automobilio įsigijimo ir jo techninio pritaikymo išlaidų kompensaciją pagal faktines išlaidas pagrindžiančius dokumentus, jei šie asmenys turi vairuotojo pažymėjimu patvirtintą teisę vairuoti lengvąjį automobilį.
2. Laikotarpis, kai asmenys, kuriems nustatytas specialusis lengvojo automobilio įsigijimo ir jo techninio pritaikymo išlaidų kompensacijos poreikis, atlieka laisvės atėmimo bausmę, neįskaitomas į šio straipsnio 1 dalyje nustatytą 6 metų laikotarpį.
>>> 3. Šeimos (artimieji giminaičiai, įtėviai, vaiko, kuriam nustatyta nuolatinė globa (rūpyba), globėjai (rūpintojai), neįregistravę santuokos ir bendrą ūkį tvarkantys asmenys), auginančios neįgalų vaiką (įvaikį, globotinį, rūpintinį) iki 18 metų, kuriam nustatytas specialusis nuolatinės slaugos poreikis, arba neįgalų vaiką (įvaikį, globotinį, rūpintinį) iki 18 metų, kuriam iki 2005 m. birželio 30 d. buvo pripažinta visiška negalia, vieną kartą per 6 metus turi teisę gauti iki 32 BSI dydžio lengvojo automobilio įsigijimo ir jo techninio pritaikymo išlaidų kompensaciją pagal faktines išlaidas pagrindžiančius dokumentus, jei bent vienas iš šeimos narių turi vairuotojo pažymėjimu patvirtintą teisę vairuoti lengvąjį automobilį. Teisę gauti šią kompensaciją šeimos (artimieji giminaičiai, įtėviai, vaiko, kuriam nustatyta nuolatinė globa (rūpyba), globėjai (rūpintojai), neįregistravę santuokos ir bendrą ūkį tvarkantys asmenys) turi ir tuo atveju, kai neįgaliam vaikui (įvaikiui, globotiniui, rūpintiniui), kuriam sukako 18 metų, nepertraukiamai yra nustatytas specialusis nuolatinės slaugos poreikis.
4. Lengvojo automobilio įsigijimo ir jo techninio pritaikymo išlaidų kompensacija mokama iš valstybės biudžeto lėšų.
5. Lengvojo automobilio įsigijimo ir jo techninio pritaikymo išlaidų kompensacijos mokėjimo tvarką nustato socialinės apsaugos ir darbo ministras.“

### xa3a07ebceb9
Tool says: a time limit has passed.
Details: terminas 2005-06-30 ankstesnis už priėmimo datą 2018-06-14 | limit: 2005-06-30, adopted: 2018-06-14
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS TRANSPORTO LENGVATŲ ĮSTATYMO NR. VIII-1605 5, 7 STRAIPSNIŲ PAKEITIMO IR ĮSTATYMO PAPILDYMO 7^1 STRAIPSNIU ĮSTATYMAS

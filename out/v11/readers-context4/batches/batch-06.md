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

## LIETUVOS RESPUBLIKOS ATSINAUJINANČIŲ IŠTEKLIŲ ENERGETIKOS ĮSTATYMO NR. XI-1375 1, 2, 6, 38, 58 STRAIPSNIŲ IR PRIEDO PAKEITIMO ĮSTATYMAS
Citing article, whole:
4 straipsnis. 38 straipsnio pakeitimas
¶1 Pakeisti 38 straipsnio 2 dalį ir ją išdėstyti taip:
¶2 „2. Išmetamųjų šiltnamio efektą sukeliančių dujų, susidarančių dėl biodegalų ir skystųjų bioproduktų naudojimo, kiekis, palyginti su išmetamųjų dujų, susidarančių dėl iškastinio kuro naudojimo, kiekiu, turi sumažėti:
>>> 1) mažiausiai 35 procentais, jeigu biodegalai ir skystieji bioproduktai pagaminti įrenginiuose, kurie buvo pradėti eksploatuoti iki 2015 m. spalio 5 d. ir yra toliau eksploatuojami, iki 2017 m. gruodžio 31 d.;
>>> 2) mažiausiai 50 procentų, jeigu biodegalai ir skystieji bioproduktai pagaminti įrenginiuose, kurie buvo pradėti eksploatuoti iki 2015 m. spalio 5 d., nuo 2018 m. sausio 1 d.;
3) mažiausiai 60 procentų dėl biodegalų ir skystųjų bioproduktų, pagamintų įrenginiuose, kuriuose gamyba pradėta 2015 m. spalio 6 d. ar vėliau, naudojimo.“

### x30a98ddb126
Tool says: a time limit has passed.
Details: terminas 2015-10-05 ankstesnis už priėmimo datą 2017-06-01 | limit: 2015-10-05, adopted: 2017-06-01
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ATSINAUJINANČIŲ IŠTEKLIŲ ENERGETIKOS ĮSTATYMO NR. XI-1375 1, 2, 6, 38, 58 STRAIPSNIŲ IR PRIEDO PAKEITIMO ĮSTATYMAS

### xcef8ea4aceb
Tool says: a time limit has passed.
Details: terminas 2015-10-05 ankstesnis už priėmimo datą 2017-06-01 | limit: 2015-10-05, adopted: 2017-06-01
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ATSINAUJINANČIŲ IŠTEKLIŲ ENERGETIKOS ĮSTATYMO NR. XI-1375 1, 2, 6, 38, 58 STRAIPSNIŲ IR PRIEDO PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos aplinkos apsaugos įstatymas
Citing article, whole:
37 straipsnis. Pareigūnai, turintys teisę tirti juridinių asmenų padarytus pažeidimus, surašyti juridinių asmenų padarytų pažeidimų protokolus ir nagrinėti bylas dėl ekonominių sankcijų skyrimo
¶1 Juridinių asmenų padarytus pažeidimus tiria, juridinių asmenų padarytų pažeidimų protokolus surašo ir bylas dėl ekonominių sankcijų skyrimo nagrinėja:
1) vyriausieji valstybiniai aplinkos apsaugos inspektoriai – dėl šio įstatymo 55–58 straipsniuose, 58^1 straipsnyje (dėl dažų, lakų, transporto priemonių pakartotinės apdailos produktų naudojimo Lietuvos Respublikos teritorijoje), 59–109 straipsniuose, 109^1 straipsnio pirmojoje, antrojoje, trečiojoje, ketvirtojoje, penktojoje, šeštojoje, septintojoje, devintojoje dalyse, 110, 110^1 straipsniuose, 110^3 straipsnio pirmojoje dalyje, 110^4–128 straipsniuose numatytų pažeidimų;
2) neteko galios nuo 2021-07-01;
3) neteko galios nuo 2021-07-01;
4) Lietuvos geologijos tarnybos prie Aplinkos ministerijos įgalioti valstybės tarnautojai – dėl šio įstatymo 113 ir 115^ straipsniuose numatytų pažeidimų;
5) Lietuvos transporto saugos administracijos įgalioti pareigūnai, kitų valstybinę kelių transporto kontrolę atliekančių viešojo administravimo subjektų įgalioti pareigūnai – dėl šio įstatymo 90 straipsnio 1, 2, 5, 6 dalyse, 91 straipsnio 1, 2, 6, 7 dalyse numatytų pažeidimų, padarytų keliuose ir kelių apsaugos zonose;
6) Muitinės departamento prie Lietuvos Respublikos finansų ministerijos įgalioti muitinės pareigūnai – dėl šio įstatymo 58^1 straipsnyje (dėl dažų, lakų, transporto priemonių pakartotinės apdailos produktų tiekimo Lietuvos Respublikos rinkai), 78 straipsnio pirmojoje, antrojoje, trečiojoje, ketvirtojoje, penktojoje, šeštojoje, septintojoje, aštuntojoje, devintojoje dalyse (dėl atliekų įvežimo, importo į Lietuvos Respublikos teritoriją, išvežimo ar eksporto iš Lietuvos Respublikos teritorijos ar vežimo tranzitu per Lietuvos Respublikos teritoriją), 79 straipsnio pirmojoje, antrojoje, trečiojoje, ketvirtojoje, šeštojoje, septintojoje, aštuntojoje dalyse (dėl atliekų įvežimo, importo į Lietuvos Respublikos teritoriją, išvežimo ar eksporto iš Lietuvos Respublikos teritorijos ar vežimo tranzitu per Lietuvos Respublikos teritoriją), 87 straipsnyje, 95 straipsnyje (dėl įvežimo į Lietuvos Respublikos teritoriją), 98 straipsnyje (dėl įvežimo į Lietuvos Respublikos teritoriją), 100 straipsnyje (dėl įvežimo į Lietuvos Respublikos teritoriją), 101 straipsnyje (dėl įvežimo į Lietuvos Respublikos teritoriją), 109 straipsnio aštuntojoje dalyje, 109^1 straipsnio pirmojoje, antrojoje, devintojoje dalyse, 110 straipsnio ketvirtojoje, aštuntojoje, devintojoje dalyse, 110^1 straipsnio septintojoje, vienuoliktojoje, dvyliktojoje dalyse, 110^3 straipsnio antrojoje dalyje, 122^1 straipsnio pirmojoje, antrojoje dalyse, 122^2 straipsnio pirmojoje, antrojoje dalyse, 122^3 straipsnio pirmojoje, antrojoje dalyse, 122^4 straipsnio trečiojoje, ketvirtojoje dalyse, 122^6 straipsnio pirmojoje, antrojoje dalyse numatytų pažeidimų;
7) Valstybinės vartotojų teisių apsaugos tarnybos įgalioti pareigūnai – dėl šio įstatymo 58^1, 97, 98, 100 straipsniuose, 109 straipsnio pirmojoje, vienuoliktojoje, dvyliktojoje, keturioliktojoje, septynioliktojoje, dvidešimt pirmojoje dalyse, 110 straipsnio ketvirtojoje, aštuntojoje, devintojoje dalyse, 110^1 straipsnio septintojoje ir devintojoje dalyse, 118^2 straipsnyje, 128^1 straipsnyje numatytų pažeidimų;
8) Valstybinės darbo inspekcijos prie Socialinės apsaugos ir darbo ministerijos įgalioti pareigūnai – dėl šio įstatymo 109^ straipsnio 1, 13, 19 dalyse numatytų pažeidimų.
9. Valstybinės maisto ir veterinarijos tarnybos įgalioti pareigūnai – dėl šio Įstatymo 118^2 straipsnyje numatytų pažeidimų;
10) NVS centras – dėl šio įstatymo 109^1 straipsnio aštuntojoje dalyje numatytų pažeidimų.
¶2 Teisę tirti juridinių asmenų padarytus pažeidimus, surašyti juridinių asmenų padarytų pažeidimų protokolus ir perduoti bylą dėl ekonominės sankcijos skyrimo nagrinėti šio straipsnio 1 dalies 1 punkte nurodytiems pareigūnams turi:
1) neteko galios nuo 2021-07-01;
2) neteko galios nuo 2021-07-01;
3) Lietuvos transporto saugos administracijos įgalioti pareigūnai, kitų valstybinę kelių transporto kontrolę atliekančių viešojo administravimo subjektų įgalioti pareigūnai – dėl šio įstatymo 90 straipsnio 3, 7 dalyse, 91 straipsnio 3, 4, 8, 9 dalyse numatytų pažeidimų, padarytų keliuose ir kelių apsaugos zonose;
4) Muitinės departamento prie Lietuvos Respublikos finansų ministerijos nustatyta tvarka įgalioti muitinės pareigūnai – dėl šio įstatymo 78 straipsnio 10 dalyje (dėl atliekų įvežimo, importo į Lietuvos Respublikos teritoriją, išvežimo ar eksporto iš Lietuvos Respublikos teritorijos ar vežimo tranzitu per Lietuvos Respublikos teritoriją), 79 straipsnio 5, 9, 10 dalyse (dėl atliekų įvežimo, importo į Lietuvos Respublikos teritoriją, išvežimo ar eksporto iš Lietuvos Respublikos teritorijos ar vežimo tranzitu per Lietuvos Respublikos teritoriją), 109^1 straipsnio 3, 4, 7 dalyse numatytų pažeidimų;
5) Valstybinės darbo inspekcijos prie Socialinės apsaugos ir darbo ministerijos įgalioti pareigūnai – dėl šio įstatymo 109 straipsnio 22, 23, 24, 25 dalyse, 109^1 straipsnio 5, 6, 7 dalyse numatytų pažeidimų;
6) Valstybinės vartotojų teisių apsaugos tarnybos įgalioti pareigūnai – dėl šio įstatymo 109 straipsnio 2, 18, 23, 24, 25 dalyse, 109^1 straipsnio 4 dalyje (dėl gyvsidabrio savo sudėtyje turinčių produktų, nurodytų Reglamento (ES) 2017/852 II priede, importo į Lietuvos Respublikos teritoriją) ir 7 dalyje (dėl naujų produktų, kurių sudėtyje yra gyvsidabrio, tiekimo rinkai) numatytų pažeidimų;
7) vyresnieji valstybiniai aplinkos apsaugos inspektoriai ir valstybiniai aplinkos apsaugos inspektoriai – dėl šio Įstatymo 55–58 straipsniuose, 58^1 straipsnyje (dėl dažų, lakų, transporto priemonių pakartotinės apdailos produktų naudojimo Lietuvos Respublikos teritorijoje), 59–109 straipsniuose, 109^1 straipsnio pirmojoje, antrojoje, trečiojoje, ketvirtojoje, penktojoje, šeštojoje, septintojoje, devintojoje dalyse, 110, 110^1 straipsniuose, 110^3 straipsnio pirmojoje dalyje, 110^4–128 straipsniuose numatytų pažeidimų;
8) Valstybinės augalininkystės tarnybos prie Žemės ūkio ministerijos pareigūnai – dėl šio įstatymo 109^1 straipsnio 4 dalyje (dėl augalų apsaugos produktų importo į Lietuvos Respublikos teritoriją) ir 7 dalyje (dėl augalų apsaugos produktų tiekimo rinkai) numatytų pažeidimų;
9) viešosios įstaigos Lietuvos prabavimo rūmų įgalioti pareigūnai – dėl šio įstatymo 109 straipsnio 23 dalyje numatytų pažeidimų.

### 0c36b6e66af1
Tool says: a number is skipped.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos aplinkos apsaugos įstatymas

---

## Lietuvos banko valdyba 2012-07-12 nutarimas Nr. 03-147: Dėl Kolektyvinio investavimo subjektų rizikos vertinimo, valdymo ir dėl išvestinių finansinių priemonių 
Citing article, whole:
>>> Taisyklų 122.1–122.4 papunkčiuose nustatytus kriterijus atitinkantys kolektyvinio investavimo subjektai, kurie įsteigti iki 2011 m. liepos 1 d., neprivalo atitikti Taisyklių 8–95 punktuose nustatytų reikalavimų, jeigu šie subjektai atitinka visas Lietuvos Respublikos teisės aktuose nustatytas prisiimtos rizikos apimties skaičiavimo taisykles.

### xdb7d3d7df43
Tool says: a time limit has passed.
Details: terminas 2011-07-01 ankstesnis už priėmimo datą 2012-07-12 | limit: 2011-07-01, adopted: 2012-07-12
Adopted / register number of the citing law: Lietuvos banko valdyba 2012-07-12 nutarimas Nr. 03-147: Dėl Kolektyvinio investavimo subjektų rizikos vertinimo, valdymo ir dėl išvestinių finansinių priemonių prisiimtos rizik

---

## LIETUVOS RESPUBLIKOS TRANSPORTO LENGVATŲ ĮSTATYMO NR. VIII-1605 5, 7 STRAIPSNIŲ PAKEITIMO IR ĮSTATYMO PAPILDYMO 7^1 STRAIPSNIU ĮSTATYMAS
Citing article, whole:
1 straipsnis. 5 straipsnio pakeitimas
1. Pakeisti 5 straipsnio 1 dalies 2 punktą ir jį išdėstyti taip:
>>> „2) asmenys, kuriems nustatytas 0–25 procentų darbingumo lygis, asmenys, kuriems nustatytas didelių specialiųjų poreikių lygis, asmenys, iki 2005 m. birželio 30 d. pripažinti I grupės invalidais, ir juos lydintys asmenys (vienam asmeniui – vienas lydintysis);“.
2. Pakeisti 5 straipsnio 1 dalies 5 punktą ir jį išdėstyti taip:
>>> „5) Lietuvos Respublikos nepriklausomybės gynėjai, kuriems nustatytas 30–55 procentų darbingumo lygis arba kuriems nustatytas vidutinių specialiųjų poreikių lygis (iki 2005 m. birželio 30 d. pripažinti II ar III grupės invalidais) dėl 1991 m. sausio 11–13 d. ir po to vykdytos SSRS agresijos;“.
3. Pakeisti 5 straipsnio 2 dalies 1 punktą ir jį išdėstyti taip:
>>> „1) asmenys, kuriems nustatytas 30–55 procentų darbingumo lygis, arba asmenys, kuriems nustatytas vidutinių specialiųjų poreikių lygis (iki 2005 m. birželio 30 d. pripažinti II grupės invalidais);“.

### xc34e72dbc2e
Tool says: a time limit has passed.
Details: terminas 2005-06-30 ankstesnis už priėmimo datą 2018-06-14 | limit: 2005-06-30, adopted: 2018-06-14
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS TRANSPORTO LENGVATŲ ĮSTATYMO NR. VIII-1605 5, 7 STRAIPSNIŲ PAKEITIMO IR ĮSTATYMO PAPILDYMO 7^1 STRAIPSNIU ĮSTATYMAS

### xfe58f126ab2
Tool says: a time limit has passed.
Details: terminas 2005-06-30 ankstesnis už priėmimo datą 2018-06-14 | limit: 2005-06-30, adopted: 2018-06-14
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS TRANSPORTO LENGVATŲ ĮSTATYMO NR. VIII-1605 5, 7 STRAIPSNIŲ PAKEITIMO IR ĮSTATYMO PAPILDYMO 7^1 STRAIPSNIU ĮSTATYMAS

### x5842c331aaa
Tool says: a time limit has passed.
Details: terminas 2005-06-30 ankstesnis už priėmimo datą 2018-06-14 | limit: 2005-06-30, adopted: 2018-06-14
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS TRANSPORTO LENGVATŲ ĮSTATYMO NR. VIII-1605 5, 7 STRAIPSNIŲ PAKEITIMO IR ĮSTATYMO PAPILDYMO 7^1 STRAIPSNIU ĮSTATYMAS

---

## Lietuvos Respublikos 2013 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas
Citing article, whole:
3 straipsnis. Mokinio krepšelio dydis ir jam patvirtintų asignavimų perskirstymas
1. Mokinio krepšelis – mokymo lėšos, skirtos vienam sutartiniam mokiniui, apskaičiuojamos ir paskirstomos pagal Lietuvos Respublikos Vyriausybės (toliau – Vyriausybė) patvirtintą metodiką.
2. Mokinio krepšelio dydis 2013 metais – 3 310 litų.
3. Iš mokymui patvirtintų asignavimų tarpusavyje suderintas sumas:
1) perveda atitinkamos savivaldybės viena kitai, kai mokiniai pereina iš vienos savivaldybės finansuojamų mokyklų į kitos savivaldybės finansuojamas mokyklas, ne vėliau kaip iki liepos 1 dienos ir ne vėliau kaip iki gruodžio 1 dienos;
>>> 2) perskirsto Lietuvos Respublikos švietimo ir mokslo ministerija (toliau – Švietimo ir mokslo ministerija) atitinkamoms savivaldybėms ir mokykloms, kurių savininko teises ir pareigas įgyvendina Švietimo ir mokslo ministerija, kai mokiniai pereina iš savivaldybės finansuojamų mokyklų į mokyklas, kurių savininko teises ir pareigas įgyvendina Švietimo ir mokslo ministerija, ar atvirkščiai.
4. Mokyklų steigėjai gali perskirstyti mokinio krepšelio lėšas tarp mokyklų dėl pasikeitusio sutartinių mokinių skaičiaus pagal rugsėjo 1 dienos duomenis, įvertinę lėšų pokytį mokyklose dėl mokinių perėjimo į kito steigėjo finansuojamas mokyklas ir išmokas, susijusias su darbo santykiais.

### 0a51c601c9d0
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2013 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
155 straipsnis. Pataisų dėl įstatymo projekto pateikimas
1. Pagrindinis komitetas Seimui priimti privalo pateikti Seimo kanceliarijos Dokumentų departamento iš naujo suredaguotą įstatymo projektą. Seimo kanceliarijos Teisės departamentas taip pat pateikia išvadas dėl šio projekto. Projektai šiems Seimo kanceliarijos padaliniams turi būti perduoti ne vėliau kaip prieš 4 darbo dienas iki jų priėmimo.
>>> 2. Suredaguotas įstatymo projektas ir Seimo kanceliarijos Teisės departamento išvados turi būti užregistruoti Seimo posėdžių sekretoriate ir paskelbti Seimo interneto svetainėje ne vėliau kaip prieš 3 darbo dienas iki Seimo posėdžio.
>>> 3. Priėmimo metu svarstomos tik tos pataisos, papildymai ir išbraukimai, kuriuos, Seimo posėdžio metu posėdžio pirmininkui paskelbus, paremia ne mažiau kaip 1/5 Seimo narių. Visas siūlomas įstatymo projekto pataisas, papildymus ir išbraukimus įstatymų leidybos iniciatyvos teisę turintys asmenys turi įteikti Seimo posėdžių sekretoriatui ne vėliau kaip prieš 48 valandas iki posėdžio darbotvarkėje numatyto laiko pradėti įstatymo priėmimo procedūrą.
>>> 4. Seimo posėdžių sekretoriatas užregistruoja pataisas, papildymus ir išbraukimus ir juos paskelbia Seimo interneto svetainėje. Iki įstatymo projekto priėmimo pagrindinis komitetas turi būti įvertinęs gautas pataisas, papildymus, išbraukimus ir Seimo kanceliarijos Teisės departamento išvadas dėl įstatymo projekto.
5. Jeigu šio straipsnio 3 dalyje nustatyta tvarka yra gauta naujų pataisų, papildymų ir išbraukimų, kurių pagrindinis komitetas iki tol nebuvo svarstęs, daroma ne trumpesnė kaip 24 valandų projekto priėmimo pertrauka, per kurią pagrindiniame komitete turi būti apsvarstyti šie pasiūlymai.
6. Priėmimo metu naujos pataisos, papildymai ar išbraukimai, neatitinkantys šio straipsnio 4 dalyje nustatytų reikalavimų, nepriimami.

### 72c754cc1979
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Seimo posėdžių sekretoriatas“, kuri paskutinį teisės aktą registre priėmė 2012-06-15
Register: „Lietuvos Respublikos Seimo posėdžių sekretoriatas“ adopted 131 acts, the first 2008-05-28, the last 2012-06-15.
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

### a9ced9eea1d8
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Seimo posėdžių sekretoriatas“, kuri paskutinį teisės aktą registre priėmė 2012-06-15
Register: „Lietuvos Respublikos Seimo posėdžių sekretoriatas“ adopted 131 acts, the first 2008-05-28, the last 2012-06-15.
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

### 8bbae593e458
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Seimo posėdžių sekretoriatas“, kuri paskutinį teisės aktą registre priėmė 2012-06-15
Register: „Lietuvos Respublikos Seimo posėdžių sekretoriatas“ adopted 131 acts, the first 2008-05-28, the last 2012-06-15.
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

---

## Lietuvos Respublikos žvalgybos kontrolierių įstatymas
Citing article, whole:
28 straipsnis. Žvalgybos kontrolieriaus darbo apmokėjimas ir socialinės garantijos
1. Žvalgybos kontrolieriaus darbo užmokesčio dydis ir apmokėjimo sąlygos nustatytos Lietuvos Respublikos valstybės politikų ir valstybės pareigūnų darbo apmokėjimo įstatyme.
2. Žvalgybos kontrolierius draudžiamas valstybiniu socialiniu draudimu Lietuvos Respublikos valstybinio socialinio draudimo įstatymo nustatyta tvarka.
3. Žvalgybos kontrolieriui kasmet suteikiamos 22 darbo dienų atostogos. Žvalgybos kontrolieriui, turinčiam didesnį kaip 5 metų tarnybos Lietuvos valstybei stažą, už kiekvienų paskesnių 3 metų tarnybos stažą suteikiamos papildomos 3 darbo dienos kasmetinių atostogų, tačiau bendra kasmetinių atostogų trukmė negali būti ilgesnė kaip 37 darbo dienos. Žvalgybos kontrolierius taip pat turi teisę į Lietuvos Respublikos darbo kodekso 125 straipsnyje nustatytas tikslines ir pailgintas, papildomas atostogas. Nepanaudos kasmetinės atostogos žvalgybos kontrolieriui suteikiamos kitu laiku.
>>> 4. Pasibaigus žvalgybos kontrolieriaus įgaliojimų laikui, jam išmokama 2 mėnesių atlyginimo dydžio išeitinė išmoka. Žvalgybos kontrolieriui, atleidžiamam iš pareigų, kai jis negali eiti pareigų dėl sveikatos būklės, išmokama 3 mėnesių atlyginimo dydžio išeitinė išmoka. Žvalgybos kontrolieriui mirus, jo šeimos nariams (sutuoktiniui, partneriui, sugyventiniui, nepilnamečiams vaikams (įvaikiams), iki jiems sukaks 18 metų, taip pat vyresniems vaikams (įvaikiams), jeigu jie mokosi pagal bendrojo ugdymo programą, pagal formaliojo profesinio mokymo programą pirmajai kvalifikacijai įgyti ar studijuoja aukštojoje mokykloje pagal nuolatinės studijų formos programą (įskaitant ir akademinių atostogų laikotarpį), – iki jiems sukaks 24 metai, vaikams (įvaikiams), vyresniems kaip 18 metų, jeigu jie pripažinti neįgaliaisiais (iki 2005 m. liepos 1 d. – invalidais) iki 18 metų) išmokama 3 mėnesių atlyginimo dydžio išmoka. Šios išmokos mokamos iš Žvalgybos kontrolierių įstaigai skirtų valstybės biudžeto asignavimų. Atleidus žvalgybos kontrolierių jo paties prašymu ar kai įsiteisėja apkaltinamasis teismo nuosprendis, kuriuo žvalgybos kontrolierius pripažįstamas kaltu padaręs nusikalstamą veiką, arba įsiteisėja teismo sprendimas, kuriuo žvalgybos kontrolierius atleidžiamas nuo baudžiamosios atsakomybės, ar netenka Lietuvos Respublikos pilietybės, ar netenka teisės dirbti ar susipažinti su įslaptinta informacija, žymima slaptumo žyma „Visiškai slaptai“, ar kai ne mažiau kaip pusė visų Seimo narių pareiškia nepasitikėjimą juo, išeitinė išmoka nemokama.
5. Pasibaigus įgaliojimų laikui, žvalgybos kontrolierius turi teisę Lietuvos Respublikos teisės aktų nustatyta tvarka atkurti valstybės pareigūno, statutinio valstybės tarnautojo, karjeros valstybės tarnautojo arba įstaigos vadovo statusą.
ŠEŠTASIS SKIRSNIS
ŽVALGYBOS KONTROLIERIAUS VEIKLOS VIEŠUMAS, VERTINIMŲ IR ATASKAITŲ TEIKIMAS

### xa474444bbe9
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2021-12-23 | limit: 2005-07-01, adopted: 2021-12-23
Adopted / register number of the citing law: Lietuvos Respublikos žvalgybos kontrolierių įstatymas

---

## LIETUVOS RESPUBLIKOS SPECIALIŲJŲ ŽEMĖS NAUDOJIMO SĄLYGŲ ĮSTATYMAS
Citing article, long: the part in question whole, the rest shortened:
141 straipsnis. Įstatymo taikymas
1. Jeigu iki šio įstatymo įsigaliojimo dienos Nekilnojamojo turto registre įregistruotam žemės sklypui (jo daliai), patenkančiam (-iai) į šio įstatymo V skyriuje nurodyta […]
2. Iki šio įstatymo įsigaliojimo dienos pradėti rengti teritorijų planavimo dokumentai, žemės valdos projektai, statinių ir kitos veiklos projektai turi atitikti šio įsta […]
>>> 3. Jeigu iki šio įstatymo įsigaliojimo dienos ūkinei ir (ar) kitokiai veiklai, dėl kurios turėjo būti nustatytos šiame įstatyme nurodytos teritorijos, statybą leidžiantys dokumentai išduoti, projektai, kuriems įstatymų nustatytais atvejais tokie dokumentai neišduodami, suderinti ir ši veikla vykdoma, bet šiame įstatyme nurodytos teritorijos nenustatytos ir neįrašytos į Nekilnojamojo turto kadastrą ir Nekilnojamojo turto registrą, jas nustato Vyriausybė ar Vyriausybės įgaliota institucija Vyriausybės ar Vyriausybės įgaliotos institucijos nustatyta tvarka tvirtinamuose planuose, žemėlapiuose ir (ar) schemose. Šioms teritorijoms nustatyti žemės savininko, valstybinės ar savivaldybės žemės patikėtinio sutikimas neprivalomas. Šioje dalyje nurodytos teritorijos nustatomos ir šio įstatymo (įstatymo redakcija iki 2022 m. gruodžio 31 d.) 8 straipsnio 1 dalyje ir 9 straipsnio 2 dalyje nurodyti pranešimai ir prašymai pateikiami iki 2022 m. gruodžio 31 d. šio įstatymo (įstatymo redakcija iki 2022 m. gruodžio 31 d.) 8 straipsnio 3 dalies 6 punkte nustatyta tvarka arba, pateikus šio įstatymo (įstatymo redakcija iki 2022 m. gruodžio 31 d.) 8 straipsnio 1 dalyje nurodytą pranešimą iki 2022 m. gruodžio 31 d., gali būti pateikiami šio įstatymo 9 straipsnio 1 dalyje nurodyti prašymai. Jeigu šioje dalyje nurodytos teritorijos buvo nustatytos, bet nebuvo įrašytos į Nekilnojamojo turto kadastrą ir Nekilnojamojo turto registrą iki 2022 m. gruodžio 31 d. ir (ar) nustatomos po 2022 m. gruodžio 31 d., šio įstatymo 9 straipsnio 1 dalyje nurodyti prašymai pateikiami arba šioms teritorijoms įregistruoti reikalingi duomenys perduodami iki 2026 m. gruodžio 31 d. Pranešimus ir prašymus Nekilnojamojo turto kadastro ir Nekilnojamojo turto registro tvarkytojui pateikia asmuo, suinteresuotas ūkinės ir (ar) kitokios veiklos, dėl kurios turi būti nustatytos šiame įstatyme nurodytos teritorijos, vykdymu, o kai tokio nėra, – įstatymų ar atitinkamos srities ministro (pagal jam pavestas valdymo sritis) įgaliota institucija. Žemės savininkas, valstybinės ar savivaldybės žemės patikėtinis, taip pat fizinis ar juridinis asmuo arba kita organizacija ar jų padaliniai, naudojantys žemę pagal Nekilnojamojo turto registre įregistruotą sutartį, ir (ar) nustatytoje šiame įstatyme nurodytoje teritorijoje esančių Nekilnojamojo turto registre įregistruotų nekilnojamųjų daiktų savininkai ar patikėtiniai apie nustatytas šioje dalyje nurodytas teritorijas ir jose taikomas specialiąsias žemės naudojimo sąlygas, o asmenys, turintys teisę į kompensacijas, apie teisę kreiptis į konkretų subjektą dėl šios kompensacijos sumokėjimo informuojami šio įstatymo 11 straipsnyje nustatyta tvarka. Šioje dalyje nurodytais atvejais žemės sklypo savininkui, valstybinės ar savivaldybės žemės sklypo patikėtiniui išmokamos kompensacijos, kurių dydis apskaičiuojamas pagal žemės sklypo vidutinę rinkos vertę, nustatytą Vyriausybės nustatyta tvarka taikant masinį turto vertinimą. Šios kompensacijos nemokamos, kai dėl tų pačių ar skirtingų apribojimų taikymo buvo atlyginta, jeigu teritorija (jos dalis), dėl kurios nustatymo atsiradusių apribojimų taikymo buvo atlyginta, sutampa su naujai nustatyta šiame įstatyme nurodyta teritorija (jos dalimi), kai šiame įstatyme nurodyta teritorija nustatoma tik dėl šio žemės savininko naudai vykdomos veiklos, kitais įstatymų numatytais atvejais. Šios dalies nuostatos netaikomos nustatant sanitarinės apsaugos zonas.
4. Kai sanitarinės apsaugos zona į Nekilnojamojo turto kadastrą ir Nekilnojamojo turto registrą buvo įrašyta šio įstatymo (įstatymo redakcija iki 2022 m. gruodžio 31 d.)  […]
5. Kai sanitarinės apsaugos zona turėjo būti įrašyta į Nekilnojamojo turto kadastrą ir Nekilnojamojo turto registrą šio įstatymo (įstatymo redakcija iki 2022 m. gruodžio  […]
6. Jeigu šiame įstatyme nurodytos teritorijos turi būti nustatytos dėl ūkinės ir (ar) kitokios veiklos, kuriai vykdyti iki šio įstatymo įsigaliojimo dienos šių teritorijų […]
7. Teritorijose, kuriose iki šio įstatymo įsigaliojimo dienos buvo vykdoma ūkinė ir (ar) kitokia veikla, pastatyti statiniai ir (ar) išduoti statybą leidžiantys dokumenta […]
8. Iki šio įstatymo įsigaliojimo dienos gauti žemės savininko, valstybinės ar savivaldybės žemės patikėtinio sutikimai dėl specialiųjų žemės naudojimo sąlygų įrašymo į Ne […]
9. Kai iki šio įstatymo įsigaliojimo dienos buvo gautas žemės savininko, valstybinės ar savivaldybės žemės patikėtinio sutikimas, kuriame nebuvo aptarta informavimo apie  […]
10. Kai iki šio įstatymo įsigaliojimo dienos buvo gautas žemės savininko sutikimas, kuriame nebuvo aptartas nuostolių atlyginimas, žemės savininkas dėl nuostolių, patiria […]
11. Jeigu iki šio įstatymo įsigaliojimo dienos kituose įstatymuose ar Vyriausybės nutarimuose nurodyta teritorija, kurioje turi būti taikomos specialiosios žemės naudojim […]
12. Iki 2023 m. sausio 1 d. žemės sklypui taikomos specialiosios žemės naudojimo sąlygos taikomos ir po 2023 m. sausio 1 d., iki šiame įstatyme nurodytos teritorijos, kur […]
13. Iki šio įstatymo įsigaliojimo dienos patvirtintuose teritorijų planavimo dokumentuose, žemės valdos projektuose ir (ar) statinių, kuriems išduoti statybą leidžiantys  […]
14. Valstybės registruose, kadastruose ir (ar) valstybės informacinėse sistemose kaupiami duomenys apie teritorijas, kuriose taikomos specialiosios žemės naudojimo sąlygo […]
15. Nekilnojamojo turto kadastro ir Nekilnojamojo turto registro tvarkytojas, vadovaudamasis šiuo įstatymu, kitą dieną po jo įsigaliojimo dienos Vyriausybės įgaliotos ins […]
16. Informavimo per E. pristatymo sistemą arba elektroniniu paštu apie viešojo intereso tikslais nustatytas šio įstatymo 7 straipsnio 3 dalies 2, 3, 7, 8, 10 ir 11 punktu […]

### xd66e98fbcc8
Tool says: a time limit has passed.
Details: terminas 1992-05-11 ankstesnis už priėmimo datą 2019-06-06 | limit: 1992-05-11, adopted: 2019-06-06
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SPECIALIŲJŲ ŽEMĖS NAUDOJIMO SĄLYGŲ ĮSTATYMAS

---

## LIETUVOS RESPUBLIKOS ATSINAUJINANČIŲ IŠTEKLIŲ ENERGETIKOS ĮSTATYMO NR. XI-1375 1, 2, 3, 4, 5, 6, 11, 13, 14, 16, 17, 20, 20^1, 22, 25, 28, 29, 35, 37, 38, 39, 4
Citing article, long: the part in question whole, the rest shortened:
23 straipsnis. 38 straipsnio pakeitimas
Pakeisti 38 straipsnį ir jį išdėstyti taip:
„38 straipsnis. Biodegalų ir skystųjų bioproduktų tvarumo ir išmetamųjų šiltnamio efektą sukeliančių dujų kiekio sumažėjimo kriterijai
1. Biodegalai ir skystieji bioproduktai šio įstatymo 37 straipsnio 1 dalyje nurodytais tikslais turi atitikti šio straipsnio 2, 4, 5, 7, 8, 9, 10, 11 ir 12 dalyse nustaty […]
2. Išmetamųjų šiltnamio efektą sukeliančių dujų, susidarančių dėl biodegalų ir skystųjų bioproduktų naudojimo, kiekis, palyginti su išmetamųjų dujų, susidarančių dėl iška […]
>>> 1) mažiausiai 50 procentų, jeigu biodegalai ir transporto sektoriuje naudojamos biodujos ir skystieji bioproduktai pagaminti įrenginiuose, kurie pradėti eksploatuoti iki 2015 m. spalio 5 d.;
2) mažiausiai 60 procentų, jeigu biodegalai ir transporto sektoriuje naudojamos biodujos ir skystieji bioproduktai pagaminti įrenginiuose, kurie pradėti eksploatuoti laik […]
3) mažiausiai 65 procentais, kai biodegalai, transporto sektoriuje naudojamos biodujos ir skystieji bioproduktai pagaminti įrenginiuose, kurie pradėti eksploatuoti nuo 20 […]
4) mažiausiai 70 procentų, kai elektros energija, šilumos ir vėsumos energija pagaminta įrenginiuose, kurie naudoja biomasės kurą ir kurie pradėti eksploatuoti nuo 2021 m […]
3. Šio straipsnio 2 dalyje nurodytas išmetamųjų šiltnamio efektą sukeliančių dujų kiekio sumažėjimas dėl biodegalų, transporto sektoriuje naudojamų biodujų ir skystųjų bi […]
4. Biodegalai ir skystieji bioproduktai neturi būti pagaminti iš žaliavos, gautos užauginus žaliavai skirtus augalus labai didelės biologinės įvairovės žemėje, tai yra že […]
1) pirmykštis miškas ir kitos miškingos vietovės, tai yra miškas ir kitos miškingos vietovės, kuriose auga vietinės rūšys ir nėra aiškiai matomų žmogaus veiklos požymių,  […]
2) labai didelės biologinės įvairovės miškas ir kita medžiais apsodinta žemė, kurioje gausu rūšių ir kuri nėra nuniokota arba kuri Vyriausybės įgaliotos institucijos yra  […]
3) vietovės, nustatytos pagal konkrečios valstybės teisės aktus arba Vyriausybės įgaliotos institucijos pripažintos saugomomis gamtos apsaugos tikslais, arba saugomos vie […]
4) daugiau kaip vieno hektaro labai didelės biologinės įvairovės natūralios pievos, tai yra pievos, kurios išliktų pievomis ir be žmogaus įsikišimo ir kuriose išlikusi na […]
5) daugiau kaip vieno hektaro labai didelės biologinės įvairovės nenatūralios pievos, tai yra pievos, kurios neišliktų pievomis be žmogaus įsikišimo ir kurios pasižymi rū […]
5. Biodegalai ir skystieji bioproduktai neturi būti pagaminti iš žaliavų, gautų iš žemės, kurioje yra didelės anglies sankaupos, tai yra iš žemės, kuriai 2008 m. sausio m […]
1) šlapžemė, tai yra žemė, kuri nuolat arba didelę metų dalį yra apsemta arba permirkusi;
2) ištisai mišku apaugusi vietovė, tai yra žemė, kurioje daugiau kaip vieno hektaro plote medžiai aukštesni negu 5 metrai, o medžių lajos projekcija apima daugiau kaip 30 […]
3) žemė, kurioje daugiau kaip vieno hektaro plote medžiai aukštesni negu 5 metrai, o medžių lajos projekcija apima nuo 10 iki 30 procentų žemės ploto, arba žemė, kurioje  […]
6. Šio straipsnio 5 dalies nuostatos netaikomos, jeigu žaliavų gavimo laikotarpiu žemei taikytas toks pat apibūdinimas kaip ir 2008 m. sausio mėnesį.
7. Biodegalai ir skystieji bioproduktai neturi būti pagaminti iš žaliavų, užaugintų žemėje, kuri 2008 m. sausio mėnesį buvo durpynas, išskyrus atvejus, kai pateikiama įro […]
8. Miško biomasė, naudojama kaip žaliava biodegalams ar skystiesiems bioproduktams gaminti, turi būti paruošta teritorijoje, kuriai taikomi teisės aktai ir stebėsenos sis […]
1) miško kirtimų teisėtumą;
2) kirtaviečių miško atkūrimą;
3) vietovių, nustatytų pagal tarptautinius ar konkrečios valstybės teisės aktus arba Valstybinės saugomų teritorijų tarnybos prie Aplinkos ministerijos sprendimu, tarp jų […]
4) kirtimų vykdymą atsižvelgiant į dirvožemio kokybės ir biologinės įvairovės išsaugojimą;
5) kad atliekami miško kirtimai išlaikytų ar didintų miško produktyvumą.
9. Jeigu šio straipsnio 8 dalyje nurodytų teisės aktų ir stebėsenos sistemų nėra, teritorijose, kuriose ruošiama miško biomasė kaip žaliava biodegalų ar skystųjų bioprodu […]
1) miško kirtimų teisėtumą;
2) kirtaviečių miško atkūrimą;
3) vietovių, nustatytų pagal tarptautinius ar konkrečios valstybės teisės aktus arba Valstybinės saugomų teritorijų tarnybos prie Aplinkos ministerijos sprendimu, tarp jų […]
4) kirtimų vykdymą atsižvelgiant į dirvožemio kokybės ir biologinės įvairovės išsaugojimą;
5) kad atliekami miško kirtimai išlaikytų ar didintų miško produktyvumą.
10. Miško biomasė, naudojama kaip žaliava biodegalams ar skystiesiems bioproduktams gaminti, turi būti paruošta teritorijoje ar ekonominės integracijos regioninėje organi […]
1) yra Paryžiaus susitarimo, ratifikuoto Lietuvos Respublikos įstatymu „Dėl Paryžiaus susitarimo, priimto pagal Jungtinių Tautų Bendrąją klimato kaitos konvenciją, ratifi […]
2) pagal Jungtinių Tautų Bendrąją klimato kaitos konvenciją, ratifikuotą Lietuvos Respublikos Seimo 1995 m. vasario 23 d. nutarimu Nr. I-812 „Dėl Jungtinių Tautų Bendrosi […]
3) pagal Paryžiaus susitarimo 5 straipsnį yra priimti nacionaliniai arba kiti biomasės paruošimą reglamentuojantys teisės aktai, kuriais saugomos ir didinamos anglies san […]
11. Nesant atitikties šio straipsnio 10 dalyje nurodytiems kriterijams, teritorijose, kuriose ruošiama miško biomasė kaip žaliava biodegalų ir skystųjų bioproduktų gamyba […]
12. Nustatant didelę netiesioginio žemės paskirties naudojimo keitimo riziką keliančias pradines žaliavas, kurių auginimo teritorija plečiama į teritorijas, kuriose yra d […]

### x3ce1c442fc4
Tool says: a time limit has passed.
Details: terminas 2015-10-05 ankstesnis už priėmimo datą 2020-04-28 | limit: 2015-10-05, adopted: 2020-04-28
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ATSINAUJINANČIŲ IŠTEKLIŲ ENERGETIKOS ĮSTATYMO NR. XI-1375 1, 2, 3, 4, 5, 6, 11, 13, 14, 16, 17, 20, 20^1, 22, 25, 28, 29, 35, 37, 38, 39, 46, 48, 49, 55, 58, 59, 60, 61, 62, 63, 6

---

## LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 1, 2, 5, 6, 10, 13, 20, 23, 35, 36, 38, 39, 40, 41, 58, 59 STRAIPSNIŲ, III SKYRIAUS IR ĮSTAT
Citing article, whole:
5 straipsnis. 10 straipsnio pakeitimas
1. Pakeisti 10 straipsnio 5 dalį ir ją išdėstyti taip:
>>> „5. Į stažą, skiriant ir naujinant senatvės pensiją ar negalios pensiją pagal šio įstatymo nuostatas, kalendorine trukme, bet ne ilgiau, negu asmuo sukako senatvės pensijos amžių, įskaitomi pagal Lietuvos Respublikos valstybinių socialinio draudimo pensijų įstatymą (toliau – Pensijų įstatymas), pagal pensijų įstatymus, galiojusius Lietuvos Respublikoje iki 1994 m. gruodžio 31 d., paskirtų netekto darbingumo (invalidumo) pensijų ir pagal šį įstatymą paskirtos negalios pensijos gavimo metai (ar jų dalis, jeigu pensiją asmuo gavo ne visus metus).“
2. Pakeisti 10 straipsnio 7 dalį ir ją išdėstyti taip:
>>> „7. Laikotarpiai, buvę iki Pensijų įstatymo įsigaliojimo, tai yra iki 1994 m. gruodžio 31 d., kurie yra prilyginami stažui, skiriant senatvės pensiją ar negalios pensiją pagal šio įstatymo nuostatas ir tikslinant iki šio įstatymo įsigaliojimo paskirtų senatvės ir netekto darbingumo (invalidumo) pensijų dydžius (šio įstatymo 50 straipsnis), nurodyti šio įstatymo 2 priede. Šie laikotarpiai į stažą įskaitomi kalendorine trukme.“

### xb25aa0d2aee
Tool says: a time limit has passed.
Details: terminas 1994-12-31 ankstesnis už priėmimo datą 2023-12-14 | limit: 1994-12-31, adopted: 2023-12-14
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 1, 2, 5, 6, 10, 13, 20, 23, 35, 36, 38, 39, 40, 41, 58, 59 STRAIPSNIŲ, III SKYRIAUS IR ĮSTATYMO 3, 6 PRIEDŲ PAKEITIMO ĮSTATYMAS

### x9b66c265631
Tool says: a time limit has passed.
Details: terminas 1994-12-31 ankstesnis už priėmimo datą 2023-12-14 | limit: 1994-12-31, adopted: 2023-12-14
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 1, 2, 5, 6, 10, 13, 20, 23, 35, 36, 38, 39, 40, 41, 58, 59 STRAIPSNIŲ, III SKYRIAUS IR ĮSTATYMO 3, 6 PRIEDŲ PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos finansinių priemonių rinkų įstatymas
Citing article, whole:
104 straipsnis. Finansų maklerio įmonės laikinojo administratoriaus skyrimas
>>> 1. Finansų maklerio įmonės, kuriai taikomas šio įstatymo [[14 straipsnio 2 dalyje]] nurodytas reikalavimas, laikinojo administratoriaus skyrimui ir veiklai mutatis mutandis taikomos Bankų įstatymo 75^1 nuostatos.
>>> 2. Skiriant finansų maklerio įmonės laikinąjį administratorių finansų maklerio įmonei, kuriai taikomas šio įstatymo [[14 straipsnio 2 dalyje]] nurodytas reikalavimas ir kuri priklauso finansinei grupei, mutatis mutandis taikomos Bankų įstatymo 75^2 straipsnio nuostatos.

Cited law (Lietuvos Respublikos finansinių priemonių rinkų įstatymas), 14 straipsnis today:
14 straipsnis. Pradinio kapitalo reikalavimai
1. Finansų maklerio įmonės pradinis kapitalas sudaromas pagal Reglamento (ES) 2019/2033 9 straipsnio reikalavimus.
2. Finansų maklerio įmonės, kuri gali teikti vieną ar kelias šio įstatymo 3 straipsnio 26 dalies 3 ir 6 punktuose nurodytas investicines paslaugas ar vykdyti investicinę veiklą, pradinis kapitalas turi būti ne mažesnis kaip 750 tūkstančių eurų.
3. Finansų maklerio įmonės, kuri gali teikti vieną ar kelias šio įstatymo 3 straipsnio 26 dalies 1, 2, 4, 5 ir 7 punktuose nurodytas investicines paslaugas ar vykdyti investicinę veiklą, tačiau neturi teisės saugoti klientų pinigų ar jiems priklausančių finansinių priemonių, pradinis kapitalas turi būti ne mažesnis kaip 75 tūkstančiai eurų.
4. Finansų maklerio įmonės, išskyrus šio straipsnio 2, 3 ir 5 dalyse nurodytas įmones, pradinis kapitalas turi būti ne mažesnis kaip 150 tūkstančių eurų.
5. Finansų maklerio įmonės, kuri teikia investicines paslaugas ar vykdo šio įstatymo 3 straipsnio 26 dalies 9 punkte nurodytą veiklą ir turi teisę sudaryti sandorius savo sąskaita arba vykdo šią veiklą, pradinis kapitalas turi būti ne mažesnis kaip 750 tūkstančių eurų.

OLDER EDITION (2018-06-15) of the cited article:
14 straipsnis. Pradinio kapitalo reikalavimai
1. Finansų maklerio įmonės pradinį kapitalą sudaro vieno ar daugiau Reglamento (ES) Nr. 575/2013 26 straipsnio 1 dalies a–e punktuose nustatytų nuosavo kapitalo dalių suma.
2. Finansų maklerio įmonių, išskyrus nurodytas šio straipsnio 3, 4 ir 6 dalyse, pradinis kapitalas turi būti ne mažesnis kaip 730 tūkstančių eurų.
3. Finansų maklerio įmonių, kurios neturi teisės teikti šio įstatymo 3 straipsnio 26 dalies 3 arba 6 punkte nurodytų investicinių paslaugų, bet saugo klientų pinigus arba finansines priemones ir teikia vieną arba kelias šio įstatymo 3 straipsnio 26 dalies 1, 2, 4, 5 ir 7 punktuose nurodytas investicines paslaugas, pradinis kapitalas turi būti ne mažesnis kaip 125 tūkstančiai eurų.
4. Finansų maklerio įmonių, kurios gali teikti vieną ar kelias šio įstatymo 3 straipsnio 26 dalies 1, 4, 5 ir 7 punktuose nurodytas investicines paslaugas, tačiau neturi teisės teikti šio įstatymo 3 straipsnio 26 dalies 3 arba 6 punkte nurodytų investicinių paslaugų, taip pat neturi teisės saugoti klientų pinigų ar finansinių priemonių, pradinis kapitalas turi būti ne mažesnis kaip 50 tūkstančių eurų.
5. Pagal šio straipsnio 3 ir 4 dalis nustatant pradinio kapitalo dydį, finansinių priemonių pozicijų turėjimas, siekiant investuoti nuosavas lėšas, nelaikomas šio įstatymo 3 straipsnio 26 dalies 3 punkte nurodyta investicine paslauga.
6. Reglamento (ES) Nr. 575/2013 4 straipsnio 1 dalies 2 punkto c papunktyje nurodytos finansų maklerio įmonės turi tenkinti vieną iš šių reikalavimų:
1) turėti 50 tūkstančių eurų pradinį kapitalą;
2) turėti profesinės civilinės atsakomybės draudimą, galiojantį visą jų veiklos laikotarpį visoje Europos Sąjungos teritorijoje, ar kitą panašią atsakomybės už žalą apsaugą, siekiančią bent 1 milijoną eurų vienam draudžiamajam įvykiui ir 1,5 milijono eurų visiems draudžiamiesiems įvykiams per metus;
3) turėti pradinio kapitalo ir profesinės civilinės atsakomybės draudimo derinį, atitinkantį šios dalies 1 arba 2 punkte nurodytos apsaugos lygį.
7. Jeigu Reglamento (ES) Nr. 575/2013 4 straipsnio 1 dalies 2 punkto c papunktyje nurodyta įmonė taip pat vykdo draudimo ir perdraudimo tarpininkavimo veiklą Draudimo įstatymo nustatyta tvarka, ji, be šiai veiklai Draudimo įstatyme nustatytų reikalavimų, papildomai turi tenkinti vieną iš šių reikalavimų:
1) turėti 25 tūkstančių eurų pradinį kapitalą;
2) turėti profesinės civilinės atsakomybės draudimą, galiojantį visą jos veiklos laikotarpį visoje Europos Sąjungos teritorijoje, ar kitą panašią atsakomybės už žalą apsaugą, siekiančią bent 500 tūkstančių eurų vienam draudžiamajam įvykiui ir 750 tūkstančių eurų visiems draudžiamiesiems įvykiams per metus;
3) turėti pradinio kapitalo ir profesinės civilinės atsakomybės draudimo derinį, atitinkantį šios dalies 1 arba 2 punkte nurodytos apsaugos lygį.
8. Vietos įmonės turi turėti 50 tūkstančių eurų pradinį kapitalą, jeigu jos teikia investicines paslaugas kitose Europos Sąjungos valstybėse narėse per įsteigtą filialą arba jo neįsteigusios.

OLDER EDITION (2018-06-15) of the citing provision (104 str. 1 d.):
1. Finansų maklerio įmonės, kuriai taikomas šio įstatymo 14 straipsnio 2 dalyje nurodytas reikalavimas, laikinojo administratoriaus skyrimui ir veiklai mutatis mutandis taikomos Bankų įstatymo 75^1 nuostatos.

OLDER EDITION (2018-06-15) of the citing provision (104 str. 2 d.):
2. Skiriant finansų maklerio įmonės laikinąjį administratorių finansų maklerio įmonei, kuriai taikomas šio įstatymo 14 straipsnio 2 dalyje nurodytas reikalavimas ir kuri priklauso finansinei grupei, mutatis mutandis taikomos Bankų įstatymo 75^2 straipsnio nuostatos.

### 67bac6059cc9
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „14 straipsnio 2 dalyje“ veda į  finansinių priemonių rinkų įstatymas 14 str. 2 d., bet tekstas, kuris ten buvo 2018-06-15 redakcijoje, dabar yra 14 str. 4 d.
Reference: „14 straipsnio 2 dalyje“ at 104 str. 1 d.
Adopted / register number of the citing law: Lietuvos Respublikos finansinių priemonių rinkų įstatymas

### 43290eeddcd1
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „14 straipsnio 2 dalyje“ veda į  finansinių priemonių rinkų įstatymas 14 str. 2 d., bet tekstas, kuris ten buvo 2018-06-15 redakcijoje, dabar yra 14 str. 4 d.
Reference: „14 straipsnio 2 dalyje“ at 104 str. 2 d.
Adopted / register number of the citing law: Lietuvos Respublikos finansinių priemonių rinkų įstatymas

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
>>> 1) iki 6 mėnesių per nepertraukiamą 18 mėnesių laikotarpį nuo pirmos įdarbinimo subsidijuojant dienos šio įstatymo 41 straipsnio 2 dalyje nustatytu atveju, jeigu darbo sutartis sudaryta su asmenimis, nurodytais šio įstatymo 25 straipsnio 3–9 punktuose, arba jeigu darbo sutartis sudaryta su asmenimis, nurodytais šio įstatymo 25 straipsnio 13 punkte, arba jeigu, nepasibaigus šiam subsidijos darbo užmokesčiui mokėjimo terminui, pasikeitė asmens dalyvumo lygis (iki 2023 m. gruodžio 31 d. – darbingumo lygis) arba neįgalumo lygis – jam nustatytas 45–55 procentų dalyvumo lygis (iki 2023 m. gruodžio 31 d. – 45–55 procentų darbingumo lygis) arba lengvo neįgalumo lygis (iki 2023 m. gruodžio 31 d. – lengvas neįgalumo lygis). Į nurodytą subsidijos mokėjimo terminą neįskaičiuojamas laikotarpis, kai subsidija darbo užmokesčiui buvo mokama šio įstatymo 41 straipsnio 3 dalyje nustatytu atveju;
>>> 2) iki 36 mėnesių per nepertraukiamą 48 mėnesių laikotarpį nuo pirmos įdarbinimo subsidijuojant dienos šio įstatymo 41 straipsnio 2 dalyje nustatytu atveju, jeigu darbo sutartis sudaryta su asmenimis, nurodytais šio įstatymo 25 straipsnio 2 punkte, arba jeigu darbo sutartis sudaryta su asmenimis, nurodytais šio įstatymo 25 straipsnio 12 punkte, arba jeigu, nepasibaigus šiam subsidijos darbo užmokesčiui mokėjimo terminui, pasikeitė asmens dalyvumo lygis (iki 2023 m. gruodžio 31 d. – darbingumo lygis) arba neįgalumo lygis – jam nustatytas 30–40 procentų dalyvumo lygis (iki 2023 m. gruodžio 31 d. – 30–40 procentų darbingumo lygis) arba vidutinio neįgalumo lygis (iki 2023 m. gruodžio 31 d. – vidutinis neįgalumo lygis). Į nurodytą subsidijos mokėjimo terminą neįskaičiuojamas laikotarpis, kai subsidija darbo užmokesčiui buvo mokama šio įstatymo 41 straipsnio 3 dalyje nustatytu atveju;
>>> 3) neterminuotai per visą darbo laikotarpį, jeigu šio įstatymo 41 straipsnio 2 dalyje nustatytu atveju įdarbinami asmenys, nurodyti šio įstatymo 25 straipsnio 1 punkte, arba jeigu darbo sutartis sudaryta su asmenimis, nurodytais šio įstatymo 25 straipsnio 11 punkte, arba jeigu subsidijos darbo užmokesčiui mokėjimo laikotarpiu pasikeitė asmens dalyvumo lygis (iki 2023 m. gruodžio 31 d. – darbingumo lygis) arba neįgalumo lygis – jam nustatytas iki 25 procentų dalyvumo lygis (iki 2023 m. gruodžio 31 d. – 0–25 procentų darbingumo lygis) arba sunkaus neįgalumo lygis (iki 2023 m. gruodžio 31 d. – sunkus neįgalumo lygis);
4) už laikotarpį, kurį Lietuvos Respublikos Vyriausybė buvo paskelbusi ekstremaliąją situaciją ir karantiną šio įstatymo 41 straipsnio 3 dalyje nustatytu atveju.“

### xcf8b68ee78c
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-05-16 | limit: 2023-12-31, adopted: 2024-05-16
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 STRAIPSNIŲ, IV SKYRIAUS PAKEITIMO IR ĮSTAT

### xe7f896b170b
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-05-16 | limit: 2023-12-31, adopted: 2024-05-16
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 STRAIPSNIŲ, IV SKYRIAUS PAKEITIMO IR ĮSTAT

### xe9bad35f487
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-05-16 | limit: 2023-12-31, adopted: 2024-05-16
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 STRAIPSNIŲ, IV SKYRIAUS PAKEITIMO IR ĮSTAT

### xd6b3cc101c3
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-05-16 | limit: 2023-12-31, adopted: 2024-05-16
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 STRAIPSNIŲ, IV SKYRIAUS PAKEITIMO IR ĮSTAT

### x2d4a28f149c
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-05-16 | limit: 2023-12-31, adopted: 2024-05-16
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 STRAIPSNIŲ, IV SKYRIAUS PAKEITIMO IR ĮSTAT

### xfc87496e0e1
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-05-16 | limit: 2023-12-31, adopted: 2024-05-16
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 STRAIPSNIŲ, IV SKYRIAUS PAKEITIMO IR ĮSTAT

### xe73d91dd6c7
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-05-16 | limit: 2023-12-31, adopted: 2024-05-16
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 STRAIPSNIŲ, IV SKYRIAUS PAKEITIMO IR ĮSTAT

### xa1fbfb4ee2c
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-05-16 | limit: 2023-12-31, adopted: 2024-05-16
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 STRAIPSNIŲ, IV SKYRIAUS PAKEITIMO IR ĮSTAT

---

## Lietuvos Respublikos biudžetinių įstaigų darbuotojų darbo apmokėjimo ir komisijų narių atlygio už darbą įstatymas
Citing article, long: the part in question whole, the rest shortened:
9 straipsnis. Biudžetinių įstaigų darbuotojų veiklos vertinimas
1. Vertinama biudžetinių įstaigų vadovų ir darbuotojų, išskyrus mokytojus, pagalbos mokiniui specialistus ir darbininkus, praėjusių kalendorinių metų (nacionalinių ir val […]
2. Nacionalinių ir valstybinių kultūros ir meno įstaigų atlikėjų, socialinių paslaugų srities darbuotojų, sveikatos priežiūros specialistų, švietimo įstaigų vadovų, jų pa […]
3. Biudžetinės įstaigos vadovo, išskyrus švietimo įstaigos vadovą, veiklos vertinimo tikslas – nustatyta tvarka įvertinti jo kompetenciją (įgūdžius, žinias, gebėjimus) ir […]
4. Biudžetinės įstaigos darbuotojų, išskyrus biudžetinės įstaigos vadovą, veiklos vertinimo tikslas – nustatyta tvarka įvertinti jų kompetenciją (įgūdžius, žinias, gebėji […]
5. Biudžetinės įstaigos darbuotojo (taip pat ir biudžetinės įstaigos vadovo) veikla vertinama, jeigu jis ne trumpiau kaip 6 mėnesius per kalendorinius metus, kurių veikla […]
6. Biudžetinės įstaigos vadovo veiklą vertina jį į pareigas priimantis asmuo ar jo įgaliotas asmuo. Mokyklos vadovo veikla vertinama, dalyvaujant mokyklos taryboms, šviet […]
7. Biudžetinės įstaigos vadovą į pareigas priimantis asmuo ar jo įgaliotas asmuo, tiesioginis biudžetinės įstaigos darbuotojo vadovas (toliau – tiesioginis vadovas) darbu […]
1) viršijanti lūkesčius;
2) atitinkanti lūkesčius;
3) iš dalies atitinkanti lūkesčius;
4) neatitinkanti lūkesčių.
8. Jeigu biudžetinės įstaigos darbuotojo veikla įvertinama kaip atitinkanti lūkesčius, jo teisinė padėtis nesikeičia ir jo veiklos vertinimas baigiamas, išskyrus atvejus, […]
9. Jeigu biudžetinės įstaigos darbuotojo (išskyrus biudžetinės įstaigos vadovą) veikla įvertinama kaip viršijanti lūkesčius, tiesioginio vadovo rašytiniu motyvuotu pasiūl […]
1) biudžetinės įstaigos vadovui ar darbuotojui pagal darbo apmokėjimo sistemą gali būti nustatomas ne mažiau kaip 0,06 didesnis pareiginės algos koeficientas, kuris negal […]
2) biudžetinės įstaigos vadovui ar darbuotojui darbo apmokėjimo sistemoje nustatyta tvarka gali būti taikoma viena ar kelios šio įstatymo 10 straipsnio 2 dalies 2–6 punkt […]
3) biudžetinės įstaigos darbuotojas (išskyrus biudžetinės įstaigos vadovą) gali būti perkeliamas į toje pačioje biudžetinėje įstaigoje esančias aukštesnes biudžetinės įst […]
10. Jeigu biudžetinės įstaigos vadovo ar darbuotojo veikla įvertinama kaip iš dalies atitinkanti lūkesčius, jo teisinė padėtis nesikeičia, tačiau biudžetinės įstaigos vad […]
11. Kai biudžetinės įstaigos darbuotojo (išskyrus biudžetinės įstaigos vadovą) veikla įvertinama kaip neatitinkanti lūkesčių, tiesioginio vadovo rašytiniu motyvuotu pasiū […]
1) biudžetinės įstaigos vadovui ar darbuotojui, atsižvelgiant į darbo apmokėjimo sistemos nuostatas, gali būti nustatomas mažesnis pareiginės algos koeficientas, taikant  […]
2) biudžetinės įstaigos vadovas ar darbuotojas gali būti perkeliamas į toje pačioje biudžetinėje įstaigoje esančias žemesnes pareigas, kurios įstaigos darbo apmokėjimo si […]
3) gali būti sudaromas ne trumpesnės negu 2 mėnesių ir ne ilgesnės negu 6 mėnesių trukmės biudžetinės įstaigos vadovo ar darbuotojo veiklos gerinimo planas. Jeigu, pasiba […]
>>> 12. Neeilinis biudžetinės įstaigos darbuotojo veiklos vertinimas šio straipsnio [[13 dalyje]] nustatyta tvarka atliekamas biudžetinės įstaigos vadovą ar darbuotoją į pareigas priimančio asmens sprendimu šiais atvejais:
1) tiesioginio vadovo rašytiniu motyvuotu pasiūlymu, susijusiu su biudžetinės įstaigos darbuotojo veiklos rezultatais;
2) biudžetinės įstaigos darbuotojo prašymu nustatyti jam didesnį pareiginės algos koeficientą;
3) biudžetinės įstaigos darbuotojo prašymu perkelti jį į toje pačioje biudžetinėje įstaigoje esančias aukštesnes (išskyrus biudžetinės įstaigos vadovo ar jo pavaduotojo) pareigas, kurios įstaigos darbo apmokėjimo sistemoje priskirtos aukštesniam pareigybių lygmeniui (pakopai);
4) jeigu biudžetinės įstaigos darbuotojo veikla buvo įvertinta kaip neatitinkanti lūkesčių ir buvo sudarytas jo veiklos gerinimo planas.
13. Neeilinis biudžetinės įstaigos darbuotojo veiklos vertinimas gali būti atliekamas šio straipsnio 12 dalyje nustatytais atvejais ne dažniau kaip vieną kartą per kalend […]
14. Biudžetinės įstaigos darbuotojas, nesutinkantis su tiesioginio vadovo pateiktu veiklos vertinimu, turi teisę kreiptis į biudžetinės įstaigos darbuotoją į pareigas pri […]
15. Biudžetinių įstaigų darbuotojų veiklos vertinimo tvarkos ypatumai taip pat gali būti nustatyti kolektyvinėse sutartyse arba darbo apmokėjimo sistemose.

### 5ed20a1a09be
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 9 str. 12 d. siunčia į 9 str. 13 d., o 9 str. 13 d. ( biudžetinių įstaigų darbuotojų darbo apmokėjimo i) siunčia atgal į 9 str. 12 d.
Reference: „13 dalyje“ at 9 str. 12 d.
The other provision (9 str. 13 d.): Neeilinis biudžetinės įstaigos darbuotojo veiklos vertinimas gali būti atliekamas šio straipsnio 12 dalyje nustatytais atvejais ne dažniau kaip vieną kartą per kalendorinius metus, jeigu nuo biudžetinės įstaigos darbuotojo eilinio veiklos vertinimo praėjo ne mažiau kaip 6 mėnesiai, išskyrus atvejus, kai yra nustatytas trumpesnės trukmės biudžetinės įstaigos darbuotojo veiklos gerinimo planas arba kai biudžetinės įstaigos darbuotojas ne trumpiau kaip 6 mėnesius per kalendorinius metus ėjo pareiga
Adopted / register number of the citing law: Lietuvos Respublikos biudžetinių įstaigų darbuotojų darbo apmokėjimo ir komisijų narių atlygio už darbą įstatymas

---

## Lietuvos Respublikos prokuratūros įstatymas
Citing article, whole:
37 straipsnis. Laikinas prokuroro perkėlimas į kitą prokuratūrą, kitą tos pačios prokuratūros padalinį ar kitas prokuroro pareigas
>>> 1. Generalinis prokuroras (jo pavaduotojas) tarnybinio būtinumo atvejais gali be prokuroro sutikimo laikinai perkelti jį į bet kurią prokuratūrą, kitą tos pačios prokuratūros padalinį ar kitas prokuroro pareigas. Sprendžiant dėl prokuroro perkėlimo, įvertinama perkeliamo prokuroro kvalifikacija, darbo stažas, specializacija, atstumas iki vietovės, kurios teritorijoje esančioje prokuratūroje ar jos padalinyje yra laisva prokuroro vieta, prokuroro nuomonė ir argumentai dėl galimo perkėlimo, taip pat kitos esminės aplinkybės. Šioje dalyje nustatyta tvarka prokuroro perkėlimas negali trukti ilgiau kaip vienerius metus per trejus tarnybos prokuratūroje metus.
>>> 2. Generalinis prokuroras (jo pavaduotojas) į prokuroro, kuris dėl svarbių priežasčių negali eiti pareigų (serga ar yra kita svarbi priežastis), pareigas gali laikinai perkelti kitą prokurorą jo sutikimu, iki grįš negalintis eiti pareigų prokuroras.
3. Šio straipsnio nustatyta tvarka perkeltam prokurorui mokamas ne mažesnis kaip iki perkėlimo nustatytas atlyginimas, taip pat Vyriausybės nustatyta tvarka kompensuojamos su perkėlimu susijusios išlaidos.

### c9e273d8dacb
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos generalinis prokuroras“, kuri paskutinį teisės aktą registre priėmė 2013-11-13
Register: „Lietuvos Respublikos generalinis prokuroras“ adopted 82 acts, the first 1999-12-29, the last 2013-11-13.
Adopted / register number of the citing law: Lietuvos Respublikos prokuratūros įstatymas

### d95259d268ed
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos generalinis prokuroras“, kuri paskutinį teisės aktą registre priėmė 2013-11-13
Register: „Lietuvos Respublikos generalinis prokuroras“ adopted 82 acts, the first 1999-12-29, the last 2013-11-13.
Adopted / register number of the citing law: Lietuvos Respublikos prokuratūros įstatymas

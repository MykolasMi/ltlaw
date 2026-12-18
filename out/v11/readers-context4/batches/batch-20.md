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

## Lietuvos Respublikos valstybės vėliavos ir kitų vėliavų įstatymas
Citing article, whole:
5 straipsnis. Lietuvos valstybės vėliavos iškėlimo vietos ir progos
1. Lietuvos valstybės vėliava nuolat iškeliama prie, virš ar ant šių pastatų:
1) Lietuvos Respublikos Seimo;
2) Respublikos Prezidento rezidencijos;
3) Lietuvos Respublikos Vyriausybės ir ministerijų;
4) Lietuvos Respublikos Konstitucinio Teismo;
5) Lietuvos Respublikos teismų;
6) Lietuvos Respublikos generalinės prokuratūros ir teritorinių prokuratūrų;
7) Lietuvos banko;
8) Lietuvos Respublikos vyriausiosios rinkimų komisijos;
9) Gedimino pilies bokšte Vilniuje;
10) Signatarų namų Vilniuje;
11) kuriuose posėdžiauja savivaldybės taryba;
12) pasienio kontrolės punktuose – tarptautiniuose oro uostuose, atviruose tarptautinei laivybai jūrų ir upių (vidaus vandenų) uostuose, geležinkelio stotyse ar prie automobilių kelių Lietuvos Respublikos Vyriausybės nutarimu įsteigtose vietose, kuriose patikrinimą atlieka Valstybės sienos apsaugos tarnyba prie Lietuvos Respublikos vidaus reikalų ministerijos, muitinė ir kitos įgaliotos valstybės institucijos.
2. Valstybės švenčių dienomis Lietuvos valstybės vėliava keliama prie, virš ar ant šių pastatų: prie kitų valstybės ir savivaldybių institucijų bei įstaigų, kitų įstaigų, įmonių ir organizacijų, nesvarbu, kokia jų nuosavybės forma, taip pat gyvenamųjų namų, išskyrus gyvenamuosius namus, kuriuose nėra nuolat gyvenama.
3. Lietuvos valstybės vėliava taip pat keliama:
1) prie, virš ar ant Lietuvos Respublikos diplomatinių atstovybių, konsulinių įstaigų ir šių atstovybių bei įstaigų padalinių, taip pat specialiųjų misijų, esančių užsienio valstybėse pastatų, – pagal tarptautinės teisės normas, diplomatinio protokolo reikalavimus ir buvimo valstybės tradicijas;
2) prie, virš ar ant valstybinių aukštųjų, aukštesniųjų, valstybės ir savivaldybių bendrojo lavinimo mokyklų pastatų – paprastai prasidėjus mokslo metams ir nuleidžiama jiems pasibaigus;
3) savarankiškų karinių dalinių teritorijose – krašto apsaugos ministro nustatyta tvarka;
4) laivuose, įregistruotuose Lietuvos Respublikoje;
5) laivuose, įplaukusiuose į Lietuvos Respublikos teritorinius vandenis, uostus;
6) prie, virš ar ant pastatų, kuriuose vyksta balsavimas, rinkimų į Lietuvos Respublikos Seimą, savivaldybių tarybas ar Europos Parlamentą ir Respublikos Prezidento rinkimų dieną, taip pat balsavimo referendume dieną.
4. Fiziniai ir juridiniai asmenys taip pat gali savo nuožiūra (išskyrus šio straipsnio 1, 2 ir 3 dalyse numatytus atvejus) naudoti (kelti, pastatyti) Lietuvos valstybės vėliavą ir (arba) vėliavėles laikydamiesi vėliavų naudojimo principų ir tik tokiu būdu, kad nebūtų parodyta nepagarba šioms vėliavoms.
5. Lietuvos valstybės vėliava gali būti keliama:
1) tarptautinių viešųjų renginių vietose kartu su kitomis vėliavomis – pagal tarptautinio protokolo reikalavimus;
2) sporto arenose – per Lietuvos Respublikos čempionatus ir pirmenybes, tarptautines sporto varžybas, kuriose dalyvauja Lietuvos nacionalinės rinktinės, ir per tarptautinių varžybų nugalėtojų, atstovaujančių Lietuvos Respublikos sporto rinktinėms, apdovanojimo ceremonijas;
3) atmintinomis dienomis ar viešųjų renginių proga – Lietuvos Respublikos Vyriausybės ar jos įgaliotos institucijos nustatyta tvarka.
6. Lietuvos valstybės vėliava nuolat pastatoma:
1) Lietuvos Respublikos Seimo posėdžių salėje;
2) Lietuvos Respublikos Vyriausybės posėdžių salėje;
3) Lietuvos Respublikos Konstitucinio Teismo posėdžių salėje;
4) Lietuvos Respublikos Aukščiausiojo Teismo ir kitų teismų posėdžių salėse;
5) Lietuvos Respublikos Seimo Pirmininko, Seimo Pirmininko pavaduotojų darbo kabinetuose;
6) Respublikos Prezidento rezidencijos darbo kabinete bei kitose Respublikos Prezidento rezidencijos patalpose, skirtose ar naudojamose oficialioms ceremonijoms ar renginiams;
7) Lietuvos Respublikos Ministro Pirmininko ir ministrų darbo kabinetuose;
>>> 8) Lietuvos Respublikos Konstitucinio Teismo pirmininko ir teisėjų darbo kabinetuose;
9) Lietuvos Respublikos Aukščiausiojo Teismo pirmininko ir kitų teismų pirmininkų darbo kabinetuose;
10) Lietuvos Respublikos generalinio prokuroro, prokuratūrų vyriausiųjų prokurorų darbo kabinetuose;
11) Lietuvos Respublikos vyriausiosios rinkimų komisijos pirmininko darbo kabinete;
12) Lietuvos Respublikos kariuomenės karinių dalinių vadų darbo kabinetuose;
13) Lietuvos Respublikos diplomatinių atstovybių, konsulinių įstaigų, specialiųjų misijų, esančių užsienio valstybėse, vadovų darbo kabinetuose.
7. Lietuvos valstybės vėliava gali būti pastatoma patalpose, kuriose tuo metu vyksta valstybės ar savivaldybių institucijos rengiami oficialūs renginiai arba kiti oficialūs renginiai, kuriuose dalyvauja Seimo Pirmininkas, Respublikos Prezidentas ar Ministras Pirmininkas.
8. Laidojant Respublikos Prezidentą, Lietuvos Nepriklausomybės Akto signatarą, Seimo ar Vyriausybės narį, kitą Vyriausybės nustatyta tvarka pripažintą Lietuvos Respublikai nusipelniusį asmenį, taip pat asmenį, kuris žuvo atlikdamas savo tarnybinę pareigą ar gelbėdamas žūvančius, karstas su mirusiojo palaikais uždengiamas Lietuvos valstybės vėliavos audeklu, kuris, palaidojus mirusįjį, sulankstomas ir perduodamas mirusiojo giminėms (artimiesiems).

### ca6156f5c769
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos valstybės vėliavos ir kitų vėliavų įstatymas

---

## Lietuvos Respublikos viešųjų ir privačių interesų derinimo įstatymas
Citing article, whole:
4 straipsnis. Privačių interesų deklaracija
1. Privatūs interesai deklaruojami Vyriausiajai tarnybinės etikos komisijai (toliau – VTEK) arba kitiems šio įstatymo 5 straipsnyje nurodytiems subjektams pateikiant privačių interesų deklaraciją (toliau – deklaracija). Už deklaracijoje pateiktų duomenų tikrumą atsako deklaruojantis asmuo.
2. Valstybės ir savivaldybių institucijų ir įstaigų, kitų viešojo sektoriaus subjektų ir šio įstatymo 2 straipsnio 5 dalyje nurodytų juridinių asmenų, kuriuose dirba deklaruojantys asmenys, (toliau visi kartu – institucijos ir įstaigos) vadovai ar jų įgalioti asmenys informuoja į pareigas renkamus, priimamus ir skiriamus asmenis ir asmenis, kuriems privaloma deklaruoti privačius interesus kitais pagrindais (deklaruojančio asmens statusą turintis asmuo), apie pareigą pateikti deklaraciją. Deklaruojantis asmuo apie šią pareigą informuojamas priėmimo, skyrimo į pareigas ar deklaruojančio asmens statuso įgijimo metu.
3. Šio įstatymo nuostatos dėl privačių interesų deklaravimo ir šio įstatymo 11 ir 13 straipsniai taip pat taikomi:
1) politinių partijų pirmininkams ir pirmininkų pavaduotojams;
2) valstybės politikų visuomeniniams konsultantams, padėjėjams, patarėjams;
3) Lietuvos Respublikos Seimo komitetų patvirtintiems ekspertams;
4) ministerijų kolegijų nariams;
5) biudžetinių įstaigų stebėtojų tarybų nariams;
6) akcinių bendrovių ir uždarųjų akcinių bendrovių, kurių akcijos, suteikiančios daugiau kaip 1/2 balsų visuotiniame akcininkų susirinkime, nuosavybės teise priklauso valstybei ar savivaldybei (savivaldybėms), šių bendrovių patronuojamųjų (dukterinių) akcinių bendrovių ar uždarųjų akcinių bendrovių stebėtojų tarybų, valdybų nariams, struktūrinių padalinių vadovams ir jų pavaduotojams;
7) valstybės ar savivaldybių įmonių valdybų nariams;
8) viešųjų įstaigų, kurių savininkė ar dalininkė yra valstybė ar savivaldybė, valdybų ar kitų kolegialių valdymo organų nariams;
>>> 9) Privalomojo sveikatos draudimo tarybos nariams, Privalomojo sveikatos draudimo tarybos visuomeniniams patarėjams, Nacionalinės sveikatos tarybos nariams, gydytojams, odontologams ir farmacijos specialistams, dirbantiems asmens sveikatos priežiūros ar vaistinės veiklos licenciją turinčiose biudžetinėse ir viešosiose įstaigose, kurių savininkė yra valstybė ar savivaldybė, valstybės ir savivaldybių įmonėse ir įmonėse, kurių valstybei ar savivaldybei nuosavybės teise priklausančių akcijų suteikiami balsai visuotiniame akcininkų susirinkime ar turimos juridinio asmens dalyvio teisės kitų teisinių formų juridiniuose asmenyse leidžia daryti lemiamą įtaką šių juridinių asmenų veiklai;
10) perkančiosios organizacijos ar perkančiojo subjekto (toliau kartu – perkantysis subjektas) vadovams, perkančiojo subjekto pirkimų komisijų nariams, perkančiojo subjekto vadovo paskirtiems atlikti supaprastintus pirkimus asmenims, perkančiojo subjekto atliekamų pirkimų procedūrose dalyvaujantiems ekspertams, viešojo pirkimo, pirkimo, atliekamo vandentvarkos, energetikos, transporto ar pašto paslaugų srities perkančiojo subjekto, koncesijos iniciatoriams (toliau – pirkimo iniciatorius);
11) institucijos ar įstaigos sprendimu sudarytų ar valstybės pareigūnų paskirtų nuolatinių komisijų ir tarybų, turinčių viešojo administravimo įgaliojimus ir priimančių privalomo pobūdžio sprendimus nepavaldiems asmenims, nariams;
12) aukštųjų mokyklų, kurių bent vienas iš steigėjų yra valstybė ar savivaldybė, valdymo organų nariams;
13) kitiems viešojo sektoriaus subjektų darbuotojams, kurių pareigų sąrašą tvirtina institucijos ar įstaigos vadovas, suderinęs su VTEK. Į šį sąrašą gali būti įtraukiamos pareigos, kurioms priskirtos funkcijos yra susijusios su valstybės ar savivaldybių biudžetų ir valstybės pinigų fondų lėšų valdymu, valstybės ir savivaldybių turto valdymu, naudojimu ir disponavimu juo, administracinių sprendimų rengimu bei priėmimu ar viešųjų paslaugų teikimu.

### 2fd71ca05329
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Privalomojo sveikatos draudimo taryba“, kuri paskutinį teisės aktą registre priėmė 2002-04-23
Register: „Privalomojo sveikatos draudimo taryba“ adopted 36 acts, the first 1999-02-11, the last 2002-04-23.
Adopted / register number of the citing law: Lietuvos Respublikos viešųjų ir privačių interesų derinimo įstatymas

---

## LIETUVOS RESPUBLIKOS VIDAUS TARNYBOS STATUTO PAKEITIMO ĮSTATYMAS
Citing article, whole:
56 straipsnis. Vidaus tarnybos stažas ir priedas už tarnybos Lietuvos valstybei stažą
>>> 1. Pareigūno vidaus tarnybos stažas skaičiuojamas tarnybos pradžia laikant jo priėmimo į vidaus tarnybą datą ir į vidaus tarnybos stažą papildomai įskaitant (taip pat ir laikotarpius, buvusius iki 1990 m. kovo 11 d.):
1) faktinį tarnybos vidaus reikalų, krašto apsaugos, valstybės saugumo, prokuratūros sistemose, Lietuvos Respublikos specialiųjų tyrimų tarnyboje, Lietuvos Respublikos vadovybės apsaugos tarnyboje, Kalėjimų departamente prie Lietuvos Respublikos teisingumo ministerijos (toliau – Kalėjimų departamentas), jam pavaldžiose įstaigose ir valstybės įmonėse ir Lietuvos Respublikos muitinėje laiką nuo paskyrimo į pareigūno pareigas ar kario statuso įgijimo dienos;
2) darbo įstaigose ir organizacijose laiką, jeigu pareigūnas buvo nusiųstas dirbti į jas būdamas įtrauktas į Lietuvos Respublikos vidaus reikalų ministerijos, Valstybės saugumo departamento ar Lietuvos Respublikos krašto apsaugos ministerijos kadrų rezervą ar Specialiųjų tyrimų tarnybos personalo rezervą;
3) nuteisto pareigūno ar kario bausmės atlikimo laiką, jeigu vėliau jis išteisintas;
4) faktinį tarnybos kitų valstybių ginkluotosiose pajėgose, pasienio tarnyboje, vidaus reikalų ir kitose tarnybose (išskyrus tarnybą naikintojų būriuose ir batalionuose) laiką – Vyriausybės nustatyta tvarka;
5) darbo policijoje (milicijoje), Valstybės sienos apsaugos tarnyboje, vidaus tarnybos, valstybės saugumo, krašto apsaugos ir prokuratūros sistemose, Kalėjimų departamente ir jam pavaldžiose įstaigose ir valstybės įmonėse laiką darbo sutarties pagrindais, jeigu vėliau tos pareigos priskirtos pareigūno pareigoms;
6) darbo laiką, dirbtą profesionaliosios priešgaisrinės apsaugos padalinio vadovu, operatyviniu budėtoju, profilaktikos instruktoriumi, sargybos viršininku, skyrininku, ugniagesiu (gaisrininku), vairuotoju, dispečeriu, dujų ir dūmų apsaugos tarnybos meistru (priešdūminės ir priešdujinės tarnybos meistru) darbo sutarties pagrindais, jeigu vėliau šis darbuotojas buvo paskirtas statutiniu priešgaisrinės apsaugos pareigūnu;
>>> 7) vieną tarnybos ar darbo dieną Lietuvos Respublikos krašto apsaugos departamento struktūriniuose padaliniuose nuo 1990 m. balandžio 25 d. iki 1991 m. rugpjūčio 23 d., Valstybės saugumo departamento prie Lietuvos Respublikos Vyriausybės sistemoje nuo 1990 m. kovo 26 d. iki 1991 m. rugpjūčio 23 d. ir Lietuvos Respublikos Aukščiausiosios Tarybos Apsaugos skyriuje nuo 1990 m. birželio 8 d. iki 1991 m. rugpjūčio 23 d. – kaip tris tarnybos dienas;
>>> 8) pareigūnui, pradėjusiam tarnauti ar dirbti Lietuvos Respublikos krašto apsaugos sistemoje, ir asmeniui, pradėjusiam tarnauti ar dirbti Lietuvos Respublikos Aukščiausiosios Tarybos Apsaugos skyriuje iki 1991 m. gruodžio 31 d., taip pat Valstybės saugumo departamente prie Lietuvos Respublikos Vyriausybės nuo 1990 m. kovo 26 d. iki 1991 m. gruodžio 2 d. ir Lietuvos Respublikos nacionalinio saugumo tarnyboje nuo 1991 m. gruodžio 2 d. iki 1991 m. gruodžio 31 d., – 80 procentų iki šio laiko turėto darbo stažo;
9) mokymosi statutinėse profesinio mokymo įstaigose, aukštosiose, specialiosiose vidurinėse, aukštesniosiose Lietuvos Respublikos policijos (vidaus reikalų), saugumo ir karo mokyklose laiką; mokymosi tokiose pat kitų valstybių mokyklose laikas gali būti įskaitomas į vidaus tarnybos stažą Vyriausybės nustatyta tvarka; į vidaus tarnybos stažą taip pat įskaitoma pusė mokymosi kitose aukštosiose mokyklose laiko, jeigu jas baigę asmenys per 3 mėnesius raštu yra pareiškę valią stoti į vidaus tarnybą, pailginant šį 3 mėnesių laikotarpį ligos, nėštumo ir gimdymo bei tėvystės atostogų, taip pat būtinosios tarnybos kariuomenėje ar dalyvavimo kariniuose mokymuose trukme;
10) pareigūno laikinojo nedarbingumo laiką, kasmetinių, papildomų, nėštumo ir gimdymo, tėvystės, vaiko priežiūros, mokymosi, persikėlimo, nemokamų ir kitų atostogų laiką, priverstinės pravaikštos dėl neteisėto atleidimo iš pareigų laiką, taip pat buvimo Vidaus reikalų ministerijos personalo žinioje laiką;
11) vieną tarnybos dieną tarptautinių organizacijų misijose: Vyriausybės ar Lietuvos Respublikos asmenų delegavimo į tarptautines ir Europos Sąjungos institucijas ar užsienio valstybių institucijas įstatyme nurodytos deleguojančios institucijos siuntimu taikos įvedimo misijose – kaip 3 dienas, taikos palaikymo misijose ir patarėjų bei stebėtojų misijose – kaip 2 dienas;
12) pareigūno perkėlimo į karjeros valstybės tarnautojo pareigas tarnybinio būtinumo atveju laikotarpį;
13) Statuto 47 straipsnio 7 dalyje nurodytą laikotarpį;
14) pareigūno dalyvavimo Statuto 53 straipsnio 5 dalyje nurodytuose projektuose laiką.
2. Priedo už tarnybos Lietuvos valstybei stažą dydis yra 1 procentas pareiginės algos už kiekvienus metus, įskaičiuojamus į pagal šio straipsnio 1 dalyje nustatytą vidaus tarnybos stažą, į jį papildomai įskaitant Valstybės tarnybos įstatyme nustatytą valstybės tarnautojo tarnybos stažą. Priedas už tarnybos Lietuvos valstybei stažą negali viršyti 20 procentų pareiginės algos.

### x83624ea7ec5
Tool says: a time limit has passed.
Details: terminas 1990-03-11 ankstesnis už priėmimo datą 2023-12-19 | limit: 1990-03-11, adopted: 2023-12-19
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VIDAUS TARNYBOS STATUTO PAKEITIMO ĮSTATYMAS

### xd7cab4e77d3
Tool says: a time limit has passed.
Details: terminas 1991-08-23 ankstesnis už priėmimo datą 2023-12-19 | limit: 1991-08-23, adopted: 2023-12-19
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VIDAUS TARNYBOS STATUTO PAKEITIMO ĮSTATYMAS

### x19495fa452c
Tool says: a time limit has passed.
Details: terminas 1991-08-23 ankstesnis už priėmimo datą 2023-12-19 | limit: 1991-08-23, adopted: 2023-12-19
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VIDAUS TARNYBOS STATUTO PAKEITIMO ĮSTATYMAS

### xa8f0a778cd4
Tool says: a time limit has passed.
Details: terminas 1991-08-23 ankstesnis už priėmimo datą 2023-12-19 | limit: 1991-08-23, adopted: 2023-12-19
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VIDAUS TARNYBOS STATUTO PAKEITIMO ĮSTATYMAS

### x6f1809853d2
Tool says: a time limit has passed.
Details: terminas 1991-12-31 ankstesnis už priėmimo datą 2023-12-19 | limit: 1991-12-31, adopted: 2023-12-19
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VIDAUS TARNYBOS STATUTO PAKEITIMO ĮSTATYMAS

### x8aa49b52d4d
Tool says: a time limit has passed.
Details: terminas 1991-12-02 ankstesnis už priėmimo datą 2023-12-19 | limit: 1991-12-02, adopted: 2023-12-19
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VIDAUS TARNYBOS STATUTO PAKEITIMO ĮSTATYMAS

### xdd6ba556733
Tool says: a time limit has passed.
Details: terminas 1991-12-31 ankstesnis už priėmimo datą 2023-12-19 | limit: 1991-12-31, adopted: 2023-12-19
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VIDAUS TARNYBOS STATUTO PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
140 straipsnis. Iniciatorių teisė atsiimti įstatymo projektą
>>> ¶1 Įstatymo projekto iniciatoriai iki šio projekto pateikimo Seimo posėdyje turi teisę įstatymo projektą atsiimti. Apie sprendimą atsiimti įstatymo projektą iniciatoriai nedelsdami raštu praneša Seimo posėdžių sekretoriatui.

### 266d14140af8
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Seimo posėdžių sekretoriatas“, kuri paskutinį teisės aktą registre priėmė 2012-06-15
Register: „Lietuvos Respublikos Seimo posėdžių sekretoriatas“ adopted 131 acts, the first 2008-05-28, the last 2012-06-15.
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

---

## LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMAS
Citing article, whole:
48 straipsnis. Užimtumo didinimo programos
1. Užimtumui didinti gali būti rengiamos šios programos:
1) nedarbo prevencijos;
2) imigrantų, tautinių mažumų integravimo į darbo rinką;
3) šio straipsnio 2 dalyje nurodytų asmenų užimtumo didinimo;
4) kitos.
2. Užimtumo didinimo programos gali būti rengiamos asmenims, kurie yra:
1) rūpintiniai, kuriems iki pilnametystės buvo nustatyta rūpyba, kol jiems sukaks 25 metai;
2) nėščios moterys, vaiko (įvaikio) motina (įmotė) arba tėvas (įtėvis), vaiko globėjas, rūpintojas ir asmenys, faktiškai vieni auginantys vaiką (įvaikį) iki 8 metų arba vaiką (įvaikį) su negalia iki 18 metų, taip pat asmenys, prižiūrintys šeimos narius su negalia, kuriems Asmens su negalia teisių apsaugos agentūros sprendimu nustatytas individualios pagalbos teikimo išlaidų kompensacijos poreikis;
3) grįžę iš laisvės atėmimo vietų įstaigos, kai laisvės atėmimo laikotarpis buvo ilgesnis kaip 6 mėnesiai, jeigu jie kreipiasi į Užimtumo tarnybą ne vėliau kaip per 6 mėnesius nuo grįžimo iš laisvės atėmimo vietų įstaigos;
4) piniginės socialinės paramos gavėjai;
5) priklausomi nuo narkotinių, psichotropinių ir kitų psichiką veikiančių medžiagų, baigę psichologinės socialinės ir (ar) profesinės reabilitacijos programas, jeigu jie kreipiasi į Užimtumo tarnybą ne vėliau kaip per 6 mėnesius nuo psichologinės socialinės ir (ar) profesinės reabilitacijos programos baigimo;
6) prekybos žmonėmis aukos, baigusios psichologinės socialinės ir (ar) profesinės reabilitacijos programas, jeigu jos kreipiasi į Užimtumo tarnybą ne vėliau kaip per 6 mėnesius nuo psichologinės socialinės ir (ar) profesinės reabilitacijos programos baigimo;
7) grįžę į Lietuvą nuolat gyventi politiniai kaliniai ir tremtiniai bei jų šeimos nariai (sutuoktinis, vaikai (įvaikiai) iki 18 metų), jeigu jie kreipiasi į Užimtumo tarnybą ne vėliau kaip per 6 mėnesius nuo grįžimo į Lietuvą nuolat gyventi dienos;
8) turintys pabėgėlio statusą ar kuriems yra suteikta papildoma ar laikinoji apsauga arba turintys teisę gauti laikinąją apsaugą, iki sprendimo dėl laikinosios apsaugos suteikimo (nesuteikimo) priėmimo, tačiau ne ilgiau kaip laikinosios apsaugos laikotarpiu;
9) asmenys, patiriantys socialinę riziką;
10) vyresni kaip 40 metų;
11) darbo rinkai besirengiantys asmenys;
12) ilgalaikiai bedarbiai, kurių nedarbo trukmė ilgesnė kaip 12 mėnesių, skaičiuojant nuo įsiregistravimo Užimtumo tarnyboje dienos.
3. Sprendimą dėl šio straipsnio 1 dalyje nurodytų užimtumo didinimo programų rengimo ir jų finansavimo, atsižvelgdamos į jų svarbą ir paskirtį, priima Lietuvos Respublikos Vyriausybė, ministerijos ir kitos valstybės institucijos, savivaldybių institucijos ir užimtumo rėmimo politiką įgyvendinančios įstaigos, konsultuodamosi su socialiniais partneriais, organizacijų ir vietos bendruomenių atstovais, atstovaujančiais darbo ieškančių asmenų grupių interesams. Užimtumo didinimo programų rengimo ir jų finansavimo tvarką nustato Lietuvos Respublikos Vyriausybė ar jos įgaliota institucija.
4. Įgyvendinant savivaldybių patvirtintas užimtumo didinimo programas, kurioms finansuoti naudojamos specialiųjų tikslinių dotacijų savivaldybių biudžetams lėšos, jų administravimui skiriama nuo 2 iki 4 procentų užimtumo didinimo programoms skirtų lėšų. Konkretų administravimui skiriamų lėšų procento dydį iki biudžetinių metų pradžios nustato socialinės apsaugos ir darbo ministras.

### xf3ea18b060b
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2016-06-21 | limit: 2005-07-01, adopted: 2016-06-21
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMAS

---

## Lietuvos Respublikos elektroninių ryšių įstatymas
Citing article, whole:
11 straipsnis. Viešas konsultavimasis
>>> 1. Ryšių reguliavimo tarnyba Lietuvos Respublikos teisėkūros pagrindų įstatymo nustatyta tvarka viešai skelbia šio įstatymo ar jo įgyvendinamųjų teisės aktų pagrindu priimamų Ryšių reguliavimo tarnybos norminių teisės aktų, tarp jų teisės aktų, kuriais nustatomos ar keičiamos radijo dažnių (kanalų) naudojimo sąlygos pagal šio įstatymo 70 straipsnio 2 dalį ir 71 straipsnį, projektus, išskyrus šio įstatymo [[36 straipsnio 5 dalyje]] numatytą atvejį. Ryšių reguliavimo tarnyba taip pat pateikia Radijo spektro politikos grupei šio įstatymo 13 straipsnio 5 dalyje nurodytą informaciją.
2. Ryšių reguliavimo tarnyba savo interneto svetainėje viešai skelbia šio įstatymo ar jo įgyvendinamųjų teisės aktų pagrindu priimamų Ryšių reguliavimo tarnybos administracinių sprendimų, įskaitant tuos, kuriais nustatomos ar keičiamos radijo dažnių (kanalų) naudojimo sąlygos pagal šio įstatymo 70 straipsnio 2 dalį ir 71 straipsnį, projektus, turėsiančius reikšmingą poveikį atitinkamai rinkai, išskyrus atvejus, nurodytus šio įstatymo 16 straipsnio 18 dalyje, taip pat išskyrus sprendimus, kuriais išnagrinėjamas ginčas.
3. Ryšių reguliavimo tarnyba nustato suinteresuotiems asmenims ne trumpesnį kaip 30 kalendorinių dienų, išskyrus šioje dalyje ir šio straipsnio 5 dalyje nurodytus atvejus, terminą pastaboms pateikti. Šio įstatymo 60 straipsnio 5 dalies 2 punkte nurodytu atveju Ryšių reguliavimo tarnyba nustato suinteresuotiems asmenims ne trumpesnį kaip 3 mėnesių terminą pastaboms pateikti.
4. Ryšių reguliavimo tarnyba Teisėkūros pagrindų įstatymo nustatyta tvarka viešai paskelbia Ryšių reguliavimo tarnybos norminių teisės aktų, o savo interneto svetainėje – Ryšių reguliavimo tarnybos administracinių sprendimų, susijusių su visomis galutinių paslaugų gavėjų ir vartotojų teisėmis, susijusiomis su viešosiomis elektroninių ryšių paslaugomis, įskaitant lygiavertes galimybes neįgaliems paslaugų gavėjams naudotis šiomis paslaugomis, ypač kai šių klausimų sprendimas turi reikšmingą poveikį rinkai, projektus ir suteikia galutiniams paslaugų gavėjams ir vartotojams, įskaitant neįgalius paslaugų gavėjus, gamintojams, elektroninių ryšių tinklų ir (arba) paslaugų teikėjams ne trumpesnį kaip 30 kalendorinių dienų, išskyrus šio straipsnio 5 dalyje nurodytus atvejus, terminą pastaboms pateikti.
5. Ryšių reguliavimo tarnyba turi teisę šioje dalyje nurodytais atvejais motyvuotai nustatyti suinteresuotiems asmenims trumpesnį negu 30 kalendorinių dienų terminą pastaboms pateikti, kai:
1) teisės akto projektas rengiamas įgyvendinant įstatymą, kitą Seimo, Vyriausybės ar kitos institucijos priimtą teisės aktą ar Europos Sąjungos teisės aktą, kurie įsigalioja anksčiau negu per 2 mėnesius nuo jų priėmimo;
2) įstatymuose, Vyriausybės nutarimuose, kitų institucijų priimtuose teisės aktuose ar Europos Sąjungos teisės aktuose yra nustatytas trumpesnis negu 30 kalendorinių dienų terminas, per kurį turi būti priimtas teisės aktas;
3) būtina spręsti neatidėliotinus klausimus;
4) įvertinus gautas pastabas, teisės akto projektas yra pakartotinai skelbiamas pastaboms pateikti;
5) skelbiami administracinių sprendimų, kurie turi įsigalioti anksčiau negu per 30 kalendorinių dienų, projektai.
6. Ryšių reguliavimo tarnyba, priimdama sprendimus dėl tarptautinių, Europos ir kitų regioninių standartizacijos organizacijų, taip pat nacionalinių standartų privalomumo, konsultuojasi su suinteresuotais asmenimis.
7. Ryšių reguliavimo tarnyba nustato konsultavimosi taisykles, apibrėžiančias konsultacijų tvarką ir sąlygas. Informacija, susijusi su visomis tuo metu vykstančiomis konsultacijomis, skelbiama Ryšių reguliavimo tarnybos interneto svetainėje. Ryšių reguliavimo tarnyba skelbia konsultacijų rezultatus, išskyrus informaciją, kuri yra valstybės, tarnybos ar komercinė paslaptis ar kurioje yra asmens duomenų.

### fcf47bea399a
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 11 str. 1 d. siunčia į 36 str. 5 d., o 36 str. 5 d. ( elektroninių ryšių įstatymas) siunčia atgal į 11 str.
Reference: „36 straipsnio 5 dalyje“ at 11 str. 1 d.
The other provision (36 str. 5 d.): Apie numatomus pakeitimus, išskyrus atvejus, kai jie nekeičia nustatyto teisinio reglamentavimo esmės ir jiems neprieštarauja suinteresuoti ūkio subjektai, turi būti viešai paskelbta šio įstatymo 11 straipsnyje ir Ryšių reguliavimo tarnybos patvirtintų konsultavimosi taisyklių nustatyta tvarka, turi būti nurodyti pakeitimų motyvai ir suteikta galimybė suinteresuotoms šalims, įskaitant paslaugų gavėjus ir vartotojus, per terminą, kuris, išskyrus šio įstatymo 11 straipsnio 5 dalyje nurodytus atvej
Adopted / register number of the citing law: Lietuvos Respublikos elektroninių ryšių įstatymas

---

## Lietuvos Respublikos prokuratūros įstatymas
Citing article, whole:
14 straipsnis. Prokurorų pavaldumas
>>> 1. Prokurorų pavaldumą nustato šis Įstatymas ir Prokuratūros ir prokurorų kompetencijos nuostatai (toliau – Kompetencijos nuostatai). Generalinio prokuroro (jo pavaduotojo), Generalinės prokuratūros departamento (skyriaus) ar teritorinės prokuratūros vyriausiojo prokuroro (jo pavaduotojo) įsakymai, potvarkiai, nurodymai, kiti norminiai aktai, nustatantys proceso veiklos ir tarnybos organizavimo tvarką, prokurorams privalomi.
2. Prokurorai apie Generalinės prokuratūros departamento (skyriaus), teritorinės prokuratūros vyriausiojo prokuroro (jo pavaduotojo) įsakymą, kitą norminį aktą ar priimtą sprendimą, prieštaraujančius įstatymams, privalo pranešti generaliniam prokurorui (jo pavaduotojui).
3. Prokurorai, nesutikdami su Generalinės prokuratūros departamento (skyriaus) ar teritorinės prokuratūros vyriausiojo prokuroro (jo pavaduotojo) įsakymu, kitu norminiu aktu ar priimtu sprendimu, turi teisę jį apskųsti generaliniam prokurorui (jo pavaduotojui), o nesutikdami su generalinio prokuroro (jo pavaduotojo) įsakymu ar kitu norminiu aktu, įstatymų nustatyta tvarka turi teisę jį apskųsti teismui.

### 4beace8048db
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos generalinis prokuroras“, kuri paskutinį teisės aktą registre priėmė 2013-11-13
Register: „Lietuvos Respublikos generalinis prokuroras“ adopted 82 acts, the first 1999-12-29, the last 2013-11-13.
Adopted / register number of the citing law: Lietuvos Respublikos prokuratūros įstatymas

---

## Lietuvos Respublikos informacinės visuomenės paslaugų įstatymas
Citing article, whole:
40 straipsnis. Baudų skyrimas
1. Ryšių reguliavimo tarnyba skiria iki 6 procentų tarpininkavimo paslaugų teikėjo bendrųjų metinių pajamų praėjusiais finansiniais metais dydžio baudą už Reglamento (ES) 2022/2065 pažeidimus, išskyrus Reglamento (ES) 2022/2065 14 straipsnio 3 dalies, 26, 27, 28, 30, 31 ir 32 straipsnių pažeidimus.
2. Valstybinė duomenų apsaugos inspekcija skiria iki 6 procentų tarpininkavimo paslaugų teikėjo bendrųjų metinių pajamų praėjusiais finansiniais metais dydžio baudą už Reglamento (ES) 2022/2065 26 straipsnio 1 dalies d punkto ir 3 dalies, 27 straipsnio, 28 straipsnio 2 ir 3 dalių pažeidimus.
3. Valstybinė vartotojų teisių apsaugos tarnyba skiria iki 6 procentų tarpininkavimo paslaugų teikėjo bendrųjų metinių pajamų praėjusiais finansiniais metais dydžio baudą už Reglamento (ES) 2022/2065 25 straipsnio (kai paslaugos gavėjai yra fiziniai asmenys), 26 straipsnio 1 dalies a–c punktų ir 2 dalies, 30–32 straipsnių pažeidimus.
>>> 4. Žurnalistų etikos inspektoriaus tarnyba skiria iki 6 procentų tarpininkavimo paslaugų teikėjo bendrųjų metinių pajamų praėjusiais finansiniais metais dydžio baudą už Reglamento (ES) 2022/2065 14 straipsnio 3 dalies, 28 straipsnio 1 dalies pažeidimus.
5. Kompetentingos institucijos taip pat skiria iki 6 procentų tarpininkavimo paslaugų teikėjo bendrųjų metinių pajamų praėjusiais finansiniais metais dydžio baudą ir už šiuos pažeidimus:
1) tarpininkavimo paslaugų teikėjo prisiimtų įsipareigojimų nesilaikymą pagal šio įstatymo 24 straipsnio 3 dalies 1 punktą;
2) tarpininkavimo paslaugų teikėjui pateiktų nurodymų įgyvendinti taisomuosius veiksmus nevykdymą pagal šio įstatymo 24 straipsnio 3 dalies 2 punktą.
6. Kompetentingos institucijos taip pat skiria iki 1 procento tarpininkavimo paslaugų teikėjo bendrųjų metinių pajamų praėjusiais finansiniais metais dydžio baudą ir už šiuos Reglamento (ES) 2022/2065 pažeidimus:
1) neteisingos, neišsamios ar klaidinančios informacijos pateikimą;
2) atsakymo kompetentingai institucijai nepateikimą;
3) neteisingos, neišsamios ar klaidinančios informacijos neištaisymą ir nepateikimą patikrinti;
4) kompetentingos institucijos reikalavimų nesilaikymą, atliekant patikrinimą pagal šio įstatymo IX skyrių.
7. Kai pažeidimas yra mažareikšmis, kompetentingos institucijos, atsižvelgdamos į atliekant tyrimą nustatytų aplinkybių visumą ir vadovaudamosi teisingumo ir protingumo kriterijais, vietoj baudos gali skirti įspėjimą ir kartu nurodyti nutraukti pažeidimą ir įgyvendinti taisomuosius veiksmus, jei pažeidimas nėra nutrauktas.

### e44c00ed3323
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Žurnalistų etikos inspektorius“, kuri paskutinį teisės aktą registre priėmė 2013-12-18
Register: „Žurnalistų etikos inspektorius“ adopted 169 acts, the first 2001-03-07, the last 2013-12-18.
Adopted / register number of the citing law: Lietuvos Respublikos informacinės visuomenės paslaugų įstatymas

---

## Lietuvos Respublikos valstybės vidaus skolos piliečiams, turintiems teisę į kompensaciją pinigais už valstybės išperkamą žemę, miškus ir vandens telkinius, prip
Citing article, whole:
1 straipsnis. Įstatymo paskirtis
>>> ¶1 Šiuo įstatymu pripažįstama valstybės vidaus skola piliečiams, pagal Piliečių nuosavybės teisių į išlikusį nekilnojamąjį turtą atkūrimo įstatymą turintiems teisę į kompensaciją pinigais už valstybės išperkamą žemę, miškus ir vandens telkinius, bet iki 1997 m. sausio 1 d. negavusiems šios kompensacijos, ir nustatoma šios skolos padengimo tvarka.

### xc294d008834
Tool says: a time limit has passed.
Details: terminas 1997-01-01 ankstesnis už priėmimo datą 1998-05-12 | limit: 1997-01-01, adopted: 1998-05-12
Adopted / register number of the citing law: Lietuvos Respublikos valstybės vidaus skolos piliečiams, turintiems teisę į kompensaciją pinigais už valstybės išperkamą žemę, miškus ir vandens telkinius, pripažinimo ir padengimo įstatymas

---

## LIETUVOS RESPUBLIKOS PROFESIONALIESIEMS INVESTUOTOJAMS SKIRTŲ KOLEKTYVINIO INVESTAVIMO SUBJEKTŲ VALDYMO ĮMONIŲ ĮSTATYMAS
Citing article, whole:
59 straipsnis. Priežiūros institucijos bendradarbiavimas su kitomis priežiūros institucijomis
1. Asmens duomenys, kuriuos privalo tvarkyti arba ketina tvarkyti priežiūros institucija, gali būti perduodami kitos valstybės narės priežiūros institucijai arba trečiosios valstybės priežiūros institucijai vadovaujantis Europos Parlamento ir Tarybos reglamentu (ES) 2016/679 dėl fizinių asmenų apsaugos tvarkant asmens duomenis ir dėl laisvo tokių duomenų judėjimo ir kuriuo panaikinama Direktyva 95/46/EB (Bendrasis duomenų apsaugos reglamentas) (OL 2016 L 119, p. 1).
2. Apsaugos, kurią suteikia valstybė narė arba trečioji valstybė, lygio adekvatumas įvertinamas atsižvelgiant į duomenų perdavimo operacijos ar operacijų grupės aplinkybes bei duomenų pobūdį, siūlomos tvarkymo operacijos ar operacijų tikslą ir trukmę, duomenų kilmės bei paskirties valstybę ar valstybes, bendrųjų ir atskiriems sektoriams taikomų įstatymų, galiojančių trečiojoje valstybėje, nuostatas, taip pat profesines taisykles ir saugumo priemones, kurių laikomasi toje valstybėje.
3. Priežiūros institucija iš kitos valstybės narės priežiūros institucijos gautą informaciją trečiosios valstybės priežiūros institucijai atskleidžia tik tuo atveju, jeigu priežiūros institucija gavo aiškų informaciją pateikusios priežiūros institucijos sutikimą ir, jeigu taikoma, informacija atskleidžiama tik tais tikslais, dėl kurių ši priežiūros institucija davė sutikimą.
4. Iš trečiosios valstybės arba valstybės narės ar jų priežiūros institucijų gauti asmens duomenys saugomi ne ilgiau kaip 5 metus.
5. Priežiūros institucija, gavusi prašymą pateikti būtiną informaciją iš kitos valstybės narės priežiūros institucijos, privalo per 20 darbo dienų į jį atsakyti arba paprašyti šį prašymą pagrindžiančios informacijos.
6. Vykdydama priežiūrą, priežiūros institucija bendradarbiauja su kitomis valstybių narių priežiūros institucijomis, taip pat su Europos vertybinių popierių ir rinkų institucija, Europos sisteminės rizikos valdyba.
7. Priežiūros institucija gali pranešti Europos vertybinių popierių ir rinkų institucijai apie šiuos kitos valstybės narės priežiūros institucijos atmestus arba per pagrįstą terminą neįvykdytus prašymus:
1) keistis informacija;
2) atlikti patikrinimą;
3) leisti priežiūros institucijos pareigūnams dalyvauti kitos valstybės narės priežiūros institucijos pareigūnams atliekant patikrinimą.
8. Be kita ko, priežiūros institucijos bendradarbiavimui su kitomis priežiūros institucijomis mutatis mutandis taikomos Kolektyvinio investavimo subjektų įstatymo X skyriaus antrojo skirsnio nuostatos, nebent šiame įstatyme aiškiai numatyta kita tvarka.
9. Priežiūros institucija naudojasi savo įgaliojimais, siekdama bendradarbiauti net tuo atveju, kai tiriama veikla nėra Lietuvos Respublikoje galiojančių teisės aktų pažeidimas. Jeigu priežiūros institucija turi akivaizdžių ir pagrįstų priežasčių įtarti, kad Lietuvos Respublikoje neprižiūrima valdymo įmonė vykdo ar įvykdė šio įstatymo nuostatoms prieštaraujančius veiksmus, ji apie tai praneša Europos vertybinių popierių ir rinkų institucijai ir atitinkamoms valdymo įmonės buveinės ir priimančiųjų valstybių narių kompetentingoms institucijoms, suteikdama kuo tikslesnę informaciją.
X SKYRIUS
ATSAKOMYBĖ UŽ ŠIO ĮSTATYMO PAŽEIDIMUS

### xbb59c175f95
Tool says: a time limit has passed.
Details: terminas 2013-07-22 ankstesnis už priėmimo datą 2014-12-18 | limit: 2013-07-22, adopted: 2014-12-18
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS PROFESIONALIESIEMS INVESTUOTOJAMS SKIRTŲ KOLEKTYVINIO INVESTAVIMO SUBJEKTŲ VALDYMO ĮMONIŲ ĮSTATYMAS

### x320413ef722
Tool says: a time limit has passed.
Details: terminas 2013-07-22 ankstesnis už priėmimo datą 2014-12-18 | limit: 2013-07-22, adopted: 2014-12-18
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS PROFESIONALIESIEMS INVESTUOTOJAMS SKIRTŲ KOLEKTYVINIO INVESTAVIMO SUBJEKTŲ VALDYMO ĮMONIŲ ĮSTATYMAS

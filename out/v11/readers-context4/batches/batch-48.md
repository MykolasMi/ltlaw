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

## LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 ST
Citing article, whole:
10 straipsnis. 25 straipsnio pakeitimas
¶1 Pakeisti 25 straipsnį ir jį išdėstyti taip:
¶2 „25 straipsnis. Darbo rinkoje papildomai remiami asmenys
¶3 Darbo rinkoje papildomai remiamais asmenimis laikomi:
1) bedarbiai, kurie yra darbingo amžiaus asmenys su negalia, kuriems nustatytas iki 25 procentų dalyvumo lygis (iki 2023 m. gruodžio 31 d. – 0–25 procentų darbingumo lygis) arba sunkaus neįgalumo lygis (iki 2023 m. gruodžio 31 d. – sunkus neįgalumo lygis);
2) bedarbiai, kurie yra darbingo amžiaus asmenys su negalia, kuriems nustatytas 30–40 procentų dalyvumo lygis (iki 2023 m. gruodžio 31 d. – 30–40 procentų darbingumo lygis) arba vidutinio neįgalumo lygis (iki 2023 m. gruodžio 31 d. – vidutinis neįgalumo lygis);
3) bedarbiai, kurie yra darbingo amžiaus asmenys su negalia, kuriems nustatytas 45–55 procentų dalyvumo lygis (iki 2023 m. gruodžio 31 d. – 45–55 procentų darbingumo lygis) arba lengvo neįgalumo lygis (iki 2023 m. gruodžio 31 d. – lengvas neįgalumo lygis);
4) nekvalifikuoti bedarbiai, kurie nėra įgiję jokios profesinės kvalifikacijos arba jų užsienyje įgyta profesinė kvalifikacija nėra pripažinta įstatymų, reglamentuojančių profesinės kvalifikacijos pripažinimą, nustatyta tvarka, taip pat bedarbiai, kurie neturi jokios neformaliu būdu įgytos kompetencijos, pripažintos įstatymų, reglamentuojančių įgytos kompetencijos pripažinimą, nustatyta tvarka;
5) bedarbiai, kurie paskutinius 6 mėnesius nedirbo pagal darbo sutartį ar darbo santykiams prilygintų teisinių santykių pagrindu arba nebuvo savarankiškai dirbantys asmenys;
6) vyresni kaip 50 metų bedarbiai;
7) 16–24 metų bedarbiai;
8) pirmą kartą darbo veiklą pradedantys bedarbiai, kvalifikaciją įgiję ne daugiau kaip prieš 2 metus;
9) vaiko motina (įmotė) arba tėvas (įtėvis), vaiko globėjas, rūpintojas ir asmenys, faktiškai vieni auginantys vaiką (įvaikį) iki 8 metų arba vaiką (įvaikį) su negalia iki 18 metų, taip pat asmenys, prižiūrintys šeimos narius su negalia, kuriems Asmens su negalia teisių apsaugos agentūros prie Lietuvos Respublikos socialinės apsaugos ir darbo ministerijos (toliau – Asmens su negalia teisių apsaugos agentūra) sprendimu nustatytas individualios pagalbos teikimo išlaidų kompensacijos poreikis;
10) užimti asmenys, kuriems Lietuvos Respublikos darbo kodekso 47 straipsnio 1 dalies 2 punkte nustatytu atveju paskelbta prastova;
11) darbingo amžiaus asmenys su negalia, kuriems nustatytas iki 25 procentų dalyvumo lygis (iki 2023 m. gruodžio 31 d. – 0–25 procentų darbingumo lygis) arba sunkaus neįgalumo lygis (iki 2023 m. gruodžio 31 d. – sunkus neįgalumo lygis) ir kurie 2022 m. gruodžio 31 d. buvo socialinės įmonės darbuotojai, kurių darbo sutartis su darbdaviu, turėjusiu socialinės įmonės statusą, nenutraukta;
>>> 12) darbingo amžiaus asmenys su negalia, kuriems nustatytas 30–40 procentų dalyvumo lygis (iki 2023 m. gruodžio 31 d. – 30–40 procentų darbingumo lygis) arba vidutinio neįgalumo lygis (iki 2023 m. gruodžio 31 d. – vidutinis neįgalumo lygis) ir kurie 2022 m. gruodžio 31 d. buvo socialinės įmonės darbuotojai, kurių darbo sutartis su darbdaviu, turėjusiu socialinės įmonės statusą, nenutraukta;
>>> 13) darbingo amžiaus asmenys su negalia, kuriems nustatytas 45–55 procentų dalyvumo lygis (iki 2023 m. gruodžio 31 d. – 45–55 procentų darbingumo lygis) arba lengvo neįgalumo lygis (iki 2023 m. gruodžio 31 d. – lengvas neįgalumo lygis) ir kurie 2022 m. gruodžio 31 d. buvo socialinės įmonės darbuotojai, kurių darbo sutartis su darbdaviu, turėjusiu socialinės įmonės statusą, nenutraukta.“

### x2c016781e81
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-05-16 | limit: 2023-12-31, adopted: 2024-05-16
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 STRAIPSNIŲ, IV SKYRIAUS PAKEITIMO IR ĮSTAT

### x69b55e12547
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-05-16 | limit: 2023-12-31, adopted: 2024-05-16
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 STRAIPSNIŲ, IV SKYRIAUS PAKEITIMO IR ĮSTAT

### x89cadf83ff0
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-05-16 | limit: 2023-12-31, adopted: 2024-05-16
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 STRAIPSNIŲ, IV SKYRIAUS PAKEITIMO IR ĮSTAT

### x4e0bae936d1
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-05-16 | limit: 2023-12-31, adopted: 2024-05-16
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 STRAIPSNIŲ, IV SKYRIAUS PAKEITIMO IR ĮSTAT

---

## Lietuvos Respublikos individualių (personalinių) įmonių ir ūkinių bendrijų atleidimo nuo nesumokėtų privalomojo sveikatos draudimo įmokų, baudų ir delspinigių į
Citing article, whole:
1 straipsnis. Įstatymo paskirtis
>>> ¶1 Šis Įstatymas nustato sąlygas, kurioms esant individualios (personalinės) įmonės ir ūkinės bendrijos atleidžiamos nuo nesumokėtų privalomojo sveikatos draudimo įmokų už šių įmonių savininkus bei ūkinių bendrijų narius ir baudų bei delspinigių už laikotarpį nuo 2000 m. sausio 1 d. iki 2000 m. spalio 31 d.

### x60fe8d5e56b
Tool says: a time limit has passed.
Details: terminas 2000-10-31 ankstesnis už priėmimo datą 2002-09-24 | limit: 2000-10-31, adopted: 2002-09-24
Adopted / register number of the citing law: Lietuvos Respublikos individualių (personalinių) įmonių ir ūkinių bendrijų atleidimo nuo nesumokėtų privalomojo sveikatos draudimo įmokų, baudų ir delspinigių įstatymas

---

## Lietuvos bankas 2017-07-13 nutarimas Nr. 03-116: Dėl Centrinių kredito unijų jungtinių (konsoliduotųjų) finansinių ir priežiūros ataskaitų reikalavimų aprašo pa
Citing article, whole:
>>> Nustatyti, kad apskaičiuojant centrinės kredito unijos ir jos narių kredito unijų jungtinius (konsoliduotuosius) veiklos riziką ribojančius normatyvus į jungtinį (konsoliduotąjį) perskaičiuotą kapitalą negali būti įtraukiami pajiniai įnašai, įmokėti už iki 2016 m. gruodžio 31 d. įsigytus papildomus pajus, kurie neatitinka Lietuvos Respublikos kredito unijų įstatymo 14 straipsnio nuostatų.

### x75ce4b090e6
Tool says: a time limit has passed.
Details: terminas 2016-12-31 ankstesnis už priėmimo datą 2017-07-13 | limit: 2016-12-31, adopted: 2017-07-13
Adopted / register number of the citing law: Lietuvos bankas 2017-07-13 nutarimas Nr. 03-116: Dėl Centrinių kredito unijų jungtinių (konsoliduotųjų) finansinių ir priežiūros ataskaitų reikalavimų aprašo patvirtinim

---

## Lietuvos Respublikos žemės paėmimo visuomenės poreikiams įgyvendinant ypatingos valstybinės svarbos projektus įstatymas
Citing article, long: the part in question whole, the rest shortened:
5 straipsnis. Žemės paėmimo visuomenės poreikiams akto parengimas
1. Įsigaliojus Vyriausybės nutarimui patvirtinti specialųjį planą ir pradėti žemės paėmimo visuomenės poreikiams procedūrą, projektą įgyvendinanti institucija šio įstatym […]
2. Kai ketinama žemę paimti visuomenės poreikiams šio įstatymo 3 straipsnio 1 dalies 1 punkte nustatytu atveju, projektą įgyvendinanti institucija, parengusi žemės paėmim […]
2^1. Nekilnojamojo turto kadastro ir registro tvarkytojui įrašius ar pakeitus paimamų visuomenės poreikiams žemės sklypų kadastro duomenis ir žemės sklypų, suformuotų per […]
1) paimamo visuomenės poreikiams žemės sklypo kadastro duomenys (kadastro numeris, pagrindinė žemės naudojimo paskirtis, žemės sklypo naudojimo būdas, žemės sklypo plotas […]
2) žemės savininko ir (ar) kito naudotojo, kurių valstybinės ir privačios žemės ir joje esančio kito turto nuomos ir panaudos sutartys prieš terminą nutraukiamos ir panai […]
3) atlyginimo už paimamą visuomenės poreikiams žemę ir kitą turtą dydis (įskaitant atlyginimą už nuostolius, patirtus atliekant statybinius tyrimus), šiame įstatyme nusta […]
4) statinių patikėjimo teisės subjektas (patikėtinis), kurį nurodo projektą įgyvendinanti institucija;
5) protingas išsikėlimo iš visuomenės poreikiams paimamo turto terminas, kuris negali būti trumpesnis negu 3 mėnesiai skaičiuojant nuo pasirašytame žemės paėmimo visuomen […]
3. Projektą įgyvendinanti institucija šio įstatymo 16 straipsnyje nustatyta tvarka išsiunčia žemės savininkui ir (ar) kitam naudotojui individualų pranešimą apie žemės pa […]
4. Jeigu žemės savininkas ir (ar) kitas naudotojas pasirašo žemės paėmimo visuomenės poreikiams aktą, projektą įgyvendinanti institucija ne vėliau kaip per 10 darbo dienų […]
>>> 5. Jeigu per šio straipsnio 3 dalyje nurodytą terminą žemės savininkas ir (ar) kitas naudotojas žemės paėmimo visuomenės poreikiams akto nepasirašo, projektą įgyvendinanti institucija šio įstatymo [[6 straipsnio]] nustatyta tvarka privalo kreiptis į teismą dėl žemės paėmimo visuomenės poreikiams akto teisėtumo patvirtinimo. Tokiu atveju projektą įgyvendinanti institucija iki kreipimosi į teismą dienos perveda žemės paėmimo visuomenės poreikiams akte nurodytą atlyginimo sumą į notaro, banko ar kitos kredito įstaigos depozitinę sąskaitą ir apie tai šio įstatymo 16 straipsnio nustatyta tvarka praneša žemės savininkui ir (ar) kitam naudotojui.

### 6194e5a18e1e
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 5 str. 5 d. siunčia į 6 str., o 6 str. 1 d. ( žemės paėmimo visuomenės poreikiams įgyvendinant ) siunčia atgal į 5 str. 5 d.
Reference: „6 straipsnio“ at 5 str. 5 d.
The other provision (6 str. 1 d.): Projektą įgyvendinanti institucija per 60 dienų nuo to, kai sužino, kad žemės savininkas ir (ar) kitas naudotojas nepasirašo žemės paėmimo visuomenės poreikiams akto šio įstatymo 5 straipsnio 5 dalyje numatytu atveju, Lietuvos Respublikos administracinių bylų teisenos įstatymo (toliau – Administracinių bylų teisenos įstatymas) nustatyta tvarka privalo kreiptis į apygardos administracinį teismą pagal visuomenės poreikiams paimamo žemės sklypo buvimo vietą dėl žemės paėmimo visuomenės poreikiams a
Adopted / register number of the citing law: Lietuvos Respublikos žemės paėmimo visuomenės poreikiams įgyvendinant ypatingos valstybinės svarbos projektus įstatymas

---

## Lietuvos Respublikos akcinių bendrovių įstatymas
Citing article, whole:
39 straipsnis. Bendrovės išleistų vertybinių popierių negaliojimas
1. Akcijos yra negaliojančios ir nesuteikia jų savininkams turtinių ar neturtinių teisių, jeigu:
1) buvo išleistos į apyvartą pažeidžiant 32 straipsnio 10 dalies reikalavimus;
>>> 2) akcinių bendrovių akcijos nebuvo įregistruotos Vertybinių popierių komisijoje arba akcijos yra išregistruotos (panaikintas jų įregistravimas) įstatymų nustatyta tvarka.
2. Jeigu bendrovė pakeitė pavadinimą, vienos rūšies akcijas į kitos, sumažino akcijų nominalias vertes ar akcininkų, turinčių privilegijuotųjų akcijų, teises, tai per 4 mėnesius ji privalo pakeisti ir akcininkų turimas akcijas bei laikinuosius akcininko pažymėjimus arba padaryti juose atitinkamus įrašus. Jeigu per 3 mėnesius nuo viešo paskelbimo arba raštiško pranešimo akcininkai bendrovės valdybai nepateikia akcijų ar laikinųjų akcininko pažymėjimų, tai šie tampa negaliojančiais, o akcijos – deponuojamos.
3. Apie akcijų negaliojimą bendrovė privalo viešai paskelbti.
4. Dėl akcijų negaliojimo bendrovės įstatinis kapitalas nemažinamas, jeigu kitaip nenutaria visuotinis akcininkų susirinkimas.
5. Jeigu bendrovės išleistas vertybinis popierius sugadintas ir apyvartai netinka, tačiau jį galima identifikuoti, tai savininkui pareikalavus, bendrovė privalo jį pakeisti. Išlaidas, susidariusias dėl vertybinių popierių keitimo, padengia šių vertybinių popierių savininkas.
6. Vietoj pamestų, sunaikintų ar prarastų vertybinių popierių bendrovė išduoda kitus vertybinius popierius Lietuvos Respublikos įstatymų nustatyta tvarka.

### f1184eab28c4
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos vertybinių popierių komisija“, kuri paskutinį teisės aktą registre priėmė 2011-12-22
Register: „Lietuvos Respublikos vertybinių popierių komisija“ adopted 392 acts, the first 1996-11-04, the last 2011-12-22.
Adopted / register number of the citing law: Lietuvos Respublikos akcinių bendrovių įstatymas

---

## Lietuvos Respublikos papildomo socialinio draudimo pensijų ir valstybinių pensijų indeksavimo 2022 metais įstatymas
Citing article, whole:
4 straipsnis. Pensijų apskaičiavimo, taikant papildomą indeksavimą, ir mokėjimo tvarka
1. Valstybinio socialinio draudimo fondo valdybos prie Socialinės apsaugos ir darbo ministerijos direktoriaus įgaliota (-os) Valstybinio socialinio draudimo fondo administravimo įstaiga (-os) (toliau – Valstybinio socialinio draudimo fondo administravimo įstaiga):
1) skirdama šio įstatymo 1 straipsnio 2 dalies 1 punkte nurodytas pensijas, išskyrus šio straipsnio 1 dalies 2 punkte nurodytas pensijas (pensijų dalis), už laikotarpį nuo 2022 m. birželio 1 d. iki 2022 m. gruodžio 31 d. ir mokėdama anksčiau paskirtas šias pensijas, jų dydžiams (pensijų dalims) apskaičiuoti taiko pagal šio įstatymo 3 straipsnio 1 dalyje nurodytą papildomo socialinio draudimo pensijų indeksavimo koeficientą indeksuotus socialinio draudimo bazinės pensijos ir pensijų apskaitos vieneto vertės dydžius;
>>> 2) mokėdama pensijas, nurodytas Socialinio draudimo pensijų įstatymo 49 straipsnio 7 dalyje, 53 straipsnio 5 dalyje, 58 straipsnio 1 dalyje, 60 straipsnio 1 ir 2 dalyse, taip pat pensijų dalis, nurodytas Socialinio draudimo pensijų įstatymo 45 straipsnio 5 ir 6 dalyse, 46 straipsnio 6 dalyje ir 48 straipsnio 3 dalyje, už laikotarpį nuo 2022 m. birželio 1 d. iki 2022 m. gruodžio 31 d., pensijos dydį (pensijos dalį) papildomai indeksuoja pagal šio įstatymo 3 straipsnio 1 dalyje nurodytą papildomo socialinio draudimo pensijų indeksavimo koeficientą. Mokėdama šiame punkte nurodytas socialinio draudimo netekto darbingumo ar invalidumo pensijas, kurios buvo paskirtos iki 2017 m. gruodžio 31 d. ir kurių dydžiai atnaujinti pagal Socialinio draudimo pensijų įstatymo 59 straipsnio 1 ir 2 dalis, jų dydžiams apskaičiuoti taiko pagal šio įstatymo 3 straipsnio 1 dalyje nurodytą papildomo socialinio draudimo pensijų indeksavimo koeficientą indeksuotą pensijų apskaitos vieneto vertės dydį;
3) skirdama Valstybinių pensijų įstatymo 1 straipsnio 1 dalies 1, 2 ir 4 punktuose nurodytas valstybines pensijas už laikotarpį nuo 2022 m. birželio 1 d. iki 2022 m. gruodžio 31 d. ir mokėdama anksčiau paskirtas šias pensijas, jų dydžiams apskaičiuoti taiko pagal šio įstatymo 3 straipsnio 2 dalies 1 punkte nurodytą papildomo valstybinių pensijų bazės dydžio indeksavimo koeficientą indeksuotą valstybinių pensijų bazės dydį;
4) skirdama pareigūnų ir karių valstybinę netekto darbingumo pensiją, nurodytą Pareigūnų ir karių valstybinių pensijų įstatymo 9 straipsnio 3 dalyje, ir (ar) pareigūnų ir karių valstybinės pensijos priedą už laikotarpį nuo 2022 m. birželio 1 d. iki 2022 m. gruodžio 31 d., taip pat mokėdama anksčiau paskirtą šią pensiją ir (ar) priedą, jų dydžiams apskaičiuoti taiko pagal šio įstatymo 3 straipsnio 1 dalyje nurodytą papildomo socialinio draudimo pensijų indeksavimo koeficientą indeksuotą socialinio draudimo bazinės pensijos dydį.
2. Valstybinio socialinio draudimo fondo administravimo įstaiga ir Nacionalinė teismų administracija, skirdamos Valstybinių pensijų įstatymo 1 straipsnio 1 dalies 3 ir 5 punktuose nurodytas valstybines pensijas, išskyrus Pareigūnų ir karių valstybinių pensijų įstatymo 9 straipsnio 3 dalyje nurodytas pareigūnų ir karių valstybines netekto darbingumo pensijas ir pareigūnų ir karių valstybinės pensijos priedą, už laikotarpį nuo 2022 m. birželio 1 d. iki 2022 m. gruodžio 31 d. ir mokėdamos anksčiau paskirtas šias pensijas, jų dydžius papildomai indeksuoja pagal šio įstatymo 3 straipsnio 2 dalies 2 punkte nurodytą papildomo valstybinių pensijų indeksavimo koeficientą, pagal kurį indeksuojamos valstybinės pensijos, nurodytos Valstybinių pensijų įstatymo 1 straipsnio 1 dalies 3 ir 5 punktuose.
3. Papildomai indeksuotos pensijos, nurodytos šio įstatymo 1 straipsnio 2 dalies 1 punkte, ir papildomai indeksuotos valstybinės pensijos, nurodytos šio įstatymo 1 straipsnio 2 dalies 2 punkte, kurios mokamos už einamąjį mėnesį, jų gavėjams pradedamos mokėti ne vėliau kaip 2022 m. liepos mėnesį, kartu išmokant nuo 2022 m. birželio 1 d. susidariusią jų nepriemoką (jeigu tokia susidarė). Papildomai indeksuotos pensijos, nurodytos šio įstatymo 1 straipsnio 2 dalies 1 punkte, ir papildomai indeksuotos valstybinės pensijos, nurodytos šio įstatymo 1 straipsnio 2 dalies 2 punkte, kurios mokamos už praėjusį mėnesį, bei pareigūnų ir karių valstybinės pensijos priedas pradedami mokėti nuo 2022 m. liepos mėnesio (už 2022 m. birželio mėnesį).

### x9bca1aadfc1
Tool says: a time limit has passed.
Details: terminas 2017-12-31 ankstesnis už priėmimo datą 2022-04-28 | limit: 2017-12-31, adopted: 2022-04-28
Adopted / register number of the citing law: Lietuvos Respublikos papildomo socialinio draudimo pensijų ir valstybinių pensijų indeksavimo 2022 metais įstatymas

---

## Lietuvos Respublikos specialiųjų žemės naudojimo sąlygų įstatymas
Citing article, whole:
120 straipsnis. Specialiosios žemės naudojimo sąlygos radiolokatorių apsaugos zonose
1. Bendrojoje radiolokatoriaus apsaugos zonoje statinių statyba, rekonstravimas ir įrenginių įrengimas turi būti Vyriausybės nustatyta tvarka derinami su Transporto kompetencijų agentūra (bendrojoje civilinės aviacijos radiolokatoriaus apsaugos zonoje), Valstybės sienos apsaugos tarnyba prie Vidaus reikalų ministerijos (toliau – Valstybės sienos apsaugos tarnyba) (bendrojoje valstybės sienos apsaugai skirto radiolokatoriaus apsaugos zonoje) ar Lietuvos kariuomenės vadu (bendrojoje karinio radiolokatoriaus apsaugos zonoje).
2. Specialiojoje radiolokatoriaus apsaugos zonoje statinių ir įrenginių, kurių aukštis virš žemės paviršiaus yra 50 metrų ir daugiau, statyba ir rekonstravimas ar įrengimas turi būti derinami Vyriausybės patvirtintame Aviacijai galinčių kliudyti statinių statybos, rekonstravimo, įrenginių įrengimo ir želdinių sodinimo (įveisimo) derinimo tvarkos apraše nustatyta tvarka su Lietuvos kariuomenės vadu.
>>> 3. Transporto kompetencijų agentūra teikia išvadas dėl statinių statybos, rekonstravimo, įrenginių įrengimo, įvertinusi, ar statinių statyba bei rekonstravimas ir įrenginių įrengimas netrukdys skrydžių saugai, Lietuvos kariuomenės vadas – ar statinių statyba bei rekonstravimas ir įrenginių įrengimas netrukdys stebėti, kontroliuoti ir ginti oro erdvę, Valstybės sienos apsaugos tarnyba – ar statinių statyba bei rekonstravimas ir įrenginių įrengimas netrukdys saugoti valstybės sieną.
PENKTASIS SKIRSNIS
VANDENS MATAVIMO STOČIŲ APSAUGOS ZONOS IR JOSE TAIKOMOS SPECIALIOSIOS ŽEMĖS NAUDOJIMO SĄLYGOS

### 307faf42a7ad
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos kariuomenės vadas“, kuri paskutinį teisės aktą registre priėmė 2013-08-29
Register: „Lietuvos kariuomenės vadas“ adopted 19 acts, the first 2005-02-07, the last 2013-08-29.
Adopted / register number of the citing law: Lietuvos Respublikos specialiųjų žemės naudojimo sąlygų įstatymas

---

## Lietuvos Respublikos pareigūnų ir karių valstybinių pensijų įstatymas
Citing article, long: the part in question whole, the rest shortened:
16 straipsnis. Įstatymo įsigaliojimas ir taikymas
1. Asmenims, nestojusiems tarnauti arba nepriimtiems į Lietuvos Respublikos vidaus reikalų, vidaus tarnybos, valstybės saugumo, krašto apsaugos, prokuratūros sistemų, Spe […]
2. Pareigūnų ir karių valstybinės našlių ir našlaičių pensijos pagal šį įstatymą skiriamos tik už asmenis, mirusius po 1995 m. sausio 1 d.
3. Asmenims, priimtiems tarnauti Lietuvos Respublikos vidaus reikalų, vidaus tarnybos, valstybės saugumo, krašto apsaugos, prokuratūros sistemose, Specialiųjų tyrimų tarn […]
1) faktinis tarnybos kitų valstybių ginkluotosiose pajėgose, pasienio tarnyboje, vidaus reikalų ir kitose tarnybose (išskyrus tarnybą naikintojų būriuose ir batalionuose) […]
2) darbo policijoje (milicijoje), Valstybės sienos apsaugos tarnyboje, vidaus tarnybos, valstybės saugumo, krašto apsaugos ir prokuratūros sistemose laikas Darbo sutartie […]
3) darbo laikas, išdirbtas profesionaliosios priešgaisrinės apsaugos padalinių vadovais, gaisrininkais, gaisrininkais vairuotojais Darbo sutarties įstatymo pagrindais, je […]
4) tarnybos Lietuvos Respublikos vadovybės apsaugos tarnyboje ir Lietuvos Respublikos Aukščiausiosios Tarybos Apsaugos skyriuje laikas;
5) tarnybos Lietuvos Respublikos valstybės institucijose ar įstaigose, kuriose tarnyba organizuota statutiniais pagrindais, laikas, nenurodytas šios dalies 2 ir 3 punktuo […]
>>> 6) viena tarnybos ar darbo diena Lietuvos Respublikos krašto apsaugos departamento struktūriniuose padaliniuose nuo 1990 m. balandžio 25 d. iki 1991 m. rugpjūčio 23 d., Valstybės saugumo departamento prie Lietuvos Respublikos Vyriausybės sistemoje nuo 1990 m. kovo 26 d. iki 1991 m. rugpjūčio 23 d., Lietuvos Respublikos vadovybės apsaugos tarnyboje nuo 1990 m. balandžio 11 d. iki 1990 m. birželio 7 d. ir Lietuvos Respublikos Aukščiausiosios Tarybos Apsaugos skyriuje nuo 1990 m. birželio 8 d. iki 1991 m. rugpjūčio 23 d. – skaičiuojama kaip trys tarnybos dienos;
7) asmenims, pradėjusiems tarnauti ar dirbti Lietuvos Respublikos krašto apsaugos sistemoje, ir asmenims, pradėjusiems tarnauti ar dirbti Lietuvos Respublikos Aukščiausio […]
8) mokymosi aukštosiose, specialiosiose vidurinėse, aukštesniosiose Lietuvos Respublikos policijos (vidaus reikalų), saugumo ir karo bei analogiškose kitų užsienio valsty […]
TAR pastaba. 3 dalies nuostatos taikomos pareigūnų ir karių valstybinės pensijos gavėjams, kuriems paskirtos pareigūnų ir karių valstybinės pensijos, tačiau tarnybos Liet […]
4. Į Valstybės saugumo departamento sistemos pareigūnų, paskirtų į pareigas iki 2012 m. gruodžio 31 d., tarnybos laiką pensijai skirti įskaitomi laikotarpiai, iki Lietuvo […]
5. Apskaičiuojant pareigūnų ir karių valstybines pensijas už iki 1995 m. sausio 1 d. buvusius tarnybos metus, įskaitytus į tarnybos laiką pensijai skirti, šio įstatymo 7  […]
6. Neteko galios nuo 2015-01-01.
>>> 7. Pareigūnams ir kariams, kuriems iki 1995 m. sausio 1 d. buvo paskirta kurios nors rūšies pensija, išskyrus maitintojo netekimo, taikoma tokia paskirtosios pensijos perskaičiavimo tvarka:
1) apskaičiuojama socialinio draudimo pensija pagal Socialinio draudimo pensijų įstatymo nustatytą tvarką naujai skiriamoms pensijoms. Ši pensija apskaičiuojama perskaiči […]
2) apskaičiuojama pareigūnų ir karių valstybinė pensija pagal šį įstatymą (su šio įstatymo 15 straipsnyje nurodytu priedu);
3) jeigu šio straipsnio 7 dalies 1 ir 2 punktuose nurodytų pensijų suma didesnė už pareigūno ar kario valstybinę pensiją, gautą 1994 metų gruodžio mėnesį, arba didesnė ka […]
8. Maitintojo netekimo pensijos, paskirtos už asmenis, mirusius iki 1995 m. sausio 1 d., mokamos toliau ir indeksuojamos kartu ir tiek pat kaip valstybinė socialinio drau […]
9. Pareigūnų ir karių invalidumo pensijų gavėjai prilyginami asmenims, pripažintiems nedarbingais ar iš dalies darbingais. Jiems nuo 2005 m. liepos 1 d. iki nustatyto inv […]
1) I grupės invalidams – kaip netekusiems 75–100 procentų darbingumo;
2) II grupės invalidams – kaip netekusiems 60–70 procentų darbingumo;
3) III grupės invalidams – kaip netekusiems 45–55 procentų darbingumo.
10. Iki 2007 m. sausio 1 d. paskirtos mažesnės kaip 124,54 euro pareigūnų ir karių valstybinės pensijos už tarnybą (ištarnautus metus) arba netekto darbingumo (invalidumo […]
>>> 1) atleistiems iki 1991 m. liepos 1 d. – nuo 2007 m. sausio 1 d. 9 procentais;
2) atleistiems iki 1995 m. sausio 1 d. – nuo 2007 m. liepos 1 d. 10 procentų;
3) atleistiems iki 2007 m. sausio 1 d. – nuo 2008 m. sausio 1 d. 10 procentų.
11. Nuo 2007 m. sausio 1 d. skiriamos mažesnės kaip 124,54 euro pareigūnų ir karių valstybinės pensijos už tarnybą arba netekto darbingumo pensijos, išskyrus privalomosio […]
12. Muitinės pareigūnams, muitinės sistemoje dirbusiems muitinės mobiliosiose grupėse ar muitinės postuose arba atlikusiems kriminalinę žvalgybą ir (arba) ikiteisminį tyr […]
13. Į tarnybos laiką, nurodytą šio įstatymo 6 straipsnyje, taip pat įskaitomi šie laikotarpiai, buvę nuo 1995 m. sausio 1 d. iki 2003 m. gegužės 1 d.:
1) Lietuvos policijos akademijos ir aukštųjų mokyklų policijos fakultetų studentų bei Vidaus reikalų ministerijos aukštesniųjų policijos mokyklų klausytojų faktinis tarny […]
2) tarnybos laikas policijos rezerve, kai asmenys saugojo viešąją tvarką arba vykdė kitas pareigas, susijusias su viešosios tvarkos užtikrinimu ir palaikymu.
14. Vyriausybinių ryšių centro prie Krašto apsaugos ministerijos civiliams statutiniams valstybės tarnautojams, teisę į pareigūnų ir karių valstybinę pensiją įgijusiems i […]
15. Vidaus tarnybos pareigūnams, tarnaujantiems muitinės sistemoje, išskyrus nurodytus šio įstatymo 1 straipsnio 1 dalies 7 punkte, pareigūnų ir karių valstybinės pensijo […]
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2013-02-22, Žin., 2013, Nr. 22-1068 (2013-02-28)

### x3db956d757f
Tool says: a time limit has passed.
Details: terminas 1991-07-01 ankstesnis už priėmimo datą 1994-12-13 | limit: 1991-07-01, adopted: 1994-12-13
Adopted / register number of the citing law: Lietuvos Respublikos pareigūnų ir karių valstybinių pensijų įstatymas

### xbe88beeecb9
Tool says: a time limit has passed.
Details: terminas 1991-08-23 ankstesnis už priėmimo datą 1994-12-13 | limit: 1991-08-23, adopted: 1994-12-13
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VIDAUS REIKALŲ, VALSTYBĖS SAUGUMO, KRAŠTO APSAUGOS IR PROKURATŪROS PAREIGŪNŲ IR KARIŲ VALSTYBINIŲ PENSIJŲ Į S T A T Y M A S

### x857df56c78f
Tool says: a time limit has passed.
Details: terminas 1991-12-31 ankstesnis už priėmimo datą 1994-12-13 | limit: 1991-12-31, adopted: 1994-12-13
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VIDAUS REIKALŲ, VALSTYBĖS SAUGUMO, KRAŠTO APSAUGOS IR PROKURATŪROS PAREIGŪNŲ IR KARIŲ VALSTYBINIŲ PENSIJŲ Į S T A T Y M A S

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
15^4 straipsnis. Seimo narių aprūpinimas gyvenamosiomis patalpomis ir gyvenamųjų patalpų Seimo viešbutyje suteikimas
1. Seimo nario įgaliojimų laikotarpiu jo prašymu Seimo kanclerio sprendimu jam suteikiama gyvenamoji patalpa Seimo viešbutyje gyventi kartu su šeimos nariais, jeigu Seimo narys to pageidauja. Pirmąja eile gyvenamoji patalpa Seimo viešbutyje suteikiama Seimo nariui, neturinčiam ir per paskutinius penkerius metus iki prašymo pateikimo dienos nuosavybės teise neturėjusiam gyvenamosios patalpos Vilniaus miesto savivaldybės teritorijoje ir ne toliau kaip 25 km nuo Vilniaus miesto savivaldybės administracinės ribos.
2. Seimo nariams, išskyrus turinčius ar per paskutinius penkerius metus nuosavybės teise turėjusius gyvenamąsias patalpas Vilniaus miesto savivaldybės teritorijoje ir ne toliau kaip 25 km nuo Vilniaus miesto savivaldybės administracinės ribos, gyvenimo Seimo viešbutyje išlaidos (už šaltą ir karštą vandenį, elektros energiją, dujas, šiluminę energiją ir komunalines paslaugas) kompensuojamos Seimo valdybos nustatyta tvarka. Atstumas iki gyvenamosios vietos nustatomas trumpiausiais valstybinės reikšmės ir vietinės reikšmės viešaisiais keliais pagal prašymo suteikti gyvenamąją patalpą padavimo dieną nustatytas Vilniaus miesto savivaldybės administracines ribas.
3. Kiti Seimo viešbutyje gyvenantys Seimo nariai moka už šaltą ir karštą vandenį, elektros energiją, dujas, šiluminę energiją ir komunalines paslaugas pagal patvirtintus tarifus.
4. Apskaičiuotus ir laiku nesumokėtus mokesčius už šias paslaugas Seimo kanceliarijos Finansų departamentas išskaičiuoja iš Seimo nario artimiausio mėnesio darbo užmokesčio ne ginčo tvarka.
5. Nutrūkus Seimo nario įgaliojimams, buvęs Seimo narys ir su juo gyvenantys jo šeimos nariai privalo per 30 dienų išsikelti iš užimamų patalpų ir visiškai atsiskaityti už gyvenimą Seimo viešbutyje.part_cdcb6a5a496f43ad9c64a42934ee2254
6. Specialiųjų poreikių turinčiam Seimo nariui, kai Seimo viešbutyje nėra jo specialiesiems poreikiams pritaikytų gyvenamųjų patalpų, Seimo valdybos sprendimu kompensuojama Seimo nario specialiesiems poreikiams pritaikyto gyvenamojo būsto nuomos kaina, išlaidos už šaltą ir karštą vandenį, elektros energiją, dujas, šiluminę energiją ir komunalines paslaugas, tačiau ne daugiau kaip 0,8 VMDU dydžio suma per mėnesį.
7. Seimo nariams nesuteiktos gyvenamosios patalpos Seimo viešbutyje, jeigu nėra gauta Seimo narių prašymų suteikti gyvenamąsias patalpas Seimo viešbutyje, Seimo kanclerio sprendimu Seimo valdybos nustatyta tvarka ir sąlygomis gali būti suteikiamos laikinai neatlygintinai naudotis nuo karo nukentėjusiems asmenims (toliau – nukentėję asmenys).
8. Nukentėjusių asmenų gyvenimo Seimo viešbutyje išlaidos (už šaltą ir karštą vandenį, elektros energiją, dujas, šiluminę energiją ir komunalines paslaugas) kompensuojamos Seimo valdybos nustatyta tvarka.
Statutas papildytas straipsniu:

### 6d133e51e402
Tool says: a number is skipped.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

---

## LIETUVOS RESPUBLIKOS SVEIKATOS DRAUDIMO ĮSTATYMO NR. I-1343 2, 5, 6, 8, 9, 9^1, 10, 12, 12^1, 15, 17, 21, 22, 23, 26, 30, 43 STRAIPSNIŲ IR II SKYRIAUS PAVADINIM
Citing article, whole:
21 straipsnis. Įstatymo įsigaliojimas, įgyvendinimas ir taikymas
1. Šis įstatymas, išskyrus šio straipsnio 3 dalį ir šio įstatymo 9 straipsnį, įsigalioja 2024 m. sausio 1 d.
2. Šio įstatymo 9 straipsnis įsigalioja 2023 m. liepos 1 d.
3. Lietuvos Respublikos Vyriausybė, sveikatos apsaugos ministras ir Valstybinės ligonių kasos prie Sveikatos apsaugos ministerijos direktorius iki šio įstatymo įsigaliojimo dienos priima šio įstatymo įgyvendinamuosius teisės aktus.
>>> 4. Šio įstatymo 14 straipsnyje išdėstytos Lietuvos Respublikos sveikatos draudimo įstatymo 17 straipsnio 14 dalies nuostatos netaikomos iki karo Ukrainoje pabaigos Ukrainos piliečiams, kurie įsidarbino Lietuvos Respublikoje iki 2022 m. vasario 24 d. ir kurie dėl karo Ukrainoje išvyko iš Lietuvos Respublikos, suteikus jiems nemokamas atostogas ar kitaip atleidus juos nuo pareigų, išsaugant darbo vietą.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
Respublikos Prezidentas Gitanas Nausėda
part_b1ef7f086db54750ae51d84dac99147a_end

### x0a61dc9c578
Tool says: a time limit has passed.
Details: terminas 2022-02-24 ankstesnis už priėmimo datą 2023-05-11 | limit: 2022-02-24, adopted: 2023-05-11
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SVEIKATOS DRAUDIMO ĮSTATYMO NR. I-1343 2, 5, 6, 8, 9, 9^1, 10, 12, 12^1, 15, 17, 21, 22, 23, 26, 30, 43 STRAIPSNIŲ IR II SKYRIAUS PAVADINIMO PAKEITIMO IR ĮSTATYMO PAPILDYMO 3^1 ST

---

## Lietuvos Respublikos dimisijos karių laipsnių suteikimo ginkluoto pasipriešinimo (rezistencijos) dalyviams-kariams savanoriams ir prieškario Lietuvos kariuomenė
Citing article, whole:
1 straipsnis. Įstatymo paskirtis
>>> ¶1 Šis įstatymas nustato karių laipsnių suteikimo tvarką ir sąlygas ginkluoto pasipriešinimo (rezistencijos) dalyviams-kariams savanoriams ir Lietuvos kariuomenėje iki 1940 m. spalio 28 d. tarnavusiems arba karo mokymo įstaigose besimokiusiems kariams, kariūnams (aspirantams), kuriems karių laipsniai nebuvo suteikti tuo metu nustatyta tvarka dėl nuo jų nepriklausančių aplinkybių.

### x8e0fe85623f
Tool says: a time limit has passed.
Details: terminas 1940-10-28 ankstesnis už priėmimo datą 1998-04-07 | limit: 1940-10-28, adopted: 1998-04-07
Adopted / register number of the citing law: Lietuvos Respublikos dimisijos karių laipsnių suteikimo ginkluoto pasipriešinimo (rezistencijos) dalyviams-kariams savanoriams ir prieškario Lietuvos kariuomenės kariams įstatymas

---

## LIETUVOS RESPUBLIKOS ĮSTATYMO „DĖL UŽSIENIEČIŲ TEISINĖS PADĖTIES“ NR. IX-2206 PAKEITIMO ĮSTATYMAS
Citing article, whole:
50 straipsnis. 125 straipsnio pakeitimas
1. Pakeisti 125 straipsnio 1 dalies 6 punktą ir jį išdėstyti taip:
„6) jis yra Lietuvos Respublikoje laikotarpį, viršijantį šio Įstatymo 11 straipsnio 2–5, 7 dalyse užsieniečiams nustatytą buvimo laiką;“.
2. Pakeisti 125 straipsnio 1 dalies 7 punktą ir jį išdėstyti taip:
„7) jis neteisėtai atvyko į Lietuvos Respubliką ar neteisėtai joje yra, tačiau yra pažeidžiamas asmuo, prieglobsčio prašytojas arba užsienietis, kuriam prieglobstis nesuteiktas, ir sutinka savanoriškai grįžti į užsienio valstybę padedant tarptautinei ar nevyriausybinei organizacijai.“
3. Papildyti 125 straipsnį 3 dalimi:
„3. Sprendimas dėl užsieniečio grąžinimo į užsienio valstybę ar įpareigojimo užsieniečiui išvykti iš Lietuvos Respublikos gali būti nepriimamas, jeigu pagal Lietuvos Respublikos sudarytą tarptautinę sutartį dėl neteisėtai esančių asmenų grąžinimo (readmisijos) neteisėtai Lietuvos Respublikoje esantį užsienietį priima atgal:
>>> 1) Europos Sąjungos valstybė narė, jeigu ši sutartis įsigaliojo iki 2009 m. sausio 13 d.;
2) valstybė, kuri nėra Europos Sąjungos valstybė narė.“

### xa32cc45d709
Tool says: a time limit has passed.
Details: terminas 2009-01-13 ankstesnis už priėmimo datą 2014-12-09 | limit: 2009-01-13, adopted: 2014-12-09
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ĮSTATYMO „DĖL UŽSIENIEČIŲ TEISINĖS PADĖTIES“ NR. IX-2206 PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos administracinių bylų teisenos įstatymas
Citing article, whole:


### a9031bb82f45
Tool says: a number is skipped.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos administracinių bylų teisenos įstatymas

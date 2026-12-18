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

## LIETUVOS RESPUBLIKOS REGLAMENTUOJAMŲ PROFESINIŲ KVALIFIKACIJŲ PRIPAŽINIMO ĮSTATYMAS 2008 m. balandžio 3 d. Nr. X-1478 Vilnius
Citing article, whole:
19 straipsnis. Pranešimo (notifikavimo) procedūra
1. Lietuvos Respublika praneša (notifikuoja) Europos Komisijai apie savo priimtus įstatymus ir kitus teisės aktus dėl formalios kvalifikacijos įrodymų išdavimo šio įstatymo III dalies III skyriuje nurodytoms profesijoms.
2. Lietuvos Respublika taip pat praneša (notifikuoja) kitoms valstybėms narėms dėl šio skyriaus 8 skirsnyje nurodytų formalios kvalifikacijos įrodymų.
3. Lietuvos Respublikos Vyriausybė paskiria institucijas šio straipsnio 1 ir 2 dalyse numatytoms funkcijoms atlikti.
4. Į šio straipsnio 1 dalyje nurodytą pranešimą įtraukiama informacija apie studijų programų trukmę ir turinį.
5. Šio straipsnio 1 dalyje nurodytas pranešimas perduodamas per IMI.

### x8ae5f6ff2e3
Tool says: a time limit has passed.
Details: terminas 1990-10-03 ankstesnis už priėmimo datą 2008-04-03 | limit: 1990-10-03, adopted: 2008-04-03
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS REGLAMENTUOJAMŲ PROFESINIŲ KVALIFIKACIJŲ PRIPAŽINIMO ĮSTATYMAS 2008 m. balandžio 3 d. Nr. X-1478 Vilnius

### xb9788d914ae
Tool says: a time limit has passed.
Details: terminas 1992-04-03 ankstesnis už priėmimo datą 2008-04-03 | limit: 1992-04-03, adopted: 2008-04-03
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS REGLAMENTUOJAMŲ PROFESINIŲ KVALIFIKACIJŲ PRIPAŽINIMO ĮSTATYMAS 2008 m. balandžio 3 d. Nr. X-1478 Vilnius

### x2c1b8464e04
Tool says: a time limit has passed.
Details: terminas 1993-01-01 ankstesnis už priėmimo datą 2008-04-03 | limit: 1993-01-01, adopted: 2008-04-03
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS REGLAMENTUOJAMŲ PROFESINIŲ KVALIFIKACIJŲ PRIPAŽINIMO ĮSTATYMAS 2008 m. balandžio 3 d. Nr. X-1478 Vilnius

### x4da09cf8945
Tool says: a time limit has passed.
Details: terminas 1991-08-20 ankstesnis už priėmimo datą 2008-04-03 | limit: 1991-08-20, adopted: 2008-04-03
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS REGLAMENTUOJAMŲ PROFESINIŲ KVALIFIKACIJŲ PRIPAŽINIMO ĮSTATYMAS 2008 m. balandžio 3 d. Nr. X-1478 Vilnius

### xeed676a68ec
Tool says: a time limit has passed.
Details: terminas 1991-08-21 ankstesnis už priėmimo datą 2008-04-03 | limit: 1991-08-21, adopted: 2008-04-03
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS REGLAMENTUOJAMŲ PROFESINIŲ KVALIFIKACIJŲ PRIPAŽINIMO ĮSTATYMAS 2008 m. balandžio 3 d. Nr. X-1478 Vilnius

### x0eadfcbcaf6
Tool says: a time limit has passed.
Details: terminas 1990-03-11 ankstesnis už priėmimo datą 2008-04-03 | limit: 1990-03-11, adopted: 2008-04-03
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS REGLAMENTUOJAMŲ PROFESINIŲ KVALIFIKACIJŲ PRIPAŽINIMO ĮSTATYMAS 2008 m. balandžio 3 d. Nr. X-1478 Vilnius

### x0fb149893b2
Tool says: a time limit has passed.
Details: terminas 1999-12-31 ankstesnis už priėmimo datą 2008-04-03 | limit: 1999-12-31, adopted: 2008-04-03
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS REGLAMENTUOJAMŲ PROFESINIŲ KVALIFIKACIJŲ PRIPAŽINIMO ĮSTATYMAS 2008 m. balandžio 3 d. Nr. X-1478 Vilnius

---

## LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 1, 2, 5, 6, 10, 13, 20, 23, 35, 36, 38, 39, 40, 41, 58, 59 STRAIPSNIŲ, III SKYRIAUS IR ĮSTAT
Citing article, whole:
12 straipsnis. 38 straipsnio pakeitimas
Pakeisti 38 straipsnį ir jį išdėstyti taip:
„38 straipsnis. Asmenys, turintys teisę gauti našlaičių pensiją
>>> 1. Teisę gauti našlaičių pensiją turi mirusio (paskelbto mirusiu) asmens vaikai ir įvaikiai iki 18 metų, taip pat vyresni mirusio (paskelbto mirusiu) asmens vaikai ir įvaikiai, pripažinti asmenimis su negalia (iki 2023 m. gruodžio 31 d. – nedarbingais ar iš dalies darbingais, iki 2005 m. liepos 1 d. – invalidais) iki dienos (įskaitytinai), kurią jiems sukanka 24 metai, taip pat tie, kurie dėl ligos ar traumos, atsiradusios, iki jiems sukako 24 metai, padarinių asmenimis su negalia (iki 2023 m. gruodžio 31 d. – nedarbingais ar iš dalies darbingais, iki 2005 m. liepos 1 d. – invalidais) pripažinti po 24 metų sukakties dienos, tačiau ne vėliau kaip iki dienos (įskaitytinai), kurią jiems sukanka 26 metai, ir jeigu jie nuo pripažinimo asmenimis su negalia (iki 2023 m. gruodžio 31 d. – nedarbingais ar iš dalies darbingais, iki 2005 m. liepos 1 d. – invalidais) dienos nuolat yra pripažinti asmenimis su negalia (iki 2023 m. gruodžio 31 d. – nedarbingais ar iš dalies darbingais, iki 2005 m. liepos 1 d. – invalidais).
2. Bendrojo ugdymo programų ar formaliojo profesinio ugdymo programų mokiniai ir nuolatinių studijų programų studentai, sukakę 18 metų, turi teisę gauti našlaičių pensiją iki mokymosi arba studijų pagal šias programas baigimo (išskyrus bendrojo ugdymo programų mokinius, kurie turi teisę gauti našlaičių pensiją iki tų metų, kuriais jie baigia mokytis pagal šias programas, rugpjūčio 31 d.), bet ne ilgiau, iki jiems sukaks 24 metai.
3. Teisė gauti našlaičių pensiją išlieka:
>>> 1) kai nedarbingu ar iš dalies darbingu (iki 2005 m. liepos 1 d. – invalidu) pripažintas našlaitis senatvės pensijos amžių sukako iki 2023 m. gruodžio 31 d. našlaičių pensijos gavimo laikotarpiu;
2) šio straipsnio 2 dalyje nustatytus reikalavimus atitinkantiems našlaičiams, kurie tais pačiais kalendoriniais metais baigė bendrojo ugdymo programą ir įstojo į švietimo įstaigą mokytis pagal formaliojo profesinio ugdymo programą ar studijuoti pagal nuolatinių studijų programą, – laikotarpiu nuo rugsėjo 1 dienos iki dienos, kurią švietimo įstaigoje prasideda mokslo ar studijų metai pagal formaliojo profesinio ugdymo programą ar nuolatinių studijų programą, pagal kurią mokytis ar studijuoti įstojo našlaitis.
4. Našlaičiui teisė gauti našlaičių pensiją išlieka, kai nurodytos pensijos mokėjimas nutraukiamas, nes našlaičiui nustatytas didesnis negu 55 procentų dalyvumo lygis, tačiau, nepraėjus 3 metams nuo dienos, kurią buvo nutrauktas našlaičių pensijos mokėjimas, jis pripažįstamas asmeniu su negalia. Tokiu atveju našlaičių pensija vėl pradedama mokėti nuo dienos, nuo kurios našlaičiui vėl nustatytas dalyvumo lygis.“

### x29d4c438585
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2023-12-14 | limit: 2005-07-01, adopted: 2023-12-14
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 1, 2, 5, 6, 10, 13, 20, 23, 35, 36, 38, 39, 40, 41, 58, 59 STRAIPSNIŲ, III SKYRIAUS IR ĮSTATYMO 3, 6 PRIEDŲ PAKEITIMO ĮSTATYMAS

### x3a28945ef7d
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2023-12-14 | limit: 2005-07-01, adopted: 2023-12-14
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 1, 2, 5, 6, 10, 13, 20, 23, 35, 36, 38, 39, 40, 41, 58, 59 STRAIPSNIŲ, III SKYRIAUS IR ĮSTATYMO 3, 6 PRIEDŲ PAKEITIMO ĮSTATYMAS

### xd075d6cf9b2
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2023-12-14 | limit: 2005-07-01, adopted: 2023-12-14
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 1, 2, 5, 6, 10, 13, 20, 23, 35, 36, 38, 39, 40, 41, 58, 59 STRAIPSNIŲ, III SKYRIAUS IR ĮSTATYMO 3, 6 PRIEDŲ PAKEITIMO ĮSTATYMAS

### xfd71e3a35ec
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2023-12-14 | limit: 2005-07-01, adopted: 2023-12-14
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 1, 2, 5, 6, 10, 13, 20, 23, 35, 36, 38, 39, 40, 41, 58, 59 STRAIPSNIŲ, III SKYRIAUS IR ĮSTATYMO 3, 6 PRIEDŲ PAKEITIMO ĮSTATYMAS

### x0e711fedd79
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2023-12-14 | limit: 2005-07-01, adopted: 2023-12-14
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 1, 2, 5, 6, 10, 13, 20, 23, 35, 36, 38, 39, 40, 41, 58, 59 STRAIPSNIŲ, III SKYRIAUS IR ĮSTATYMO 3, 6 PRIEDŲ PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos sveikatos draudimo įstatymas
Citing article, whole:
23 straipsnis. Privalomojo sveikatos draudimo fondo biudžeto ir jo rezervo lėšų naudojimas ir investavimas
>>> 1. Pagrindinės Privalomojo sveikatos draudimo fondo biudžeto rezervo dalies lėšos skirstomos Vyriausybės nutarimu. Privalomojo sveikatos draudimo fondo biudžeto rezervo rizikos valdymo dalies lėšos naudojamos sveikatos apsaugos ministro sprendimu, įvertinus Valstybinės ligonių kasos ir Privalomojo sveikatos draudimo tarybos nuomones. Privalomojo sveikatos draudimo fondo biudžeto rezervo lėšų skyrimo ir naudojimo tvarką nustato Vyriausybė. Privalomojo sveikatos draudimo fondo biudžeto rezervo lėšos skiriamos ir naudojamos nepažeidžiant Fiskalinės sutarties įgyvendinimo konstitucinio įstatymo 4 straipsnio 2 dalies nuostatų.
2. Privalomojo sveikatos draudimo fondo biudžeto rezervo rizikos valdymo dalies lėšos naudojamos:
1) Privalomojo sveikatos draudimo fondo biudžeto pajamų trūkumui padengti, kai nevykdomas einamųjų metų Privalomojo sveikatos draudimo fondo biudžeto rodiklių patvirtinimo įstatymu nustatytas einamųjų metų pajamų planas ir neužtenka apyvartos lėšų šio Įstatymo II skyriuje nurodytai Privalomojo sveikatos draudimo fondo biudžeto lėšomis kompensuojamai sveikatos priežiūrai apmokėti;
2) Privalomojo sveikatos draudimo fondo biudžeto pajamoms ir išlaidoms, paskirstytoms metų ketvirčiais, subalansuoti;
3) šio Įstatymo II skyriuje nurodytai Privalomojo sveikatos draudimo fondo biudžeto lėšomis kompensuojamai sveikatos priežiūrai apmokėti;
4) Privalomojo sveikatos draudimo fondo biudžeto išlaidoms, susidariusioms dėl ekstremaliosios situacijos ar ekstremaliojo įvykio, apmokėti, kai šiam tikslui neužtenka einamųjų metų Privalomojo sveikatos draudimo fondo biudžeto lėšų;
5) šio Įstatymo 15 straipsnio 5 dalyje nurodytoms valstybės deleguotoms funkcijoms finansuoti, kai tam neužtenka skirtų valstybės biudžeto asignavimų.
3. Pagrindinės Privalomojo sveikatos draudimo fondo biudžeto rezervo dalies lėšos naudojamos:
1) Privalomojo sveikatos draudimo fondo biudžeto pajamų trūkumui kompensuoti, kai nesurenkama 1/12 ar daugiau einamųjų metų Privalomojo sveikatos draudimo fondo biudžeto rodiklių patvirtinimo įstatymu nustatytų einamųjų metų planuotų Privalomojo sveikatos draudimo fondo biudžeto pajamų ir neužtenka šio biudžeto apyvartos lėšų;
2) šio straipsnio 2 dalies 4 ir 5 punktuose nurodytiems tikslams, kai Privalomojo sveikatos draudimo fondo biudžeto rezervo rizikos valdymo dalies lėšų einamaisiais biudžetiniais metais neužtenka šiems tikslams įgyvendinti.
4. Valstybinė ligonių kasa Privalomojo sveikatos draudimo fondo biudžeto ir jo rezervo lėšas laiko, kaip nustatyta Lietuvos Respublikos valstybės iždo įstatyme, įstaigos tvarkomoje sąskaitoje valstybės ižde ir (arba) konkurso būdu pasirinktoje finansų įstaigoje arba investuoja šio straipsnio 5 dalyje nustatyta tvarka.
5. Valstybinei ligonių kasai priėmus su Finansų ministerija suderintą sprendimą investuoti laikinai laisvas (šio Įstatymo nustatyta tvarka nepaskirstytas ir mokėjimams atlikti nenaudojamas) Privalomojo sveikatos draudimo fondo lėšas, jos pervedamos į Finansų ministerijos nurodytą valstybės iždo sąskaitą. Šias lėšas neatlygintinai valdo ir sprendimus dėl jų investavimo finansų ministro nustatyta tvarka priima Finansų ministerija, garantuodama, kad investuotos lėšos ir investavimo metu gautos pajamos Valstybinės ligonių kasos pageidavimu būtų grąžinamos į Privalomojo sveikatos draudimo fondo sąskaitą. Pajamos, gautos investuojant, naudojamos tik šiame Įstatyme nustatytoms Privalomojo sveikatos draudimo fondo biudžeto išlaidoms apmokėti. Valstybinė ligonių kasa Finansų ministerijai investavimo išlaidas kompensuoja šio Įstatymo 21 straipsnio 1 dalies 4 punkte numatytomis lėšomis.

### fd344624f7bc
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Privalomojo sveikatos draudimo taryba“, kuri paskutinį teisės aktą registre priėmė 2002-04-23
Register: „Privalomojo sveikatos draudimo taryba“ adopted 36 acts, the first 1999-02-11, the last 2002-04-23.
Adopted / register number of the citing law: Lietuvos Respublikos sveikatos draudimo įstatymas

---

## LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 1, 2, 5, 6, 10, 13, 20, 23, 35, 36, 38, 39, 40, 41, 58, 59 STRAIPSNIŲ, III SKYRIAUS IR ĮSTAT
Citing article, whole:
17 straipsnis. 59 straipsnio pakeitimas
¶1 Pakeisti 59 straipsnio 1 dalį ir ją išdėstyti taip:
>>> ¶2 „1. Asmenų, kurie gauna netekto darbingumo ar invalidumo pensijas, paskirtas iki 2017 m. gruodžio 31 d., ir kuriems pensija nebuvo paskirta pagal šio įstatymo 49 straipsnį, pensijų dydžiai gali būti naujinami, per metus įskaitant tiek apskaitos vienetų, kiek pagal šio įstatymo 13 straipsnį apskaičiuotas dydis viršija dydį 0,78 · K, kur K – asmens draudžiamųjų pajamų koeficientas už laikotarpį po 1994 metų, pagal kurį mokama netekto darbingumo ar invalidumo pensija.“

### x33183186366
Tool says: a time limit has passed.
Details: terminas 2017-12-31 ankstesnis už priėmimo datą 2023-12-14 | limit: 2017-12-31, adopted: 2023-12-14
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 1, 2, 5, 6, 10, 13, 20, 23, 35, 36, 38, 39, 40, 41, 58, 59 STRAIPSNIŲ, III SKYRIAUS IR ĮSTATYMO 3, 6 PRIEDŲ PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos Konstitucija
Citing article, whole:
118 straipsnis
¶1 Ikiteisminį tyrimą organizuoja ir jam vadovauja, valstybinį kaltinimą baudžiamosiose bylose palaiko prokuroras.
¶2 Prokuroras įstatymo nustatytais atvejais gina asmens, visuomenės ir valstybės teises bei teisėtus interesus.
¶3 Prokuroras, vykdydamas savo funkcijas, yra nepriklausomas ir klauso tik įstatymo.
¶4 Lietuvos Respublikos prokuratūra yra Generalinė prokuratūra ir teritorinės prokuratūros.
>>> ¶5 Generalinį prokurorą skiria ir atleidžia Respublikos Prezidentas Seimo pritarimu.
¶6 Prokurorų skyrimo ir atleidimo tvarką, jų statusą nustato įstatymas.
¶7 X SKIRSNIS
¶8 VIETOS SAVIVALDA IR VALDYMAS

### 012f6a23624f
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos generalinis prokuroras“, kuri paskutinį teisės aktą registre priėmė 2013-11-13
Register: „Lietuvos Respublikos generalinis prokuroras“ adopted 82 acts, the first 1999-12-29, the last 2013-11-13.
Adopted / register number of the citing law: Lietuvos Respublikos Konstitucija

---

## LIETUVOS RESPUBLIKOS ŽEMĖS ĮSTATYMO NR. I-446 2, 7, 10, 11, 12, 13, 22, 27, 30, 34, 35, 37, 39, 40, 41, 43, 45, 46, 47, 48, 49, 50, 51, 52 STRAIPSNIŲ PAKEITIMO 
Citing article, whole:
5 straipsnis. 11 straipsnio pakeitimas
Pakeisti 11 straipsnį ir jį išdėstyti taip:
„11 straipsnis. Valstybinės žemės nuosavybės teisės perleidimas
1. Valstybinės žemės sklypus kitų asmenų nuosavybėn įstatymų ir kitų teisės aktų nustatyta tvarka perleidžia:
1) centralizuotai valdomo valstybės turto valdytojas – kai valstybinės žemės sklypai pagal teritorijų planavimo dokumentus ar žemės valdos projektus yra priskirti įstatymų nustatyta tvarka, pritarus Nacionalinei žemės tarnybai Vyriausybės nustatyta tvarka, parduodamam valstybei arba savivaldybei nuosavybės teise priklausančiam nekilnojamajam turtui arba viešųjų įstaigų, kurių savininkė ar dalininkė, turinti pusę ar daugiau balsų visuotiniame dalininkų susirinkime, yra valstybė, nuosavybės teise priklausantiems statiniams, patalpoms ar jų dalims ir kitų viešųjų įstaigų nuosavybės teise priklausantiems statiniams, patalpoms ar jų dalims, kurių pardavimui centralizuotai valdomo valstybės turto valdytojas konkurencingos procedūros būdu buvo atrinktas kaip atitinkamų paslaugų teikėjas. Valstybinės žemės pirkimo–pardavimo sutartį sudaro centralizuotai valdomo valstybės turto valdytojo vadovas;
2) Vyriausybė – kai šio ir kitų įstatymų nustatytais atvejais valstybinės žemės sklypai yra perduodami neatlygintinai savivaldybių nuosavybėn;
3) Nacionalinė žemės tarnyba – visais kitais atvejais. Sprendimą parduoti valstybinės žemės sklypą priima ir valstybinės žemės pirkimo–pardavimo sutartį sudaro Nacionalinės žemės tarnybos vadovas arba jo įgaliotas administracijos padalinio vadovas.
2. Valstybinės žemės pirkimo-pardavimo sutartyje turi būti numatoma, kad pirkėjas savo lėšomis per 3 mėnesius nuo žemės sklypo perdavimo privalo įregistruoti nuosavybės teisę į žemės sklypą Nekilnojamojo turto registre. Jeigu per nustatytą 3 mėnesių laikotarpį pirkėjas neįregistruoja nuosavybės teisės perėjimo fakto, valstybinės žemės pardavėjas turi kreiptis į teismą su prašymu dėl valstybinės žemės pirkimo-pardavimo sutarties įregistravimo ir dėl nuostolių, patirtų dėl sutarties neįregistravimo, atlyginimo.
3. Pagal Žemės reformos įstatymą suformuoti valstybinės žemės sklypai parduodami Žemės reformos įstatymo nustatyta tvarka.
4. Valstybinės žemės sklypai, išskyrus šio straipsnio 5 dalyje nustatytus atvejus, parduodami aukciono būdu asmeniui, kuris už parduodamą žemės sklypą pasiūlo didžiausią kainą.
5. Valstybinės žemės sklypai parduodami be aukciono:
1) jeigu jie užstatyti fiziniams ir juridiniams asmenims nuosavybės teise priklausančiais statiniais ar įrenginiais ir naudojami bei būtini jiems eksploatuoti pagal pagrindinę žemės naudojimo paskirtį ir (ar) naudojimo būdą, išskyrus valstybinės žemės sklypus, kuriuose pastatyti laikini statiniai, nutiesti tik inžineriniai tinklai ir (ar) pastatyti tik neturintys aiškios funkcinės priklausomybės ar apibrėžto naudojimo arba ūkinės veiklos pobūdžio statiniai, kurie tarnauja pagrindiniam statiniui ar įrenginiui arba jo priklausiniui, išskyrus valstybinės žemės sklypus, kurie yra reikalingi viešosioms įstaigoms nuosavybės teise priklausantiems statiniams, patalpoms ar jų dalims eksploatuoti ir yra Vyriausybės nustatyta tvarka, pritarus Nacionalinei žemės tarnybai Vyriausybės nustatyta tvarka, parduodami centralizuotai valdomo valstybės turto valdytojo organizuojamuose viešuose aukcionuose, taip pat išskyrus šio straipsnio 11 dalyje nurodytą išimtį. Valstybinės žemės sklypai parduodami tokio dydžio, kuris yra naudojamas ir būtinas statiniams ar įrenginiams eksploatuoti pagal Nekilnojamojo turto kadastre įrašytą jų tiesioginę paskirtį;
>>> 2) jeigu teisės aktų nustatyta tvarka jie suteikti sodininkų bendrijoms, – šių bendrijų nariams, taip pat kiti mėgėjų sodo teritorijoje esantys žemės sklypai – jų naudotojams. Sodo sklypai, sodininkų bendrijos valdybos sprendimais suteikti bendrijų nariams ir naudotojams iki 1995 m. gegužės 18 d., prilyginami suteiktiems teisės aktų nustatyta tvarka;
3) jeigu teisės aktų nustatyta tvarka jie suteikti individualiems gyvenamiesiems namams statyti miesto ir kaimo gyvenamosiose vietovėse ir už šiuos valstybinės žemės sklypus nustatyta tvarka įmokėtos įmokos pinigais ar valstybės vienkartinėmis išmokomis;
4) jeigu jie įsiterpę tarp privačių žemės sklypų ir neviršija šio įstatymo 9 straipsnio 7 dalyje ar Saugomų teritorijų įstatyme, ar Žemės reformos įstatyme, ar Žemės ūkio paskirties žemės įsigijimo įstatyme, ar Miškų įstatyme nustatyto dydžio, – šių sklypų savininkams;
5) jeigu jie yra su įrengtais akvakultūros tvenkiniais (įskaitant užtvankos įrenginių užimtą žemę), – tvenkiniuose akvakultūrai naudojamų statinių ar įrenginių savininkams. Iš valstybės įsigyto žemės sklypo pagrindinė žemės naudojimo paskirtis ir veiklos žemės sklype pobūdis (žuvų veisimas, auginimas ir žvejyba akvakultūros tvenkiniuose) keičiami ne anksčiau kaip po 5 metų nuo šio žemės sklypo įsigijimo dienos;
6) jeigu žemės sklypas valstybei priklauso bendrosios dalinės nuosavybės teise su kitais bendraturčiais – privačiais asmenimis, – šiems bendraturčiams, kai nėra galimybės atidalinti valstybei nuosavybės teise priklausančios žemės sklypo dalies ir suformuoti atskiro žemės sklypo ir išskyrus atvejus, kai sklypas užstatytas statiniais ir (ar) įrenginiais;
7) kitais valstybinės žemės nuosavybės teisės perleidimą reglamentuojančių įstatymų nustatytais atvejais.
6. Parduodamų valstybinės žemės sklypų dydis nustatomas pagal teritorijų planavimo dokumentus ar žemės valdos projektus. Didžiausius parduodamų valstybinės žemės sklypų dydžius nustato Žemės reformos ir kiti įstatymai.
7. Valstybinės žemės sklypų pardavimo aukciono būdu ir be aukciono tvarką nustato Vyriausybė.
8. Žemės ūkio paskirties ir miškų ūkio paskirties valstybinės žemės, taip pat gamtos ir kultūros paveldo objektų teritorijose bei kitose saugomose teritorijose esančios valstybinės žemės perleidimo ypatumus gali nustatyti kiti įstatymai.
9. Vandens telkiniai, išskyrus priskirtus valstybinės reikšmės paviršiniams vandens telkiniams, šio įstatymo ir Žemės reformos įstatymo nustatyta tvarka ir sąlygomis gali būti perleidžiami fizinių ir juridinių asmenų nuosavybėn.
10. Valstybinės žemės sklypų, reikalingų naujos branduolinės (atominės) elektrinės, nurodytos Lietuvos Respublikos branduolinės (atominės) elektrinės įstatyme, projektui įgyvendinti, perleidimo tvarką ir sąlygas nustato Branduolinės (atominės) elektrinės įstatymas.
11. Valstybinė žemė negali būti parduodama privačion nuosavybėn, jeigu pagal teritorijų planavimo dokumentus nustatyta, kad statiniai ir (ar) įrenginiai, esantys valstybinėje žemėje turi būti nugriauti (nukelti ar pašalinti).“

### x4334ddcc080
Tool says: a time limit has passed.
Details: terminas 1995-05-18 ankstesnis už priėmimo datą 2023-06-29 | limit: 1995-05-18, adopted: 2023-06-29
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ŽEMĖS ĮSTATYMO NR. I-446 2, 7, 10, 11, 12, 13, 22, 27, 30, 34, 35, 37, 39, 40, 41, 43, 45, 46, 47, 48, 49, 50, 51, 52 STRAIPSNIŲ PAKEITIMO IR ĮSTATYMO PAPILDYMO 30^1, 35^1, 35^2 I

---

## Lietuvos Respublikos amnestijos už kai kurių operacijų užsienio valiuta norminių aktų pažeidimą įstatymas
Citing article, whole:
1 straipsnis. Amnestijos taikymas ir vykdymas
>>> 1. Lietuvos Respublikos Seimas, atsižvelgdamas į tai, kad 1993 metais, įvedus Lietuvos nacionalinę valiutą litą, įvairiems atsiskaitymams buvo naudojama Rusijos valiuta rublis ir padarytos veikos, numatytos iki 1995 m. sausio 1 d. galiojusiame Lietuvos Respublikos baudžiamojo kodekso 87 straipsnyje, vadovaudamasis teisingumo principais, priima šį įstatymą.
>>> 2. Atleisti nuo baudžiamosios atsakomybės asmenis, nuo 1993 m. rugpjūčio 1 d. iki 1995 m. sausio 1 d. padariusius veikas, numatytas iki 1995 m. sausio 1 d. galiojusiame Baudžiamojo kodekso 87 straipsnyje (dabar galioja Baudžiamojo kodekso 329 straipsnis) už operacijų Rusijos valiuta taisyklių pažeidimą.
3. Asmenims, padariusiems veikas, pažeidžiančias operacijų kita užsienio valiuta taisykles, ši amnestija netaikoma.
4. Asmenis, nuteistus už operacijų Rusijos valiuta taisyklių pažeidimą, atleisti nuo neatliktos bausmės, o nuteistiesiems už kelis nusikaltimus sumažinti bausmę ta bausmės dalimi, kuri buvo paskirta už operacijų Rusijos valiuta taisyklių pažeidimą. Jeigu buvo naudojama kartu ir kita užsienio valiuta, asmenys nuo bausmės neatleidžiami ir bausmė nemažinama.
5. Baudžiamosios bylos, kuriose tiriamos veikos dėl operacijų Rusijos valiuta taisyklių pažeidimų, padarytos šio įstatymo 2 dalyje nurodytu laikotarpiu, nutraukiamos ir naujos dėl nurodytų veikų – nekeliamos.
6. Šį įstatymą vykdo:
1) teismai – asmenims, kurių bylos neišnagrinėtos arba išnagrinėtos ir nuosprendžiai įsiteisėję, bausmės vykdymas atidėtas;
2) kvotos ir tardymo organai – asmenims, kurių bylos ir medžiagos tiriamos;
3) policijos komisariatai – asmenims, nuteistiems pataisos darbais be laisvės atėmimo.
7. Kvotos, tardymo ir policijos institucijų nutarimai dėl amnestijos taikymo turi būti patvirtinti apylinkės teismo teisėjo.
8. Ginčytinus klausimus dėl amnestijos taikymo sprendžia Lietuvos Respublikos teismai Baudžiamojo proceso kodekso 414 straipsnio nustatyta tvarka.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS ALGIRDAS BRAZAUSKAS
______________

### x729de3607d8
Tool says: a time limit has passed.
Details: terminas 1995-01-01 ankstesnis už priėmimo datą 1996-07-10 | limit: 1995-01-01, adopted: 1996-07-10
Adopted / register number of the citing law: Lietuvos Respublikos amnestijos už kai kurių operacijų užsienio valiuta norminių aktų pažeidimą įstatymas

### x67c159546f1
Tool says: a time limit has passed.
Details: terminas 1995-01-01 ankstesnis už priėmimo datą 1996-07-10 | limit: 1995-01-01, adopted: 1996-07-10
Adopted / register number of the citing law: Lietuvos Respublikos amnestijos už kai kurių operacijų užsienio valiuta norminių aktų pažeidimą įstatymas

### x64c1fe2f568
Tool says: a time limit has passed.
Details: terminas 1995-01-01 ankstesnis už priėmimo datą 1996-07-10 | limit: 1995-01-01, adopted: 1996-07-10
Adopted / register number of the citing law: Lietuvos Respublikos amnestijos už kai kurių operacijų užsienio valiuta norminių aktų pažeidimą įstatymas

---

## LIETUVOS RESPUBLIKOS VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO NR. I-1336 PAKEITIMO ĮSTATYMO NR. XII-2508 1 IR 2 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, whole:
2 straipsnis. 1 straipsnyje išdėstyto Lietuvos Respublikos valstybinio socialinio draudimo įstatymo 7 straipsnio pakeitimas
¶1 Pakeisti 1 straipsnyje išdėstyto Lietuvos Respublikos valstybinio socialinio draudimo įstatymo 7 straipsnio 1 dalį ir ją išdėstyti taip:
>>> ¶2 „1. Lietuvos Respublikos ar Europos Sąjungos valstybės narės nuolatiniai gyventojai, ne jaunesni kaip 16 metų, jeigu jie nėra sukakę senatvės pensijos amžiaus arba nėra pripažinti nedarbingais ar iš dalies darbingais (iki 2005 m. liepos 1 d. – invalidais), gali savanoriškai draustis ligos socialiniu draudimu ligos išmokoms ir motinystės socialiniu draudimu motinystės išmokoms tuo laikotarpiu, kai jie nėra draudžiami šios rūšies socialiniu draudimu. Socialinio draudimo įmokų ir išmokų mokėjimo tvarką, dydžius, išmokų skyrimo ir mokėjimo sąlygas bei sutarčių sudarymo tvarką nustato Vyriausybė ar jos įgaliota institucija.“

### x1cf4b139bdb
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2016-12-20 | limit: 2005-07-01, adopted: 2016-12-20
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO NR. I-1336 PAKEITIMO ĮSTATYMO NR. XII-2508 1 IR 2 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos karo padėties įstatymas
Citing article, whole:
2 straipsnis. Pagrindinės šio įstatymo sąvokos
1. Ginkluotosios pajėgos – Lietuvos kariuomenė ir, įvedus karo padėtį, kitos institucijos: Valstybės sienos apsaugos tarnyba prie Lietuvos Respublikos vidaus reikalų ministerijos (toliau – Valstybės sienos apsaugos tarnyba), Viešojo saugumo tarnyba prie Lietuvos Respublikos vidaus reikalų ministerijos (toliau – Viešojo saugumo tarnyba), Lietuvos Respublikos vadovybės apsaugos tarnyba, Antrasis operatyvinių tarnybų departamentas prie Lietuvos Respublikos krašto apsaugos ministerijos (toliau – Antrasis operatyvinių tarnybų departamentas) ir Lietuvos šaulių sąjungos koviniai būriai, taip pat šio įstatymo nustatyta tvarka ginkluotosioms pajėgoms priskirti koviniai asmenų ir jų organizacijų ginkluoto pasipriešinimo vienetai ir partizanų vienetai, veikiantys okupuotoje Lietuvos valstybės teritorijoje.
>>> 2. Ginkluotųjų pajėgų vadas – Lietuvos kariuomenės vadas, kuris, įvedus karo padėtį, vadovauja ginkluotosioms pajėgoms.
3. Karinės jėgos naudojimas – ginklų, sprogmenų, karinės technikos ir kitų priemonių, kurių nedraudžia tarptautinė teisė, naudojimas. Karinės jėgos naudojimui taip pat prilyginamas akivaizdžiai išreikštas ir demonstruojamas ketinimas panaudoti karinę jėgą.
4. Karo padėtis – ypatinga teisinė padėtis, įvedama Lietuvos Respublikos Konstitucijos ir įstatymų nustatyta tvarka, prireikus ginti Tėvynę arba vykdyti Lietuvos valstybės tarptautinius įsipareigojimus, kurios metu taikomas specialus įstatymuose nustatytas valstybės ir savivaldybių institucijų ir įstaigų, ūkio subjektų, kitų juridinių asmenų, organizacijų, neturinčių juridinio asmens statuso, veiklos, asmens teisių, laisvių ir pareigų reglamentavimas.
5. Komendanto valanda – paros laikas, kada draudžiama būti viešosiose vietose be karo komendanto ar jo įgalioto asmens išduoto leidimo.
6. Laikinasis turto paėmimas – atlygintinas privačios nuosavybės teise fiziniams ar juridiniams asmenims, organizacijoms, neturinčioms juridinio asmens statuso, priklausančio turto paėmimas valstybės reikmėms, numatant tą turtą grąžinti, jeigu jis išliks, išnykus priežastims, dėl kurių yra paimamas.
7. Tautos pasipriešinimo vadovybė – dėl agresijos ar okupacijos negalint veikti pagal Konstituciją sudarytoms valstybės valdžios institucijoms ir valstybės gynybos civilinei ir karinei vadovybei bei jos paskirtiems pareigūnams, besipriešinančios Tautos atstovų sudaryta institucija (institucijos), įgaliota vadovauti Tautos pasipriešinimui, remiantis Konstitucijos ir įstatymų nuostatomis, taip pat šios institucijos (institucijų) įgaliota ginkluotųjų pajėgų vadovybė.
8. Turto rekvizicija – atlygintinas privačios nuosavybės teise fiziniams ar juridiniams asmenims, organizacijoms, neturinčioms juridinio asmens statuso, priklausančio turto paėmimas valstybės reikmėms, nenumatant to turto grąžinti.
9. Uždaroji teritorija – teritorija, kurioje dėl karinės jėgos naudojimo taikomi atvykimo ir išvykimo apribojimai.
10. Kitos šiame įstatyme vartojamos sąvokos suprantamos taip, kaip jos apibrėžiamos Lietuvos Respublikos asmens duomenų teisinės apsaugos įstatyme, Lietuvos Respublikos krizių valdymo ir civilinės saugos įstatyme, Lietuvos Respublikos diplomatinės tarnybos įstatyme, Lietuvos Respublikos ginkluotos gynybos ir pasipriešinimo agresijai įstatyme, Lietuvos Respublikos ginklų ir šaudmenų kontrolės įstatyme, Lietuvos Respublikos įstatyme „Dėl užsieniečių teisinės padėties“, Lietuvos Respublikos karo prievolės ir alternatyviosios krašto apsaugos tarnybos įstatyme, Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatyme, Lietuvos Respublikos mobilizacijos ir priimančiosios šalies paramos įstatyme, Lietuvos Respublikos Lietuvos šaulių sąjungos įstatyme, Lietuvos Respublikos tarptautinių operacijų, pratybų ir kitų karinio bendradarbiavimo renginių įstatyme, Lietuvos Respublikos vadovybės apsaugos įstatyme, Lietuvos Respublikos valstybės informacinių išteklių valdymo įstatyme, Lietuvos Respublikos valstybės ir savivaldybių turto valdymo, naudojimo ir disponavimo juo įstatyme, Lietuvos Respublikos valstybės rezervo įstatyme, Lietuvos Respublikos valstybės sienos ir jos apsaugos įstatyme, Lietuvos Respublikos valstybės tarnybos įstatyme, Lietuvos Respublikos vidaus tarnybos statute, Lietuvos Respublikos viešojo administravimo įstatyme ir Lietuvos Respublikos žvalgybos įstatyme.

### 52cccff55ec8
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos kariuomenės vadas“, kuri paskutinį teisės aktą registre priėmė 2013-08-29
Register: „Lietuvos kariuomenės vadas“ adopted 19 acts, the first 2005-02-07, the last 2013-08-29.
Adopted / register number of the citing law: Lietuvos Respublikos karo padėties įstatymas

---

## Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymas
Citing article, long: the part in question whole, the rest shortened:
22 straipsnis. Atsinaujinančių energijos išteklių naudojimas elektros energijos gamybai jūrinėje teritorijoje ir šių išteklių naudojimo skatinimas
1. Vyriausybės įgaliota institucija, atsižvelgdama į šio įstatymo 5 straipsnio 2 dalies 17 punkte nurodytą tvarkos aprašą, atlieka jūrinės teritorijos tyrimus ir kitus ve […]
1) organizuoja specialiojo teritorijų planavimo dokumento parengimą;
2) organizuoja specialiojo teritorijų planavimo dokumento strateginį pasekmių aplinkai vertinimą;
3) organizuoja planuojamos ūkinės veiklos poveikio aplinkai vertinimą;
4) organizuoja kitų veiksmų, būtinų elektros energijos gamybos iš atsinaujinančių išteklių leistinumui ir galimybėms įvertinti, atlikimą.
2. Elektros tinklų galia ir pralaidumai rezervuojami 1,4 GW leistinos generuoti galios atsinaujinančius išteklius naudojančioms elektrinėms, numatomoms plėtoti jūrinėje t […]
3. Vyriausybės įgaliota institucija organizuoja atsinaujinančius išteklius naudojančių elektrinių, numatytų Vyriausybės nutarime dėl elektrinių plėtros jūrinėje teritorij […]
4. Jūrinės teritorijos dalis (dalys) atsinaujinančius energijos išteklius naudojančių elektrinių plėtrai ir eksploatacijai naudojama (naudojamos) tik turint Valstybinės e […]
5. Leidimus plėtrai ir eksploatacijai Valstybinė energetikos reguliavimo taryba išduoda konkurso būdu. Valstybinė energetikos reguliavimo taryba patikslina leidimą plėtra […]
6. Vyriausybės nutarimai dėl elektrinių plėtros jūrinėje teritorijoje rengiami kiekvienai jūrinės teritorijos daliai, kurioje tikslinga organizuoti konkursą (konkursus) a […]
7. Elektros energijos gamyba atsinaujinančius energijos išteklius naudojančiose elektrinėse jūrinės teritorijos dalyje (dalyse), vykdoma Vyriausybės ar jos įgaliotos inst […]
8. Elektrinių jūrinės teritorijos dalyje (dalyse) statyba ir elektros energijos gamyba gali būti vykdoma bendrai su kitomis valstybėmis narėmis, kaip tai numatyta šio įst […]
9. Konkursas naudoti jūrinę teritoriją Vyriausybės nutarime dėl elektrinių plėtros jūrinėje teritorijoje nustatytose dalyse, plėtojant ne didesnės, negu šiame nutarime nu […]
10. Konkursas laikomas neįvykusiu ir naują konkurso paskelbimo datą nustato Vyriausybė, kai:
1) dalyvauti konkurse užsiregistruoja mažiau negu du dalyviai;
2) į konkurso dalyvių sąrašą įrašyti mažiau negu du konkurso dalyviai;
3) į potencialių konkurso laimėtojų sąrašą neįrašomas nė vienas konkurso dalyvis;
4) potencialiu konkurso laimėtoju laikomas konkurso dalyvis, vadovaujantis Nacionaliniam saugumui užtikrinti svarbių objektų apsaugos įstatymu, nustatomas kaip neatitinka […]
11. Konkurse turi teisę dalyvauti Lietuvos Respublikos ir užsienio fiziniai ir (ar) juridiniai asmenys ir (ar) kitos organizacijos ar jų padaliniai, ar jungtinės veiklos sutarties pagrindu veikiančios asmenų grupės, atitinkantys šias sąlygas:
1) Valstybinei energetikos reguliavimo tarybai pateikę patvirtinimą, kad:
a) konkurso dalyvis atitinka europinės ir transatlantinės integracijos kriterijus, numatytus Lietuvos Respublikos Konstitucijos 47 straipsnio 3 dalies įgyvendinimo konsti […]
b) nuosavybės teise įsigiję konkurso dalyvio akcijų, teisių, pajų ar kapitalo dalių (toliau – akcijos) fiziniai ar juridiniai asmenys arba kiti ūkio subjektai (toliau – t […]
c) asmenys, kurie nėra konkurso dalyvio tiesioginiai akcininkai, netiesioginiai akcininkai ir (ar) galutiniai naudos gavėjai ir kuriems yra perleistos balsavimo teisės ši […]
d) kiekvienas jungtinės veiklos sutarties pagrindu veikiančios asmenų grupės asmuo atitinka šio punkto a, b ir c papunkčių nuostatas;
2) Valstybinei energetikos reguliavimo tarybai pateikę patvirtinimą, kad, konkurso dalyvį pripažinus konkurso laimėtoju, laimėtojas, įgyvendindamas elektrinių plėtros jūr […]
3) Valstybinei energetikos reguliavimo tarybai pateikę Konkursų organizavimo ir leidimų išdavimo tvarkos apraše nurodytus dokumentus, patvirtinančius dalyvio atitiktį Vyr […]
4) Valstybinei energetikos reguliavimo tarybai pateikę patvirtinimą, kad įsipareigoja prisiimti atsakomybę už prisijungimą prie elektros perdavimo tinklų sausumos teritor […]
5) pasirašę Elektros energetikos įstatymo 22 straipsnio 8 dalyje nurodytą ketinimų protokolą ir pateikę Elektros energetikos įstatymo 21^1 straipsnio 1 dalyje nurodytą as […]
6) Valstybinei energetikos reguliavimo tarybai pateikę patvirtinimą, kad statys naujas elektrines ar įrengs anksčiau neeksploatuotas elektrines, kurių statybai ar įrengim […]
7) Valstybinei energetikos reguliavimo tarybai sumokėję konkurso dalyvio mokestį, kuris Valstybinės energetikos reguliavimo tarybos nustatomas įvertinus konkurso organiza […]
8) įrenginiams įsigyti nėra pasinaudoję šio įstatymo 20 straipsnio 24 dalyje nurodytais paramos šaltiniais. Ši nuostata netaikoma asmenims, dalyvaujantiems šio įstatymo 2 […]
9) nėra iškelta bankroto byla arba kreditoriai nevykdo bankroto procedūrų ne teismo tvarka;
10) nėra iškelta restruktūrizavimo byla;
11) nėra priimtas teismo, kreditorių ar juridinio asmens dalyvių sprendimas likviduoti juridinį asmenį;
12) yra vykdomi įsipareigojimai, susiję su mokesčių mokėjimu. Asmuo laikomas įvykdžiusiu įsipareigojimus, susijusius su mokesčių mokėjimu, jeigu jo neįvykdytų įsipareigoj […]
13) yra įvykdyti įsipareigojimai, susiję su viešuosius interesus atitinkančių paslaugų lėšų mokėjimu, arba suderintas šių įsipareigojimų įvykdymo grafikas;
14) yra vykdomi įsipareigojimai, susiję su socialinio draudimo įmokų mokėjimu. Asmuo laikomas įvykdžiusiu įsipareigojimus, susijusius su socialinio draudimo įmokų mokėjim […]
15) per pastaruosius 5 metus nėra įsiteisėjęs apkaltinamasis teismo nuosprendis už nusikalstamas veikas nuosavybei, turtinėms teisėms ir turtiniams interesams, intelektin […]
16) juridinio asmens vadovas ar valdymo organo narys (nariai), ūkinės bendrijos tikrasis narys (nariai) ar fizinis asmuo neturi neišnykusio ar nepanaikinto teistumo arba  […]
>>> 17) pateikę informaciją apie pagrindinius planuojamo įgyvendinti elektrinių plėtros jūrinėje bei susijusios infrastruktūros statybos jūrinėje ir sausumos teritorijose projekto etapus, planuojamus statybų ir kitų susijusių darbų įgyvendinimo tvarkaraščius, kuriuose įtvirtinti terminai negali būti ilgesni negu šio straipsnio 29 dalyje, kai konkursas organizuojamas vadovaujantis šiuo straipsniu, ar 22^1 straipsnio 9 dalyje, kai konkursas organizuojamas vadovaujantis šio įstatymo [[22^1 straipsniu]], nustatyti terminai, planuojamus finansavimo šaltinius bei kitą Vyriausybės nustatytą su elektrinių plėtros jūrinėje teritorijoje projektu susijusią informaciją bei įsipareigojimą laiku ir tinkamai laikytis pateiktų elektrinių plėtros jūrinėje bei susijusios infrastruktūros statybos jūrinėje ir sausumos teritorijose projekto įgyvendinimo terminų bei kitų teisės aktuose nustatytų įsipareigojimų;
18) pateikę Valstybinei energetikos reguliavimo tarybai patvirtinimą, kad, laimėję konkursą, įsipareigoja per ne ilgesnį kaip 3 mėnesių laikotarpį, kai konkurso laimėtoja […]
12. Šio straipsnio 11 dalies 3 punkte nurodyti ūkio subjektai, kurių finansiniais pajėgumais remiasi konkurso dalyvis, prisiima solidariąją atsakomybę už elektrinių plėtr […]
13. Vertinant tiesioginių akcininkų, netiesioginių akcininkų, galutinių naudos gavėjų ir trečiųjų asmenų akcijų ir balsavimo teisių procentinę išraišką, taikomi šie princ […]
1) netiesioginis akcininkas ir (ar) galutinis naudos gavėjas neatitinka europinės ir transatlantinės integracijos kriterijų, jo turima akcijų paketo dalis nustatoma pagal […]
2) du ar daugiau tiesioginių akcininkų, netiesioginių akcininkų ir (ar) galutinių naudos gavėjų neatitinka europinės ir transatlantinės integracijos kriterijų, o jų kiekv […]
3) tiesioginiams akcininkams, netiesioginiams akcininkams, galutiniams naudos gavėjams ir (ar) tretiesiems asmenims yra perleistos kitų tiesioginių akcininkų, netiesiogin […]
4) konkurso dalyvis, jo tiesioginiai akcininkai ir (ar) jo netiesioginiai akcininkai yra bendrovės, kurių vertybiniais popieriais prekiaujama reguliuojamoje rinkoje, vert […]
14. Šio straipsnio 11 dalies 1, 8–16 punktuose numatytus reikalavimus privalo atitikti kiekvienas jungtinės veiklos sutarties pagrindu veikiančios asmenų grupės dalyvis.
15. Valstybinė energetikos reguliavimo taryba prieš vieną mėnesį iki didžiausios galimos sandorio kainos paskelbimo dienos parengia ir viešai skelbia informaciją, reikali […]
1) vidutinį metinį elektros energijos gamybos kiekį;
2) vidutines kintamąsias ir pastoviąsias veiklos sąnaudas;
3) vidutines santykines investicijas į elektrinių įrengimą ir jų prijungimą prie elektros tinklų, įskaitant transformatorių pastotės sausumos teritorijoje plėtros sąnauda […]
4) paramos taikymo laikotarpį;
5) diskonto normą;
6) elektrinės naudingo eksploatavimo laikotarpį.
15^1. Valstybinė energetikos reguliavimo taryba nuo konkurso laimėtojo patvirtinimo dienos iki kol konkurso laimėtojui bus išduotas leidimas gaminti elektros energiją, be […]
16. Elektros energijos gamyba skatinama 15 metų laikotarpiu elektros energija prekiaujant pagal atsinaujinančių išteklių elektros energijos pirkimo–pardavimo sutartis ir  […]
1) kai kitos paros prekybos elektros energijos biržoje Lietuvos zonoje valandinė kaina yra mažesnė už sandorio kainą, viešuosius interesus atitinkančių paslaugų lėšų admi […]
2) kai kitos paros prekybos elektros energijos biržoje Lietuvos zonoje valandinė kaina yra didesnė už sandorio kainą, gamintojas viešuosius interesus atitinkančių paslaug […]
3) šios dalies 1 ir 2 punktuose nurodytos lėšos už praėjusius kalendorinius metus mokamos iki einamųjų metų vasario 15 dienos už pagamintą ir į elektros tinklus patiektą  […]
17. Vyriausybės nustatyta tvarka gamintojui viešuosius interesus atitinkančių paslaugų lėšos nemokamos už laikotarpį, kurį kitos paros prekybos elektros energijos biržoje […]
17^1. Viešuosius interesus atitinkančių paslaugų administratorius, atsižvelgdamas į Valstybinės energetikos reguliavimo tarybos vadovaujantis šio straipsnio 15^1 dalimi p […]
17^2. Per 6 mėnesius nuo šio straipsnio 16 dalyje nurodyto skatinimo laikotarpio pabaigos Valstybinė energetikos reguliavimo taryba įvertina konkurso laimėtojui išmokėtą  […]
18. Konkurso dalyviai kartu su Konkursų organizavimo ir leidimų išdavimo tvarkos apraše nurodytais dokumentais privalo pateikti pasiūlymus dėl pageidaujamos sandorio kain […]
1) kai mažiausia pageidaujama metinė potencialaus skatinimo apimtis yra didesnė už nulį, potencialiu konkurso laimėtoju pripažįstamas konkurso dalyvis, pasiūlęs mažiausią […]
2) kai mažiausia pageidaujama metinė potencialaus skatinimo apimtis yra lygi nuliui, potencialiu konkurso laimėtoju pripažįstamas konkurso dalyvis, nurodęs didžiausią vys […]
19. Valstybinė energetikos reguliavimo taryba ne vėliau kaip per 5 darbo dienas nuo potencialaus konkurso laimėtojo nustatymo dienos inicijuoja jo patikrą dėl atitikties  […]
20. Konkurso laimėtojas įrengia, eksploatuoja, nuosavybės teise valdo infrastruktūrą, reikalingą atsinaujinančius išteklius naudojančioms elektrinėms prijungti prie elekt […]
21. Konkurso laimėtojas per 4 mėnesius nuo jo paskelbimo konkurso laimėtoju dienos privalo Valstybinei energetikos reguliavimo tarybai pateikti prašymą gauti leidimą plėt […]
22. Konkurso laimėtojo inžineriniams tinklams įrengti ir eksploatuoti reikalingais servitutais, suprojektuotais teritorijų planavimo dokumento (dokumentų), skirto (skirtų […]
23. Jeigu teritorijų planavimo dokumento (dokumentų), skirto (skirtų) atsinaujinančius energijos išteklius naudojančioms elektrinėms, planuojamoms plėtoti jūrinės teritor […]
24. Vyriausybės įgaliota institucija savo interneto svetainėje šio straipsnio 1 ir 3 dalyse numatytų veiksmų atlikimo išlaidas viešai paskelbia per 5 kalendorines dienas  […]
25. Atsiradus papildomų elektros energijos gamybos pajėgumų plėtros poreikiui, Vyriausybės įgaliota institucija įvertina jų įrengimo tikslingumą ir prireikus peržiūri ar  […]
26. Leidimai plėtrai ir eksploatacijai šio įstatymo nustatyta tvarka ir sąlygomis išduodami fiziniams asmenims arba Lietuvos Respublikoje įsteigtiems juridiniams asmenims […]
27. Konkurso laimėtojo laidavimas, pateiktas pagal šio straipsnio 26 dalį, galioja tol, kol galioja išduotas leidimas plėtrai ir eksploatacijai. Panaikinus leidimą plėtra […]
28. Konkurso laimėtojo atitikties šio straipsnio 26 dalyje nurodytiems reikalavimams įvertinimo tvarka ir įspėjimo apie leidimo plėtrai ir eksploatacijai galiojimo sustab […]
29. Asmuo, gavęs leidimą plėtrai ir eksploatacijai, neturi teisės įgalioti kitų asmenų verstis šiame leidime nurodyta veikla arba perduoti jiems šios teisės pagal sutartį […]
1) per 4 metus nuo leidimo plėtrai ir eksploatacijai gavimo dienos gauti statybą leidžiantį dokumentą, išskyrus atvejus, kai šį terminą įvykdyti vėluojama dėl valstybės,  […]
2) per 4 metus nuo leidimo plėtrai ir eksploatacijai gavimo dienos su perdavimo sistemos operatoriumi pasirašyti atsinaujinančius išteklius naudojančių elektrinių prijung […]
3) per 8 metus nuo leidimo plėtrai ir eksploatacijai gavimo dienos gauti leidimą gaminti elektros energiją ketinimų protokole nurodytai elektrinės leistinai generuoti gal […]
4) nedidinti leidime plėtrai ir eksploatacijai numatytos leistinos generuoti galios, nemažinti leidime plėtrai ir eksploatacijai numatytos įrengtosios galios ir neplėsti  […]
5) laiku ir tinkamai vykdyti pagal šio straipsnio 11 dalies 2 ir 17 punktus prisiimtus įsipareigojimus;
6) veiklai, vykdomai pagal leidimą plėtrai ir eksploatacijai, naudoti Lietuvos Respublikos uostus tais atvejais, kai tai yra ekonomiškai pagrįsta ir kai uosto valdytojas  […]
7) Vyriausybės nustatyta tvarka ir terminais subjektui, nurodytam Energetikos įstatymo 13^1 straipsnyje, teikti ataskaitas apie elektrinių plėtros jūrinėje teritorijoje p […]
30. Už leidimų plėtrai ir eksploatacijai reguliuojamos veiklos sąlygų pažeidimus Valstybinė energetikos reguliavimo taryba įspėja šio leidimo turėtoją apie galimą leidimo […]
31. Leidimo plėtrai ir eksploatacijai galiojimą Valstybinė energetikos reguliavimo taryba sustabdo, jeigu:
1) išdavus leidimą plėtrai ir eksploatacijai leidimo galiojimo laikotarpiu paaiškėja, kad konkursui pateiktuose dokumentuose pateikti netikslūs duomenys arba duomenys tur […]
2) leidimo plėtrai ir eksploatacijai turėtojas pažeidė šio straipsnio 29 dalies 3 ir 4 punktuose, kai konkursas organizuotas vadovaujantis šiuo straipsniu, ar šio įstatym […]
3) leidimo plėtrai ir eksploatacijai turėtojas ilgiau negu vienus metus nevykdo įsipareigojimų, susijusių su mokesčių, įskaitant socialinio draudimo įmokas, taip pat, kai […]
4) leidimo plėtrai ir eksploatacijai turėtojas leidimo galiojimo laikotarpiu neatitinka šio straipsnio 26 dalyje nurodyto reikalavimo dėl atitikties europinės ir transatl […]
32. Kai leidimo plėtrai ir eksploatacijai turėtojas per Valstybinės energetikos reguliavimo tarybos nustatytą laikotarpį pateikia dokumentus, įrodančius, kad šio straipsn […]
33. Leidimo plėtrai ir eksploatacijai galiojimą Valstybinė energetikos reguliavimo taryba panaikina, jeigu:
1) leidimo plėtrai ir eksploatacijai turėtojas, kurio leidimo galiojimas jau buvo sustabdytas, pakartotinai per 12 mėnesių nuo šio leidimo galiojimo sustabdymo dienos paž […]
2) leidimo plėtrai ir eksploatacijai turėtojas, kurio leidimo galiojimas sustabdytas šio straipsnio 31 dalies 1 punkte nurodytu pagrindu, per pažeidimams pašalinti nustat […]
3) leidimo plėtrai ir eksploatacijai turėtojas, kurio leidimo galiojimas sustabdytas šio straipsnio 31 dalies 2, 3 ar 4 punkte nurodytais pagrindais, per pažeidimams paša […]
4) leidimo plėtrai ir eksploatacijai turėtojas, kurio leidimo galiojimas sustabdytas, vykdo leidime nurodytą veiklą;
5) leidimą plėtrai ir eksploatacijai turintis juridinis asmuo pasibaigė jį likvidavus ar reorganizavus;
6) fizinis asmuo, turėjęs leidimą plėtrai ir eksploatacijai, miršta;
7) leidimo plėtrai ir eksploatacijai turėtojas Valstybinei energetikos reguliavimo tarybai pateikia prašymą panaikinti leidimo plėtrai ir eksploatacijai galiojimą.
34. Valstybinė energetikos reguliavimo taryba prižiūri, kaip laikomasi leidime plėtrai ir eksploatacijai nustatytų reguliuojamos veiklos sąlygų.
35. Šiame straipsnyje nurodyto konkurso dalyvis, pasiūlęs didesnį už nulį vystymo mokestį ir pagal šio straipsnio 19 dalį pripažintas konkurso laimėtoju, ne vėliau kaip p […]
>>> 36. Šio įstatymo [[22^1 straipsnyje]] nurodyto konkurso dalyvis, pagal šio straipsnio 19 dalį pripažintas konkurso laimėtoju, per 60 kalendorinių dienų nuo paskelbimo konkurso laimėtoju dienos Vyriausybės nustatyta tvarka sumoka vystymo mokestį į atskirą valstybės iždo sąskaitą.
37. Kai perdavimo sistemos operatorius Elektros energetikos įstatymo 21^1 straipsnyje nustatyta tvarka ir sąlygomis pasinaudoja konkurso dalyvio pateiktu prievolių įvykdy […]
38. Leidimo plėtrai ir eksploatacijai turėtojas Vyriausybės nustatyta tvarka į atskirą valstybės iždo sąskaitą lėšas perveda šiais atvejais:
1) kai nesilaiko pagal šio straipsnio 11 dalies 2 punktą prisiimtų veiklos sąlygų ir įsipareigojimų, išskyrus atvejus, kai prisiimtas veiklos sąlygas ir įsipareigojimus į […]
2) kai nesilaiko šio straipsnio 29 dalies 1 ir (ar) 2 punktuose, kai konkursas organizuotas vadovaujantis šiuo straipsniu, ar šio įstatymo 22^1 straipsnio 9 dalies 1 ir ( […]
3) kai nesilaiko šio straipsnio 29 dalies 7 punkte nustatytų veiklos sąlygų ir neteikia ataskaitų apie elektrinių plėtros jūrinėje teritorijoje projekto įgyvendinimo eigą […]
4) kai vykdant šio straipsnio 11 dalies 2 punkte nustatytus reikalavimus konkurso laimėtojas yra įpareigojamas pervesti lėšas į valstybės iždo sąskaitą.
39. Pagal šio straipsnio 35–38 dalis gautos lėšos yra kaupiamos atskiroje valstybės iždo sąskaitoje, kuri skelbiama Energetikos ministerijos interneto svetainėje, ir Vyri […]
40. Elektros energija, pagaminta iš atsinaujinančių išteklių, taip pat elektros energija, pagaminta elektrinėse jų technologinių bandymų metu, kai elektrinė yra prijungta […]
41. Teritorijų, reikalingų prijungti atsinaujinančius energijos išteklius naudojančias elektrines, planuojamas plėtoti jūrinės teritorijos dalyje (dalyse), prie elektros  […]

### b272354e0ec3
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 22 str. 11 d. 17 p. siunčia į 22^1 str., o 22^1 str. 3 d. 2 p. ( atsinaujinančių išteklių energetikos įstatymas) siunčia atgal į 22 str. 11 d.
Reference: „22^1 straipsniu“ at 22 str. 11 d. 17 p.
The other provision (22^1 str. 3 d. 2 p.): Šiuo etapu yra vertinama asmenų, užsiregistravusių dalyvauti konkurse, atitiktis šio įstatymo 22 straipsnio 11 dalyje nustatytoms sąlygoms.
Adopted / register number of the citing law: Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymas

### 1d2fc01724f0
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 22 str. 36 d. siunčia į 22^1 str., o 22^1 str. 3 d. 3 p. ( atsinaujinančių išteklių energetikos įstatymas) siunčia atgal į 22 str. 36 d.
Reference: „22^1 straipsnyje“ at 22 str. 36 d.
The other provision (22^1 str. 3 d. 3 p.): 3) pasiūlymų dėl vystymo mokesčio, kurį konkurso laimėtojas įsipareigoja sumokėti į valstybės iždo sąskaitą per šio įstatymo 22 straipsnio 36 dalyje nustatytą terminą, teikimo etapas (toliau – pasiūlymų teikimo etapas), kuris trunka ne ilgiau kaip 7 kalendorines dienas nuo kvalifikacijos tikrinimo etapo pabaigos.
Adopted / register number of the citing law: Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymas

---

## Lietuvos Respublikos politinių organizacijų įstatymas
Citing article, long: the part in question whole, the rest shortened:
38 straipsnis. Įstatymo įsigaliojimas ir taikymas
1. 2026 m. balandžio 1 d. netenka galios šio įstatymo 8 straipsnio 9 dalis.
2. 2026 m. balandžio 1 d. netenka galios šio įstatymo 8 straipsnio 10 dalis.
3. 2026 m. balandžio 1 d. šis įstatymas papildomas 8^1 straipsniu:
„8^1 straipsnis. Politinių organizacijų narių registras
1. Politinių organizacijų narių registras – tai Politinių organizacijų narių registro informacinėje sistemoje tvarkomas duomenų apie politinių organizacijų narius rinkiny […]
2. Politinių organizacijų narių registro informacinės sistemos objektas – politinių organizacijų nariai. Šioje informacinėje sistemoje tvarkomi šie politinės organizacijo […]
3. Politinių organizacijų narių registro informacinės sistemos paskirtis – registruoti šio straipsnio 2 dalyje nurodytus objektus, rinkti, kaupti, apdoroti, sisteminti, s […]
4. Politinių organizacijų narių registro informacinės sistemos, jos duomenų ir šioje informacinėje sistemoje tvarkomų asmens duomenų valdytoja yra Teisingumo ministerija.
5. Politinių organizacijų narių registro informacinės sistemos tvarkytojas ir registro duomenų tvarkytojas paskiriami teisingumo ministro įsakymu, kuriuo tvirtinami Polit […]
6. Politinių organizacijų narių įregistravimo Politinių organizacijų narių registro informacinėje sistemoje ir išregistravimo iš jos tvarka nustatoma šios informacinės si […]
7. Asmuo tampa politinės organizacijos nariu nuo jo duomenų įregistravimo Politinių organizacijų narių registro informacinėje sistemoje dienos. Asmens narystė politinėje  […]
8. Politinei organizacijai įstatuose nustatyta tvarka priėmus sprendimą priimti asmenį į politinę organizaciją arba gavus politinės organizacijos nario prašymą nutraukti  […]
9. Politinės organizacijos narys narystę politinėje organizacijoje gali nutraukti politinės organizacijos įstatuose nustatyta tvarka arba pateikdamas prašymą Politinių or […]
10. Politinių organizacijų narių registro duomenų tvarkytojas gali atsisakyti įregistruoti Politinių organizacijų narių registro informacinės sistemos objektą tik šiais a […]
1) politinės organizacijos vadovas arba jo įgaliotas asmuo pateikė prašymą įregistruoti šios informacinės sistemos objektą arba pakeisti šio objekto duomenis neturėdamas  […]
2) pateiktas netinkamos formos prašymas;
3) pateiktame prašyme nurodyti ne visi šio straipsnio 2 dalyje nurodyti duomenys arba jie yra netikslūs ar klaidingi;
4) pateikti asmens duomenys įtraukti į kitos politinės organizacijos narių sąrašą;
5) asmuo neatitinka šio įstatymo 5 straipsnyje nustatytų reikalavimų;
6) asmuo pripažintas neveiksniu politinės veiklos srityje arba apribotas jo veiksnumas dalyvauti politinėje veikloje;
7) inicijuojamas politinės organizacijos likvidavimas arba politinė organizacija turi reorganizuojamos ar likviduojamos organizacijos teisinį statusą.
11. Atsisakymas įregistruoti Politinių organizacijų narių registro informacinės sistemos objektą, keisti jo duomenis ar išregistruoti šį objektą gali būti skundžiamas tei […]
12. Politinių organizacijų narių registro informacinėje sistemoje tvarkomi duomenys turi prima facie galią ir tvarkomi bei saugomi vadovaujantis šiuo įstatymu, Politinių  […]
13. Politinių organizacijų narių registro informacinės sistemos objektai įregistruojami Politinių organizacijų narių registro informacinėje sistemoje ir išregistruojami i […]
14. Politinių organizacijų narių registro informacinėje sistemoje tvarkomi duomenys, informacija, šiai informacinei sistemai pateikti dokumentai ir (ar) jų kopijos teikia […]
>>> 15. Žurnalistai Lietuvos Respublikos visuomenės informavimo įstatymo nustatytomis sąlygomis iš Politinių organizacijų narių registro informacinės sistemos turi teisę gauti esamus ir buvusius politinių organizacijų narių duomenis, išskyrus fizinio asmens asmens kodą, deklaruotos gyvenamosios vietos adresą ir duomenis apie fizinio asmens neveiksnumą politinės veiklos srityje arba civilinio veiksnumo apribojimą politinės veiklos srityje.“
4. 2026 m. balandžio 1 d. įsigalioja tokia šio įstatymo 9 straipsnio 5 dalies redakcija:
„5. Jeigu politinėje organizacijoje ilgiau kaip 6 mėnesius yra mažiau narių, negu jai įsteigti būtinas steigėjų skaičius, ir šios politinės organizacijos suvažiavimas (su […]
5. Šio įstatymo 21 straipsnio 1 dalyje nustatytus kriterijus atitinkanti politinė partija, kuri iki šio įstatymo įsigaliojimo dienos, vadovaujantis Lietuvos Respublikos p […]
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
Respublikos Prezidentas Gitanas Nausėda
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos politinių organizacijų įstatymo Nr. XIV-1415 38 straipsnio pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos politinių organizacijų įstatymo Nr. XIV-1415 2, 4, 5, 6, 7, 8, 9, 10, 21, 23, 24, 26, 33, 35 ir 38 straipsnių pakeitimo įstatymas

### 26b366377a4a
Tool says: the same word twice.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos politinių organizacijų įstatymas

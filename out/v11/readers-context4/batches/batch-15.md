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

## LIETUVOS RESPUBLIKOS ELEKTROS ENERGETIKOS ĮSTATYMO NR. VIII-1881 43 IR 69 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, whole:
1 straipsnis. 43 straipsnio pakeitimas
1. Pakeisti 43 straipsnio 1 dalies 2 punktą ir jį išdėstyti taip:
>>> „2) 2022 m. liepos 1 d. – visiems buitiniams vartotojams, kurių faktinis elektros energijos suvartojimas objekte laikotarpiu nuo 2020 m. birželio 1 d. iki 2021 m. gegužės 31 d. yra ne mažesnis kaip 1 000 kWh, išskyrus vartotojus, nurodytus šio įstatymo 69 straipsnio 14 ir 15 dalyse, ir pažeidžiamus vartotojus, kurie laikotarpiu nuo 2020 m. birželio 1 d. iki 2022 m. birželio 30 d. bent kartą buvo įgiję pažeidžiamo vartotojo statusą;“.
2. Pakeisti 43 straipsnio 2 dalies 1 punktą ir jį išdėstyti taip:
„1) ne vėliau kaip iki 2021 m. rugpjūčio 1 d. raštu ir (ar) elektroninių ryšių priemonėmis informuoja šio straipsnio 1 dalies 2 ir 3 punktuose nurodytus vartotojus apie sutarties su visuomeniniu tiekėju nutraukimą, jų pareigą pasirinkti nepriklausomą tiekėją iki šio straipsnio 1 dalies 2 ar 3 punkte nurodytos datos, numatomą elektros energijos tiekimo visuomenine elektros energijos kaina nutraukimą vartotojams per nustatytą terminą nepasirinkus nepriklausomo tiekėjo, įskaitant informaciją apie garantinį elektros energijos tiekėją, garantinio tiekimo pradžią ir garantinio tiekimo sąlygas, numatytas šio straipsnio 12 dalyje ir šio įstatymo 44 straipsnyje, naujų sutarčių sudarymą ir ankstesnių sutarčių pasibaigimą, taip pat apie tai, kad skirstomųjų tinklų operatorius perduos jų asmens duomenis nepriklausomiems tiekėjams pasiūlymo dėl elektros energijos pirkimo–pardavimo ir persiuntimo paslaugos teikimo sutarties su vartotoju sudarymo pateikimo tikslu, nurodant, kokiais terminais ir kokie asmens duomenys bus perduoti to pageidaujantiems nepriklausomiems tiekėjams, ir apie tai, kad šie vartotojai turi teisę pranešti skirstomųjų tinklų operatoriui apie savo nesutikimą dėl jų asmens duomenų perdavimo nepriklausomiems tiekėjams;“.

### x2ec7869a369
Tool says: a time limit has passed.
Details: terminas 2021-05-31 ankstesnis už priėmimo datą 2021-11-04 | limit: 2021-05-31, adopted: 2021-11-04
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ELEKTROS ENERGETIKOS ĮSTATYMO NR. VIII-1881 43 IR 69 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos sveikatos draudimo įstatymas
Citing article, whole:
27 straipsnis. Atsiskaitymo su asmens sveikatos priežiūros įstaigomis, vaistinėmis ir šio Įstatymo 26^1 ir 26^2 straipsniuose nurodytais ūkio subjektais tvarka ir terminai
1. Valstybinė ligonių kasa sutartyse numatytomis sąlygomis, neviršydama skirtų Privalomojo sveikatos draudimo fondo biudžeto asignavimų, privalo apmokėti asmens sveikatos priežiūros įstaigų ir vaistinių, su kuriomis yra sudariusi sutartis, pateiktas sąskaitas.
2. Sąskaitas už suteiktas asmens sveikatos priežiūros paslaugas ir išduotus kompensuojamuosius vaistus bei medicinos pagalbos priemones kartą per mėnesį asmens sveikatos priežiūros įstaigos ir vaistinės pateikia Valstybinei ligonių kasai. Valstybinė ligonių kasa ne vėliau kaip per 30 dienų nuo sąskaitos gavimo dienos perveda pinigus sudariusioms su ja sutartis asmens sveikatos priežiūros įstaigoms ir vaistinėms, atsiskaitydama pagal pateiktas sąskaitas. Jeigu Valstybinė ligonių kasa laiku neatsiskaito, mokami sutartyse su asmens sveikatos priežiūros įstaigomis, vaistinėmis ir šio Įstatymo 26^1 ir 26^2 straipsniuose nurodytais ūkio subjektais nustatyto dydžio delspinigiai.
>>> 3. Jeigu faktinės Privalomojo sveikatos draudimo fondo biudžeto išlaidos yra didesnės, negu yra patvirtintos Privalomojo sveikatos draudimo fondo biudžeto išlaidų plane, sveikatos apsaugos ministras, įvertinęs Valstybinės ligonių kasos ir Privalomojo sveikatos draudimo tarybos nuomones, šio Įstatymo ir kitų teisės aktų nustatyta tvarka priima sprendimus nustatyti tokį išmokų ir kompensacijų dydį, kuris atitinka patvirtintą išlaidų planą.
>>> 4. Jeigu faktinės Privalomojo sveikatos draudimo fondo biudžeto pajamos yra mažesnės negu patvirtintame Privalomojo sveikatos draudimo fondo biudžete, Sveikatos apsaugos ministerija, įvertinusi Valstybinės ligonių kasos ir Privalomojo sveikatos draudimo tarybos nuomones, teikia siūlymus Vyriausybei patikslinti Privalomojo sveikatos draudimo fondo biudžetą. Tikslinant Privalomojo sveikatos draudimo fondo biudžetą, numatomos reikalingos lėšos susidariusiems delspinigiams padengti teisės aktų nustatyta tvarka.
5. Šio straipsnio nuostatos mutatis mutandis taikomos Valstybinei ligonių kasai atsiskaitant su šio Įstatymo 26^1 ir 26^2 straipsniuose nurodytais ūkio subjektais už medicinos priemonių, būtinų apdraustųjų sveikatos priežiūrai namuose užtikrinti, nuomą ir už I klasės medicinos priemones bei in vitro diagnostikos priemones, skirtas savikontrolei.
IV SKYRIUS
INSTITUCIJOS, VYKDANČIOS PRIVALOMĄJĮ SVEIKATOS DRAUDIMĄ

### cad0565eaee0
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Privalomojo sveikatos draudimo taryba“, kuri paskutinį teisės aktą registre priėmė 2002-04-23
Register: „Privalomojo sveikatos draudimo taryba“ adopted 36 acts, the first 1999-02-11, the last 2002-04-23.
Adopted / register number of the citing law: Lietuvos Respublikos sveikatos draudimo įstatymas

### a9f63d9a7eed
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Privalomojo sveikatos draudimo taryba“, kuri paskutinį teisės aktą registre priėmė 2002-04-23
Register: „Privalomojo sveikatos draudimo taryba“ adopted 36 acts, the first 1999-02-11, the last 2002-04-23.
Adopted / register number of the citing law: Lietuvos Respublikos sveikatos draudimo įstatymas

---

## Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas
Citing article, whole:
64 straipsnis. Apeliacinė komisija
>>> 1. Šio įstatymo 6^1 straipsnio 27 dalyje, 9 straipsnio 14 dalyje ir 51 straipsnio 3 dalyje nurodytos Apeliacinės komisijos personalinę sudėtį tvirtina ir asmenų skundų nagrinėjimo tvarką nustato Lietuvos Respublikos Vyriausybės įgaliota institucija.
2. Apeliacinė komisija sudaroma iš profesinių kvalifikacijų pripažinimo koordinatoriaus, Lietuvos Respublikos kompetentingų institucijų ir Studijų kokybės vertinimo centro atstovų – iš viso ne mažiau kaip iš 11 narių.
>>> 3. Apeliacinė komisija atlieka šias funkcijas:
1) nagrinėja asmenų skundus dėl Lietuvos Respublikos kompetentingų institucijų priimtų sprendimų, susijusių su kitoje valstybėje narėje ar trečiojoje valstybėje įgytos profesinės kvalifikacijos pripažinimu, ir dėl šio įstatymo 9 straipsnio 9 dalies 2 punkte nurodytų sprendimų;
2) pagal kompetenciją teikia informaciją apie savo priimtus sprendimus.
>>> 4. Lietuvos Respublikos kompetentingos institucijos sprendimą dėl asmens profesinės kvalifikacijos pripažinimo, priimtą išnagrinėjus asmens prašymą pripažinti jo kitoje valstybėje narėje ar trečiojoje valstybėje įgytą profesinę kvalifikaciją, Apeliacinei komisijai gali skųsti asmuo, nesutinkantis su Lietuvos Respublikos kompetentingos institucijos sprendimu nepripažinti jo kitoje valstybėje narėje ar trečiojoje valstybėje įgytos profesinės kvalifikacijos. Tais atvejais, kai Lietuvos Respublikos kompetentinga institucija nustatytu laiku sprendimo dėl asmens prašymo pripažinti jo kitoje valstybėje narėje ar trečiojoje valstybėje įgytą profesinę kvalifikaciją nepriima, asmuo dėl pažeistos teisės gali pateikti skundą Apeliacinei komisijai.
>>> 5. Asmuo, nesutinkantis su šio įstatymo 9 straipsnio 9 dalies 2 punkte nurodytu Lietuvos Respublikos kompetentingos institucijos sprendimu, priimtu išnagrinėjus deklaraciją dėl leidimo laikinai ir kartais teikti paslaugas Lietuvos Respublikoje, gali jį skųsti Apeliacinei komisijai.
6. Šio straipsnio 4 ir 5 dalyse nurodyti skundai paduodami per 14 darbo dienų nuo skundžiamo sprendimo priėmimo arba termino išnagrinėti asmens prašymą pripažinti jo kitoje valstybėje narėje ar trečiojoje valstybėje įgytą profesinę kvalifikaciją pabaigos dienos.
>>> 7. Apeliacinei komisijai pateiktas skundas turi būti išnagrinėtas ir sprendimas dėl jo priimtas per vieną mėnesį nuo skundo gavimo dienos.
>>> 8. Apeliacinė komisija motyvuotu sprendimu atsisako nagrinėti asmens skundą, jeigu:
1) praleistas skundo padavimo terminas ir asmuo neprašo jo atnaujinti;
2) jau buvo priimtas vienas iš šio straipsnio 9 dalyje nurodytų sprendimų dėl to paties asmens, dėl to paties dalyko ir tuo pačiu pagrindu.
>>> 9. Apeliacinė komisija, išnagrinėjusi skundą, priima vieną iš šių motyvuotų sprendimų:
1) palikti galioti Lietuvos Respublikos kompetentingos institucijos priimtą sprendimą dėl profesinės kvalifikacijos pripažinimo, kai kitoje valstybėje narėje ar trečiojoje valstybėje įgyta profesinė kvalifikacija, ar šio įstatymo 9 straipsnio 9 dalies 2 punkte nurodytą sprendimą ir asmens skundą atmesti;
2) įpareigoti Lietuvos Respublikos kompetentingą instituciją atlikti pakartotinį kitoje valstybėje narėje ar trečiojoje valstybėje įgytos profesinės kvalifikacijos vertinimą;
3) įpareigoti Lietuvos Respublikos kompetentingą instituciją atlikti pakartotinį profesinės kvalifikacijos vertinimą, kai paslaugos teikiamos laikinai ir kartais.
>>> 10. Asmuo, nesutinkantis su Apeliacinės komisijos sprendimu, gali jį skųsti administraciniam teismui Administracinių bylų teisenos įstatymo nustatyta tvarka.

### 12be7f18b9a4
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Apeliacinė komisija“, kuri paskutinį teisės aktą registre priėmė 2009-08-04
Register: „Apeliacinė komisija“ adopted 18 acts, the first 2005-08-30, the last 2009-08-04.
Adopted / register number of the citing law: Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas

### b437e59a6178
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Apeliacinė komisija“, kuri paskutinį teisės aktą registre priėmė 2009-08-04
Register: „Apeliacinė komisija“ adopted 18 acts, the first 2005-08-30, the last 2009-08-04.
Adopted / register number of the citing law: Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas

### 0e3f753fb6ab
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Apeliacinė komisija“, kuri paskutinį teisės aktą registre priėmė 2009-08-04
Register: „Apeliacinė komisija“ adopted 18 acts, the first 2005-08-30, the last 2009-08-04.
Adopted / register number of the citing law: Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas

### e7a0751c8452
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Apeliacinė komisija“, kuri paskutinį teisės aktą registre priėmė 2009-08-04
Register: „Apeliacinė komisija“ adopted 18 acts, the first 2005-08-30, the last 2009-08-04.
Adopted / register number of the citing law: Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas

### 6d9cfa8b8833
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Apeliacinė komisija“, kuri paskutinį teisės aktą registre priėmė 2009-08-04
Register: „Apeliacinė komisija“ adopted 18 acts, the first 2005-08-30, the last 2009-08-04.
Adopted / register number of the citing law: Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas

### 522cd0b1453a
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Apeliacinė komisija“, kuri paskutinį teisės aktą registre priėmė 2009-08-04
Register: „Apeliacinė komisija“ adopted 18 acts, the first 2005-08-30, the last 2009-08-04.
Adopted / register number of the citing law: Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas

### 5a50dbf6db8e
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Apeliacinė komisija“, kuri paskutinį teisės aktą registre priėmė 2009-08-04
Register: „Apeliacinė komisija“ adopted 18 acts, the first 2005-08-30, the last 2009-08-04.
Adopted / register number of the citing law: Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas

### 07d04f393ca8
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Apeliacinė komisija“, kuri paskutinį teisės aktą registre priėmė 2009-08-04
Register: „Apeliacinė komisija“ adopted 18 acts, the first 2005-08-30, the last 2009-08-04.
Adopted / register number of the citing law: Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas

---

## LIETUVOS RESPUBLIKOS SVEIKATOS DRAUDIMO ĮSTATYMO NR. I-1343 4, 6, 7, 8, 9, 9^1, 9^2, 11, 12^1, 14, 16, 18, 20, 23, 26, 26^1, 26^2, 27, 28, 30, 31 STRAIPSNIŲ, V 
Citing article, whole:
2 straipsnis. 6 straipsnio pakeitimas
1. Pakeisti 6 straipsnio 4 dalies 9 punktą ir jį išdėstyti taip:
>>> „9) vienas iš tėvų (įtėvių), globėjas ar rūpintojas, slaugantys ar nuolat prižiūrintys namuose vaiką, kuriam nustatytas neįgalumo lygis, arba vienas iš tėvų (įtėvių), globėjas ar rūpintojas, aprūpintojas, slaugantys ar nuolat prižiūrintys namuose (teikiantys pagalbą namuose) asmenį su negalia, kuriam nustatytas individualios pagalbos teikimo išlaidų kompensacijos poreikis (iki 2023 m. gruodžio 31 d. specialusis nuolatinės slaugos poreikis ar specialusis nuolatinės priežiūros (pagalbos) poreikis). Ši nuostata taip pat taikoma vienam iš tėvų (įtėvių), globėjui ar rūpintojui, slaugantiems namuose asmenį, kuriam iki 2005 m. birželio 30 d. nustatyta visiška negalia;“.
2. Pakeisti 6 straipsnio 4 dalies 10 punktą ir jį išdėstyti taip:
„10) asmenys su negalia;“.

### xfc01ba5caab
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-06-25 | limit: 2023-12-31, adopted: 2024-06-25
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SVEIKATOS DRAUDIMO ĮSTATYMO NR. I-1343 4, 6, 7, 8, 9, 9^1, 9^2, 11, 12^1, 14, 16, 18, 20, 23, 26, 26^1, 26^2, 27, 28, 30, 31 STRAIPSNIŲ, V IR VI SKYRIŲ PAKEITIMO, ĮSTATYMO PAPILDY

### xa92dbf6c45c
Tool says: a time limit has passed.
Details: terminas 2005-06-30 ankstesnis už priėmimo datą 2024-06-25 | limit: 2005-06-30, adopted: 2024-06-25
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SVEIKATOS DRAUDIMO ĮSTATYMO NR. I-1343 4, 6, 7, 8, 9, 9^1, 9^2, 11, 12^1, 14, 16, 18, 20, 23, 26, 26^1, 26^2, 27, 28, 30, 31 STRAIPSNIŲ, V IR VI SKYRIŲ PAKEITIMO, ĮSTATYMO PAPILDY

---

## LIETUVOS RESPUBLIKOS KONTROLIUOJANČIŲJŲ INVESTICINIŲ BENDROVIŲ ĮSTATYMO NR. IX-1710 19 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Citing article, whole:
1 straipsnis. 19 straipsnio pakeitimas
Pakeisti 19 straipsnį ir jį išdėstyti taip:
„19 straipsnis. Baigiamosios nuostatos
1. Investicinės akcinės bendrovės, įsteigtos valstybinio turto privatizavimo laikotarpiu įgyvendinant Valstybinio turto pirminio privatizavimo įstatymą, nepakeitusios savo įstatų ir nepersiregistravusios į investicines bendroves, turi būti likviduotos. Teismas Lietuvos banko siūlymu investicinės akcinės bendrovės likvidatoriumi paskiria centralizuotai valdomo valstybės turto valdytoją ir nustato likvidatoriaus atlyginimą. Asmenims, kurie buvo investicinės akcinės bendrovės likvidatoriai 2003 m. liepos 25 d., draudžiama atlikti sandorius dėl bendrovės turto tol, kol jos turtą perims centralizuotai valdomo valstybės turto valdytojas. Likvidavimas vyksta Vyriausybės nustatyta tvarka.
>>> 2. Jei iki 2004 m. gegužės 1 d. kontroliuojančiosios investicinės bendrovės likvidavimas nėra pradėtas arba jos veiklos leidimas nėra panaikintas šio Įstatymo 6 straipsnyje nustatyta tvarka, teismas Lietuvos banko siūlymu priima sprendimą šią investicinę bendrovę likviduoti, o likvidatoriumi paskiria centralizuotai valdomo valstybės turto valdytoją ir nustato likvidatoriaus atlyginimą.
>>> 3. Jei per dvejus metus nuo visuotinio akcininkų susirinkimo sprendimo likviduoti kontroliuojančiąją investicinę bendrovę priėmimo dienos jos likvidavimas nėra baigtas (ji neišregistruota iš Juridinių asmenų registro), teismas Lietuvos banko siūlymu pakeičia likvidatorių – juo paskiria centralizuotai valdomo valstybės turto valdytoją ir nustato likvidatoriaus atlyginimą. Toms kontroliuojančiosioms investicinėms bendrovėms, kuriose sprendimai dėl likvidavimo buvo priimti iki 2003 m. liepos 25 d., ši dalis taikoma nuo 2012 m. sausio 1 d.
4. Investicinėms akcinėms bendrovėms iki jų išregistravimo iš Juridinių asmenų registro galioja investicinių akcinių bendrovių įstatų nuostatos, jeigu jos neprieštarauja šiam Įstatymui ir Akcinių bendrovių įstatymui.“

### xd1121ba2d6d
Tool says: a time limit has passed.
Details: terminas 2004-05-01 ankstesnis už priėmimo datą 2014-03-20 | limit: 2004-05-01, adopted: 2014-03-20
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS KONTROLIUOJANČIŲJŲ INVESTICINIŲ BENDROVIŲ ĮSTATYMO NR. IX-1710 19 STRAIPSNIO PAKEITIMO ĮSTATYMAS

### x64ae8706422
Tool says: a time limit has passed.
Details: terminas 2003-07-25 ankstesnis už priėmimo datą 2014-03-20 | limit: 2003-07-25, adopted: 2014-03-20
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS KONTROLIUOJANČIŲJŲ INVESTICINIŲ BENDROVIŲ ĮSTATYMO NR. IX-1710 19 STRAIPSNIO PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos 2014 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo ĮSTATYMAS
Citing article, long: the part in question whole, the rest shortened:
13 straipsnis. Vyriausybės ir kitų institucijų teisės vykdant biudžetą
1. Vyriausybei arba jos įgaliotai institucijai suteikiama teisė:
1) paskirstyti tradicinių Lietuvos bažnyčių ir religinių organizacijų vadovybėms lėšas, numatytas Finansų ministerijos asignavimuose tradicinių Lietuvos religinių bendruo […]
2) paskirstyti pagal asignavimų valdytojus ir investicijų projektus (investicijų projektų įgyvendinimo programas) Valstybės investicijų 2014–2016 metų programoje numatyta […]
3) paskirstyti Privatizavimo fondo lėšų dalį, Lietuvos Respublikos Seimo (toliau – Seimas) patvirtintą Vyriausybės patvirtintoms programoms įgyvendinti, Privatizavimo kom […]
4) paskirstyti asignavimų valdytojams Finansų ministerijos asignavimuose numatytas lėšas atkuriamai už laikotarpį nuo 2013 m. spalio 1 d. iki 2013 m. gruodžio 31 d. valst […]
5) paskirstyti asignavimų valdytojams Finansų ministerijos asignavimuose numatytas lėšas priemonėms, susijusioms su euro įvedimu;
6) paskirstyti savivaldybėms Finansų ministerijos asignavimuose numatytas lėšas 2013 metais savivaldybių negautoms pajamoms padengti;
7) paskirstyti Europos Sąjungos ir kitos tarptautinės finansinės paramos programų ir projektų įgyvendinimo užtikrinimo programai skirtus asignavimus pagal valstybės biudž […]
8) paskirstyti Lietuvos Respublikos kultūros ministerijos (toliau – Kultūros ministerija) asignavimuose numatytas lėšas kultūros ir meno darbuotojų darbo užmokesčiui padi […]
9) perskirstyti Europos Sąjungos ir kitos tarptautinės finansinės paramos programoms (priemonėms), projektams ir subsidijų schemoms valstybės biudžete numatytus Europos S […]
10) perskirstyti Europos Sąjungos struktūrinės paramos lėšomis finansuotų finansų inžinerijos priemonių arba finansinių instrumentų grįžusias lėšas, grąžintas asignavimų  […]
11) Teisėjų tarybos teikimu ne dažniau kaip kartą per ketvirtį perskirstyti valstybės biudžeto asignavimus, numatytus šio įstatymo 3 priedėlyje, tarp teismų, atsižvelgian […]
2. Valstybės institucijoms ir įstaigoms, nurodytoms šio įstatymo 4 priedėlyje, pavedama paskirstyti per 3 darbo dienas nuo šio įstatymo įsigaliojimo dienos specialias tik […]
3. Valstybės institucijoms ir įstaigoms, nurodytoms šio įstatymo 4 priedėlyje, suteikiama teisė:
1) perskirstyti specialias tikslines dotacijas tarp savivaldybių ir tarp specialių tikslinių dotacijų, o specialias tikslines dotacijas Valstybės investicijų 2014–2016 me […]
2) padidinti savivaldybėms skiriamų specialių tikslinių dotacijų sumas, jeigu biudžetiniais metais priimami sprendimai dėl papildomų lėšų skyrimo savivaldybėms tikslams,  […]
4. Finansų ministerijai suteikiama teisė:
1) skolintis valstybės vardu esant poreikiui ir laikantis Vyriausybės grynojo skolinių įsipareigojimų pokyčio limito su valstybės skola susijusioms išlaidoms apmokėti, va […]
2) leisti įmokėtų biudžetinių įstaigų pajamų, valstybės biudžeto pajamų iš mokesčių dalies ir kitų lėšų, įstatymais ir kitais teisės aktais skiriamų programoms finansuoti […]
3) panaudoti laikinai laisvas valstybės biudžeto ir skolintas lėšas nenumatytoms įmokoms į Europos Sąjungos biudžetą;
4) paskirstyti savivaldybėms, valstybės institucijoms ir įstaigoms Finansų ministerijos asignavimuose numatytas lėšas piliečių nuosavybės teisėms į išlikusius gyvenamuosi […]
5) kompensuoti nustatyta tvarka Lietuvos Respublikos atstovų kelionių į Europos Sąjungos Tarybos darbo organų susitikimus išlaidas iš šiam tikslui Finansų ministerijos as […]
6) kompensuoti nustatyta tvarka 2009–2014 metų Europos ekonominės erdvės ir Norvegijos finansinių mechanizmų programų operatorių ir kitų susijusių institucijų atstovų kom […]
>>> 5. Švietimo ir mokslo ministerijai suteikiama teisė:
>>> 1) paskirstyti pagal aukštąsias mokyklas Švietimo ir mokslo ministerijos asignavimuose numatytas lėšas, skirtas studentų, 2014 metais priimamų studijuoti pagal pirmosios pakopos, vientisųjų, antrosios pakopos ir laipsnio nesuteikiančių studijų programas, ir tiksliniu būdu valstybės finansuojamų studijų programų studentų studijų ir kitoms išlaidoms;
>>> 2) Vyriausybės patvirtintoje metodikoje nustatyta tvarka perskirstyti specialią tikslinę dotaciją mokinio krepšeliui finansuoti tarp savivaldybių, taip pat tarp savivaldybių ir Švietimo ir mokslo ministerijos ir atvirkščiai;
>>> 3) Švietimo ir mokslo ministerijos nustatyta tvarka paskirstyti pagal valstybines mokslo ir studijų institucijas Švietimo ir mokslo ministerijos asignavimuose numatytas administravimo ir ūkio lėšas, skirtas sudėtingos infrastruktūros objektams finansuoti.
6. Asignavimų valdytojams suteikiama teisė, suderinus su Finansų ministerija, Europos Sąjungos ir kitos tarptautinės finansinės paramos lėšų viršplanines įmokas į biudžet […]
7. Lietuvos Respublikos krašto apsaugos ministerijai suteikiama teisė:
1) naudoti, suderinus su Finansų ministerija, paliekamus 3 mėnesių išlaidų dydžio pereinamuosius 2013 metų lėšų likučius, esančius tarptautinių operacijų karinio vieneto, […]
2) naudoti, suderinus su Finansų ministerija, 2013 metais planuotas, bet nepanaudotas valstybės biudžeto asignavimų sumas pagal su užsienio tiekėjais sudarytas sutartis d […]
8. Lietuvos Respublikos aplinkos ministerijai (toliau – Aplinkos ministerija) suteikiama teisė įgalioti Lietuvos Respublikos aplinkos ministerijos Aplinkos projektų valdy […]
9. Lietuvos Respublikos susisiekimo ministerijai (toliau – Susisiekimo ministerija) suteikiama teisė:
1) įgalioti Transporto investicijų direkciją vykdyti lėšų susigrąžinimą pagal įgyvendintas asignavimų valdytojo programas, kuriose buvo numatytos lėšos 2000–2006 metų San […]
2) įgalioti Informacinės visuomenės plėtros komitetą prie Susisiekimo ministerijos priimti sprendimus dėl projektų finansavimo, vykdyti lėšų mokėjimą ir susigrąžinimą įgy […]
>>> 10. Kultūros ministerijai, Švietimo ir mokslo ministerijai ir Lietuvos Respublikos užsienio reikalų ministerijai (toliau – Užsienio reikalų ministerija) suteikiama teisė teikti dotacijas užsienio subjektams užsienio lietuvių, jų bendruomenių, organizacijų ir įstaigų kultūros, švietimo veiklai finansuoti, tautiniam tapatumui išsaugoti, lietuvių kultūrai puoselėti ir pristatyti pasauliui, bendruomeniškumui stiprinti, prisidėti užtikrinant lietuvių kultūrai reikšmingo paveldo užsienyje priežiūrą, įsitraukimo į Lietuvos politinį, visuomeninį, ekonominį, kultūrinį gyvenimą ir kitai veiklai finansuoti iš Kultūros ministerijos, Švietimo ir mokslo ministerijos ir Užsienio reikalų ministerijos asignavimuose numatytų lėšų.
>>> 11. Lietuvos Respublikos ūkio ministerijai (toliau – Ūkio ministerija) suteikiama teisė skirti lėšas investuotojams, vykdant įsipareigojimus, nustatytus investicijų sutartyse, sudarytose vadovaujantis Lietuvos Respublikos investicijų įstatymo 13 straipsnio 1 dalies 6 punktu, iš Ūkio ministerijos asignavimuose tam tikslui numatytų lėšų.

### 2b03c9ae006c
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2014 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo ĮSTATYMAS

### d94b9807f4d9
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos ūkio ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-31
Register: „Lietuvos Respublikos ūkio ministerija“ adopted 4849 acts, the first 1997-01-21, the last 2018-12-31.
Adopted / register number of the citing law: Lietuvos Respublikos 2014 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo ĮSTATYMAS

### 390306ea9831
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2014 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo ĮSTATYMAS

### 7c4681eb2887
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2014 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo ĮSTATYMAS

### ceedea37a269
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2014 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo ĮSTATYMAS

### ac48eaca5b13
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2014 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo ĮSTATYMAS

---

## Lietuvos Respublikos priešgaisrinės saugos įstatymas
Citing article, whole:
20 straipsnis. Švietimas priešgaisrinės saugos srityje
>>> 1. Pirminės priešgaisrinės saugos žinios turi būti suteikiamos vykdant ir organizuojant ugdymo procesą pagal bendrąsias ugdymo programas. Pirminių priešgaisrinės saugos žinių mastą ugdymo programose nustato Švietimo ir mokslo ministerija kartu su Vidaus reikalų ministerija.
2. Gyventojų švietimas gaisrų prevencijos klausimais turi būti vykdomas per spaudą, radiją, televiziją ir kitas visuomenės informavimo priemones.
VII SKYRIUS
BAIGIAMOSIOS NUOSTATOS

### c740cf729202
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos priešgaisrinės saugos įstatymas

---

## Lietuvos Respublikos vidaus reikalų, Specialiųjų tyrimų tarnybos, valstybės saugumo, krašto apsaugos, prokuratūros, Kalėjimų departamento, jam pavaldžių įstaigų
Citing article, whole:
4 straipsnis. Neišmokėtosios pensijos dalies apskaičiavimas
>>> ¶1 Neišmokėtoji pensijos dalis apskaičiuojama nuo pensijos paskyrimo dienos iki šios pensijos mokėjimo pabaigos, bet ne anksčiau kaip nuo 2001 m. sausio 1 d. ir ne vėliau kaip iki 2003 m. liepos 8 d. (imtinai). Apskaičiuojant neišmokėtąją pensijos dalį taikomi atitinkamą mėnesį galioję dydžiai, pagal kuriuos buvo apskaičiuojama pensija.

### xe29930320f0
Tool says: a time limit has passed.
Details: terminas 2003-07-08 ankstesnis už priėmimo datą 2008-01-29 | limit: 2003-07-08, adopted: 2008-01-29
Adopted / register number of the citing law: Lietuvos Respublikos vidaus reikalų, Specialiųjų tyrimų tarnybos, valstybės saugumo, krašto apsaugos, prokuratūros, Kalėjimų departamento, jam pavaldžių įstaigų bei valstybės įmonių pareigūnų ir karių

---

## Lietuvos Respublikos sveikatos draudimo įstatymas
Citing article, whole:
9^1 straipsnis. Ortopedijos techninių priemonių įsigijimo išlaidų kompensavimas
1. Apdraustiesiems ortopedijos techninių priemonių įsigijimo išlaidos kompensuojamos ir sutartys su juridiniais asmenimis dėl ortopedijos techninių priemonių įsigijimo išlaidų apmokėjimo, (toliau – sutartys) sudaromos sveikatos apsaugos ministro nustatyta tvarka. Sutartys sudaromos tarp Valstybinės ligonių kasos ir Lietuvos Respublikoje įsteigtų juridinių asmenų, užsienio valstybėje įsteigtų juridinių asmenų ar kitų organizacijų filialų, įsteigtų Lietuvos Respublikoje (toliau – suinteresuotieji asmenys). Sutartys sudaromos su visais pageidaujančiais jas sudaryti suinteresuotaisiais asmenimis. Suinteresuotieji asmenys einamųjų ar kitų metų sutartį dėl ortopedijos techninių priemonių įsigijimo išlaidų apmokėjimo gali sudaryti bet kuriuo metu einamaisiais metais. Informacija apie šių sutarčių sudarymo tvarką skelbiama viešai Valstybinės ligonių kasos interneto svetainėje. Valstybinė ligonių kasa apmoka suinteresuotųjų asmenų, sudariusių sutartis dėl ortopedijos techninių priemonių, skirtų apdraustiesiems, gamybos ir (ar) pritaikymo išlaidas ir kompensuoja apdraustųjų, įsigijusių ortopedijos technines priemones savo lėšomis, išlaidas.
2. Privalomojo sveikatos draudimo fondo biudžeto lėšomis apdraustiesiems kompensuojamos tik tų ortopedijos techninių priemonių įsigijimo, o suinteresuotiesiems asmenims apmokamos tik tų ortopedijos techninių priemonių gamybos ir (ar) pritaikymo išlaidos, kurios įrašytos į Privalomojo sveikatos draudimo fondo biudžeto lėšomis kompensuojamųjų ortopedijos techninių priemonių ir jų bazinių kainų sąrašą. Ortopedijos techninės priemonės į kompensuojamųjų ortopedijos techninių priemonių ir jų bazinių kainų sąrašą įrašomos sveikatos apsaugos ministro nustatyta tvarka, jeigu jos atitinka šiuos kriterijus:
1) sveikatos apsaugos ministro nustatyta tvarka apskaičiuota ortopedijos techninės priemonės funkcinė vertė turi išreikšti šios priemonės teikiamą naudą apdraustajam: ortopedijos techninė priemonė padeda palengvinti ligos, sužeidimo padarinius ar sumažina jo negalią, neleidžia negaliai didėti;
2) turi būti finansinės galimybės kompensuoti ortopedijos techninių priemonių įsigijimo išlaidas (jos įvertinamos atsižvelgiant į Privalomojo sveikatos draudimo fondo biudžete ortopedijos techninių priemonių įsigijimo išlaidoms kompensuoti skirtų valstybės biudžeto asignavimų dalį).
>>> 3. Ortopedijos techninių priemonių įsigijimo išlaidos apdraustiesiems kompensuojamos ir šių priemonių gamybos ir (ar) pritaikymo išlaidos suinteresuotiesiems asmenims apmokamos pagal jų bazines kainas, apskaičiuojamas pagal mažiausias sąnaudas gaminant ir (ar) pritaikant ortopedijos technines priemones patiriančių juridinių asmenų, su kuriais yra sudarytos sutartys, sąnaudų vidurkį sveikatos apsaugos ministro nustatyta tvarka. Kompensuojamųjų ortopedijos techninių priemonių ir jų bazinių kainų sąrašą nustato sveikatos apsaugos ministras, įvertinęs Valstybinės ligonių kasos ir Privalomojo sveikatos draudimo tarybos nuomones.

### 1e8af8305725
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Privalomojo sveikatos draudimo taryba“, kuri paskutinį teisės aktą registre priėmė 2002-04-23
Register: „Privalomojo sveikatos draudimo taryba“ adopted 36 acts, the first 1999-02-11, the last 2002-04-23.
Adopted / register number of the citing law: Lietuvos Respublikos sveikatos draudimo įstatymas

---

## Lietuvos Respublikos įstatymas dėl dalinės amnestijos akto
Citing article, whole:
7 straipsnis. Amnestijos taikymo tvarka tęstinių ir trunkamųjų nusikaltimų atžvilgiu
>>> 1. Asmenims, kuriems dar nėra įsiteisėjęs apkaltinamasis nuosprendis, amnestija yra taikoma, jei nusikaltimas yra padarytas iki 1998 m. kovo 31 d. įskaitytinai. Asmenims, padariusiems trunkamuosius ar tęstinius nusikaltimus, amnestija taikoma tik tada, jei šie nusikaltimai buvo baigti iki 1998 m. kovo 31 d. įskaitytinai.
2. Šis įstatymas taikomas asmenims, laisvės atėmimo bausmę atliekantiems Lietuvos Respublikoje.

### x42be54461b5
Tool says: a time limit has passed.
Details: terminas 1998-03-31 ankstesnis už priėmimo datą 1998-12-22 | limit: 1998-03-31, adopted: 1998-12-22
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl dalinės amnestijos akto

### x0e01a1b6c5a
Tool says: a time limit has passed.
Details: terminas 1998-03-31 ankstesnis už priėmimo datą 1998-12-22 | limit: 1998-03-31, adopted: 1998-12-22
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl dalinės amnestijos akto

---

## Lietuvos Respublikos anglies dioksido geologinio saugojimo įstatymas
Citing article, whole:
4 straipsnis. Lietuvos Respublikos teritorijos dalių vertinimas saugykloms parinkti
1. Lietuvos Respublikos teritorijos dalys, kurias galima žvalgyti siekiant įrengti saugyklas, parenkamos įvertinus galimą žemės gelmių išteklių naudojimą, šalies ekonominius ir visuomenės poreikius. Lietuvos Respublikos aplinkos ministerija (toliau – Aplinkos ministerija) vertina Lietuvos Respublikos teritorijos dalis ir teikia pasiūlymus Vyriausybei dėl Lietuvos Respublikos teritorijos dalių, kuriose neleistinas saugyklų įrengimas, patvirtinimo.
2. Draudžiama CO2 saugoti tam tikrose Lietuvos Respublikos teritorijos dalyse arba visoje Lietuvos Respublikos teritorijoje, jeigu žvalgybos ar Lietuvos Respublikos teritorijos vertinimo metu pirmenybė suteikiama žemės gelmių išteklių ir ertmių naudojimui arba nustatoma:
1) nuotėkio galimybė dėl geologinių priežasčių ar geologinės formacijos nepakankamo uždarumo;
2) uolienų ar žemės paviršiaus judėjimo galimybė dėl suleidus CO2 pasikeitusių geodinaminių geologinės formacijos sąlygų;
3) sūrymo patekimo į gėlo požeminio vandens horizontus dėl pasikeitusių hidrodinaminių sąlygų galimybė.
3. Geologinės formacijos tinkamumas saugyklai nustatomas pagal Vyriausybės ar jos įgaliotos institucijos nustatytą tvarką ir kriterijus.
>>> 4. Sprendimą dėl saugyklos įrengimo priima Lietuvos geologijos tarnyba. Priimant sprendimą dėl saugyklos įrengimo, įvertinamos geologinės sąlygos, saugojimo talpa atskirose Lietuvos Respublikos teritorijos dalyse arba visoje Lietuvos Respublikos teritorijoje, įskaitant leidimą žvalgyti, išduodamą šio įstatymo [[5 straipsnyje]] nustatyta tvarka.
5. Geologinė formacija saugyklai pripažįstama tinkama tik tuo atveju, jeigu šio įstatymo nustatyta tvarka siūlomomis naudojimo sąlygomis nėra didelio nuotėkio pavojaus ir jeigu nėra didelio pavojaus aplinkai ar sveikatai.
6. Draudžiama CO2 saugoti vandens storymėse.
7. Draudžiama išduoti leidimą saugoti CO2 saugykloje, esančioje saugyklos komplekse, kuris yra už Lietuvos Respublikos teritorijos ribų.

### c6874e60ffe1
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 4 str. 4 d. siunčia į 5 str., o 5 str. 2 d. ( anglies dioksido geologinio saugojimo įstatymas) siunčia atgal į 4 str.
Reference: „5 straipsnyje“ at 4 str. 4 d.
The other provision (5 str. 2 d.): Jeigu, vadovaujantis šio įstatymo 4 straipsnio nuostatomis, nustatoma, kad norint gauti informaciją, reikalingą saugykloms parinkti, būtina žvalgyba, skelbiamas konkursas gauti leidimą žvalgyti, išskyrus šio straipsnio 3 dalyje nustatytą išimtį.
Adopted / register number of the citing law: Lietuvos Respublikos anglies dioksido geologinio saugojimo įstatymas

---

## Lietuvos Respublikos valstybės tarnybos įstatymas
Citing article, long: the part in question whole, the rest shortened:
25 straipsnis. Tarnybinių nuobaudų skyrimas
>>> 1. Tarnybinė nuobauda turi būti paskirta ne vėliau kaip per vieną mėnesį nuo tarnybinio nusižengimo paaiškėjimo dienos, neįskaitant laiko, kurį valstybės tarnautojas nebuvo darbe dėl laikinojo nedarbingumo, buvo komandiruotėje arba atostogavo, buvo nušalintas nuo pareigų, taip pat laiko, per kurį Administracinių bylų teisenos įstatymo nustatyta tvarka turi būti išnagrinėtas skundas dėl profesinės sąjungos atstovaujamojo ir (arba) valdymo organo nesutikimo dėl tarnybinės nuobaudos skyrimo valstybės tarnautojui, o vykstant baudžiamajam procesui arba Seimo kontrolieriui atliekant tyrimą, taip pat atliekant tarnybinį ar kitą kompetentingos institucijos atliekamą patikrinimą, tarnybinio nusižengimo tyrimą šio straipsnio [[2 dalies 1 punkte]] numatytu atveju, – ne vėliau kaip per 2 mėnesius nuo baudžiamosios bylos nutraukimo arba teismo nuosprendžio įsiteisėjimo dienos, Seimo kontrolieriaus pažymos surašymo, tarnybinio ar kito kompetentingos institucijos patikrinimo užbaigimo, ikiteisminio tyrimo pabaigos, motyvuotos išvados apie tyrimo rezultatus šio straipsnio 2 dalies 1 punkte numatytu atveju surašymo dienos. Į šioje dalyje nustatytą 2 mėnesių tarnybinės nuobaudos skyrimo terminą neįskaitomas laikas, kurį valstybės tarnautojas nebuvo darbe dėl laikinojo nedarbingumo, buvo komandiruotėje, atostogavo arba buvo nušalintas nuo pareigų, taip pat laikas, per kurį Administracinių bylų teisenos įstatymo nustatyta tvarka turi būti išnagrinėtas skundas dėl profesinės sąjungos atstovaujamojo ir (arba) valdymo organo nesutikimo dėl tarnybinės nuobaudos skyrimo valstybės tarnautojui. Valstybės tarnautoją į pareigas priimantis asmuo, o jeigu valstybės tarnautoją į pareigas priima Seimas, Vyriausybė, savivaldybės taryba, – atitinkamai Seimo Pirmininkas, Ministras Pirmininkas, savivaldybės taryba pradeda tarnybinio nusižengimo tyrimą savo sprendimu arba kai jie gauna oficialią informaciją apie valstybės tarnautojo padarytą tarnybinį nusižengimą. Jeigu įsiteisėjusiame teismo sprendime konstatuota, kad valstybės ar savivaldybės institucija ar įstaiga pažeidė įstatymus ar kitus teisės aktus, šioje valstybės ar savivaldybės institucijoje ar įstaigoje turi būti pradėtas valstybės tarnautojų, dėl kurių galimos kaltės buvo padaryti įsiteisėjusiame teismo sprendime konstatuoti įstatymų ar kitų teisės aktų pažeidimai, padaryto tarnybinio nusižengimo tyrimas. Tarnybinė nuobauda neskiriama, jeigu nuo nusižengimo padarymo dienos praėjo 6 mėnesiai, išskyrus atvejus, kai tarnybinis nusižengimas nustatomas atliekant auditą, inventorizaciją arba kai Seimo kontrolierius atlieka tyrimą, taip pat kai atliekamas tarnybinis ar kitas kompetentingos institucijos atliekamas patikrinimas, ikiteisminis tyrimas arba kai yra pažeidžiamos Viešųjų ir privačių interesų derinimo įstatymo nuostatos arba įsiteisėja teismo sprendimas, kuriame konstatuota, kad valstybės ar savivaldybės institucija ar įstaiga pažeidė įstatymus ar kitus teisės aktus. Šiais atvejais tarnybinė nuobauda skiriama ne vėliau kaip per 3 metus nuo nusižengimo padarymo dienos.
2. Tarnybinio nusižengimo tyrimas, gavus oficialią informaciją apie galimą valstybės tarnautojo tarnybinį nusižengimą, pradedamas, o pradėtas tarnybinio nusižengimo tyrim […]
1) kai valstybės tarnautojas, dėl kurio galimo tarnybinio nusižengimo gauta oficiali informacija arba dėl kurio pradėtas tarnybinio nusižengimo tyrimas, perkeliamas į val […]
2) kai valstybės tarnautojas, dėl kurio galimo tarnybinio nusižengimo gauta oficiali informacija arba dėl kurio pradėtas tarnybinio nusižengimo tyrimas, atleidžiamas iš v […]
3. Už tą patį tarnybinį nusižengimą galima skirti tik vieną tarnybinę nuobaudą.
4. Kai paaiškėja, kad tarnybinis nusižengimas turi nusikalstamos veikos ar administracinio nusižengimo požymių, tarnybinio nusižengimo tyrimas sustabdomas ir tarnybinio p […]
5. Tarnybinę nuobaudą skiria arba sprendimą dėl asmens, ėjusio valstybės tarnautojo pareigas, pripažinimo padariusiu tarnybinį nusižengimą ir sprendimą dėl tarnybinės nuo […]
6. Sprendimas dėl tarnybinės nuobaudos skyrimo ar dėl asmens, ėjusio valstybės tarnautojo pareigas, pripažinimo padariusiu tarnybinį nusižengimą ir tarnybinės nuobaudos,  […]
7. Valstybės tarnautojas laikomas nebaustu tarnybine nuobauda, kai po tarnybinės nuobaudos paskyrimo dienos praėjo vieni metai.
8. Tarnybinė nuobauda ją paskyrusio asmens motyvuotu sprendimu gali būti panaikinta anksčiau, negu sueina šio straipsnio 7 dalyje nustatytas terminas, tačiau ne anksčiau  […]
9. Sprendimų dėl tarnybinių nuobaudų skyrimo valstybės tarnautojams, sprendimų dėl asmenų, ėjusių valstybės tarnautojo pareigas, pripažinimo padariusiais tarnybinį nusiže […]
10. Atliekant tarnybinių nusižengimų tyrimus dalyvauja darbdavio lygmeniu veikiančios profesinės sąjungos atstovas, o jei jos nėra, – darbo tarybos atstovas ar darbuotojų […]

### 762c471505b8
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 25 str. 1 d. siunčia į 25 str. 2 d. 1 p., o 25 str. 2 d. 1 p. ( valstybės tarnybos įstatymas) siunčia atgal į 25 str. 1 d.
Reference: „2 dalies 1 punkte“ at 25 str. 1 d.
The other provision (25 str. 2 d. 1 p.): Sprendimą dėl tarnybinės nuobaudos skyrimo valstybės tarnautojui priima valstybės ar savivaldybės institucijos ar įstaigos, į kurią valstybės tarnautojas yra perkeltas, vadovas, atsižvelgdamas į šio straipsnio 1 dalyje nustatytus reikalavimus;
Adopted / register number of the citing law: Lietuvos Respublikos valstybės tarnybos įstatymas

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

### 8f2a0a34f209
Tool says: the same word twice.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos biudžeto sandaros įstatymas

---

## Lietuvos Respublikos vartotojų teisių apsaugos  įstatymas
Citing article, whole:
10 straipsnis. Valstybės ir savivaldybių institucijų kompetencija vartotojų teisių apsaugos srityje
1. Vyriausybė vartotojų teisių apsaugos srityje:
1) tvirtina vartotojų teisių apsaugos užtikrinimo srities priemones nacionalinėse plėtros programose;
2) steigia Valstybinę vartotojų teisių apsaugos tarnybą ir tvirtina jos nuostatus;
3) įstatymų nustatytais atvejais tvirtina sutarčių standartines sąlygas;
4) tvirtina ar įgalioja valstybės institucijas ir įstaigas tvirtinti atskirų paslaugų rūšių teikimo taisykles;
5) atlieka kitas įstatymų ir kitų teisės aktų nustatytas funkcijas.
2. Lietuvos Respublikos teisingumo ministerija (toliau – Teisingumo ministerija) vartotojų teisių apsaugos srityje:
1) formuoja valstybės politiką vartotojų teisių apsaugos srityje;
2) organizuoja, koordinuoja ir kontroliuoja valstybės politikos vartotojų teisių apsaugos srityje įgyvendinimą;
2^1) rengia vartotojų teisių apsaugos užtikrinimo srities priemones ir (arba) koordinuoja jų rengimą, organizuoja, koordinuoja ir kontroliuoja jų įgyvendinimą;
3) atlieka kitas įstatymų ir kitų teisės aktų nustatytas funkcijas.
3. Siekiant užtikrinti Teisingumo ministerijai pavestų funkcijų vartotojų teisių apsaugos srityje įgyvendinimą, sudaroma Vartotojų teisių apsaugos taryba (toliau – Taryba). Ši taryba yra kolegiali patariamoji visuomeniniais pagrindais veikianti institucija.
4. Tarybą sudaro už vartotojų teisių apsaugą atsakingų valstybės institucijų, vartojimo ginčus nagrinėjančių institucijų ir vartotojų asociacijų atstovai bei Lietuvos savivaldybių asociacijos atstovas. Tarybos nuostatus ir sudėtį tvirtina Lietuvos Respublikos teisingumo ministras (toliau – teisingumo ministras). Tarybai vadovauja Teisingumo ministerijos atstovas.
5. Taryba:
1) teikia pasiūlymus dėl vartotojų teisių apsaugos politikos įgyvendinimo ir tobulinimo;
2) analizuoja vartotojų teisių apsaugą užtikrinančių institucijų informaciją apie jų veiklą ir teikia pasiūlymus dėl jų veiklos;
3) teikia pasiūlymus dėl vartotojų teisių apsaugą reglamentuojančių teisės aktų priėmimo ir keitimo.
>>> 6. Švietimo ir mokslo ministerija vartotojų teisių apsaugos srityje:
1) koordinuoja vartotojų ugdymą ir integruoja vartotojų švietimą į formalųjį švietimą (pradinį, pagrindinį, vidurinį ugdymą, profesinį mokymą, aukštesniąsias ir aukštojo mokslo studijas) ir neformalųjį švietimą (ikimokyklinį, priešmokyklinį ugdymą ir kitą neformalųjį vaikų bei suaugusiųjų švietimą);
2) aprobuoja mokytojų kvalifikacijos tobulinimo programas, į kurias yra įtraukti vartotojų ugdymo klausimai, ir kartu su švietimo įstaigomis įgyvendina vartotojų švietimo politiką.
7. Kitos valstybės ir savivaldybių institucijos, įgyvendinančios priemones, numatytas šio įstatymo 7 straipsnyje, pagal šio ir kitų įstatymų bei teisės aktų nustatytą kompetenciją, dalyvauja organizuojant vartotojų teisių apsaugą, ginant vartotojų teises.

### f6735f14ac0e
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos vartotojų teisių apsaugos  įstatymas

---

## LIETUVOS RESPUBLIKOS ATSINAUJINANČIŲ IŠTEKLIŲ ENERGETIKOS ĮSTATYMO NR. XI-1375 1, 2, 3, 5, 6, 7, 11, 12, 13^1, 14, 14^1, 15^1, 16, 19, 20, 20^1, 20^2, 22, 22^1,
Citing article, long: the part in question whole, the rest shortened:
27 straipsnis. 37 straipsnio pakeitimas
Pakeisti 37 straipsnį ir jį išdėstyti taip:
„37 straipsnis. Atsinaujinančių išteklių kuro ir kuro iš perdirbtų neatsinaujinančių išteklių atliekų tvarumo sistema
1. Atsinaujinančių išteklių kuras ir kuras iš perdirbtų neatsinaujinančių išteklių atliekų turi atitikti šio įstatymo 38 straipsnyje nustatytus tvarumo ir išmetamųjų šilt […]
1) apskaičiuojant šio įstatymo 1 straipsnio 4 dalyje nustatytą energijos gamybos iš atsinaujinančių išteklių energijos dalį ir šio įstatymo 5 dalyje nustatytas atsinaujin […]
2) vertinant energijos gamintojų atitiktį įpareigojimams naudoti atsinaujinančių išteklių energiją;
3) teikiant finansinę paramą už biodegalų ir skystųjų bioproduktų naudojimą;
4) įmaišant biodegalus į benziną ar dyzeliną, kaip nurodyta Alternatyviųjų degalų įstatyme.
>>> 2. Apskaičiuojant šio įstatymo 1 straipsnio 4 dalyje nustatytą energijos gamybos iš atsinaujinančių išteklių energijos dalį, palyginti su šalies bendruoju galutiniu energijos suvartojimu, atliekant šio straipsnio 1 dalies 2 punkte numatytą vertinimą ir teikiant šio straipsnio 1 dalies 3 punkte numatytą finansinę paramą, privaloma atsižvelgti ir į kitus Europos Komisijos patvirtintus tvarumo kriterijus, jeigu jie yra nustatyti, bet neįtvirtinti šiame įstatyme. Šios dalies nuostatos netaikomos iki 2018 m. gruodžio 24 d. patvirtintoms paramos schemoms.
3. Vyriausybės įgaliota institucija turi teisę reikalauti, kad ūkinę veiklą vykdantys asmenys pagrįstų tiekiamų ir (ar) gaminamų biodegalų, atsinaujinančių išteklių kuro  […]
4. Siekiant užtikrinti biodegalų, atsinaujinančių išteklių kuro ir kuro iš perdirbtų neatsinaujinančių išteklių atliekų atitiktį tvarumo ir išmetamųjų šiltnamio efektą su […]
1) leidžia maišyti skirtingomis tvarumo ir išmetamųjų šiltnamio efektą sukeliančių dujų kiekio sumažėjimo charakteristikomis pasižyminčių žaliavų ir kuro partijas;
2) leidžia maišyti skirtingos energinės vertės žaliavų partijas, siekiant jas toliau perdirbti, jeigu žaliavų partijų dydis pakoreguojamas pagal jų energinę vertę;
3) reikalauja, kad informacija apie šios dalies 1 punkte nurodytų žaliavų ir kuro partijų tvarumo ir išmetamųjų šiltnamio efektą sukeliančių dujų kiekio sumažėjimo charak […]
4) numato, kad visų iš mišinio paimtų dalių suma turi tas pačias tvarumo charakteristikas esant tam pačiam žaliavų ir kuro partijų kiekiui, kaip visų į mišinį įmaišytų ža […]
5) užtikrina, kad į kiekvieną žaliavų ir kuro partiją būtų atsižvelgiama tik vieną kartą, apskaičiuojant bendrą galutinį energijos iš atsinaujinančių išteklių suvartojimą […]
6) užtikrina informacijos apie paramą, skirtą žaliavų ir kuro partijos gamybai, pateikimą.
5. Perdirbant žaliavų ir kuro partiją, informacija apie žaliavų ir kuro partijos tvarumo ir išmetamųjų šiltnamio efektą sukeliančių dujų kiekio sumažėjimo charakteristika […]
1) jeigu perdirbant žaliavos partiją gaunama tik vienos rūšies produkcija, skirta biodegalų, skystųjų bioproduktų, biomasės kuro, iš atsinaujinančių energijos išteklių pa […]
2) jeigu perdirbant žaliavos partiją gaunama daugiau negu vienos rūšies produkcija, skirta biodegalų, skystųjų bioproduktų, biomasės kuro, iš atsinaujinančių energijos iš […]
6. Ūkinę veiklą vykdantys asmenys, siekiantys gauti sertifikatą, patvirtinantį atsinaujinančių išteklių kuro ir kuro iš perdirbtų neatsinaujinančių išteklių atliekų atiti […]
7. Sertifikavimo įmonė atlieka ūkinę veiklą vykdančių asmenų pateiktos informacijos nepriklausomą auditą ir išduoda sertifikatą arba pateikia motyvuotą atsisakymą jį išdu […]
8. Šio straipsnio 6 ir 7 dalių nuostatos taikomos neatsižvelgiant į tai, ar atsinaujinančių išteklių kuras ir kuras iš perdirbtų neatsinaujinančių išteklių atliekų gamina […]
9. Ūkinę veiklą vykdantys asmenys, biodegalų, skystųjų bioproduktų tiekėjai savo interneto svetainėse skelbia aktualią informaciją apie tiekiamų biodegalų ir skystųjų bio […]
10. Vyriausybės įgaliota institucija kiekvienais metais teikia Europos Komisijai suvestinę informaciją apie tai, kaip ūkinės veiklos vykdytojai užtikrina atitiktį šio įst […]
11. Jeigu ūkinę veiklą vykdantis asmuo pateikia įrodymų ar duomenų, gautų pagal Europos Komisijos sprendimu pripažintą savanorišką schemą ar pagal Europos Sąjungos su užs […]
12. Subjekto, nurodyto Energetikos įstatymo 13^1 straipsnyje, prašymu sertifikavimo įmonės privalo pateikti nepriklausomo audito ataskaitą ir informaciją, kuria remiantis […]
13. Apskaičiuojant šio straipsnio 1 dalies 1 punkte nurodytą rodiklį, vertinant energijos gamintojų atitiktį įpareigojimams naudoti atsinaujinančių išteklių energiją ir t […]
14. Šio įstatymo 38 straipsnio 2, 3, 6, 7, 9, 10, 11, 12, 13 ir 14 dalyse nustatyti tvarumo ir išmetamųjų šiltnamio efektą sukeliančių dujų kiekio sumažėjimo kriterijai t […]
15. Biodegalai ir skystieji bioproduktai, taip pat biomasės kuras, pagaminti iš atliekų ir liekanų, susidariusių ne miško žemėje, bet žemės ūkio paskirties žemėje, įverti […]

### xdc6fecf4be0
Tool says: a time limit has passed.
Details: terminas 2018-12-24 ankstesnis už priėmimo datą 2025-06-25 | limit: 2018-12-24, adopted: 2025-06-25
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ATSINAUJINANČIŲ IŠTEKLIŲ ENERGETIKOS ĮSTATYMO NR. XI-1375 1, 2, 3, 5, 6, 7, 11, 12, 13^1, 14, 14^1, 15^1, 16, 19, 20, 20^1, 20^2, 22, 22^1, 23, 28, 29, 30, 31, 37, 38, 39^1, 39^3,

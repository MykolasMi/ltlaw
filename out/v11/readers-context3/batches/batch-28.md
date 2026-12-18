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

## Lietuvos Respublikos įmonių ir įmonių grupių atskaitomybės įstatymas
Citing article, whole:
42 straipsnis. Įstatymų pripažinimas netekusiais galios
Įsigaliojus šiam įstatymui, netenka galios:
>>> 1) Lietuvos Respublikos įmonių atskaitomybės įstatymas Nr. IX-575 su visais pakeitimais ir papildymais;
2) Lietuvos Respublikos įmonių grupių konsoliduotosios atskaitomybės įstatymas Nr. IX-576 su visais pakeitimais ir papildymais.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
Respublikos Prezidentas Gitanas Nausėda
Lietuvos Respublikos
įmonių ir įmonių grupių
atskaitomybės įstatymo
priedas
ĮGYVENDINAMI EUROPOS SĄJUNGOS TEISĖS AKTAI
1. 2002 m. liepos 19 d. Europos Parlamento ir Tarybos reglamentas (EB) Nr. 1606/2002 dėl tarptautinių apskaitos standartų taikymo.
2. 2023 m. rugpjūčio 13 d. Komisijos reglamentas (EB) 2023/1803, kuriuo pagal Europos Parlamento ir Tarybos reglamentą (EB) Nr. 1606/2002 priimami tam tikri tarptautiniai apskaitos standartai.
3. 2013 m. birželio 26 d. Europos Parlamento ir Tarybos direktyva 2013/34/ES dėl tam tikrų rūšių įmonių metinių finansinių ataskaitų, konsoliduotųjų finansinių ataskaitų ir susijusių pranešimų, kuria iš dalies keičiama Europos Parlamento ir Tarybos direktyva 2006/43/EB ir panaikinamos Tarybos direktyvos 78/660/EEB ir 83/349/EEB, su paskutiniais pakeitimais, padarytais 2021 m. lapkričio 24 d. Europos Parlamento ir Tarybos direktyva (ES) 2021/2101 ir 2022 m. gruodžio 14 d. Europos Parlamento ir Tarybos direktyva (ES) 2022/2464, kuria iš dalies keičiamas Reglamentas (ES) Nr. 537/2014, Direktyva 2004/109/EB, Direktyva 2006/43/EB ir Direktyva 2013/34/ES dėl įmonių informacijos apie tvarumą teikimo.
4. 2017 m. gegužės 17 d. Europos Parlamento ir Tarybos direktyva (ES) 2017/828, kuria iš dalies keičiamos Direktyvos 2007/36/EB nuostatos, susijusios su akcininkų ilgalaikio dalyvavimo skatinimu.
5. 2023 m. spalio 17 d. Komisijos deleguotoji direktyva (ES) 2023/2775, kuria dėl labai mažų, mažųjų, vidutinių ir didžiųjų įmonių ar grupių dydžio kriterijų koregavimo iš dalies keičiama Europos Parlamento ir Tarybos direktyva 2013/34/ES.
6. 2022 m. lapkričio 23 d. Europos Parlamento ir Tarybos direktyva (ES) 2022/2381 dėl biržinių bendrovių direktorių pareigas einančių asmenų lyčių pusiausvyros gerinimo ir susijusių priemonių.
7. 2025 m. balandžio 14 d. Europos Parlamento ir Tarybos direktyva (ES) 2025/794, kuria iš dalies keičiamos direktyvos (ES) 2022/2464 ir (ES) 2024/1760, kiek tai susiję su datomis, nuo kurių valstybės narės turi taikyti tam tikrus įmonių informacijos apie tvarumą teikimo ir įmonių tvarumo išsamaus patikrinimo reikalavimus.
8. 2026 m. vasario 24 d. Europos Parlamento ir Tarybos direktyva (ES) 2026/470, kuria iš dalies keičiamos direktyvos 2006/43/EB, 2013/34/ES, (ES) 2022/2464 ir (ES) 2024/1760, kiek tai susiję su tam tikrais įmonių tvarumo atskaitomybės reikalavimais ir tam tikrais įmonių tvarumo išsamaus patikrinimo reikalavimais.
_____________________
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įmonių ir įmonių grupių atskaitomybės įstatymo Nr. XIV-2811 3, 24 straipsnių ir priedo pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įmonių ir įmonių grupių atskaitomybės įstatymo Nr. XIV-2811 1, 2, 3, 4, 16, 17, 19, 20, 23, 31, 32, 35, 36, 37, 40, 41 straipsnių ir priedo pakeitimo įstatymas
3.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos įmonių ir įmonių grupių atskaitomybės įstatymo Nr. XIV-2811 41 straipsnio ir priedo pakeitimo įstatymas

### 80b46898461d
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2024-07-01: Lietuvos Respublikos įmonių atskaitomybės įstatymas
Register: the cited law is not in force since 2024-07-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įmonių atskaitomybės įstatymas; būsena – negalioja; priimtas 2001-11-06; įsigaliojo 2003-01-01; nebegalioja nuo 2024-07-01 (https://e-tar.lt/portal/lt/legalAct/TAR.132D0D75309C). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įmonių ir įmonių grupių atskaitomybės įstatymas

---

## Dėl gyvenamųjų namų statybos kooperatyvų
Citing article, whole:
1 straipsnis
>>> ¶1 Gyvenamųjų namų statybos kooperatyvo narys, visiškai išmokėjęs pajų už (gyvenamąją patalpą), tampa buto (gyvenamosios patalpos) savininku ir nustoja būti kooperatyvo nariu. Atsižvelgiant į tai, Lietuvos Respublikos 1982 m. gruodžio 2 dienos įstatymu patvirtinto Lietuvos Respublikos butų kodekso (Žin., 1982, Nr. 34-377) [[117 straipsnį]] papildyti tokia trečiąja dalimi:
¶2 „Gyvenamųjų namų statybos kooperatyvo narys, visiškai išmokėjęs pajų už butą (gyvenamąją patalpą), tampa buto (gyvenamosios patalpos) savininku ir nustoja būti kooperatyvo nariu“.

### c0b6735076e6
Tool says: a law that is no longer in force is cited.
Details: „117 straipsnį“ → Lietuvos Respublikos butų kodeksas butų kodekso
Reference: „117 straipsnį“ at 1 str. 1 d.
Register: the cited law is not in force since 1998-06-16.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos butų kodeksas; būsena – negalioja; priimtas 1982-12-02; įsigaliojo 1983-03-01; nebegalioja nuo 1998-06-16 (https://e-tar.lt/portal/lt/legalAct/TAR.313250CE1780). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl gyvenamųjų namų statybos kooperatyvų

---

## Lietuvos Respublikos dizaino įstatymas
Citing article, whole:
30 straipsnis. Dizaino išregistravimas
1. Dizainas išregistruojamas iš Lietuvos Respublikos dizaino registro, jeigu:
1) Apeliacinis skyrius šio Įstatymo 23 straipsnio nustatyta tvarka dizaino registraciją pripažino negaliojančia;
2) teismo sprendimu dizaino registracija pripažinta negaliojančia;
3) dizaino registracijos galiojimo terminas nebuvo pratęstas šio Įstatymo 35 straipsnyje nustatyta tvarka;
4) dizaino savininkas prašo išregistruoti dizainą.
2. Valstybinis patentų biuras išregistruoja dizainą iš Lietuvos Respublikos dizaino registro gavęs vieną iš šių dokumentų:
1) įsiteisėjusį teismo sprendimą dizaino registraciją pripažinti negaliojančia;
2) rašytinį dizaino savininko prašymą.
>>> 3. Jeigu Apeliacinis skyrius priėmė sprendimą dizaino registraciją pripažinti negaliojančia ar šio Įstatymo [[35 straipsnyje]] nustatyta tvarka nepratęstas dizaino registracijos galiojimas, dizainas išregistruojamas Valstybinio patentų biuro iniciatyva.
4. Apie dizaino išregistravimą skelbiama Valstybinio patentų biuro oficialiame biuletenyje.

### 415c5362163c
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 30 str. 3 d. siunčia į 35 str., o 35 str. 6 d. ( dizaino įstatymas) siunčia atgal į 30 str.
Reference: „35 straipsnyje“ at 30 str. 3 d.
The other provision (35 str. 6 d.): Jeigu dizaino savininkas ar jo atstovas šio straipsnio 3 ir 4 dalyse nustatytais terminais nepateikia prašymo pratęsti dizaino registracijos galiojimą, dizaino registracijos galiojimas nepratęsiamas ir šio Įstatymo 30 straipsnyje nustatyta tvarka dizainas išregistruojamas iš Lietuvos Respublikos dizaino registro.
Adopted / register number of the citing law: Lietuvos Respublikos dizaino įstatymas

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
>>> 8) Lietuvos Respublikos administracinių teisės pažeidimų kodeksą, priimtą 1984 m. gruodžio 13 d., (Žin., 1985, Nr. 1-1) su vėlesniais pakeitimais ir papildymais – iki bus priimtas ir įsigalios naujos redakcijos įstatymas, keičiantis visą Lietuvos Respublikos administracinių teisės pažeidimų kodeksą;
9) Lietuvos Respublikos referendumo įstatymą, priimtą 1989 m. lapkričio 3 d. (Žin., 1989, Nr. 33-445), su vėlesniais pakeitimais ir papildymais – iki 2003 m. sausio 1 d.;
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

### 6fba5ee31bd7
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2017-01-01: Lietuvos Respublikos administracinių teisės pažeidimų kodeksas
Register: the cited law is not in force since 2017-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos administracinių teisės pažeidimų kodeksas; būsena – negalioja; priimtas 1984-12-13; įsigaliojo 1985-04-01; nebegalioja nuo 2017-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.FC2B71C84492). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos teritorijoje galiojančių įstatymų, priimtų iki 1990 m. kovo 11 d., galiojimo laikino pratęsimo įstatymas

---

## Lietuvos Respublikos įstatymas dėl darbuotojų dalyvavimo priimant sprendimus Europos bendrovėse
Citing article, whole:
8 straipsnis. Darbuotojų atstovų teisių apsauga ir garantijos
1. Su Lietuvos Respublikoje buveinę turinčia Europos bendrove, jos kontroliuojamąja bendrove arba su steigime dalyvaujančia bendrove, susijusia kontroliuojamąja bendrove, taip pat su Lietuvos Respublikoje veikiančiu Europos bendrovės padaliniu, kontroliuojamosios bendrovės padaliniu ar susijusiu padaliniu darbo santykiais susijusiems Europos bendrovės darbo tarybos nariams, specialiojo derybų komiteto nariams turi būti sudaromos sąlygos dalyvauti Europos bendrovės darbo tarybos, Europos bendrovės darbo tarybos komiteto posėdžiuose, taip pat bendruose posėdžiuose su centrine vadovybe ir derybose dėl darbuotojų dalyvavimo priimant sprendimus Europos bendrovėje, paliekant jiems darbo vietą ir vidutinį darbo užmokestį. Ta pati taisyklė taikoma ir tuomet, kai darbuotojų arba jų atstovų rinkti Europos bendrovės priežiūros ar administravimo organo nariai dalyvauja Europos bendrovės priežiūros ar administravimo organo posėdžiuose.
>>> 2. Su šio straipsnio 1 dalyje nurodytais darbuotojais jų narystės Europos bendrovės darbo taryboje ar specialiajame derybų komitete laikotarpiu darbo sutartis negali būti nutraukta darbdavio iniciatyva be juos skyrusio darbuotojų atstovo sutikimo. Jei šie nariai buvo išrinkti darbuotojų susirinkime ar konferencijoje, sutikimą juos atleisti iš darbo turi teisę duoti Valstybinės darbo inspekcijos teritorinis skyrius. Tokiu atveju darbuotojų atleidimo iš darbo tvarkai mutatis mutandis taikomas Lietuvos Respublikos darbo kodekso [[134 straipsnis]].
3. Europos bendrovės darbo tarybos, specialiojo derybų komiteto nariams, darbuotojų arba jų atstovų rinktiems Europos bendrovės priežiūros ar administravimo organo nariams nuo jų paskyrimo (išrinkimo) į pareigas dienos taikoma teisių apsauga ir garantijos pagal tos valstybės narės, kurioje yra juos įdarbinusios bendrovės buveinė ar kurioje veikia juos įdarbinęs padalinys, teisės aktus ir (ar) nusistovėjusią praktiką.
TREČIASIS SKIRSNIS
DERYBŲ ORGANIZAVIMAS

### 632367ff980c
Tool says: the reference is older than the law that has this title today.
Details: „134 straipsnis“ → Lietuvos Respublikos darbo kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas darbo kodekso
Reference: „134 straipsnis“ at 8 str. 2 d.
Register: the law that has this title today is in force since 2017-07-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos darbo kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas; būsena – galioja; priimtas 2016-09-14; įsigaliojo 2017-07-01; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/f6d686707e7011e6b969d7ae07280e89). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl darbuotojų dalyvavimo priimant sprendimus Europos bendrovėse

---

## Dėl amnestijos
Citing article, whole:
1 straipsnis.
¶1 Atleisti nuo neatliktosios bausmės dalies asmenis, nuteistus iki 1990 m. kovo 10 d. imtinai, išskyrus nuteistus už šiuos nusikaltimus:
>>> ¶2 banditizmą (Baudžiamojo kodekso 75 straipsnis); masines riaušes (Baudžiamojo kodekso [[78 straipsnis]]); susisiekimo kelių ir transporto priemonių sugadinimą (Baudžiamojo kodekso [[85 straipsnis]]); tyčinį nužudymą (Baudžiamojo kodekso 104 straipsnis); tyčinį nužudymą sunkinančiomis aplinkybėmis (Baudžiamojo kodekso 105 straipsnis); tyčinį sunkų kūno sužalojimą (Baudžiamojo kodekso 111 straipsnio 2 dalis); išžaginimą (Baudžiamojo kodekso 118 straipsnio 3 ir 4 dalys); įkaitų paėmimą (Baudžiamojo kodekso 131^1 straipsnis); kėsinimąsi į policininko ar policijos rėmėjo gyvybę (Baudžiamojo kodekso 203^1 straipsnis); chuliganizmą (Baudžiamojo kodekso 225 straipsnio 3 dalis); neteisėtą narkotinių priemonių gaminimą, įsigijimą, laikymą, gabenimą, siuntimą arba realizavimą (Baudžiamojo kodekso 232^1 straipsnio 3 ir 4 dalys); narkotinių priemonių grobimą (Baudžiamojo kodekso 232^2 straipsnio 2 ir 3 dalys); neteisėtą šaunamojo ginklo, šaudmenų ir sprogstamųjų medžiagų nešiojimą, laikymą, įsigijimą, gaminimą ir realizavimą (Baudžiamojo kodekso 234 straipsnio 2 dalis); šaunamojo ginklo, šaudmenų ar sprogstamųjų medžiagų grobimą, plėšimą (Baudžiamojo kodekso 234^1 straipsnis); orlaivio nuvarymą (Baudžiamojo kodekso 249^2 straipsnis); plėšimą (Baudžiamojo kodekso 272 straipsnis); turto prievartavimą (Baudžiamojo kodekso 273 straipsnis); laisvės atėmimo įstaigų darbo dezorganizavimą (Baudžiamojo kodekso 303 straipsnis).

### 6f0b68044f22
Tool says: the reference is older than the law that has this title today.
Details: „78 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „78 straipsnis“ at 1 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### e15b6a56f3ff
Tool says: the reference is older than the law that has this title today.
Details: „85 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „85 straipsnis“ at 1 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

---

## Lietuvos Respublikos teismų įstatymas
Citing article, whole:
55^2 straipsnis. Pretendentų į teisėjus atrankos komisija
1. Pretendentų į teisėjus, laisvas arba atsilaisvinančias teisėjų vietas ir teismų pirmininkų, pirmininkų pavaduotojų ir skyrių pirmininkų pareigas (toliau šiame skirsnyje kartu visi vadinami pretendentais) vertinimui atrankos metu sudaroma Pretendentų į teisėjus atrankos komisija (toliau – Atrankos komisija).
>>> 2. Atrankos komisija trejiems metams sudaroma iš septynių asmenų. Atrankos komisijos nariais gali būti skiriami nepriekaištingos reputacijos, kaip tai apibrėžta Valstybės tarnybos įstatyme, asmenys ne daugiau kaip dviem kadencijoms iš eilės. Tris Atrankos komisijos narius teisėjus skiria Teisėjų taryba, keturis visuomenės atstovus – Respublikos Prezidentas. Atrankos komisijos nariais negali būti skiriami Teisėjų tarybos nariai.
3. Respublikos Prezidentas iš Atrankos komisijos narių, paskirtų Teisėjų tarybos, skiria Komisijos pirmininką ir, suderinęs su Teisėjų taryba, nustato šios komisijos darbo ir pretendentų į apylinkės teismo teisėjus bei teisėjų karjeros siekiančių asmenų atrankos vykdymo tvarkos aprašą.
4. Atrankos komisijos posėdis yra teisėtas, kai jame dalyvauja ne mažiau kaip penki Komisijos nariai. Sprendimai priimami Atrankos komisijos posėdyje dalyvaujančių Komisijos narių balsų dauguma.
5. Atrankos komisijos narių darbas Atrankos komisijoje apmokamas valstybės ir savivaldybių įstaigų darbuotojų ir komisijų narių darbo apmokėjimą nustatančio įstatymo nustatyta tvarka.

### 780841d500fc
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „gali būti skiriami nepriekaištingos reputacijos“ apibrėžiama pagal  valstybės tarnybos įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta
A possible definition in the cited law: ['heading', '5 str.']
Every line of the cited law that uses the term in a defining sentence: 4. Lietuvos Respublikos Seimo, Respublikos Prezidento ar Lietuvos Respublikos Vyriausybės paskirtiems valstybės institucijų ir įstaigų vadovams – valstybės pareigūnams, kitiems Seimo, Respublikos Prezidento, Vyriausybės ar Lietuvos Respublikos Ministro Pirmininko paskirtiems valstybės pareigūnams, valstybinių (nuolatinių) komisijų ir tarybų pirmininkams, jų pavaduotojams ir nariams, taip pat pagal specialiuosius įstatymus įsteigtų komisijų, tarybų, fondų valdybų pirmininkams ir nariams mutatis mutandis taikomi šio įstatymo 5 straipsnis (tiek, kiek jų nepriekaištingos reputacijos nereglamentuoj […] | 2. Valstybės tarnautojas arba asmuo, pretenduojantis tapti valstybės tarnautoju, nelaikomas nepriekaištingos reputacijos, jeigu jis: | 3. Įstaigų vadovams ar asmenims, pretenduojantiems tapti įstaigų vadovais, taikomi griežtesni nepriekaištingos reputacijos reikalavimai – šio straipsnio 2 dalyje nustatyti terminai pailginami vienais metais. | 1) jeigu iš Lietuvos Respublikos korupcijos prevencijos įstatymo nustatytais atvejais ir tvarka pateiktos informacijos, iš Viešojo sektoriaus darbuotojų registro informacinės sistemos gautos informacijos apie asmenis, atleistus iš valstybės tarnautojo pareigų už šiurkštų tarnybinį nusižengimą ar pripažintus padariusiais tarnybinį nusižengimą, už kurį jiems turėtų būti skirta tarnybinė nuobauda – atleidimas iš pareigų, iš asmens, siekiančio tapti valstybės tarnautoju, užpildytos deklaracijos ar kitų duomenų, gautų šio įstatymo 5 straipsnio 5 dalyje nustatyta tvarka, paaiškėja, kad jis neatitink […] | 1. Už nepriekaištingą tarnybinių pareigų atlikimą valstybės tarnautojus į pareigas priimantis asmuo, o kai valstybės tarnautoją į pareigas priima Vyriausybė arba savivaldybės taryba, – atitinkamai Ministras Pirmininkas arba savivaldybės taryba gali skatinti šio įstatymo ir kitų teisės aktų nustatyta tvarka. | 18) iš Korupcijos prevencijos įstatymo nustatytais atvejais ir tvarka pateiktos informacijos, iš Viešojo sektoriaus darbuotojų registro informacinės sistemos gautos informacijos apie asmenis, atleistus iš valstybės tarnautojo pareigų už šiurkštų tarnybinį nusižengimą ar pripažintus padariusiais tarnybinį nusižengimą, už kurį jiems turėtų būti skirta tarnybinė nuobauda – atleidimas iš pareigų, iš kitų duomenų, gautų šio įstatymo 5 straipsnio 5 dalyje nustatyta tvarka, paaiškėja, kad valstybės tarnautojas neatitinka nepriekaištingos reputacijos reikalavimų;
Adopted / register number of the citing law: Lietuvos Respublikos teismų įstatymas

---

## Lietuvos Respublikos bankų įstatymas
Citing article, whole:
56^2 straipsnis. Pranešimas apie reikšmingos įstatinio kapitalo ir (arba) balsavimo teisių dalies įsigijimą
>>> 1. Asmuo – bankas, finansų kontroliuojančioji bendrovė ar mišrios veiklos finansų kontroliuojančioji įmonė, kurioms taikomas Įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymo [[12^1 straipsnio 1 dalyje]] nustatytas reikalavimas dėl įrašymo į Finansų kontroliuojančiųjų bendrovių ir mišrios veiklos finansų kontroliuojančiųjų įmonių viešąjį sąrašą, – kuris ketina tiesiogiai arba netiesiogiai įsigyti kito finansų arba ne finansų sektoriaus subjekto reikšmingą įstatinio kapitalo ir (arba) balsavimo teisių dalį, (toliau šiame skirsnyje – ketinantis įsigyti asmuo) privalo iš anksto apie ketinamą įsigyti kito finansų arba ne finansų sektoriaus subjekto reikšmingą įstatinio kapitalo ir (arba) balsavimo teisių dalį (toliau šiame skirsnyje – ketinamas įsigijimas) raštu pranešti priežiūros institucijai.
2. Įstatinio kapitalo ir (arba) balsavimo teisių dalis laikoma reikšminga, kai jos vertė yra 15 procentų arba daugiau ketinančio įsigyti asmens reikalavimus atitinkančio kapitalo.
3. Ketinantis įsigyti asmuo pranešimą apie ketinamą įsigijimą, kuriame nurodomas ketinamo įsigijimo dydis, šio Įstatymo 56^3 straipsnio 6 dalyje nurodytus dokumentus ir (ar) duomenis, būtinus ketinamo įsigijimo vertinimui atlikti, pateikia vadovaudamasis Komisijos deleguotojo reglamento, priimamo pagal Direktyvos 2013/36/ES 27b straipsnio 7 dalies a ir c punktus, nustatyta tvarka.
4. Jeigu ketinantis įsigyti asmuo yra bankas, šio straipsnio 2 dalyje nurodyta riba taikoma tiek individualiai, tiek konsoliduotai. Jeigu šio straipsnio 2 dalyje nurodyta riba viršijama tik individualiai, ketinantis įsigyti asmuo apie tai turi pranešti priežiūros institucijai, o ši įvertina ketinamą įsigijimą. Jeigu ši riba viršijama tiek individualiai, tiek konsoliduotai, ketinantis įsigyti asmuo apie tai taip pat praneša priežiūros institucijai, atsakingai už jungtinę (konsoliduotą) priežiūrą, ir ši taip pat įvertina ketinamą įsigijimą.
>>> 5. Jeigu ketinantis įsigyti asmuo yra finansų kontroliuojančioji bendrovė arba mišrios veiklos finansų kontroliuojančioji įmonė ir jai taikomas Įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymo [[12^1 straipsnio 1 dalyje]] nustatytas reikalavimas dėl įrašymo į Finansų kontroliuojančiųjų bendrovių ir mišrios veiklos finansų kontroliuojančiųjų įmonių viešąjį sąrašą, šio straipsnio 2 dalyje nurodyta riba taikoma konsoliduotai, o atliekant šio straipsnio 1 dalyje nurodytus veiksmus, priežiūros institucija yra priežiūros institucija, atsakinga už jungtinę (konsoliduotą) priežiūrą.
6. Priežiūros institucija raštu patvirtina šio straipsnio 1 dalyje nurodyto pranešimo arba jau pateiktus dokumentus ir (ar) duomenis, būtinus ketinamo įsigijimo vertinimui atlikti, patikslinančių papildomų dokumentų ir (ar) duomenų, pateiktų vadovaujantis šio straipsnio 9 dalimi, gavimą nedelsdama, ne vėliau kaip per 10 darbo dienų nuo pranešimo arba papildomos informacijos gavimo dienos. Patvirtindama pranešimo gavimą, priežiūros institucija ketinantį įsigyti asmenį informuoja apie datą, kada baigiasi ketinamo įsigijimo vertinimo laikotarpis (toliau šiame skirsnyje – vertinimo laikotarpis).
7. Priežiūros institucija per 60 darbo dienų nuo rašytinio patvirtinimo, kad pranešimas apie ketinamą įsigijimą gautas, ir nuo visų šio Įstatymo 56^3 straipsnio 6 dalyje nurodytų dokumentų ir (ar) duomenų, būtinų ketinamo įsigijimo vertinimui atlikti, gavimo dienos atlieka ketinamo įsigijimo vertinimą. Jeigu ketinamas įsigijimas susijęs su banko kvalifikuotosios įstatinio kapitalo ir (arba) balsavimo teisių dalies įsigijimu, kaip nurodyta šio Įstatymo 24 straipsnio 1 dalyje, ketinančiam įsigyti asmeniui taip pat taikomas reikalavimas pranešti apie kvalifikuotosios įstatinio kapitalo ir (arba) balsavimo teisių dalies įsigijimą ir vertinimas atliekamas šio Įstatymo 25 straipsnio nustatyta tvarka. Tokiu atveju laikotarpis, per kurį priežiūros institucija turi atlikti šio Įstatymo 25 straipsnyje nurodytą vertinimą ir šio Įstatymo 56^3 straipsnyje nurodytą vertinimą, baigiasi tik pasibaigus vėlesniam iš šių dviejų vertinimų laikotarpių.
8. Jeigu ketinamas įsigijimas vykdomas tarp tos pačios finansinės grupės subjektų, kaip nurodyta Reglamento (ES) Nr. 575/2013 113 straipsnio 6 dalyje, arba tarp tos pačios institucinės užtikrinimo sistemos subjektų, kaip nurodyta Reglamento (ES) Nr. 575/2013 113 straipsnio 7 dalyje, nereikalaujama, kad priežiūros institucija atliktų ketinamo įsigijimo vertinimą.
9. Vertinimo laikotarpiu priežiūros institucija prireikus ne vėliau kaip 50-ą vertinimo laikotarpio darbo dieną turi teisę ketinantį įsigyti asmenį raštu prašyti pateikti jau pateiktus dokumentus ir (ar) duomenis, būtinus ketinamo įsigijimo vertinimui atlikti, patikslinančius papildomus dokumentus ir (ar) duomenis. Šiame prašyme nurodoma, kokius papildomus dokumentus ir (ar) duomenis reikia pateikti ketinamo įsigijimo vertinimui užbaigti.
10. Vertinimo laikotarpio trukmės skaičiavimas sustabdomas tą dieną, kurią priežiūros institucija pateikia prašymą dėl patikslinančių papildomų dokumentų ir (ar) duomenų pateikimo, ir atnaujinamas tą dieną, kurią ketinantis įsigyti asmuo pateikia arba raštu atsisako pateikti priežiūros institucijai prašomus pateikti patikslinančius papildomus dokumentus ir (ar) duomenis. Sustabdyti vertinimo laikotarpio trukmės skaičiavimą galima ne ilgiau kaip 20 darbo dienų. Po šio termino priežiūros institucija savo nuožiūra turi teisę vėl pakartotinai prašyti pateikti patikslinančius papildomus dokumentus ir (ar) duomenis ar juos patikslinti, tačiau dėl to vertinimo laikotarpio trukmės skaičiavimas negali būti stabdomas.
11. Priežiūros institucija turi teisę pratęsti šio straipsnio 10 dalyje nurodytą vertinimo laikotarpio trukmės skaičiavimo sustabdymą ne ilgiau kaip iki 30 darbo dienų, jeigu tenkinamos abi šios sąlygos:
1) įsigyjamas subjektas įsteigtas ne Europos Sąjungos valstybėje narėje arba jo veikla reglamentuojama ne Europos Sąjungos valstybės narės teisės;
2) norint atlikti vertinimą, būtina apsikeisti informacija su institucijomis, atsakingomis už ketinančio įsigyti asmens priežiūrą pagal Pinigų plovimo ir teroristų finansavimo prevencijos įstatymą.

### 7951de3af136
Tool says: the reference is older than the law that has this title today.
Details: „12^1 straipsnio 1 dalyje“ → Lietuvos Respublikos įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymas įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymo
Reference: „12^1 straipsnio 1 dalyje“ at 56^2 str. 1 d.
Register: the law that has this title today is in force since 2004-08-11.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymas; būsena – galioja; priimtas 2004-07-15; įsigaliojo 2004-08-11; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2C94E75C224B). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos bankų įstatymas

### c5dcd2e036f3
Tool says: the reference is older than the law that has this title today.
Details: „12^1 straipsnio 1 dalyje“ → Lietuvos Respublikos įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymas įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymo
Reference: „12^1 straipsnio 1 dalyje“ at 56^2 str. 5 d.
Register: the law that has this title today is in force since 2004-08-11.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymas; būsena – galioja; priimtas 2004-07-15; įsigaliojo 2004-08-11; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2C94E75C224B). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos bankų įstatymas

---

## Lietuvos Respublikos akcinių bendrovių įstatymas
Citing article, whole:
55 straipsnis. Obligacijos
1. Bendrovės obligacija yra terminuotas ne nuosavybės vertybinis popierius, pagal kurį bendrovė, išleidžianti obligacijas, tampa obligacijos savininko skolininke ir prisiima įsipareigojimus obligacijos savininko naudai. Šie įsipareigojimai turi būti nurodyti sprendime išleisti obligacijas.
2. Visuotinio akcininkų susirinkimo sprendime išleisti obligacijas turi būti nurodyta obligacijos nominali vertė, metinių palūkanų dydis arba šio dydžio apskaičiavimo tvarka, palūkanų mokėjimo tvarka, fiksuota obligacijos išpirkimo data, nuo kurios obligacijos savininkas įgyja teisę gauti iš bendrovės pinigų sumą, kurią sudaro obligacijos nominali vertė ir metinės palūkanos.
3. Tos pačios emisijos obligacijos jų savininkams suteikia vienodas teises.
4. Sprendimą išleisti obligacijas priima visuotinis akcininkų susirinkimas paprasta balsų dauguma. Įstatuose gali būti numatyta, kad sprendimą išleisti obligacijas priima valdyba (jei valdyba nesudaroma, − bendrovės vadovas). Sprendimas išleisti konvertuojamąsias obligacijas priimamas šio Įstatymo 56 straipsnyje nustatyta tvarka.
5. Obligacijų savininkas turi tokias pat teises kaip ir kiti bendrovės kreditoriai.
6. Tais atvejais, kai taikomas Lietuvos Respublikos akcinių bendrovių ir uždarųjų akcinių bendrovių obligacijų savininkų interesų gynimo įstatymas (toliau – Akcinių bendrovių ir uždarųjų akcinių bendrovių obligacijų savininkų interesų gynimo įstatymas), bendrovė prieš išleisdama obligacijas turi sudaryti sutartį su obligacijų savininkų patikėtiniu. Šiais atvejais obligacijų savininkų interesų gynimą santykiuose su bendrove reguliuoja Akcinių bendrovių ir uždarųjų akcinių bendrovių obligacijų savininkų interesų gynimo įstatymas ir šis Įstatymas.
7. Obligacijos (obligacijų) savininkas (savininkai) turi teisę duoti paprastos rašytinės formos įgaliojimą kitam asmeniui jo (jų) vardu atlikti veiksmus, susijusius su įgaliojimą davusių obligacijos (obligacijų) savininko (savininkų) interesų gynimu santykiuose su bendrove ir su obligacijų savininkų patikėtiniu.
8. Bendrovė ir (ar) tretieji asmenys obligacijų savininkui tiesiogiai ar, kai taikomas Akcinių bendrovių ir uždarųjų akcinių bendrovių obligacijų savininkų interesų gynimo įstatymas, obligacijų savininkų naudai per obligacijų savininkų patikėtinį gali užtikrinti bendrovės prievolių, atsirandančių dėl obligacijų išleidimo, įvykdymą.
9. Jeigu obligacijos savininkas per 3 metus nuo sprendime išleisti obligacijas nurodytos obligacijų išpirkimo datos nepateikia reikalavimo išpirkti obligaciją, obligacijos savininkas praranda šio reikalavimo teisę.
10. Obligacijos yra nematerialios ir fiksuojamos įrašais jų savininkų asmeninėse vertybinių popierių sąskaitose. Obligacijų ir jų apyvartos apskaitai taikomi nematerialioms akcijoms nustatyti reikalavimai.
11. Uždarosios akcinės bendrovės obligacijas, išskyrus konvertuojamąsias obligacijas, gali siūlyti viešai, jei laikomasi šiame straipsnyje nustatytų reikalavimų. Uždarosios akcinės bendrovės konvertuojamųjų obligacijų siūlymui mutatis mutandis taikomos šio Įstatymo 2 straipsnio 4 dalies nuostatos.
12. Viešai siūlyti obligacijas gali uždaroji akcinė bendrovė, kai ji:
1) sudarė sutartį su finansinių priemonių asmeninių sąskaitų tvarkytoju dėl viešai siūlomų vertybinių popierių (obligacijų) sąskaitų tvarkymo;
2) paskelbė vertybinių popierių rinką reglamentuojančių teisės aktų nustatyta tvarka parengtą ir patvirtintą prospektą ar parengė šio Įstatymo 78 straipsnio 2 dalyje nurodytą informacinį dokumentą apie bendrovę ir jos siūlomą obligacijų emisiją arba 2020 m. spalio 7 d. Europos Parlamento ir Tarybos reglamento (ES) 2020/1503 dėl Europos sutelktinio finansavimo paslaugų verslui teikėjų, kuriuo iš dalies keičiamas Reglamentas (ES) 2017/1129 ir Direktyva (ES) 2019/1937, nustatyta tvarka parengė pagrindinės informacijos apie investiciją dokumentą tais atvejais, kai vieną iš šių dokumentų privalu rengti ar skelbti.
13. Neteko galios nuo 2024-07-01
14. Viešai siūlomų obligacijų sąskaitos tvarkomos vertybinių popierių rinką reglamentuojančių teisės aktų nustatyta tvarka.
>>> 15. Vertybinių popierių viešosios apyvartos tarpininko sąvoka šiame Įstatyme yra suprantama taip, kaip ji apibrėžiama Vertybinių popierių įstatyme. Viešo vertybinių popierių siūlymo sąvoka šiame Įstatyme yra suprantama taip, kaip ji apibrėžiama Reglamente (ES) 2017/1129. Obligacijų savininkų patikėtinio sąvoka šiame Įstatyme yra suprantama taip, kaip ji apibrėžiama Akcinių bendrovių ir uždarųjų akcinių bendrovių obligacijų savininkų interesų gynimo įstatyme.

### a570e1d96c89
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „šiame Įstatyme yra suprantama taip“ apibrėžiama pagal  akcinių bendrovių ir uždarųjų akcinių bendrovių obligacijų savininkų , bet tarp ten apibrėžtų sąvokų tokios nerasta
A possible definition in the cited law: ['heading', '4 str.']
Every line of the cited law that uses the term in a defining sentence: 1. Obligacijų savininkų patikėtinis – asmuo, kuris atstovauja obligacijų savininkams, veikia jų naudai ir gina jų interesus palaikydamas ryšius su bendrove ir trečiaisiais asmenimis. | 2. Obligacijų savininkų patikėtinį skiria obligacijų emisiją išleidusios bendrovės vadovas. Obligacijų savininkų patikėtiniu gali būti skiriamas fizinis ar juridinis asmuo, atitinkantis šiame įstatyme nustatytus reikalavimus, taip pat šio straipsnio 5 dalyje nustatytas subjektas. Laikoma, kad juridinis asmuo atitinka šiame įstatyme nustatytus reikalavimus, kai juridinis asmuo raštu bendrovei ir, kai taikoma, obligacijų savininkams yra patvirtinęs, kad obligacijų savininkų patikėtinio – juridinio asmens vadovas, valdymo ir priežiūros organų nariai yra nepriekaištingos reputacijos ir kad šiam as […] | 3. Obligacijų savininkų patikėtinis – fizinis asmuo arba obligacijų savininkų patikėtiniui – juridiniam asmeniui atstovaujantis fizinis asmuo turi atitikti šiuos kvalifikacinius reikalavimus: | 7. Obligacijų savininkų patikėtinis veikia vadovaudamasis šiuo įstatymu ir civiline (paslaugų) sutartimi su bendrove (toliau – sutartis dėl obligacijų savininkų interesų gynimo). Sutartį dėl obligacijų savininkų interesų gynimo bendrovė su obligacijų savininkų patikėtiniu, atitinkančiu šiame įstatyme nustatytus kvalifikacinius reikalavimus, turi sudaryti prieš išleisdama obligacijas. Sutartį dėl obligacijų savininkų interesų gynimo su obligacijų savininkų patikėtiniu sudaro ir ją nutraukia bendrovės vadovas. Santykiai tarp obligacijų savininkų patikėtinio ir bendrovės sutartimi dėl obligacijų  […] | 2) kai auditorius, finansų makleris ar bankroto administratorius netenka teisės teikti atitinkamas paslaugas arba šio straipsnio 5 dalyje nurodyti subjektai netenka teisės verstis analogiška nurodytai šiame įstatyme obligacijų savininkų patikėtinio paslaugų teikimo veikla, arba obligacijų savininkų patikėtinis – juridinis asmuo įgyja bankrutuojančio ar likviduojamo juridinio asmens teisinį statusą; | 9. Informacija apie obligacijų savininkų patikėtinį ir sutarties dėl obligacijų savininkų interesų gynimo su juo sudarymą paskelbiama bendrovės interneto svetainėje ne vėliau kaip kitą darbo dieną po šios sutarties sudarymo dienos, o jei bendrovė jos neturi, – ne vėliau kaip per 3 darbo dienas po šios sutarties sudarymo dienos Juridinių asmenų registro tvarkytojo leidžiamame elektroniniame leidinyje viešiems pranešimams skelbti.“
Adopted / register number of the citing law: Lietuvos Respublikos akcinių bendrovių įstatymas

---

## Lietuvos Respublikos dizaino įstatymas
Citing article, whole:
21 straipsnis. Dizaino įregistravimas
1. Nustatęs, kad nėra šio Įstatymo 9 straipsnyje numatytų atsisakymo registruoti dizainą pagrindų, ar kai šio Įstatymo 20 straipsnio nustatyta tvarka apeliacija patenkinama, Valstybinis patentų biuras priima sprendimą dizainą įregistruoti ir ne vėliau kaip per 10 dienų nuo sprendimo priėmimo dienos išsiunčia pareiškėjui ar jo atstovui šį sprendimą ir nurodymą sumokėti už dizaino įregistravimą, paskelbimą ir registracijos liudijimo išdavimą nustatytą mokestį.
2. Pareiškėjui ar jo atstovui sumokėjus nustatytą mokestį, dizainas įrašomas į Lietuvos Respublikos dizaino registrą. Duomenys apie dizaino įrašymą skelbiami Valstybinio patentų biuro oficialiame biuletenyje.
3. Dizainas įregistruojamas ir skelbiamas ne anksčiau kaip po 6 mėnesių nuo paraiškos padavimo datos. Pareiškėjo ar jo atstovo prašymu dizainas gali būti įregistruotas ir paskelbtas dar nepraėjus šiam terminui.
4. Neteko galios nuo 2004-04-30
4. Pareiškėjo ar jo atstovo prašymu duomenų apie dizaino įrašymą į Lietuvos Respublikos dizaino registrą paskelbimas Valstybinio patentų biuro oficialiame biuletenyje gali būti atidėtas iki 30 mėnesių nuo paraiškos padavimo arba, jei prašoma suteikti prioriteto datą, nuo prioriteto datos.
5. Neteko galios nuo 2004-04-30
6. Neteko galios nuo 2004-04-30

### 74644175550e
Tool says: two units in force carry the same number.
Details: level: part; number(s) printed twice: ['4']
Adopted / register number of the citing law: Lietuvos Respublikos dizaino įstatymas

---

## Lietuvos Respublikos įstatymas dėl dalinės amnestijos akto
Citing article, whole:
3 straipsnis. Paskirtos laisvės atėmimo bausmės sumažinimas vyrams, nuteistiems už neatsargius nusikaltimus ar nesunkius tyčinius nusikaltimus
1. Pusiau sumažinama paskirta laisvės atėmimo bausmė vyrams, nuteistiems laisvės atėmimu iki 5 metų imtinai už nusikaltimų padarymą dėl neatsargumo.
2. Vienu trečdaliu sumažinama paskirta laisvės atėmimo bausmė vyrams, nuteistiems laisvės atėmimu iki 7 metų imtinai už nusikaltimų padarymą dėl neatsargumo.
>>> 3. Vienu ketvirtadaliu sumažinama paskirta laisvės atėmimo bausmė vyrams, nuteistiems pirmą kartą laisvės atėmimo bausme iki 3 metų imtinai už tyčinių nesunkių nusikaltimų padarymą (nusikaltimų, kurie jų padarymo metu nebuvo įtraukti į Baudžiamojo kodekso [[8^1 straipsnį]]).

### fcd3850f920c
Tool says: the reference is older than the law that has this title today.
Details: „8^1 straipsnį“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „8^1 straipsnį“ at 3 str. 3 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl dalinės amnestijos akto

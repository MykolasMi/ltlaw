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

## Lietuvos Respublikos socialinio draudimo pensijų įstatymas
Citing article, whole:
12 straipsnis. Apskaitos vienetų sumos apskaičiavimas
1. Apskaitos vienetų skaičius, asmens įgytas per kalendorinius metus ar per kalendorinių metų dalį (pensijos skyrimo metais – iki pensijos skyrimo mėnesio), nustatomas padalijus asmens sumokėtų ir (ar) už jį priskaičiuotų pensijų socialinio draudimo įmokų sumą (iki 2018 m. gruodžio 31 d. – neįskaitant kaupiamosios pensijų įmokų dalies sumos, išskyrus šio įstatymo numatytus atvejus) iš pensijų socialinio draudimo įmokų sumos, kurią per tuos kalendorinius metus pagal teisės aktų nustatytą pensijų socialinio draudimo įmokų tarifą apdraustasis ir jo draudėjas privalo sumokėti nuo vidutinio šalies darbo užmokesčio, taikomo apdraustųjų asmenų atitinkamų metų valstybinio socialinio draudimo įmokų bazei skaičiuoti (toliau – vidutinis darbo užmokestis). Tais atvejais, kai pagal Lietuvos Respublikos tarptautinių sutarčių nuostatas ar Europos Sąjungos socialinės apsaugos sistemų koordinavimo reglamentų nuostatas pensija Lietuvoje turi būti skiriama pagal kitoje valstybėje įgytą stažą, laikoma, kad asmuo per kalendorinius metus įgijo vieną apskaitos vienetą, o už kalendorinių metų dalį – proporcingai mažesnę apskaitos vieneto dalį.
2. Jeigu asmuo kalendoriniais metais gavo socialinio draudimo išmokas, nurodytas šio įstatymo 10 straipsnio 3 dalyje, laikoma, kad nuo šių išmokų buvo skaičiuojamos pensijų socialinio draudimo įmokos pagal pensijų socialinio draudimo įmokų tarifą (iki 2018 m. gruodžio 31 d. įskaitant kaupiamosios pensijų įmokos dalį). Įmokų sumai apskaičiuoti taikoma šio įstatymo 10 straipsnio 3 dalyje nurodytų socialinio draudimo išmokų, apskaičiuotų už laikotarpį nuo 2019 m. sausio 1 d., suma didinama 1,289 karto. Šioje dalyje nustatyta tvarka apskaičiuota įmokų suma sudedama su šio straipsnio 1 dalyje nurodyta įmokų suma, pagal kurią nustatomas įgytas apskaitos vienetų skaičius.
3. Jeigu iki 2018 m. gruodžio 31 d. pensijų kaupime dalyvavęs ir pensijos išmokos sutarties nesudaręs ar išmokos iš pensijų kaupimo bendrovės negavęs asmuo Lietuvos Respublikos pensijų kaupimo įstatymo pakeitimo įstatymo 2 straipsnyje nustatyta tvarka nutraukia dalyvavimą pensijų kaupime, jo pensijų sąskaitoje sukauptos lėšos pervedamos į Valstybinio socialinio draudimo fondo biudžetą ir įskaitomos kaip Valstybinio socialinio draudimo fondo biudžeto gautos asmens pensijų socialinio draudimo įmokos individualiajai pensijos daliai. Dalyvavimą pensijų kaupime nutraukusio asmens iki 2017 m. gruodžio 31 d. įgytų apskaitos vienetų skaičius apskaičiuojamas šio įstatymo nustatyta tvarka kaip pensijų kaupime nedalyvavusiam asmeniui. Nuo 2018 m. sausio 1 d. iki 2018 m. gruodžio 31 d. asmens įgytų apskaitos vienetų skaičius apskaičiuojamas šio straipsnio 1 dalyje nustatyta tvarka įskaitant šiuo laikotarpiu į pensijų fondą pervestą kaupiamosios pensijų įmokos sumą. Pervedamų lėšų suma (įskaitant dalyvio lėšomis sumokėtas pensijų įmokas, jei dalyvis jas mokėjo, ir už dalyvį iš valstybės biudžeto sumokėtas įmokas), viršijanti iš Valstybinio socialinio draudimo fondo biudžeto už asmenį pervestų kaupiamųjų pensijos įmokų sumą, įskaitoma kaip pervedimo metais Valstybinio socialinio draudimo fondo biudžeto gautos asmens pensijų socialinio draudimo įmokos individualiajai pensijos daliai. Už šią sumą apskaitos vienetai apskaičiuojami šio straipsnio 1 dalyje nustatyta tvarka, netaikant 5 apskaitos vienetų per metus apribojimo.
>>> 3^1. Jeigu iki 2025 m. gruodžio 31 d. pensijų kaupime dalyvauti pradėjęs ir pensijų išmokos sutarties nesudaręs ar pensijų išmokos negavęs asmuo Lietuvos Respublikos pensijų kaupimo įstatymo Nr. IX-1691 [[1, 3, 4, 5, 6, 7, 8, 10, 12, 13, 15, 22, 24, 28, 29, 30, 33, 35^1, 35^2, 35^7, 35^8, 35^9, 35^10, 36, 37, 40 straipsnių]], V skyriaus pavadinimo pakeitimo, Įstatymo papildymo 29^1 straipsniu ir 6 straipsnio bei Įstatymo priedo pripažinimo netekusiais galios įstatymo 32 straipsnio 3 dalyje nustatyta tvarka nutraukia dalyvavimą pensijų kaupime, jo pensijų sąskaitoje sukauptų lėšų sumos dalis, susidariusi iš Valstybinio socialinio draudimo fondo biudžeto ir valstybės biudžeto už dalyvį sumokėtų įmokų, pervedama į Valstybinio socialinio draudimo fondo biudžetą ir įskaitoma kaip prašymo nutraukti pensijų kaupimą pateikimo pensijų kaupimo bendrovei metais Valstybinio socialinio draudimo fondo biudžeto gautos asmens pensijų socialinio draudimo įmokos individualiajai pensijos daliai. Už šią sumą apskaitos vienetai apskaičiuojami šio straipsnio 1 dalyje nustatyta tvarka, netaikant 5 apskaitos vienetų per metus apribojimo.
4. Apskaitos vienetai sumuojami už visus metus, kai asmuo buvo draustas pensijų socialiniu draudimu ar gavo šio įstatymo 10 straipsnio 3 dalyje nurodytas išmokas.

Cited law (Lietuvos Respublikos pensijų kaupimo įstatymas), 6 straipsnis today:
6 straipsnis. Neteko galios nuo 2026-01-01
¶1 Straipsnio naikinimas:

### e2f70e2e2f4c
Tool says: the cited place of another law has been repealed.
Details: „1, 3, 4, 5, 6, 7, 8, 10, 12, 13, 15, 22, 24, 28, 29, 30, 33, 35^1, 35^2, 35^7, 35^8, 35^9, 35^10, 36, 37, 40 straipsnių“ → Lietuvos Respublikos pensijų kaupimo įstatymas 6
Reference: „1, 3, 4, 5, 6, 7, 8, 10, 12, 13, 15, 22, 24, 28, 29, 30, 33, 35^1, 35^2, 35^7, 35^8, 35^9, 35^10, 36, 37, 40 straipsnių“ at 12 str. 3^1 d.
The official page marks 6 as repealed from 2026-01-01.
Adopted / register number of the citing law: Lietuvos Respublikos socialinio draudimo pensijų įstatymas

---

## Lietuvos Respublikos vartojimo kredito įstatymas
Citing article, whole:
51 straipsnis. Reikalavimai tarpusavio skolinimo platformos operatoriui
1. Tarpusavio skolinimo platformos operatoriui mutatis mutandis taikomos šio įstatymo nuostatos, kurios taikomos vartojimo kredito davėjui, išskyrus šio įstatymo 39 ir 40 straipsnių nuostatas.
2. Tarpusavio skolinimo platformos operatoriaus vadovui ir dalyviui mutatis mutandis taikomos šio įstatymo 41 straipsnio nuostatos, taikomos vartojimo kredito davėjo vadovui ir dalyviui.
3. Kiti įstatymai, reglamentuojantys finansinių paslaugų teikimą ir finansų įstaigų veiklą, jeigu tarpusavio skolinimo platformos operatorius yra finansų įstaiga, tarpusavio skolinimo platformos operatoriui, taip pat atitinkamos teisinės formos, kurios pagrindu tarpusavio skolinimo platformos operatorius veikia, asmeniui taikomi tiek, kiek šis įstatymas nenustato kitaip.
>>> 4. Ne mažiau kaip 50 procentų tarpusavio skolinimo platformos operatoriui paskolos davėjo ir (arba) vartojimo kredito gavėjo mokamo atlygio turi būti mokama išdėstant šiuos mokėjimus proporcingai iki vartojimo kredito sutarties galiojimo laikotarpio pabaigos. Šios dalies nuostatos netaikomos šio straipsnio [[5 dalyje]] nurodytu atveju.
5. Šio straipsnio 4 dalyje nustatytas reikalavimas dėl atlygio mokėjimo netaikomas, kai tarpusavio skolinimo platformos operatorius kiekvienam vartojimo kredito gavėjui suteikia ne mažiau kaip 12 procentų bendros vartojimo kredito sumos ir užtikrina, kad per visą vartojimo kredito sutarties galiojimo laikotarpį tarpusavio skolinimo platformos operatoriaus pagal konkrečią vartojimo kredito sutartį vartojimo kredito gavėjui suteikta bendros vartojimo kredito sumos dalis sudarys ne mažiau kaip 12 procentų negrąžintos bendros vartojimo kredito sumos.
6. Jeigu vartojimo kredito gavėjas bankrutuoja, vartojimo kredito gavėjui dalį vartojimo kredito sumos suteikusio tarpusavio skolinimo platformos operatoriaus, kaip kreditoriaus, reikalavimai vartojimo kredito gavėjui tenkinami, kai visiškai patenkinami paskolos davėjų reikalavimai.

### 8c7dfd9e2d23
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 51 str. 4 d. siunčia į 51 str. 5 d., o 51 str. 5 d. ( vartojimo kredito įstatymas) siunčia atgal į 51 str. 4 d.
Reference: „5 dalyje“ at 51 str. 4 d.
The other provision (51 str. 5 d.): Šio straipsnio 4 dalyje nustatytas reikalavimas dėl atlygio mokėjimo netaikomas, kai tarpusavio skolinimo platformos operatorius kiekvienam vartojimo kredito gavėjui suteikia ne mažiau kaip 12 procentų bendros vartojimo kredito sumos ir užtikrina, kad per visą vartojimo kredito sutarties galiojimo laikotarpį tarpusavio skolinimo platformos operatoriaus pagal konkrečią vartojimo kredito sutartį vartojimo kredito gavėjui suteikta bendros vartojimo kredito sumos dalis sudarys ne mažiau kaip 12 proc
Adopted / register number of the citing law: Lietuvos Respublikos vartojimo kredito įstatymas

---

## Lietuvos Respublikos atliekų tvarkymo įstatymo įgyvendinimo įstatymas
Citing article, whole:
2 straipsnis. Pasiūlymas Vyriausybei
>>> ¶1 Vyriausybė iki 1998 m. lapkričio 1 d. parengia ir pateikia Seimui Mokesčių už aplinkos teršimą įstatymo papildymo įstatymo projektą, nustatantį medžiagų ir gaminių, tarp jų taros ir pakuotės, dėl kurių naudojimo susidaro atliekos, apmokestinimą, ir Vyriausybės nutarimo projektą, nustatantį medžiagų ir gaminių, tarp jų taros ir pakuotės, dėl kurių naudojimo susidaro atliekos, mokesčių tarifus bei Valstybinio atliekų tvarkymo fondo įstatymo projektą.
¶2 Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
¶3 RESPUBLIKOS PREZIDENTAS VALDAS ADAMKUS
¶4 ______________

### 5a2999a5d52a
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2000-01-01: Lietuvos Respublikos mokesčių už aplinkos teršimą įstatymas
Register: the cited law is not in force since 2000-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos mokesčių už aplinkos teršimą įstatymas; būsena – negalioja; priimtas 1991-04-02; įsigaliojo 1991-07-01; nebegalioja nuo 2000-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.897569AA8270). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos atliekų tvarkymo įstatymo įgyvendinimo įstatymas

---

## Lietuvos Respublikos įstatymas dėl darbuotojų dalyvavimo priimant sprendimus Europos bendrovėse
Citing article, whole:
3 straipsnis. Pagrindinės šio įstatymo sąvokos
1. Centrinė vadovybė – kompetentingas Europos bendrovės valdymo arba administravimo organas.
2. Dalyvavimas – darbuotojų atstovų įtaka bendrovės valdymui, kuri įgyvendinama per teisę rinkti, skirti bendrovės priežiūros ar administravimo organo narius, siūlyti juos skirti ir (ar) nepritarti jų paskyrimui.
>>> 3. Darbuotojų atstovai – Europos bendrovės, steigime dalyvaujančios bendrovės arba susijusios kontroliuojamosios bendrovės ar susijusio padalinio darbuotojų atstovai; Lietuvos Respublikoje buveinę turinčios bendrovės ar padalinio, veikiančio Lietuvos Respublikoje, darbuotojų atstovai – kaip reglamentuota Lietuvos Respublikos darbo kodekso [[19 straipsnyje]]. Kitoje valstybėje narėje buveinę turinčių bendrovių, taip pat kitoje valstybėje narėje veikiančių padalinių darbuotojų atstovai – kaip jie apibūdinti pagal tų valstybių narių teisės aktus ir (ar) nusistovėjusią tvarką. Tam tikrais atvejais darbuotojų atstovu laikomas ir šio įstatymo nustatyta tvarka sudaryta Europos bendrovės darbo taryba, Europos bendrovės darbo tarybos komitetas ar specialusis derybų komitetas.
4. Darbuotojų dalyvavimas priimant sprendimus – bet koks būdas, įskaitant informavimą, konsultavimą ir dalyvavimą, kuriuo darbuotojų atstovai gali paveikti bendrovėje priimamus sprendimus.
5. Europos bendrovė – pagal 2001 m. spalio 8 d. Tarybos Reglamentą (EB) Nr. 2157/2001 dėl Europos bendrovės statuto įsteigtas juridinis asmuo.
6. Europos bendrovės darbo taryba – šio įstatymo nustatyta tvarka sudarytas darbuotojams atstovaujantis organas, per kurį įgyvendinama Europos bendrovės, jos kontroliuojamųjų bendrovių ar padalinių darbuotojų teisė į informavimą, konsultavimą ir į dalyvavimą. Pagal šį įstatymą Europos bendrovės darbo taryba laikomas kitos valstybės narės teisės aktais remiantis įsteigtas atstovaujamasis organas, per kurį įgyvendinama kitoje valstybėje narėje įsteigtos Europos bendrovės, jos kontroliuojamųjų bendrovių ar padalinių darbuotojų teisė į informavimą, konsultavimą ir dalyvavimą.
7. Informavimas – informacijos (duomenų) perdavimas klausimais, susijusiais su pačia Europos bendrove ir kuria nors iš jos kontroliuojamųjų bendrovių, susijusių padalinių ar įmonių, esančių kitoje valstybėje narėje, arba klausimais, kurie viršija sprendimus priimančių organų įgaliojimus vienoje valstybėje narėje Europos bendrovės darbo tarybai, Europos bendrovės darbo tarybos komitetui ir (ar) darbuotojų atstovams, siekiant supažindinti juos su reikalo esme.
8. Kito lygmens vadovybė – Europos bendrovės kontroliuojamosios bendrovės valdymo ar administravimo organas arba Europos bendrovės padalinio ar Europos bendrovės kontroliuojamosios bendrovės padalinio vadovas.
9. Kompetentingas steigime dalyvaujančių bendrovių organas – steigime dalyvaujančių bendrovių valdymo ar administravimo organų jų susitarimu sudarytas organas deryboms su specialiuoju derybų komitetu dėl darbuotojų dalyvavimo priimant sprendimus.
10. Konsultavimas – pasikeitimas nuomonėmis ir dialogo tarp Europos bendrovės darbo tarybos, Europos bendrovės darbo tarybos komiteto ir (ar) darbuotojų atstovų ir centrinės vadovybės ar kito lygmens vadovybės užmezgimas bei plėtojimas.
11. Kontroliuojamoji bendrovė – juridinis asmuo, kuriam kita bendrovė gali daryti lemiamą įtaką, kaip tai apibrėžta Lietuvos Respublikos Europos darbo tarybų įstatymo 4 straipsnyje.
12. Specialusis derybų komitetas – pagal šio įstatymo nuostatas sudarytas organas deryboms su kompetentingu steigime dalyvaujančių bendrovių organu dėl darbuotojų dalyvavimo priimant sprendimus Europos bendrovėje.
13. Steigime dalyvaujanti bendrovė – bendrovė, tiesiogiai dalyvaujanti Europos bendrovės steigime.
14. Susijusi kontroliuojamoji bendrovė ar susijęs padalinys – steigime dalyvaujančios bendrovės kontroliuojamoji bendrovė arba padalinys, kurie taps steigiamos Europos bendrovės kontroliuojamąja bendrove ar padaliniu.
15. Valstybė narė – Europos Sąjungos valstybė narė, taip pat Europos ekonominei erdvei priklausanti valstybė.
ANTRASIS SKIRSNIS
DARBUOTOJŲ DALYVAVIMO PRIIMANT SPRENDIMUS EUROPOS BENDROVĖJE PAGRINDAI

### c7f5947e3665
Tool says: the reference is older than the law that has this title today.
Details: „19 straipsnyje“ → Lietuvos Respublikos darbo kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas darbo kodekso
Reference: „19 straipsnyje“ at 3 str. 3 d.
Register: the law that has this title today is in force since 2017-07-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos darbo kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas; būsena – galioja; priimtas 2016-09-14; įsigaliojo 2017-07-01; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/f6d686707e7011e6b969d7ae07280e89). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl darbuotojų dalyvavimo priimant sprendimus Europos bendrovėse

---

## Lietuvos Respublikos garantijų darbuotojams jų darbdaviui tapus nemokiam ir ilgalaikio darbo išmokų įstatymas
Citing article, whole:
22 straipsnis. Įstatymo įsigaliojimas
1. Šis įstatymas, išskyrus 2 straipsnio 3 dalį, 5 straipsnio 5 dalį, 6 straipsnio 1 dalies 3 punktą, III skyrių, 19 straipsnio 4 ir 11 punktus, 24 straipsnio 1 dalį, taip pat 1 straipsnio 1 dalį, 2 straipsnio 1 ir 7 dalis, 17 straipsnio 2 dalį, 19 straipsnio 5, 8, 10, 12, 14 ir 15 punktus, 20 straipsnio 4 dalį, 21 straipsnį ta apimtimi, kuria nustatomas Ilgalaikio darbo išmokų fondo, įmokų į jį ir išmokų iš jo administravimas, įsigalioja 2017 m. sausio 1 d.
>>> 2. Šio įstatymo 2 straipsnio 3 dalis, 5 straipsnio 5 dalis, [[6 straipsnio 1 dalies 3 punktas]], III skyrius, 19 straipsnio 4 ir 11 punktai, taip pat 1 straipsnio 1 dalis, 2 straipsnio 1 ir 7 dalys, 17 straipsnio 2 dalis, 19 straipsnio 5, 8, 10, 12, 14 ir 15 punktai, 20 straipsnio 4 dalis, 21 straipsnis ta apimtimi, kuria nustatomas Ilgalaikio darbo išmokų fondo, įmokų į jį ir išmokų iš jo administravimas, įsigalioja 2017 m. liepos 1 d.

Cited law (Lietuvos Respublikos garantijų darbuotojams jų darbdaviui tapus nemokiam ir ilgalaikio darbo išmokų įstatymas), 6 straipsnis today:
6 straipsnis. Neteko galios nuo 2023-07-02
¶1 Straipsnio naikinimas:

### 2400d83f26d5
Tool says: the cited place of the same law has been repealed.
Details: „6 straipsnio 1 dalies 3 punktas“ → Lietuvos Respublikos garantijų darbuotojams jų darbdaviui tapus nemokiam ir ilgalaikio darbo išmokų įstatymas 6
Reference: „6 straipsnio 1 dalies 3 punktas“ at 22 str. 2 d.
The official page marks 6 as repealed from 2023-07-02.
Article 2 of the same law, named earlier in the sentence:
2 straipsnis. Pagrindinės šio įstatymo sąvokos
1. Administratorius – Valstybinio socialinio draudimo fondo valdyba prie Socialinės apsaugos ir darbo ministerijos ir kitos Valstybinio socialinio draudimo fondo administravimo įstaigos, vykdančios Garantinio fondo ir Ilgalaikio darbo išmokų fondo administravimą.
2. Neteko galios 2020-01-01.
3. Ilgalaikio darbo išmoka – ilgalaikio darbo pasibaigimo atveju suteikiama papildoma finansinė garantija atleistam darbuotojui.
4. Įmokos – darbdavių mokamos šiame įstatyme nustatytos įmokos.
5. Įmokų administratorius – Valstybinio socialinio draudimo fondo valdyba prie Socialinės apsaugos ir darbo ministerijos ir kitos Valstybinio socialinio draudimo fondo administravimo įstaigos.
6. Įmokų mokėtojas – darbdavys, mokantis šiame įstatyme nustatytas įmokas.
6^1. Neteko galios nuo 2025-01-01
7. Taryba – Garantinio fondo ir Ilgalaikio darbo išmokų fondo priežiūros organas, sudarytas iš darbdavių organizacijų, profesinių sąjungų organizacijų ir Lietuvos Respublikos Vyriausybės (toliau – Vyriausybė) atstovų.
8. Kitos šiame įstatyme vartojamos sąvokos suprantamos taip, kaip apibrėžiamos Lietuvos Respublikos valstybinio socialinio draudimo įstatyme, Lietuvos Respublikos juridinių asmenų nemokumo įstatyme ir Lietuvos Respublikos fizinių asmenų bankroto įstatyme.
II SKYRIUS
GARANTIJOS DARBUOTOJAMS JŲ DARBDAVIUI TAPUS NEMOKIAM AR VYRIAUSYBĖS PASKELBTOS EKSTREMALIOSIOS SITUACIJOS AR KARANTINO ATVEJU
Pakeistas skyriaus pavadinimas:
Adopted / register number of the citing law: Lietuvos Respublikos garantijų darbuotojams jų darbdaviui tapus nemokiam ir ilgalaikio darbo išmokų įstatymas

---

## Lietuvos Respublikos garantijų darbuotojams jų darbdaviui tapus nemokiam ir ilgalaikio darbo išmokų įstatymas
Citing article, whole:
23 straipsnis. Įstatymo pripažinimas netekusiu galios
>>> ¶1 Įsigaliojus šiam įstatymui, netenka galios Lietuvos Respublikos garantinio fondo įstatymas Nr. VIII-1926 su visais pakeitimais ir papildymais.

### 33c5d3210b2c
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2017-01-01: Lietuvos Respublikos garantinio fondo įstatymas
Register: the cited law is not in force since 2017-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos garantinio fondo įstatymas; būsena – negalioja; priimtas 2000-09-12; įsigaliojo 2000-10-01; nebegalioja nuo 2017-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.1C05F0250868). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos garantijų darbuotojams jų darbdaviui tapus nemokiam ir ilgalaikio darbo išmokų įstatymas

---

## Lietuvos Respublikos juridinių asmenų nemokumo įstatymas
Citing article, whole:
159 straipsnis. Pereinamosios nuostatos dėl nemokumo administratoriaus
>>> 1. Asmenys, turintys teisę teikti tik įmonių bankroto administravimo paslaugas pagal Įmonių bankroto įstatymą arba tik įmonių restruktūrizavimo paslaugas pagal Įmonių restruktūrizavimo įstatymą, nuo 2022 m. sausio 1 d. neturi teisės būti paskirti nemokumo administratoriais.
>>> 2. Asmenys, turintys teisę teikti tik įmonių bankroto administravimo paslaugas pagal Įmonių bankroto įstatymą, galės būti paskirti administruoti tik juridinio asmens bankroto procesą, o asmenys, turintys teisę teikti tik įmonių restruktūrizavimo paslaugas pagal Įmonių restruktūrizavimo įstatymą, galės būti paskirti administruoti tik juridinio asmens restruktūrizavimo procesą 2 metus nuo 2020 m. sausio 1 d.
>>> 3. Asmenys, turintys teisę teikti tik įmonių bankroto administravimo paslaugas pagal Įmonių bankroto įstatymą arba tik įmonių restruktūrizavimo paslaugas pagal Įmonių restruktūrizavimo įstatymą, tęsia juridinių asmenų nemokumo procesų, kurių administratoriais jie yra paskirti iki 2019 m. gruodžio 31 d., administravimą iki teismo nutarties nutraukti juridinio asmens nemokumo bylą arba teismo sprendimo dėl juridinio asmens pabaigos ar juridinio asmens restruktūrizavimo pabaigos įsiteisėjimo dienos, bet ne ilgiau kaip iki 2021 m. gruodžio 31 d.
4. Nepriekaištingos reputacijos reikalavimas fiziniam asmeniui, nustatytas šio įstatymo 120 straipsnio 1 dalies 5 punkte, taikomas, kai teisė juridiniam asmeniui administruoti nemokumo procesus panaikinama po 2020 m. sausio 1 d.
5. Reikalavimas nemokumo administratoriui fiziniam asmeniui verstis viena iš šiame įstatyme nustatytų veiklos formų taikomas administruojant nemokumo procesus, kurių administratoriumi jis yra paskirtas nuo 2020 m. sausio 1 d.

### 7a33994c0ccd
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2020-01-01: Lietuvos Respublikos įmonių restruktūrizavimo įstatymas
Register: the cited law is not in force since 2020-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įmonių restruktūrizavimo įstatymas; būsena – negalioja; priimtas 2001-03-20; įsigaliojo 2001-07-01; nebegalioja nuo 2020-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.C69847B389DF). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos juridinių asmenų nemokumo įstatymas

### c3985c9bca21
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2020-01-01: Lietuvos Respublikos įmonių restruktūrizavimo įstatymas
Register: the cited law is not in force since 2020-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įmonių restruktūrizavimo įstatymas; būsena – negalioja; priimtas 2001-03-20; įsigaliojo 2001-07-01; nebegalioja nuo 2020-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.C69847B389DF). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos juridinių asmenų nemokumo įstatymas

### e6757dc8dbda
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2020-01-01: Lietuvos Respublikos įmonių restruktūrizavimo įstatymas
Register: the cited law is not in force since 2020-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įmonių restruktūrizavimo įstatymas; būsena – negalioja; priimtas 2001-03-20; įsigaliojo 2001-07-01; nebegalioja nuo 2020-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.C69847B389DF). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos juridinių asmenų nemokumo įstatymas

---

## Lietuvos Respublikos įstatymas dėl dalinės amnestijos akto
Citing article, whole:
1 straipsnis. Atleidimas nuo neatliktos laisvės atėmimo bausmės dalies
1. Nuo neatliktos laisvės atėmimo bausmės dalies atleidžiamos nėščios moterys ir moterys, auginančios vaikus pataisos darbų įstaigos kūdikių namuose.
2. Nuo neatliktos laisvės atėmimo bausmės dalies atleidžiamos moterys, vyresni kaip 65 metų vyrai, I ir II grupių invalidai, nepilnamečiai:
>>> 1) atlikę tris ketvirtadalius bausmės, jei bausmė buvo paskirta už nesunkaus nusikaltimo padarymą (nusikaltimo, kuris jo padarymo metu nebuvo įtrauktas į Baudžiamojo kodekso [[8^1 straipsnį]]);
>>> 2) atlikę keturis penktadalius bausmės, jei bausmė buvo paskirta už sunkaus nusikaltimo padarymą (nusikaltimo, kuris jo padarymo metu buvo įtrauktas į Baudžiamojo kodekso [[8^1 straipsnį]]).

### 4687a208c314
Tool says: the reference is older than the law that has this title today.
Details: „8^1 straipsnį“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „8^1 straipsnį“ at 1 str. 2 d. 1 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl dalinės amnestijos akto

### 5131b6c9458d
Tool says: the reference is older than the law that has this title today.
Details: „8^1 straipsnį“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „8^1 straipsnį“ at 1 str. 2 d. 2 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl dalinės amnestijos akto

---

## Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį
Citing article, whole:
8 straipsnis. Nusikaltimai, už kuriuos nuteistiems asmenims amnestija netaikoma
>>> ¶1 Amnestija netaikoma asmenims, nuteistiems už: genocidą pagal Įstatymą „Dėl atsakomybės už Lietuvos gyventojų genocidą“ (nuteistiems iki Baudžiamojo kodekso 71 straipsnio įsigaliojimo), itin pavojingus valstybinius nusikaltimus (Baudžiamojo kodekso 62–71 straipsniai); banditizmą (Baudžiamojo kodekso 75 straipsnis); masines riaušes (Baudžiamojo kodekso 78 straipsnis); neteisėto užsieniečių gabenimo per Lietuvos Respublikos valstybės sieną arba neteisėtai valstybės sieną perėjusių užsieniečių slėpimo ar gabenimo Lietuvos Respublikoje organizavimą (Baudžiamojo kodekso 82^1 straipsnio 3 dalis); susisiekimo kelių ir transporto priemonių sugadinimą (Baudžiamojo kodekso 85 straipsnio 2 ir 3 dalys); tyčinį nužudymą (Baudžiamojo kodekso 104 straipsnis); tyčinį nužudymą sunkinančiomis aplinkybėmis (Baudžiamojo kodekso 105 straipsnis); išžaginimą (Baudžiamojo kodekso 118 straipsnio 2 ir 4 dalys); įkaitų paėmimą (Baudžiamojo kodekso 131^1 straipsnio 2 dalis); prekybą žmonėmis (Baudžiamojo kodekso [[131^3 straipsnis]]); kėsinimąsi į policininko ar policijos rėmėjo gyvybę (Baudžiamojo kodekso 203^1 straipsnis); nusikalstamą susivienijimą (Baudžiamojo kodekso 227^1 straipsnio 2 dalis); teroro aktą (Baudžiamojo kodekso 227^3 straipsnis); neteisėtą stipriai veikiančių ar nuodingųjų medžiagų gaminimą arba realizavimą (Baudžiamojo kodekso 232 straipsnio 2 dalis); neteisėtą psichotropinių ar narkotinių medžiagų gaminimą, įsigijimą, laikymą, gabenimą, siuntimą, pardavimą ar kitokį platinimą (Baudžiamojo kodekso 232^1 straipsnio 4 ir 5 dalys); psichotropinių ar narkotinių medžiagų grobimą (Baudžiamojo kodekso 232^2 straipsnio 2 ir 3 dalys); lenkimą vartoti psichotropines ar narkotines medžiagas (Baudžiamojo kodekso 232^5 straipsnio 2 ir 3 dalys); radioaktyviųjų medžiagų grobimą (Baudžiamojo kodekso 234^2 straipsnis); nusikalstamų grupių ginklavimą (Baudžiamojo kodekso 234^4 straipsnis); orlaivio nuvarymą (Baudžiamojo kodekso 249^2 straipsnis); plėšimą (Baudžiamojo kodekso 272 straipsnio 2 ir 3 dalys); turto prievartavimą (Baudžiamojo kodekso 273 straipsnio 3 dalis); kyšio priėmimą (Baudžiamojo kodekso 282 straipsnio 3 dalis); kontrabandą (Baudžiamojo kodekso 312 straipsnio 3 dalis); karo nusikaltimus (Baudžiamojo kodekso 333–339 straipsniai).

### cef0641b0639
Tool says: the reference is older than the law that has this title today.
Details: „131^3 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas 131^3
Reference: „131^3 straipsnis“ at 8 str. 1 d.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį

---

## Lietuvos Respublikos garantijų darbuotojams jų darbdaviui tapus nemokiam ir ilgalaikio darbo išmokų įstatymas
Citing article, whole:
24 straipsnis. Įstatymo įgyvendinimas
1. Vyriausybė iki 2016 m. gruodžio 31 d. priima teisės aktus, susijusius su šio įstatymo nuostatų, reglamentuojančių Garantinio fondo, įmokų į jį ir išmokų iš jo administravimą, įgyvendinimu, o iki 2017 m. birželio 30 d. – teisės aktus, susijusius su šio įstatymo nuostatų, reglamentuojančių Ilgalaikio darbo išmokų fondo, įmokų į jį ir išmokų iš jo administravimą, įgyvendinimu.
2. Išmokos iš Garantinio fondo pagal paraiškas, pateiktas iki 2016 m. gruodžio 31 d., dėl kurių iki 2016 m. gruodžio 31 d. nėra priimti sprendimai dėl išmokų iš Garantinio fondo skyrimo, skiriamos ir mokamos laikantis nuo 2017 m. sausio 1 d. galiojančių teisės aktų nustatytos tvarkos, paraiškų nagrinėjimo terminą pradedant skaičiuoti nuo šių paraiškų perdavimo administratoriui dienos.
>>> 3. Garantinio fondo lėšos laikotarpiu nuo 2017 m. sausio 1 d. iki 2017 m. birželio 30 d. taip pat naudojamos iki paraiškos skirti lėšų iš Garantinio fondo pateikimo administratoriui dienos darbuotojams neišmokėtoms išeitinėms išmokoms, numatytoms Lietuvos Respublikos darbo kodekso 140 straipsnyje, [[300 straipsnio 4 dalyje]], Lietuvos Respublikos įmonių bankroto įstatymo 19 straipsnio 2 dalyje, neviršijančioms dviejų minimaliųjų mėnesinių algų sumos.
4. Įmokos į Garantinį fondą ir su jomis susijusios sumos (delspinigiai, palūkanos ir baudos) už laikotarpį iki 2016 m. gruodžio 31 d. mokamos iki 2016 m. gruodžio 31 d. galiojusia tvarka.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
Respublikos Prezidentė Dalia Grybauskaitė
Lietuvos Respublikos
garantijų darbuotojams jų
darbdaviui tapus nemokiam ir
ilgalaikio darbo išmokų įstatymo
priedas
ĮGYVENDINAMI EUROPOS SĄJUNGOS TEISĖS AKTAI
1. 2008 m. spalio 22 d. Europos Parlamento ir Tarybos direktyva 2008/94/EB dėl darbuotojų apsaugos jų darbdaviui tapus nemokiam (OL 2008 L 283, p. 36).
__________________
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos garantijų darbuotojams jų darbdaviui tapus nemokiam ir ilgalaikio darbo išmokų įstatymo Nr. XII-2604 5, 6, 8, 14, 17, 18, 19, 20, 22 ir 24 straipsnių pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos garantijų darbuotojams jų darbdaviui tapus nemokiam ir ilgalaikio darbo išmokų įstatymo Nr. XII-2604 10 straipsnio pakeitimo įstatymas
3.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos garantijų darbuotojams jų darbdaviui tapus nemokiam ir ilgalaikio darbo išmokų įstatymo Nr. XII-2604 5, 10, 11 ir 14 straipsnių pakeitimo įstatymas
4.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos garantijų darbuotojams jų darbdaviui tapus nemokiam ir ilgalaikio darbo išmokų įstatymo Nr. XII-2604 15 straipsnio pakeitimo įstatymas
5.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos garantijų darbuotojams jų darbdaviui tapus nemokiam ir ilgalaikio darbo išmokų įstatymo Nr. XII-2604 2, 3, 5, 6, 7, 8, 10 ir 19 straipsnių pakeitimo įstatymas
6.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos garantijų darbuotojams jų darbdaviui tapus nemokiam ir ilgalaikio darbo išmokų įstatymo Nr. XII-2604 1, 5, 6 straipsnių, II skyriaus pavadinimo pakeitimo ir Įstatymo papildymo 3-1 straipsniu įstatymas
7.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos garantijų darbuotojams jų darbdaviui tapus nemokiam ir ilgalaikio darbo išmokų įstatymo Nr. XII-2604 1, 2, 10, 11, 12, 13, 14, 15, 19 straipsnių, III skyriaus pavadinimo pakeitimo ir Įstatymo papildymo 9-1 straipsniu įstatymas
8.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos garantijų darbuotojams jų darbdaviui tapus nemokiam ir ilgalaikio darbo išmokų įstatymo Nr. XII-2604 3, 6, 7 ir 19 straipsnių pakeitimo įstatymas
9.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos garantijų darbuotojams jų darbdaviui tapus nemokiam ir ilgalaikio darbo išmokų įstatymo Nr. XII-2604 19, 20 ir 21 straipsnių pakeitimo įstatymas
10.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos garantijų darbuotojams jų darbdaviui tapus nemokiam ir ilgalaikio darbo išmokų įstatymo Nr. XII-2604 19, 20 ir 21 straipsnių pakeitimo įstatymo Nr. XIII-3313 4 straipsnio pakeitimo įstatymas
11.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos garantijų darbuotojams jų darbdaviui tapus nemokiam ir ilgalaikio darbo išmokų įstatymo Nr. XII-2604 2, 6, 8, 10 ir 11 straipsnių pakeitimo įstatymas
12.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos garantijų darbuotojams jų darbdaviui tapus nemokiam ir ilgalaikio darbo išmokų įstatymo Nr. XII-2604 5, 7, 8, 14, 19, 20 straipsnių pakeitimo ir 6, 15, 21 straipsnių pripažinimo netekusiais galios įstatymas
13.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos garantijų darbuotojams jų darbdaviui tapus nemokiam ir ilgalaikio darbo išmokų įstatymo Nr. XII-2604 1, 3-1 straipsnių pakeitimo ir Įstatymo papildymo 9-2 straipsniu įstatymas
14.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos garantijų darbuotojams jų darbdaviui tapus nemokiam ir ilgalaikio darbo išmokų įstatymo Nr. XII-2604 1, 2, 4, 9, 10, 11, 12, 13, 19 straipsnių, III skyriaus pavadinimo pakeitimo ir 9-1 straipsnio pripažinimo netekusiu galios įstatymas
15.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos garantijų darbuotojams jų darbdaviui tapus nemokiam ir ilgalaikio darbo išmokų įstatymo Nr. XII-2604 9, 10 ir 11 straipsnių pakeitimo įstatymas

### 629c833e3257
Tool says: the reference is older than the law that has this title today.
Details: „300 straipsnio 4 dalyje“ → Lietuvos Respublikos darbo kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas 300
Reference: „300 straipsnio 4 dalyje“ at 24 str. 3 d.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos darbo kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas; būsena – galioja; priimtas 2016-09-14; įsigaliojo 2017-07-01; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/f6d686707e7011e6b969d7ae07280e89). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos garantijų darbuotojams jų darbdaviui tapus nemokiam ir ilgalaikio darbo išmokų įstatymas

---

## Lietuvos Respublikos teismų įstatymas
Citing article, whole:
91^3 straipsnis. Teisėjų veiklos vertinimo tvarka
1. Teisėjų veiklos vertinimo metu kompleksiškai vertinama teisėjo profesinė veikla ir asmeninės savybės.
2. Teisėjų veiklos vertinimo tvarką nustato Teisėjų taryba.
3. Teisėjų veiklos vertinimo tvarka turi atitikti teisinio tikrumo ir apibrėžtumo, teisėtų lūkesčių ir kitus šiame Įstatyme nurodytus principus, sudaryti sąlygas visapusiškai ir objektyviai įvertinti teisėjų profesinę veiklą. Teisėjų veiklos vertinimo tvarką reglamentuojančiuose teisės aktuose, be kitų nuostatų, turi būti aiškiai ir išsamiai nurodyta:
1) teisėjų veiklos vertinimo periodiškumas;
2) išsamūs neeilinio teisėjų veiklos vertinimo pagrindai;
3) turintys teisę inicijuoti neeilinį teisėjo veiklos vertinimą subjektai;
4) teisėjų veiklos vertinimo ribos;
5) teisėjų veiklos vertinimo metodika, trukmė ir procedūra;
6) teisėjų veiklos vertinimo kriterijai;
7) teisėjų veiklos vertinimui reikalingų duomenų gavimo būdai.
>>> 4. Teisėjų veiklos vertinimą atlieka Vertinimo komisija. Vertinimo komisija sudaroma Teisėjų tarybos įgaliojimų laikui iš septynių narių: trys iš jų turi būti ne teisėjai. Keturis šios komisijos narius iš teisėjų renka Teisėjų taryba, tris skiria Respublikos Prezidentas. Vertinimo komisijos pirmininką iš paskirtų Vertinimo komisijos narių renka Teisėjų taryba. Vertinimo komisijos nariais gali būti skiriami nepriekaištingos reputacijos, kaip tai apibrėžta Valstybės tarnybos įstatyme, asmenys ne daugiau kaip dviem kadencijoms iš eilės. Vertinimo komisijos veiklą aptarnauja Nacionalinė teismų administracija. Vertinimo komisijos nariais negali būti skiriami Teisėjų tarybos nariai. Vertinimo komisijos narių darbas Vertinimo komisijoje apmokamas valstybės ir savivaldybių įstaigų darbuotojų ir komisijų narių darbo apmokėjimą nustatančio įstatymo nustatyta tvarka.
5. Teismo pirmininkas, pirmininko pavaduotojas ar skyriaus pirmininkas, inicijavęs neeilinį teisėjo veiklos vertinimą (toliau šiame straipsnyje – neeilinio vertinimo iniciatorius), jeigu jis yra Vertinimo komisijos narys, turi nusišalinti nuo šio teisėjo veiklos vertinimo. Neeilinio vertinimo iniciatorius ir vertinant šio teisėjo veiklą dalyvavęs Vertinimo komisijos narys negali priimti sprendimų dėl šio teisėjo karjeros.
6. Vertinant teisėjų veiklą, turi būti atsižvelgiama į kiekybinius ir kokybinius teisėjo profesinės veiklos rodiklius, į dalykines ir asmenines teisėjo savybes, į jurisdikcinę ir nejurisdikcinę teisėjo veiklą.
7. Teisę inicijuoti neeilinį teisėjų veiklos vertinimą turi:
1) teismo pirmininko – Teisėjų taryba, aukštesnės pakopos teismo pirmininkas arba pats teismo pirmininkas;
2) teismo pirmininko pavaduotojo – Teisėjų taryba, teismo, kuriame dirba vertintinas teisėjas, pirmininkas, aukštesnės pakopos teismo pirmininkas, šio pavaduotojas arba pats teismo pirmininko pavaduotojas;
3) skyriaus pirmininko – Teisėjų taryba, teismo, kuriame dirba vertintinas teisėjas, pirmininkas, jo pavaduotojas, aukštesnės pakopos teismo pirmininkas, jo pavaduotojas ar skyriaus pirmininkas arba pats skyriaus pirmininkas;
4) kitų teisėjų – Teisėjų taryba, teismo, kuriame dirba vertintinas teisėjas, pirmininkas, jo pavaduotojas ar skyriaus pirmininkas, aukštesnės pakopos teismo pirmininkas, jo pavaduotojas ar skyriaus pirmininkas arba pats teisėjas.

### e512d9f46917
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „gali būti skiriami nepriekaištingos reputacijos“ apibrėžiama pagal  valstybės tarnybos įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta
A possible definition in the cited law: ['heading', '5 str.']
Every line of the cited law that uses the term in a defining sentence: 4. Lietuvos Respublikos Seimo, Respublikos Prezidento ar Lietuvos Respublikos Vyriausybės paskirtiems valstybės institucijų ir įstaigų vadovams – valstybės pareigūnams, kitiems Seimo, Respublikos Prezidento, Vyriausybės ar Lietuvos Respublikos Ministro Pirmininko paskirtiems valstybės pareigūnams, valstybinių (nuolatinių) komisijų ir tarybų pirmininkams, jų pavaduotojams ir nariams, taip pat pagal specialiuosius įstatymus įsteigtų komisijų, tarybų, fondų valdybų pirmininkams ir nariams mutatis mutandis taikomi šio įstatymo 5 straipsnis (tiek, kiek jų nepriekaištingos reputacijos nereglamentuoj […] | 2. Valstybės tarnautojas arba asmuo, pretenduojantis tapti valstybės tarnautoju, nelaikomas nepriekaištingos reputacijos, jeigu jis: | 3. Įstaigų vadovams ar asmenims, pretenduojantiems tapti įstaigų vadovais, taikomi griežtesni nepriekaištingos reputacijos reikalavimai – šio straipsnio 2 dalyje nustatyti terminai pailginami vienais metais. | 1) jeigu iš Lietuvos Respublikos korupcijos prevencijos įstatymo nustatytais atvejais ir tvarka pateiktos informacijos, iš Viešojo sektoriaus darbuotojų registro informacinės sistemos gautos informacijos apie asmenis, atleistus iš valstybės tarnautojo pareigų už šiurkštų tarnybinį nusižengimą ar pripažintus padariusiais tarnybinį nusižengimą, už kurį jiems turėtų būti skirta tarnybinė nuobauda – atleidimas iš pareigų, iš asmens, siekiančio tapti valstybės tarnautoju, užpildytos deklaracijos ar kitų duomenų, gautų šio įstatymo 5 straipsnio 5 dalyje nustatyta tvarka, paaiškėja, kad jis neatitink […] | 1. Už nepriekaištingą tarnybinių pareigų atlikimą valstybės tarnautojus į pareigas priimantis asmuo, o kai valstybės tarnautoją į pareigas priima Vyriausybė arba savivaldybės taryba, – atitinkamai Ministras Pirmininkas arba savivaldybės taryba gali skatinti šio įstatymo ir kitų teisės aktų nustatyta tvarka. | 18) iš Korupcijos prevencijos įstatymo nustatytais atvejais ir tvarka pateiktos informacijos, iš Viešojo sektoriaus darbuotojų registro informacinės sistemos gautos informacijos apie asmenis, atleistus iš valstybės tarnautojo pareigų už šiurkštų tarnybinį nusižengimą ar pripažintus padariusiais tarnybinį nusižengimą, už kurį jiems turėtų būti skirta tarnybinė nuobauda – atleidimas iš pareigų, iš kitų duomenų, gautų šio įstatymo 5 straipsnio 5 dalyje nustatyta tvarka, paaiškėja, kad valstybės tarnautojas neatitinka nepriekaištingos reputacijos reikalavimų;
Adopted / register number of the citing law: Lietuvos Respublikos teismų įstatymas

---

## Civilinis kodeksas
Citing article, long: the part in question whole, the rest shortened:
4.84 straipsnis. Butų ir kitų patalpų savininkų bendrosios dalinės nuosavybės administravimas, kai šie savininkai neįsteigę bendrijos arba nesudarę jungtinės veiklos sutarties
1. Jeigu butų ir kitų patalpų savininkai neįsteigia gyvenamojo namo butų ir kitų patalpų savininkų bendrijos arba nesudaro jungtinės veiklos sutarties, taip pat jei bendr […]
2. Sprendimą dėl bendrojo naudojimo objektų administratoriaus pasirinkimo priima butų ir kitų patalpų savininkai, o jų pasirinktą administratorių skiria savivaldybės vykd […]
3. Butų ir kitų patalpų savininkų balsavimą raštu rengia ar susirinkimą dėl bendrojo naudojimo objektų administratoriaus pasirinkimo šaukia savivaldybės vykdomoji institu […]
4. Savivaldybės vykdomoji institucija bendrojo naudojimo objektų administratorių skiria penkeriems metams. Likus šešiems mėnesiams iki šio termino pabaigos, pradedama šio […]
5. Bendrojo naudojimo objektų administratorius turtą administruoja šio kodekso 4.240 straipsnio pagrindu. Bendrojo naudojimo objektų administratoriai Vyriausybės ar jos į […]
6. Bendrojo naudojimo objektų administratorių civilinė atsakomybė už fiziniams ir juridiniams asmenims padarytą žalą, vykdant administravimo funkcijas, draudžiama civilin […]
7. Bendrojo naudojimo objektų administratoriais negali būti šilumos, elektros energijos, dujų, geriamojo vandens tiekėjai, asmenys, teikiantys atliekų vežimo paslaugas, l […]
>>> 8. Bendrojo naudojimo objektų administratoriai administruoja bendrojo naudojimo objektus pagal Vyriausybės patvirtintus nuostatus. Bendrojo naudojimo objektų administratorius, kuris yra perkančioji organizacija, kaip tai apibrėžta Lietuvos Respublikos viešųjų pirkimų įstatyme, su administruojamu namu susijusias paslaugas, prekes ir darbus perka vadovaudamasis šiuo įstatymu. Bendrojo naudojimo objektų administratorius, kuris nėra perkančioji organizacija, pirkimus atlieka vadovaudamasis Vyriausybės ar jos įgaliotos institucijos nustatyta tvarka, naudodamasis Vyriausybės įsteigtos centrinės perkančiosios organizacijos valdomomis ir administruojamomis informacinėmis sistemomis arba kitu būdu, kai nėra galimybės paslaugų, prekių ir darbų įsigyti naudojantis šiomis sistemomis, taip pat kai namo bendrojo naudojimo objektų gedimų, defektų šalinimo, avarijų lokalizavimo darbus administratorius privalo organizuoti nedelsiant, kad būtų išvengta pavojaus žmonių gyvybei, sveikatai ar aplinkai, arba galimi dideli materialiniai nuostoliai. Perkant kitu būdu, bendrojo naudojimo objektų administratoriui draudžiama pirkti iš ūkio subjektų, kurie su juo sudaro susijusių ūkio subjektų grupę, kaip tai apibrėžta Konkurencijos įstatyme. Butų ir kitų patalpų savininkai gali priimti sprendimą netaikyti šio draudimo. Šis draudimas taip pat netaikomas, kai susiję ūkio subjektai pateikia didžiausio ekonominio naudingumo pasiūlymą. Butų ir kitų patalpų savininkai neprivalo apmokėti išlaidų, kurias bendrojo naudojimo objektų administratorius patyrė pažeisdamas šį draudimą, taip pat gali priimti sprendimą netaikyti šioje dalyje nurodyto reikalavimo pirkti naudojantis Vyriausybės įsteigtos centrinės perkančiosios organizacijos valdomomis ir administruojamomis informacinėmis sistemomis.
9. Maksimalaus bendrojo naudojimo objektų administravimo tarifo apskaičiavimo tvarką nustato savivaldybės taryba. Administravimo išlaidas apmoka butų ir kitų patalpų savi […]
10. Administravimas pasibaigia šio kodekso 4.250 straipsnyje nustatytais pagrindais, taip pat įregistravus gyvenamojo namo butų ir kitų patalpų savininkų bendrijos įstatu […]
11. Administratoriaus veiklai mutatis mutandis taikomos šios knygos XIV skyriaus normos.
12. Šio straipsnio 5 ir 6 dalių normos mutatis mutandis taikomos ir bendrojo naudojimo objektų administratoriams, veikiantiems pagal su daugiabučio namo butų ir kitų pata […]
Pastaba: 4.84 straipsnio 2, 3, 4 ir 7 dalių nuostatos, išskyrus 4 dalies nuostatas dėl butų ir kitų patalpų savininkų teisės visais atvejais priimti sprendimą pakeisti be […]

### 67e693b24801
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „administratorius kuris yra perkančioji organizacija“ apibrėžiama pagal  viešųjų pirkimų įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta
A possible definition in the cited law: ['heading', '8 str.']
Every line of the cited law that uses the term in a defining sentence: 3. Centrinė perkančioji organizacija – perkančioji organizacija, kuri vykdo centralizuotų viešųjų pirkimų veiklą ir gali vykdyti pagalbinę viešųjų pirkimų veiklą. | 5. Centrinių valstybinio administravimo subjektų sistemai nepriklausanti perkančioji organizacija (toliau – ne centrinės valdžios perkančioji organizacija) – perkančioji organizacija, neįrašyta į Lietuvos Respublikos Vyriausybės įgaliotos institucijos patvirtintą centrinių valstybinio administravimo subjektų sistemai priklausančių perkančiųjų organizacijų sąrašą. | 6. Centrinių valstybinio administravimo subjektų sistemai priklausanti perkančioji organizacija (toliau – centrinės valdžios institucija) – perkančioji organizacija, įrašyta į Lietuvos Respublikos Vyriausybės įgaliotos institucijos patvirtintą centrinių valstybinio administravimo subjektų sistemai priklausančių perkančiųjų organizacijų sąrašą. | 15. Konfidencialumo pasižadėjimas – viešojo pirkimo komisijos nario, eksperto ar kito asmens rašytinis pasižadėjimas neteikti tretiesiems asmenims informacijos, kurios atskleidimas prieštarautų šio įstatymo reikalavimams, visuomenės interesams ar pažeistų teisėtus viešuosiuose pirkimuose dalyvaujančių tiekėjų ir (arba) perkančiosios organizacijos interesus. | 20. Netinkama viešojo pirkimo paraiška – viešojo pirkimo paraiška, kurią pateikęs viešojo pirkimo kandidatas atitinka perkančiosios organizacijos viešojo pirkimo dokumentuose nustatytą tiekėjo pašalinimo pagrindą arba neatitinka minėtuose dokumentuose nustatytų kvalifikacijos reikalavimų, kokybės vadybos sistemos ir (arba) aplinkos apsaugos vadybos sistemos standartų. | 21. Netinkamas viešojo pirkimo pasiūlymas – viešojo pirkimo pasiūlymas, kuris neatitinka viešojo pirkimo objekto ir be esminių pakeitimų negalėtų patenkinti pirkimo dokumentuose nustatytų viešojo pirkimo objektui keliamų perkančiosios organizacijos poreikių ir reikalavimų.
Adopted / register number of the citing law: Lietuvos Respublikos civilinio kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Civilinis kodeksas

---

## Lietuvos Respublikos korupcijos prevencijos įstatymas
Citing article, whole:
11 straipsnis. Korupcijos rizikos valdymo vertinimas
>>> 1. Viešuosiuose juridiniuose asmenyse, kaip jie apibrėžti Lietuvos Respublikos vidaus kontrolės ir vidaus audito įstatyme, korupcijos rizikos valdymo vertinimas planuojamas ir atliekamas Vidaus kontrolės ir vidaus audito įstatymo nustatyta tvarka, o kituose viešojo sektoriaus subjektuose gali būti atliekamas jų vidaus auditą reglamentuojančių teisės aktų nustatyta tvarka.
2. Viešojo sektoriaus subjektuose, kuriuose nėra įsteigtos vidaus audito tarnybos, korupcijos rizikos valdymo vertinimą ar analogišką procedūrą atlieka kitas už viešojo sektoriaus subjekto veiklos vidaus kontrolę, atitiktį teisės aktų reikalavimams atsakingas padalinys ar darbuotojas jo veiklą reglamentuojančių teisės aktų nustatyta tvarka.
3. Viešojo sektoriaus subjekto vadovas išnagrinėja jam pateiktą korupcijos rizikos valdymo vertinimą, kitus susijusius dokumentus, prireikus priima sprendimus dėl korupcijos rizikos valdymo tobulinimo ir apie priimtus sprendimus paskelbia viešojo sektoriaus subjekto interneto svetainėje.

### 238b52deb17b
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „Viešuosiuose juridiniuose asmenyse“ apibrėžiama pagal  vidaus kontrolės ir vidaus audito įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta
A possible definition in the cited law: ['heading', '13 str.']
Every line of the cited law that uses the term in a defining sentence: none found in the whole law
Adopted / register number of the citing law: Lietuvos Respublikos korupcijos prevencijos įstatymas

---

## Lietuvos Respublikos juridinių asmenų nemokumo įstatymas
Citing article, whole:
153 straipsnis. Įstatymų pripažinimas netekusiais galios
¶1 Įsigaliojus šiam įstatymui, netenka galios:
>>> 1) Lietuvos Respublikos įmonių restruktūrizavimo įstatymas Nr. IX-218 su visais pakeitimais ir papildymais;
2) Lietuvos Respublikos įmonių bankroto įstatymas Nr. IX-216 su visais pakeitimais ir papildymais;
3) Lietuvos Respublikos įmonių bankroto įstatymas Nr. VIII-270 su visais pakeitimais ir papildymais;
4) Lietuvos Respublikos įmonių bankroto įstatymas Nr. I-2880 su visais pakeitimais ir papildymais.

### 12ef0a0d01ad
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2020-01-01: Lietuvos Respublikos įmonių restruktūrizavimo įstatymas
Register: the cited law is not in force since 2020-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įmonių restruktūrizavimo įstatymas; būsena – negalioja; priimtas 2001-03-20; įsigaliojo 2001-07-01; nebegalioja nuo 2020-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.C69847B389DF). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos juridinių asmenų nemokumo įstatymas

---

## Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį
Citing article, whole:
8 straipsnis. Nusikaltimai, už kuriuos nuteistiems asmenims amnestija netaikoma
>>> ¶1 Amnestija netaikoma asmenims, nuteistiems už: genocidą pagal Įstatymą „Dėl atsakomybės už Lietuvos gyventojų genocidą“ (nuteistiems iki Baudžiamojo kodekso 71 straipsnio įsigaliojimo), itin pavojingus valstybinius nusikaltimus (Baudžiamojo kodekso 62–71 straipsniai); banditizmą (Baudžiamojo kodekso 75 straipsnis); masines riaušes (Baudžiamojo kodekso 78 straipsnis); neteisėto užsieniečių gabenimo per Lietuvos Respublikos valstybės sieną arba neteisėtai valstybės sieną perėjusių užsieniečių slėpimo ar gabenimo Lietuvos Respublikoje organizavimą (Baudžiamojo kodekso 82^1 straipsnio 3 dalis); susisiekimo kelių ir transporto priemonių sugadinimą (Baudžiamojo kodekso 85 straipsnio 2 ir 3 dalys); tyčinį nužudymą (Baudžiamojo kodekso 104 straipsnis); tyčinį nužudymą sunkinančiomis aplinkybėmis (Baudžiamojo kodekso 105 straipsnis); išžaginimą (Baudžiamojo kodekso 118 straipsnio 2 ir 4 dalys); įkaitų paėmimą (Baudžiamojo kodekso 131^1 straipsnio 2 dalis); prekybą žmonėmis (Baudžiamojo kodekso 131^3 straipsnis); kėsinimąsi į policininko ar policijos rėmėjo gyvybę (Baudžiamojo kodekso [[203^1 straipsnis]]); nusikalstamą susivienijimą (Baudžiamojo kodekso 227^1 straipsnio 2 dalis); teroro aktą (Baudžiamojo kodekso 227^3 straipsnis); neteisėtą stipriai veikiančių ar nuodingųjų medžiagų gaminimą arba realizavimą (Baudžiamojo kodekso 232 straipsnio 2 dalis); neteisėtą psichotropinių ar narkotinių medžiagų gaminimą, įsigijimą, laikymą, gabenimą, siuntimą, pardavimą ar kitokį platinimą (Baudžiamojo kodekso 232^1 straipsnio 4 ir 5 dalys); psichotropinių ar narkotinių medžiagų grobimą (Baudžiamojo kodekso 232^2 straipsnio 2 ir 3 dalys); lenkimą vartoti psichotropines ar narkotines medžiagas (Baudžiamojo kodekso 232^5 straipsnio 2 ir 3 dalys); radioaktyviųjų medžiagų grobimą (Baudžiamojo kodekso 234^2 straipsnis); nusikalstamų grupių ginklavimą (Baudžiamojo kodekso 234^4 straipsnis); orlaivio nuvarymą (Baudžiamojo kodekso 249^2 straipsnis); plėšimą (Baudžiamojo kodekso 272 straipsnio 2 ir 3 dalys); turto prievartavimą (Baudžiamojo kodekso 273 straipsnio 3 dalis); kyšio priėmimą (Baudžiamojo kodekso 282 straipsnio 3 dalis); kontrabandą (Baudžiamojo kodekso 312 straipsnio 3 dalis); karo nusikaltimus (Baudžiamojo kodekso 333–339 straipsniai).

### e470d03c4159
Tool says: the reference is older than the law that has this title today.
Details: „203^1 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas 203^1
Reference: „203^1 straipsnis“ at 8 str. 1 d.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį

---

## Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį
Citing article, whole:
7 straipsnis. Nusikaltimai, už kuriuos nuteistiems asmenims ribojamas amnestijos taikymas
>>> ¶1 Šio Įstatymo 1 straipsnio 1 dalies 2 punkte, 4 straipsnio 1 dalyje ir 5 straipsnyje nustatytais atvejais ir sąlygomis amnestija netaikoma asmenims, nuteistiems laisvės atėmimu už šiuos nusikaltimus: piktnaudžiavimą oficialiais įgaliojimais (Baudžiamojo kodekso 74^2 straipsnis); neteisėtą užsieniečių gabenimą per Lietuvos Respublikos valstybės sieną arba neteisėtai valstybės sieną perėjusių užsieniečių gabenimą Lietuvos Respublikos teritorijoje (Baudžiamojo kodekso 82^1 straipsnio 2 dalis); susisiekimo kelių ir transporto priemonių sugadinimą (Baudžiamojo kodekso 85 straipsnio 1 dalis); tyčinį sunkų kūno sužalojimą, užkrėtimą liga ar kitokį susargdinimą (Baudžiamojo kodekso 111 straipsnis); išžaginimą (Baudžiamojo kodekso 118 straipsnio 1 ir 3 dalys); tvirkinamuosius veiksmus (Baudžiamojo kodekso 121 straipsnis); įkaitų paėmimą (Baudžiamojo kodekso 131^1 straipsnio 1 dalis); chuliganizmą (Baudžiamojo kodekso 225 straipsnio 3 dalis); nusikalstamą susivienijimą (Baudžiamojo kodekso 227^1 straipsnio 1 dalis); neteisėtą psichotropinių ar narkotinių medžiagų gaminimą, įsigijimą, laikymą, gabenimą, siuntimą, pardavimą ar kitokį platinimą (Baudžiamojo kodekso [[232^1 straipsnio 3 dalis]]); psichotropinių ar narkotinių medžiagų grobimą (Baudžiamojo kodekso 232^2 straipsnio 1 dalis); lindynių psichotropinėms ar narkotinėms medžiagoms vartoti organizavimą ar laikymą (Baudžiamojo kodekso 232^4 straipsnis); lenkimą vartoti psichotropines ar narkotines medžiagas (Baudžiamojo kodekso 232^5 straipsnio 1 dalis); šaunamojo ginklo, šaudmenų, sprogmenų ar sprogstamųjų medžiagų grobimą (Baudžiamojo kodekso 234^1 straipsnis); vagystę (Baudžiamojo kodekso 271 straipsnio 4 dalis); plėšimą (Baudžiamojo kodekso 272 straipsnio 1 dalis); turto prievartavimą (Baudžiamojo kodekso 273 straipsnio 1 ir 2 dalys); sukčiavimą (Baudžiamojo kodekso 274 straipsnio 3 dalis); turto pasisavinimą arba iššvaistymą (Baudžiamojo kodekso 275 straipsnio 3 dalis); turto sunaikinimą ar sužalojimą tyčia (Baudžiamojo kodekso 278 straipsnio 2 dalis); kyšio priėmimą (Baudžiamojo kodekso 282 straipsnio 1 ir 2 dalys); kontrabandą (Baudžiamojo kodekso 312 straipsnio 2 dalis).

### 9df439e68c88
Tool says: the reference is older than the law that has this title today.
Details: „232^1 straipsnio 3 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas 232^1
Reference: „232^1 straipsnio 3 dalis“ at 7 str. 1 d.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį

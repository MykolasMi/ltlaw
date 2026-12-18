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
1) Lietuvos Respublikos įmonių atskaitomybės įstatymas Nr. IX-575 su visais pakeitimais ir papildymais;
>>> 2) Lietuvos Respublikos įmonių grupių konsoliduotosios atskaitomybės įstatymas Nr. IX-576 su visais pakeitimais ir papildymais.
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

### 9de4e05b23f3
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2024-07-01: Lietuvos Respublikos įmonių grupių konsoliduotosios atskaitomybės įstatymas
Register: the cited law is not in force since 2024-07-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įmonių grupių konsoliduotosios atskaitomybės įstatymas; būsena – negalioja; priimtas 2001-11-06; įsigaliojo 2004-01-01; nebegalioja nuo 2024-07-01 (https://e-tar.lt/portal/lt/legalAct/TAR.AB44F084071E). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įmonių ir įmonių grupių atskaitomybės įstatymas

---

## Lietuvos Respublikos socialinio draudimo pensijų įstatymas
Citing article, whole:
47 straipsnis. Asmens, kuriam iki šio įstatymo įsigaliojimo buvo paskirta netekto darbingumo (invalidumo) pensija, apskaitos vienetų skaičiaus nustatymas skiriant netekto darbingumo pensiją pagal šį įstatymą
1. Asmens, kuriam iki šio įstatymo įsigaliojimo buvo paskirta netekto darbingumo (invalidumo) pensija, įgytais apskaitos vienetais 2017 m. gruodžio 31 d. laikomas dydis, apskaičiuotas pagal formulę S1 · K + S2 · K, o jeigu asmeniui netekto darbingumo (invalidumo) pensija buvo mokama tik pagal draudžiamųjų pajamų koeficientą už laikotarpį iki 1994 metų, – pagal formulę S1 · K4 + S2 · K4; šiose formulėse:
1) S1 – iki netekto darbingumo pensijos skyrimo įgytas stažas;
2) S2 – asmeniui netekto darbingumo pensijos skyrimo metu į stažą įskaitytas trūkstamų iki senatvės pensijos amžiaus metų skaičius iki 2017 m. gruodžio 31 d.;
3) K – asmens draudžiamųjų pajamų koeficientas už laikotarpį nuo 1994 metų, pagal kurį pensija buvo mokama 2017 m. gruodį;
4) K4 – asmens draudžiamųjų pajamų koeficientas už laikotarpį iki 1994 metų, pagal kurį pensija buvo mokama 2017 m. gruodį.
2. Jei netekto darbingumo (invalidumo) pensija 2017 m. gruodį buvo mokama pagal koeficientus už laikotarpius iki 1994 metų ir po jų, vietoj sandaugos S1 · K apskaičiuojama sandauga S4 · K4 + S5 · K, kur:
1) S4 – asmens iki 1994 metų įgytas ir netekto darbingumo pensijos skyrimo metu įskaitytas stažas;
2) K4 – asmens draudžiamųjų pajamų koeficientas už laikotarpį iki 1994 metų;
3) S5 – nuo 1994 metų iki netekto darbingumo pensijos skyrimo įgytas stažas.
3. Asmens, kuriam iki šio įstatymo įsigaliojimo buvo paskirta netekto darbingumo (invalidumo) pensija, įgyti apskaitos vienetai apskaičiuojami pagal šio įstatymo 51 straipsnį, jeigu asmeniui tai naudinga.
>>> 4. Jei asmuo iki netekto darbingumo pensijos paskyrimo pagal Lietuvos Respublikos pensijų sistemos reformos įstatymą (toliau – Pensijų sistemos reformos įstatymas) buvo pasirinkęs dalyvavimą pensijų kaupime, jam apskaičiuojamas iki šio įstatymo įsigaliojimo buvusia tvarka sumažintas dėl dalyvavimo kaupime asmens draudžiamųjų pajamų koeficientas k. Įgytų 2017 m. gruodžio 31 d. apskaitos vienetų skaičiumi šiuo atveju laikoma sandauga S1 · k + S2 · K (šio straipsnio 2 dalyje nurodytu atveju – S4 · K4 + S5 · k + S2 · K; jeigu asmuo yra įgijęs stažo iki 1994 metų, bet pensija 2017 m. gruodį buvo mokama tik pagal draudžiamųjų pajamų koeficientą už laikotarpį nuo 1994 metų, - sandauga S4 × K + S5 × k + S2 × K), o laikinųjų pensijos apskaitos vienetų skaičiumi – sandauga S5 · (K – k).
5. Jei nuo paskutinio netekto darbingumo pensijos skyrimo iki 2017 m. gruodžio 31 d. asmuo turėjo draudžiamųjų pajamų, nuo kurių buvo skaičiuojamos pensijų socialinio draudimo įmokos, asmeniui už kiekvienus metus apskaičiuojami metiniai draudžiamųjų pajamų koeficientai (dalyvavusiems pensijų kaupime – sumažinti šio straipsnio 3 dalyje nustatyta tvarka). Jei kurių nors metų metinis draudžiamųjų pajamų koeficientas didesnis už asmens draudžiamųjų pajamų koeficientą, pagal kurį tais metais asmeniui buvo mokėta netekto darbingumo pensija, skirtumas pridedamas prie šio straipsnio 1 dalyje nurodyto dydžio.
6. Šio įstatymo įsigaliojimo dieną įgytais ir laikinaisiais pensijos apskaitos vienetais laikomi pagal šį straipsnį apskaičiuoti apskaitos vienetai, padauginti iš koregavimo koeficiento 0,78.

### 17c8af0cc875
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2019-01-01: Lietuvos Respublikos pensijų sistemos reformos įstatymas
Register: the cited law is not in force since 2019-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos pensijų sistemos reformos įstatymas; būsena – negalioja; priimtas 2002-12-03; įsigaliojo 2003-01-01; nebegalioja nuo 2019-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.2D0A7B26E6A8). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos socialinio draudimo pensijų įstatymas

---

## Baudžiamojo proceso kodeksas
Citing article, whole:
123 straipsnis. Suėmimo skyrimo tvarka
>>> 1. Suėmimas gali būti skiriamas įtariamajam, kuris nėra sulaikytas, ar įtariamajam, kuris yra sulaikytas šio Kodekso [[140 straipsnyje]] nustatyta tvarka.
2. Prokuroras, manydamas, kad įtariamajam, kuris nėra sulaikytas, būtina skirti suėmimą, kreipiasi su pareiškimu į tyrimo atlikimo vietos apylinkės teismo, o kai teismas sudarytas iš teismo rūmų, – teismo rūmų ikiteisminio tyrimo teisėją. Prokuroro pareiškime turi būti nurodyti šio Kodekso 125 straipsnio 2 dalyje nustatyti duomenys. Teisėjas, nusprendęs patenkinti prokuroro pareiškimą, priima nutartį skirti suėmimą, nusprendęs atsisakyti pareiškimą patenkinti, – nutartį atsisakyti skirti suėmimą ar nutartį atsisakyti skirti suėmimą ir skirti kitą kardomąją priemonę.
3. Remiantis šio straipsnio 2 dalyje nurodyta nutartimi suimtą asmenį ne vėliau kaip per keturiasdešimt aštuonias valandas nuo suėmimo momento prokuroras pristato ikiteisminio tyrimo teisėjui, o jeigu tokių galimybių nėra, – kitam tyrimo atlikimo vietos apylinkės teismo, o kai teismas sudarytas iš teismo rūmų, – teismo rūmų ikiteisminio tyrimo teisėjui. Teisėjas privalo pristatytą asmenį apklausti dėl suėmimo pagrįstumo. Suimto asmens apklausoje dalyvauja gynėjas ir prokuroras. Apklausęs suimtą asmenį, teisėjas priima vieną iš šių sprendimų: nutartį skirti suėmimą palikti galioti (šiuo atveju teisėjas nustato konkretų suėmimo terminą) arba pakeisti šią kardomąją priemonę ar ją panaikinti.
>>> 4. Šio Kodekso [[140 straipsnyje]] nustatyta tvarka sulaikytą asmenį, kuriam reikia skirti suėmimą, prokuroras ne vėliau kaip per keturiasdešimt aštuonias valandas nuo sulaikymo momento kartu su pareiškimu dėl suėmimo pristato tyrimo atlikimo vietos apylinkės teismo, o kai teismas sudarytas iš teismo rūmų, – teismo rūmų ikiteisminio tyrimo teisėjui. Teisėjas privalo pristatytą asmenį apklausti dėl suėmimo pagrįstumo. Sulaikyto asmens apklausoje dalyvauja gynėjas ir prokuroras. Apklausęs sulaikytą asmenį, teisėjas patenkina prokuroro pareiškimą ir priima nutartį skirti suėmimą, kurioje nustatomas konkretus suėmimo terminas, arba atsisako patenkinti pareiškimą ir priima nutartį atsisakyti skirti suėmimą ar nutartį atsisakyti skirti suėmimą ir skirti kitą kardomąją priemonę.
5. Teisėjas, priimdamas nutartį skirti suėmimą arba palikdamas šią nutartį galioti, gali pavesti prokurorui per nustatytą terminą surinkti papildomą medžiagą. Gavęs šią medžiagą, teisėjas gali nutartį skirti suėmimą palikti galioti ir nustatyti naują suėmimo terminą arba pakeisti šią kardomąją priemonę ar ją panaikinti.
6. Kai byla perduota į teismą, paskirti, palikti galioti, pratęsti ar panaikinti suėmimą arba pakeisti jį kita kardomąja priemone gali teismas, kurio žinioje yra byla, vadovaudamasis šio Kodekso 122 straipsnio reikalavimais.
7. Teisėjui nagrinėjant suėmimo skyrimo klausimą, rašomas posėdžio protokolas. Jame užrašomi pristatyto teisėjui asmens paaiškinimai, prokuroro ir gynėjo pareiškimai bei pastabos.

### 9b484c8ce948
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 123 str. 1 d. siunčia į 140 str., o 140 str. 11 d. ( baudžiamojo proceso kodekso patvirtinimo, įsigali) siunčia atgal į 123 str.
Reference: „140 straipsnyje“ at 123 str. 1 d.
The other provision (140 str. 11 d.): Tais atvejais, kai tuo pačiu metu yra paduoti asmens skundas dėl laikino sulaikymo ir prokuroro pareiškimas dėl suėmimo skyrimo tam pačiam asmeniui, šiuos klausimus nagrinėja šio Kodekso 123 straipsnyje nustatyta tvarka ir išsprendžia tas pats ikiteisminio tyrimo teisėjas nutartimi dėl suėmimo skyrimo.
Adopted / register number of the citing law: Lietuvos Respublikos baudžiamojo proceso kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Baudžiamojo proceso kodeksas

### 83fc07ad148b
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 123 str. 4 d. siunčia į 140 str., o 140 str. 11 d. ( baudžiamojo proceso kodekso patvirtinimo, įsigali) siunčia atgal į 123 str.
Reference: „140 straipsnyje“ at 123 str. 4 d.
The other provision (140 str. 11 d.): Tais atvejais, kai tuo pačiu metu yra paduoti asmens skundas dėl laikino sulaikymo ir prokuroro pareiškimas dėl suėmimo skyrimo tam pačiam asmeniui, šiuos klausimus nagrinėja šio Kodekso 123 straipsnyje nustatyta tvarka ir išsprendžia tas pats ikiteisminio tyrimo teisėjas nutartimi dėl suėmimo skyrimo.
Adopted / register number of the citing law: Lietuvos Respublikos baudžiamojo proceso kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Baudžiamojo proceso kodeksas

---

## Lietuvos Respublikos vartojimo kredito įstatymas
Citing article, long: the part in question whole, the rest shortened:
19 straipsnis. Vartojimo kredito sutarties forma ir turinys
1. Vartojimo kredito sutartis ir bet kokie šios sutarties pakeitimai sudaromi raštu popieriuje arba kitoje patvariojoje laikmenoje. Vartojimo kredito sutarties šalys turi […]
2. Vartojimo kredito sutartyje aiškiai ir glaustai nurodoma:
1) kredito rūšis;
2) vartojimo kredito gavėjo ir, jeigu taikoma, vartojimo kredito tarpininko (fizinio asmens) vardas, pavardė, gyvenamosios (veiklos) vietos adresas, elektroninio pašto ad […]
3) bendra vartojimo kredito suma ir vartojimo kredito lėšų išmokėjimo sąlygos;
4) vartojimo kredito sutarties galiojimo laikotarpis ir vartojimo kredito grąžinimo terminas, kai jie nesutampa;
5) prekės ar paslaugos ir jų kainos, kai vartojimo kreditas suteikiamas atidedant įmokų už konkrečias prekes ar paslaugas mokėjimą, taip pat sudarant susietojo vartojimo  […]
6) vartojimo kredito palūkanų norma, vartojimo kredito palūkanų normos taikymo sąlygos ir, jeigu žinomas, pradinei vartojimo kredito palūkanų normai taikomas indeksas arb […]
7) bendra vartojimo kredito gavėjo mokama suma, bendros vartojimo kredito kainos metinė norma ir visos šios normos apskaičiavimo prielaidos;
8) įmokų dydis, jų mokėjimo skaičius ir periodiškumas, įmokų paskirstymo padengiant mokėtinas pagal vartojimo kredito sutartį sumas, kurioms taikoma skirtinga vartojimo k […]
9) kai sudaroma terminuota vartojimo kredito sutartis, pagal kurią dalis vartojimo kredito gavėjo mokamos įmokos skiriama bendrai vartojimo kredito sumai grąžinti, – vart […]
10) jeigu pagal vartojimo kredito sutartį išlaidos ir palūkanos mokamos nedengiant bendros vartojimo kredito sumos, – palūkanų mokėjimo grafikas, kuriame nurodomi palūkan […]
11) vienos ar kelių mokėjimo sąskaitų, kuriose registruojamos mokėjimo operacijos ir vartojimo kredito lėšų išmokėjimas, administravimo mokesčiai, išskyrus atvejus, kai s […]
12) už pavėluotą įmokų mokėjimą mokamos netesybos ar palūkanos ir jų apskaičiavimo tvarka;
13) įspėjimas apie įmokų mokėjimų nevykdymo ar vėlavimo mokėti įmokas pasekmes;
14) informacija apie išlaidas, kurias vartojimo kredito gavėjas turi apmokėti notarui, kai sudarant vartojimo kredito sutartį naudojamasi jo paslaugomis;
15) reikalavimas sudaryti prievolės įvykdymo užtikrinimo ir draudimo sutartis, jeigu vartojimo kredito sutartyje tai numatyta;
>>> 16) vartojimo kredito gavėjo teisė atsisakyti vartojimo kredito sutarties, šios teisės įgyvendinimo tvarka, kartu nurodant, kokia patvarioji laikmena bus naudojama vartojimo kredito davėjui pranešti apie vartojimo kredito gavėjo priimtą sprendimą pasinaudoti teise atsisakyti vartojimo kredito sutarties pagal šio įstatymo [[26 straipsnio 5 dalies 1 punktą]], informacija apie vartojimo kredito gavėjo pareigą grąžinti išmokėtą vartojimo kredito sumą ir sumokėti palūkanas šio įstatymo 26 straipsnio 5 dalies 2 punkte nurodytais atvejais;
17) patvarioji laikmena, kurioje vartojimo kredito gavėjas pasirenka gauti:
a) šio įstatymo 7 straipsnio 2 dalyje nurodytą informaciją;
b) su vartojimo kredito sutarties sąlygų pakeitimais susijusią informaciją pagal šio įstatymo 22 straipsnį;
c) su vartojimo kredito palūkanų normos pokyčiu susijusią informaciją pagal šio įstatymo 21 straipsnio 1 dalį;
d) šio įstatymo 23 straipsnio 1–3 dalyse nurodytą informaciją;
e) su teise nutraukti neterminuotą vartojimo kredito sutartį susijusią informaciją pagal šio įstatymo 24 straipsnio 2 ir 3 dalis;
18) šio įstatymo 27 straipsnyje nustatytos teisės ir naudojimosi tomis teisėmis sąlygos;
19) vartojimo kredito gavėjo teisė grąžinti vartojimo kreditą anksčiau nustatyto termino ir jo grąžinimo tvarka, informacija apie vartojimo kredito davėjo ir paskolos dav […]
20) teisė nutraukti vartojimo kredito sutartį ir jos įgyvendinimo tvarka;
21) ginčų sprendimo ne teisme tvarka ir žalos atlyginimo tvarka;
22) priežiūros institucijos pavadinimas ir adresas;
23) rekomendacija vartojimo kredito gavėjui, kilus sunkumų, susijusių su vartojimo kredito sutartyje nustatytų finansinių įsipareigojimų vykdymu, kreiptis į konsultavimo  […]
24) kitos vartojimo kredito sutarties sąlygos.
3. Šio straipsnio 2 dalyje nurodyta informacija turi būti lengvai įskaitoma, pateikiama aiškiai ir laikantis šiame įstatyme nustatytų reikalavimų įvairiais kanalais ir pr […]
4. Jeigu, siekiant gauti vartojimo kreditą skelbiamomis sąlygomis, privaloma sudaryti su vartojimo kredito sutartimi susijusią papildomų paslaugų teikimo sutartį, vartoji […]
5. Šio straipsnio 2 dalies 9 punkte nurodytame įmokų mokėjimo grafike pateikiama informacija apie vartojimo kredito gavėjo mokamas įmokas ir nurodoma, kokia kiekvienos įm […]
6. Kai sudaroma vartojimo kredito sutartis, pagal kurią vartojimo kredito gavėjo mokamomis įmokomis nereikia nedelsiant dengti bendros vartojimo kredito sumos ar jos dali […]
7. Jeigu vartojimo kredito sutartyje pateikta ne visa pagal šį straipsnį privaloma pateikti informacija arba jeigu vartojimo kredito sutartyje nurodyta informacija yra kl […]
8. Už pavėluotą įmokų mokėjimą vartojimo kredito gavėjui taikomos netesybos negali būti didesnės kaip 0,05 procento pradelstos sumokėti sumos už kiekvieną pradelstą dieną […]
20^ straipsnis. Vartojimo kredito sutarčių sudarymo ribojimai
1. Vartojimo kredito sutartis negali būti sudaroma su jaunesniu kaip 18 metų asmeniu.
2. Vartojimo kredito sutartis negali būti sudaroma su neveiksniu tam tikroje srityje asmeniu, ribotai veiksniu tam tikroje srityje asmeniu arba asmeniu, kuris sprendimus  […]
3. Vartojimo kredito sutartys negali būti sudaromos nuo 22 valandos iki 7 valandos.

### 2fea8638033b
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 19 str. 2 d. 16 p. siunčia į 26 str. 5 d. 1 p., o 26 str. 5 d. 1 p. ( vartojimo kredito įstatymas) siunčia atgal į 19 str. 2 d. 16 p.
Reference: „26 straipsnio 5 dalies 1 punktą“ at 19 str. 2 d. 16 p.
The other provision (26 str. 5 d. 1 p.): 1) vartojimo kredito sutarties atsisako per šio straipsnio 1 dalyje nustatytą terminą ir apie tai raštu popieriumi arba kita vartojimo kredito gavėjo pasirinkta ir vartojimo kredito sutartyje nurodyta patvariąja laikmena praneša vartojimo kredito davėjui, vadovaudamasis vartojimo kredito davėjo pagal šio įstatymo 19 straipsnio 2 dalies 16 punktą suteikta informacija;
Adopted / register number of the citing law: Lietuvos Respublikos vartojimo kredito įstatymas

---

## Lietuvos Respublikos papildomo socialinio draudimo pensijų ir valstybinių pensijų indeksavimo 2022 metais įstatymas
Citing article, whole:
3 straipsnis. Papildomo pensijų indeksavimo koeficientai 2022 metais
1. Šio įstatymo 1 straipsnio 2 dalies 1 punkte nurodytoms pensijoms, mokamoms už laikotarpį nuo 2022 m. birželio 1 d. iki 2022 m. gruodžio 31 d., apskaičiuoti Lietuvos Respublikos Valstybinio socialinio draudimo fondo biudžeto 2022 metų rodiklių patvirtinimo įstatyme patvirtinami papildomo socialinio draudimo pensijų indeksavimo koeficientas ir pagal šį koeficientą indeksuoti socialinio draudimo bazinės pensijos ir pensijų apskaitos vieneto vertės dydžiai.
2. Šio įstatymo 1 straipsnio 2 dalies 2 punkte nurodytoms valstybinėms pensijoms, mokamoms už laikotarpį nuo 2022 m. birželio 1 d. iki 2022 m. gruodžio 31 d., apskaičiuoti Lietuvos Respublikos 2022 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatyme patvirtinami:
1) papildomo valstybinių pensijų bazės dydžio indeksavimo koeficientas ir pagal šį koeficientą indeksuotas valstybinių pensijų bazės dydis;
>>> 2) papildomo valstybinių pensijų indeksavimo koeficientas, pagal kurį indeksuojamos pensijos, nurodytos Valstybinių pensijų įstatymo [[1 straipsnio 1 dalies 3 ir 5 punktuose]].

Cited law (Lietuvos Respublikos valstybinių pensijų įstatymas), 1 straipsnis today:
1 straipsnis. Įstatymo paskirtis
1. Šis įstatymas nustato:
1) Lietuvos Respublikos pirmojo ir antrojo laipsnių valstybinių pensijų, nukentėjusiųjų asmenų valstybinių pensijų, Lietuvos Respublikos Prezidento (toliau – Respublikos Prezidentas) sutuoktinio valstybinių pensijų rūšis ir jų skyrimo, apskaičiavimo, mokėjimo sąlygas, tvarką bei dydžio matą;
2) mokslininkų valstybinių pensijų, skiriamų pagal Lietuvos Respublikos mokslininkų valstybinių pensijų laikinąjį įstatymą, (toliau – mokslininkų valstybinės pensijos) dydžio matą;
3) pareigūnų ir karių valstybinių pensijų, skiriamų pagal Lietuvos Respublikos pareigūnų ir karių valstybinių pensijų įstatymą, (toliau – pareigūnų ir karių valstybinės pensijos), mokslininkų valstybinių pensijų ir teisėjų valstybinių pensijų, skiriamų pagal Lietuvos Respublikos teisėjų valstybinių pensijų įstatymą, (toliau – teisėjų valstybinės pensijos) indeksavimą ir šių valstybinių pensijų mokėjimo su kita valstybine pensija tvarką;
4) pirmojo ir antrojo laipsnių valstybinių pensijų, nukentėjusiųjų asmenų valstybinių pensijų, Respublikos Prezidento sutuoktinio valstybinių pensijų, pareigūnų ir karių valstybinių pensijų ir mokslininkų valstybinių pensijų dydžio ribojimą.
2. Šiame įstatyme vartojamos sąvokos suprantamos taip, kaip apibrėžiamos Lietuvos Respublikos valstybinio socialinio draudimo įstatyme, Lietuvos Respublikos socialinio draudimo pensijų įstatyme, Lietuvos Respublikos asmens su negalia teisių apsaugos pagrindų įstatyme ir Lietuvos Respublikos socialinių paslaugų įstatyme.

### 407889b7f1b0
Tool says: the cited place does not exist in the other law.
Details: „1 straipsnio 1 dalies 3 ir 5 punktuose“ → Lietuvos Respublikos valstybinių pensijų įstatymas 1 str. 1 d. 5 p.
Reference: „1 straipsnio 1 dalies 3 ir 5 punktuose“ at 3 str. 2 d. 2 p.
Adopted / register number of the citing law: Lietuvos Respublikos papildomo socialinio draudimo pensijų ir valstybinių pensijų indeksavimo 2022 metais įstatymas

---

## Lietuvos Respublikos finansų rinkos priežiūros sistemos pertvarkos įstatymas
Citing article, whole:
2 straipsnis. Priežiūros institucijų likvidavimas
>>> 1. Lietuvos Respublikos draudimo priežiūros komisijos (toliau – Draudimo priežiūros komisija) likvidatorius yra Draudimo priežiūros komisijos pirmininkas. Lietuvos Respublikos vertybinių popierių komisijos (toliau – Vertybinių popierių komisija) likvidatorius yra Vertybinių popierių komisijos pirmininkas.
2. Priežiūros institucijų likvidatoriai yra atsakingi už sprendimo dėl priežiūros institucijų likvidavimo paskelbimą viešai, pranešimą Juridinių asmenų registrui ir visiems kreditoriams, kaip tai numatyta Lietuvos Respublikos biudžetinių įstaigų įstatymo 15 straipsnio 7 ir 8 dalyse, ir turi kitas įstatymuose ir kituose teisės aktuose nustatytas pareigas ir teises.
3. Nuo šio įstatymo įsigaliojimo Lietuvos Respublikos finansų ministerija įgyvendina priežiūros institucijų savininko ir priežiūros institucijų pirmininkų ir narių darbdavio teises ir pareigas, taip pat ir teisę pakeisti šio straipsnio 1 dalyje nurodytus likvidatorius.

### a4390c552527
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos draudimo priežiūros komisija“, kuri paskutinį teisės aktą registre priėmė 2011-12-28
Register: „Lietuvos Respublikos draudimo priežiūros komisija“ adopted 559 acts, the first 2004-01-08, the last 2011-12-28.
Adopted / register number of the citing law: Lietuvos Respublikos finansų rinkos priežiūros sistemos pertvarkos įstatymas

---

## Dėl amnestijos
Citing article, whole:
6 straipsnis.
¶1 Amnestija netaikoma:
1) asmenims, nuteistiems pagal Lietuvos Respublikos įstatymą „Dėl atsakomybės už Lietuvos gyventojų genocidą“;
2) asmenims, kuriems buvo taikytas 1990 m. gegužės 8 d. Lietuvos Respublikos įstatymas „Dėl amnestijos atstačius nepriklausomą Lietuvos valstybę“ arba 1993 m. birželio 15 d. Lietuvos Respublikos įstatymas „Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą“, arba suteikta malonė;
3) asmenims, kuriems mirties bausmė pakeista laisvės atėmimu iki gyvos galvos, ir asmenims, padariusiems kelis nusikaltimus, jeigu bent dėl vieno iš tų nusikaltimų įstatymas amnestijos nenumato;
4) asmenims, kurie, neatlikę viso teismo paskirtojo bausmės laiko, buvo anksčiau atleisti lygtinai nuo bausmės prieš terminą arba lygtinai paleisti iš laisvės atėmimo vietų ir vėl padarė tyčinį nusikaltimą paskutiniosios neatliktosios bausmės dalies metu;
>>> 5) asmenims, nuteistiems už valstybės išdavimą (Baudžiamojo kodekso 62 straipsnis); šnipinėjimą (Baudžiamojo kodekso [[63 straipsnis]]); kėsinimąsi į Lietuvos Respublikos Prezidento, Seimo nario, Ministro Pirmininko, ministro arba kito pareigūno gyvybę (Baudžiamojo kodekso [[64 straipsnis]]); kėsinimąsi į užsienio valstybės atstovo gyvybę (Baudžiamojo kodekso [[65 straipsnis]]); diversiją (Baudžiamojo kodekso [[66 straipsnis]]); kenkimą (Baudžiamojo kodekso [[67 straipsnis]]); viešus raginimus smurtu pažeisti Lietuvos Respublikos suverenitetą (Baudžiamojo kodekso [[68 straipsnis]]); karo kurstymą (Baudžiamojo kodekso [[69 straipsnis]]); antivalstybinių organizacijų kūrimą ir aktyvų dalyvavimą jų veikloje (Baudžiamojo kodekso [[70 straipsnis]]); banditizmą (Baudžiamojo kodekso 75 straipsnis); masines riaušes (Baudžiamojo kodekso 78 straipsnis); vengimą eilinio šaukimo į tikrąją krašto apsaugos tarnybą (Baudžiamojo kodekso 79 straipsnis); tyčinį nužudymą sunkinančiomis aplinkybėmis (Baudžiamojo kodekso 105 straipsnis); išžaginimą (Baudžiamojo kodekso 118 straipsnio 3 ir 4 dalys); įkaitų paėmimą (Baudžiamojo kodekso 131^1 straipsnis); kėsinimąsi į policininko ar policijos rėmėjo gyvybę (Baudžiamojo kodekso 203^1 straipsnis); nusikalstamo susivienijimo organizavimą, vadovavimą ar dalyvavimą jame (Baudžiamojo kodekso 227^1 straipsnis); asmens terorizavimą (Baudžiamojo kodekso 227^2 straipsnis); šaunamojo ginklo, šaudmenų ar sprogstamųjų medžiagų grobimą (Baudžiamojo kodekso 234^1 straipsnis); radioaktyviųjų medžiagų grobimą (Baudžiamojo kodekso 234^2 straipsnis); nusikalstamų grupių ginklavimą (Baudžiamojo kodekso 234^4 straipsnis); orlaivio nuvarymą (Baudžiamojo kodekso 249^2 straipsnis); plėšimą (Baudžiamojo kodekso 272 straipsnio 3 dalis); turto prievartavimą (Baudžiamojo kodekso 273 straipsnis); sukčiavimą (Baudžiamojo kodekso 274 straipsnio 3 dalis); turto pasisavinimą arba iššvaistymą (Baudžiamojo kodekso 275 straipsnio 3 dalis); turto sunaikinimą arba sužalojimą tyčia (Baudžiamojo kodekso 278 straipsnio 2 dalis); kyšio priėmimą (Baudžiamojo kodekso 282 straipsnis); operacijų su pinigais ir vertybiniais popieriais taisyklių pažeidimą (Baudžiamojo kodekso 329 straipsnis) bei už nusikaltimus, padarytus laisvės atėmimo vietose.

### d6eb62e37c85
Tool says: the reference is older than the law that has this title today.
Details: „63 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „63 straipsnis“ at 6 str. 1 d. 5 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### 50f0db2e4367
Tool says: the reference is older than the law that has this title today.
Details: „64 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „64 straipsnis“ at 6 str. 1 d. 5 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### 888666e20710
Tool says: the reference is older than the law that has this title today.
Details: „65 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „65 straipsnis“ at 6 str. 1 d. 5 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### 0ee5007b0e77
Tool says: the reference is older than the law that has this title today.
Details: „66 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „66 straipsnis“ at 6 str. 1 d. 5 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### 4a273c22efdf
Tool says: the reference is older than the law that has this title today.
Details: „67 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „67 straipsnis“ at 6 str. 1 d. 5 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### 094d45f8a99a
Tool says: the reference is older than the law that has this title today.
Details: „68 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „68 straipsnis“ at 6 str. 1 d. 5 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### d7f3cdc9c704
Tool says: the reference is older than the law that has this title today.
Details: „69 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „69 straipsnis“ at 6 str. 1 d. 5 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### 8c898869a73a
Tool says: the reference is older than the law that has this title today.
Details: „70 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „70 straipsnis“ at 6 str. 1 d. 5 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

---

## Lietuvos Respublikos farmacijos įstatymas
Citing article, long: the part in question whole, the rest shortened:
78 straipsnis. Teisės aktų pripažinimas netekusiais galios
Įsigaliojus šiam įstatymui, netenka galios:
1) Lietuvos Respublikos farmacinės veiklos įstatymas (Žin., 1991, Nr. 6-161);
2) Įstatymas „Dėl Lietuvos Respublikos farmacinės veiklos įstatymo pakeitimo ir papildymo“ (Žin., 1993, Nr. 29-666);
3) Lietuvos Respublikos farmacinės veiklos įstatymo 1, 5, 7, 10, 12, 14, 16, 17, 19, 21, 22, 23, 24 straipsnių pakeitimo ir papildymo 25 straipsniu įstatymas (Žin., 1996, […]
4) Lietuvos Respublikos farmacinės veiklos įstatymo 10, 14 straipsnių pakeitimo ir papildymo įstatymas (Žin., 1997, Nr. 58-1332);
5) Lietuvos Respublikos farmacinės veiklos įstatymo 17, 21, 22, 23, 24 straipsnių pakeitimo įstatymas (Žin., 2000, Nr. 61-1813);
6) Lietuvos Respublikos farmacinės veiklos įstatymo 1, 4, 5, 10, 11, 15, 17, 19, 20 straipsnių pakeitimo ir Įstatymo papildymo 10¹, 17¹ straipsniais įstatymas (Žin., 2002 […]
7) Lietuvos Respublikos farmacinės veiklos įstatymo preambulės, 1, 2, 4, 5, 6, 7, 8, 10¹, 13, 14, 16, 19, 20, 21, 22, 24, 25 straipsnių pakeitimo ir Įstatymo papildymo 10 […]
>>> 8) Lietuvos Respublikos vaistų įstatymas (Žin., 1996, Nr. 116-2701);
9) Lietuvos Respublikos vaistų įstatymo 11 straipsnio pakeitimo įstatymas (Žin., 2000, Nr. 44-1246);
10) Lietuvos Respublikos vaistų įstatymo 3, 4, 5, 6, 8, 9, 10, 11, 12, 13, 14 straipsnių pakeitimo įstatymas (Žin., 2000, Nr. 61-1809);
11) Lietuvos Respublikos vaistų įstatymo 2, 3, 11 straipsnių pakeitimo ir Įstatymo papildymo priedu įstatymas (Žin., 2004, Nr. 68-2373).
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS VALDAS ADAMKUS
Lietuvos Respublikos
2006 m. birželio 22 d.
įstatymo Nr. X-709
priedas
ĮGYVENDINAMI EUROPOS SĄJUNGOS TEISĖS AKTAI
1. 1988 m. gruodžio 21 d. Tarybos direktyva 89/105/EEB dėl priemonių, reglamentuojančių žmonėms skirtų vaistų kainų nustatymą ir šių vaistų įtraukimą į nacionalinių sveikatos draudimo sistemų sritį, skaidrumo (OL 2004 m. specialusis leidimas, 5 skyrius, 1 tomas, p. 345).
2. Neteko galios.
3. 2001 m. lapkričio 6 d. Europos Parlamento ir Tarybos direktyva 2001/83/EB dėl Bendrijos kodekso, reglamentuojančio žmonėms skirtus vaistus (OL 2004 m. specialusis leid […]
4. 2003 m. spalio 8 d. Europos Komisijos direktyva 2003/94/EB, nustatanti žmonėms skirtų vaistų ir tiriamųjų vaistų geros gamybos praktikos principus ir taisykles (teksta […]
5. 2004 m. kovo 31 d. Europos Parlamento ir Tarybos direktyva 2004/24/EB, iš dalies pakeičianti tradiciškai vartojamų žolinių vaistų srityje Direktyvą 200*1/83/EB dėl Ben […]
6. 2004 m. kovo 31 d. Europos Parlamento ir Tarybos direktyva 2004/27/EB, iš dalies keičianti Direktyvą 2001/83/EB dėl Bendrijos kodekso, reglamentuojančio žmonėms skirtu […]
7. 2004 m. kovo 31 d. Europos Parlamento ir Tarybos reglamentas (EB) Nr. 726/2004, nustatantis Bendrijos leidimų dėl žmonėms skirtų ir veterinarinių vaistų išdavimo ir pr […]
8. 2005 m. balandžio 8 d. Europos Komisijos direktyva 2005/28/EB, nustatanti geros klinikinės praktikos, susijusios su tiriamaisiais žmonėms skirtais vaistais, principus  […]
9. 2008 m. lapkričio 24 d. Komisijos reglamentas (EB) Nr. 1234/2008 dėl žmonėms skirtų vaistų rinkodaros leidimų sąlygų keitimo nagrinėjimo su paskutiniais pakeitimais, p […]
10. 2011 m. kovo 9 d. Europos Parlamento ir Tarybos direktyva 2011/24/ES dėl pacientų teisių į tarpvalstybines sveikatos priežiūros paslaugas įgyvendinimo (OL 2011 L 88,  […]
11. 2014 m. balandžio 16 d. Europos Parlamento ir Tarybos reglamentas (ES) Nr. 536/2014 dėl žmonėms skirtų vaistų klinikinių tyrimų, kuriuo panaikinama Direktyva 2001/20/ […]
12. 2015 m. spalio 2 d. Komisijos deleguotasis reglamentas (ES) 2016/161, kuriuo nustatomos išsamios apsaugos priemonių ant žmonėms skirtų vaistų pakuotės naudojimo taisy […]
Priedo pakeitimai:
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
FARMACIJOS ĮSTATYMO 8 STRAIPSNIO PAPILDYMO ĮSTATYMAS
2.
Lietuvos Respublikos Seimas, Įstatymas
FARMACIJOS ĮSTATYMO 1, 2, 60, 62, 74 STRAIPSNIŲ, PENKIOLIKTOJO SKIRSNIO PAVADINIMO, ĮSTATYMO PRIEDO PAKEITIMO, ĮSTATYMO PAPILDYMO 24(1) STRAIPSNIU IR TRYLIKTOJO SKIRSNIO, […]
Šio įstatymo 1, 2, 4, 6, 7 ir 8 straipsniai įsigalioja po 6 mėnesių nuo šio įstatymo paskelbimo leidinyje „Valstybės žinios“.
Iki šio įstatymo įsigaliojimo išduoti medicininės paskirties produktų registracijos pažymėjimai galioja iki termino, kuriam jie išduoti, pabaigos arba kol jų galiojimas n […]
Šio įstatymo 3 straipsnyje išdėstytas 24^1 straipsnis, išskyrus jo 4 dalį, įsigalioja 2009 m. liepos 1 d.
3.
Lietuvos Respublikos Seimas, Įstatymas
FARMACIJOS ĮSTATYMO 2, 35, 36, 39, 46, 58 IR 59 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šio įstatymo atitaisymas skelbtas: Žin., 2010, Nr. 3 (2010-01-09)
4.
Lietuvos Respublikos Seimas, Įstatymas
FARMACIJOS ĮSTATYMO DVYLIKTOJO SKIRSNIO PAVADINIMO PAKEITIMO IR ĮSTATYMO PAPILDYMO 59(1) STRAIPSNIU ĮSTATYMAS
Šis įstatymas, išskyrus šio straipsnio 2 dalį, įsigalioja 2010 m. balandžio 1 d.
5.
Lietuvos Respublikos Seimas, Įstatymas
FARMACIJOS ĮSTATYMO 51 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šis įstatymas, išskyrus šio straipsnio 2 dalį, įsigalioja 2011 m. gegužės 1 d.
6.
Lietuvos Respublikos Seimas, Įstatymas
FARMACIJOS ĮSTATYMO 2, 4, 9, 12, 14, 17, 20, 23, 27, 33, 39, 55, 57, 62, 64 STRAIPSNIŲ PAKEITIMO IR ĮSTATYMO PRIEDO PAPILDYMO ĮSTATYMAS
Šis įstatymas, išskyrus šio straipsnio 2 dalį, įsigalioja 2012 m. sausio 1 d.
Galiojantys lygiagretaus vaistinio preparato importo leidimai, išduoti iki šio įstatymo įsigaliojimo datos, pripažįstami galiojančiais neterminuotai.
7.
Lietuvos Respublikos Seimas, Įstatymas
FARMACIJOS ĮSTATYMO 51 STRAIPSNIO PAPILDYMO IR PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2011 m. rugsėjo 1 d.
8.
Lietuvos Respublikos Seimas, Įstatymas
FARMACIJOS ĮSTATYMO 2, 19, 42, 43 STRAIPSNIŲ PAKEITIMO IR 44, 45, 46, 47 STRAIPSNIŲ PRIPAŽINIMO NETEKUSIAIS GALIOS ĮSTATYMAS
Šis įstatymas, išskyrus 10 straipsnį, įsigalioja 2012 m. sausio 1 d.
9.
Lietuvos Respublikos Seimas, Įstatymas
FARMACIJOS ĮSTATYMO 2, 4, 5, 7, 35, 39, 76 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šis įstatymas, išskyrus 5 straipsnio 1 dalį ir šio straipsnio 3 dalį, įsigalioja po trijų mėnesių nuo šio įstatymo paskelbimo leidinyje „Valstybės žinios“.
Šio įstatymo 5 straipsnio 1 dalis įsigalioja 2016 m. sausio 1 d.
10.
Lietuvos Respublikos Seimas, Įstatymas
FARMACIJOS ĮSTATYMO 57 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2014 m. sausio 1 d.
11.
Lietuvos Respublikos Seimas, Įstatymas
FARMACIJOS ĮSTATYMO 2, 8, 10, 12, 14, 15, 17, 18, 35, 62, 64, 66, 67, 69 STRAIPSNIŲ, VIENUOLIKTOJO SKIRSNIO, ĮSTATYMO PRIEDO PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šis įstatymas, išskyrus 9 straipsnį ir šio straipsnio 7 dalį, įsigalioja 2013 m. sausio 1 d.
Šio įstatymo 9 straipsnis įsigalioja 2013 m. gegužės 1 d.
12.
Lietuvos Respublikos Seimas, Įstatymas
FARMACIJOS ĮSTATYMO 2, 8, 15, 19, 24, 24(1), 25, 26, 27, 29, 30, 31, 32, 33, 34, 35, 39, 40, 66, 69, 73 STRAIPSNIŲ, SEPTINTOJO SKIRSNIO PAVADINIMO, KETURIOLIKTOJO SKIRSNI […]
Šis įstatymas įsigalioja 2013 m. liepos 1 d.
Įstatymo įgyvendinimas:
1. Šio įstatymo 2 straipsnio 1 dalyje išdėstytos Lietuvos Respublikos farmacijos įstatymo (toliau – Farmacijos įstatymas) 8 straipsnio 81 dalies, 12 straipsnyje išdėstyto […]
2. Lietuvos Respublikoje įsisteigę asmenys, kurie vykdė veikliųjų medžiagų gamybą, platinimą ar importą iš trečiųjų šalių iki šio įstatymo įsigaliojimo, turi pateikti pra […]
3. Šio įstatymo 6 straipsnyje išdėstytos Farmacijos įstatymo 241 straipsnio 4, 5, 6 dalių nuostatos ir 11 straipsnio 4 dalyje išdėstytos Farmacijos įstatymo 27 straipsnio […]
4. Šio įstatymo 14 straipsnio 2 dalyje išdėstytas Farmacijos įstatymo 30 straipsnio 1 dalies reikalavimas asmenims, kurie turi muitinės prižiūrimų prekių saugojimo vietas […]
5. Lietuvos Respublikoje veiklos vietą ir kontaktinius duomenis turintys asmenys, kurie vykdė vaistinių preparatų prekybos tarpininkavimo veiklą iki šio įstatymo įsigalio […]
6. Šio įstatymo 21 straipsnyje išdėstytos Farmacijos įstatymo 35(1) straipsnio nuostatos taikomos po vienų metų nuo Europos Komisijos įgyvendinamojo akto, nurodyto Direkt […]
7. Valstybinė vaistų kontrolės tarnyba prie Lietuvos Respublikos sveikatos apsaugos ministerijos iki 2013 m. liepos 22 d. praneša Europos Komisijai informaciją apie šio į […]
8. Sveikatos apsaugos ministras ne vėliau kaip per 3 metus nuo šio straipsnio 2 dalyje nurodyto Europos Komisijos deleguotojo akto paskelbimo parengia ir patvirtina teisė […]
9. Sveikatos apsaugos ministras ne vėliau kaip per vienus metus nuo šio straipsnio 7 dalyje nurodyto Europos Komisijos įgyvendinamojo akto paskelbimo parengia ir patvirti […]
10. Sveikatos apsaugos ministras iki šio įstatymo įsigaliojimo priima šio įstatymo įgyvendinamuosius teisės aktus.
13.
Lietuvos Respublikos Seimas, Įstatymas
FARMACIJOS ĮSTATYMO 15, 56(1), 69 STRAIPSNIŲ IR PRIEDO PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2013 m. gruodžio 1 d.
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 57 straipsnio pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 2, 15, 19, 23, 24, 51, 75 straipsnių pakeitimo ir Įstatymo papildymo šeštuoju-1 skirsniu įstatymas
3.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 1, 2, 8, 9, 11, 12, 13, 14, 15, 17, 18, 20, 25, 27, 29, 33, 34, 35, 35-1, 36, 40, 48, 49, 51, 52, 53, 54, 55, 55-1, 56, […]
4.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo 2, 4, 5, 7, 35, 39, 76 straipsnių pakeitimo ir papildymo įstatymo Nr. XI-2017 8 straipsnio pakeitimo įstatymas
5.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 2, 8, 36 ir 39 straipsnių pakeitimo įstatymas
6.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 2, 8, 10, 35 straipsnių ir Įstatymo priedo pakeitimo įstatymas
7.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 2, 7 ir 35 straipsnių pakeitimo įstatymas
8.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 58, 59 straipsnių pakeitimo ir Įstatymo papildymo 59-2 straipsniu įstatymas
9.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 2, 4, 5, 7, 8, 19, 20, 21, 22, 23, 24, 24-2, 25, 26, 27, 29, 29-3, 29-4, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41 […]
10.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 2, 8, 24, 25, 29-2, 29-3 ir 33 straipsnių pakeitimo įstatymas
11.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 2 ir 35 straipsnių pakeitimo įstatymas
12.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 57 straipsnio pakeitimo įstatymas
13.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 61 ir 63 straipsnių pakeitimo įstatymas
14.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 8, 15, 17 ir 33 straipsnių pakeitimo įstatymas
15.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 2, 57 ir 59 straipsnių pakeitimo įstatymas
16.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 38 straipsnio pakeitimo įstatymas
17.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 8 straipsnio pakeitimo įstatymas
18.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 50 ir 51 straipsnių pakeitimo įstatymas
19.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 2, 8, 19, 24, 25, 26, 27, 29, 33, 61, 62, 64, 65 straipsnių ir priedo pakeitimo ir ketvirtojo skirsnio pripažinimo nete […]
20.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 2, 8, 19, 24, 25, 26, 27, 29, 33, 61, 62, 64, 65 straipsnių ir priedo pakeitimo ir ketvirtojo skirsnio pripažinimo nete […]
21.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 2, 8, 19, 33, 35, 35-1, 59-1, 68-1 straipsnių pakeitimo ir Įstatymo papildymo aštuntuoju-1 skirsniu įstatymas
22.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 2, 8, 19, 24, 25, 26, 27, 29, 33, 61, 62, 64, 65 straipsnių ir priedo pakeitimo ir ketvirtojo skirsnio pripažinimo nete […]
23.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 2, 8, 19, 33, 35, 35-1, 59-1, 68-1 straipsnių pakeitimo ir Įstatymo papildymo aštuntuoju-1 skirsniu įstatymo Nr. XIII-1 […]
24.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 2, 8, 15, 17, 27, 33, 35, 36, 39, 48, 57 straipsnių ir priedo pakeitimo ir Įstatymo papildymo 65-1 straipsniu įstatymas
25.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 10 straipsnio pakeitimo įstatymas
26.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 58 straipsnio pakeitimo įstatymas
27.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 2, 51 straipsnių pakeitimo ir Įstatymo papildymo 51-1 straipsniu įstatymas
28.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 8 straipsnio pakeitimo įstatymas
29.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 20 straipsnio pakeitimo įstatymas
30.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 57 straipsnio pakeitimo įstatymas
31.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 2 ir 8 straipsnių pakeitimo įstatymas
32.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 2 ir 8 straipsnių pakeitimo įstatymo Nr. XIII-2763 3 straipsnio pakeitimo įstatymas
33.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo 2, 4, 5, 7, 35, 39, 76 straipsnių pakeitimo ir papildymo įstatymo Nr. XI-2017 8 straipsnio pakeitimo įstatymas
34.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 8, 57 ir 59 straipsnių pakeitimo įstatymas
35.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 1, 2, 42, 75 straipsnių pakeitimo ir septynioliktojo skirsnio pripažinimo netekusiu galios įstatymas
36.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 2, 8, 57 ir 59 straipsnių pakeitimo įstatymas
37.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 2 straipsnio pakeitimo įstatymas
38.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo 2, 4, 5, 7, 35, 39, 76 straipsnių pakeitimo ir papildymo įstatymo Nr. XI-2017 5 straipsnio pakeitimo įstatymas
39.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 35 straipsnio pakeitimo įstatymas
40.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 2, 8, 11, 15, 17, 24, 28, 30, 33, 39, 55-1, 57, 59, 59-2 ir 61 straipsnių pakeitimo įstatymas
41.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 2, 8 ir 59-2 straipsnių pakeitimo įstatymas
42.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 39 straipsnio pakeitimo įstatymas
43.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos farmacijos įstatymo Nr. X-709 2, 9, 56 straipsnių ir priedo pakeitimo įstatymas

### 74dce4a9ff60
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2006-07-18: Lietuvos Respublikos vaistų įstatymas
Register: the cited law is not in force since 2006-07-18.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos vaistų įstatymas; būsena – negalioja; priimtas 1996-11-19; įsigaliojo 1997-01-01; nebegalioja nuo 2006-07-18 (https://e-tar.lt/portal/lt/legalAct/TAR.DED6F61055E5). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos farmacijos įstatymas

---

## Lietuvos Respublikos akcinės bendrovės Lietuvos akcinio inovacinio banko prievolių banko kreditoriams įvykdymo bei jo turto perėmimo įstatymas
Citing article, whole:
9 straipsnis. Baigiamosios nuostatos
1. Šio įstatymo reguliuojamiems santykiams kitų teisės aktų normos taikomos tiek, kiek jos neprieštarauja šiam įstatymui.
2. Šio įstatymo galiojimo laikotarpiu LAIB negali būti keliama bankroto byla.
3. Įsigaliojus šiam įstatymui, pripažinti netekusiais galios:
1) Lietuvos Respublikos įstatymą “Dėl akcinių bendrovių “Lietuvos akcinis inovacinis bankas” ir “Litimpeks” bankas” (Žin., 1995, Nr.107-2410);
>>> 2) Lietuvos Respublikos įstatymo “Dėl akcinių bendrovių “Lietuvos akcinis inovacinis bankas” ir “Litimpeks” bankas” įgyvendinimo įstatymą (Žin., 1996, Nr.59-1405).
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS ALGIRDAS BRAZAUSKAS
____________
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS AKCINĖS BENDROVĖS LIETUVOS AKCINIO INOVACINIO BANKO PRIEVOLIŲ BANKO KREDITORIAMS ĮVYKDYMO BEI JO TURTO PERĖMIMO ĮSTATYMO 2, 3, 4, 7 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
2.
Lietuvos Respublikos Seimas, Įstatymas
AKCINĖS BENDROVĖS LIETUVOS AKCINIO INOVACINIO BANKO PRIEVOLIŲ BANKO KREDITORIAMS ĮVYKDYMO BEI JO TURTO PERĖMIMO ĮSTATYMO 3, 4 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
3.
Lietuvos Respublikos Seimas, Įstatymas
AKCINĖS BENDROVĖS LIETUVOS AKCINIO INOVACINIO BANKO PRIEVOLIŲ BANKO KREDITORIAMS ĮVYKDYMO BEI JO TURTO PERĖMIMO ĮSTATYMO 4 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja po 3 mėnesių nuo jo paskelbimo „Valstybės žiniose“.
4.
Lietuvos Respublikos Seimas, Įstatymas
AKCINĖS BENDROVĖS LIETUVOS AKCINIO INOVACINIO BANKO PRIEVOLIŲ BANKO KREDITORIAMS ĮVYKDYMO BEI JO TURTO PERĖMIMO ĮSTATYMO 4 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja po 1 mėnesių nuo jo paskelbimo „Valstybės žiniose“.
*** Pabaiga ***
Redagavo: Aušra Bodin (2006-07-01)
[email protected]

### f5b2cb8edbea
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 1997-04-24: Lietuvos Respublikos įstatymo "Dėl akcinių bendrovių Lietuvos akcinis inovacinis bankas ir "Litimpeks" bankas"
Register: the cited law is not in force since 1997-04-24.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įstatymo "Dėl akcinių bendrovių Lietuvos akcinis inovacinis bankas ir "Litimpeks" bankas" įgyvendinimo įstatymas; būsena – negalioja; priimtas 1996-06-18; įsigaliojo 1996-06-22; nebegalioja nuo 1997-04-24 (https://e-tar.lt/portal/lt/legalAct/TAR.01ED883999E7). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos akcinės bendrovės Lietuvos akcinio inovacinio banko prievolių banko kreditoriams įvykdymo bei jo turto perėmimo įstatymas

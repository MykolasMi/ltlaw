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
20. Atlikdama rinkos tyrimą, kurio metu sprendžia, ar ūkio subjektas turi didelę įtaką atitinkamoje rinkoje, ir nustato įpareigojimus didelę įtaką atitinkamoje rinkoje tu […]
>>> 21. Jeigu Ryšių reguliavimo tarnyba, vertindama pokyčių, įskaitant naujus bendro investavimo susitarimus, atitinkamose rinkose galimą poveikį konkurencijos elektroninių ryšių srityje sąlygoms, nustato, kad tie pokyčiai nėra tokie svarbūs, kad reikėtų šiame straipsnyje nustatyta tvarka atlikti naują atitinkamos rinkos tyrimą, ji nedelsdama įvertina, ar būtina peržiūrėti ūkio subjektams, turintiems didelę įtaką atitinkamoje rinkoje, nustatytus įpareigojimus ir juos pakeisti, panaikinti ar nustatyti naujus, siekiant užtikrinti, kad įpareigojimai atitiktų šio įstatymo 17 straipsnio 6 dalyje nurodytus kriterijus. Įpareigojimai ūkio subjektams, turintiems didelę įtaką atitinkamoje rinkoje, nustatomi, keičiami ir (arba) panaikinami šiame straipsnyje ir šio įstatymo [[17 straipsnyje]] nustatyta tvarka ir sąlygomis.

### d80b93060b0a
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 16 str. 21 d. siunčia į 17 str., o 17 str. 12 d. ( elektroninių ryšių įstatymas) siunčia atgal į 16 str.
Reference: „17 straipsnyje“ at 16 str. 21 d.
The other provision (17 str. 12 d.): Ryšių reguliavimo tarnyba, nustačiusi, kad ūkio subjektas, turintis didelę įtaką atitinkamoje didmeninėje rinkoje, nebeatitinka šio straipsnio 9 dalyje nurodytų kriterijų, peržiūri tokiam ūkio subjektui pagal šio straipsnio 10 dalį nustatytus įpareigojimus šio įstatymo 16 straipsnyje ir šiame straipsnyje nustatyta tvarka ir sąlygomis ir turi teisę nustatyti šio straipsnio 4 dalyje bei šio įstatymo 18–22 ir 24straipsniuose nurodytus įpareigojimus.
Adopted / register number of the citing law: Lietuvos Respublikos elektroninių ryšių įstatymas

---

## Lietuvos Respublikos įstatymas dėl darbuotojų dalyvavimo priimant sprendimus Europos kooperatinėse bendrovėse
Citing article, whole:
3 straipsnis. Pagrindinės šio įstatymo sąvokos
1. Centrinė vadovybė – kompetentingas Europos kooperatinės bendrovės administravimo arba valdymo organas.
2. Dalyvaujančio juridinio asmens ar Europos kooperatinės bendrovės kontroliuojamoji bendrovė – juridinis asmuo, kuriam dalyvaujantis juridinis asmuo ar Europos kooperatinė bendrovė gali daryti lemiamą įtaką, kaip tai apibrėžta Lietuvos Respublikos Europos darbo tarybų įstatymo 4 straipsnyje.
3. Dalyvavimas – darbuotojų atstovų įtaka Europos kooperatinės bendrovės ir kitų Europos kooperatinės bendrovės steigime dalyvaujančių juridinių asmenų valdymui, kuri įgyvendinama per teisę rinkti, skirti Europos kooperatinės bendrovės, taip pat kitų steigime dalyvaujančių juridinių asmenų administravimo ar priežiūros organo narius, siūlyti juos skirti ir (ar) nepritarti jų paskyrimui.
>>> 4. Darbuotojų atstovai – Europos kooperatinės bendrovės, steigime dalyvaujančio juridinio asmens arba susijusios kontroliuojamosios bendrovės ar susijusio padalinio, taip pat steigime dalyvaujančio fizinio asmens darbuotojų atstovai; Lietuvos Respublikoje buveinę turinčio juridinio asmens ar padalinio, veikiančio Lietuvos Respublikoje, arba Lietuvos Respublikoje nuolatinę gyvenamąją vietą turinčio steigime dalyvaujančio fizinio asmens darbuotojų atstovai – kaip reglamentuota Lietuvos Respublikos darbo kodekso [[19 straipsnyje]]. Kitoje valstybėje narėje buveinę turinčių juridinių asmenų, taip pat kitoje valstybėje narėje veikiančių susijusių padalinių, kitoje valstybėje narėje nuolatinę gyvenamąją vietą turinčių steigime dalyvaujančių fizinių asmenų darbuotojų atstovai – kaip jie apibūdinti pagal tų valstybių narių teisės aktus ir (ar) nusistovėjusią tvarką. Šiame įstatyme numatytais atvejais darbuotojų atstovu laikomas ir šio įstatymo nustatyta tvarka sudaryta Europos kooperatinės bendrovės darbo taryba, Europos kooperatinės bendrovės darbo tarybos komitetas ar specialusis derybų komitetas.
5. Darbuotojų dalyvavimas priimant sprendimus – bet koks būdas, įskaitant informavimą, konsultavimą ir dalyvavimą, kuriuo darbuotojų atstovai gali paveikti jos kontroliuojamosiose bendrovėse, susijusiose kontroliuojamosiose bendrovėse ar susijusiuose padaliniuose priimamus sprendimus.
6. Europos kooperatinė bendrovė – pagal 2003 m. liepos 22 d. Tarybos reglamentą (EB) Nr. 1435/2003 dėl Europos kooperatinės bendrovės (SCE) statuto įsteigtas juridinis asmuo.
7. Europos kooperatinės bendrovės darbo taryba – šio įstatymo nustatyta tvarka sudarytas darbuotojams atstovaujantis organas, per kurį įgyvendinama Europos kooperatinės bendrovės, jos kontroliuojamųjų bendrovių ar padalinių darbuotojų teisė į informavimą, konsultavimą ir dalyvavimą. Pagal šį įstatymą Europos kooperatinės bendrovės darbo taryba taip pat laikoma ir remiantis kitos valstybės narės teisės aktais įsteigtas atstovaujamasis organas, per kurį įgyvendinama kitoje valstybėje narėje įsteigtos Europos kooperatinės bendrovės, jos kontroliuojamųjų bendrovių ar padalinių darbuotojų teisė į informavimą, konsultavimą ir dalyvavimą.
8. Informavimas – informacijos (duomenų) perdavimas klausimais, susijusiais su pačia Europos kooperatine bendrove ir (ar) kuria nors iš jos kontroliuojamųjų bendrovių, padalinių, esančių kitoje valstybėje narėje, arba klausimais, kurie viršija sprendimus priimančių organų įgaliojimus vienoje valstybėje narėje, Europos kooperatinės bendrovės darbo tarybai, Europos kooperatinės bendrovės darbo tarybos komitetui ir (ar) darbuotojų atstovams, siekiant supažindinti juos su reikalo esme.
9. Kito lygmens vadovybė – Europos kooperatinės bendrovės kontroliuojamosios bendrovės administravimo ar valdymo organas arba Europos kooperatinės bendrovės padalinio ar Europos kooperatinės bendrovės kontroliuojamosios bendrovės padalinio vadovas.
10. Kompetentingas steigime dalyvaujančių asmenų organas – steigime dalyvaujančių juridinių asmenų administravimo ar valdymo organų bei steigime dalyvaujančių fizinių asmenų susitarimu sudarytas organas deryboms su specialiuoju derybų komitetu dėl darbuotojų dalyvavimo priimant sprendimus.
11. Konsultavimas – pasikeitimas nuomonėmis ir dialogo tarp Europos kooperatinės bendrovės darbo tarybos, Europos kooperatinės bendrovės darbo tarybos komiteto ir (ar) darbuotojų atstovų ir centrinės vadovybės ar kito lygmens vadovybės užmezgimas bei plėtojimas.
12. Specialusis derybų komitetas – pagal šio įstatymo nuostatas sudarytas organas deryboms su kompetentingu steigime dalyvaujančių asmenų organu arba įregistruotos Europos kooperatinės bendrovės centrine vadovybe dėl darbuotojų dalyvavimo priimant sprendimus Europos kooperatinėje bendrovėje.
13. Steigime dalyvaujantis fizinis asmuo – fizinis asmuo, tiesiogiai dalyvaujantis Europos kooperatinės bendrovės steigime.
14. Steigime dalyvaujantis juridinis asmuo – kooperatinė bendrovė (kooperatyvas) ar kitas juridinis asmuo, tiesiogiai dalyvaujantis Europos kooperatinės bendrovės steigime.
15. Susijusi kontroliuojamoji bendrovė ar susijęs padalinys – steigime dalyvaujančio juridinio asmens kontroliuojamoji bendrovė arba padalinys, kurie taps steigiamos Europos kooperatinės bendrovės kontroliuojamąja bendrove ar padaliniu.
16. Valstybė narė – Europos Sąjungos valstybė narė, taip pat prie Europos ekonominės erdvės susitarimo prisijungusi valstybė.
ANTRASIS SKIRSNIS
DARBUOTOJŲ DALYVAVIMO PRIIMANT SPRENDIMUS EUROPOS KOOPERATINĖJE BENDROVĖJE PAGRINDAI

### 9424b8af58d6
Tool says: the reference is older than the law that has this title today.
Details: „19 straipsnyje“ → Lietuvos Respublikos darbo kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas darbo kodekso
Reference: „19 straipsnyje“ at 3 str. 4 d.
Register: the law that has this title today is in force since 2017-07-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos darbo kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas; būsena – galioja; priimtas 2016-09-14; įsigaliojo 2017-07-01; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/f6d686707e7011e6b969d7ae07280e89). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl darbuotojų dalyvavimo priimant sprendimus Europos kooperatinėse bendrovėse

---

## Lietuvos Respublikos bankų įstatymas
Citing article, long: the part in question whole, the rest shortened:
56^8^ straipsnis. Pranešimas apie jungimą ar skaidymą ir jungimo ar skaidymo vertinimas
>>> 1. Jungimą ar skaidymą vykdantys bankas, finansų kontroliuojančioji bendrovė ar mišrios veiklos finansų kontroliuojančioji įmonė, kurioms taikomas Įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymo [[12^1 straipsnio 1 dalyje]] nustatytas reikalavimas dėl įrašymo į Finansų kontroliuojančiųjų bendrovių ir mišrios veiklos finansų kontroliuojančiųjų įmonių viešąjį sąrašą, vadovaudamiesi Komisijos deleguotojo reglamento, priimamo pagal Direktyvos 2013/36/ES 27b straipsnio 7 dalies c punktą, nustatyta tvarka, privalo apie tai pranešti priežiūros institucijai, kuri bus atsakinga už subjektų, įsteigtų įvykdžius tokį jungimą ar skaidymą, priežiūrą, patvirtinę reorganizavimo sąlygų projektą ir prieš užbaigdami jungimą ar skaidymą.
2. Šio straipsnio 1 dalyje nurodyti subjektai kartu su pranešimu apie jungimą ar skaidymą priežiūros institucijai, nurodytai šio straipsnio 1 dalyje, pateikia jungimo ar  […]
3. Jeigu ketinama atlikti šio straipsnio 1 dalyje nurodytų subjektų skaidymą, priežiūros institucija, kuriai turi būti pranešama apie skaidymą ir kuri yra atsakinga už sk […]
4. Jeigu ketinama atlikti jungimą, kuriame dalyvauja tik tos pačios finansinės grupės subjektai, nurodyti šio straipsnio 1 dalyje, įskaitant kredito įstaigų grupę, kurią  […]
>>> 5. Vertinimas pagal šio Įstatymo 56^9 straipsnį neatliekamas, kai jungimui ar skaidymui atlikti reikia gauti licenciją pagal šio Įstatymo 9 straipsnį arba reikalingas įrašymas į Finansų kontroliuojančiųjų bendrovių ir mišrios veiklos finansų kontroliuojančiųjų įmonių viešąjį sąrašą, nurodytą Įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymo [[12^1 straipsnio 1 dalyje]].
6. Priežiūros institucija raštu patvirtina šio straipsnio 1 dalyje nurodyto pranešimo arba jau pateiktų dokumentų ir (ar) duomenų, būtinų jungimo ar skaidymo vertinimui a […]
7. Priežiūros institucija turi teisę raštu prašyti pateikti jau pateiktus dokumentus ir (ar) duomenis, būtinus jungimo ar skaidymo vertinimui atlikti, patikslinančius pap […]
8. Vertinimo laikotarpio trukmės skaičiavimas sustabdomas tą dieną, kurią priežiūros institucija pateikia prašymą dėl patikslinančių papildomų dokumentų ir (ar) duomenų p […]
9. Priežiūros institucija gali pratęsti šio straipsnio 8 dalyje nurodytą vertinimo laikotarpio trukmės skaičiavimo sustabdymą ne ilgiau kaip iki 30 darbo dienų, jeigu:
1) bent vienas iš šio straipsnio 1 dalyje nurodytų subjektų yra įsisteigęs ne Europos Sąjungos valstybėje narėje arba jo veikla reglamentuojama ne Europos Sąjungos valsty […]
2) norint atlikti vertinimą, būtina apsikeisti informacija su institucijomis, atsakingomis už šio straipsnio 1 dalyje nurodytų subjektų priežiūrą pagal Pinigų plovimo ir  […]
10. Jeigu jungimas ar skaidymas laikomas sandoriu, galinčiu daryti įtaką sisteminei rizikai, kaip nurodyta šio Įstatymo 77^1 straipsnyje, šio straipsnio 1 dalyje nurodyti […]
11. Priežiūros institucija per 2 darbo dienas nuo vertinimo pabaigos dienos apie tai raštu informuoja šio straipsnio 1 dalyje nurodytus subjektus, pateikdama sprendimą pr […]
12. Jeigu atliekant jungimą ar skaidymą dalyvauja tik tos pačios finansinės grupės subjektai, nurodyti šio straipsnio 1 dalyje, o priežiūros institucija per šio straipsni […]
13. Priežiūros institucija sprendime pritarti jungimui ar skaidymui turi teisę nustatyti terminą, per kurį turi būti atliktas jungimas ar skaidymas. Įgyvendinant šios dal […]

### d887760d8335
Tool says: the reference is older than the law that has this title today.
Details: „12^1 straipsnio 1 dalyje“ → Lietuvos Respublikos įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymas įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymo
Reference: „12^1 straipsnio 1 dalyje“ at 56^8 str. 1 d.
Register: the law that has this title today is in force since 2004-08-11.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymas; būsena – galioja; priimtas 2004-07-15; įsigaliojo 2004-08-11; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2C94E75C224B). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos bankų įstatymas

### 9ab8fc6a3965
Tool says: the reference is older than the law that has this title today.
Details: „12^1 straipsnio 1 dalyje“ → Lietuvos Respublikos įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymas įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymo
Reference: „12^1 straipsnio 1 dalyje“ at 56^8 str. 5 d.
Register: the law that has this title today is in force since 2004-08-11.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymas; būsena – galioja; priimtas 2004-07-15; įsigaliojo 2004-08-11; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2C94E75C224B). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos bankų įstatymas

---

## Lietuvos Respublikos juridinių asmenų nemokumo įstatymas
Citing article, whole:
159 straipsnis. Pereinamosios nuostatos dėl nemokumo administratoriaus
>>> 1. Asmenys, turintys teisę teikti tik įmonių bankroto administravimo paslaugas pagal Įmonių bankroto įstatymą arba tik įmonių restruktūrizavimo paslaugas pagal Įmonių restruktūrizavimo įstatymą, nuo 2022 m. sausio 1 d. neturi teisės būti paskirti nemokumo administratoriais.
>>> 2. Asmenys, turintys teisę teikti tik įmonių bankroto administravimo paslaugas pagal Įmonių bankroto įstatymą, galės būti paskirti administruoti tik juridinio asmens bankroto procesą, o asmenys, turintys teisę teikti tik įmonių restruktūrizavimo paslaugas pagal Įmonių restruktūrizavimo įstatymą, galės būti paskirti administruoti tik juridinio asmens restruktūrizavimo procesą 2 metus nuo 2020 m. sausio 1 d.
>>> 3. Asmenys, turintys teisę teikti tik įmonių bankroto administravimo paslaugas pagal Įmonių bankroto įstatymą arba tik įmonių restruktūrizavimo paslaugas pagal Įmonių restruktūrizavimo įstatymą, tęsia juridinių asmenų nemokumo procesų, kurių administratoriais jie yra paskirti iki 2019 m. gruodžio 31 d., administravimą iki teismo nutarties nutraukti juridinio asmens nemokumo bylą arba teismo sprendimo dėl juridinio asmens pabaigos ar juridinio asmens restruktūrizavimo pabaigos įsiteisėjimo dienos, bet ne ilgiau kaip iki 2021 m. gruodžio 31 d.
4. Nepriekaištingos reputacijos reikalavimas fiziniam asmeniui, nustatytas šio įstatymo 120 straipsnio 1 dalies 5 punkte, taikomas, kai teisė juridiniam asmeniui administruoti nemokumo procesus panaikinama po 2020 m. sausio 1 d.
5. Reikalavimas nemokumo administratoriui fiziniam asmeniui verstis viena iš šiame įstatyme nustatytų veiklos formų taikomas administruojant nemokumo procesus, kurių administratoriumi jis yra paskirtas nuo 2020 m. sausio 1 d.

### aea0385dfd2e
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2020-01-01: Lietuvos Respublikos įmonių bankroto įstatymas
Register: the cited law is not in force since 2020-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įmonių bankroto įstatymas; būsena – negalioja; priimtas 2001-03-20; įsigaliojo 2001-07-01; nebegalioja nuo 2020-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.0808D5C392B2). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos juridinių asmenų nemokumo įstatymas

### 21f0af1b64fe
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2020-01-01: Lietuvos Respublikos įmonių bankroto įstatymas
Register: the cited law is not in force since 2020-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įmonių bankroto įstatymas; būsena – negalioja; priimtas 2001-03-20; įsigaliojo 2001-07-01; nebegalioja nuo 2020-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.0808D5C392B2). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos juridinių asmenų nemokumo įstatymas

### 6ee7f9dbc819
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2020-01-01: Lietuvos Respublikos įmonių bankroto įstatymas
Register: the cited law is not in force since 2020-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įmonių bankroto įstatymas; būsena – negalioja; priimtas 2001-03-20; įsigaliojo 2001-07-01; nebegalioja nuo 2020-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.0808D5C392B2). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos juridinių asmenų nemokumo įstatymas

---

## Lietuvos Respublikos Lietuvos kultūros tarybos įstatymas
Citing article, whole:
8 straipsnis. Tarybos narių susirinkimo rinkimai
1. Tarybos narių susirinkimo rinkimus kultūros ministro nustatyta tvarka organizuoja Kultūros ministerija.
2. Kandidatus į Tarybos narių susirinkimo narius išrenka kultūros ir meno organizacijų deleguojami rinkėjai.
3. Po du rinkėjus Kultūros ministerijai deleguoja: Lietuvos kultūros ir meno taryba, Lietuvos meno kūrėjų asociacija, asociacija „Kultūros savivaldos kolegija“. Vieną kartu išrinktą rinkėją deleguoja tautinių mažumų (bendrijų) atstovai. Vieną rinkėją, kuris negali būti valstybės tarnautojas, deleguoja kultūros ministras.
4. Lietuvos bibliotekininkų draugija, Lietuvos muziejų asociacija ir Lietuvos kultūros centrų asociacija deleguoja du kartu išrinktus rinkėjus.
5. Šio straipsnio 3 ir 4 dalyse nurodytoms organizacijoms nepriklausančios asociacijos ir viešosios įstaigos, veikiančios kultūros ir meno srityse, kultūros ministro nustatyta tvarka deleguoja keturis kartu išrinktus rinkėjus.
6. Tarybos narių susirinkimo nariais gali būti siūlomi asmenys, dėl savo pasiekimų kultūros ir meno srityse žinomi Lietuvoje, turintys ne mažesnę kaip 5 metų patirtį įgyvendinant kultūrinius projektus bei žinių ir gebėjimų (kompetencijos), padedančių siekti Tarybai keliamų tikslų ir įgyvendinti jos funkcijas.
>>> 7. Į Tarybos narių susirinkimo narius siūlomi asmenys privalo būti nepriekaištingos reputacijos, kaip ji apibrėžta Lietuvos Respublikos valstybės tarnybos įstatyme.
TAR pastaba. 8 straipsnio 7 dalis netaikoma Lietuvos kultūros tarybos narių susirinkimo nariams, patvirtintiems iki įstatymo Nr. XIV-697 įsigaliojimo dienos (2022-01-01), jeigu Lietuvos Respublikos valstybės tarnybos įstatyme numatytos sąlygos, dėl kurių Lietuvos kultūros tarybos narių susirinkimo narys nebūtų laikomas nepriekaištingos reputacijos, atsirado iki įstatymo Nr. XIV-697 įsigaliojimo (2022-01-01), išskyrus atvejus, kai įsiteisėja teismo nuosprendis, kuriuo Lietuvos kultūros tarybos narių susirinkimo narys pripažįstamas kaltu dėl nusikalstamos veikos padarymo. Šiuo atveju Lietuvos kultūros tarybos narių susirinkimo narys, patvirtintas iki įstatymo Nr. XIV-697 įsigaliojimo dienos (2022-01-01), iš pareigų atleidžiamas pagal iki įstatymo Nr. XIV-697 įsigaliojimo dienos (2022-01-01) galiojusio Lietuvos kultūros tarybos įstatymo 9 straipsnio 6 dalies 5 punkto nuostatas.
8. Kandidatus į Tarybos narių susirinkimo narius Kultūros ministerijai gali siūlyti fiziniai ir juridiniai asmenys, pateikdami informaciją apie tai, kad kandidatai atitinka šiame straipsnyje nustatytus reikalavimus.
9. Kultūros ir meno organizacijų vadovai ir šio straipsnio 3, 4 ir 5 dalyse nurodytų organizacijų deleguoti rinkėjai negali būti siūlomi į Tarybos narių susirinkimo narius.
10. Rinkėjai balsuoja slaptai, rinkimų biuletenyje pažymėdami ne daugiau kaip 20 kandidatų į Tarybos narių susirinkimo narius pavardes. Išrinktais laikomi 20 kandidatų, surinkę daugiausia balsų. Jeigu mažiausią vienodą balsų skaičių surenka daugiau kandidatų, negu reikia kandidatams išrinkti, balsavimas kartojamas. Tokiu atveju balsavimo biuletenyje paliekamos tik po vienodą balsų skaičių surinkusių kandidatų pavardės.
11. Kultūros ministras kartu su Lietuvos kultūros ir meno taryba iš pasiūlytų kandidatų, vadovaudamiesi kultūros ir meno sričių bei teritorijų atstovavimo įvairovės principu, atrenka 10 kandidatų ir teikia Tarybos narių susirinkimo narių sudėtį tvirtinti Vyriausybei.
12. Tarybos pirmininko kandidatūrą kultūros ministras teikia tvirtinti Vyriausybei kartu su Tarybos narių susirinkimo narių sudėtimi.
13. Informacija apie rinkimų eigą, rinkėjus ir jų išrinktus kandidatus į Tarybos narių susirinkimo narius skelbiama Kultūros ministerijos interneto svetainėje ir kultūros ministro nurodytose visuomenės informavimo priemonėse.
14. Vienas Tarybos narių susirinkimo narys yra tautinių mažumų (bendrijų) atstovas, atitinkantis šiame straipsnyje nustatytus reikalavimus ir renkamas iš pasiūlytų tautinių mažumų (bendrijų) kandidatų.

### 2dab0dcb3fa9
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „asmenys privalo būti nepriekaištingos reputacijos“ apibrėžiama pagal  valstybės tarnybos įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta
A possible definition in the cited law: ['heading', '5 str.']
Every line of the cited law that uses the term in a defining sentence: 4. Lietuvos Respublikos Seimo, Respublikos Prezidento ar Lietuvos Respublikos Vyriausybės paskirtiems valstybės institucijų ir įstaigų vadovams – valstybės pareigūnams, kitiems Seimo, Respublikos Prezidento, Vyriausybės ar Lietuvos Respublikos Ministro Pirmininko paskirtiems valstybės pareigūnams, valstybinių (nuolatinių) komisijų ir tarybų pirmininkams, jų pavaduotojams ir nariams, taip pat pagal specialiuosius įstatymus įsteigtų komisijų, tarybų, fondų valdybų pirmininkams ir nariams mutatis mutandis taikomi šio įstatymo 5 straipsnis (tiek, kiek jų nepriekaištingos reputacijos nereglamentuoj […] | 2. Valstybės tarnautojas arba asmuo, pretenduojantis tapti valstybės tarnautoju, nelaikomas nepriekaištingos reputacijos, jeigu jis: | 3. Įstaigų vadovams ar asmenims, pretenduojantiems tapti įstaigų vadovais, taikomi griežtesni nepriekaištingos reputacijos reikalavimai – šio straipsnio 2 dalyje nustatyti terminai pailginami vienais metais. | 1) jeigu iš Lietuvos Respublikos korupcijos prevencijos įstatymo nustatytais atvejais ir tvarka pateiktos informacijos, iš Viešojo sektoriaus darbuotojų registro informacinės sistemos gautos informacijos apie asmenis, atleistus iš valstybės tarnautojo pareigų už šiurkštų tarnybinį nusižengimą ar pripažintus padariusiais tarnybinį nusižengimą, už kurį jiems turėtų būti skirta tarnybinė nuobauda – atleidimas iš pareigų, iš asmens, siekiančio tapti valstybės tarnautoju, užpildytos deklaracijos ar kitų duomenų, gautų šio įstatymo 5 straipsnio 5 dalyje nustatyta tvarka, paaiškėja, kad jis neatitink […] | 1. Už nepriekaištingą tarnybinių pareigų atlikimą valstybės tarnautojus į pareigas priimantis asmuo, o kai valstybės tarnautoją į pareigas priima Vyriausybė arba savivaldybės taryba, – atitinkamai Ministras Pirmininkas arba savivaldybės taryba gali skatinti šio įstatymo ir kitų teisės aktų nustatyta tvarka. | 18) iš Korupcijos prevencijos įstatymo nustatytais atvejais ir tvarka pateiktos informacijos, iš Viešojo sektoriaus darbuotojų registro informacinės sistemos gautos informacijos apie asmenis, atleistus iš valstybės tarnautojo pareigų už šiurkštų tarnybinį nusižengimą ar pripažintus padariusiais tarnybinį nusižengimą, už kurį jiems turėtų būti skirta tarnybinė nuobauda – atleidimas iš pareigų, iš kitų duomenų, gautų šio įstatymo 5 straipsnio 5 dalyje nustatyta tvarka, paaiškėja, kad valstybės tarnautojas neatitinka nepriekaištingos reputacijos reikalavimų;
Adopted / register number of the citing law: Lietuvos Respublikos Lietuvos kultūros tarybos įstatymas

---

## Lietuvos Respublikos įstatymas dėl darbuotojų dalyvavimo priimant sprendimus Europos kooperatinėse bendrovėse
Citing article, whole:
8 straipsnis. Darbuotojų atstovų teisių apsauga ir garantijos
1. Su Lietuvos Respublikoje buveinę turinčia Europos kooperatine bendrove, jos kontroliuojamąja bendrove arba su steigime dalyvaujančiu juridiniu ar fiziniu asmeniu, susijusia kontroliuojamąja bendrove, taip pat su Lietuvos Respublikoje veikiančiu Europos kooperatinės bendrovės padaliniu, kontroliuojamosios bendrovės padaliniu ar susijusiu padaliniu darbo santykiais susijusiems Europos kooperatinės bendrovės darbo tarybos nariams, specialiojo derybų komiteto nariams turi būti sudaromos sąlygos dalyvauti Europos kooperatinės bendrovės darbo tarybos, Europos kooperatinės bendrovės darbo tarybos komiteto posėdžiuose, taip pat bendruose posėdžiuose su centrine vadovybe ir derybose dėl darbuotojų dalyvavimo priimant sprendimus Europos kooperatinėje bendrovėje, paliekant jiems darbo vietą ir vidutinį darbo užmokestį. Ta pati taisyklė taikoma ir tada, kai darbuotojų arba jų atstovų rinkti Europos kooperatinės bendrovės administravimo ar priežiūros organo nariai dalyvauja Europos kooperatinės bendrovės administravimo ar priežiūros organo posėdžiuose ir (ar) visuotiniuose narių susirinkimuose ir (ar) struktūrinio padalinio arba struktūrinių padalinių susirinkimuose.
>>> 2. Su šio straipsnio 1 dalyje nurodytais darbuotojais jų narystės Europos kooperatinės bendrovės darbo taryboje ar specialiajame derybų komitete laikotarpiu darbo sutartis negali būti nutraukta darbdavio iniciatyva be juos skyrusio darbuotojų atstovo sutikimo. Jei šie nariai buvo išrinkti darbuotojų susirinkime ar konferencijoje, su jais darbo sutartis darbdavio iniciatyva gali būti nutraukta, jei yra gautas raštiškas darbdavio buveinės vietos (arba nuolatinės gyvenamosios vietos, jeigu darbdavys yra fizinis asmuo) Valstybinės darbo inspekcijos teritorinio skyriaus sutikimas. Tokiu atveju darbuotojų atleidimo iš darbo tvarkai mutatis mutandis taikomas Lietuvos Respublikos darbo kodekso [[134 straipsnis]].
3. Europos kooperatinės bendrovės darbo tarybos, specialiojo derybų komiteto nariams, darbuotojų arba jų atstovų rinktiems Europos kooperatinės bendrovės administravimo ar priežiūros organo nariams, taip pat darbuotojams ar jų atstovams, dalyvaujantiems visuotiniuose narių susirinkimuose ir (ar) struktūrinio padalinio arba struktūrinių padalinių susirinkimuose, nuo jų paskyrimo (išrinkimo) į pareigas dienos taikoma teisių apsauga ir garantijos pagal tos valstybės narės, kurioje yra juos įdarbinusio juridinio asmens buveinė ar kurioje veikia juos įdarbinęs padalinys, arba kurioje yra juos įdarbinusio fizinio asmens nuolatinė gyvenamoji vieta, teisės aktus ir (ar) nusistovėjusią praktiką.
TREČIASIS SKIRSNIS
DERYBŲ ORGANIZAVIMAS

### 57d0ac415050
Tool says: the reference is older than the law that has this title today.
Details: „134 straipsnis“ → Lietuvos Respublikos darbo kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas darbo kodekso
Reference: „134 straipsnis“ at 8 str. 2 d.
Register: the law that has this title today is in force since 2017-07-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos darbo kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas; būsena – galioja; priimtas 2016-09-14; įsigaliojo 2017-07-01; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/f6d686707e7011e6b969d7ae07280e89). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl darbuotojų dalyvavimo priimant sprendimus Europos kooperatinėse bendrovėse

---

## Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį
Citing article, whole:
8 straipsnis. Nusikaltimai, už kuriuos nuteistiems asmenims amnestija netaikoma
>>> ¶1 Amnestija netaikoma asmenims, nuteistiems už: genocidą pagal Įstatymą „Dėl atsakomybės už Lietuvos gyventojų genocidą“ (nuteistiems iki Baudžiamojo kodekso 71 straipsnio įsigaliojimo), itin pavojingus valstybinius nusikaltimus (Baudžiamojo kodekso 62–71 straipsniai); banditizmą (Baudžiamojo kodekso 75 straipsnis); masines riaušes (Baudžiamojo kodekso 78 straipsnis); neteisėto užsieniečių gabenimo per Lietuvos Respublikos valstybės sieną arba neteisėtai valstybės sieną perėjusių užsieniečių slėpimo ar gabenimo Lietuvos Respublikoje organizavimą (Baudžiamojo kodekso 82^1 straipsnio 3 dalis); susisiekimo kelių ir transporto priemonių sugadinimą (Baudžiamojo kodekso 85 straipsnio 2 ir 3 dalys); tyčinį nužudymą (Baudžiamojo kodekso 104 straipsnis); tyčinį nužudymą sunkinančiomis aplinkybėmis (Baudžiamojo kodekso 105 straipsnis); išžaginimą (Baudžiamojo kodekso 118 straipsnio 2 ir 4 dalys); įkaitų paėmimą (Baudžiamojo kodekso 131^1 straipsnio 2 dalis); prekybą žmonėmis (Baudžiamojo kodekso 131^3 straipsnis); kėsinimąsi į policininko ar policijos rėmėjo gyvybę (Baudžiamojo kodekso 203^1 straipsnis); nusikalstamą susivienijimą (Baudžiamojo kodekso 227^1 straipsnio 2 dalis); teroro aktą (Baudžiamojo kodekso 227^3 straipsnis); neteisėtą stipriai veikiančių ar nuodingųjų medžiagų gaminimą arba realizavimą (Baudžiamojo kodekso 232 straipsnio 2 dalis); neteisėtą psichotropinių ar narkotinių medžiagų gaminimą, įsigijimą, laikymą, gabenimą, siuntimą, pardavimą ar kitokį platinimą (Baudžiamojo kodekso 232^1 straipsnio 4 ir 5 dalys); psichotropinių ar narkotinių medžiagų grobimą (Baudžiamojo kodekso 232^2 straipsnio 2 ir 3 dalys); lenkimą vartoti psichotropines ar narkotines medžiagas (Baudžiamojo kodekso [[232^5 straipsnio 2 ir 3 dalys]]); radioaktyviųjų medžiagų grobimą (Baudžiamojo kodekso 234^2 straipsnis); nusikalstamų grupių ginklavimą (Baudžiamojo kodekso 234^4 straipsnis); orlaivio nuvarymą (Baudžiamojo kodekso 249^2 straipsnis); plėšimą (Baudžiamojo kodekso 272 straipsnio 2 ir 3 dalys); turto prievartavimą (Baudžiamojo kodekso 273 straipsnio 3 dalis); kyšio priėmimą (Baudžiamojo kodekso 282 straipsnio 3 dalis); kontrabandą (Baudžiamojo kodekso 312 straipsnio 3 dalis); karo nusikaltimus (Baudžiamojo kodekso 333–339 straipsniai).

### cf6fb4e0eb81
Tool says: the reference is older than the law that has this title today.
Details: „232^5 straipsnio 2 ir 3 dalys“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas 232^5
Reference: „232^5 straipsnio 2 ir 3 dalys“ at 8 str. 1 d.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį

---

## Lietuvos Respublikos medžioklės įstatymas
Citing article, whole:
10 straipsnis. Leidimo naudoti medžiojamųjų gyvūnų išteklius medžioklės plotų vienete išdavimas
1. Leidimai naudoti medžiojamųjų gyvūnų išteklius medžioklės plotų vienete išduodami Lietuvos Respublikos bei užsienio valstybių piliečiams, asmenims be pilietybės ir Lietuvos Respublikos juridiniams asmenims. Užsienio juridiniams asmenims leidimai naudoti medžiojamųjų gyvūnų išteklius medžioklės plotų vienete gali būti išduodami, jei Lietuvos Respublikos tarptautinės sutartys nustato šį reikalavimą. Leidimo gavėjas turi atitikti šiuos reikalavimus:
1) per paskutinius 5 metus jam nebuvo panaikintas leidimas naudoti medžiojamųjų gyvūnų išteklius medžioklės plotų vienete;
2) turi Lietuvos Respublikoje išduotą medžiotojo bilietą, ne mažesnį kaip 5 metų nepertraukiamą medžiotojo stažą ir medžiotojo selekcininko kvalifikaciją (tik fiziniams asmenims) ir nėra pažeidęs šio Įstatymo 14 straipsnio 6 dalies reikalavimų;
3) nėra pažeidęs šio Įstatymo 12 straipsnio 2 dalies reikalavimų.
2. Leidimą naudoti medžiojamųjų gyvūnų išteklius konkrečiame medžioklės plotų vienete išduoda Aplinkos apsaugos departamentas, Aplinkos ministerijos nustatyta tvarka organizuodamas leidimo naudoti medžiojamųjų gyvūnų išteklius medžioklės plotų vienete išdavimo konkursą, išskyrus atvejus, kai:
1) Aplinkos ministerijos siūlymu leidimas naudoti medžiojamųjų gyvūnų išteklius medžioklės plotų vienete išduodamas biologinio profilio mokslo ir mokymo įstaigoms, vykdančioms laukinės gyvūnijos, jos gyvenamosios aplinkos ir medžioklės mokslinius tyrimus, studentų, medžiotojų arba siekiančių jais tapti asmenų mokymą, arba miškų urėdijai profesionaliai medžioklei plėtoti, medžioklės turizmui organizuoti bei specialioms medžiojamųjų gyvūnų populiacijų gausinimo priemonėms įgyvendinti;
2) Žemės ūkio ministerijos siūlymu leidimas naudoti medžiojamųjų gyvūnų išteklius medžioklės plotų vienete išduodamas žuvininkystės tvenkinių naudotojams;
>>> 3) leidimas naudoti medžiojamųjų gyvūnų išteklius medžioklės plotų vienete išduodamas medžioklės plotų naudotojams šio Įstatymo [[22 straipsnyje]] nustatyta tvarka;
4) leidimas naudoti medžiojamųjų gyvūnų išteklius medžioklės plotų vienete išduodamas medžiotojui ar grupės medžiotojų įsteigtam juridiniam asmeniui šio Įstatymo 13 straipsnio 3 dalyje numatytu naujo medžioklės plotų vieneto sudarymo atveju;
5) medžioklės plotų naudotojas netenka dalies ar viso medžioklės plotų vieneto įgyvendinant ypatingos valstybinės svarbos krašto apsaugos srities projektus ir kaip kompensacija jam skiriami naudotojo neturintys medžioklės plotai. Ypatingos valstybinės svarbos krašto apsaugos srities projektą įgyvendinanti institucija apie įgyvendinamą ypatingos valstybinės svarbos krašto apsaugos srities projektą, dėl kurio medžioklės plotų naudotojas netenka dalies ar viso medžioklės plotų vieneto, informuoja institucijas, šio Įstatymo nustatyta tvarka sudarančias medžioklės plotų vienetus ir išduodančias leidimus naudoti medžiojamųjų gyvūnų išteklius medžioklės plotų vienete. Kaip kompensacija skiriami medžioklės plotai negali skirtis daugiau kaip 20 procentų nuo medžioklės plotų naudotojo netektos dalies ar viso medžioklės plotų vieneto, atsižvelgiant į jų dydį ir kokybę, išreiškiamą apskaičiuotu mokėtinu mokesčiu už medžiojamųjų gyvūnų išteklių naudojimą;
6) leidimas naudoti medžiojamųjų gyvūnų išteklius medžioklės plotų vienete išduodamas mirusio medžioklės plotų naudotojo, turėjusio leidimą naudoti medžiojamųjų gyvūnų išteklius medžioklės plotų vienete, įpėdiniams.
3. Leidimas naudoti medžiojamųjų gyvūnų išteklius medžioklės plotų vienete išduodamas tik vienam medžioklės plotų naudotojui ne trumpesniam kaip 10 metų laikotarpiui.
4. Išduodamame leidime naudoti medžiojamųjų gyvūnų išteklius tam tikrame medžioklės plotų vienete turi būti nurodoma:
1) medžioklės plotų vienetas ir medžioklės plotų naudotojas, kuriam išduodamas leidimas;
2) sąlygos ir apribojimai dėl žemės, miško ir vandens telkinių naudojimo medžiojant, taikant biotechnines priemones, statant ir eksploatuojant medžioklės įrenginius;
3) leidimo galiojimo laikas, jo panaikinimo bei galiojimo pratęsimo sąlygos;
4) medžioklėtvarkos projektu nustatytos medžiojamųjų gyvūnų išteklių naudojimo sąlygos.
5. Pasibaigus leidimo naudoti medžiojamųjų gyvūnų išteklius medžioklės plotų vienete laikotarpiui, kuriam jis buvo išduotas, jeigu šio leidimo gavėjas tinkamai vykdė visas jame nustatytas sąlygas ir pasibaigus šio leidimo galiojimui per 2 mėnesius pateikė prašymą pratęsti jo galiojimo laiką, šis leidimas pratęsiamas.
6. Mirus fiziniam asmeniui, kuriam buvo išduotas leidimas naudoti medžiojamųjų gyvūnų išteklius medžioklės plotų vienete, jo įpėdiniui kreipiantis dėl šio leidimo pratęsimo ir sumokėjus už praleistą laikotarpį mokesčius už medžiojamųjų gyvūnų išteklių naudojimą medžioklės plotų vienete, leidimas pratęsiamas iki buvusio leidimo galiojimo pabaigos arba iki kitos datos. Įpėdiniui per 3 mėnesius nuo palikimo atsiradimo dienos nepateikus prašymo išduoti leidimą naudoti medžiojamųjų gyvūnų išteklius medžioklės plotų vienete arba prašymą pateikus įpėdiniui, kuris neatitinka šio straipsnio 1 dalyje nustatytų reikalavimų, leidimas naudoti medžiojamųjų gyvūnų išteklius šiame medžioklės plotų vienete išduodamas organizuojant konkursą.
TAR pastaba. Kai įpėdinio teisė į palikimą atsirado iki 2024-11-07 įstatymo Nr. XIV-3053 įsigaliojimo dienos (2025-01-01), šio įstatymo nustatytas 3 mėnesių terminas pateikti prašymą išduoti leidimą naudoti medžiojamųjų gyvūnų išteklius medžioklės plotų vienete yra taikomas nuo 2024-11-07 įstatymo Nr. XIV-3053 įsigaliojimo dienos (2025-01-01).

### c0695b6a2283
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 10 str. 2 d. 3 p. siunčia į 22 str., o 22 str. 9 d. ( medžioklės įstatymas) siunčia atgal į 10 str. 2 d.
Reference: „22 straipsnyje“ at 10 str. 2 d. 3 p.
The other provision (22 str. 9 d.): Medžioklės plotų naudotojams, kurių medžioklės plotai šiame straipsnyje nustatyta tvarka buvo pripažinti medžioklės plotų vienetais, leidimai naudoti medžiojamųjų gyvūnų išteklius šiuose vienetuose išduodami be šio Įstatymo 10 straipsnio 2 dalyje numatyto konkurso.
Adopted / register number of the citing law: Lietuvos Respublikos medžioklės įstatymas

---

## Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymas
Citing article, long: the part in question whole, the rest shortened:
67 straipsnis. Įstatymo įsigaliojimas
1. Šis įstatymas, išskyrus 3, 16, 17, 19, 23, 24, 25, 32, 36, 39, 41, 44, 45, 48, 49 ir 50 straipsnius, įsigalioja nuo paskelbimo leidinyje „Valstybės žinios“ dienos.
>>> 2. Šio įstatymo [[3, 16, 17, 19, 23, 24, 25, 32, 36, 39, 41, 44, 48, 49 ir 50 straipsniai]] įsigalioja 2011 m. gruodžio 31 d.
3. Šio įstatymo 45 straipsnis įsigalioja 2012 m. gruodžio 31 d.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTĖ DALIA GRYBAUSKAITĖ
Lietuvos Respublikos
atsinaujinančių išteklių
energetikos įstatymo
priedas
ĮGYVENDINAMI EUROPOS SĄJUNGOS TEISĖS AKTAI
1. 2009 m. liepos 13 d. Europos Parlamento ir Tarybos direktyva 2009/73/EB dėl gamtinių dujų vidaus rinkos bendrųjų taisyklių, panaikinanti Direktyvą 2003/55/EB.
2. 2014 m. spalio 22 d. Europos Parlamento ir Tarybos direktyva 2014/94/ES dėl alternatyviųjų degalų infrastruktūros diegimo.
3. 2015 m. rugsėjo 9 d. Europos Parlamento ir Tarybos direktyva (ES) 2015/1513, kuria iš dalies keičiamos Direktyva 98/70/EB dėl benzino ir dyzelinių degalų (dyzelino) ko […]
4. 2018 m. gruodžio 11 d. Europos Parlamento ir Tarybos direktyva (ES) 2018/2001 dėl skatinimo naudoti atsinaujinančiųjų išteklių energiją.
5. 2019 m. birželio 5 d. Europos Parlamento ir Tarybos reglamentas (ES) 2019/943 dėl elektros energijos vidaus rinkos.
6. 2019 m. birželio 5 d. Europos Parlamento ir Tarybos direktyva (ES) 2019/944 dėl elektros energijos vidaus rinkos bendrųjų taisyklių, kuria iš dalies keičiama Direktyva […]
7. 2023 m. spalio 18 d. Europos Parlamento ir Tarybos direktyva (ES) 2023/2413, kuria iš dalies keičiami Direktyva (ES) 2018/2001, Reglamentas (ES) 2018/1999 ir Direktyva […]
8. 2024 m. birželio 13 d. Europos Parlamento ir Tarybos direktyva (ES) 2024/1711, kuria dėl Sąjungos elektros energijos rinkos modelio tobulinimo iš dalies keičiamos dire […]
Priedo pakeitimai:
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
ATSINAUJINANČIŲ IŠTEKLIŲ ENERGETIKOS ĮSTATYMO 6, 65 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
2.
Lietuvos Respublikos Seimas, Įstatymas
ATSINAUJINANČIŲ IŠTEKLIŲ ENERGETIKOS ĮSTATYMO 16 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2012-07-01.
3.
Lietuvos Respublikos Seimas, Įstatymas
ATSINAUJINANČIŲ IŠTEKLIŲ ENERGETIKOS ĮSTATYMO 2, 11, 13, 14, 16, 20, 21 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šio įstatymo 5 straipsnio 2 dalis įsigalioja 2013 m. kovo 1 d.
4.
Lietuvos Respublikos Seimas, Įstatymas
ATSINAUJINANČIŲ IŠTEKLIŲ ENERGETIKOS ĮSTATYMO 20 STRAIPSNIO PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šis įstatymas, išskyrus šio straipsnio 2 dalį, įsigalioja 2013 m. liepos 1 d.
5.
Lietuvos Respublikos Seimas, Įstatymas
ATSINAUJINANČIŲ IŠTEKLIŲ ENERGETIKOS ĮSTATYMO 5, 12, 13, 36, 40, 41, 42, 57 IR 58 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šio įstatymo 6 straipsnis įsigalioja 2014 m. sausio 1 d.
6.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS ATSINAUJINANČIŲ IŠTEKLIŲ ENERGETIKOS ĮSTATYMO NR. XI-1375 49 IR 51 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šis įstatymas, išskyrus šio straipsnio 2 dalį, įsigalioja 2014 m. liepos 1 d.
7.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS ATSINAUJINANČIŲ IŠTEKLIŲ ENERGETIKOS ĮSTATYMO NR. XI-1375 49 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 15 ir 49 straipsnių pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 39 straipsnio pakeitimo įstatymas
3.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 20 straipsnio pakeitimo įstatymas
4.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 6, 13, 14, 15, 16 ir 22 straipsnių pakeitimo įstatymas
5.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 20 straipsnio pakeitimo įstatymas
6.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 2, 4, 6, 11, 20, 46 straipsnių pakeitimo ir Įstatymo papildymo 11-1 straipsniu įstatymas
7.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 1, 2, 6, 38, 58 straipsnių ir priedo pakeitimo įstatymas
8.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 2, 3, 5, 6, 11, 13, 14, 15, 17, 18, 19, 20, 21, 30, 40, 41, 42, 49, 54, 56, 58, 65 straipsn […]
9.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 2, 5, 13, 16 ir 22 straipsnių pakeitimo įstatymas
10.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 20 straipsnio pakeitimo ir Įstatymo papildymo 20-1 straipsniu įstatymas
11.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 22 ir 51 straipsnių pakeitimo įstatymas
12.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 1, 2, 3, 5, 11, 13, 14, 17, 20, 20-1, 21 straipsnių pakeitimo, Įstatymo papildymo 63-1 stra […]
13.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 5, 8, 10, 26, 28, 29, 36, 37, 39, 54, 57 straipsnių pakeitimo ir aštuntojo skirsnio pripaži […]
14.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 13, 14, 20 ir 20-1 straipsnių pakeitimo įstatymas
15.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 49 ir 51 straipsnių pakeitimo įstatymas
16.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 1, 2, 3, 4, 5, 6, 11, 13, 14, 16, 17, 20, 20-1, 22, 25, 28, 29, 35, 37, 38, 39, 46, 48, 49, […]
17.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 2, 4, 5, 6, 13, 20, 20-1, 22, 50, 51 ir 52 straipsnių pakeitimo įstatymas
18.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 20-1 straipsnio pakeitimo įstatymas
19.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 2, 4, 5, 6, 7, 9, 11, 12, 32, 35, 37, 51 straipsnių pakeitimo ir 8, 36, 39 straipsnių pripa […]
20.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 2, 3, 11, 14, 20, 20-2, 22, 52 straipsnių ir priedo pakeitimo įstatymas
21.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 1, 2, 3, 5, 11, 13, 14, 16, 18, 20, 20-1, 21, 22, 23, 26, 29, 49, 50, 55, 56, 57, 63 straip […]
22.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 1, 2, 3, 5, 11, 13, 14, 16, 18, 20, 20-1, 21, 22, 23, 26, 29, 49, 50, 55, 56, 57, 63 straip […]
23.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 2, 3, 5, 6, 11, 13, 14, 20-1, 20-2, 22, 30, 32, 48, 49, 51 straipsnių pakeitimo ir Įstatymo […]
24.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 1, 2, 3, 5, 11, 13, 14, 16, 18, 20, 20-1, 21, 22, 23, 26, 29, 49, 50, 55, 56, 57, 63 straip […]
25.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 2, 3, 5, 6, 11, 13, 14, 20-1, 20-2, 22, 30, 32, 48, 49, 51 straipsnių pakeitimo ir Įstatymo […]
26.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 5 straipsnio pakeitimo ir įstatymo papildymo 22-1 straipsniu įstatymas
27.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 2 straipsnio pakeitimo ir Įstatymo papildymo septintuoju-1 skirsniu įstatymas
28.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 1, 2, 5, 11, 13, 14, 20-1, 20-2, 22, 22-1, 26, 49, 64 straipsnių pakeitimo ir Įstatymo papi […]
29.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 2, 3, 5, 6, 11, 13, 14, 20-1, 20-2, 22, 30, 32, 48, 49, 51 straipsnių pakeitimo ir Įstatymo […]
30.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 22 straipsnio pakeitimo įstatymas
31.
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
Nr. KT7-N1/2025, 2025-01-23, paskelbta TAR 2025-01-23, i. k. 2025-00899
Dėl Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo 64 straipsnio (2023 m. gruodžio 19 d. redakcija) 8 dalies atitikties Lietuvos Respublikos Konstituc […]
32.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 3, 22 ir 22-1 straipsnių pakeitimo įstatymas
33.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 1, 2, 3, 5, 6, 7, 11, 12, 13-1, 14, 14-1, 15-1, 16, 19, 20, 20-1, 20-2, 22, 22-1, 23, 28, 2 […]
34.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 2, 3, 5, 6, 11, 13, 14, 20-1, 20-2, 22, 30, 32, 48, 49, 51 straipsnių pakeitimo ir Įstatymo […]
35.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 13-1 ir 22 straipsnių pakeitimo įstatymas
36.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 1, 2, 3, 5, 6, 7, 11, 12, 13-1, 14, 14-1, 15-1, 16, 19, 20, 20-1, 20-2, 22, 22-1, 23, 28, 2 […]
37.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 20-1 ir 20-4 straipsnių pakeitimo įstatymas
38.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo Nr. XI-1375 13-1 ir 20-2 straipsnių pakeitimo įstatymas

Cited law (Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymas), 36 straipsnis today:
36 straipsnis. Neteko galios nuo 2021-07-01
¶1 Straipsnio naikinimas:

### d42a094ba21c
Tool says: the cited place of the same law has been repealed.
Details: „3, 16, 17, 19, 23, 24, 25, 32, 36, 39, 41, 44, 48, 49 ir 50 straipsniai“ → Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymas 36
Reference: „3, 16, 17, 19, 23, 24, 25, 32, 36, 39, 41, 44, 48, 49 ir 50 straipsniai“ at 67 str. 2 d.
The official page marks 36 as repealed from 2021-07-01.
Adopted / register number of the citing law: Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymas

---

## Lietuvos Respublikos įstatymas dėl Europos Sąjungos Dirbtinio intelekto akto įgyvendinimo
Citing article, whole:
11 straipsnis. Pagrindines teises ginančios valstybės institucijos ir įstaigos ir jų kompetencija
1. Valstybės institucijos ir įstaigos, pagal Reglamento (ES) 2024/1689 77 straipsnio 1 dalį, atsakingos už pagrindinių teisių apsaugą pagal Europos Sąjungos teisės aktus, kai naudojamos Reglamento (ES) 2024/1689 III priede nurodytos didelės rizikos dirbtinio intelekto sistemos, (toliau – pagrindines teises ginančios valstybės institucijos ir įstaigos) yra šios:
1) Lietuvos Respublikos akademinės etikos ir procedūrų kontrolieriaus tarnyba;
2) Lietuvos radijo ir televizijos komisija;
3) Lietuvos Respublikos lygių galimybių kontrolieriaus tarnyba;
4) Lietuvos Respublikos Seimo kontrolierių įstaiga;
5) Lietuvos Respublikos vaiko teisių apsaugos kontrolieriaus įstaiga;
6) Lietuvos Respublikos vyriausioji rinkimų komisija;
>>> 7) Žurnalistų etikos inspektoriaus tarnyba.
2. Šio straipsnio 1 dalyje nurodytos pagrindines teises ginančios valstybės institucijos ir įstaigos:
1) turi Reglamento (ES) 2024/1689 77 straipsnio 1, 3 ir 4 dalyse nustatytus įgaliojimus;
2) joms priskirtose veiklos srityse atlikdamos ar atlikusios tyrimus pagal gautus skundus, turi teisę persiųsti skundą ar jo dalį nagrinėti atitinkamai rinkos priežiūros institucijai;
3) pagal joms priskirtas veiklos sritis teikia išvadas ir konsultacijas kitoms šiame įstatyme nurodytoms Reglamentą (ES) 2024/1689 įgyvendinančioms valstybės institucijoms ir įstaigoms dėl pagrindinių teisių apsaugos;
4) atlieka šio įstatymo 12 straipsnyje nustatytas funkcijas.
3. Šio straipsnio 2 dalies 3 punkte nurodytos išvados teikiamos per prašyme nurodytą arba, atsižvelgiant į klausimo sudėtingumą ir skubą, su prašančia valstybės institucija ir įstaiga suderintą terminą, kuris, jeigu nesusitariama kitaip, negali būti trumpesnis negu 20 darbo dienų nuo visos reikalingos informacijos gavimo dienos.
4. Šio straipsnio 2 dalies 3 punkte nurodyta išvada ar kita pagrindines teises ginančių valstybės institucijų ir įstaigų pateikta informacija apie galimus pažeidimus gali būti laikoma pagrindu pradėti tyrimą šio įstatymo IV skyriuje nustatyta tvarka.

### 855f6f8c8345
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Žurnalistų etikos inspektorius“, kuri paskutinį teisės aktą registre priėmė 2013-12-18
Register: „Žurnalistų etikos inspektorius“ adopted 169 acts, the first 2001-03-07, the last 2013-12-18.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl Europos Sąjungos Dirbtinio intelekto akto įgyvendinimo

---

## Lietuvos Respublikos civilinio proceso kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Civilinio proceso kodeksas
Citing article, whole:
12 straipsnis. Teisės aktų, reikalingų Civilinio proceso kodeksui įgyvendinti, parengimas ir patvirtinimas
1. Vyriausybė iki 2002 m. rugsėjo 1 d. patvirtina ar įgalioja atitinkamą valstybės instituciją patvirtinti:
1) kuratoriaus atlyginimo už atstovavimą tvarką ir įkainius;
2) išlaidų, susijusių su bylos nagrinėjimu, dydžius ir jų apmokėjimo tvarką;
3) produktų ir kitų greitai gendančių daiktų, po apžiūros perduotų įmonėms, įstaigoms ar organizacijoms, galinčioms sunaudoti juos pagal paskirtį, grąžinimo ar atlyginimo už juos tvarką;
4) sprendimų vykdymo instrukciją.
>>> 2. Vyriausybė iki 2002 m. rugsėjo 1 d., atsižvelgdama į Civilinio proceso kodeksą, parengia ir pateikia Seimui Įmonių bankroto įstatymo pakeitimo įstatymo, Įmonių restruktūrizavimo įstatymo pakeitimo įstatymo ir Advokatūros įstatymo pakeitimo įstatymo projektus.
3. Teisingumo ministras iki 2002 m. rugsėjo 1 d. patvirtina:
1) kartu su finansų ministru – išlaidų, susijusių su procesinių dokumentų įteikimu, apmokėjimo dydį ir tvarką;
2) suderinęs su Lietuvos advokatų taryba, išlaidų, susijusių su advokato ar advokato padėjėjo pagalba neturtinio pobūdžio ginčuose, priteisimo maksimalius dydžius;
3) pažymos apie procesinio dokumento įteikimą formą;
4) procesinių dokumentų formas pagal atskiras reikalavimų rūšis.
4. Teisingumo ministerija sudaro sąlygas nuo Civilinio proceso kodekso įsigaliojimo skelbti apie visą iš varžytynių parduodamą turtą viename tinklapyje internete.

### 72e99208938c
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2020-01-01: Lietuvos Respublikos įmonių restruktūrizavimo įstatymas
Register: the cited law is not in force since 2020-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įmonių restruktūrizavimo įstatymas; būsena – negalioja; priimtas 2001-03-20; įsigaliojo 2001-07-01; nebegalioja nuo 2020-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.C69847B389DF). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos civilinio proceso kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Civilinio proceso kodeksas

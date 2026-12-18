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

## Lietuvos Respublikos pridėtinės vertės mokesčio įstatymas
Citing article, whole:
126 straipsnis. Įstatymo įsigaliojimas
1. Šis Įstatymas įsigalioja nuo 2002 m. liepos 1 d., išskyrus 19 straipsnio 3 dalies 2, 3, 4, 5, 6 ir 7 punktus, 130 straipsnį ir XII skyriaus ketvirtąjį skirsnį.
2. Šio Įstatymo 19 straipsnio 3 dalies 2 punktas įsigalioja nuo 2003 m. sausio 1 d. Iki 2002 m. gruodžio 31 d. knygų, laikraščių ir žurnalų, išskyrus erotinio ir smurtinio pobūdžio leidinius, kuriuos tokiais pripažino teisės aktų įgaliota institucija, spausdinimas, leidyba ir platinimas, taip pat laikraštinis popierius PVM neapmokestinami.
3. Šio Įstatymo 19 straipsnio 3 dalies 3 punktas įsigalioja nuo 2004 m. gegužės 1 d. Iki 2004 m. balandžio 30 d. vaistai bei Lietuvos Respublikos Vyriausybės patvirtintame sąraše nurodytos medicinos prekės PVM neapmokestinamos, tačiau Lietuvos Respublikos Vyriausybė turi teisę patvirtinti vaistų ir medicinos prekių, kurios apmokestinamos taikant lengvatinį 5 procentų PVM tarifą nuo šio Įstatymo įsigaliojimo dienos, sąrašą.
4. Šio Įstatymo 19 straipsnio 3 dalies 4, 6 ir 7 punktai įsigalioja nuo 2003 m. sausio 1 d.
5. Šio Įstatymo 19 straipsnio 3 dalies 5 punktas, kuriame nustatytas lengvatinis 5 procentų PVM tarifas ekologiškai švariems maisto produktams (reikalavimus ekologiškai švariems maisto produktams nustato Lietuvos Respublikos Vyriausybė), įsigalioja nuo 2006 m. sausio 1 d.
6. Šio Įstatymo XII skyriaus ketvirtasis skirsnis įsigalioja nuo 2004 m. sausio 1 d.
7. Už 2002 m. birželio mėnesio mokestinį laikotarpį PVM deklaracijos teikiamos ir PVM į biudžetą mokamas šiame Įstatyme nustatyta tvarka bei terminais.
>>> 8. PVM už žemės ūkio produkciją, kurios tiekimas buvo įformintas nustatytais dokumentais iki šio Įstatymo įsigaliojimo, sumokamas į biudžetą per 10 dienų po to, kai pirkėjai už ją sumoka. PVM, kurio sumokėjimo terminas įsigaliojus šiam Įstatymui dar nebuvo suėjęs, už iki šio Įstatymo įsigaliojimo suteiktas paslaugas bei patiektą energiją, apmokamas Lietuvos Respublikos valstybės ar savivaldybių biudžetų, Privatizavimo fondo ir Kelių fondo lėšomis (Kelių priežiūros ir plėtros programos), taip pat lengvatinių kreditų, skiriamų iš Bendrojo ir savivaldybių gyvenamiesiems namams ir butams statyti arba pirkti fondų, lėšomis, sumokamas į biudžetą laikantis šio Įstatymo [[90 straipsnio 6 dalies]] nuostatų.

Cited law (Lietuvos Respublikos pridėtinės vertės mokesčio įstatymas), 90 straipsnis today:
90 straipsnis. Mokėtinos į biudžetą PVM sumos sumokėjimas
1. Už mokestinį laikotarpį mokėtina į biudžetą PVM suma, apskaičiuota šio Įstatymo 89 straipsnyje nustatyta tvarka, privalo būti sumokėta į biudžetą ne vėliau kaip iki šio Įstatymo 85 straipsnyje nustatyto mokestinio laikotarpio PVM deklaracijos pateikimo termino pabaigos, o kai taikomos šio Įstatymo XII skyriaus penktojo, šeštojo ar septintojo skirsnio nuostatos, mokėtina į biudžetą PVM suma privalo būti sumokėta atitinkamai iki 115^3, 115^8 ar 115^13 straipsnyje nustatyto mokestinio laikotarpio PVM deklaracijos pateikimo termino pabaigos.
2. Neteko galios nuo 2016-01-01.
3. Neteko galios nuo 2016-01-01.
4. Jeigu metinėje PVM deklaracijoje apskaičiuojama papildomai mokėtina PVM suma, ji privalo būti sumokėta ne vėliau kaip iki šio Įstatymo 87 straipsnyje nustatyto šios PVM deklaracijos pateikimo termino pabaigos.
5. Jeigu išregistruojamo iš PVM mokėtojo arba likviduojamo asmens PVM deklaracijoje apskaičiuojama papildomai mokėtina PVM suma, ji privalo būti sumokėta ne vėliau kaip tą pačią dieną, kada pateikiama išregistruojamo iš PVM mokėtojo arba likviduojamo asmens PVM deklaracija, tačiau ne vėliau kaip iki nustatyto šios PVM deklaracijos pateikimo termino pabaigos, jeigu ji per nustatytą terminą nepateikta.

### f6ba65a99044
Tool says: the cited place does not exist in the same law.
Details: „90 straipsnio 6 dalies“ → Lietuvos Respublikos pridėtinės vertės mokesčio įstatymas 90 str. 6 d.
Reference: „90 straipsnio 6 dalies“ at 126 str. 8 d.
Adopted / register number of the citing law: Lietuvos Respublikos pridėtinės vertės mokesčio įstatymas

---

## Lietuvos Respublikos bankų įstatymas
Citing article, whole:
56^3 straipsnis. Ketinamo įsigijimo vertinimas
1. Nagrinėdama pateiktą pranešimą apie ketinamą įsigijimą ir (ar) dokumentus bei duomenis, būtinus ketinamo įsigijimo vertinimui atlikti, taip pat gautus papildomus dokumentus ir (ar) duomenis, priežiūros institucija vertina ketinančio įsigyti asmens galimybes užtikrinti patikimą ir apdairų valdymą ir ypač rizikas, kurios kyla ar gali kilti ketinančiam įsigyti asmeniui įvykdžius ketinamą įsigijimą, atsižvelgdama į šiuos kriterijus:
1) ar ketinantis įsigyti asmuo, įvykdęs ketinamą įsigijimą, galės nuolat laikytis šio Įstatymo, Reglamento (ES) Nr. 575/2013, jų įgyvendinamųjų teisės aktų ir kitų susijusių Europos Sąjungos teisės aktų, nustatančių riziką ribojančius reikalavimus kredito įstaigoms, nustatytų reikalavimų;
2) ar yra pagrįstų įtarimų, kad siekiant įvykdyti ketinamą įsigijimą vykdomas ar įvykdytas arba buvo bandytas įvykdyti pinigų plovimas ar teroristų finansavimas ar kad ketinamas įsigijimas gali padidinti tokios veiklos riziką.
2. Šio straipsnio 1 dalyje nurodyto vertinimo metodika pagal toje dalyje nurodytus vertinimo kriterijus nustatoma Komisijos deleguotuoju reglamentu, priimamu pagal Direktyvos 2013/36/ES 27b straipsnio 7 dalies b punktą. Priežiūros institucija, vertindama šio straipsnio 1 dalies 2 punkte nurodytą kriterijų, konsultuojasi su institucijomis, atsakingomis už ketinančio įsigyti asmens priežiūrą pagal Pinigų plovimo ir teroristų finansavimo prevencijos įstatymą.
3. Priežiūros institucija turi teisę prieštarauti ketinamam įsigijimui tik tuo atveju, kai pagal šio straipsnio 1 dalyje nustatytus kriterijus tam yra tinkamas pagrindas arba kai ketinančio įsigyti asmens pateikta informacija yra neišsami, nors, vadovaujantis šio Įstatymo 56^2 straipsnio 9 dalimi, ketinančio įsigyti asmens buvo paprašyta pateikti papildomus dokumentus ir (ar) duomenis, būtinus ketinamo įsigijimo vertinimui baigti.
4. Priežiūros institucija, vertindama ketinamą įsigijimą pagal šio straipsnio 1 dalies 2 punkte nustatytą kriterijų, atsižvelgia į institucijų, atsakingų už ketinančio įsigyti asmens priežiūrą pagal Pinigų plovimo ir teroristų finansavimo prevencijos įstatymą, išvadas dėl ketinamo įsigijimo. Institucijos, atsakingos už ketinančio įsigyti asmens priežiūrą pagal Pinigų plovimo ir teroristų finansavimo prevencijos įstatymą, per 30 darbo dienų nuo pradinio prašymo gavimo dienos priežiūros institucijai turi pateikti išvadą dėl ketinamo įsigijimo. Priežiūros institucija, gavusi institucijų, atsakingų už ketinančio įsigyti asmens priežiūrą pagal Pinigų plovimo ir teroristų finansavimo prevencijos įstatymą, neigiamą išvadą, turi teisę laikyti ją pagrįsta priežastimi priimti sprendimą prieštarauti ketinamam įsigijimui.
5. Priežiūros institucija pagal rinkos ekonominius poreikius negali nustatyti jokių išankstinių sąlygų dėl ketinamo įsigijimo dydžio ir negali nagrinėti šio Įstatymo 56^2 straipsnio 3 dalyje nurodytų dokumentų ir (ar) duomenų, būtinų ketinamo įsigijimo vertinimui atlikti.
6. Priežiūros institucija, vadovaudamasi šio straipsnio 1 dalyje nustatytais kriterijais, nustato kartu su pranešimu apie ketinamą įsigijimą pateikiamų dokumentų ir (ar) duomenų, būtinų ketinamo įsigijimo vertinimui atlikti, sąrašą. Šiame sąraše nurodyti dokumentai ir duomenys turi būti proporcingi ir reikalingi ketinamam įsigijimui įvertinti.
7. Priežiūros institucija, gavusi daugiau kaip vieną pranešimą apie ketinamą įsigijimą tame pačiame subjekte, visus gautus pranešimus nagrinėja tokia pat tvarka, nediskriminuodama ketinančių įsigyti asmenų.
>>> 8. Kai finansų kontroliuojančioji bendrovė arba mišrios veiklos finansų kontroliuojančioji įmonė Įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymo [[12^1 straipsnio 1 dalyje]] nustatyta tvarka kreipiasi į priežiūros instituciją dėl įrašymo į toje dalyje nurodytą Finansų kontroliuojančiųjų bendrovių ir mišrios veiklos finansų kontroliuojančiųjų įmonių viešąjį sąrašą ir tai vykdoma tuo pačiu metu kaip ketinamo įsigijimo vertinimas, priežiūros institucija koordinuoja veiksmus su priežiūros institucija, atsakinga už jungtinę (konsoliduotą) priežiūrą, ir, kai tai nėra ta pati institucija, su Europos Sąjungos valstybės narės, kurioje finansų kontroliuojančioji bendrovė arba mišrios veiklos finansų kontroliuojančioji įmonė yra įsteigta, priežiūros institucija. Tokiu atveju vertinimo laikotarpis sustabdomas, kol baigiama Įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymo 12^1 straipsnio 1 dalyje nustatyta procedūra.
9. Jeigu ketinamas įsigijimas laikomas sandoriu, galinčiu daryti įtaką sisteminei rizikai, kaip nurodyta šio Įstatymo 77^1 straipsnyje, ketinančiam įsigyti asmeniui taip pat taikomas reikalavimas gauti priežiūros institucijos sutikimą sudaryti sandorį, galintį daryti įtaką sisteminei rizikai. Tokiu atveju laikotarpis, per kurį priežiūros institucija turi atlikti šio Įstatymo 77^1 straipsnyje nurodytą vertinimą ir šio Įstatymo 56^3 straipsnyje nurodytą vertinimą, baigiasi tik pasibaigus vėlesniam iš šių dviejų vertinimų laikotarpių.
10. Jeigu priežiūros institucija priima motyvuotą sprendimą prieštarauti ketinamam įsigijimui, ji apie tai per 2 darbo dienas nuo šio sprendimo priėmimo dienos ir neviršydama vertinimo laikotarpio raštu praneša ketinančiam įsigyti asmeniui, nurodydama šio sprendimo motyvus. Priežiūros institucija ketinančio įsigyti asmens prašymu ar savo iniciatyva informaciją apie sprendimo prieštarauti ketinamam įsigijimui priėmimo motyvus turi teisę paskelbti savo interneto svetainėje.
11. Jeigu priežiūros institucija per vertinimo laikotarpį raštu nepareiškia prieštaravimo ketinamam įsigijimui, laikoma, kad priežiūros institucija šiam įsigijimui pritaria.
12. Priežiūros institucija turi teisę nustatyti terminą, per kurį turi būti įvykdytas ketinamas įsigijimas. Prireikus šis terminas gali būti pratęstas. Šios dalies nuostatų įgyvendinimui taikomas Komisijos deleguotasis reglamentas, priimamas pagal Direktyvos 2013/36/ES 27b straipsnio 7 dalies c punktą.
13. Jeigu ketinantis įsigyti asmuo įsigijo reikšmingą įstatinio kapitalo ir (arba) balsavimo teisių dalį, nepaisydamas priežiūros institucijos sprendimo prieštarauti ketinamam įsigijimui, ta įsigyta įstatinio kapitalo ir (arba) balsavimo teisių dalis, nedarant poveikio galimam poveikio priemonių taikymui, visuotiniame akcininkų susirinkime praranda balsavimo teisę arba anuliuojami balsavimo rezultatai.

### e37026f24c53
Tool says: the reference is older than the law that has this title today.
Details: „12^1 straipsnio 1 dalyje“ → Lietuvos Respublikos įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymas įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymo
Reference: „12^1 straipsnio 1 dalyje“ at 56^3 str. 8 d.
Register: the law that has this title today is in force since 2004-08-11.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymas; būsena – galioja; priimtas 2004-07-15; įsigaliojo 2004-08-11; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2C94E75C224B). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos bankų įstatymas

### 138a660a6d54
Tool says: the reference is older than the law that has this title today.
Details: „12^1 straipsnio 1 dalyje“ → Lietuvos Respublikos įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymas įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymo
Reference: „12^1 straipsnio 1 dalyje“ at 56^3 str. 8 d.
Register: the law that has this title today is in force since 2004-08-11.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymas; būsena – galioja; priimtas 2004-07-15; įsigaliojo 2004-08-11; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2C94E75C224B). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos bankų įstatymas

---

## Lietuvos Respublikos juridinių asmenų nemokumo įstatymas
Citing article, whole:
157 straipsnis. Pereinamosios nuostatos dėl teisės administruoti nemokumo procesus įgijimo fiziniams asmenims
>>> 1. Fiziniai asmenys, turintys teisę teikti įmonių bankroto administravimo paslaugas pagal Įmonių bankroto įstatymą ir įmonių restruktūrizavimo paslaugas pagal Įmonių restruktūrizavimo įstatymą ir esantys Nemokumo administratorių rūmų nariais, nuo 2020 m. sausio 1 d. laikomi asmenimis, turinčiais teisę administruoti nemokumo procesus.
>>> 2. Nemokumo administratorių rūmų nariai, turintys teisę teikti tik įmonių bankroto administravimo paslaugas pagal Įmonių bankroto įstatymą arba tik įmonių restruktūrizavimo paslaugas pagal Įmonių restruktūrizavimo įstatymą ir siekdami įgyti teisę administruoti nemokumo procesus, įsigaliojus šiam įstatymui turi išlaikyti kvalifikacinius egzaminus pagal išlyginamąją Nemokumo administratorių kvalifikacinių egzaminų programą.
3. Kvalifikacinių egzaminų pagal išlyginamąją Nemokumo administratorių kvalifikacinių egzaminų programą organizavimui mutatis mutandis taikomos šio įstatymo 122 ir 123 straipsnių nuostatos dėl kvalifikacinių egzaminų organizavimo.
4. Šio straipsnio 2 dalyje nurodyti fiziniai asmenys, per 2 metus nuo 2020 m. sausio 1 d. neišlaikę kvalifikacinių egzaminų pagal išlyginamąją Nemokumo administratorių kvalifikacinių egzaminų programą, pašalinami iš Nemokumo administratorių rūmų narių.

### fb301a4311b4
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2020-01-01: Lietuvos Respublikos įmonių restruktūrizavimo įstatymas
Register: the cited law is not in force since 2020-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įmonių restruktūrizavimo įstatymas; būsena – negalioja; priimtas 2001-03-20; įsigaliojo 2001-07-01; nebegalioja nuo 2020-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.C69847B389DF). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos juridinių asmenų nemokumo įstatymas

### 8f2495749db8
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2020-01-01: Lietuvos Respublikos įmonių restruktūrizavimo įstatymas
Register: the cited law is not in force since 2020-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įmonių restruktūrizavimo įstatymas; būsena – negalioja; priimtas 2001-03-20; įsigaliojo 2001-07-01; nebegalioja nuo 2020-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.C69847B389DF). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos juridinių asmenų nemokumo įstatymas

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
205 straipsnis. Seimo informavimas apie valstybės kontrolieriaus atskirąją nuomonę
1. Jeigu valstybės kontrolierius nesutiko su Vyriausybės nutarimu ir dėl to pareiškė atskirąją nuomonę, jis per 3 darbo dienas po Vyriausybės posėdžio apie tai raštu praneša Seimui.
2. Gauta valstybės kontrolieriaus atskiroji nuomonė dėl Vyriausybės nutarimo ne vėliau kaip per 2 darbo dienas perduodama Audito komitetui, prireikus – ir kitiems Seimo komitetams.
>>> 3. Valstybės kontrolieriaus atskirąją nuomonę dėl Vyriausybės nutarimo Seimo komitetai svarsto artimiausiuose komitetų posėdžiuose ir išvadas pateikia Seimui.

### 7599c469455c
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos valstybės kontrolierius“, kuri paskutinį teisės aktą registre priėmė 2013-09-09
Register: „Lietuvos Respublikos valstybės kontrolierius“ adopted 10 acts, the first 2002-02-21, the last 2013-09-09.
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

---

## Lietuvos Respublikos darbo kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas
Citing article, whole:
5 straipsnis. Įstatymų pripažinimas netekusiais galios
¶1 Įsigaliojus šiam įstatymui, pripažįstami netekusiais galios:
1) Lietuvos Respublikos darbo kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas Nr. IX-926 su visais pakeitimais ir papildymais;
2) Lietuvos Respublikos darbo tarybų įstatymas Nr. IX-2500 su visais pakeitimais ir papildymais;
>>> 3) Lietuvos Respublikos įdarbinimo per laikinojo įdarbinimo įmones įstatymas Nr. XI-1379 su visais pakeitimais ir papildymais;
4) Lietuvos Respublikos garantijų komandiruotiems darbuotojams įstatymas Nr. X-199 su visais pakeitimais ir papildymais;
5) Lietuvos Respublikos delspinigių nustatymo už išmokų, susijusių su darbo santykiais, pavėluotą mokėjimą įstatymas Nr. I-1214 su visais pakeitimais ir papildymais.

### 5c59d0d13e33
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2017-07-01: Lietuvos Respublikos įdarbinimo per laikinojo įdarbinimo įmones įstatymas
Register: the cited law is not in force since 2017-07-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įdarbinimo per laikinojo įdarbinimo įmones įstatymas; būsena – negalioja; priimtas 2011-05-19; įsigaliojo 2011-12-01; nebegalioja nuo 2017-07-01 (https://e-tar.lt/portal/lt/legalAct/TAR.AFA54B21F8C3). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos darbo kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas

---

## Civilinio proceso kodeksas
Citing article, whole:
631 straipsnis. Vykdomųjų dokumentų grąžinimas
1. Vykdomasis dokumentas, pagal kurį išieškojimas nebuvo vykdomas arba buvo nevisiškai įvykdytas, yra grąžinamas išieškotojui:
1) išieškotojo prašymu;
2) jeigu skolininkas neturi turto ar pajamų, iš kurių gali būti išieškoma, išskyrus šio Kodekso 629 straipsnio 1 dalies 11 punkte nurodytą atvejį;
3) Neteko galios nuo 2024-04-01
4) jeigu nėra skolininko turto ir išieškotojo nurodytu adresu skolininkas negyvena ar nedirba, išskyrus šio Kodekso 620 straipsnio 1 dalyje numatytus atvejus, arba jeigu nežinoma juridinio asmens buveinė;
5) jeigu išieškotojas savo veiksmais sprendimo įvykdymą padaro neįmanomą;
6) jeigu skolininkas neturi kito turto, išskyrus paskutinį būstą, kuriame gyvena, ir išieškoti iš šio būsto draudžiama pagal šio Kodekso 663 straipsnio 3 dalies nuostatas;
7) jeigu antstolis nusišalino ar buvo nušalintas;
>>> 8) jeigu vykdymo veiksmai turi būti atliekami kito antstolio veiklos teritorijoje (šio Kodekso [[590 straipsnio 5 dalis]]);
9) nustačius, kad skolininkas Lietuvos Respublikos teritorijoje negyvena, nedirba ir neturi turto ar pajamų.
2. Šio straipsnio 1 dalies 2, 3, 4 ir 5 punktuose nurodytais atvejais antstolis surašo Sprendimų vykdymo instrukcijoje nustatytos formos aktą.
3. Vykdomojo dokumento grąžinimas išieškotojui per įstatymų nustatytą terminą netrukdo iš naujo pateikti šį dokumentą vykdyti.
4. Grąžindamas vykdomąjį dokumentą, išskyrus šio straipsnio 1 dalies 7 ir 8 punktuose nurodytus atvejus, antstolis panaikina visas priemones, kurių buvo imtasi išieškojimui įvykdyti.
5. Jeigu yra šiame Kodekse numatyti pagrindai grąžinti vykdomąjį dokumentą išieškotojui, tačiau nežinoma jo buvimo vieta, vykdomasis dokumentas grąžinamas jį išdavusiai institucijai.
6. Įvykdyti vykdomieji dokumentai grąžinami juos išdavusiai institucijai.
7. Rašytinis vykdomasis dokumentas grąžinamas pasirašytinai arba registruotąja pašto siunta.

Cited law (Civilinio proceso kodeksas), 590 straipsnis today:
590 straipsnis. Vykdymo vieta
1. Jeigu skolininkas yra fizinis asmuo, vykdomasis dokumentas dėl pinigų sumų išieškojimo pateikiamas vykdyti:
1) antstoliui, kurio veiklos teritorijoje yra skolininko gyvenamoji vieta;
2) kai skolininko gyvenamoji vieta nežinoma, – antstoliui, kurio veiklos teritorijoje yra skolininko turto buvimo vieta;
3) kai skolininko turto buvimo vieta nežinoma, – antstoliui, kurio veiklos teritorijoje yra skolininko darbo vieta.
2. Jeigu skolininkas yra juridinis asmuo, vykdomasis dokumentas dėl pinigų sumų išieškojimo pateikiamas vykdyti:
1) antstoliui, kurio veiklos teritorijoje yra skolininko buveinė;
2) kai skolininko buveinė nežinoma, – antstoliui, kurio veiklos teritorijoje yra skolininko turto buvimo vieta.
3. Vykdomasis dokumentas dėl nepiniginio pobūdžio išieškojimo pateikiamas vykdyti antstoliui, kurio veiklos teritorijoje turi būti atliekami vykdymo veiksmai.
4. Jeigu vykdomojo dokumento pateikimo vykdyti momentu antstolis jau vykdo išieškojimą iš skolininko, šio straipsnio 1 ir 2 dalys netaikomos ir vykdomasis dokumentas pateikiamas vykdyti antstoliui, jau vykdančiam išieškojimą iš šio skolininko.
5. Antstolis vykdymo veiksmus atlieka savo veiklos teritorijoje. Jeigu vykdymo veiksmai turi būti atliekami kito antstolio veiklos teritorijoje, išskyrus šio Kodekso 591 straipsnio 1 dalyje nurodytą atvejį, antstolis vykdomąjį dokumentą grąžina išieškotojui.
6. Apygardos teismo, kurio veiklos teritorijoje yra antstolio kontoros buveinė, pirmininkas išieškotojo prašymu gali bet kurį sprendimą pavesti vykdyti kuriam nors kitam apygardos teismo veiklos teritorijoje veiklą vykdančiam antstoliui. Lietuvos apeliacinio teismo pirmininkas išieškotojo prašymu gali bet kurį sprendimą pavesti vykdyti kuriam nors kitam kitos apygardos teismo veiklos teritorijoje veiklą vykdančiam antstoliui.

OLDER EDITION (2024-04-01) of the cited article:
590 straipsnis. Vykdymo vieta
1. Jeigu skolininkas yra fizinis asmuo, vykdomąjį dokumentą antstolis vykdo pagal šio asmens gyvenamąją vietą, jo turto buvimo vietą arba jo darbo vietą. Nepiniginio pobūdžio vykdomuosius dokumentus dėl laikinųjų apsaugos priemonių taikymo antstolis išieškotojo prašymu gali vykdyti pagal skolininko arba išieškotojo gyvenamąją vietą ar kitą jo buvimo vietą.
2. Jeigu skolininkas yra juridinis asmuo, vykdomąjį dokumentą antstolis vykdo šio skolininko buveinės arba jo turto buvimo vietoje.
3. Antstolis vykdymo veiksmus atlieka antstolio veiklos teritorijoje.
4. Jeigu vykdymo veiksmai turi būti atliekami kito antstolio veiklos teritorijoje, antstolis persiunčia vykdomąjį dokumentą išieškotojo rašte nurodytam antstoliui, o kai išieškotojas nenurodo kito antstolio, vykdomąjį dokumentą grąžina išieškotojui.
5. Apygardos teismo, kurio veiklos teritorijoje yra antstolio kontoros buveinė, pirmininkas išieškotojo prašymu gali bet kurį sprendimą pavesti vykdyti kuriam nors kitam apygardos teismo veiklos teritorijoje veiklą vykdančiam antstoliui. Lietuvos apeliacinio teismo pirmininkas išieškotojo prašymu gali bet kurį sprendimą pavesti vykdyti kuriam nors kitam kitos apygardos teismo veiklos teritorijoje veiklą vykdančiam antstoliui.

OLDER EDITION (2024-04-01) of the citing provision (631 str. 1 d. 8 p.):
1. Vykdomasis dokumentas, pagal kurį išieškojimas nebuvo vykdomas arba buvo nevisiškai įvykdytas, yra grąžinamas išieškotojui:
1) išieškotojo prašymu;
2) jeigu skolininkas neturi turto ar pajamų, iš kurių gali būti išieškoma, išskyrus šio Kodekso 629 straipsnio 1 dalies 11 punkte nurodytą atvejį;
3) Neteko galios nuo 2024-04-01
4) jeigu nėra skolininko turto ir išieškotojo nurodytu adresu skolininkas negyvena ar nedirba, išskyrus šio Kodekso 620 straipsnio 1 dalyje numatytus atvejus, arba jeigu nežinoma juridinio asmens buveinė;
5) jeigu išieškotojas savo veiksmais sprendimo įvykdymą padaro neįmanomą;
6) jeigu skolininkas neturi kito turto, išskyrus paskutinį būstą, kuriame gyvena, ir išieškoti iš šio būsto draudžiama pagal šio Kodekso 663 straipsnio 3 dalies nuostatas;
7) jeigu antstolis nusišalino ar buvo nušalintas;
8) jeigu vykdymo veiksmai turi būti atliekami kito antstolio veiklos teritorijoje (šio Kodekso 590 straipsnio 5 dalis);
9) nustačius, kad skolininkas Lietuvos Respublikos teritorijoje negyvena, nedirba ir neturi turto ar pajamų.

### c78dffcb6a24
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „590 straipsnio 5 dalis“ veda į  civilinio proceso kodekso patvirtinimo, įsigaliojimo ir įgy 590 str. 5 d., bet tekstas, kuris ten buvo 2024-04-01 redakcijoje, dabar yra 590 str. 6 d.
Reference: „590 straipsnio 5 dalis“ at 631 str. 1 d. 8 p.
Adopted / register number of the citing law: Lietuvos Respublikos civilinio proceso kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Civilinio proceso kodeksas

---

## Lietuvos Respublikos labdaros ir paramos fondų įstatymas
Citing article, whole:
6 straipsnis. Fondo registravimas ir Juridinių asmenų registro duomenys
1. Fondas turi būti įregistruotas Juridinių asmenų registre teisės aktų nustatyta tvarka.
2. Fondą registruoti galima, jeigu sudaryta fondo steigimo sutartis, sušauktas fondo steigiamasis susirinkimas, priimti jo įstatai ir sudarytas bent vienas valdymo organas bei įvykdytos kitos fondo steigimo sutartyje nustatytos prievolės.
>>> 3. Fondui įregistruoti Juridinių asmenų registre šiam registrui pateikiami fondo steigimo sutartis, įstatai ir kiti Civilinio kodekso [[2.64 straipsnyje]] nurodyti dokumentai.
4. Nuo fondo įregistravimo Juridinių asmenų registre fondas laikomas įsteigtu.
>>> 5. Be Civilinio kodekso [[2.66 straipsnyje]] išvardytų duomenų, Juridinių asmenų registre nurodomas fondo veiklos laikotarpis, jeigu jis yra ribotas.

### 93120024659f
Tool says: the reference is older than the law that has this title today.
Details: „2.64 straipsnyje“ → Lietuvos Respublikos civilinio kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Civilinis kodeksa civilinio kodekso
Reference: „2.64 straipsnyje“ at 6 str. 3 d.
Register: the law that has this title today is in force since 2001-07-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos civilinio kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Civilinis kodeksas; būsena – galioja; priimtas 2000-07-18; įsigaliojo 2000-09-06; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.8A39C83848CB). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos labdaros ir paramos fondų įstatymas

### 6aad1d3281e3
Tool says: the reference is older than the law that has this title today.
Details: „2.66 straipsnyje“ → Lietuvos Respublikos civilinio kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Civilinis kodeksa civilinio kodekso
Reference: „2.66 straipsnyje“ at 6 str. 5 d.
Register: the law that has this title today is in force since 2001-07-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos civilinio kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Civilinis kodeksas; būsena – galioja; priimtas 2000-07-18; įsigaliojo 2000-09-06; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.8A39C83848CB). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos labdaros ir paramos fondų įstatymas

---

## Lietuvos Respublikos užimtumo įstatymas
Citing article, long: the part in question whole, the rest shortened:
64 straipsnis. Įstatymo pripažinimas netekusiu galiu
>>> Pripažinti netekusiu galios Lietuvos Respublikos užimtumo rėmimo įstatymą Nr. X-694 su visais pakeitimais ir papildymais.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
Respublikos Prezidentė Dalia Grybauskaitė
Lietuvos Respublikos
užimtumo įstatymo
priedas
ĮGYVENDINAMI EUROPOS SĄJUNGOS TEISĖS AKTAI
1. 2006 m. gruodžio 12 d. Europos Parlamento ir Tarybos direktyva 2006/123/EB dėl paslaugų vidaus rinkoje.
2. 2009 m. gegužės 25 d. Tarybos direktyva 2009/50/EB dėl trečiųjų šalių piliečių atvykimo ir apsigyvenimo sąlygų siekiant dirbti aukštos kvalifikacijos darbą.
3. 2009 m. birželio 18 d. Europos Parlamento ir Tarybos direktyva 2009/52/EB, kuria numatomi sankcijų ir priemonių nelegaliai esančių trečiųjų šalių piliečių darbdaviams  […]
4. Neteko galios nuo 2026-05-22
Punkto naikinimas:
5. 2013 m. birželio 26 d. Europos Parlamento ir Tarybos direktyva 2013/33/ES, kuria nustatomos normos dėl tarptautinės apsaugos prašytojų priėmimo (nauja redakcija).
6. 2014 m. vasario 26 d. Europos Parlamento ir Tarybos direktyva 2014/36/ES dėl trečiųjų šalių piliečių atvykimo ir buvimo tikslu dirbti sezoniniais darbuotojais sąlygų.
7. 2014 m. balandžio 16 d. Europos Parlamento ir Tarybos direktyva 2014/54/ES dėl priemonių, kad darbuotojai galėtų lengviau naudotis laisvo darbuotojų judėjimo teisėmis.
8. 2024 m. balandžio 24 d. Europos Parlamento ir Tarybos direktyva (ES) 2024/1233 dėl vienos prašymų išduoti vieną leidimą trečiųjų valstybių piliečiams gyventi ir dirbti […]
Priedo pakeitimai:
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos užimtumo įstatymo Nr. XII-2470 63 straipsnio pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos užimtumo įstatymo Nr. XII-2470 12, 13, 20, 22, 23, 24, 25, 26, 29, 31, 32, 35, 36, 37, 39, 40, 41, 42, 46, 48, 56, 57, 58, 60 straipsnių pakeitimo ir […]
3.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos užimtumo įstatymo Nr. XII-2470 III skyriaus pirmojo skirsnio pavadinimo ir 12, 20, 36, 37 straipsnių pakeitimo ir Įstatymo papildymo 12-1 straipsniu  […]
4.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos užimtumo įstatymo Nr. XII-2470 13, 16, 20, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 35, 37, 38, 39, 39-1, 40, 41, 42, 44, 45, 47, 48 ir 49 straips […]
5.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos užimtumo įstatymo Nr. XII-2470 35, 37, 38, 39, 39-1, 40, 41, 44, 50, 54 straipsnių pakeitimo ir 51, 52, 53 straipsnių pripažinimo netekusiais galios  […]
6.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos užimtumo įstatymo Nr. XII-2470 35, 37, 38, 39, 39-1, 40, 41, 44, 50, 54 straipsnių pakeitimo ir 51, 52, 53 straipsnių pripažinimo netekusiais galios  […]
7.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos užimtumo įstatymo Nr. XII-2470 1 straipsnio pakeitimo įstatymas
8.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos užimtumo įstatymo Nr. XII-2470 1, 35, 56, 57, 58 straipsnių pakeitimo ir Įstatymo papildymo 30-1 straipsniu įstatymas
9.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos užimtumo įstatymo Nr. XII-2470 12-1 straipsnio pakeitimo įstatymas
10.
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
Nr. KT41-N12/2019, 2019-10-31, paskelbta TAR 2019-10-31, i. k. 2019-17396
Dėl Lietuvos Respublikos užimtumo įstatymo 22 straipsnio 1 dalies 5 punkto ir 24 straipsnio 4 dalies 4 punkto atitikties Lietuvos Respublikos Konstitucijai
11.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos užimtumo įstatymo Nr. XII-2470 22 ir 24 straipsnių pakeitimo įstatymas
12.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos užimtumo įstatymo Nr. XII-2470 12, 20, 22, 24, 25, 35, 41, 42, 45, 47, 48 straipsnių pakeitimo ir Įstatymo papildymo 30-2 straipsniu įstatymas
13.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos užimtumo įstatymo Nr. XII-2470 papildymo 5-1 straipsniu ir 24, 25, 35, 37, 41, 42, 44 straipsnių pakeitimo įstatymas
14.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos užimtumo įstatymo Nr. XII-2470 5-1, 13, 24, 35, 37, 38, 39, 41, 42, 44, 49 ir 50 straipsnių pakeitimo įstatymas
15.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos užimtumo įstatymo Nr. XII-2470 5-1 straipsnio pakeitimo įstatymas
16.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos užimtumo įstatymo Nr. XII-2470 1, 8, 10, 22, 24, 25, 37, 44, 47 ir 49 straipsnių pakeitimo įstatymas
17.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos užimtumo įstatymo Nr. XII-2470 5-1, 20, 25, 35, 37, 38, 41, 42, 43, 44, 47, 55 straipsnių pakeitimo ir Įstatymo papildymo 48-1 straipsniu įstatymas
18.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos užimtumo įstatymo Nr. XII-2470 25, 41, 42, 44 ir 48-1 straipsnių pakeitimo įstatymas
19.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos užimtumo įstatymo Nr. XII-2470 papildymo 5-2 straipsniu įstatymas
20.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos užimtumo įstatymo Nr. XII-2470 56 straipsnio pakeitimo įstatymas
21.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos užimtumo įstatymo Nr. XII-2470 5-1 ir 25 straipsnių pakeitimo įstatymas
22.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos užimtumo įstatymo Nr. XII-2470 38, 41, 42 ir 48-1 straipsnių pakeitimo įstatymas
23.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos užimtumo įstatymo Nr. XII-2470 35 ir 41 straipsnių pakeitimo įstatymas
24.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos užimtumo įstatymo Nr. XII-2470 5-1, 25, 35, 41, 42, 43 ir 48-1 straipsnių pakeitimo įstatymas
25.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos užimtumo įstatymo Nr. XII-2470 56 ir 57 straipsnių pakeitimo įstatymas
26.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos užimtumo įstatymo Nr. XII-2470 10 straipsnio pakeitimo įstatymas
27.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos užimtumo įstatymo Nr. XII-2470 IV skyriaus pavadinimo, 55, 56, 57, 60 straipsnių pakeitimo ir Įstatymo papildymo 56-1, 59-1, 59-2 straipsniais įstaty […]
28.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos užimtumo įstatymo Nr. XII-2470 IV skyriaus pavadinimo, 55, 56, 57, 60 straipsnių pakeitimo ir Įstatymo papildymo 59-1, 59-2 straipsniais įstatymo Nr. […]
29.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos užimtumo įstatymo Nr. XII-2470 5-1, 41 ir 42 straipsnių pakeitimo įstatymas
30.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos užimtumo įstatymo Nr. XII-2470 1, 12, 16, 20, 22, 24, 28, 29, 30, 31, 36, 37, 38, 39-1, 40, 44, 46, 47, 48, 48-1 straipsnių ir priedo pakeitimo ir Įs […]
31.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos užimtumo įstatymo Nr. XII-2470 1, 25, 30-1, 48, 56-1 ir 57 straipsnių pakeitimo įstatymas
32.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos užimtumo įstatymo Nr. XII-2470 25 ir 48 straipsnių pakeitimo įstatymas
33.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos užimtumo įstatymo Nr. XII-2470 22 ir 24 straipsnių pakeitimo įstatymas
34.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos užimtumo įstatymo Nr. XII-2470 2, 16, 20, 24, 25, 30-2, 35, 38, 41, 42, 43, 44, 45 ir 47 straipsnių pakeitimo įstatymas
35.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos užimtumo įstatymo Nr. XII-2470 37, 39-2 ir 39-3 straipsnių pakeitimo įstatymas
36.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos užimtumo įstatymo Nr. XII-2470 2, 4, 5-1, 16, 17, 20, 24, 25, 30-1, 30-2, 31, 32, 35, 38, 39-3, 40, 41, 42, 43, 44, 45, 47, 48, 48-1, 50 straipsnių,  […]
37.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos užimtumo įstatymo Nr. XII-2470 24 straipsnio pakeitimo įstatymas
38.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos užimtumo įstatymo Nr. XII-2470 16, 30-1 ir 57 straipsnių pakeitimo įstatymas
39.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos užimtumo įstatymo Nr. XII-2470 6 straipsnio pakeitimo įstatymas
40.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos užimtumo įstatymo Nr. XII-2470 4 straipsnio pakeitimo įstatymas
41.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos užimtumo įstatymo Nr. XII-2470 56 straipsnio pakeitimo įstatymas
42.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos užimtumo įstatymo Nr. XII-2470 30-1 straipsnio pakeitimo įstatymas
43.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos užimtumo įstatymo Nr. XII-2470 1, 12, 16, 20, 22, 24, 28, 29, 30, 31, 36, 37, 38, 39-1, 40, 44, 46, 47, 48, 48-1 straipsnių ir priedo pakeitimo ir Įs […]
44.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos užimtumo įstatymo Nr. XII-2470 60 straipsnio pakeitimo įstatymas
45.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos užimtumo įstatymo Nr. XII-2470 1, 24, 56, 57 straipsnių ir priedo pakeitimo įstatymas
46.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos užimtumo įstatymo Nr. XII-2470 48-1 ir 48-2 straipsnių pakeitimo įstatymas

### 9cf5ab51e574
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2017-07-01: Lietuvos Respublikos užimtumo rėmimo įstatymas
Register: the cited law is not in force since 2017-07-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos užimtumo rėmimo įstatymas; būsena – negalioja; priimtas 2006-06-15; įsigaliojo 2006-08-01; nebegalioja nuo 2017-07-01 (https://e-tar.lt/portal/lt/legalAct/TAR.4C18D17F9BA5). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos užimtumo įstatymas

---

## Lietuvos Respublikos įstatymo "Dėl SSRS valstybės saugumo komiteto (NKVD, NKGB, MGB, KGB) vertinimo ir šios organizacijos kadrinių darbuotojų dabartinės veiklos
Citing article, long: the part in question whole, the rest shortened:
1 straipsnis. Buvusių VSK kadrinių darbuotojų veiklos tyrimas
1. Buvę SSRS valstybės saugumo komiteto (NKVD, NKGB, MGB, KGB - toliau VSK) kadriniai darbuotojai, dirbantys įstatymo “Dėl SSRS valstybės saugumo komiteto (NKVD, NKGB, MG […]
2. Buvę VSK kadriniai darbuotojai, prašantys priimti juos dirbti įstatymo “Dėl SSRS valstybės saugumo komiteto (NKVD, NKGB, MGB, KGB) vertinimo ir šios organizacijos kadr […]
3. Darbdavys (jo įgaliotas atstovas) privalo pranešimą apie darbuotojo buvusį darbą VSK, gautą ne iš jo paties, bet kitu teisėtu būdu arba iškilus neaiškumui dėl darbuoto […]
4. Lietuvos gyventojų genocido ir rezistencijos tyrimo centras ir Valstybės saugumo departamentas privalo pateikti darbdaviui šio straipsnio 3 dalyje nurodytą bendrą išva […]
>>> 5. Jeigu Lietuvos gyventojų genocido ir rezistencijos tyrimo centras ir Valstybės saugumo departamentas pateikia bendrą išvadą, kad asmuo negali dirbti įstatymo “Dėl SSRS valstybės saugumo komiteto (NKVD, NKGB, MGB, KGB) vertinimo ir šios organizacijos kadrinių darbuotojų dabartinės veiklos” 2 straipsnyje nurodytose institucijose, įmonėse, įstaigose, organizacijose, darbdavys (jo įgaliotas atstovas) privalo ne vėliau kaip kitą darbo dieną po išvados gavimo atleisti darbuotoją iš darbo. Tokie darbuotojai atleidžiami iš darbo pagal Darbo sutarties įstatymo [[26 straipsnio 14 punktą]] - kai darbo sutartis prieštarauja įstatymų reikalavimams (Darbo sutarties įstatymo 31 straipsnis), nepaisant to, kad toks atleidimo pagrindas nenustatytas šių asmenų atleidimą iš darbo reglamentuojančiuose specialiuose įstatymuose (statutuose).
6. Jeigu per šio straipsnio 4 dalyje nurodytą laiką Lietuvos gyventojų genocido ir rezistencijos tyrimo centras ir Valstybės saugumo departamentas negali pateikti bendros […]
7. Nušalintam nuo darbo (pareigų) darbuotojui sustabdomas darbo užmokesčio mokėjimas. Jeigu per darbuotojo nušalinimo nuo darbo (pareigų) laiką darbdaviui nepateikiama ši […]
8. Jeigu asmuo, kuris buvo VSK darbuotoju, ne vėliau kaip per 20 dienų nuo šio įstatymo įsigaliojimo dienos praneša darbdaviui, kad jis buvo VSK kadriniu darbuotoju ir dė […]
9. Advokatas, kuris buvo VSK kadriniu darbuotoju, apie tai per 20 dienų nuo įstatymo įsigaliojimo turi raštu pranešti Lietuvos advokatų tarybai ir teisingumo ministrui.
10. Lietuvos advokatų taryba, gavusi iš advokato informaciją apie jo darbą VSK ir atitinkamą informaciją iš Lietuvos gyventojų genocido ir rezistencijos tyrimo centro bei […]
11. Jeigu informacija apie advokato darbą VSK yra gauta ne iš paties advokato, o kitu teisėtu būdu ir ją patvirtina Lietuvos gyventojų genocido ir rezistencijos tyrimo ce […]
12. Pagal įstatymą “Dėl SSRS valstybės saugumo komiteto (NKVD, NKGB, MGB, KGB) vertinimo ir šios organizacijos kadrinių darbuotojų dabartinės veiklos” VSK kadriniu darbuo […]
13. Vertinant, ar buvę VSK kadriniai darbuotojai tyrė tik kriminalines bylas, kriminalinėmis nelaikomos bylos, kai politiškai persekiojamiems asmenims apgaulingai buvo ta […]

### 6bc0be4f3117
Tool says: a law that is no longer in force is cited.
Details: „26 straipsnio 14 punktą“ → Lietuvos Respublikos darbo sutarties įstatymas darbo sutarties įstatymo
Reference: „26 straipsnio 14 punktą“ at 1 str. 5 d.
Register: the cited law is not in force since 2003-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos darbo sutarties įstatymas; būsena – negalioja; priimtas 1991-11-28; įsigaliojo 1992-01-01; nebegalioja nuo 2003-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.2CE9084B15DA). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymo "Dėl SSRS valstybės saugumo komiteto (NKVD, NKGB, MGB, KGB) vertinimo ir šios organizacijos kadrinių darbuotojų dabartinės veiklos" įgyvendinimo įstatymas

---

## Lietuvos Respublikos kraujo donorystės įstatymas
Citing article, whole:
18 straipsnis. Įstatymo įsigaliojimas
1. Šis įstatymas įsigalioja nuo 1997 m. sausio 1 d.
>>> 2. Šio įstatymo 3 straipsnis, 5 straipsnio 3 dalis, 7 straipsnio 1 dalies 7 punktas, [[9, 12 ir 14 straipsniai]] įsigalioja, o 7^1 straipsnis netenka galios nuo 1997 m. liepos 1 d.

Cited law (Lietuvos Respublikos kraujo donorystės įstatymas): there is no heading „12 straipsnis“ in the law today.
Straipsnio „12 straipsnis“ antraštės puslapyje NĖRA. Gretimi rasti straipsniai: 11 (iš viso antraščių: 18).

### 09e7cf974790
Tool says: the cited place of the same law has been repealed.
Details: „9, 12 ir 14 straipsniai“ → Lietuvos Respublikos kraujo donorystės įstatymas 12
Reference: „9, 12 ir 14 straipsniai“ at 18 str. 2 d.
COMPLETE list of the article numbers printed on the official page of the cited law (18), read to the end; 12 is not among them: 1, 2, 3, 4, 5, 6, 7, 7^1, 8, 9, 10, 11, 14, 15, 16, 17, 18, 19
The official page marks 12 as repealed from 2004-03-01.
Article 5 of the same law, named earlier in the sentence:
5 straipsnis. Kraujo paėmimo iš donorų tvarka
1. Kraujo ar kraujo sudėtinių dalių paėmimo iš donoro tvarką, davimo dozes ir dažnumą nustato Sveikatos apsaugos ministerija.
2. Imti iš donoro kraują ar kraujo sudėtines dalis galima kraujo donorystės įstaigoje arba jos išvažiuojamuosiuose padaliniuose.
3. Imti iš donoro kraują ar kraujo sudėtines dalis turi teisę tik sertifikatą turintys asmens sveikatos priežiūros specialistai. Sertifikato kraujui imti išdavimo tvarką nustato kiti įstatymai ir teisės aktai.
Adopted / register number of the citing law: Lietuvos Respublikos kraujo donorystės įstatymas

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

### a27864c6e362
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2020-01-01: Lietuvos Respublikos įmonių bankroto įstatymas
Register: the cited law is not in force since 2020-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įmonių bankroto įstatymas; būsena – negalioja; priimtas 2001-03-20; įsigaliojo 2001-07-01; nebegalioja nuo 2020-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.0808D5C392B2). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos civilinio proceso kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Civilinio proceso kodeksas

---

## Lietuvos Respublikos branduolinės energijos įstatymas
Citing article, whole:
48 straipsnis. Eksploatavimo nutraukimo fondas
1. Pagrindinis eksploatavimo nutraukimo fondo tikslas – kaupti lėšas, reikalingas saugiai nutraukti branduolinės energetikos objekto eksploatavimą ir saugiai tvarkyti radioaktyviąsias atliekas, įskaitant panaudotą branduolinį kurą. Eksploatavimo nutraukimo fondas (ar fondai) steigiami įstatymu. Įstatymas dėl eksploatavimo nutraukimo fondo, be kita ko, nustato:
1) fondo lėšų kaupimo šaltinius;
2) užduotis, kurioms kaupiamos lėšos;
3) lėšų kaupimo ir naudojimo valdymo ir kontrolės principus;
>>> 4) lėšų panaudojimo iki branduolinės energetikos objekto eksploatavimo nutraukimo pradžios principus, nepažeidžiant šio straipsnio [[1 dalyje]] nustatyto pagrindinio eksploatavimo nutraukimo fondo tikslo ir šio straipsnio 2 dalies nuostatos;
5) priemones lėšų kaupimo tęstinumui, kai branduolinės energetikos objekto eksploatavimas nutraukiamas dėl nenumatytų aplinkybių.
2. Eksploatavimo nutraukimo fondo lėšos gali būti naudojamos tik toms priemonėms ir tiems uždaviniams, kuriems buvo kaupiamos pagal lėšų tikslinę paskirtį, įgyvendinti.
DEŠIMTASIS SKIRSNIS
DARBO SANTYKIŲ YPATUMAI BRANDUOLINĖS ENERGETIKOS SRITYJE

Cited place: in the same article, shown above.

### 2b1c7ed15a41
Tool says: the provision refers to itself.
Details: 48 str. 1 d. 4 p. nurodo pats save: „1 dalyje“ veda į 48 str. 1 d. (į dalį, kurioje pats yra)
Reference: „1 dalyje“ at 48 str. 1 d. 4 p.
Adopted / register number of the citing law: Lietuvos Respublikos branduolinės energijos įstatymas

---

## Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusi
Citing article, whole:
5 straipsnis. Senaties terminų ir teisenos taikymas
>>> 1. Šio įstatymo 3 straipsnyje numatytais atvejais administracinį teisės pažeidimą perkvalifikavus pagal Administracinių nusižengimų kodeksą, taikomi Administracinių teisės pažeidimų kodekso [[35 straipsnyje]] nustatyti terminai.
>>> 2. Administracinių teisės pažeidimų, dėl kurių protokolai, o Administracinių teisės pažeidimų kodekso [[262 straipsnyje]] nurodytais atvejais – pareiškimai surašyti po 2017 m. sausio 1 d., teisena vyksta pagal Administracinių nusižengimų kodeksą.
3. Administracinių teisės pažeidimų, dėl kurių protokolai, o Administracinių teisės pažeidimų kodekso 262 straipsnyje nurodytais atvejais – pareiškimai surašyti iki 2017 m. sausio 1 d. ir kurie buvo perkvalifikuoti vadovaujantis šio įstatymo 4 straipsniu, teisena vyksta pagal Administracinių nusižengimų kodeksą.
>>> 4. Kitais, šio straipsnio 2 ir 3 dalyse nenurodytais, atvejais teisena vyksta pagal iki 2017 m. sausio 1 d. galiojusį Administracinių teisės pažeidimų kodeksą.

### 759c98b1f4fc
Tool says: a law that is no longer in force is cited.
Details: „35 straipsnyje“ → Lietuvos Respublikos administracinių teisės pažeidimų kodeksas administracinių teisės pažeidimų kodekso
Reference: „35 straipsnyje“ at 5 str. 1 d.
Register: the cited law is not in force since 2017-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos administracinių teisės pažeidimų kodeksas; būsena – negalioja; priimtas 1984-12-13; įsigaliojo 1985-04-01; nebegalioja nuo 2017-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.FC2B71C84492). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusižengimų kodeksas

### 66a1feffeda5
Tool says: a law that is no longer in force is cited.
Details: „262 straipsnyje“ → Lietuvos Respublikos administracinių teisės pažeidimų kodeksas administracinių teisės pažeidimų kodekso
Reference: „262 straipsnyje“ at 5 str. 2 d.
Register: the cited law is not in force since 2017-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos administracinių teisės pažeidimų kodeksas; būsena – negalioja; priimtas 1984-12-13; įsigaliojo 1985-04-01; nebegalioja nuo 2017-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.FC2B71C84492). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusižengimų kodeksas

### c40d224ade93
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2017-01-01: Lietuvos Respublikos administracinių teisės pažeidimų kodeksas
Register: the cited law is not in force since 2017-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos administracinių teisės pažeidimų kodeksas; būsena – negalioja; priimtas 1984-12-13; įsigaliojo 1985-04-01; nebegalioja nuo 2017-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.FC2B71C84492). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusižengimų kodeksas

---

## Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį
Citing article, whole:
8 straipsnis. Nusikaltimai, už kuriuos nuteistiems asmenims amnestija netaikoma
>>> ¶1 Amnestija netaikoma asmenims, nuteistiems už: genocidą pagal Įstatymą „Dėl atsakomybės už Lietuvos gyventojų genocidą“ (nuteistiems iki Baudžiamojo kodekso 71 straipsnio įsigaliojimo), itin pavojingus valstybinius nusikaltimus (Baudžiamojo kodekso 62–71 straipsniai); banditizmą (Baudžiamojo kodekso 75 straipsnis); masines riaušes (Baudžiamojo kodekso 78 straipsnis); neteisėto užsieniečių gabenimo per Lietuvos Respublikos valstybės sieną arba neteisėtai valstybės sieną perėjusių užsieniečių slėpimo ar gabenimo Lietuvos Respublikoje organizavimą (Baudžiamojo kodekso 82^1 straipsnio 3 dalis); susisiekimo kelių ir transporto priemonių sugadinimą (Baudžiamojo kodekso 85 straipsnio 2 ir 3 dalys); tyčinį nužudymą (Baudžiamojo kodekso 104 straipsnis); tyčinį nužudymą sunkinančiomis aplinkybėmis (Baudžiamojo kodekso 105 straipsnis); išžaginimą (Baudžiamojo kodekso 118 straipsnio 2 ir 4 dalys); įkaitų paėmimą (Baudžiamojo kodekso 131^1 straipsnio 2 dalis); prekybą žmonėmis (Baudžiamojo kodekso 131^3 straipsnis); kėsinimąsi į policininko ar policijos rėmėjo gyvybę (Baudžiamojo kodekso 203^1 straipsnis); nusikalstamą susivienijimą (Baudžiamojo kodekso 227^1 straipsnio 2 dalis); teroro aktą (Baudžiamojo kodekso 227^3 straipsnis); neteisėtą stipriai veikiančių ar nuodingųjų medžiagų gaminimą arba realizavimą (Baudžiamojo kodekso 232 straipsnio 2 dalis); neteisėtą psichotropinių ar narkotinių medžiagų gaminimą, įsigijimą, laikymą, gabenimą, siuntimą, pardavimą ar kitokį platinimą (Baudžiamojo kodekso 232^1 straipsnio 4 ir 5 dalys); psichotropinių ar narkotinių medžiagų grobimą (Baudžiamojo kodekso 232^2 straipsnio 2 ir 3 dalys); lenkimą vartoti psichotropines ar narkotines medžiagas (Baudžiamojo kodekso 232^5 straipsnio 2 ir 3 dalys); radioaktyviųjų medžiagų grobimą (Baudžiamojo kodekso 234^2 straipsnis); nusikalstamų grupių ginklavimą (Baudžiamojo kodekso 234^4 straipsnis); orlaivio nuvarymą (Baudžiamojo kodekso 249^2 straipsnis); plėšimą (Baudžiamojo kodekso 272 straipsnio 2 ir 3 dalys); turto prievartavimą (Baudžiamojo kodekso 273 straipsnio 3 dalis); kyšio priėmimą (Baudžiamojo kodekso 282 straipsnio 3 dalis); kontrabandą (Baudžiamojo kodekso [[312 straipsnio 3 dalis]]); karo nusikaltimus (Baudžiamojo kodekso 333–339 straipsniai).

### 80e25537c358
Tool says: the reference is older than the law that has this title today.
Details: „312 straipsnio 3 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas 312 str. 3 d.
Reference: „312 straipsnio 3 dalis“ at 8 str. 1 d.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį

---

## Lietuvos Respublikos gyventojų pajamų mokesčio įstatymas
Citing article, whole:
39 straipsnis. Įstatymo taikymas ir pasiūlymai Vyriausybei
1. Šis Įstatymas įsigalioja nuo 2003 m. sausio 1 d.
2. Šio Įstatymo 2 straipsnio 14 dalies 7 punkto nuostatos dėl akcijų kainų skirtumo, apmokėto pinigais, ir 15 straipsnio nuostatos taikomos nuo 2004 m. sausio 1 d.
3. Lietuvos Respublikos Vyriausybė arba jos įgaliota institucija ir centrinis mokesčio administratorius visus šiam Įstatymui įgyvendinti reikalingus teisės aktus parengia ir patvirtina ne vėliau kaip likus 3 mėnesiams iki šio Įstatymo įsigaliojimo.
4. Nuo 2003 m. sausio 1 d. pripažįstami netekusiais galios:
>>> 1) Lietuvos Respublikos fizinių asmenų pajamų mokesčio laikinasis įstatymas (Žin., 1990, Nr. 31-742; 1991, Nr. 6-170, Nr. 19-501, Nr. 22-569; 1992, Nr. 7-150, Nr. 14-388; 1993, Nr. 30-681, Nr. 59-1144; 1994, Nr. 30-531, Nr. 58-1135; 1995, Nr. 34-814, Nr. 44-1077; 1996, Nr. 11-285, Nr. 35-858, Nr. 46-1104, Nr. 62-1464, Nr. 71-1716, Nr. 73-1747; 1997, Nr. 28-662, Nr. 61-1443, Nr. 63-1474; 1998, Nr. 8-162, Nr. 90-2481; 1999, Nr. 19-515, Nr. 33-947, Nr. 55-1770, Nr. 60-1950, Nr. 66-2121, Nr. 109-3174, Nr. 113-3290; 2000, Nr. 5-127, Nr. 34-955, Nr. 53-1522, Nr. 64-1911, 1943, Nr. 84-2534, Nr. 89-2747, Nr. 90-2781, Nr. 113-3603; 2001, Nr. 39-1329, Nr. 41-1421, Nr. 62-2217, 2236, Nr. 110-3993, 3994, Nr. 111-4023; 2002, Nr. 62-2492);
2) Lietuvos Respublikos įstatymas „Dėl Lietuvos Respublikos fizinių asmenų pajamų mokesčio laikinojo įstatymo galiojimo pratęsimo“ (Žin., 1993, Nr. 2-27);
3) Lietuvos Respublikos įstatymas „Dėl Lietuvos Respublikos fizinių asmenų pajamų mokesčio laikinojo įstatymo galiojimo pratęsimo“ (Žin., 1993, Nr. 70-1305);
4) Lietuvos Respublikos įstatymo „Dėl Lietuvos Respublikos mokesčių įstatymų papildymo“ (Žin., 1996, Nr. 1-3) 2 straipsnis;
5) Lietuvos Respublikos Aukščiausiosios Tarybos nutarimas „Dėl Lietuvos Respublikos fizinių asmenų pajamų mokesčio laikinojo įstatymo įsigaliojimo“ (Žin., 1990, Nr. 31-743);
6) Lietuvos Respublikos Aukščiausiosios Tarybos nutarimas „Dėl Lietuvos Respublikos Aukščiausios Tarybos nutarimo „Dėl Lietuvos Respublikos fizinių asmenų pajamų mokesčio laikinojo įstatymo įsigaliojimo“ pirmojo punkto taikymo“ (Žin., 1991, Nr. 5-141);
7) Lietuvos Respublikos Aukščiausiosios Tarybos nutarimas „Dėl Lietuvos Respublikos fizinių asmenų pajamų mokesčio laikinojo įstatymo 10 straipsnio įsigaliojimo tvarkos“ (Žin., 1991, Nr. 6-169);
8) Lietuvos Respublikos Aukščiausiosios Tarybos nutarimas „Dėl Lietuvos Respublikos įstatymo „Dėl Lietuvos Respublikos fizinių asmenų pajamų mokesčio laikinojo įstatymo 5 straipsnio pakeitimo“ įsigaliojimo“ (Žin., 1991, Nr. 22-570);
9) Lietuvos Respublikos Aukščiausiosios Tarybos nutarimas „Dėl Lietuvos Respublikos Aukščiausios Tarybos nutarimo „Dėl Lietuvos Respublikos fizinių asmenų pajamų mokesčio laikinojo įstatymo įsigaliojimo“ 8 punkto pakeitimo“ (Žin., 1991, Nr. 22-571);
10) Lietuvos Respublikos Aukščiausiosios Tarybos nutarimas „Dėl minimalaus gyvenimo lygio ir fizinių asmenų pajamų mokesčio neapmokestinamojo minimumo“ (Žin., 1991, Nr. 20-523);
11) Lietuvos Respublikos Aukščiausiosios Tarybos nutarimas „Dėl Lietuvos Respublikos įstatymo „Dėl Lietuvos Respublikos fizinių asmenų pajamų mokesčio laikinojo įstatymo pakeitimo ir papildymo“ įsigaliojimo“ (Žin., 1992, Nr. 7-151);
12) Lietuvos Respublikos Aukščiausiosios Tarybos nutarimas „Dėl Lietuvos Respublikos įstatymo „Dėl Lietuvos Respublikos fizinių asmenų pajamų mokesčio laikinojo įstatymo pakeitimo ir papildymo“ įsigaliojimo“ (Žin., 1992, Nr. 14-389);
13) Lietuvos Respublikos Seimo nutarimas „Dėl Lietuvos Respublikos įstatymo „Dėl Lietuvos Respublikos fizinių asmenų pajamų mokesčio laikinojo įstatymo pakeitimo ir papildymo“ taikymo“ (Žin., 1993, Nr. 31-717);
14) Lietuvos Respublikos Seimo nutarimas „Dėl Lietuvos Respublikos įstatymo „Dėl Lietuvos Respublikos fizinių asmenų pajamų mokesčio laikinojo įstatymo pakeitimo“ įgyvendinimo tvarkos“ (Žin., 1993, Nr.59-1145).

### 688f3ddcd9af
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2003-01-01: Lietuvos Respublikos fizinių asmenų pajamų mokesčio laikinasis įstatymas
Register: the cited law is not in force since 2003-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos fizinių asmenų pajamų mokesčio laikinasis įstatymas; būsena – negalioja; priimtas 1990-10-05; įsigaliojo 1990-10-13; nebegalioja nuo 2003-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.D72EC8D26124). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos gyventojų pajamų mokesčio įstatymas

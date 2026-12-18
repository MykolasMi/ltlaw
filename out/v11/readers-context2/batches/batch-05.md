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

## Lietuvos Respublikos baudžiamojo kodekso, patvirtinto 2000 m. rugsėjo 26 d. įstatymu Nr. VIII-1968, Baudžiamojo proceso kodekso, patvirtinto 2002 m. kovo 14 d. 
Citing article, whole:
2 straipsnis. Pagrindinės Įstatymo sąvokos
1. Bausmių vykdymo kodeksas – Bausmių vykdymo kodeksas, patvirtintas 2002 m. birželio 27 d. įstatymu Nr. IX-994 (Žin., 2002, Nr. 73-3084).
2. Naujasis Baudžiamasis kodeksas – Baudžiamasis kodeksas, patvirtintas 2000 m. rugsėjo 26 d. įstatymu Nr. VIII-1968 (Žin., 2000, Nr. 89-2741).
3. Naujasis Baudžiamojo proceso kodeksas – Baudžiamojo proceso kodeksas, patvirtintas 2002 m. kovo 14 d. įstatymu Nr. IX-785 (Žin., 2002, Nr. 37-1341).
>>> 4. Pataisos darbų kodeksas – Pataisos darbų kodeksas, patvirtintas 1971 m. birželio 15 d. įstatymu Nr. VIII-7 (Žin., 1971, Nr. 20-142), su pakeitimais ir papildymais iki 2003 m. gegužės 1 d.
5. Senasis Baudžiamasis kodeksas – Baudžiamasis kodeksas, patvirtintas 1961 m. birželio 26 d. įstatymu (Žin., 1961, Nr. 18-147), su pakeitimais ir papildymais iki 2003 m. gegužės 1 d.
6. Senasis Baudžiamojo proceso kodeksas – Baudžiamojo proceso kodeksas, patvirtintas 1961 m. birželio 26 d. įstatymu (Žin., 1961, Nr. 18-148), su pakeitimais ir papildymais iki 2003 m. gegužės 1 d.

### xa3cc9fdeb71
Tool says: the date or number of a cited act does not agree with the register.
Details: cituojamo akto data ar numeris nesutampa | cited: 1971-06-15, register: ['1971-07-15'], number: VIII-7
Adopted / register number of the citing law: Lietuvos Respublikos baudžiamojo kodekso, patvirtinto 2000 m. rugsėjo 26 d. įstatymu Nr. VIII-1968, Baudžiamojo proceso kodekso, patvirtinto 2002 m. kovo 14 d. įstatymu Nr. IX-785, ir Bausmių vykdymo 

---

## Lietuvos Respublikos akcinių bendrovių įstatymas
Citing article, whole:
44 straipsnis. Įstatinio kapitalo didinimas iš bendrovės lėšų
1. Įstatinis kapitalas gali būti didinamas visuotinio susirinkimo nutarimu iš nepaskirstytojo rezultato, akcijų priedų ar rezervų išleidžiant naujas akcijas, kurios nemokamai perduodamos akcininkams, arba padidinant anksčiau išleistų akcijų nominalias vertes.
2. Padidinti įstatinį kapitalą visuotinis susirinkimas nutaria vadovaudamasis bendrovės finansine atskaitomybe, sudaryta ne anksčiau kaip prieš 30 dienų.
3. Iš nepaskirstytojo pelno, akcijų priedų ar rezervų draudžiama didinti bendrovės įstatinį kapitalą, kol nepadengti finansinėje atskaitomybėje apskaityti bendrovės nuostoliai.
>>> 4. Padidinus įstatinį kapitalą iš bendrovės lėšų, bendrovės įstatų pakeitimai registruojami Įmonių rejestro įstatymo nustatyta tvarka. Kartu su kitais dokumentais įmonių rejestro tvarkytojui pateikiama ir bendrovės finansinė atskaitomybė (balansas).
5. Kai bendrovė iš nepaskirstytojo pelno, akcijų priedų ar rezervų didina įstatinį kapitalą, akcininkai turi teisę nemokamai gauti naujų akcijų, kurių skaičius būtų proporcingas jiems nuosavybės teise priklausančių akcijų nominaliai vertei, išskyrus šio įstatymo 35 straipsnio antrojoje dalyje ir šio straipsnio šeštojoje dalyje numatytus atvejus. Akcijos skiriamos pagal susirinkimo dienos bendrovės akcininkų sąrašą ir tą dieną nuosavybės teise priklausančių akcijų nominalią vertę.
6. Kai bendrovė iš nepaskirstytojo pelno, akcijų priedų (nominalios vertės perviršijimo) ar rezervų didina įstatinį kapitalą, vykdydama visuotinio akcininkų susirinkimo ar teismo sprendimą ištaisyti įstatinio kapitalo formavimo ar didinimo metu padarytus pažeidimus, proporcingai nuosavybės teise priklausiusioms akcijoms naujų akcijų nemokamai pirmiausia gauna akcininkai, kurių turtinės teisės buvo pažeistos. Visuotinis akcininkų susirinkimas gali priimti sprendimą perskirstant akcijas ištaisyti įstatinio kapitalo formavimo ar didinimo metu padarytus pažeidimus, jei akcininkams, kuriems po padaryto pažeidimo nuosavybės teise priklausė daugiau ar didesnės nominalios vertės akcijų nei turėjo priklausyti, visuotinio akcininkų susirinkimo dieną (kai priimamas sprendimas ištaisyti pažeidimą) nuosavybės teise priklauso ne mažiau ar ne mažesnės nominalios vertės akcijų nei reikia pažeidimams ištaisyti ir jei šie akcininkai raštiškai su tokiu sprendimu sutinka.
7. Įregistravusi padidėjusį įstatinį kapitalą, valdyba įstatuose nustatyta tvarka praneša akcininkams apie naujų akcijų įsigijimo tvarką. Jeigu per 6 mėnesius nuo pranešimo dienos akcininkai nepareikalauja akcijų, tai bendrovė turi teisę realizuoti jas visuotinio akcininkų susirinkimo nustatyta tvarka. Jei akcijos nematerialios, tai naujos akcijos įrašomos į vertybinių popierių sąskaitas jas kredituojant.
8. Naujos akcijos suteikia akcininkams lygias teises su kitais tos pačios klasės akcijas turinčiais akcininkais gauti dividendą už tuos ūkinius metus, kuriais buvo išleistos naujos akcijos.

### 16f6128d04ea
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2004-01-01: Lietuvos Respublikos įmonių rejestro įstatymas
Register: the cited law is not in force since 2004-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įmonių rejestro įstatymas; būsena – negalioja; priimtas 1990-07-31; įsigaliojo 1990-08-01; nebegalioja nuo 2004-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.4DB025875E14). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos akcinių bendrovių įstatymas

---

## Lietuvos Respublikos energetikos įstatymas
Citing article, whole:
23 straipsnis. Leidimai verstis prekyba suskystintomis naftos dujomis
1. Leidimai verstis prekyba suskystintomis naftos dujomis yra šių rūšių:
1) leidimas verstis didmenine prekyba suskystintomis naftos dujomis;
2) leidimas verstis mažmenine prekyba suskystintomis naftos dujomis.
2. Leidimai verstis mažmenine prekyba suskystintomis naftos dujomis išduodami fiziniams asmenims, turintiems teisę gyventi Lietuvos Respublikoje, arba Lietuvos Respublikoje įsteigtiems juridiniams asmenims, kitų valstybių narių juridinių asmenų ar kitų organizacijų padaliniams, įsteigtiems Lietuvos Respublikoje. Leidimuose verstis mažmenine prekyba suskystintomis naftos dujomis nurodoma konkreti prekybos vieta (ar vietos).
3. Leidimai verstis didmenine prekyba suskystintomis naftos dujomis išduodami šio įstatymo 2 straipsnio 1 dalyje nurodytiems asmenims.
4. Leidimuose verstis prekyba suskystintomis naftos dujomis įrašytų duomenų keitimo atvejai ir tvarka nustatomi Energetikos ministerijos patvirtintose Leidimų verstis prekybos naftos produktais veikla išdavimo taisyklėse.
5. Leidimai verstis prekyba suskystintomis naftos dujomis išduodami šio straipsnio 2 ir 3 dalyse nurodytiems asmenims, jeigu jie atitinka šiuos reikalavimus:
1) turi Leidimų verstis prekybos naftos produktais veikla išdavimo taisyklėse nustatytus technologinius, finansinius ir vadybinius pajėgumus, leidžiančius įvykdyti šios veiklos sąlygas;
2) turi avarinę tarnybą arba sutartį su energetikos įmone, teisės aktų nustatyta tvarka turinčia teisę atlikti avarijų (sutrikimų) lokalizavimo ir likvidavimo darbus;
3) fizinis asmuo, siekiantis gauti leidimą, ar juridinio asmens, siekiančio gauti leidimą, vadovas, savininkas ir (ar) juridinio asmens dalyvis – fizinis asmuo, turintis ne mažiau kaip 10 procentų akcijų, pajų, dalininkų įnašų, neturi neišnykusio ar nepanaikinto teistumo arba dėl juridinio asmens, turinčio leidimą, ar dėl šio juridinio asmens dalyvio – juridinio asmens, turinčio ne mažiau kaip 10 procentų akcijų, pajų, dalininkų įnašų, per pastaruosius penkerius metus nebuvo priimtas ir įsiteisėjęs apkaltinamasis teismo nuosprendis už šias nusikalstamas veikas: dalyvavimą nusikalstamame susivienijime, nusikalstamo susivienijimo organizavimą arba vadovavimą jam, kyšininkavimą, prekybą poveikiu, papirkimą, sukčiavimą, turto pasisavinimą, turto iššvaistymą, kreditinį sukčiavimą, nusikalstamu būdu įgytų pinigų ar turto legalizavimą, neteisėtą vertimąsi ūkine, komercine, finansine ar profesine veikla, nusikalstamą bankrotą, mokesčių nesumokėjimą, neteisingų duomenų apie pajamas, pelną ar turtą pateikimą, deklaracijos, ataskaitos ar kito dokumento nepateikimą, apgaulingą apskaitos tvarkymą ar šias veikas atitinkančias nusikalstamas veikas pagal užsienio valstybių baudžiamuosius įstatymus.
6. Leidimą verstis prekyba suskystintomis naftos dujomis turinti energetikos įmonė privalo laikytis šių sąlygų:
1) negali parduoti, laikyti arba vežti suskystintų naftos dujų, kurių įsigijimas nepatvirtintas juridinę galią turinčiais dokumentais;
2) negali parduoti privalomųjų ir aplinkosauginių kokybės rodiklių neatitinkančių, taip pat be kokybę patvirtinančio dokumento suskystintų naftos dujų, skirtų realizuoti vidaus rinkoje;
3) naudoti suskystintų naftos dujų prekybai balionus ir kitus slėginius įrenginius, atitinkančius teisės aktų nustatytus reikalavimus;
4) teikti Tarybai informaciją, reikalingą įstatymų ir kitų teisės aktų nustatytoms pareigoms vykdyti;
5) neturi teisės įgalioti kitas įmones verstis leidime nurodyta reguliuojamąja veikla arba perduoti šią teisę pagal sutartį ar kitaip pavesti vykdyti šią veiklą;
6) teikti avarijų (sutrikimų) lokalizavimo ir likvidavimo paslaugas vartotojams;
7) nediskriminuoti vartotojų ar vartotojų grupių, teikti informaciją vartotojams ir juos konsultuoti teisės aktų nustatyta tvarka;
>>> 8) centralizuotai tiekti suskystintas naftos dujas kainomis, nustatytomis vadovaujantis šio įstatymo [[191 straipsnio 3 dalimi]];
9) tvarkyti atskirą nuo kitų veiklos rūšių centralizuotai tiekiamų suskystintų naftos dujų tiekimo pajamų ir sąnaudų apskaitą, rengti reguliuojamosios veiklos ataskaitas ir vadovaujantis šio įstatymo 16^1 straipsnio nuostatomis užtikrinti, kad būtų atlikta reguliuojamosios veiklos ataskaitų patikra dėl šių ataskaitų atitikties Tarybos patvirtintiems reguliavimo apskaitos sistemos reikalavimams;
10) užtikrinti, kad būtų laikomasi kitų šiame ir kituose įstatymuose nustatytų pareigų ir teisės aktuose nustatytų reikalavimų;
11) užtikrinti, kad pasibaigus kiekvieniems finansiniams metams per keturis mėnesius būtų atliktas leidimą verstis prekyba suskystintomis naftos dujomis turinčios energetikos įmonės finansinių ataskaitų auditas ir jo išvados pateiktos Tarybai.
7. Šio straipsnio 1 dalyje nurodytus leidimus verstis prekyba suskystintomis naftos dujomis išduoda, jų galiojimą sustabdo, galiojimo sustabdymą panaikina, panaikina leidimų galiojimą, leidimus keičia ir šią reguliuojamąją veiklą kontroliuoja Taryba Leidimų verstis prekybos naftos produktais veikla išdavimo taisyklėse nustatyta tvarka ir sąlygomis.
8. Prekybos suskystintomis naftos dujomis tvarka ir sąlygos, vadovaujantis šiame įstatyme nustatytais bendraisiais reikalavimais, nustatytos Energetikos ministerijos patvirtintose Prekybos naftos produktais taisyklėse.
9. Asmenims, vykdantiems prekybos suskystintomis naftos dujomis veiklą, neturint leidimo verstis prekyba suskystintomis naftos dujomis, skiriama piniginė bauda iki 10 procentų prekybos suskystintomis naftos dujomis veiklą vykdančio ūkio subjekto pajamų, gautų praėjusiais finansiniais metais ar per trumpesnį laikotarpį, jei asmuo vykdo veiklą trumpiau negu vienerius metus. Sprendimą skirti baudą priima Taryba.
10. Ūkio subjektams, vykdantiems mažmeninę prekybą suskystintomis naftos dujomis, neprivaloma įsigyti leidimo, nurodyto šio straipsnio 1 dalies 2 punkte, kai jų vykdoma veikla atitinka visas šias sąlygas:
1) ūkio subjektas, kuris neturi šio straipsnio 1 dalies 2 punkte nurodyto leidimo, ir asmuo, kuris turi šio straipsnio 1 dalies 2 punkte nurodytą leidimą, yra sudarę suskystintų naftos dujų pirkimo–pardavimo sutartį;
2) ūkio subjektas, kuris neturi šio straipsnio 1 dalies 2 punkte nurodyto leidimo, ir ūkio subjektas (galutinis pirkėjas) yra sudarę suskystintų naftos dujų pirkimo–pardavimo sutartį;
3) ūkio subjektui (galutiniam pirkėjui) suskystintas naftos dujas fiziškai perduoda (patiekia) prekybos vietoje (degalinėje) asmuo, kuris turi šio straipsnio 1 dalies 2 punkte nurodytą leidimą.
11. Jeigu ūkio subjekto veikla, nurodyta šio straipsnio 10 dalyje, apima mokėjimo priemonių išleidimą (įskaitant riboto naudojimo mokėjimo priemones), tokiam ūkio subjektui taikomas Lietuvos Respublikos mokėjimų įstatymas, įskaitant šiame įstatyme nustatytas išimtis.

Cited law (Lietuvos Respublikos energetikos įstatymas): there is no heading „191 straipsnis“ in the law today.
Straipsnio „191 straipsnis“ antraštės puslapyje NĖRA. Gretimi rasti straipsniai: - (iš viso antraščių: 51).

### 45bfac2c2def
Tool says: the cited place does not exist in the same law.
Details: „191 straipsnio 3 dalimi“ → Lietuvos Respublikos energetikos įstatymas 191
Reference: „191 straipsnio 3 dalimi“ at 23 str. 6 d. 8 p.
COMPLETE list of the article numbers printed on the official page of the cited law (51), read to the end; 191 is not among them: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 13^1, 14, 15, 16, 16^1, 17, 18, 18^1, 19, 19^1, 19^2, 19^3, 20, 21, 22, 23, 24, 24^1, 24^2, 25, 26, 26^1, 27, 28, 28^1, 28^2, 29, 29^1, 30, 30^1, 31, 32, 33, 34, 34^1, 35, 36, 37
Adopted / register number of the citing law: Lietuvos Respublikos energetikos įstatymas

---

## Lietuvos Respublikos valstybės ir savivaldybių turto privatizavimo įstatymas
Citing article, whole:
22 straipsnis. Apmokėjimas už privatizavimo objektą
1. Apmokėti už įsigyjamą privatizavimo objektą privatizavimo subjektai gali tik Lietuvos Respublikos pinigais – litais, o privatizavimo subjektai, įregistruoti užsienyje, – litais, Jungtinių Amerikos Valstijų doleriais, Vokietijos markėmis, Prancūzijos frankais ir Didžiosios Britanijos svarais sterlingų.
>>> 2. Apmokėjimo tvarka ir terminai nustatomi privatizavimo sandoryje. Apmokėti galima ir dalimis, tačiau galutinis apmokėjimas negali būti atidėtas ilgesniam kaip 5 metų laikotarpiui. Kai šis apmokėjimas yra atidedamas, privatizavimo sandoryje atskirame punkte turi būti nustatytas palūkanų dydis bei jų mokėjimo tvarka. Jei už privatizavimo objektą apmoka Lietuvos fizinis asmuo ar jų grupė, tai pagal Gyventojų turto ir pajamų deklaravimo įstatymą turi būti pateikta valstybinės mokesčių inspekcijos pažyma.

### 3f968971107a
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 1996-05-29: Lietuvos Respublikos gyventojų turto ir pajamų deklaravimo įstatymas
Register: the cited law is not in force since 1996-05-29.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos gyventojų turto ir pajamų deklaravimo įstatymas; būsena – negalioja; priimtas 1994-12-22; įsigaliojo 1995-01-01; nebegalioja nuo 1996-05-29 (https://e-tar.lt/portal/lt/legalAct/TAR.57C3DC07BF71). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos valstybės ir savivaldybių turto privatizavimo įstatymas

---

## Lietuvos Respublikos akcinių bendrovių įstatymas
Citing article, whole:
19 straipsnis. Visuotinis akcininkų susirinkimas
1. Visuotinis akcininkų susirinkimas yra aukščiausias bendrovės valdymo organas. Bendrovės visuotiniame akcininkų susirinkime turi teisę dalyvauti visi jos akcininkai, nesvarbu, kiek ir kokios klasės akcijų jie turi. Dalyvauti visuotiniame akcininkų susirinkime su patariamojo balso teise gali valdybos ir stebėtojų tarybos nariai bei administracijos vadovas, jeigu jie ir nėra akcininkai.
2. Akcinės bendrovės akcininkai gali dalyvauti visuotiniuose akcininkų susirinkimuose pateikę išrašus iš savo vertybinių popierių sąskaitų apie jiems nuosavybės teise priklausančias akcijas. Vertybinių popierių sąskaitas turi teisę tvarkyti finansų maklerio įmonės ir kiti įstatymų nustatyti ūkio subjektai (toliau – finansų maklerio įmonės).
3. Tik visuotinis akcininkų susirinkimas turi teisę:
1) keisti ir papildyti bendrovės įstatus (išskyrus šio įstatymo 30 straipsnio ketvirtojoje dalyje numatytą atvejį);
2) rinkti auditorių, revizorių, stebėtojų tarybos narius, jeigu stebėtojų taryba nesudaroma, – valdybos narius, o jeigu nesudaroma nei stebėtojų taryba, nei valdyba, – rinkti administracijos vadovą;
3) atšaukti visuotinio akcininkų susirinkimo išrinktus stebėtojų tarybos ir valdybos narius, revizorių (auditorių), administracijos vadovą. Jei bendrovė dirba nuostolingai, visuotinis akcininkų susirinkimas privalo svarstyti, ar stebėtojų tarybos, valdybos nariai arba administracijos vadovas (kai nėra sudaryta valdyba ir stebėtojų taryba) tinka eiti pareigas;
4) nustatyti revizoriaus atlyginimą bei audito paslaugų apmokėjimo sąlygas, metines išmokas (tantjemas) iš grynojo pelno valdybos ir stebėtojų tarybos nariams atsižvelgiant į šio įstatymo 47 straipsnio ketvirtosios dalies ir 48 straipsnio nuostatas;
5) tvirtinti metinės finansinės atskaitomybės dokumentus, valdybos (jei ji nėra sudaryta, – administracijos vadovo) ataskaitą apie bendrovės veiklą;
6) padidinti įstatinį kapitalą – nustatyti naujai išleidžiamų akcijų klasę, skaičių ir minimalią emisijos kainą arba sumažinti įstatinį kapitalą (išskyrus šio įstatymo 30 straipsnio ketvirtojoje dalyje numatytą atvejį), keisti vienos klasės ar rūšies akcijas į kitos, priimti sprendimą išleisti konvertuojamas obligacijas;
7) likviduoti arba reorganizuoti bendrovę;
8) skirti ekspertą (ekspertų grupę) bendrovės steigimui ir jos reikalų tvarkymui patikrinti;
9) tvirtinti nepiniginių (turtinių) įnašų įvertinimus;
10) nesuteikti visiems akcininkams pirmumo teisės įsigyti bendrovės išleidžiamų akcijų konkrečiai akcijų emisijai;
11) priimti nutarimą dėl pelno paskirstymo, išskyrus 48 straipsnio septintojoje dalyje numatytą atvejį;
12) priimti nutarimą dėl dalies bendrovės turto perdavimo už įsiskolinimus valstybės, savivaldybių ar valstybinio socialinio draudimo fondo biudžetams.
4. Visuotiniame akcininkų susirinkime dalyvaujantys akcininkai (jų įgaliotiniai) registruojami pasirašytinai registravimo sąraše. Registravimo sąraše turi būti nurodytas kiekvieno dalyvio turimų balsų skaičius. Šį sąrašą pasirašo susirinkimo pirmininkas ir sekretorius.
>>> 5. Visuotinio akcininkų susirinkimo protokolą ne vėliau kaip per 3 darbo dienas pasirašo susirinkimo pirmininkas, sekretorius ir nors vienas susirinkimo įgaliotas akcininkas. Akcininkai, visuotiniame akcininkų susirinkime turintys ne mažiau kaip 1/20 balsų, turi teisę paskirti savo atstovą visuotinio akcininkų susirinkimo protokolui pasirašyti. Tam jie turi pateikti susirinkimo pirmininkui akcininkų pasirašytą pareiškimą. Įgaliotas (paskirtas) pasirašyti protokolą asmuo turi teisę raštu pateikti savo pastabas ar nuomonę dėl protokole išdėstytų faktų. Ginčai dėl visuotinių akcininkų susirinkimų protokolų arba protokolo dalių negaliojimo sprendžiami teisme. Prie visuotinio akcininkų susirinkimo protokolo turi būti pridedamas susirinkime dalyvavusių akcininkų sąrašas, įgaliojimai ir iš anksto raštu balsavusių akcininkų biuleteniai bei dokumentai, įrodantys, kad akcininkai yra informuoti apie visuotinio akcininkų susirinkimo sušaukimą. Visuotinio akcininkų susirinkimo, kuriame buvo priimti sprendimai, keičiantys Lietuvos Respublikos įmonių rejestro duomenis apie bendrovę, protokolas (nuorašas) su priedais per 15 dienų nuo šio susirinkimo turi būti pateikiamas Lietuvos Respublikos įmonių rejestro tvarkytojui. Visuotinių akcininkų susirinkimų protokolai yra oficialūs dokumentai, saugomi ir tvarkomi Archyvų įstatymo nustatyta tvarka. Šių protokolų klastojimas baudžiamas įstatymų nustatyta tvarka.

### 61a33357918f
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 1995-12-30: Lietuvos Respublikos archyvų įstatymas
Register: the cited law is not in force since 1995-12-30.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos archyvų įstatymas; būsena – negalioja; priimtas 1990-02-13; įsigaliojo 1990-09-01; nebegalioja nuo 1995-12-30 (https://e-tar.lt/portal/lt/legalAct/TAR.F079527298F9). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos akcinių bendrovių įstatymas

---

## Lietuvos Respublikos akcinių bendrovių "Būtingės nafta", "Mažeikių nafta" ir "Naftotiekis" reorganizavimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
3 straipsnis. Investavimo tvarka ir būdai
1. Vyriausybės teikimu Seimo sprendimu pripažintam strateginiam investuotojui bei jo teisių ir pareigų pagal atitinkamas sutartis perėmėjui – Seimo patvirtintam investuot […]
1) didinant po reorganizavimo tęsiančios veiklą akcinės bendrovės „Mažeikių nafta“ įstatinį kapitalą įsigyti naujai išleidžiamų akcijų, kurių bendra nominali vertė nevirš […]
2) kai jis pareikalauja bet kuriuo metu per 5 metus po to, kai jis įsigis šio straipsnio 1 dalies 1 punkte nurodytų akcijų, didinant akcinės bendrovės „Mažeikių nafta“ įs […]
3) kai strateginis investuotojas įsigis šio straipsnio 1 dalies 2 punkte nurodytų akcijų, pirkti iš valstybės jai nuosavybės teise priklausančių akcijų, kurių bendra nomi […]
2. Jeigu bet kuriuo metu iki tol, kol strateginis investuotojas įsigis akcijas pagal šio straipsnio 1 dalies 2 punktą, akcinės bendrovės „Mažeikių nafta“ įstatinis kapita […]
>>> 3. Strateginiam investuotojui įsigyjant akcijų pagal šio straipsnio 1 dalies 1 ir 2 punktus, akcinės bendrovės „Mažeikių nafta“ įstatinis kapitalas didinamas netaikant Valstybės ir savivaldybių turto privatizavimo įstatymo 18 straipsnio nuostatų. Parduodant strateginiam investuotojui arba akcinės bendrovės „Mažeikių nafta“ naftos tiekėjams ir (arba) finansų institucijoms šio straipsnio 1 dalies 3 punkte nurodytas valstybei nuosavybės teise priklausančias akcinės bendrovės akcijas, Valstybės ir savivaldybių turto privatizavimo įstatymo nuostatos bei Vertybinių popierių rinkos įstatymo reikalavimai pateikti privalomą oficialų pasiūlymą bei vertybinių popierių pirkimo–pardavimo sandorius sudaryti vertybinių popierių biržoje netaikomi. Išskyrus šio įstatymo 3 straipsnio 2 dalyje ir 4 straipsnio 2 dalyje numatytus atvejus, kitos valstybei nuosavybės teise priklausančios akcinės bendrovės „Mažeikių nafta“ akcijos bus privatizuojamos tik Valstybės ir savivaldybių turto privatizavimo įstatymo nustatyta tvarka, jeigu kiti įstatymai nenustato kitaip.
*4. Po to, kai strateginis investuotojas įsigis akcijų pagal šio straipsnio 1 dalies 1 punktą, valstybės ir savivaldybių institucijos akcinei bendrovei „Mažeikių nafta“ ir jos dukterinėms bendrovėms negalės kelti papildomų reikalavimų dėl akcinės bendrovės „Mažeikių nafta“ ar jos dukterinių bendrovių veiklos ar neveikimo ir kitų įvykių iki strateginiam investuotojui įsigyjant akcijų. Lietuvos Respublikos Vyriausybė sutartyse su strateginiu investuotoju ir akcine bendrove „Mažeikių nafta“ turi teisę valstybės vardu prisiimti esminius turtinius įsipareigojimus strateginiam investuotojui ir (ar) akcinei bendrovei „Mažeikių nafta“, tarp jų ir įsipareigojimus atlyginti nuostolius. Į šiuos nuostolius įeina ir atsiradę dėl to, kad Lietuvos Respublikos Vyriausybė negali įvykdyti savo sutartinių įsipareigojimų pasikeitus Lietuvos Respublikos įstatymams, ir dėl to, kad Lietuvos Respublikos Vyriausybės sudarytose sutartyse ir jų prieduose (įskaitant kartu su akcine bendrove „Mažeikių nafta“ pateiktus informacijos atskleidimo dokumentus) nurodyta informacija, pareiškimai ir (ar) patvirtinimai yra neteisingi ar netikslūs.
5. Pranešimas apie pirmąjį akcinės bendrovės „Mažeikių nafta“ akcininkų susirinkimą, vyksiantį po to, kai strateginis investuotojas įsigis šio straipsnio 1 dalies 1 punkt […]
6. Strateginiam investuotojui įsigyjant akcijas pagal šio straipsnio nuostatas, taip pat akcinei bendrovei „Mažeikių nafta“ sudarant sutartis dėl kontrolės teisės įgijimo […]
7. Lietuvos Respublikos Vyriausybei suteikiama teisė sutartyse su strateginiu investuotoju ir akcine bendrove „Mažeikių nafta“ savarankiškai nustatyti metodą ir tvarką, p […]
8. Pranešimas apie pirmąjį akcinės bendrovės „Mažeikių nafta“ akcininkų susirinkimą, vyksiantį po to, kai Lietuvos Respublikos Vyriausybės ir strateginio investuotojo sud […]
*Pastaba. Pripažinti, kad Lietuvos Respublikos akcinių bendrovių “Būtingės nafta”, “Mažeikių nafta” ir “Naftotiekis” reorganizavimo įstatymo 3 straipsnio 4 dalies nuostat […]
Pripažinti, kad Lietuvos Respublikos akcinių bendrovių “Būtingės nafta”, “Mažeikių nafta” ir “Naftotiekis” reorganizavimo įstatymo 3 straipsnio 4 dalies nuostata, kad Lie […]
Pripažinti, kad Lietuvos Respublikos akcinių bendrovių “Būtingės nafta”, “Mažeikių nafta” ir “Naftotiekis” reorganizavimo įstatymo 3 straipsnio 4 dalies nuostata, kad Lie […]
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2000.10.18, Žin., 2000, Nr.88-2724 (2000.10.20)
*Pastaba. Pripažinti, kad Lietuvos Respublikos akcinių bendrovių „Būtingės nafta“, „Mažeikių nafta“ ir „Naftotiekis“ reorganizavimo įstatymo 3 straipsnio 4 dalies nuostat […]
Pripažinti, kad Lietuvos Respublikos akcinių bendrovių „Būtingės nafta“, „Mažeikių nafta“ ir „Naftotiekis“ reorganizavimo įstatymo 3 straipsnio 4 dalies nuostata „po to,  […]
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2003-03-17, Žin., 2003, Nr. 27-1098 (2003-03-19)
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2000.10.18, Žin., 2000, Nr.88-2724 (2000.10.20)
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2003-03-17, Žin., 2003, Nr. 27-1098 (2003-03-19)
**4 straipsnis. Reikalavimai akcijų paketų savininkams
*1. Valstybė turi pirmumo teisę įsigyti kitų akcininkų, kuriems nuosavybės teise priklauso ne mažiau kaip 1 procentas po reorganizavimo tęsiančios veiklą akcinės bendrovė […]
***2. Vyriausybės ir strateginio investuotojo sutartyse, kurių šalimi taip pat gali būti asmuo, įsigysiantis akcinės bendrovės „Mažeikių nafta“ akcijų pagal šio įstatymo  […]
*Pastaba. Pripažinti, kad Lietuvos Respublikos akcinių bendrovių “Būtingės nafta”, “Mažeikių nafta” ir “Naftotiekis” reorganizavimo įstatymo **4 straipsnio 2 dalies nuost […]
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2000.10.18, Žin., 2000, Nr. 88-2724 (2000.10.20)
**Pastaba. 2001 m. rugpjūčio 2 d. Įstatymas Nr. IX-480 4 straipsnio 1 dalį pripažino netekusia galios, buvusias 4 straipsnio 2 ir 3 dalis laiko atitinkamai 1 ir 2 dalimis […]
***Pastaba. Pripažinti, kad Lietuvos Respublikos akcinių bendrovių „Būtingės nafta“, „Mažeikių nafta“ ir „Naftotiekis“ reorganizavimo įstatymo 4 straipsnio 2 dalis (2002  […]
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2005-12-12, Žin., 2005, Nr. 146-5332 (2005-12-15)
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2000.10.18, Žin., 2000, Nr.88-2724 (2000.10.20)
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2005-12-12, Žin., 2005, Nr. 146-5332 (2005-12-15)

### 635618d5f5eb
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2007-02-08: Lietuvos Respublikos vertybinių popierių rinkos įstatymas
Register: the cited law is not in force since 2007-02-08.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos vertybinių popierių rinkos įstatymas; būsena – negalioja; priimtas 1996-01-16; įsigaliojo 1996-02-21; nebegalioja nuo 2007-02-08 (https://e-tar.lt/portal/lt/legalAct/TAR.CF4B2155619D). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos akcinių bendrovių "Būtingės nafta", "Mažeikių nafta" ir "Naftotiekis" reorganizavimo įstatymas

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
247 straipsnis. Ministras Pirmininkas ir ministrai, taip pat
¶1 teisėjai negali būti patraukti baudžiamojon atsakomybėn, suimti,
¶2 negali būti kitaip suvaržyta jų laisvė be išankstinio Seimo
¶3 sutikimo, o tarp Seimo sesijų - be išankstinio Respublikos
¶4 Prezidento sutikimo.
¶5 Jeigu yra Lietuvos Respublikos generalinio prokuroro
¶6 teikimas dėl Ministro Pirmininko, ministro ar teisėjo patraukimo
¶7 baudžiamojon atsakomybėn, sudaroma tyrimo komisija ir atliekami
>>> ¶8 kiti veiksmai pagal šio statuto [[147 ir 148 straipsnius]].
¶9 29 skirsnis. Paklausimai

Cited law (Lietuvos Respublikos Seimo statutas): there is no heading „147 straipsnis“ in the law today.
Straipsnio „147 straipsnis“ antraštės puslapyje NĖRA. Gretimi rasti straipsniai: - (iš viso antraščių: 27).

### 39ac7217758e
Tool says: the cited place does not exist in the same law.
Details: „147 ir 148 straipsnius“ → Lietuvos Respublikos Seimo statutas 147
Reference: „147 ir 148 straipsnius“ at 247 str. 2 d.
COMPLETE list of the article numbers printed on the official page of the cited law (27), read to the end; 147 is not among them: 242, 243, 244, 246, 247, 248, 249, 250, 251, 252, 253, 254, 255, 256, 257, 258, 259, 260, 261, 262, 263, 264, 265, 266, 267, 268, 269
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

---

## Lietuvos Respublikos kelių transporto kodeksas
Citing article, whole:
29 straipsnis. Važtaraštis
1. Važtaraštis – krovinio vežimo sutartį patvirtinantis dokumentas. Krovinio vežimo sutartis taip pat laikoma galiojančia, jei važtaraštis surašytas ir neteisingai.
2. Važtaraštyje siuntėjas nurodo:
1) važtaraščio surašymo vietą ir datą;
2) siuntėjo-juridinio asmens pavadinimą arba fizinio asmens vardą ir pavardę; adresą;
3) gavėjo-juridinio asmens pavadinimą arba fizinio asmens vardą ir pavardę; adresą;
4) vežėjo pavadinimą ir adresą;
5) vežėjo pateiktos transporto priemonės markę ir valstybinį numerį;
6) krovinio pavadinimą;
7) krovinio svorį ar kiekį;
8) krovinio pakrovimo vietą ir laiką;
9) krovinio iškrovimo vietą;
10) mokestį už vežimą ir suteiktas paslaugas;
11) vežant pavojingą krovinį – jo klasę ir nustatytą numerį;
12) važtaraščio seriją ir numerį arba tik numerį, leidžiančius identifikuoti važtaraštį.
3. Važtaraštyje gali būti įrašyti ir kiti duomenys, susiję su krovinio pristatymo terminu, jo įvertinimu, pakuote ar kitomis vežimo sąlygomis.
4. Neteko galios 2005-04-12.
5. Važtaraštis gali būti spausdintas (surašytas) popieriuje ir (arba) elektroninės formos. Elektroniniu važtaraščiu laikomas važtaraštis, kuriame nurodyti nustatyti važtaraščio duomenys ir kuris išrašytas ir gautas elektroniniu būdu. Elektroninis važtaraštis gali būti naudojamas tik tuo atveju, kai yra išankstinis vežėjo ir gavėjo sutikimas. Siuntėjas ir (arba) vežėjas, įformindami važtaraštį, turi užtikrinti važtaraščio kilmės autentiškumą, turinio vientisumą ir įskaitomumą. Važtaraščio kilmės autentiškumu laikomas siuntėjo ir (arba) vežėjo tapatybės tikrumas, važtaraščio turinio vientisumu – važtaraščio duomenų keitimo (išskyrus techninių klaidų taisymą) nebuvimas. Važtaraščio įskaitomumas reiškia, kad važtaraštis yra įskaitomas (perskaitomas) ir pateiktas taip, kad visą jo turinį galima aiškiai įskaityti popieriuje arba ekrane, kad nereikėtų papildomo interpretavimo ar nagrinėjimo. Elektroninio važtaraščio kilmės autentiškumas ir turinio vientisumas užtikrinami bent vienu iš šių būdų:
>>> 1) naudojant saugų elektroninį parašą, kaip nustatyta Lietuvos Respublikos elektroninio parašo įstatyme;
2) naudojantis Valstybinės mokesčių inspekcijos prie Lietuvos Respublikos finansų ministerijos teikiamomis elektroninių važtaraščių išrašymo, perdavimo, gavimo paslaugomis;
3) bet kokiomis verslo kontrolės priemonėmis (bet kokia atsakingų asmenų (vadovų, savininkų, darbuotojų) nustatyta ir įgyvendinama tvarka, kuri yra skirta užtikrinti tinkamą šioje dalyje nurodytų elektroniniam važtaraščiui taikomų reikalavimų laikymąsi).

### aa44a6a0e8cb
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2018-05-09: Lietuvos Respublikos elektroninio parašo įstatymas
Register: the cited law is not in force since 2018-05-09.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos elektroninio parašo įstatymas; būsena – negalioja; priimtas 2000-07-11; įsigaliojo 2000-07-26; nebegalioja nuo 2018-05-09 (https://e-tar.lt/portal/lt/legalAct/TAR.382345294FBF). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos kelių transporto kodeksas

---

## Lietuvos Respublikos asociacijų įstatymas
Citing article, whole:
17 straipsnis. Asociacijų pertvarkymo ir pabaigos ypatumai
1. Asociacijos pertvarkomos, pasibaigia (reorganizuojamos ar likviduojamos) Civilinio kodekso nustatyta tvarka.
2. Vienu metu asociacija negali būti ir reorganizuojama, ir pertvarkoma. Jeigu yra priimtas sprendimas reorganizuoti asociaciją, ji turi parengti finansinių ataskaitų rinkinį arba metinę ataskaitą ir pagal šio sprendimo priėmimo dienos duomenis, ir pagal asociacijos reorganizavimo pabaigos dienos duomenis.
TAR pastaba: 2 dalies nuostatų redakcija nuo 2025-07-01:
2. Vienu metu asociacija negali būti ir reorganizuojama, ir pertvarkoma. Jeigu asociacija reorganizuojama, ji turi parengti reorganizavimo pabaigos finansinę ataskaitą pagal paskutinės savo veiklos dienos iki reorganizavimo pabaigos dienos duomenis. Šios ataskaitos turinys detalizuojamas Lietuvos finansinės atskaitomybės standarte
3. Jeigu asociacijoje liko mažiau negu trys nariai, per trisdešimt dienų apie tokį narių sumažėjimą asociacija turi pranešti juridinių asmenų registrui Juridinių asmenų registro nuostatų nustatyta tvarka.
4. Likęs asociacijos turtas ir lėšos, įstatymų nustatyta tvarka patenkinus visus kreditorių reikalavimus ir asociacijos narių reikalavimus dėl asociacijos turto dalies, neviršijančios nario stojamojo įnašo ar mokesčio, iki asociacijos išregistravimo iš juridinių asmenų registro perduodami kitam ar kitiems viešiesiems juridiniams asmenims, kuriuos nustato visuotinis narių susirinkimas ar teismas, priėmę sprendimą likviduoti asociaciją.
5. Be kitų šiame Įstatyme ir Civiliniame kodekse nustatytų pareigų, asociacijos likvidatorius privalo:
1) viešai paskelbti asociacijos įstatuose nurodytame dienraštyje apie asociacijos likvidavimą ir pateikti juridinių asmenų registrui dokumentus, patvirtinančius sprendimą likviduoti asociaciją bei savo duomenis;
2) parengti finansinių ataskaitų rinkinį arba metinę ataskaitą pagal sprendimo dėl likvidavimo priėmimo dienos duomenis, o pagal likvidavimo pabaigos dienos duomenis parengti likvidavimo ataskaitą, kurios turinys detalizuojamas Lietuvos finansinės atskaitomybės standarte;
TAR pastaba. 2 punkto redakcija nuo 2025-07-01:
2) parengti likvidavimo pabaigos finansinę ataskaitą pagal paskutinės asociacijos veiklos dienos iki likvidavimo pabaigos dienos duomenis. Šios ataskaitos turinys detalizuojamas Lietuvos finansinės atskaitomybės standarte. Jeigu nuo finansinių metų pabaigos iki paskutinės asociacijos veiklos dienos iki likvidavimo pabaigos dienos praėjo ne daugiau negu 30 dienų, paskutinių iki likvidavimo pasibaigusių finansinių metų metinių finansinių ataskaitų rinkinys gali būti nerengiamas, jeigu visa reikšminga finansinių metų informacija pateikiama likvidavimo pabaigos finansinėje ataskaitoje.
3) perduoti likusį asociacijos turtą šio Įstatymo nustatyta tvarka;
4) sudaryti asociacijos likvidavimo aktą. Asociacijos likvidavimo akte aprašoma likvidavimo eiga ir patvirtinama, kad atlikti visi su likvidavimu susiję veiksmai;
>>> 5) perduoti dokumentus saugoti Archyvų įstatymo nustatyta tvarka;
6) pateikti juridinių asmenų registro tvarkytojui asociacijos likvidavimo aktą ir kitus dokumentus, reikalingus asociacijai išregistruoti.
TAR pastaba: 6 punkto redakcija nuo 2025-07-01:
6) pateikti Juridinių asmenų registro tvarkytojui iki asociacijos išregistravimo iš Juridinių asmenų registro dienos asociacijos likvidavimo aktą, likvidavimo pabaigos finansinę ataskaitą ir kitus dokumentus, reikalingus asociacijai išregistruoti.
6. Likviduojama asociacija nerengia veiklos ataskaitos. Civilinio kodekso 2.106 straipsnio 2, 3, 4 ir 7 punktuose nustatytais atvejais likviduojamų asociacijų nepatvirtinti finansinių ataskaitų rinkiniai arba metinės ataskaitos Juridinių asmenų registro tvarkytojui pateikiami per 5 mėnesius nuo finansinių metų pabaigos.
TAR pastaba. 17 straipsnio 6 dalies nuostatos taikomas rengiant 2022-01-01 ir vėliau prasidedančių ataskaitinių laikotarpių metinių finansinių ataskaitų rinkinius, veiklos ataskaitas ir metines ataskaitas.
ŠEŠTASIS SKIRSNIS
BAIGIAMOSIOS NUOSTATOS

### c6ef9eaedcb5
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 1995-12-30: Lietuvos Respublikos archyvų įstatymas
Register: the cited law is not in force since 1995-12-30.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos archyvų įstatymas; būsena – negalioja; priimtas 1990-02-13; įsigaliojo 1990-09-01; nebegalioja nuo 1995-12-30 (https://e-tar.lt/portal/lt/legalAct/TAR.F079527298F9). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos asociacijų įstatymas

---

## Lietuvos Respublikos narkotinių ir psichotropinių medžiagų pirmtakų (prekursorių) kontrolės įstatymas
Citing article, whole:
3 straipsnis. Nepriekaištingos reputacijos subjektas
¶1 Subjektas nelaikomas nepriekaištingos reputacijos, jeigu:
>>> 1) dėl fizinio ar juridinio asmens per pastaruosius penkerius metus buvo priimtas ir įsiteisėjęs apkaltinamasis teismo nuosprendis už nusikaltimą, numatytą Lietuvos Respublikos baudžiamojo kodekso [[199 straipsnio 2 dalyje]], 260 straipsnyje arba 265–268 straipsniuose, ar už analogiškas veikas, numatytas kitų valstybių baudžiamuosiuose įstatymuose;
2) dėl fizinio ar juridinio asmens per pastaruosius penkerius metus buvo priimtas ir įsiteisėjęs apkaltinamasis teismo nuosprendis už kitą šio straipsnio 1 punkte nenurodytą tyčinį nusikaltimą, numatytą Lietuvos Respublikos baudžiamajame kodekse ar kitų valstybių baudžiamuosiuose įstatymuose;
3) juridinio asmens valdymo organų nariai ar jo vadovas teisti už tyčinį nusikaltimą, numatytą Lietuvos Respublikos baudžiamajame kodekse ar kitų valstybių baudžiamuosiuose įstatymuose, – jeigu teistumas neišnykęs ar nepanaikintas;
4) fizinis asmuo ar juridinio asmens valdymo organų nariai ar jo vadovas per pastaruosius vienus metus padarė administracinį nusižengimą, numatytą Lietuvos Respublikos administracinių nusižengimų kodekso 65 straipsnyje, ir jiems buvo paskirta administracinė nuobauda ar jie buvo patraukti atsakomybėn už analogiškas veikas, numatytas kitų valstybių įstatymuose;
5) neatitinka minimalių patikimo mokesčių mokėtojo kriterijų, nustatytų Lietuvos Respublikos mokesčių administravimo įstatymo 40^1 straipsnio 1 dalyje.
¶2 II SKYRIUS
¶3 VEIKLOS, SUSIJUSIOS SU NARKOTINIŲ IR PSICHOTROPINIŲ MEDŽIAGŲ PIRMTAKAIS (PREKURSORIAIS), VYKDYMO SĄLYGOS

Cited law (Baudžiamasis kodeksas), 199 straipsnis today:
199 straipsnis. Kontrabanda
1. Tas, kas per Lietuvos Respublikos valstybės sieną gabendamas privalomus pateikti muitinei daiktus, kurių vertė viršija 150 MGL, bet neviršija 400 MGL dydžio sumos, nepateikė jų muitinės kontrolei ar kitaip šios kontrolės išvengė,
baudžiamas bauda arba laisvės atėmimu iki ketverių metų.
2. Tas, kas per Lietuvos Respublikos valstybės sieną gabendamas privalomus pateikti muitinei daiktus, kurių vertė viršija 400 MGL, bet neviršija 900 MGL dydžio sumos, nepateikė jų muitinės kontrolei ar kitaip šios kontrolės išvengė,
baudžiamas bauda arba laisvės atėmimu iki šešerių metų.
3. Tas, kas per Lietuvos Respublikos valstybės sieną gabendamas privalomus pateikti muitinei daiktus, kurių vertė viršija 900 MGL dydžio sumą, nepateikė jų muitinės kontrolei ar kitaip šios kontrolės išvengė arba neturėdamas leidimo per Lietuvos Respublikos valstybės sieną gabeno kilnojamąsias kultūros vertybes ar antikvarinius daiktus,
baudžiamas bauda arba laisvės atėmimu iki aštuonerių metų.
4. Tas, kas per Lietuvos Respublikos valstybės sieną gabendamas privalomus pateikti muitinei daiktus nepateikė jų muitinės kontrolei ar kitaip šios kontrolės išvengė, jeigu tai sukėlė realią grėsmę žmogaus gyvybei ar sveikatai, nacionaliniam saugumui užtikrinti svarbios įmonės veiklai arba sutrikdė saugų transporto eismą, arba padarė didelę turtinę žalą,
baudžiamas laisvės atėmimu nuo dvejų iki aštuonerių metų.
5. Už šiame straipsnyje numatytas veikas atsako ir juridinis asmuo.

OLDER EDITION (2021-10-23) of the cited article:
199 straipsnis. Kontrabanda
1. Tas, kas per Lietuvos Respublikos valstybės sieną gabendamas privalomus pateikti muitinei daiktus, kurių vertė viršija 150 MGL, bet neviršija 250 MGL dydžio sumos, nepateikė jų muitinės kontrolei ar kitaip šios kontrolės išvengė,
baudžiamas bauda arba laisvės atėmimu iki ketverių metų.
2. Tas, kas nepateikdamas muitinės kontrolei ar kitaip jos išvengdamas arba neturėdamas leidimo per Lietuvos Respublikos valstybės sieną gabeno Lietuvos Respublikos tam tikrų dopingo medžiagų kontrolės įstatyme nurodytas medžiagas,
baudžiamas bauda arba areštu, arba laisvės atėmimu iki šešerių metų.
3. Tas, kas per Lietuvos Respublikos valstybės sieną gabendamas privalomus pateikti muitinei daiktus, kurių vertė viršija 250 MGL dydžio sumą, nepateikė jų muitinės kontrolei ar kitaip šios kontrolės išvengė arba neturėdamas leidimo per Lietuvos Respublikos valstybės sieną gabeno kilnojamąsias kultūros vertybes ar antikvarinius daiktus,
baudžiamas bauda arba laisvės atėmimu iki aštuonerių metų.
4. Tas, kas nepateikdamas muitinės kontrolei ar kitaip jos išvengdamas arba neturėdamas leidimo per Lietuvos Respublikos valstybės sieną gabeno šaunamuosius ginklus, šaudmenis, sprogmenis, sprogstamąsias, radioaktyviąsias medžiagas ar kitas strategines prekes, nuodingąsias, stipriai veikiančias, narkotines, psichotropines medžiagas arba narkotinių ar psichotropinių medžiagų pirmtakus (prekursorius),
baudžiamas laisvės atėmimu nuo trejų iki dešimties metų.
5. Už šiame straipsnyje numatytas veikas atsako ir juridinis asmuo.

Cited law (where the old text stands now), 276^4 straipsnis today:
276^4 straipsnis. Lietuvos Respublikos tam tikrų dopingo medžiagų kontrolės įstatyme nurodytų medžiagų kontrabanda
1. Tas, kas nepateikdamas muitinės kontrolei ar kitaip jos išvengdamas arba neturėdamas leidimo per Lietuvos Respublikos valstybės sieną gabeno ar siuntė Lietuvos Respublikos tam tikrų dopingo medžiagų kontrolės įstatyme nurodytas medžiagas turėdamas tikslą jas parduoti ar kitaip platinti,
baudžiamas bauda arba areštu, arba laisvės atėmimu iki šešerių metų.
2. Tas, kas padarė šio straipsnio 1 dalyje numatytą veiką, jeigu tai sukėlė realią grėsmę žmogaus gyvybei ar sveikatai, nacionaliniam saugumui užtikrinti svarbios įmonės veiklai arba sutrikdė saugų transporto eismą, arba padarė didelę turtinę žalą,
baudžiamas laisvės atėmimu nuo dvejų iki šešerių metų.
3. Už šiame straipsnyje numatytą veiką atsako ir juridinis asmuo.

### 307dd6a7a3a1
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „199 straipsnio 2 dalyje“ veda į  baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. 199 str. 2 d., bet tekstas, kuris ten buvo 2021-10-23 redakcijoje, dabar yra 276^4 str. 1 d.
Reference: „199 straipsnio 2 dalyje“ at 3 str. 1 d. 1 p.
Adopted / register number of the citing law: Lietuvos Respublikos narkotinių ir psichotropinių medžiagų pirmtakų (prekursorių) kontrolės įstatymas

---

## Lietuvos Respublikos branduolinės (atominės) elektrinės įstatymas
Citing article, whole:
16 straipsnis. Kvalifikacijos reikalavimai
>>> ¶1 Užsienio valstybių fiziniai ir juridiniai asmenys turi teisę atlikti su projekto įgyvendinimu susijusius darbus, kuriems atlikti reikalingas Statybos įstatyme nustatytas atestatas ar teisės užsiimti atitinkama veikla pripažinimo dokumentas, prieš tai įgiję atestatą Statybos įstatymo nustatyta tvarka arba pripažinus jų kilmės valstybėje turimą teisę užsiimti analogiška veikla Lietuvos Respublikoje, vadovaujantis mutatis mutandis teisės aktuose įtvirtinta kvalifikacijos pripažinimo procedūra, taikoma Europos Sąjungos valstybių narių fiziniams, juridiniams asmenims ar kitoms organizacijoms, juridinio asmens ar kitos organizacijos padaliniams, išskyrus Statybos įstatymo 10 straipsnio 12 dalyje ir [[18^1 straipsnio 2 dalyje]] nustatytą reikalavimą pateikti kilmės valstybėje galiojantį dokumentą, patvirtinantį kilmės valstybėje turimos teisės pripažinimą, jeigu toks dokumentas jų kilmės valstybėje nėra išduodamas.

Cited law (Lietuvos Respublikos statybos įstatymas): there is no heading „18^1 straipsnis“ in the law today.
Straipsnio „18^1 straipsnis“ antraštės puslapyje NĖRA. Gretimi rasti straipsniai: 17, 18, 19 (iš viso antraščių: 75).

### fc35e2b525d7
Tool says: the cited place does not exist in the other law.
Details: „18^1 straipsnio 2 dalyje“ → Lietuvos Respublikos statybos įstatymas 18^1
Reference: „18^1 straipsnio 2 dalyje“ at 16 str. 1 d.
COMPLETE list of the article numbers printed on the official page of the cited law (75), read to the end; 18^1 is not among them: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 11^1, 11^2, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 22^1, 23, 24, 25, 26, 27, 27^1, 27^2, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 51^1, 52, 52^1, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68
Adopted / register number of the citing law: Lietuvos Respublikos branduolinės (atominės) elektrinės įstatymas

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
259 straipsnis. Interpeliacija Seimo posėdyje nagrinėjama
¶1 šia tvarka:
1) interpeliacijos pateikėjų atstovo pasisakymas (iki 10
¶2 minučių);
2) interpeliaciją gavusio pareigūno atsakymas (iki 30
¶3 minučių);
3) interpeliaciją gavusio pareigūno atsakymai į Seimo narių
¶4 klausimus (iki 30 minučių);
4) diskusija, kurioje žodis paprastai suteikiamas paeiliui
¶5 pritariantiems ir nepritariantiems atsakymui į interpeliaciją
¶6 Seimo nariams;
5) baigiamasis interpeliaciją gavusio pareigūno žodis;
6) redakcinės komisijos rezoliucijos dėl interpeliacijos
>>> ¶7 projektui parengti sudarymas pagal šio statuto [[63 straipsnio]]
¶8 reikalavimus. Ne mažiau kaip 1/3 komisijos narių turi sudaryti
¶9 interpeliacijos pateikėjai.

Cited law (Lietuvos Respublikos Seimo statutas): there is no heading „63 straipsnis“ in the law today.
Straipsnio „63 straipsnis“ antraštės puslapyje NĖRA. Gretimi rasti straipsniai: - (iš viso antraščių: 27).

### 4b381b5f141e
Tool says: the cited place does not exist in the same law.
Details: „63 straipsnio“ → Lietuvos Respublikos Seimo statutas 63
Reference: „63 straipsnio“ at 259 str. 6 p.
COMPLETE list of the article numbers printed on the official page of the cited law (27), read to the end; 63 is not among them: 242, 243, 244, 246, 247, 248, 249, 250, 251, 252, 253, 254, 255, 256, 257, 258, 259, 260, 261, 262, 263, 264, 265, 266, 267, 268, 269
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

---

## Lietuvos Respublikos sveikatos draudimo įstatymo įgyvendinimo įstatymas
Citing article, whole:
2 straipsnis. Pasiūlymai Vyriausybei
¶1 Lietuvos Respublikos Vyriausybė:
1) nustato Valstybinei ir teritorinėms ligonių kasoms asmens sveikatos priežiūros įstaigų kontrolės tvarką;
2) iki 1997 m. balandžio 30 d. priima naujus teisės aktus ir priimtų teisės aktų pakeitimus bei papildymus, būtinus visiškam Sveikatos draudimo įstatymo įgyvendinimui nuo 1997 m. liepos 1 d.;
>>> 3) Sveikatos draudimo įstatymo [[20 straipsnio 3 dalies]] nuostatai įgyvendinti skiria Valstybinei ligonių kasai 10 mln.Lt materialinei bazei sukurti.
¶2 Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
¶3 RESPUBLIKOS PREZIDENTAS ALGIRDAS BRAZAUSKAS

Cited law (Lietuvos Respublikos sveikatos draudimo įstatymas), 20 straipsnis today:
20 straipsnis. Valstybinės ligonių kasos santykiai su finansų įstaigomis
¶1 Finansų įstaigą Lietuvos Respublikoje Valstybinė ligonių kasa privalo pasirinkti konkurso būdu. Konkurso sąlygas nustato Sveikatos apsaugos ministras.

### 05116c332c46
Tool says: the cited place does not exist in the other law.
Details: „20 straipsnio 3 dalies“ → Lietuvos Respublikos sveikatos draudimo įstatymas 20 str. 3 d.
Reference: „20 straipsnio 3 dalies“ at 2 str. 1 d. 3 p.
Adopted / register number of the citing law: Lietuvos Respublikos sveikatos draudimo įstatymo įgyvendinimo įstatymas

---

## Lietuvos Respublikos valstybės ir savivaldybių turto privatizavimo įstatymas
Citing article, whole:
1 straipsnis. Pagrindinės sąvokos
¶1 Šiame įstatyme vartojamos sąvokos:
¶2 privatizavimas – valstybės ir savivaldybių turto (akcijų, akcijų paketų ar kitokio turto) perleidimas privatizavimo subjektų nuosavybėn pagal šiame įstatyme nustatyta tvarka sudarytus privatizavimo sandorius, taip pat valstybės (savivaldybės) kontroliuojamų įmonių kontrolės perdavimas didinant šių įmonių įstatinį kapitalą papildomais akcininkų arba kitų fizinių ar juridinių asmenų įnašais;
¶3 privatizavimo objektas – akcijos ar kitas turtas, kuris viešosios nuosavybės teise priklauso valstybei ar savivaldybei ir kurį Lietuvos Respublikos Vyriausybė ar savivaldybės taryba nusprendžia privatizuoti. Privatizavimo objektu negali būti savivaldybių gyvenamosios patalpos;
¶4 privatizavimo subjektas – Lietuvos ar užsienio fiziniai bei juridiniai asmenys pagal šį įstatymą įsigyjantys privatizavimo objektą. Privatizavimo subjektu negali būti Lietuvos valstybės ir savivaldybių įmonės, iš Lietuvos valstybės ir savivaldybių biudžetų išlaikomos įstaigos ir organizacijos, taip pat akcinės ir uždarosios akcinės bendrovės, bankai bei draudimo įstaigos, kuriose daugiau kaip 50 procentų akcijų priklauso Lietuvos valstybei ar savivaldybei;
>>> ¶5 privatizavimo sandoris – pagal šį įstatymą sudaryta sutartis, pagal kurią valstybės ar savivaldybės įgaliota privatizavimo institucija, kaip valstybės ar savivaldybių turto pardavėja, įsipareigoja perleisti privatizavimo objektą privatizavimo subjekto nuosavybėn, o privatizavimo subjektas įsipareigoja sumokėti sutartyje nustatytą pinigų sumą ir(ar) įvykdyti kitokius įsipareigojimus Lietuvos Respublikos ar savivaldybės naudai;
¶6 pirminis privatizavimas – valstybės ir savivaldybių turto perleidimas pagal Valstybinio turto pirminio privatizavimo įstatymą (toliau – VTPPĮ);
¶7 įmonė – kiekvienas juridinis asmuo, įsteigtas ir įregistruotas Lietuvos Respublikos įstatymų nustatyta tvarka;
¶8 valstybės (savivaldybės) kontroliuojama įmonė – įmonė, kurioje daugiau kaip 50 procentų akcijų, suteikiančių teisę balsuoti visuotiniame akcininkų susirinkime, priklauso valstybei ar savivaldybei;
¶9 privatizuojama valstybės (savivaldybės) kontroliuojama įmonė – valstybės (savivaldybės) kontroliuojama įmonė, kuri šio įstatymo nustatyta tvarka yra įtraukta į privatizavimo programą;
¶10 įmonės steigėjas – Lietuvos Respublikos valstybės ar vietinės valdžios bei valdymo institucijos arba kitos valstybinės institucijos, kurios valdo valstybės (savivaldybės) turtą ar bent vieną akciją akcinėje arba uždarojoje akcinėje bendrovėje.
¶11 Šios sąvokos tokia prasme yra vartojamos šiame įstatyme, jei jos tekste išryškintos.

### f5fbc2338c82
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 1997-12-01: Lietuvos Respublikos valstybinio turto pirminio privatizavimo įstatymas
Register: the cited law is not in force since 1997-12-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos valstybinio turto pirminio privatizavimo įstatymas; būsena – negalioja; priimtas 1991-02-28; įsigaliojo 1991-03-20; nebegalioja nuo 1997-12-01 (https://e-tar.lt/portal/lt/legalAct/TAR.A5A607AA8E29). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos valstybės ir savivaldybių turto privatizavimo įstatymas

---

## Lietuvos Respublikos įstatymas dėl Lietuvoje gyvenančių Antrojo pasaulinio karo dalyvių, kovojusių antihitlerinės koalicijos pusėje, statuso
Citing article, whole:
7 straipsnis. Dalyvių organizacijos
>>> 1. Lietuvoje gyvenančių Antrojo pasaulinio karo dalyvių, kovojusių antihitlerinės koalicijos pusėje, organizacija Pasaulinės karo veteranų federacijos tikroji narė yra visuomeninė organizacija, turinti juridinio asmens teises, veikianti pagal Visuomeninių organizacijų įstatymą.
2. Dalyviai gali jungtis į kitas visuomenines organizacijas.

### 5ce70ae38581
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2004-02-14: Lietuvos Respublikos visuomeninių organizacijų įstatymas
Register: the cited law is not in force since 2004-02-14.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos visuomeninių organizacijų įstatymas; būsena – negalioja; priimtas 1995-02-02; įsigaliojo 1995-03-01; nebegalioja nuo 2004-02-14 (https://e-tar.lt/portal/lt/legalAct/TAR.D65FBAE9B378). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl Lietuvoje gyvenančių Antrojo pasaulinio karo dalyvių, kovojusių antihitlerinės koalicijos pusėje, statuso

---

## Lietuvos Respublikos atliekų tvarkymo įstatymas
Citing article, whole:
34^6 straipsnis. Individualus eksploatuoti netinkamų transporto priemonių tvarkymo organizavimas
1. Vykdydami šio Įstatymo 34^4 straipsnio 1 dalies 2, 3 ir 7 punktuose nustatytas pareigas, aplinkos ministro nustatyta tvarka užsiregistravę transporto priemonių gamintojai ir (ar) importuotojai, individualiai organizuojantys eksploatuoti netinkamų transporto priemonių, susikaupusių naudojant jų tiektas Lietuvos Respublikos vidaus rinkai verslo tikslais transporto priemones, tvarkymą:
1) privalo su eksploatuoti netinkamų transporto priemonių surinkėjais sudaryti sutartis dėl eksploatuoti netinkamų transporto priemonių surinkimo ir vežimo. Sutartyse turi būti numatyta apmokėjimo už eksploatuoti netinkamų transporto priemonių surinkimą ir vežimą tvarka, šalių teisės, pareigos ir atsakomybė už sutartinių įsipareigojimų nevykdymą, sutartinių įsipareigojimų vykdymo kontrolės tvarka, pretenzijų pateikimo, nagrinėjimo ir ginčų sprendimo tvarka, sutarties galiojimo terminas, jos keitimo ar nutraukimo sąlygos ir tvarka;
2) privalo su visais eksploatuoti netinkamų transporto priemonių tvarkytojais, vykdančiais eksploatuoti netinkamų transporto priemonių išardymą, sulaužymą, sukarpymą ar kitokį susmulkinimą, smulkinimo atliekų paruošimą naudoti ir (ar) šalinti, išardytų dalių paruošimą pakartotinai naudoti, sudaryti sutartis dėl išmontuotų iš eksploatuoti netinkamų transporto priemonių neigiamą rinkos vertę turinčių atliekų ir (ar) rinkos vertės neturinčių atliekų tvarkymo organizavimo proporcingai transporto priemonių gamintojo ir (ar) importuotojo užimamai rinkos daliai, kuri aplinkos ministro nustatyta tvarka apskaičiuojama pagal transporto priemonių gamintojo ir (ar) importuotojo deklaruotą ataskaitiniu laikotarpiu tiektą Lietuvos Respublikos vidaus rinkai verslo tikslais transporto priemonių kiekį (vienetais). Sutartyse turi būti numatyta išmontuotų iš eksploatuoti netinkamų transporto priemonių neigiamą rinkos vertę turinčių ir (ar) rinkos vertės neturinčių atliekų tvarkymo organizavimo tvarka, sutarties šalių teisės, pareigos ir atsakomybė už nevykdymą sutartinių įsipareigojimų, tai yra transporto priemonių gamintojui ir (ar) importuotojui proporcingai jo užimamai rinkos daliai organizuoti išmontuotų iš eksploatuoti netinkamų transporto priemonių neigiamą rinkos vertę turinčių ir (ar) rinkos vertės neturinčių atliekų tvarkymą ir eksploatuoti netinkamų transporto priemonių tvarkytojui, vykdančiam eksploatuoti netinkamų transporto priemonių išardymą, sulaužymą, sukarpymą ar kitokį susmulkinimą ir smulkinimo atliekų paruošimą naudoti ir (ar) šalinti, išardytų dalių paruošimą pakartotinai naudoti, sudaryti išmontuotų iš eksploatuoti netinkamų transporto priemonių neigiamą rinkos vertę turinčių ir (ar) rinkos vertės neturinčių atliekų vežimo sąlygas, teikti transporto priemonių gamintojui ir (ar) importuotojui informaciją apie išmontuotų iš eksploatuoti netinkamų transporto priemonių teigiamą rinkos vertę turinčių, neigiamą rinkos vertę turinčių ir rinkos vertės neturinčių atliekų sutvarkymą ir paruoštas pakartotinai naudoti dalis ir (ar) medžiagas, sutartinių įsipareigojimų vykdymo kontrolės tvarka, pretenzijų pateikimo, nagrinėjimo ir ginčų sprendimo tvarka, sutarties galiojimo terminas, jos keitimo ar nutraukimo sąlygos ir tvarka;
3) privalo sudaryti sutartis dėl išmontuotų iš eksploatuoti netinkamų transporto priemonių neigiamą rinkos vertę turinčių ir (ar) rinkos vertės neturinčių atliekų vežimo ir apdorojimo su tokių atliekų tvarkytojais ir (ar) eksportuotojais, kurie gali patvirtinti, kad iš tų atliekų pagamintas produktas, kaip nustatyta šio Įstatymo 34^31 straipsnio 4 dalies 2 punkte. Sutartyse turi būti numatyta apmokėjimo už išmontuotų iš eksploatuoti netinkamų transporto priemonių neigiamą rinkos vertę turinčių ir (ar) rinkos vertės neturinčių atliekų vežimą ir apdorojimą tvarka, šių atliekų sutvarkymą patvirtinančios informacijos teikimo eksploatuoti netinkamų transporto priemonių tvarkytojams, vykdantiems eksploatuoti netinkamų transporto priemonių išardymą, sulaužymą, sukarpymą ar kitokį susmulkinimą, smulkinimo atliekų paruošimą naudoti ir (ar) šalinti, išardytų dalių paruošimą pakartotinai naudoti, tvarka, šalių teisės, pareigos ir atsakomybė už sutartinių įsipareigojimų nevykdymą, sutartinių įsipareigojimų vykdymo kontrolės tvarka, pretenzijų pateikimo, nagrinėjimo ir ginčų sprendimo tvarka, sutarties galiojimo terminas, jos keitimo ar nutraukimo sąlygos ir tvarka;
4) gali su eksploatuoti netinkamų transporto priemonių eksportuotojais sudaryti sutartis dėl surinktų eksploatuoti netinkamų transporto priemonių tvarkymo. Sutartyse turi būti numatyta apmokėjimo už eksploatuoti netinkamų transporto priemonių surinkimą, vežimą, apdorojimą tvarka, šalių teisės, pareigos ir atsakomybė už sutartinių įsipareigojimų nevykdymą, sutartinių įsipareigojimų vykdymo kontrolės tvarka, pretenzijų pateikimo, nagrinėjimo ir ginčų sprendimo tvarka, sutarties galiojimo terminas, jos keitimo ar nutraukimo sąlygos ir tvarka;
5) turi aplinkos ministro nustatyta tvarka kiekvienais metais pateikti eksploatuoti netinkamų transporto priemonių tvarkymo organizavimo veiklos ataskaitą.
2. Individualiai eksploatuoti netinkamų transporto priemonių tvarkymą organizuojantys transporto priemonių gamintojai ir (ar) importuotojai šio straipsnio 1 dalies 1, 2 ir 4 punktuose nurodytas sutartis dėl eksploatuoti netinkamų transporto priemonių tvarkymo sudaro su atliekų tvarkytojais, kurie pagal šio Įstatymo 34^31 straipsnio 1 dalį turi teisę išrašyti eksploatuoti netinkamų transporto priemonių sutvarkymą įrodančius dokumentus.
3. Šio straipsnio 1 ir 2 dalių nuostatos netaikomos transporto priemones savoms reikmėms naudojantiems transporto priemonių gamintojams ir (ar) importuotojams. Tokie gamintojai ir (ar) importuotojai šio Įstatymo ir kitų teisės aktų, reglamentuojančių atliekų tvarkymą, nustatyta tvarka privalo savoms reikmėms naudotas eksploatuoti netinkamas transporto priemones tvarkyti patys arba perduoti šias atliekas tokių atliekų tvarkytojui.
AŠTUNTASIS^3 SKIRSNIS
ALYVOS ATLIEKŲ TVARKYMO YPATUMAI

### affa62476be1
Tool says: two units in force carry the same number.
Details: level: article; number(s) printed twice: 34^6
Adopted / register number of the citing law: Lietuvos Respublikos atliekų tvarkymo įstatymas

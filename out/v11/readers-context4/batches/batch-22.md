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

## Lietuvos Respublikos mobilizacijos ir priimančiosios šalies paramos įstatymas
Citing article, whole:
18 straipsnis. Mobilizaciniai, priimančiosios šalies paramos ir kiti mokymai
1. Mobilizacinių ir priimančiosios šalies paramos mokymų į civilinio mobilizacinio personalo rezervą įrašytiems asmenims ir nevyriausybinių organizacijų, su kuriomis civilinės mobilizacijos institucijos ar civilinėms mobilizacijos institucijoms pavaldūs subjektai yra sudarę pagalbos sutartis, darbuotojams organizavimo, planavimo ir vykdymo tvarką nustato, mokymų programas ir mokymų planus tvirtina Institucijos, dalyvaujančios formuojant mobilizacijos politiką, vadovas.
2. Mobilizacinius ir priimančiosios šalies paramos mokymus į civilinio mobilizacinio personalo rezervą įrašytiems asmenims ir nevyriausybinių organizacijų, su kuriomis civilinės mobilizacijos institucijos ar civilinėms mobilizacijos institucijoms pavaldūs subjektai yra sudarę pagalbos sutartis, darbuotojams organizuoja ir vykdo Institucija, dalyvaujanti formuojant mobilizacijos politiką.
3. Priimančiosios šalies paramos mokymų, kuriuose dalyvauja profesinės karo tarnybos kariai, kariai savanoriai ir kiti savanoriškos nenuolatinės karo tarnybos kariai bei tarnybą rezerve atliekantys kariai kartu su į civilinio mobilizacinio personalo rezervą įrašytais asmenimis, organizavimo, planavimo ir vykdymo tvarką nustato krašto apsaugos ministras. Priimančiosios šalies paramos mokymus šioje dalyje nurodytiems asmenims organizuoja ir vykdo Lietuvos kariuomenė kartu su Institucija, dalyvaujančia formuojant mobilizacijos politiką.
>>> 4. Priimančiosios šalies paramos mokymų profesinės karo tarnybos, savanoriškos nenuolatinės karo tarnybos kariams ir tarnybą rezerve atliekantiems kariams organizavimo, planavimo ir vykdymo tvarką nustato, mokymų programas ir mokymų planus tvirtina Lietuvos kariuomenės vadas. Priimančiosios šalies paramos mokymus šioje dalyje nurodytiems asmenims organizuoja ir vykdo Lietuvos kariuomenė.
5. Siekiant suteikti bazinių žinių apie mobilizacijos teisinį režimą, pasirengimą mobilizacijai ir karo padėčiai, mobilizacijos sistemos veikimo ir priimančiosios šalies paramos teikimo principus ir pilietinį pasipriešinimą, į civilinio mobilizacinio personalo rezervą įrašyti asmenys, valstybės tarnautojai, biudžetinių įstaigų darbuotojai, dirbantys pagal darbo sutartį, valstybės, vidaus tarnybos sistemos ir Lietuvos Respublikos vadovybės apsaugos tarnybos pareigūnai per metus nuo jų priėmimo į pareigas dienos privalo išklausyti mobilizacijos ir pilietinio pasipriešinimo mokymus, jeigu nėra jų išklausę anksčiau. Šiuos mokymus organizuoja ir vykdo Institucija, dalyvaujanti formuojant mobilizacijos politiką, o jų organizavimo, planavimo ir vykdymo tvarką nustato, mokymų programą tvirtina Institucijos, dalyvaujančios formuojant mobilizacijos politiką, vadovas.
6. Mobilizacijos sistemos subjektų ir kitų valstybės ir savivaldybių institucijų ir įstaigų vadovai užtikrina, kad jiems pavaldūs asmenys dalyvautų šiame straipsnyje nurodytuose mokymuose.

### d55274b533a1
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos kariuomenės vadas“, kuri paskutinį teisės aktą registre priėmė 2013-08-29
Register: „Lietuvos kariuomenės vadas“ adopted 19 acts, the first 2005-02-07, the last 2013-08-29.
Adopted / register number of the citing law: Lietuvos Respublikos mobilizacijos ir priimančiosios šalies paramos įstatymas

---

## Lietuvos Respublikos alkoholio kontrolės įstatymas
Citing article, whole:
23 straipsnis. Visuomenės informavimas apie alkoholį, jo vartojimo daromą žalą sveikatai ir ūkiui
>>> 1. Švietimo ir mokslo ministerija privalo parengti sveikatos ugdymo visose bendrojo lavinimo mokyklose bei kitose švietimo įstaigose programas ir įtraukti sveikatos ugdymo klausimus į naujai leidžiamus vadovėlius.
2. Visos švietimo įstaigos, suderinusios su Sveikatos apsaugos ministerija, privalo į ugdymo programas įtraukti informaciją apie alkoholinius gėrimus, jų daromą žalą sveikatai ir ūkiui, taip pat sveikatai palankios aplinkos, užkertančios kelią alkoholio vartojimo daromai žalai, kūrimą bei sveikos gyvensenos puoselėjimą.
3. Lietuvos nacionalinio radijo ir televizijos laidose ne rečiau kaip du kartus per savaitę ir ne mažiau kaip po 5 minutes nuo 18 valandos iki 22 valandų 30 minučių turi būti transliuojamos laidos, propaguojančios blaivų gyvenimo būdą, ir informuojančios apie alkoholio vartojimo daromą žalą.

### ae20f5b738c0
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos alkoholio kontrolės įstatymas

---

## Lietuvos Respublikos sveikatos draudimo įstatymas
Citing article, whole:
9^3^ straipsnis. Asmens sveikatos priežiūros paslaugų vertinimo komitetas ir Apeliacinė komisija
1. Komitetas sudaromas iš dviejų Sveikatos apsaugos ministerijos, dviejų Valstybinės ligonių kasos, dviejų Valstybinės akreditavimo sveikatos priežiūros veiklai tarnybos prie Sveikatos apsaugos ministerijos, dviejų universiteto ligoninių, dviejų gydytojams ir dviejų pacientams atstovaujančių organizacijų atstovų, turinčių aukštąjį universitetinį išsilavinimą ir atitinkančių sveikatos apsaugos ministro nustatytus kvalifikacijos ir patirties reikalavimus. Komiteto nario kadencija yra ketveri metai. Tas pats Komiteto narys negali būti skiriamas Komiteto nariu daugiau kaip dviem kadencijoms iš eilės. Komiteto narius skiria sveikatos apsaugos ministras. Sveikatos apsaugos ministras taip pat skiria pakaitinius Komiteto narius, kurie nesant atitinkamų Komiteto narių, juos pakeičia.
>>> 2. Apeliacinė komisija sudaroma iš dviejų Sveikatos apsaugos ministerijos, dviejų gydytojams ir dviejų pacientams atstovaujančių organizacijų atstovų. Apeliacinės komisijos nariu gali būti skiriamas asmuo, turintis aukštąjį universitetinį išsilavinimą ir atitinkantis sveikatos apsaugos ministro nustatytus kvalifikacijos ir patirties reikalavimus. Apeliacinės komisijos nario kadencija yra ketveri metai. Tas pats Apeliacinės komisijos narys negali būti skiriamas Apeliacinės komisijos nariu daugiau kaip dviem kadencijoms iš eilės. Apeliacinės komisijos nariu taip pat negali būti skiriamas šio straipsnio 1 dalyje nurodyto Komiteto narys. Komiteto ir Apeliacinės komisijos nariai negali būti tarpusavyje susiję tiesioginio pavaldumo santykiais.
>>> 3. Komiteto ir Apeliacinės komisijos nariai, nevykdę šiame įstatyme ir kituose teisės aktuose jiems nustatytų pareigų ar netinkamai jas vykdę, sveikatos apsaugos ministro nustatyta tvarka šalinami iš Komiteto ir Apeliacinės komisijos ir atsako įstatymų nustatyta tvarka. Jeigu Komiteto ir Apeliacinės komisijos narys yra valstybės tarnautojas, apie jo pareigų nevykdymą ar netinkamą vykdymą informuojamas institucijos ar įstaigos, kurioje jis eina valstybės tarnautojo pareigas, vadovas.
>>> 4. Komiteto ir Apeliacinės komisijos funkcijas ir darbo organizavimo tvarką nustato šis įstatymas ir sveikatos apsaugos ministras.

### 8bfcb95ed309
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Apeliacinė komisija“, kuri paskutinį teisės aktą registre priėmė 2009-08-04
Register: „Apeliacinė komisija“ adopted 18 acts, the first 2005-08-30, the last 2009-08-04.
Adopted / register number of the citing law: Lietuvos Respublikos sveikatos draudimo įstatymas

### 063e0a36ea95
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Apeliacinė komisija“, kuri paskutinį teisės aktą registre priėmė 2009-08-04
Register: „Apeliacinė komisija“ adopted 18 acts, the first 2005-08-30, the last 2009-08-04.
Adopted / register number of the citing law: Lietuvos Respublikos sveikatos draudimo įstatymas

### 7975422feea6
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Apeliacinė komisija“, kuri paskutinį teisės aktą registre priėmė 2009-08-04
Register: „Apeliacinė komisija“ adopted 18 acts, the first 2005-08-30, the last 2009-08-04.
Adopted / register number of the citing law: Lietuvos Respublikos sveikatos draudimo įstatymas

---

## Lietuvos Respublikos diplomatinės tarnybos įstatymas
Citing article, whole:
62 straipsnis. Asmens, išėjusio iš diplomatinės tarnybos, diplomatinis rangas. Teisė atkurti diplomato statusą
1. Asmuo ministro patarėjo, patarėjo, pirmojo sekretoriaus, antrojo sekretoriaus, trečiojo sekretoriaus ar atašė diplomatinį rangą turi iki gyvos galvos, jeigu, sukakęs socialinio draudimo senatvės pensijos amžių, nustatytą Socialinio draudimo pensijų įstatyme (toliau – senatvės pensijos amžius), išeina iš diplomatinės tarnybos.
2. Asmuo (išskyrus turintį Lietuvos Respublikos nepaprastojo ir įgaliotojo ambasadoriaus ar Lietuvos Respublikos nepaprastojo pasiuntinio ir įgaliotojo ministro diplomatinį rangą), dirbęs pagal terminuotą diplomato tarnybos sutartį, diplomatinio rango netenka pasibaigus terminuotai diplomato tarnybos sutarčiai.
3. Diplomato statusas užsienio reikalų ministro nustatyta tvarka gali būti atkurtas buvusiems diplomatams (išskyrus diplomatus, dirbusius pagal terminuotas diplomato tarnybos sutartis), jeigu jie per 5 metus nuo diplomato tarnybos sutarties nutraukimo pareiškia norą atkurti diplomato statusą ir diplomato tarnybos sutartis su jais nebuvo nutraukta šio įstatymo 92 straipsnio 1 dalies 1–9, 11, 12, 13 punktuose ir 2 dalies 1, 3, 4 punktuose nustatytais pagrindais.
4. Šio straipsnio 3 dalyje nustatytas 5 metų terminas netaikomas, kai, esant tarnybinei būtinybei, diplomato statusas atkuriamas užsienio reikalų ministro nustatyta tvarka buvusiems diplomatams, nutraukusiems diplomato tarnybos sutartį šio įstatymo 92 straipsnio 9 dalyje nurodytu pagrindu ir priimtiems dirbti į tarptautinę ir Europos Sąjungos instituciją ar užsienio valstybės instituciją, buvusiems diplomatams, ėjusiems politinio (asmeninio) pasitikėjimo valstybės tarnautojo pareigas Respublikos Prezidento kanceliarijoje, Seimo kanceliarijoje ar Vyriausybės kanceliarijoje, taip pat buvusiems diplomatams, nutraukusiems diplomato tarnybos sutartį šio įstatymo 92 straipsnio 9 dalyje nurodytu pagrindu ir išvykusiems kartu su sutuoktiniais arba partneriais, perkeltais, paskirtais arba išrinktais dirbti į tarptautinę ir Europos Sąjungos instituciją ar užsienio valstybės instituciją. Šie asmenys teisę atkurti diplomato statusą turi per 6 mėnesius nuo darbo tarptautinėje ir Europos Sąjungos institucijoje ar užsienio valstybės institucijoje, Respublikos Prezidento kanceliarijoje, Seimo kanceliarijoje ar Vyriausybės kanceliarijoje pabaigos arba per 6 mėnesius po sutuoktinio arba partnerio darbo tarptautinėje ir Europos Sąjungos institucijoje ar užsienio valstybės institucijoje pabaigos, arba per 6 mėnesius nuo prašymo atkurti diplomato statusą pateikimo dienos, jeigu toks prašymas pateikiamas nepasibaigus sutuoktinio arba partnerio darbo tarptautinėje ir Europos Sąjungos institucijoje ar užsienio valstybės institucijoje laikotarpiui.
>>> 5. Per šio straipsnio 3 dalyje nustatytą 5 metų terminą diplomato statusas atkuriamas užsienio reikalų ministro nustatyta tvarka šio įstatymo [[92 straipsnio 13 dalyje]] nurodytiems buvusiems diplomatams, išskyrus atvejus, kai valstybės politiko įgaliojimai nutrūko Konstitucijos 74 straipsnyje nustatyta tvarka, o politinio (asmeninio) pasitikėjimo valstybės tarnautojo įgaliojimai nutrūko dėl jam paskirtos tarnybinės nuobaudos – atleidimo iš pareigų, prarastos Lietuvos Respublikos pilietybės ar įsiteisėjusio teismo nuosprendžio, kuriuo jam paskirta bausmė už sunkų ar labai sunkų nusikaltimą, nusikalstamą veiką valstybės tarnybai ir viešiesiems interesams ar korupcinio pobūdžio nusikalstamą veiką arba bausmė, dėl kurios jis negali eiti pareigų.
6. Esant tarnybinei būtinybei, užsienio reikalų ministro nustatyta tvarka diplomato statusas gali būti atkurtas netaikant šio straipsnio 3 dalyje nustatyto 5 metų termino buvusiems diplomatams, kurie pastaruosius 3 metus nepertraukiamai ėjo su užsienio ir (ar) Europos Sąjungos politikos įgyvendinimu susijusias pareigas, jeigu diplomato tarnybos sutartis su jais nebuvo nutraukta šio įstatymo 92 straipsnio 1 dalies 1–9, 11, 12, 13 punktuose, 2 dalies 1, 3, 4 punktuose ir 13 dalyje nustatytais pagrindais.

### 02be77a307f5
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 62 str. 5 d. siunčia į 92 str. 13 d., o 92 str. 13 d. ( diplomatinės tarnybos įstatymas) siunčia atgal į 62 str. 5 d.
Reference: „92 straipsnio 13 dalyje“ at 62 str. 5 d.
The other provision (92 str. 13 d.): Šie asmenys turi teisę atkurti diplomato statusą šio įstatymo 62 straipsnio 5 dalyje nustatyta tvarka.
Adopted / register number of the citing law: Lietuvos Respublikos diplomatinės tarnybos įstatymas

---

## Lietuvos Respublikos asmenų, slapta bendradarbiavusių su buvusios SSRS specialiosiomis tarnybomis, registracijos, prisipažinimo, įskaitos ir prisipažinusiųjų ap
Citing article, whole:
3 straipsnis. Buvusios SSRS specialiosios tarnybos
¶1 Buvusios SSRS specialiosios tarnybos pagal šį įstatymą yra:
1) Valstybės saugumo vyriausioji valdyba (GUGB), priklausiusi SSRS vidaus reikalų liaudies komisariatui (NKVD) bei veikusi nuo 1934 m. liepos 1 d. iki 1941 m. vasario 3 d. ir nuo 1941 m. liepos 20 d. iki 1943 m. balandžio 14 d.;
2) SSRS valstybės saugumo liaudies komisariatas (NKGB), veikęs nuo 1941 m. vasario 3 d. iki 1941 m. liepos 20 d. ir nuo 1943 m. balandžio 14 d. iki 1946 m. kovo 15 d.;
3) SSRS valstybės saugumo ministerija (MGB), veikusi nuo 1946 m. kovo 15 d. iki 1953 m. kovo 15 d.;
4) SSRS vidaus reikalų ministerija (MVD), veikusi nuo 1953 m. kovo 15 d. iki 1954 m. kovo 13 d.;
5) SSRS valstybės saugumo komitetas (KGB), veikęs nuo 1954 m. kovo 13 d. iki 1992 m. sausio 1 d.;
6) Valstybės saugumo departamentas (VSD), veikęs nuo 1940 m. birželio 20 d. iki 1940 m. rugsėjo 3 d.;
>>> 7) Lietuvos SSR NKVD struktūrai priklausiusi Valstybės saugumo valdyba, veikusi nuo 1940 m. rugsėjo 3 d. iki 1941 m. balandžio 1 d.;
8) Lietuvos SSR valstybės saugumo liaudies komisariatas, veikęs nuo 1943 m. balandžio 14 d. iki 1946 m. kovo 15 d.;
9) Lietuvos SSR valstybės saugumo ministerija, veikusi nuo 1946 m. kovo mėn. iki 1953 m. balandžio mėn.;
10) Lietuvos SSR vidaus reikalų ministerija, veikusi nuo 1953 m. balandžio mėn. iki 1954 m. balandžio mėn.;
>>> 11) Valstybės saugumo komitetas prie Lietuvos SSR Ministrų Tarybos, veikęs nuo 1954 m. balandžio 1 d. iki 1978 m. rugsėjo 14 d.;
>>> 12) Lietuvos SSR valstybės saugumo komitetas, veikęs nuo 1978 m. rugsėjo 14 d. iki 1991 m. spalio 1 d.;
>>> 13) SSRS NKVD GUGB 4 skyrius, veikęs nuo 1938 m. rugsėjo 29 d. iki 1941 m. vasario 8 d.;
>>> 14) SSRS liaudies gynybos komisariato (NKO) 3 valdyba, Karinio jūrų laivyno liaudies komisariato (NKVMF) 3 valdyba ir SSRS NKVD 3 skyrius, veikę nuo 1941 m. vasario 8 d. iki 1941 m. liepos 17 d.;
>>> 15) SSRS NKVD Ypatingųjų skyrių valdyba, veikusi nuo 1941 m. liepos 17 d. iki 1943 m. balandžio 19 d.;
>>> 16) SSRS NKO Vyriausioji kontržvalgybos valdyba „Smerš“, SSRS NKVMF Kontržvalgybos valdyba „Smerš“ ir SSRS NKVD Kontržvalgybos skyrius „Smerš“, veikę nuo 1943 m. balandžio 19 d. iki 1946 m. gegužės 4 d.;
>>> 17) SSRS MGB 3 vyriausioji valdyba ir SSRS MVD Kontržvalgybos skyrius, veikę nuo 1946 m. gegužės 4 d. iki 1953 m. kovo 14 d.;
18) SSRS MVD 3 valdyba, veikusi nuo 1953 m. kovo 14 d. iki 1954 m. kovo 18 d.;
19) Informacijos komitetas prie SSRS Ministrų Tarybos, veikęs nuo 1947 m. kovo mėn. iki 1952 m. sausio mėn.;
20) Vyriausioji žvalgybos valdyba prie Sovietų armijos generalinio štabo (GRU), veikusi nuo 1918 m. spalio mėn.

### xf7059ab4765
Tool says: a time limit has passed.
Details: terminas 1941-04-01 ankstesnis už priėmimo datą 1999-11-23 | limit: 1941-04-01, adopted: 1999-11-23
Adopted / register number of the citing law: Lietuvos Respublikos asmenų, slapta bendradarbiavusių su buvusios SSRS specialiosiomis tarnybomis, registracijos, prisipažinimo, įskaitos ir prisipažinusiųjų apsaugos įstatymas

### xc4d72639987
Tool says: a time limit has passed.
Details: terminas 1978-09-14 ankstesnis už priėmimo datą 1999-11-23 | limit: 1978-09-14, adopted: 1999-11-23
Adopted / register number of the citing law: Lietuvos Respublikos asmenų, slapta bendradarbiavusių su buvusios SSRS specialiosiomis tarnybomis, registracijos, prisipažinimo, įskaitos ir prisipažinusiųjų apsaugos įstatymas

### x65c72d75778
Tool says: a time limit has passed.
Details: terminas 1991-10-01 ankstesnis už priėmimo datą 1999-11-23 | limit: 1991-10-01, adopted: 1999-11-23
Adopted / register number of the citing law: Lietuvos Respublikos asmenų, slapta bendradarbiavusių su buvusios SSRS specialiosiomis tarnybomis, registracijos, prisipažinimo, įskaitos ir prisipažinusiųjų apsaugos įstatymas

### x47e17bdb76a
Tool says: a time limit has passed.
Details: terminas 1941-02-08 ankstesnis už priėmimo datą 1999-11-23 | limit: 1941-02-08, adopted: 1999-11-23
Adopted / register number of the citing law: Lietuvos Respublikos asmenų, slapta bendradarbiavusių su buvusios SSRS specialiosiomis tarnybomis, registracijos, prisipažinimo, įskaitos ir prisipažinusiųjų apsaugos įstatymas

### xbee29e9d899
Tool says: a time limit has passed.
Details: terminas 1941-07-17 ankstesnis už priėmimo datą 1999-11-23 | limit: 1941-07-17, adopted: 1999-11-23
Adopted / register number of the citing law: Lietuvos Respublikos asmenų, slapta bendradarbiavusių su buvusios SSRS specialiosiomis tarnybomis, registracijos, prisipažinimo, įskaitos ir prisipažinusiųjų apsaugos įstatymas

### xd5561e44b82
Tool says: a time limit has passed.
Details: terminas 1943-04-19 ankstesnis už priėmimo datą 1999-11-23 | limit: 1943-04-19, adopted: 1999-11-23
Adopted / register number of the citing law: Lietuvos Respublikos asmenų, slapta bendradarbiavusių su buvusios SSRS specialiosiomis tarnybomis, registracijos, prisipažinimo, įskaitos ir prisipažinusiųjų apsaugos įstatymas

### x6f06e6bd26e
Tool says: a time limit has passed.
Details: terminas 1946-05-04 ankstesnis už priėmimo datą 1999-11-23 | limit: 1946-05-04, adopted: 1999-11-23
Adopted / register number of the citing law: Lietuvos Respublikos asmenų, slapta bendradarbiavusių su buvusios SSRS specialiosiomis tarnybomis, registracijos, prisipažinimo, įskaitos ir prisipažinusiųjų apsaugos įstatymas

### x61893829361
Tool says: a time limit has passed.
Details: terminas 1953-03-14 ankstesnis už priėmimo datą 1999-11-23 | limit: 1953-03-14, adopted: 1999-11-23
Adopted / register number of the citing law: Lietuvos Respublikos asmenų, slapta bendradarbiavusių su buvusios SSRS specialiosiomis tarnybomis, registracijos, prisipažinimo, įskaitos ir prisipažinusiųjų apsaugos įstatymas

---

## Lietuvos Respublikos Vilniaus universiteto statuto patvirtinimo įstatymas
Citing article, whole:
11 straipsnis. Universiteto veiklos viešumas ir socialinė atskaitomybė
1. Informacija apie Universitete atliktus mokslo ir meno tiriamuosius darbus, eksperimentinę, socialinę, kultūrinę, technologinę plėtrą, meno kūrybą ir studijas skelbiama viešai – tiek, kad nebūtų sudaryta prielaidų pažeisti asmens privatumą, intelektinės nuosavybės ar kitas teisės aktų saugomas teises ir teisėtus interesus, atskleisti valstybės, tarnybos, komercinę ar kitą saugomą paslaptį ar informaciją.
2. Statute vartojama sąvoka „viešas informacijos skelbimas“ apima informacijos skelbimą Universiteto interneto svetainėje, prireikus – ir Universiteto spaudiniuose ir (arba) kitais būdais Tarybos patvirtintuose Informacijos apie Vilniaus universiteto veiklą teikimo nuostatuose (toliau – Informacijos apie Universiteto veiklą teikimo nuostatai) nustatytais atvejais, sąlygomis ir tvarka.
>>> 3. Universitetas kiekvienais metais iki kovo 31 dienos viešai skelbia ir teikia Lietuvos Respublikos švietimo ir mokslo ministerijai (toliau – Švietimo ir mokslo ministerija), Juridinių asmenų registrui ir steigėjui metines veiklos ataskaitas, taip pat viešai skelbia metines pajamų ir išlaidų sąmatas ir jų įvykdymo ataskaitas.
4. Tarybos sprendimai skelbiami viešai Universiteto interneto svetainėje. Remiantis šio straipsnio 1 dalies nuostatomis, viešu paskelbimu laikomas ir toks paskelbimas, kai viešai skelbiama tik ta Tarybos sprendimo dalis, kurią paskelbus nebus pažeistos Universiteto ar kitų asmenų teisės ar įstatymų saugomi interesai.
5. Senato sprendimai skelbiami viešai Informacijos apie Universiteto veiklą teikimo nuostatuose nustatyta tvarka.
6. Taryba prižiūri, kad Universiteto veikla ir valdymas atitiktų Statute ir Informacijos apie Universiteto veiklą teikimo nuostatuose įtvirtintus viešumo reikalavimus.
III SKYRIUS
UNIVERSITETO BENDRUOMENĖ
PIRMASIS SKIRSNIS
UNIVERSITETO BENDRUOMENĖS SAVIVALDA IR SUDĖTIS

### 6138032ac7f9
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos Vilniaus universiteto statuto patvirtinimo įstatymas

---

## LIETUVOS RESPUBLIKOS PELNO MOKESČIO ĮSTATYMO NR. IX-675 2, 4, 5, 11, 17, 30, 39, 55 STRAIPSNIŲ, 3 PRIEDĖLIO PAKEITIMO IR ĮSTATYMO PAPILDYMO 30^1 STRAIPSNIU
Citing article, whole:
11 straipsnis. Įstatymo įsigaliojimas, įgyvendinimas ir taikymas
1. Šis įstatymas, išskyrus 3 ir 6 straipsnius bei šio straipsnio 5 dalį, įsigalioja 2019 m. sausio 1 d.
2. Šio įstatymo, išskyrus 3 ir 6 straipsnius, nuostatos taikomos apskaičiuojant ir deklaruojant 2019 metų ir vėlesnių mokestinių laikotarpių pelno mokestį. Šio įstatymo 3 ir 6 straipsnių nuostatos taikomos apskaičiuojant ir deklaruojant 2018 metų ir vėlesnių mokestinių laikotarpių pelno mokestį.
>>> 3. Jeigu šio įstatymo 3 straipsnio 1 dalyje išdėstytos Lietuvos Respublikos pelno mokesčio įstatymo 5 straipsnio 7 dalies 2 punkte nurodyto turto autorių teisės atsirado, patentas buvo išduotas ar papildomos apsaugos liudijimas įsigaliojo, ar išimtinė licencija buvo suteikta iki 2017 m. gruodžio 31 d., tai šio įstatymo 3 straipsnyje išdėstytų Pelno mokesčio įstatymo 5 straipsnio 7, 8, 9 ir 10 dalių nuostatos taikomos tik tuo atveju, kai yra dokumentai, kuriais pagrindžiamas tinkamas šio įstatymo 3 straipsnio 4 dalyje išdėstytos Pelno mokesčio įstatymo 5 straipsnio 10 dalies taikymas.
4. Šio įstatymo 5 ir 7 straipsnių nuostatos netaikomos sandorių, sudarytų iki šio įstatymo 5 ir 7 straipsnių įsigaliojimo, išskyrus atvejus, kai po šių straipsnių įsigaliojimo pakeičiamos sandorio sąlygos (sandorio trukmė ar suma), palūkanoms.
5. Lietuvos Respublikos Vyriausybė ar jos įgaliota institucija ir Lietuvos Respublikos finansų ministras iki 2018 m. gruodžio 31 d. priima šio įstatymo įgyvendinamuosius teisės aktus.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
Respublikos Prezidentė Dalia Grybauskaitė

### x0a7bc9f0aa4
Tool says: a time limit has passed.
Details: terminas 2017-12-31 ankstesnis už priėmimo datą 2018-12-06 | limit: 2017-12-31, adopted: 2018-12-06
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS PELNO MOKESČIO ĮSTATYMO NR. IX-675 2, 4, 5, 11, 17, 30, 39, 55 STRAIPSNIŲ, 3 PRIEDĖLIO PAKEITIMO IR ĮSTATYMO PAPILDYMO 30^1 STRAIPSNIU

---

## Lietuvos Respublikos 2018 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
15 straipsnis. Vyriausybės ir kitų institucijų teisės vykdant biudžetą
1. Vyriausybei arba jos įgaliotai institucijai suteikiama teisė:
1) paskirstyti pagal asignavimų valdytojus ir investicijų projektus (investicijų projektų įgyvendinimo programas) Valstybės investicijų 2018–2020 metų programoje numatyta […]
2) paskirstyti Finansų ministerijos vykdomai Finansų politikos formavimo ir įgyvendinimo programai skirtus asignavimus, numatytus Europos Sąjungos ir kitos tarptautinės f […]
3) perskirstyti Europos Sąjungos ir kitos tarptautinės finansinės paramos programoms (priemonėms), projektams ir fondams valstybės biudžete numatytus Europos Sąjungos ir  […]
4) perskirstyti pagal sudarytas finansinių priemonių finansavimo sutartis Europos Sąjungos struktūrinių fondų lėšomis finansuotų ar finansuojamų finansinių priemonių grįž […]
5) paskirstyti asignavimų valdytojams Finansų ministerijos šio straipsnio 3 dalies 1 punkte nustatytiems tikslams pasiskolintas lėšas;
6) perskirstyti Lietuvos Respublikos krašto apsaugos ministerijos asignavimus turtui įsigyti, išskyrus asignavimus investicijų projektams, ir juos naudoti išlaidoms, išsk […]
7) perskirstyti valstybės biudžeto asignavimus tarp asignavimų valdytojų, jų programų, investavimo sričių, valstybės funkcijų ir ekonominės klasifikacijos straipsnių paga […]
8) Teisėjų tarybos teikimu ne dažiau kaip du kartus per metus perskirstyti valstybės biudžeto asignavimus, numatytus šio įstatymo 4 priede, tarp teismų, atsižvelgiant į t […]
9) perskirstyti Lietuvos 2007–2013 metų Europos Sąjungos struktūrinės paramos panaudojimo strategiją įgyvendinančių veiksmų programų (toliau – veiksmų programos) projektų […]
2. Valstybės institucijoms ir įstaigoms, nurodytoms šio įstatymo 5 ir 6 prieduose, suteikiama teisė perskirstyti specialias tikslines dotacijas tarp savivaldybių ir tarp  […]
3. Finansų ministerijai suteikiama teisė:
1) skolintis valstybės vardu, kai yra poreikis ir kai dėl to nėra pažeidžiamos šio įstatymo 11 ir 22 straipsnių nuostatos: su valstybės skola susijusioms išlaidoms apmokė […]
2) leisti įmokėtų biudžetinių įstaigų pajamų, valstybės biudžeto pajamų iš mokesčių dalies ir kitų lėšų, įstatymais ir kitais teisės aktais skiriamų programoms finansuoti […]
3) kompensuoti nustatyta tvarka Lietuvos Respublikos atstovų kelionių į Europos Sąjungos Tarybos darbo organų susitikimus išlaidas iš šiam tikslui Finansų ministerijos as […]
4) kompensuoti nustatyta tvarka 2009–2014 metų Europos ekonominės erdvės ir Norvegijos finansinių mechanizmų programų operatorių ir kitų susijusių institucijų atstovų kom […]
5) perimti nuo 2018 m. sausio 1 d. iš Valstybinio socialinio draudimo fondo valdybos prie Lietuvos Respublikos socialinės apsaugos ir darbo ministerijos, kaip skolininkės […]
6) pasirašyti dokumentus su Valstybinio socialinio draudimo fondo valdyba prie Lietuvos Respublikos socialinės apsaugos ir darbo ministerijos, reikalingus Valstybinio soc […]
7) pervesti Vilniaus miesto savivaldybei Finansų ministerijos asignavimuose numatytus 18 600 tūkst. eurų vykdant Vilniaus apygardos administracinio teismo 2016 m. rugsėjo […]
8) paskirstyti tradicinių Lietuvos bažnyčių ir religinių organizacijų vadovybėms lėšas, numatytas Finansų ministerijos asignavimuose tradicinių Lietuvos religinių bendruo […]
>>> 4. Švietimo ir mokslo ministerijai suteikiama teisė:
1) paskirstyti pagal aukštąsias mokyklas Švietimo ir mokslo ministerijos asignavimuose numatytas lėšas, skirtas studentų, 2018 metais priimamų studijuoti pagal pirmosios pakopos, vientisųjų, antrosios pakopos ir profesinių studijų programas, studijų ir kitoms išlaidoms;
>>> 2) Vyriausybės nustatyta tvarka paskirstyti savivaldybėms Švietimo ir mokslo ministerijos asignavimuose numatytas lėšas mokinių, kurie mokosi pagal ikimokyklinio, priešmokyklinio, pradinio, pagrindinio ir vidurinio ugdymo programas, mokymo reikmėms tenkinti ir perskirstyti specialią tikslinę dotaciją mokymo reikmėms finansuoti tarp savivaldybių, taip pat tarp savivaldybių ir Švietimo ir mokslo ministerijos ir atvirkščiai;
>>> 3) paskirstyti pagal savivaldybes ir valstybines mokyklas, teikiančias bendrojo, ikimokyklinio, priešmokyklinio ir profesinio ugdymo programas, Švietimo ir mokslo ministerijos asignavimuose numatytas lėšas, skirtas išlaidoms, susijusioms su valstybinių ir savivaldybių mokyklų bendrojo, ikimokyklinio, priešmokyklinio ir profesinio ugdymo mokytojų, auklėtojų, priešmokyklinio ugdymo pedagogų skaičiaus optimizavimu, apmokėti;
4) paskirstyti neformaliajam vaikų švietimui skirtas lėšas savivaldybėms, kurias savivaldybės perskirsto neformaliojo vaikų švietimo teikėjams, išskyrus atvejus, kai neformaliojo vaikų švietimo teikėja yra mokykla, teikianti bendrąjį ugdymą;
>>> 5) paskirstyti pagal savivaldybes ir valstybines mokyklas, teikiančias bendrojo, ikimokyklinio, priešmokyklinio ir profesinio ugdymo programas, Švietimo ir mokslo ministerijos asignavimuose numatytas lėšas, skirtas pedagoginių darbuotojų darbo apmokėjimo sąlygoms gerinti;
>>> 6) paskirstyti pagal savivaldybes Švietimo ir mokslo ministerijos asignavimuose numatytas lėšas, skirtas tarpinstitucinio bendradarbiavimo koordinatorių pareigybėms išlaikyti;
>>> 7) paskirstyti pagal valstybines mokslo ir studijų institucijas Švietimo ir mokslo ministerijos asignavimuose numatytas lėšas, skirtas šių institucijų tinklo optimizavimui įgyvendinti ir kitoms priemonėms, susijusioms su mokslo ir studijų kokybės, dėstytojų, mokslo darbuotojų ir kitų tyrėjų darbo apmokėjimo sąlygų gerinimu.
5. Krašto apsaugos ministerijai, suderinus su Finansų ministerija, suteikiama teisė:
1) perskirstyti asignavimus išlaidoms ir juos naudoti turtui įsigyti ir investicijų projektams, jeigu tai būtina nacionaliniam saugumui užtikrinti ar tarptautiniams įsipa […]
2) perskirstyti asignavimus turtui įsigyti ir juos naudoti investicijų projektams, taip pat perskirstyti asignavimus investicijų projektams ir juos naudoti turtui įsigyti […]
3) naudoti paliekamus 3 mėnesių išlaidų dydžio pereinamuosius 2017 metų lėšų likučius, esančius tarptautinių operacijų karinio vieneto, dislokuoto užsienio valstybėje, są […]
4) naudoti 2017 metais planuotas, bet nepanaudotas valstybės biudžeto asignavimų sumas pagal su užsienio tiekėjais sudarytas sutartis dėl investicijų projektų, ginklų ir  […]
5) naudoti neliečiamoms atsargoms kaupti viršijant Seimo patvirtintas bendras asignavimų sumas 2017 metais nepanaudotus valstybės biudžeto asignavimus, jeigu dėl to nėra  […]
6. Lietuvos Respublikos aplinkos ministerijai suteikiama teisė įgalioti Aplinkos ministerijos Aplinkos projektų valdymo agentūrą vykdyti lėšų susigrąžinimą pagal įgyvendi […]
7. Lietuvos Respublikos susisiekimo ministerijai suteikiama teisė:
1) įgalioti Transporto investicijų direkciją vykdyti lėšų susigrąžinimą pagal įgyvendintas asignavimų valdytojo programas, kuriose buvo numatytos lėšos 2000–2006 metų San […]
2) įgalioti Informacinės visuomenės plėtros komitetą prie Susisiekimo ministerijos vykdyti pagal 2007–2013 metų Ekonomikos augimo veiksmų programos 3 prioritetą „Informac […]
3) skirti iš Kelių priežiūros ir plėtros programos finansavimo lėšų 50 000 tūkst. eurų programai „Valstybinės reikšmės žvyrkelių asfaltavimo kelių atkarpoms, jungiančioms […]
>>> 8. Lietuvos Respublikos kultūros ministerijai, Švietimo ir mokslo ministerijai ir Lietuvos Respublikos užsienio reikalų ministerijai suteikiama teisė teikti dotacijas užsienio subjektams užsienio lietuvių, jų bendruomenių, organizacijų ir įstaigų kultūros, švietimo veiklai finansuoti ir infrastruktūrai gerinti, tautiniam tapatumui išsaugoti, lietuvių kultūrai puoselėti ir pristatyti pasauliui, bendruomeniškumui stiprinti, prisidėti užtikrinant lietuvių kultūrai reikšmingo paveldo užsienyje priežiūrą, įsitraukimo į Lietuvos politinį, visuomeninį, ekonominį, kultūrinį gyvenimą ir kitai veiklai finansuoti iš Kultūros ministerijos, Švietimo ir mokslo ministerijos ir Užsienio reikalų ministerijos asignavimuose numatytų lėšų.
>>> 9. Lietuvos Respublikos ūkio ministerijai suteikiama teisė skirti lėšas investuotojams, vykdant įsipareigojimus, nustatytus investicijų sutartyse, sudarytose vadovaujantis Lietuvos Respublikos investicijų įstatymo 13 straipsnio 1 dalies 6 punktu, iš Ūkio ministerijos asignavimuose tam tikslui numatytų lėšų.
10. Užsienio reikalų ministerijai, suderinus su Finansų ministerija, suteikiama teisė naudoti paliekamus vieno mėnesio išlaidų dydžio pereinamuosius 2017 metų lėšų likuči […]
11. Asignavimų valdytojams, suderinus su Finansų ministerija, suteikiama teisė Europos Sąjungos ir kitos tarptautinės finansinės paramos lėšų viršplanines įmokas į biudže […]

### 4e495f7e9261
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2018 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

### 1d957f9174bc
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2018 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

### 23dac1ed5157
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2018 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

### 56e4ff98da8f
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2018 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

### ad0bdb8b6851
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2018 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

### 85f20b2f8d87
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2018 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

### 50504cde225a
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2018 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

### db4ab7ee22a4
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos ūkio ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-31
Register: „Lietuvos Respublikos ūkio ministerija“ adopted 4849 acts, the first 1997-01-21, the last 2018-12-31.
Adopted / register number of the citing law: Lietuvos Respublikos 2018 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

---

## Lietuvos Respublikos suskystintų gamtinių dujų terminalo įstatymas
Citing article, whole:
2 straipsnis. Pagrindinės šio įstatymo sąvokos
1. Plaukiojančioji suskystintų gamtinių dujų saugykla – kaip suskystintų gamtinių dujų saugykla naudojamas tanklaivis su dujinimo įrenginiais, pastatytas ir eksploatuojamas pagal jo klasei taikomus, laivo registracijos valstybėje nustatytus ir kitus reikalavimus. Plaukiojančioji suskystintų gamtinių dujų saugykla laikoma nekilnojamuoju daiktu.
2. Suskystintų gamtinių dujų terminalas (toliau – SGD terminalas) – visuma energetikos statinių ir įrenginių, įskaitant plaukiojančiąją suskystintų gamtinių dujų saugyklą, per kuriuos suskystintosios gamtinės dujos importuojamos į Lietuvos Respubliką, priimamos ir per kuriuos gali būti teikiamos papildomos paslaugos, būtinos suskystintų gamtinių dujų dujinimo ir vėlesnio tiekimo į gamtinių dujų perdavimo sistemą procesui.
>>> 3. Suskystintų gamtinių dujų terminalo būtinasis kiekis (toliau – SGD terminalo būtinasis kiekis) – Vyriausybės nustatyta tvarka apskaičiuotas, suderintas su Valstybine kainų ir energetikos kontrolės komisija (toliau – Komisija) ir Vyriausybės patvirtintas SGD terminalo būtinajai veiklai užtikrinti reikalingas minimalus metinis dujinamų gamtinių dujų kiekis. Minimaliu metiniu dujinamų gamtinių dujų kiekiu pripažįstamas toks gamtinių dujų kiekis, kuris pagrįstai reikalingas SGD terminalo dujinimo technologijos procesui ir SGD terminalo techninės būklės, leidžiančios atsiradus poreikiui pradėti dujinimą ir tiekti gamtines dujas į perdavimo sistemą po to, kai SGD terminalo dujinimo procesas nebuvo vykdomas, užtikrinimui palaikyti.
4. Suskystintų gamtinių dujų terminalo infrastruktūra (toliau – SGD terminalo infrastruktūra) – SGD terminalas, SGD terminalo jungtis ir jų technologiniai priklausiniai, taip pat krantinė, skirta plaukiojančiajai suskystintų gamtinių dujų saugyklai prisišvartuoti.
5. Suskystintų gamtinių dujų terminalo jungtis (toliau – SGD terminalo jungtis) – dujotiekis, kuriuo gamtinės dujos iš SGD terminalo tiekiamos į gamtinių dujų perdavimo sistemą.
6. Suskystintų gamtinių dujų terminalo operatorius (toliau – SGD terminalo operatorius) – asmuo, turintis Gamtinių dujų įstatyme nustatyta tvarka išduotą SGD pakartotinio dujinimo licenciją ir atsakingas už SGD terminalo eksploatavimą, kuriame valstybei tiesiogiai ar per jos kontroliuojamas įmones priklauso ne mažiau kaip 2/3 balsų bendrovės visuotiniame akcininkų susirinkime suteikiančių akcijų.
7. Suskystintų gamtinių dujų terminalo projektas – projektas, apimantis SGD terminalo projektavimą, įrenginių ir technologijų įsigijimą, terminalo infrastruktūros plėtrą ir įrengimą, terminalo prijungimą prie gamtinių dujų perdavimo sistemos ir kitus susijusius darbus iki terminalo eksploatavimo pradžios.
8. Kitos šiame įstatyme vartojamos sąvokos suprantamos taip, kaip jos apibrėžtos Lietuvos Respublikos energetikos įstatyme (toliau – Energetikos įstatymas), Gamtinių dujų įstatyme ir kituose teisės aktuose.
ANTRASIS SKIRSNIS
PROJEKTO ĮGYVENDINIMAS IR FINANSAVIMAS

### cf1c37cd863a
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Valstybinė kainų ir energetikos kontrolės komisija“, kuri paskutinį teisės aktą registre priėmė 2019-06-28
Register: „Valstybinė kainų ir energetikos kontrolės komisija“ adopted 2806 acts, the first 1999-06-17, the last 2019-06-28.
Adopted / register number of the citing law: Lietuvos Respublikos suskystintų gamtinių dujų terminalo įstatymas

---

## LIETUVOS RESPUBLIKOS ELEKTROS ENERGETIKOS ĮSTATYMO NR. VIII-1881 2, 42, 43, 44, 60, 67 IR 69 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, long: the part in question whole, the rest shortened:
3 straipsnis. 43 straipsnio pakeitimas
Pakeisti 43 straipsnį ir jį išdėstyti taip:
„43 straipsnis. Visuomeninis elektros energijos tiekimas
1. Visuomeninis tiekėjas privalo sudaryti sutartis ir šioje dalyje nurodytais terminais tiekti elektros energiją visuomenine elektros energijos kaina jam išduotoje licenc […]
>>> 1) 2026 m. sausio 1 d. – visiems buitiniams vartotojams, kurių faktinis elektros energijos suvartojimas objekte laikotarpiu nuo 2024 m. sausio 1 d. iki 2024 m. gruodžio 31 d. yra ne mažesnis kaip 1 000 kWh, išskyrus vartotojus, nurodytus šio įstatymo 69 straipsnio 14 ir 15 dalyse, ir pažeidžiamus vartotojus, kurie laikotarpiu nuo 2024 m. sausio 1 d. iki 2025 m. gruodžio 31 d. bent kartą buvo įgiję pažeidžiamo vartotojo statusą;
2) 2026 m. liepos 1 d. – visiems buitiniams vartotojams, kurių faktinis elektros energijos suvartojimas objekte laikotarpiu nuo 2025 m. sausio 1 d. iki 2025 m. gruodžio 3 […]
3) 2027 m. liepos 1 d. – visiems buitiniams vartotojams, kurių faktinis elektros energijos suvartojimas objekte laikotarpiu nuo 2026 m. sausio 1 d. iki 2026 m. gruodžio 3 […]
4) 2028 m. liepos 1 d. – visiems buitiniams vartotojams, kurių faktinis elektros energijos suvartojimas objekte laikotarpiu nuo 2027 m. sausio 1 d. iki 2027 m. gruodžio 3 […]
5) 2030 m. sausio 1 d. – visiems likusiems vartotojams, kuriems elektros energija tiekiama visuomenine elektros energijos kaina.
2. Visuomeninis tiekėjas:
1) ne vėliau kaip iki 2025 m. birželio 1 d. raštu ir (ar) elektroninių ryšių priemonėmis informuoja šio straipsnio 1 dalies 1 punkte nurodytus vartotojus apie sutarties s […]
2) elektroninių ryšių priemonėmis pateikdamas vartotojų objektų numerius ne vėliau kaip iki 2025 m. birželio 1 d. informuoja skirstomųjų tinklų operatorių apie šio straip […]
3) ne vėliau kaip iki 2026 m. kovo 1 d. raštu ir (ar) elektroninių ryšių priemonėmis informuoja šio straipsnio 1 dalies 2 punkte nurodytus vartotojus apie sutarties su vi […]
4) elektroninių ryšių priemonėmis pateikdamas vartotojų objektų numerius ne vėliau kaip iki 2026 m. kovo 1 d. informuoja skirstomųjų tinklų operatorių apie šio straipsnio […]
5) ne vėliau kaip iki 2027 m. kovo 1 d. raštu ir (ar) elektroninių ryšių priemonėmis informuoja šio straipsnio 1 dalies 3 punkte nurodytus vartotojus apie sutarties su vi […]
6) elektroninių ryšių priemonėmis pateikdamas vartotojų objektų numerius ne vėliau kaip iki 2027 m. kovo 1 d. informuoja skirstomųjų tinklų operatorių apie šio straipsnio […]
7) ne vėliau kaip iki 2028 m. kovo 1 d. raštu ir (ar) elektroninių ryšių priemonėmis informuoja šio straipsnio 1 dalies 4 punkte nurodytus vartotojus apie sutarties su vi […]
8) elektroninių ryšių priemonėmis pateikdamas vartotojų objektų numerius ne vėliau kaip iki 2028 m. kovo 1 d. informuoja skirstomųjų tinklų operatorių apie šio straipsnio […]
9) ne vėliau kaip iki 2029 m. kovo 1 d. raštu ir (ar) elektroninių ryšių priemonėmis informuoja šio straipsnio 1 dalies 5 punkte nurodytus vartotojus apie sutarties su vi […]
10) elektroninių ryšių priemonėmis pateikdamas vartotojų objektų numerius ne vėliau kaip iki 2029 m. kovo 1 d. informuoja skirstomųjų tinklų operatorių apie šio straipsni […]
11) šios dalies 1–8 punktuose nurodytais terminais raštu ir (ar) elektroninių ryšių priemonėmis informuoja šio straipsnio 1 dalyje nurodytus vartotojus, kad skirstomųjų t […]
12) elektroninių ryšių priemonėmis pateikdamas vartotojų objektų numerius šios dalies 1–8 punktuose nurodytais terminais informuoja skirstomųjų tinklų operatorių apie šio […]
3. Skirstomųjų tinklų operatorius:
>>> 1) iš visuomeninio tiekėjo gavęs informaciją apie numatomą elektros energijos tiekimo visuomenine elektros energijos kaina nutraukimą konkretiems šio straipsnio 1 dalies 1 punkte nurodytiems vartotojams, duomenų teikimo sutartyje nustatyta tvarka perduoda visiems to pageidaujantiems nepriklausomiems tiekėjams šių vartotojų duomenis: objekto numerį, objekto adresą, kontaktinę informaciją: telefono ryšio numerį ir elektroninio pašto adresą, jeigu tokius duomenis skirstomųjų tinklų operatorius turi, vartotojo pasirinktą tarifą ar tarifo planą, įskaitant laiko zonų skaičių, per kalendorinį mėnesį objekte suvartotos elektros energijos kiekį per 12 kalendorinių mėnesių nuo 2024 m. sausio 1 d. iki 2024 m. gruodžio 31 d. laikotarpį;
2) iš visuomeninio tiekėjo gavęs informaciją apie numatomą elektros energijos tiekimo visuomenine elektros energijos kaina nutraukimą konkretiems šio straipsnio 1 dalies  […]
3) iš visuomeninio tiekėjo gavęs informaciją apie numatomą elektros energijos tiekimo visuomenine elektros energijos kaina nutraukimą konkretiems šio straipsnio 1 dalies  […]
4) iš visuomeninio tiekėjo gavęs informaciją apie numatomą elektros energijos tiekimo visuomenine elektros energijos kaina nutraukimą konkretiems šio straipsnio 1 dalies  […]
5) iš visuomeninio tiekėjo gavęs informaciją apie numatomą elektros energijos tiekimo visuomenine elektros energijos kaina nutraukimą konkretiems šio straipsnio 1 dalies  […]
6) nepriklausomiems tiekėjams perduoda vartotojų, kurių elektros įrenginiai pirmą kartą prie skirstomųjų tinklų prijungiami po 2029 m. kovo 1 d., duomenis, nurodytus šios […]
7) iš visuomeninio tiekėjo gavęs šio straipsnio 2 dalies 12 punkte nurodytą informaciją ne anksčiau kaip kiekvienų einamųjų metų balandžio 1 dieną duomenų teikimo sutarty […]
4. Skirstomųjų tinklų operatorius neteikia vartotojų duomenų nepriklausomam tiekėjui, jeigu vartotojas nesutinka, kad jo duomenys būtų perduoti, ir:
1) apie tai jis ne vėliau kaip iki 2025 m. birželio 30 d. praneša skirstomųjų tinklų operatoriui, jeigu apie sutarties su visuomeniniu tiekėju nutraukimą vartotojas buvo  […]
2) apie tai jis ne vėliau kaip iki 2026 m. kovo 31 d. praneša skirstomųjų tinklų operatoriui, jeigu apie sutarties su visuomeniniu tiekėju nutraukimą vartotojas buvo info […]
3) apie tai jis ne vėliau kaip iki 2027 m. kovo 31 d. praneša skirstomųjų tinklų operatoriui, jeigu apie sutarties su visuomeniniu tiekėju nutraukimą vartotojas buvo info […]
4) apie tai jis ne vėliau kaip iki 2028 m. kovo 31 d. praneša skirstomųjų tinklų operatoriui, jeigu apie sutarties su visuomeniniu tiekėju nutraukimą vartotojas buvo info […]
5) apie tai jis ne vėliau kaip iki 2029 m. kovo 31 d. praneša skirstomųjų tinklų operatoriui, jeigu apie sutarties su visuomeniniu tiekėju nutraukimą vartotojas buvo info […]
6) apie tai jis ne vėliau kaip iki atitinkamų einamųjų metų kovo 31 dienos praneša skirstomųjų tinklų operatoriui, jeigu apie vartotojų duomenų perdavimą nepriklausomiems […]
5. Skirstomųjų tinklų operatorius nepriklausomiems tiekėjams perduoda:
1) šio straipsnio 3 dalies 1 punkte nurodytus duomenis skirstomųjų tinklų operatorius perduoda nepriklausomiems tiekėjams ne anksčiau kaip 2025 m. liepos 1 d., kai apie s […]
2) šio straipsnio 3 dalies 2 punkte nurodytus duomenis skirstomųjų tinklų operatorius perduoda nepriklausomiems tiekėjams ne anksčiau kaip 2026 m. balandžio 1 d., kai api […]
3) šio straipsnio 3 dalies 3 punkte nurodytus duomenis skirstomųjų tinklų operatorius perduoda nepriklausomiems tiekėjams ne anksčiau kaip 2027 m. balandžio 1 d., kai api […]
4) šio straipsnio 3 dalies 4 punkte nurodytus duomenis skirstomųjų tinklų operatorius perduoda nepriklausomiems tiekėjams ne anksčiau kaip 2028 m. balandžio 1 d., kai api […]
5) šio straipsnio 3 dalies 5 punkte nurodytus duomenis skirstomųjų tinklų operatorius perduoda nepriklausomiems tiekėjams ne anksčiau kaip 2029 m. balandžio 1 d., kai api […]
6) šio straipsnio 3 dalies 7 punkte nurodytus duomenis skirstomųjų tinklų operatorius perduoda nepriklausomiems tiekėjams ne anksčiau kaip kiekvienų einamųjų metų balandž […]
6. Kai vartotojo duomenys šio straipsnio nustatyta tvarka yra perduoti nepriklausomam tiekėjui, apie savo nesutikimą tvarkyti vartotojo duomenis vartotojas informuoja kon […]
7. Nepriklausomi tiekėjai šiame straipsnyje nustatyta tvarka gautus vartotojų duomenis turi teisę tvarkyti (įskaitant teisę ir pareigą juos saugoti) tiek, kiek to reikia  […]
8. Buitinių vartotojų, kuriems garantinis tiekimas užtikrinamas dėl to, kad jų pasirinktas nepriklausomas tiekėjas nevykdo prisiimtų įsipareigojimų tiekti elektros energi […]
9. Nepriklausomi tiekėjai turi naudotis tik aktualiais skirstomųjų tinklų operatoriaus nepriklausomiems tiekėjams perduotais vartotojų duomenimis.
10. Kol šiame straipsnyje nustatyta tvarka ir terminais skirstomųjų tinklų operatorius vartotojų duomenų neperdavė nepriklausomiems tiekėjams, visuomeniniam tiekėjui drau […]
11. Jeigu vienas asmuo vykdo visuomeninio tiekimo veiklą ir nepriklausomo tiekimo veiklą, šis asmuo negali naudotis jo valdomais visuomeninio tiekimo veiklos vartotojų du […]
12. Buitiniams vartotojams, nepasirinkusiems nepriklausomo elektros energijos tiekėjo, ar kai jų pasirinktas nepriklausomas tiekėjas nevykdo prisiimtų įsipareigojimų tiek […]
13. Tinklų operatorius ne vėliau kaip prijungimo prie elektros tinklų dieną informuoja buitinį vartotoją, nepasirinkusį nepriklausomo tiekėjo, apie visuomeninį tiekėją, u […]
14. Visuomeninis tiekėjas neprivalo vykdyti šiame straipsnyje nurodytų reikalavimų, jeigu tai padaryti trukdo nuo visuomeninio tiekėjo nepriklausančios aplinkybės, tarp j […]
15. Buitiniai vartotojai, kurie yra sudarę elektros energijos pirkimo–pardavimo ir persiuntimo paslaugos teikimo sutartis su nepriklausomu tiekėju ir kurių faktinis elekt […]
16. Buitiniai vartotojai, kurie yra sudarę elektros energijos pirkimo–pardavimo ir persiuntimo paslaugos teikimo sutartis su nepriklausomu tiekėju ir kurių faktinis elekt […]
17. Buitiniai vartotojai, kurie yra sudarę elektros energijos pirkimo–pardavimo ir persiuntimo paslaugos teikimo sutartis su nepriklausomu tiekėju ir kurių faktinis elekt […]
18. Šio įstatymo 69 straipsnio 14 ir 15 dalyse nurodyti vartotojai, kurie yra sudarę elektros energijos pirkimo–pardavimo sutartis arba elektros energijos pirkimo–pardavi […]

### x0eab14271f6
Tool says: a time limit has passed.
Details: terminas 2024-12-31 ankstesnis už priėmimo datą 2025-04-17 | limit: 2024-12-31, adopted: 2025-04-17
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ELEKTROS ENERGETIKOS ĮSTATYMO NR. VIII-1881 2, 42, 43, 44, 60, 67 IR 69 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### x7445f2f4378
Tool says: a time limit has passed.
Details: terminas 2024-12-31 ankstesnis už priėmimo datą 2025-04-17 | limit: 2024-12-31, adopted: 2025-04-17
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ELEKTROS ENERGETIKOS ĮSTATYMO NR. VIII-1881 2, 42, 43, 44, 60, 67 IR 69 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos Konstitucinio Teismo įstatymas
Citing article, whole:
23 straipsnis. Organizaciniai Konstitucinio Teismo posėdžiai
>>> ¶1 Organizaciniuose posėdžiuose svarstomi ir sprendžiami vidaus, medžiagų tyrimo ir kiti klausimai. Klausimus svarstyti siūlo Konstitucinio Teismo pirmininkas ir teisėjai. Darbotvarkę bei posėdžių grafiką nustato Konstitucinis Teismas.
¶2 Prireikus į organizacinius posėdžius pakviečiami mokslininkai, specialistai, kiti asmenys.

### 71441d136028
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos Konstitucinio Teismo įstatymas

---

## LIETUVOS RESPUBLIKOS IŠMOKŲ VAIKAMS ĮSTATYMO NR. I-621 1, 2, 5, 6, 8, 12, 20 STRAIPSNIŲ IR PRIEDO PAKEITIMO ĮSTATYMAS
Citing article, whole:
7 straipsnis. 20 straipsnio pakeitimas
1. Pakeisti 20 straipsnio 1 dalį ir ją išdėstyti taip:
>>> „1. Vaikui, kuriam globa (rūpyba) buvo nustatyta iki 2006 m. gruodžio 31 d. imtinai, globos (rūpybos) išmoką ir globos (rūpybos) išmokos tikslinį priedą moka savivaldybės, kurios teritorijoje globėjas (rūpintojas) yra įregistruotas arba deklaruoja gyvenamąją vietą, administracija.“
2. Pakeisti 20 straipsnio 3 dalį ir ją išdėstyti taip:
„3. Likus ne mažiau kaip vienam mėnesiui iki išmokos vaikui, paskirtos, iki vaikui sukaks 2 metai, mokėjimo termino pabaigos, arba išmokos vaikui, paskirtos 12 mėnesių, mokėjimo termino pabaigos, savivaldybės administracija informuoja išmokos gavėją apie asmens teisę kreiptis dėl tolesnio išmokos vaikui skyrimo.“

### xedf87622303
Tool says: a time limit has passed.
Details: terminas 2006-12-31 ankstesnis už priėmimo datą 2016-09-21 | limit: 2006-12-31, adopted: 2016-09-21
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS IŠMOKŲ VAIKAMS ĮSTATYMO NR. I-621 1, 2, 5, 6, 8, 12, 20 STRAIPSNIŲ IR PRIEDO PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos farmacijos įstatymas
Citing article, long: the part in question whole, the rest shortened:
11 straipsnis. Paraiškos registruoti vaistinį preparatą teikimas
1. Asmuo, kuris nori registruoti EEE valstybėse dar neregistruotą vaistinį preparatą iš karto keliose EEE valstybėse, tarp kurių yra ir Lietuvos Respublika, turi pateikti […]
2. Asmuo, kuris nori registruoti vaistinį preparatą kitoje ar kitose EEE valstybėse, tarp kurių yra ir Lietuvos Respublika, turi pateikti Valstybinei vaistų kontrolės tar […]
3. Asmuo, kuris nori registruoti vaistinį preparatą tik Lietuvos Respublikoje, kai kitoje ar kitose EEE valstybėse šis preparatas neregistruotas, turi pateikti Valstybine […]
4. Kartu su paraiška, be kitų sveikatos apsaugos ministro nustatytų dokumentų ir informacijos, turi būti pateikti farmacinių (fizikinių-cheminių, biologinių ar mikrobiolo […]
5. Nepažeidžiant pramoninės nuosavybės ir komercinių paslapčių apsaugos, ikiklinikinių ir klinikinių tyrimų rezultatų galima nepateikti įrodžius, kad teikiamas registruot […]
6. Generinį vaistinį preparatą, kuris registruotas pagal šio straipsnio 5 dalį, galima tiekti rinkai praėjus ne mažiau kaip 10 metų nuo referencinio vaistinio preparato p […]
7. Šio straipsnio 6 dalyje nurodytas 10 metų išimtinumo laikotarpis pratęsiamas ne ilgiau kaip dar vieniems metams, jeigu per pirmuosius 8 metus iš nurodytų 10 metų vaist […]
8. Taikant šio straipsnio 5–7 dalis, skirtingos veikliosios medžiagos druskos, esteriai, eteriai, izomerai, izomerų mišiniai, kompleksai ar dariniai laikomi ta pačia veik […]
>>> 9. Šio straipsnio 5–7 dalys netaikomos referenciniams vaistiniams preparatams, kurių registravimo paraiškos buvo pateiktos iki 2005 m. sausio 9 d. Jeigu referencinio vaistinio preparato registravimo paraiška pateikta iki numatytos datos, nepažeidžiant pramoninės nuosavybės ir komercinių paslapčių apsaugos, ikiklinikinių ir klinikinių tyrimų rezultatų galima nepateikti įrodžius, kad teikiamas registruoti vaistinis preparatas yra referencinio preparato, kuris yra arba buvo registruotas Bendrijoje ne mažiau kaip 10 metų arba bet kurioje EEE valstybėje ne mažiau kaip 6 arba 10 metų, atsižvelgiant į tos valstybės nustatytą duomenų išimtinumo laikotarpį, generinis vaistinis preparatas.
10. Jei vaistinis preparatas neatitinka generinio vaistinio preparato sąvokos arba biologinis ekvivalentiškumas negali būti įrodytas atitinkamais biologinio įsisavinamumo […]
11. Jei biologinis vaistinis preparatas, panašus į referencinį biologinį preparatą, neatitinka generinio vaistinio preparato sąvokos dėl žaliavų ar gamybos procesų skirtu […]
12. Papildomas nesumuojamas vienų metų duomenų išimtinumo laikotarpis suteikiamas pripažinto medicininio vartojimo naujai veikliosios medžiagos indikacijai, jeigu dėl jos […]
13. Būtinų studijų ir tyrimų atlikimas, norint pateikti paraišką registruoti vaistinį preparatą Lietuvos Respublikoje pagal šio straipsnio 5, 10 ir 11 dalis ar Sąjungos v […]
14. Nepažeidžiant teisės aktų, reglamentuojančių pramoninės nuosavybės ir komercinių paslapčių apsaugą, ikiklinikinių ar klinikinių tyrimų rezultatų galima nepateikti įro […]
15. Jei teikiamo registruoti vaistinio preparato veikliosios medžiagos įtrauktos į anksčiau įregistruotų vaistinių preparatų sudėtį, tačiau jų derinys terapiniais tikslai […]
16. Vaistinio preparato registruotojas gali leisti naudoti jo vardu įregistruoto preparato registravimo byloje pateiktus farmacinius, ikiklinikinius ir klinikinius dokume […]
17. Asmuo privalo pateikti visus (tiek palankius, tiek nepalankius) vaistinio preparato klinikinius ir (ar) mokslinės literatūros duomenis. Informacija turi būti pateikta […]
18. Už pateiktos informacijos, duomenų ir dokumentų teisingumą atsako pareiškėjas ar vaistinio preparato registruotojas.

### x58bd3ee5e01
Tool says: a time limit has passed.
Details: terminas 2005-01-09 ankstesnis už priėmimo datą 2006-06-22 | limit: 2005-01-09, adopted: 2006-06-22
Adopted / register number of the citing law: Lietuvos Respublikos farmacijos įstatymas

### xf4025491a4a
Tool says: a time limit has passed.
Details: terminas 2005-01-09 ankstesnis už priėmimo datą 2006-06-22 | limit: 2005-01-09, adopted: 2006-06-22
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS FARMACIJOS Į S T A T Y M A S

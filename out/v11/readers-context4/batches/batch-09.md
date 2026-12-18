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

## Lietuvos Respublikos sveikatos draudimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
28 straipsnis. Privalomojo sveikatos draudimo taryba
1. Privalomojo sveikatos draudimo taryba yra trišalio atstovavimo pagrindu sudaryta kolegiali patariamoji institucija. Privalomojo sveikatos draudimo tarybą sudaro, jos s […]
>>> 2. Privalomojo sveikatos draudimo taryba atlieka šias funkcijas:
1) svarsto perspektyvinius ir einamuosius privalomojo sveikatos draudimo uždavinius;
2) teikia siūlymus sveikatos apsaugos ministrui dėl asmens sveikatos priežiūros paslaugų, apmokamų iš Privalomojo sveikatos draudimo fondo biudžeto, sąrašo;
3) teikia išvadą dėl Privalomojo sveikatos draudimo fondo biudžeto projekto, Privalomojo sveikatos draudimo fondo metinių ataskaitų rinkinio;
4) teikia siūlymus sveikatos apsaugos ministrui dėl privalomąjį sveikatos draudimą reglamentuojančių teisės aktų;
5) teikia siūlymus sveikatos apsaugos ministrui dėl Valstybinės ligonių kasos ir asmens sveikatos priežiūros įstaigų sutarčių, Valstybinės ligonių kasos ir vaistinių ar V […]
6) nagrinėja Valstybinės ligonių kasos finansinę ir ekonominę veiklą;
7) nagrinėja kitus privalomojo sveikatos draudimo klausimus.
>>> 3. Privalomojo sveikatos draudimo tarybą sudaro 15 narių. Privalomojo sveikatos draudimo taryba sudaroma taip, kad būtų vienodai ir lygiateisiškai atstovaujama valstybės institucijoms, draudėjų (darbdavių) organizacijoms ir apdraustųjų interesus ginančioms organizacijoms. Į Privalomojo sveikatos draudimo tarybą įeina:
1) penki valstybės institucijų atstovai – po vieną Sveikatos apsaugos ministerijos, Socialinės apsaugos ir darbo ministerijos, Finansų ministerijos, Vyriausybės kanceliar […]
2) penki draudėjų (darbdavių) atstovai, iš kurių:
>>> a) du darbdavių organizacijų atstovai, kurie deleguojami bendru Lietuvos pramonininkų konfederacijos, Lietuvos darbdavių konfederacijos, Lietuvos verslo konfederacijos, Lietuvos Respublikos žemės ūkio rūmų, asociacijos „Investors’ Forum“, Lietuvos prekybos, pramonės ir amatų rūmų asociacijos sutarimu. Jeigu šių organizacijų bendro sutarimo nėra, kiekviena jų sveikatos apsaugos ministrui teikia po vieną kandidatą į Privalomojo sveikatos draudimo tarybos narius, iš kurių Tarybos nuostatuose nustatyta tvarka atrenkami du darbdavių organizacijų atstovai;
Papunkčio pakeitimai:
b) vienas Lietuvos savivaldybių asociacijos deleguotas atstovas;
>>> c) vienas asmens sveikatos priežiūros įstaigų organizacijų atstovas, kuris deleguojamas bendru Lietuvos gydytojų vadovų sąjungos, Lietuvos ligoninių asociacijos, Lietuvos rajonų ligoninių asociacijos ir Lietuvos privačių sveikatos priežiūros įstaigų asociacijos sutarimu. Jeigu šių organizacijų bendro sutarimo nėra, kiekviena jų sveikatos apsaugos ministrui teikia po vieną kandidatą į Privalomojo sveikatos draudimo tarybos narius, iš kurių Tarybos nuostatuose nustatyta tvarka atrenkamas vienas asmens sveikatos priežiūros įstaigų organizacijų atstovas;
Papunkčio pakeitimai:
>>> d) vienas asmens sveikatos priežiūros įstaigų darbuotojų atstovas, kuris deleguojamas bendru Lietuvos gydytojų sąjungos, Jaunųjų gydytojų asociacijos, Lietuvos slaugos specialistų organizacijos, Lietuvos sveikatos apsaugos darbuotojų profesinės sąjungos sutarimu. Jeigu šių organizacijų bendro sutarimo nėra, kiekviena jų sveikatos apsaugos ministrui teikia po vieną kandidatą į Privalomojo sveikatos draudimo tarybos narius, iš kurių Tarybos nuostatuose nustatyta tvarka atrenkamas vienas asmens sveikatos priežiūros įstaigų darbuotojų atstovas;
3) penki apdraustųjų atstovai, iš kurių:
a) vienas pacientų interesus ginančių organizacijų atstovas, atrenkamas šio straipsnio 4 dalyje nustatyta tvarka;
b) vienas sveiką gyvenseną propaguojančių organizacijų atstovas, atrenkamas šio straipsnio 4 dalyje nustatyta tvarka;
>>> c) vienas vyresnio amžiaus žmonių ir asmenų su negalia interesus ginančių organizacijų atstovas, deleguojamas bendru Vyresnio amžiaus žmonių reikalų tarybos ir Asmens su negalia gerovės tarybos sutarimu. Jeigu šių organizacijų bendro sutarimo nėra, kiekviena jų sveikatos apsaugos ministrui teikia po vieną kandidatą į Privalomojo sveikatos draudimo tarybos narius, iš kurių Tarybos nuostatuose nustatyta tvarka atrenkamas vienas vyresnio amžiaus žmonių ir asmenų su negalia interesus ginančių organizacijų atstovas;
Papunkčio pakeitimai:
d) vienas Lietuvos jaunimo organizacijų tarybos deleguotas atstovas;
e) vienas Lietuvos profesinių sąjungų konfederacijos deleguotas atstovas.
>>> 4. Likus ne mažiau kaip 40 dienų iki Privalomojo sveikatos draudimo tarybos kadencijos pabaigos, sveikatos apsaugos ministras kreipiasi į šio straipsnio 3 dalies 1, 2 punktuose ir 3 punkto c, d, e papunkčiuose nurodytus subjektus dėl naujų narių delegavimo ir viešai paskelbia kvietimą teikti šio straipsnio 3 dalies 3 punkto a ir b papunkčiuose nurodytų organizacijų kandidatus į Privalomojo sveikatos draudimo tarybos narius, iš kurių Tarybos nuostatuose nustatyta tvarka atrenkamas vienas pacientų interesus ginančių ir vienas sveiką gyvenseną propaguojančių organizacijų atstovas.
5. Privalomojo sveikatos draudimo taryba sudaroma dvejų metų kadencijai. Privalomojo sveikatos draudimo tarybos nariu asmuo gali būti ne ilgiau kaip dvi kadencijas iš eil […]
6. Privalomojo sveikatos draudimo tarybos darbui vadovauja pirmininkas. Sveikatos apsaugos ministrui patvirtinus Privalomojo sveikatos draudimo tarybos sudėtį, ne vėliau  […]
7. Privalomojo sveikatos draudimo tarybos nariu gali būti tvirtinamas tik nepriekaištingos reputacijos, turintis aukštąjį universitetinį arba jam prilygintą išsilavinimą  […]
8. Privalomojo sveikatos draudimo tarybos nariais negali būti:
1) įstaigų, įmonių ir organizacijų, kurios verčiasi farmacine veikla, išskyrus asmens sveikatos priežiūros įstaigas, kuriose veikia ligoninės vaistinės, ortopedijos įmoni […]
2) asmenys, pagal pareigas susiję tarpusavyje tiesioginio pavaldumo santykiais.
9. Privalomojo sveikatos draudimo taryba gali turėti visuomeninių patarėjų. Jų skaičius, funkcijos, kompetencija ir skyrimo (atrankos) tvarka nustatyta Tarybos nuostatuos […]
10. Privalomojo sveikatos draudimo tarybos nariai ir visuomeniniai patarėjai privalo deklaruoti privačius interesus Lietuvos Respublikos viešųjų ir privačių interesų deri […]
11. Privalomojo sveikatos draudimo tarybos posėdžiai yra teisėti, jeigu juose dalyvauja ne mažiau kaip 1/2 Privalomojo sveikatos draudimo tarybos narių. Privalomojo sveik […]
12. Privalomojo sveikatos draudimo tarybos nario įgaliojimai nutrūksta, kai:
1) pasibaigia Privalomojo sveikatos draudimo tarybos kadencijos laikas ir sveikatos apsaugos ministras patvirtina naują Privalomojo sveikatos draudimo tarybos sudėtį;
2) jis miršta;
3) jis atsistatydina ir sveikatos apsaugos ministras Tarybos nuostatuose nustatyta tvarka išbraukia jį iš Privalomojo sveikatos draudimo tarybos;
4) jį atšaukia deleguojanti institucija ar organizacija ir sveikatos apsaugos ministras Tarybos nuostatuose nustatyta tvarka išbraukia jį iš Privalomojo sveikatos draudim […]
5) teismas pripažįsta jį neveiksniu;
6) jis neatitinka šio straipsnio 7, 8 ir 10 dalyse nustatytų reikalavimų ir sveikatos apsaugos ministras Tarybos nuostatuose nustatyta tvarka išbraukia jį iš Privalomojo  […]
>>> 13. Privalomojo sveikatos draudimo tarybos nario įgaliojimams nutrūkus šio straipsnio 12 dalies 2–6 punktuose nurodytais pagrindais, likusiam Privalomojo sveikatos draudimo tarybos kadencijos laikui į atsilaisvinusią vietą skiriamas naujas tarybos narys šio straipsnio 4 dalyje nustatyta tvarka.
14. Tarybos nuostatuose nustatyta tvarka Privalomojo sveikatos draudimo tarybos nario įgaliojimai stabdomi, jeigu jam įstatymų nustatyta tvarka yra pradėtas ikiteisminis  […]

### e1381b1b7461
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Privalomojo sveikatos draudimo taryba“, kuri paskutinį teisės aktą registre priėmė 2002-04-23
Register: „Privalomojo sveikatos draudimo taryba“ adopted 36 acts, the first 1999-02-11, the last 2002-04-23.
Adopted / register number of the citing law: Lietuvos Respublikos sveikatos draudimo įstatymas

### aa5549c205cf
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Privalomojo sveikatos draudimo taryba“, kuri paskutinį teisės aktą registre priėmė 2002-04-23
Register: „Privalomojo sveikatos draudimo taryba“ adopted 36 acts, the first 1999-02-11, the last 2002-04-23.
Adopted / register number of the citing law: Lietuvos Respublikos sveikatos draudimo įstatymas

### 19bec154e3be
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Privalomojo sveikatos draudimo taryba“, kuri paskutinį teisės aktą registre priėmė 2002-04-23
Register: „Privalomojo sveikatos draudimo taryba“ adopted 36 acts, the first 1999-02-11, the last 2002-04-23.
Adopted / register number of the citing law: Lietuvos Respublikos sveikatos draudimo įstatymas

### 68da1e368ad6
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Privalomojo sveikatos draudimo taryba“, kuri paskutinį teisės aktą registre priėmė 2002-04-23
Register: „Privalomojo sveikatos draudimo taryba“ adopted 36 acts, the first 1999-02-11, the last 2002-04-23.
Adopted / register number of the citing law: Lietuvos Respublikos sveikatos draudimo įstatymas

### 704eedc91710
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Privalomojo sveikatos draudimo taryba“, kuri paskutinį teisės aktą registre priėmė 2002-04-23
Register: „Privalomojo sveikatos draudimo taryba“ adopted 36 acts, the first 1999-02-11, the last 2002-04-23.
Adopted / register number of the citing law: Lietuvos Respublikos sveikatos draudimo įstatymas

### fb2607b93f63
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Privalomojo sveikatos draudimo taryba“, kuri paskutinį teisės aktą registre priėmė 2002-04-23
Register: „Privalomojo sveikatos draudimo taryba“ adopted 36 acts, the first 1999-02-11, the last 2002-04-23.
Adopted / register number of the citing law: Lietuvos Respublikos sveikatos draudimo įstatymas

### 675d96c08560
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Privalomojo sveikatos draudimo taryba“, kuri paskutinį teisės aktą registre priėmė 2002-04-23
Register: „Privalomojo sveikatos draudimo taryba“ adopted 36 acts, the first 1999-02-11, the last 2002-04-23.
Adopted / register number of the citing law: Lietuvos Respublikos sveikatos draudimo įstatymas

### 42961205f6b1
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Privalomojo sveikatos draudimo taryba“, kuri paskutinį teisės aktą registre priėmė 2002-04-23
Register: „Privalomojo sveikatos draudimo taryba“ adopted 36 acts, the first 1999-02-11, the last 2002-04-23.
Adopted / register number of the citing law: Lietuvos Respublikos sveikatos draudimo įstatymas

---

## Lietuvos Respublikos nekilnojamojo turto registro įstatymo įgyvendinimo įstatymas
Citing article, whole:
1 straipsnis. Apskričių viršininkų funkcijų, susijusių su Lietuvos Respublikos nekilnojamojo turto registro tvarkymu, perdavimas Nekilnojamojo turto registro tvarkytojui
>>> 1. Apskričių viršininkai iki 1998 m. sausio 1 d. Vyriausybės nustatyta tvarka perduoda Nekilnojamojo turto registro tvarkytojui su Valstybinio žemės kadastro duomenų registro tvarkymu susijusius įgaliojimus, patalpas ir kitus materialinius išteklius, turėtus bei naudotus šiai paskirčiai iki 1997 m. liepos 1 d., taip pat finansines lėšas, turėtas iki funkcijų perdavimo Nekilnojamojo turto registro tvarkytojui.
2. Apskričių viršininkų administracijų padaliniai iki 1998 m. sausio 1 d. nustatyta tvarka registruoja žemės sklypus, žemės sandorius ir tvarko Valstybinio žemės kadastro duomenų registrą.

### x6828198e503
Tool says: a time limit has passed.
Details: terminas 1997-07-01 ankstesnis už priėmimo datą 1997-10-16 | limit: 1997-07-01, adopted: 1997-10-16
Adopted / register number of the citing law: Lietuvos Respublikos nekilnojamojo turto registro įstatymo įgyvendinimo įstatymas

---

## LIETUVOS RESPUBLIKOS REGLAMENTUOJAMŲ PROFESINIŲ KVALIFIKACIJŲ PRIPAŽINIMO ĮSTATYMAS 2008 m. balandžio 3 d. Nr. X-1478 Vilnius
Citing article, whole:
29 straipsnis. Bendrosios praktikos slaugytojų rengimas
1. Į bendrosios praktikos slaugytojų studijas leidžiama priimti:
1) asmenis, turinčius bendrąjį dvylikos metų ugdymą, patvirtintą diplomu, pažymėjimu ar kitu valstybės kompetentingų institucijų ar įstaigų įrodymu arba pažymėjimu, patvirtinančiu, kad sėkmingai išlaikyti lygiaverčiai egzaminai, suteikiantys galimybę pradėti studijas universitete ar jam lygiaverte pripažintoje aukštojo mokslo institucijoje, arba
2) asmenis, turinčius bendrąjį, ne trumpesnį kaip dešimties metų ugdymą, patvirtintą diplomu, pažymėjimu ar kitu valstybės narės kompetentingų institucijų ar įstaigų išduotu įrodymu arba pažymėjimu, patvirtinančiu, kad sėkmingai išlaikyti lygiaverčiai egzaminai, suteikiantys galimybę pradėti mokytis profesinėje mokykloje, rengiančioje slaugytojus, arba pradėti mokytis pagal slaugos profesinio rengimo programą.
2. Bendrosios praktikos slaugytojų rengimas vykdomas pagal nuolatinę studijų formą ir pagal šio įstatymo 3 priedo 3.2.1 papunktyje nurodytą bendrosios praktikos slaugytojų studijų ar mokymo programą.
3. Bendrosios praktikos slaugytojų rengimą sudaro ne trumpesnės kaip trejų metų trukmės studijos, kurios papildomai gali būti išreikštos lygiaverčiais ECTS kreditais ir kurias sudaro ne mažiau kaip 4 600 valandų teorinio ir klinikinio rengimo. Teorinio rengimo trukmė turi sudaryti ne mažiau kaip vieną trečdalį, o klinikinio rengimo – ne mažiau kaip pusę šioje dalyje numatytos minimalios rengimo trukmės. Kompetentinga institucija gali taikyti dalines išimtis asmenims, įgijusiems dalį rengimo lygiaverčiuose kursuose. Lietuvos Respublikos sveikatos apsaugos ministerija ir Lietuvos Respublikos švietimo, mokslo ir sporto ministerija užtikrina, kad slaugytojus rengiančios mokymo įstaigos būtų atsakingos už teorinio ir klinikinio rengimo koordinavimą per visą studijų programos laiką.
4. Teorinio rengimo metu rengiami slaugytojai įgyja profesinių žinių, įgūdžių ir kompetencijų, kurių reikalaujama pagal šio straipsnio 6 ir 7 dalis. Rengimą vykdo slaugos dėstytojai ir kiti kompetentingi asmenys universitetuose, aukštojo mokslo institucijose, pripažintose lygiavertėmis universitetams, arba profesinėse mokyklose, rengiančiose slaugytojus, ar pagal slaugos profesinio rengimo programas.
5. Klinikinio rengimo metu rengiami slaugytojai kaip komandos nariai, turintys tiesioginių kontaktų su sveikais arba sergančiais asmenimis ir (arba) bendruomene, kurie, remdamiesi įgytomis žiniomis, įgūdžiais ir kompetencijomis, mokosi organizuoti, atlikti ir vertinti reikiamą visavertį slaugymą. Rengiami slaugytojai išmoksta ne tik dirbti komandoje, bet ir vadovauti jai, organizuoti visą slaugos procesą, įskaitant sveikatos priežiūros mokymą asmenims ir mažoms grupėms sveikatos priežiūros institucijoje arba bendruomenėje. Šis rengimas vyksta ligoninėse ir kitose sveikatos priežiūros institucijose bei bendruomenėje, bendradarbiaujant su kitais kvalifikuotais slaugytojais ir jiems padedant, o atsakingi už jį yra slaugos dėstytojai. Prie rengimo gali prisidėti ir kitas kvalifikuotas personalas. Rengiami slaugytojai dalyvauja atitinkamo padalinio jų rengimo kryptį atitinkančioje veikloje ir taip išmoksta prisiimti atsakomybę, susijusią su slaugos praktika.
6. Asmuo, baigęs bendrosios praktikos slaugytojų rengimą, privalo turėti tokių žinių ir įgūdžių:
1) išsamių mokslų, kuriais grindžiama bendroji slauga, žinių ir pakankamą supratimą apie sveiko ir sergančio žmogaus sandarą, fiziologines funkcijas ir elgseną, taip pat ryšį tarp asmens sveikatos būklės ir fizinės bei socialinės aplinkos;
2) žinių apie bendrosios praktikos slaugytojo profesijos pobūdį bei etiką ir bendruosius sveikatos priežiūros bei slaugos principus;
3) pakankamą klinikinę patirtį (parenkamą pagal jos mokomąją vertę ir įgyjamą prižiūrint kvalifikuotam slaugos personalui tose mokymo bazėse, kuriose kvalifikuoto personalo skaičius ir įranga atitinka paciento slaugymo reikalavimus);
4) gebėjimą dalyvauti praktiškai rengiant sveikatos priežiūros personalą ir darbo su tokiu personalu patirtį;
5) darbo su kitais sveikatos priežiūros sektoriaus darbuotojais patirtį;
6) gebėjimą teikti individualizuotą slaugą ir įgalinti pacientus, jų giminaičius ir kitus susijusius asmenis veiksmingai užsiimti savirūpa ir taikyti sveikos gyvensenos principus;
7) gebėjimą plėtoti veiksmingą lyderystės metodą, taip pat sprendimų priėmimo įgūdžių;
8) žinių apie technines inovacijas, susijusias su sveikatos priežiūra ir slaugos metodais.
7. Pateikiamas bendrosios praktikos slaugytojo formalios kvalifikacijos įrodymas patvirtina, kad specialistas, nesvarbu, ar jo rengimas vyko universitetuose, ar aukštojo mokslo institucijose, pripažintose lygiavertėse universitetams, ar profesinėse mokyklose, rengiančiose slaugytojus, arba pagal slaugos profesinio rengimo programas, turi turėti bent šias kompetencijas:
1) naudodamasis turimomis teorinėmis ir klinikinėmis žiniomis, savarankiškai nustatyti reikiamą slaugą ir planuoti, organizuoti ir vykdyti pacientų slaugą bei, remdamasis žiniomis ir įgūdžiais, įgytais pagal šio straipsnio 6 dalies 1, 2 ir 3 punktus, gerinti savo profesinę praktiką;
2) naudodamasis žiniomis ir įgūdžiais, įgytais pagal šio straipsnio 6 dalies 4 ir 5 punktus, efektyviai dirbti kartu su sveikatos priežiūros ir kitais specialistais, įskaitant dalyvavimą praktiniame sveikatos priežiūros specialistų rengime;
3) naudodamasis žiniomis ir įgūdžiais, įgytais pagal šio straipsnio 6 dalies 1 ir 2 punktus, skatinti asmenų, šeimų ir asmenų grupių sveiką gyvenseną ir rūpinimąsi savo sveikata;
4) mokėti savarankiškai gaivinti žmogų ir teikti pirmąją medicinos pagalbą gyvybei pavojingų būklių atvejais;
5) savarankiškai pagal kompetenciją teikti patarimus, nurodymus ir pagalbą asmenims, kuriems reikalingas slaugymas, ir mokyti juos prižiūrinčius asmenis;
6) savarankiškai užtikrinti slaugos kokybę ir gebėti ją įvertinti;
7) visapusiškai bendrauti profesiniais klausimais ir bendradarbiauti su sveikatos priežiūros specialistais;
8) gebėti analizuoti teikiamo slaugymo kokybę, siekdamas gerinti savo kaip bendrosios praktikos slaugytojo profesinę praktiką.

### x6189412c72c
Tool says: a time limit has passed.
Details: terminas 2004-05-01 ankstesnis už priėmimo datą 2008-04-03 | limit: 2004-05-01, adopted: 2008-04-03
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS REGLAMENTUOJAMŲ PROFESINIŲ KVALIFIKACIJŲ PRIPAŽINIMO ĮSTATYMAS 2008 m. balandžio 3 d. Nr. X-1478 Vilnius

### xe96e5639216
Tool says: a time limit has passed.
Details: terminas 2004-05-01 ankstesnis už priėmimo datą 2008-04-03 | limit: 2004-05-01, adopted: 2008-04-03
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS REGLAMENTUOJAMŲ PROFESINIŲ KVALIFIKACIJŲ PRIPAŽINIMO ĮSTATYMAS 2008 m. balandžio 3 d. Nr. X-1478 Vilnius

### x1d10d653c26
Tool says: a time limit has passed.
Details: terminas 2007-01-01 ankstesnis už priėmimo datą 2008-04-03 | limit: 2007-01-01, adopted: 2008-04-03
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS REGLAMENTUOJAMŲ PROFESINIŲ KVALIFIKACIJŲ PRIPAŽINIMO ĮSTATYMAS 2008 m. balandžio 3 d. Nr. X-1478 Vilnius

---

## Civilinio proceso kodeksas
Citing article, whole:
268 straipsnis. Sprendimo priėmimo ir paskelbimo tvarka ir sprendimo išdėstymas
1. Sprendimas priimamas tuoj pat po bylos išnagrinėjimo, išskyrus šio Kodekso numatytus atvejus.
2. Sprendimą teisėjas priima vienas (kai bylą nagrinėja vienas teisėjas) arba teisėjų balsų dauguma. Sprendimas išdėstomas raštu ir jį pasirašo visi nagrinėję bylą teisėjai.
3. Priimamame sprendime turi būti visos šio Kodekso 270 straipsnio 1 dalyje nurodytos sprendimo dalys.
4. Sprendimo forma ir turinys turi atitikti šio Kodekso 270 straipsnyje nustatytus reikalavimus.
5. Kai atsakovas ieškinį pripažįsta visiškai ar iš dalies, teisėjas gali surašyti sutrumpintus motyvus. Kai ieškinys yra pripažįstamas tik iš dalies, sutrumpinti motyvai gali būti surašomi tik dėl tų reikalavimų, kuriuos atsakovas pripažįsta. Surašant sutrumpintus motyvus, nenurodomi argumentai, dėl kurių teismas atmeta kuriuos nors įrodymus.
6. Sprendimas paskelbiamas perskaitant jo įžanginę ir rezoliucinę dalis. Teismas kiekvienoje byloje savo nuožiūra nusprendžia, kurios sprendimo dalys, be įžanginės ir rezoliucinės, turi būti paskelbiamos perskaitant. Teismas neskelbia fizinio asmens kodo, paprastai neskelbia gyvenamosios ar buvimo vietos adreso, duomenų apie asmens tapatybę patvirtinantį dokumentą, telefono numerio, elektroninio pašto adreso ir kitų kontaktinių duomenų, gimimo datos ir vietos, šeiminės padėties, darbovietės ir einamų pareigų, transporto priemonės valstybinio numerio, kredito įstaigos sąskaitos numerio, unikalaus nekilnojamojo ar kito registruotino turto numerio, šio turto buvimo vietos tikslaus adreso, duomenų, sudarančių bylos medžiagą, teismo pripažintą nevieša, taip pat specialių kategorijų asmens duomenų.
7. Sprendimą paskelbia bylą nagrinėjęs vienas teisėjas arba bet kuris iš kolegijos teisėjų. Skelbiant sprendimą teismo posėdžių salėje, kiti teisėjų kolegijos teisėjai gali nedalyvauti. Visi esantieji teismo posėdžių salėje sprendimą išklauso stovėdami, išskyrus šio Kodekso 236 straipsnio 2 dalyje numatytus atvejus.
8. Paskelbęs sprendimą arba nutartį nutraukti bylą ar palikti ieškinį nenagrinėtą, teisėjas išaiškina sprendimo ar nutarties turinį, jų apskundimo tvarką ir terminą. Kartu paskelbiama, nuo kada dalyvavę byloje asmenys gali susipažinti su teismo posėdžio protokolu.
9. Teisėjas, turėjęs kitą nuomonę dėl sprendimo, turi teisę raštu išdėstyti atskirąją nuomonę. Teisėjo atskiroji nuomonė skelbiant sprendimą neskaitoma. Atskiroji nuomonė pridedama prie bylos. Kad tokia nuomonė yra, tik pranešama.
10. Ištaisymai sprendimo tekste turi būti teisėjų aptarti ir pasirašyti.
>>> 11. Kai sprendimo priėmimas ir paskelbimas buvo atidėtas šio Kodekso [[269 straipsnyje]] nustatyta tvarka ir nė vienas iš dalyvaujančių byloje asmenų neatvyko į teismo sprendimo paskelbimą, sprendimo paskelbimui yra prilyginamas bylą išnagrinėjusio teisėjo (teisėjų kolegijos narių) pasirašyto sprendimo pateikimas teismo, o kai teismas sudarytas iš teismo rūmų, – teismo rūmų, į kuriuos paskirti teisėjai ar teisėjas išnagrinėjo bylą, raštinei teismo nurodytą sprendimo paskelbimo dieną. Šio sprendimo patvirtintos kopijos per tris darbo dienas nuo teismo nurodytos sprendimo paskelbimo dienos išsiunčiamos dalyvaujantiems byloje asmenims.
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2006-09-21, Žin., 2006, Nr. 102-3957 (2006-09-26)

### 32f965cf7a0f
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 268 str. 11 d. siunčia į 269 str., o 269 str. 1 d. ( civilinio proceso kodekso patvirtinimo, įsigalioj) siunčia atgal į 268 str.
Reference: „269 straipsnyje“ at 268 str. 11 d.
The other provision (269 str. 1 d.): Sprendimui priimti ir paskelbti taikomi šio Kodekso 268 straipsnyje nustatyti reikalavimai.
Adopted / register number of the citing law: Lietuvos Respublikos civilinio proceso kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Civilinio proceso kodeksas

---

## Lietuvos Respublikos Konstitucinio Teismo įstatymas
Citing article, whole:
17 straipsnis. Konstitucinio Teismo veiklos teisėtumas ir nepriklausomumas
¶1 Konstitucinis Teismas, taip pat jo teisėjai, eidami savo pareigas, yra nepriklausomi nuo jokios valstybės institucijos, asmens ar organizacijos ir vadovaujasi tik Lietuvos Respublikos Konstitucija.
¶2 Konstitucinis Teismas klauso tik Lietuvos Respublikos Konstitucijos ir jai neprieštaraujančių įstatymų.
¶3 Valstybės valdžios ir valdymo institucijų, Seimo narių ir kitų pareigūnų, politinių partijų, politinių ir visuomeninių organizacijų ar piliečių kišimasis į teisėjo ar Konstitucinio Teismo veiklą draudžiamas ir užtraukia įstatymų numatytą atsakomybę.
>>> ¶4 Apie bandymus daryti poveikį Konstituciniam Teismui, atskiriems jo teisėjams Konstitucinio Teismo pirmininkas ar teisėjas privalo nedelsdamas pranešti Seimui, paskelbti per visuomenės informavimo priemones.
¶5 Mitingai, piketai bei kitokie veiksmai arčiau negu 75 metrai iki Konstitucinio Teismo pastato, taip pat Teisme, jei jais siekiama paveikti teisėją arba Teismą, yra kišimasis į teisėjo arba Teismo veiklą.
¶6 Nr.I-318, 93.12.02, Žin.,1993, Nr. 68-1277

### a19ceefa6587
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos Konstitucinio Teismo įstatymas

---

## Lietuvos Respublikos sveikatos draudimo įstatymas
Citing article, whole:
4 straipsnis. Privalomojo sveikatos draudimo sistemos valstybinio valdymo subjektai
1. Valstybės politiką privalomojo sveikatos draudimo srityje formuoja ir jos įgyvendinimą organizuoja, koordinuoja bei kontroliuoja Sveikatos apsaugos ministerija.
2. Privalomąjį sveikatos draudimą vykdo:
>>> 1) Privalomojo sveikatos draudimo taryba;
2) Valstybinė ligonių kasa prie Sveikatos apsaugos ministerijos (toliau – Valstybinė ligonių kasa).
3. Privalomojo sveikatos draudimo sistemos valstybinio valdymo subjektų veiklą nustato šis Įstatymas ir kiti teisės aktai.

### 0c73d184f208
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Privalomojo sveikatos draudimo taryba“, kuri paskutinį teisės aktą registre priėmė 2002-04-23
Register: „Privalomojo sveikatos draudimo taryba“ adopted 36 acts, the first 1999-02-11, the last 2002-04-23.
Adopted / register number of the citing law: Lietuvos Respublikos sveikatos draudimo įstatymas

---

## Lietuvos Respublikos planuojamos ūkinės veiklos poveikio aplinkai vertinimo įstatymas
Citing article, whole:
5 straipsnis. Atrankos dėl poveikio aplinkai vertinimo ir poveikio aplinkai vertinimo procesų dalyviai
1. Atrankos dėl poveikio aplinkai vertinimo ir poveikio aplinkai vertinimo procesų dalyviai yra:
1) atsakingoji institucija;
2) poveikio aplinkai vertinimo subjektai:
a) savivaldybės, kurios teritorijoje planuojama ūkinė veikla, meras ar jo įgaliotas savivaldybės administracijos direktorius;
Papunkčio pakeitimai:
b) sveikatos apsaugos ministro įgaliotos institucijos;
c) vidaus reikalų ministro įgaliotos institucijos, atsakingos už gaisrinę ir civilinę saugą;
d) kultūros ministro įgaliotos institucijos, atsakingos už kultūros vertybių apsaugą;
e) aplinkos ministro įgaliotos saugomų teritorijų institucijos, kai planuojamos ūkinės veiklos įgyvendinimas gali daryti poveikį valstybės saugomoms teritorijoms, įskaitant Europos ekologinio tinklo „Natura 2000“ teritorijas; Vyriausybės tvirtinamame Lietuvos Respublikos teritorijos bendrajame plane apibrėžtoms ypač saugomo kraštovaizdžio teritorijoms ir ypač raiškiems kraštovaizdžio kompleksams; saugomų rūšių radavietėms ar augavietėms;
f) Valstybinė atominės energetikos saugos inspekcija, kai planuojama ūkinė veikla susijusi su branduolinės energetikos objektais;
>>> g) kitos valstybės institucijos, įtrauktos į poveikio aplinkai vertinimo procesą šio straipsnio [[2 dalyje]] nustatyta tvarka;
h) šio punkto a papunktyje nenurodytas (-i) savivaldybės (-ių) meras (-ai) ar jo (jų) įgaliotas (-i) savivaldybės administracijos direktorius (-iai), įtrauktas (-i) į poveikio aplinkai vertinimo procesą šio straipsnio 2 dalyje nustatyta tvarka;
Papunkčio pakeitimai:
3) planuojamos ūkinės veiklos organizatorius;
4) planuojamos ūkinės veiklos organizatoriaus įgaliotas poveikio aplinkai vertinimo dokumentų rengėjas;
5) suinteresuota visuomenė;
6) Vyriausybės įgaliota institucija, aplinkos ministro nustatyta tvarka koordinuojanti tarpvalstybinio poveikio aplinkai vertinimo procesą, kai atliekamas tarpvalstybinio poveikio aplinkai vertinimas.
2. Poveikio aplinkai vertinimo subjektais gali būti šio straipsnio 1 dalies 2 punkto g ir h papunkčiuose nurodytos institucijos, jeigu atsakingoji institucija poveikio aplinkai vertinimo dokumentų nagrinėjimo metu, atsižvelgdama į planuojamos ūkinės veiklos pobūdį, mastą, vietos ir aplinkos ypatumus, aplinkos ministro nustatyta tvarka pakviečia jas dalyvauti poveikio aplinkai vertinimo procese. Tokiais atvejais atsakingoji institucija raštu praneša planuojamos ūkinės veiklos organizatoriui ir poveikio aplinkai vertinimo dokumentų rengėjui, kokios šio straipsnio 1 dalies 2 punkto g ir h papunkčiuose nurodytos institucijos dalyvauja poveikio aplinkai vertinimo procese.
3. Poveikio aplinkai vertinimo dokumentų rengėjas turi atitikti šiuos reikalavimus:
1) fizinis asmuo:
a) būti nepriekaištingos reputacijos. Nepriekaištingos reputacijos asmeniu nelaikomas fizinis asmuo, kuris yra įstatymų nustatyta tvarka pripažintas kaltu dėl korupcinio pobūdžio nusikaltimo, kaip jis apibrėžtas Lietuvos Respublikos korupcijos prevencijos įstatyme, padarymo ir turi neišnykusį ar nepanaikintą teistumą arba nepasibaigusį laidavimo terminą ir (ar) per pastaruosius 5 metus Lietuvos Respublikos administracinių nusižengimų kodekso nustatyta tvarka buvo baustas už neteisingos informacijos, reikalingos atrankai dėl planuojamos ūkinės veiklos poveikio aplinkai vertinimo atlikti arba poveikio aplinkai vertinimo programai patvirtinti, arba sprendimui dėl planuojamos ūkinės veiklos priimti, pateikimą;
b) turėti aukštąjį išsilavinimą srities, kuri atitinka rengiamų poveikio aplinkai vertinimo dokumentų ar jų dalių specifiką;
c) turėti ne mažesnę kaip vienų metų darbo patirtį srityje, kuri atitinka rengiamų poveikio aplinkai vertinimo dokumentų ar jų dalių specifiką;
2) juridinis asmuo:
a) būti nepriekaištingos reputacijos. Nepriekaištingos reputacijos asmeniu nelaikomas juridinis asmuo, kuris per pastaruosius 5 metus Aplinkos apsaugos įstatymo nustatyta tvarka buvo baustas už neteisingos informacijos, reikalingos atrankai dėl planuojamos ūkinės veiklos poveikio aplinkai vertinimo atlikti arba poveikio aplinkai vertinimo programai patvirtinti, arba sprendimui dėl planuojamos ūkinės veiklos priimti, pateikimą; ir (ar) juridinis asmuo, kurio vadovas ir (ar) specialistai nelaikomi nepriekaištingos reputacijos vadovaujantis šios dalies 1 punkto a papunkčiu kaip fiziniai asmenys;
b) turėti specialistų, įgijusių aukštąjį išsilavinimą srities, kuri atitinka rengiamų poveikio aplinkai vertinimo dokumentų ar jų dalių specifiką;
c) turėti specialistų, turinčių ne mažesnę kaip vienų metų darbo patirtį srityje, kuri atitinka rengiamų poveikio aplinkai vertinimo dokumentų ar jų dalių specifiką.

### 15937cf8276e
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 5 str. 1 d. 2 p. siunčia į 5 str. 2 d., o 5 str. 2 d. ( planuojamos ūkinės veiklos poveikio aplinkai vert) siunčia atgal į 5 str. 1 d. 2 p.
Reference: „2 dalyje“ at 5 str. 1 d. 2 p.
The other provision (5 str. 2 d.): Poveikio aplinkai vertinimo subjektais gali būti šio straipsnio 1 dalies 2 punkto g ir h papunkčiuose nurodytos institucijos, jeigu atsakingoji institucija poveikio aplinkai vertinimo dokumentų nagrinėjimo metu, atsižvelgdama į planuojamos ūkinės veiklos pobūdį, mastą, vietos ir aplinkos ypatumus, aplinkos ministro nustatyta tvarka pakviečia jas dalyvauti poveikio aplinkai vertinimo procese.
Adopted / register number of the citing law: Lietuvos Respublikos planuojamos ūkinės veiklos poveikio aplinkai vertinimo įstatymas

---

## Lietuvos Respublikos socialinio draudimo pensijų įstatymas
Citing article, whole:
35 straipsnis. Teisė gauti našlių ir našlaičių pensiją
1. Teisę gauti našlių ir našlaičių pensiją turi šio įstatymo 36 ir 38 straipsniuose nurodyti mirusio (paskelbto mirusiu) asmens sutuoktinis ir vaikai (įvaikiai), jeigu asmuo mirties (paskelbimo mirusiu) dieną atitiko šias sąlygas:
1) buvo įgijęs teisę gauti negalios, netekto darbingumo, invalidumo ar senatvės pensiją (atsižvelgiant į mirusio (paskelbto mirusiu) asmens amžių) arba gavo vieną iš šių pensijų;
2) minimalųjį stažą atitinkamos rūšies pensijai gauti miręs (paskelbtas mirusiu) asmuo įgijo dirbdamas Lietuvos, Europos Sąjungos ar Europos ekonominės erdvės susitarimą pasirašiusių valstybių narių įmonėse, įstaigose ar organizacijose (išskyrus asmenis, iki mirties (paskelbimo mirusiu) dienos gavusius negalios, netekto darbingumo, invalidumo ar senatvės pensiją, paskirtą ir (ar) mokėtą pagal Pensijų įstatymą ar pagal pensijų įstatymus, galiojusius Lietuvos Respublikoje iki 1994 m. gruodžio 31 d., bei reabilituotus politinius kalinius ir tremtinius, kurie dalį stažo įgijo kalinimo metu ar tremtyje ir kuriems sąlyga įgyti minimalųjį stažą dirbant Lietuvos, Europos Sąjungos ar Europos ekonominės erdvės susitarimą pasirašiusių valstybių narių įmonėse, įstaigose ar organizacijose netaikoma).
>>> 2. Šio straipsnio 1 dalyje nustatytos sąlygos, skiriant našlių pensiją šio įstatymo 36 straipsnyje nurodytam mirusio asmens sutuoktiniui, netaikomos, jeigu asmuo mirė iki 1991 m. birželio 1 d.
3. Našlių ir našlaičių pensija neskiriama, o paskirtosios mokėjimas nutraukiamas asmenims, teismo nuosprendžiu pripažintiems kaltais už tyčinį asmens, už kurį ši pensija skiriama ir mokama, gyvybės atėmimą.
4. Šio įstatymo nustatyta tvarka našlių ar našlaičių pensija skiriama asmenims, gyvenantiems valstybėse, kuriose jiems netaikomos Lietuvos Respublikos tarptautinių sutarčių ar Europos Sąjungos socialinės apsaugos sistemų koordinavimo reglamentų nuostatos dėl pensijų mokėjimo, taip pat mirus asmeniui (asmenį paskelbus mirusiu), nurodytam šio įstatymo 3 straipsnio 1 dalies 4 punkte, jeigu mirusysis (paskelbtas mirusiu) buvo įgijęs ne mažesnį kaip minimalųjį stažą atitinkamos rūšies pensijai gauti (atsižvelgiant į asmens amžių mirties (paskelbimo mirusiu) dieną) dirbdamas Lietuvos įmonėse arba buvo reabilituotas politinis kalinys ar tremtinys, dalį stažo įgijęs kalinimo metu ar tremtyje.

### x7e5635bbebb
Tool says: a time limit has passed.
Details: terminas 1991-06-01 ankstesnis už priėmimo datą 1994-07-18 | limit: 1991-06-01, adopted: 1994-07-18
Adopted / register number of the citing law: Lietuvos Respublikos socialinio draudimo pensijų įstatymas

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
7) Lietuvos SSR NKVD struktūrai priklausiusi Valstybės saugumo valdyba, veikusi nuo 1940 m. rugsėjo 3 d. iki 1941 m. balandžio 1 d.;
8) Lietuvos SSR valstybės saugumo liaudies komisariatas, veikęs nuo 1943 m. balandžio 14 d. iki 1946 m. kovo 15 d.;
9) Lietuvos SSR valstybės saugumo ministerija, veikusi nuo 1946 m. kovo mėn. iki 1953 m. balandžio mėn.;
10) Lietuvos SSR vidaus reikalų ministerija, veikusi nuo 1953 m. balandžio mėn. iki 1954 m. balandžio mėn.;
11) Valstybės saugumo komitetas prie Lietuvos SSR Ministrų Tarybos, veikęs nuo 1954 m. balandžio 1 d. iki 1978 m. rugsėjo 14 d.;
12) Lietuvos SSR valstybės saugumo komitetas, veikęs nuo 1978 m. rugsėjo 14 d. iki 1991 m. spalio 1 d.;
13) SSRS NKVD GUGB 4 skyrius, veikęs nuo 1938 m. rugsėjo 29 d. iki 1941 m. vasario 8 d.;
14) SSRS liaudies gynybos komisariato (NKO) 3 valdyba, Karinio jūrų laivyno liaudies komisariato (NKVMF) 3 valdyba ir SSRS NKVD 3 skyrius, veikę nuo 1941 m. vasario 8 d. iki 1941 m. liepos 17 d.;
15) SSRS NKVD Ypatingųjų skyrių valdyba, veikusi nuo 1941 m. liepos 17 d. iki 1943 m. balandžio 19 d.;
16) SSRS NKO Vyriausioji kontržvalgybos valdyba „Smerš“, SSRS NKVMF Kontržvalgybos valdyba „Smerš“ ir SSRS NKVD Kontržvalgybos skyrius „Smerš“, veikę nuo 1943 m. balandžio 19 d. iki 1946 m. gegužės 4 d.;
17) SSRS MGB 3 vyriausioji valdyba ir SSRS MVD Kontržvalgybos skyrius, veikę nuo 1946 m. gegužės 4 d. iki 1953 m. kovo 14 d.;
>>> 18) SSRS MVD 3 valdyba, veikusi nuo 1953 m. kovo 14 d. iki 1954 m. kovo 18 d.;
19) Informacijos komitetas prie SSRS Ministrų Tarybos, veikęs nuo 1947 m. kovo mėn. iki 1952 m. sausio mėn.;
20) Vyriausioji žvalgybos valdyba prie Sovietų armijos generalinio štabo (GRU), veikusi nuo 1918 m. spalio mėn.

### x2aa50e2409d
Tool says: a time limit has passed.
Details: terminas 1954-03-18 ankstesnis už priėmimo datą 1999-11-23 | limit: 1954-03-18, adopted: 1999-11-23
Adopted / register number of the citing law: Lietuvos Respublikos asmenų, slapta bendradarbiavusių su buvusios SSRS specialiosiomis tarnybomis, registracijos, prisipažinimo, įskaitos ir prisipažinusiųjų apsaugos įstatymas

---

## LIETUVOS RESPUBLIKOS SPECIALIŲJŲ ŽEMĖS NAUDOJIMO SĄLYGŲ ĮSTATYMO NR. XIII-2166 7, 8, 51, 53, 140, 141 STRAIPSNIŲ, 2 IR 4 PRIEDŲ PAKEITIMO IR 142 STRAIPSNIO PRIP
Citing article, long: the part in question whole, the rest shortened:
6 straipsnis. 141 straipsnio pakeitimas
Pakeisti 141 straipsnį ir jį išdėstyti taip:
„141 straipsnis. Įstatymo taikymas
1. Jeigu iki šio įstatymo įsigaliojimo dienos Nekilnojamojo turto registre įregistruotam žemės sklypui (jo daliai), patenkančiam (-iai) į šio įstatymo V skyriuje nurodyta […]
2. Iki šio įstatymo įsigaliojimo dienos pradėti rengti teritorijų planavimo dokumentai, žemės valdos projektai, statinių ir kitos veiklos projektai turi atitikti šio įsta […]
>>> 3. Jeigu iki šio įstatymo įsigaliojimo dienos ūkinei ir (ar) kitokiai veiklai, dėl kurios turėjo būti nustatytos šiame įstatyme nurodytos teritorijos, statybą leidžiantys dokumentai išduoti, projektai, kuriems įstatymų nustatytais atvejais tokie dokumentai neišduodami, suderinti ir ši veikla vykdoma, bet šiame įstatyme nurodytos teritorijos nenustatytos ir neįrašytos į Nekilnojamojo turto kadastrą ir Nekilnojamojo turto registrą, jas nustato Vyriausybė ar Vyriausybės įgaliota institucija Vyriausybės ar Vyriausybės įgaliotos institucijos nustatyta tvarka tvirtinamuose planuose, žemėlapiuose ir (ar) schemose. Šioms teritorijoms nustatyti žemės savininko, valstybinės ar savivaldybės žemės patikėtinio sutikimas neprivalomas. Šioje dalyje nurodytos teritorijos nustatomos ir šio įstatymo (įstatymo redakcija iki 2022 m. gruodžio 31 d.) 8 straipsnio 1 dalyje ir 9 straipsnio 2 dalyje nurodyti pranešimai ir prašymai pateikiami iki 2022 m. gruodžio 31 d. šio įstatymo (įstatymo redakcija iki 2022 m. gruodžio 31 d.) 8 straipsnio 3 dalies 6 punkte nustatyta tvarka arba, pateikus šio įstatymo (įstatymo redakcija iki 2022 m. gruodžio 31 d.) 8 straipsnio 1 dalyje nurodytą pranešimą iki 2022 m. gruodžio 31 d., gali būti pateikiami šio įstatymo 9 straipsnio 1 dalyje nurodyti prašymai. Jeigu šioje dalyje nurodytos teritorijos buvo nustatytos, bet nebuvo įrašytos į Nekilnojamojo turto kadastrą ir Nekilnojamojo turto registrą iki 2022 m. gruodžio 31 d. ir (ar) nustatomos po 2022 m. gruodžio 31 d., šio įstatymo 9 straipsnio 1 dalyje nurodyti prašymai pateikiami arba šioms teritorijoms įregistruoti reikalingi duomenys perduodami iki 2026 m. gruodžio 31 d. Pranešimus ir prašymus Nekilnojamojo turto kadastro ir Nekilnojamojo turto registro tvarkytojui pateikia asmuo, suinteresuotas ūkinės ir (ar) kitokios veiklos, dėl kurios turi būti nustatytos šiame įstatyme nurodytos teritorijos, vykdymu, o kai tokio nėra, – įstatymų ar atitinkamos srities ministro (pagal jam pavestas valdymo sritis) įgaliota institucija. Žemės savininkas, valstybinės ar savivaldybės žemės patikėtinis, taip pat fizinis ar juridinis asmuo arba kita organizacija ar jų padaliniai, naudojantys žemę pagal Nekilnojamojo turto registre įregistruotą sutartį, ir (ar) nustatytoje šiame įstatyme nurodytoje teritorijoje esančių Nekilnojamojo turto registre įregistruotų nekilnojamųjų daiktų savininkai ar patikėtiniai apie nustatytas šioje dalyje nurodytas teritorijas ir jose taikomas specialiąsias žemės naudojimo sąlygas, o asmenys, turintys teisę į kompensacijas, apie teisę kreiptis į konkretų subjektą dėl šios kompensacijos sumokėjimo informuojami šio įstatymo 11 straipsnyje nustatyta tvarka. Šioje dalyje nurodytais atvejais žemės sklypo savininkui, valstybinės ar savivaldybės žemės sklypo patikėtiniui išmokamos kompensacijos, kurių dydis apskaičiuojamas pagal žemės sklypo vidutinę rinkos vertę, nustatytą Vyriausybės nustatyta tvarka taikant masinį turto vertinimą. Šios kompensacijos nemokamos, kai dėl tų pačių ar skirtingų apribojimų taikymo buvo atlyginta, jeigu teritorija (jos dalis), dėl kurios nustatymo atsiradusių apribojimų taikymo buvo atlyginta, sutampa su naujai nustatyta šiame įstatyme nurodyta teritorija (jos dalimi), kai šiame įstatyme nurodyta teritorija nustatoma tik dėl šio žemės savininko naudai vykdomos veiklos, kitais įstatymų numatytais atvejais. Šios dalies nuostatos netaikomos nustatant sanitarinės apsaugos zonas.
>>> 4. Kai sanitarinės apsaugos zona į Nekilnojamojo turto kadastrą ir Nekilnojamojo turto registrą buvo įrašyta šio įstatymo (įstatymo redakcija iki 2022 m. gruodžio 31 d.) 9 straipsnio 3 dalyje nustatytais pagrindais (ar tais pačiais pagrindais pagal teisinį reguliavimą, galiojusį iki Specialiųjų žemės naudojimo sąlygų įstatymo įsigaliojimo dienos), bet šio įstatymo 9 straipsnio 1 dalyje nurodytas prašymas arba šiai teritorijai įregistruoti reikalingi duomenys nepateikti Nekilnojamojo turto registro tvarkytojui, asmuo, suinteresuotas ūkinės ir (ar) kitokios veiklos, dėl kurios turi būti nustatyta sanitarinės apsaugos zona, vykdymu, šioje dalyje nurodytu atveju nustato šią sanitarinės apsaugos zoną poveikio visuomenės sveikatai vertinimo dokumente ir Nekilnojamojo turto registro tvarkytojui pateikia šioje dalyje nurodytus prašymus arba sanitarinės apsaugos zonai įregistruoti reikalingus duomenis. Jeigu poveikio visuomenės sveikatai vertinimo dokumente nustatyta sanitarinės apsaugos zona, palyginti su įrašytąja į Nekilnojamojo turto kadastrą ir Nekilnojamojo turto registrą, sumažėja, asmuo, suinteresuotas ūkinės ir (ar) kitokios veiklos, dėl kurios turi būti nustatyta sanitarinės apsaugos zona, vykdymu, per 3 darbo dienas nuo įgaliotos institucijos sprendimo pritarti šioje dalyje nurodytam poveikio visuomenės sveikatai vertinimo dokumentui priėmimo dienos apie nustatytą sumažėjusią sanitarinės apsaugos zoną šio įstatymo 11 straipsnio 2–4 dalyse nustatyta tvarka informuoja į šią teritoriją nebepatenkančios žemės savininkus, valstybinės ar savivaldybės žemės patikėtinius, taip pat fizinius ar juridinius asmenis arba kitas organizacijas ar jų padalinius, naudojančius žemę pagal Nekilnojamojo turto registre įregistruotą sutartį, ir (ar) nustatytoje sanitarinės apsaugos zonoje esančių Nekilnojamojo turto registre įregistruotų nekilnojamųjų daiktų savininkus ar patikėtinius. Prašymas įgaliotai institucijai priimti sprendimą dėl šioje dalyje nurodyto poveikio visuomenės sveikatai vertinimo dokumento pateikiamas iki 2024 m. gruodžio 31 d., o šio įstatymo 9 straipsnio 1 dalyje nurodyti prašymai arba šioms teritorijoms įregistruoti reikalingi duomenys Nekilnojamojo turto registro tvarkytojui pateikiami iki 2025 m. gruodžio 1 d. Šioje dalyje nurodytoms sanitarinės apsaugos zonoms nustatyti žemės savininko, valstybinės ar savivaldybės žemės patikėtinio sutikimas neprivalomas ir kompensacijos dėl specialiųjų žemės naudojimo sąlygų taikymo šiose teritorijose nemokamos, išskyrus atvejus, kai žemės sklypo ar valstybinės žemės dalis, patenkanti į poveikio visuomenės sveikatai vertinimo dokumentuose nustatytą sanitarinės apsaugos zoną, padidėja (šiais atvejais padidėjusioje, palyginti su įrašytąja į Nekilnojamojo turto kadastrą ir Nekilnojamojo turto registrą, sanitarinės apsaugos zonos dalyje taikomos šio įstatymo 53 straipsnio 1 dalyje nustatytos specialiosios žemės naudojimo sąlygos).
>>> 5. Kai sanitarinės apsaugos zona turėjo būti įrašyta į Nekilnojamojo turto kadastrą ir Nekilnojamojo turto registrą šio įstatymo (įstatymo redakcija iki 2022 m. gruodžio 31 d.) 9 straipsnio 3 dalyje nustatytais pagrindais (ar tais pačiais pagrindais pagal teisinį reguliavimą, galiojusį iki Specialiųjų žemės naudojimo sąlygų įstatymo įsigaliojimo dienos), bet nebuvo įrašyta iki 2022 m. gruodžio 31 d., asmuo, suinteresuotas ūkinės ir (ar) kitokios veiklos, dėl kurios turi būti nustatyta sanitarinės apsaugos zona, vykdymu, nustato šią sanitarinės apsaugos zoną poveikio visuomenės sveikatai vertinimo dokumente, Nekilnojamojo turto registro tvarkytojui pateikia šio įstatymo 9 straipsnio 1 dalyje nurodytus prašymus arba sanitarinės apsaugos zonai įregistruoti reikalingus duomenis ir per 3 darbo dienas nuo įgaliotos institucijos sprendimo pritarti šioje dalyje nurodytam poveikio visuomenės sveikatai vertinimo dokumentui priėmimo dienos apie nustatytą sanitarinės apsaugos zoną ir joje taikomas specialiąsias žemės naudojimo sąlygas šio įstatymo 11 straipsnio 2–4 dalyse nustatyta tvarka informuoja į šią teritoriją patenkančios žemės savininkus, valstybinės ar savivaldybės žemės patikėtinius, taip pat fizinius ar juridinius asmenis arba kitas organizacijas ar jų padalinius, naudojančius žemę pagal Nekilnojamojo turto registre įregistruotą sutartį, ir (ar) nustatytoje sanitarinės apsaugos zonoje esančių Nekilnojamojo turto registre įregistruotų nekilnojamųjų daiktų savininkus ar patikėtinius. Prašymas įgaliotai institucijai priimti sprendimą dėl šioje dalyje nurodyto poveikio visuomenės sveikatai vertinimo dokumento pateikiamas iki 2024 m. gruodžio 31 d. Šio straipsnio 4 dalyje nustatytais terminais šioje dalyje nurodyti prašymai įgaliotai institucijai teikiami kartu su Nacionalinės žemės tarnybos prie Aplinkos ministerijos direktoriaus nustatyta tvarka parengta Nacionalinės žemės tarnybos prie Aplinkos ministerijos išvada dėl galimybės nustatyti sanitarinės apsaugos zoną šio įstatymo (įstatymo redakcija iki 2022 m. gruodžio 31 d.) 9 straipsnio 3 dalyje nustatytais pagrindais (ar tais pačiais pagrindais pagal teisinį reguliavimą, galiojusį iki Specialiųjų žemės naudojimo sąlygų įstatymo įsigaliojimo dienos). Šioje dalyje nurodytoms sanitarinės apsaugos zonoms nustatyti žemės savininko, valstybinės ar savivaldybės žemės patikėtinio sutikimas neprivalomas ir kompensacijos dėl specialiųjų žemės naudojimo sąlygų taikymo šiose teritorijose nemokamos, išskyrus atvejus, kai žemės sklypo ar valstybinės žemės dalis, patenkanti į poveikio visuomenės sveikatai vertinimo dokumentuose nustatytą sanitarinės apsaugos zoną, padidėja (šiais atvejais padidėjusioje, palyginti su galėjusia būti įrašyta į Nekilnojamojo turto kadastrą ir Nekilnojamojo turto registrą šio įstatymo (įstatymo redakcija iki 2022 m. gruodžio 31 d.) 9 straipsnio 3 dalyje nustatytais pagrindais (ar tais pačiais pagrindais pagal teisinį reguliavimą, galiojusį iki Specialiųjų žemės naudojimo sąlygų įstatymo įsigaliojimo dienos) sanitarinės apsaugos zonos dalyje taikomos šio įstatymo 53 straipsnio 1 dalyje nustatytos specialiosios žemės naudojimo sąlygos).
6. Jeigu šiame įstatyme nurodytos teritorijos turi būti nustatytos dėl ūkinės ir (ar) kitokios veiklos, kuriai vykdyti iki šio įstatymo įsigaliojimo dienos šių teritorijų […]
7. Teritorijose, kuriose iki šio įstatymo įsigaliojimo dienos buvo vykdoma ūkinė ir (ar) kitokia veikla, pastatyti statiniai ir (ar) išduoti statybą leidžiantys dokumenta […]
8. Iki šio įstatymo įsigaliojimo dienos gauti žemės savininko, valstybinės ar savivaldybės žemės patikėtinio sutikimai dėl specialiųjų žemės naudojimo sąlygų įrašymo į Ne […]
9. Kai iki šio įstatymo įsigaliojimo dienos buvo gautas žemės savininko, valstybinės ar savivaldybės žemės patikėtinio sutikimas, kuriame nebuvo aptarta informavimo apie  […]
10. Kai iki šio įstatymo įsigaliojimo dienos buvo gautas žemės savininko sutikimas, kuriame nebuvo aptartas nuostolių atlyginimas, žemės savininkas dėl nuostolių, patiria […]
11. Jeigu iki šio įstatymo įsigaliojimo dienos kituose įstatymuose ar Vyriausybės nutarimuose nurodyta teritorija, kurioje turi būti taikomos specialiosios žemės naudojim […]
12. Iki 2023 m. sausio 1 d. žemės sklypui taikomos specialiosios žemės naudojimo sąlygos taikomos ir po 2023 m. sausio 1 d., iki šiame įstatyme nurodytos teritorijos, kur […]
13. Iki šio įstatymo įsigaliojimo dienos patvirtintuose teritorijų planavimo dokumentuose, žemės valdos projektuose ir (ar) statinių, kuriems išduoti statybą leidžiantys  […]
14. Valstybės registruose, kadastruose ir (ar) valstybės informacinėse sistemose kaupiami duomenys apie teritorijas, kuriose taikomos specialiosios žemės naudojimo sąlygo […]
15. Nekilnojamojo turto kadastro ir Nekilnojamojo turto registro tvarkytojas, vadovaudamasis šiuo įstatymu, kitą dieną po jo įsigaliojimo dienos Vyriausybės įgaliotos ins […]

### xf986a6cda1f
Tool says: a time limit has passed.
Details: terminas 2022-12-31 ankstesnis už priėmimo datą 2023-12-12 | limit: 2022-12-31, adopted: 2023-12-12
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SPECIALIŲJŲ ŽEMĖS NAUDOJIMO SĄLYGŲ ĮSTATYMO NR. XIII-2166 7, 8, 51, 53, 140, 141 STRAIPSNIŲ, 2 IR 4 PRIEDŲ PAKEITIMO IR 142 STRAIPSNIO PRIPAŽINIMO NETEKUSIU GALIOS ĮSTATYMAS

### x2cdf05fe2b8
Tool says: a time limit has passed.
Details: terminas 2022-12-31 ankstesnis už priėmimo datą 2023-12-12 | limit: 2022-12-31, adopted: 2023-12-12
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SPECIALIŲJŲ ŽEMĖS NAUDOJIMO SĄLYGŲ ĮSTATYMO NR. XIII-2166 7, 8, 51, 53, 140, 141 STRAIPSNIŲ, 2 IR 4 PRIEDŲ PAKEITIMO IR 142 STRAIPSNIO PRIPAŽINIMO NETEKUSIU GALIOS ĮSTATYMAS

### x07fec05a44b
Tool says: a time limit has passed.
Details: terminas 2022-12-31 ankstesnis už priėmimo datą 2023-12-12 | limit: 2022-12-31, adopted: 2023-12-12
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SPECIALIŲJŲ ŽEMĖS NAUDOJIMO SĄLYGŲ ĮSTATYMO NR. XIII-2166 7, 8, 51, 53, 140, 141 STRAIPSNIŲ, 2 IR 4 PRIEDŲ PAKEITIMO IR 142 STRAIPSNIO PRIPAŽINIMO NETEKUSIU GALIOS ĮSTATYMAS

### x7519753d126
Tool says: a time limit has passed.
Details: terminas 2022-12-31 ankstesnis už priėmimo datą 2023-12-12 | limit: 2022-12-31, adopted: 2023-12-12
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SPECIALIŲJŲ ŽEMĖS NAUDOJIMO SĄLYGŲ ĮSTATYMO NR. XIII-2166 7, 8, 51, 53, 140, 141 STRAIPSNIŲ, 2 IR 4 PRIEDŲ PAKEITIMO IR 142 STRAIPSNIO PRIPAŽINIMO NETEKUSIU GALIOS ĮSTATYMAS

### x8eb82e24157
Tool says: a time limit has passed.
Details: terminas 2022-12-31 ankstesnis už priėmimo datą 2023-12-12 | limit: 2022-12-31, adopted: 2023-12-12
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SPECIALIŲJŲ ŽEMĖS NAUDOJIMO SĄLYGŲ ĮSTATYMO NR. XIII-2166 7, 8, 51, 53, 140, 141 STRAIPSNIŲ, 2 IR 4 PRIEDŲ PAKEITIMO IR 142 STRAIPSNIO PRIPAŽINIMO NETEKUSIU GALIOS ĮSTATYMAS

### xa433002497b
Tool says: a time limit has passed.
Details: terminas 2022-12-31 ankstesnis už priėmimo datą 2023-12-12 | limit: 2022-12-31, adopted: 2023-12-12
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SPECIALIŲJŲ ŽEMĖS NAUDOJIMO SĄLYGŲ ĮSTATYMO NR. XIII-2166 7, 8, 51, 53, 140, 141 STRAIPSNIŲ, 2 IR 4 PRIEDŲ PAKEITIMO IR 142 STRAIPSNIO PRIPAŽINIMO NETEKUSIU GALIOS ĮSTATYMAS

### x9ab2803cade
Tool says: a time limit has passed.
Details: terminas 2022-12-31 ankstesnis už priėmimo datą 2023-12-12 | limit: 2022-12-31, adopted: 2023-12-12
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SPECIALIŲJŲ ŽEMĖS NAUDOJIMO SĄLYGŲ ĮSTATYMO NR. XIII-2166 7, 8, 51, 53, 140, 141 STRAIPSNIŲ, 2 IR 4 PRIEDŲ PAKEITIMO IR 142 STRAIPSNIO PRIPAŽINIMO NETEKUSIU GALIOS ĮSTATYMAS

### xea7d4c9ffb9
Tool says: a time limit has passed.
Details: terminas 2022-12-31 ankstesnis už priėmimo datą 2023-12-12 | limit: 2022-12-31, adopted: 2023-12-12
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SPECIALIŲJŲ ŽEMĖS NAUDOJIMO SĄLYGŲ ĮSTATYMO NR. XIII-2166 7, 8, 51, 53, 140, 141 STRAIPSNIŲ, 2 IR 4 PRIEDŲ PAKEITIMO IR 142 STRAIPSNIO PRIPAŽINIMO NETEKUSIU GALIOS ĮSTATYMAS

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
169 straipsnis. Konstitucijos keitimo iniciatyvos teisė
1. Konstitucijos keitimo iniciatyvos teisę Seime turi ne mažesnė kaip 1/4 visų Seimo narių grupė arba ne mažiau kaip 300 tūkstančių Lietuvos Respublikos piliečių, turinčių rinkimų teisę. Konstitucijos keitimo iniciatorių valia dėl Konstitucijos keitimo iniciatyvos turi būti išreikšta aiškiai ir nedviprasmiškai (be prierašų, išbraukimų, įrašų ar išlygų).
>>> 2. Jeigu po Konstitucijos keitimo įstatymo projektu pasirašęs Seimo narys padaro šiame projekte prierašą, išbraukia ar įrašo projekto tekste žodžius ar nurodo projekto teksto išlygą arba likus ne mažiau kaip 24 valandoms iki projekto pateikimo Seimo posėdyje savo parašą raštu, pateiktu Seimo posėdžių sekretoriatui, atšaukia, šio Seimo nario parašas neskaičiuojamas. Jeigu po Konstitucijos keitimo įstatymo projektu pasirašiusių Seimo narių parašų lieka mažiau negu 1/4 visų Seimo narių parašų, laikoma, kad Konstitucijos keitimo iniciatyvos teisė neįgyvendinta.
3. 300 tūkstančių Lietuvos Respublikos piliečių, turinčių rinkimų teisę, Konstitucijos keitimo iniciatyvos teisės įgyvendinimo tvarką nustato Piliečių įstatymų leidybos iniciatyvos konstitucinis įstatymas.
4. Konstitucijos pirmojo skirsnio „Lietuvos valstybė“ ir keturioliktojo skirsnio „Konstitucijos keitimas“ nuostatos gali būti keičiamos tik referendumu. Referendumo skelbimo ir vykdymo tvarką nustato Referendumo konstitucinis įstatymas.
5. Nepaprastosios padėties ar karo padėties metu Konstitucija negali būti keičiama.

### a4dc78d4dea9
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Seimo posėdžių sekretoriatas“, kuri paskutinį teisės aktą registre priėmė 2012-06-15
Register: „Lietuvos Respublikos Seimo posėdžių sekretoriatas“ adopted 131 acts, the first 2008-05-28, the last 2012-06-15.
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

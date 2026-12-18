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

## Lietuvos Respublikos akcinių bendrovių įstatymas
Citing article, whole:
32 straipsnis. Akcijos
1. Akcijos yra investicijų vertybiniai popieriai, pažymintys jų savininkų-akcininkų dalyvavimą bendrovės kapitale ir suteikiantys jiems turtines bei neturtines teises. Uždarųjų akcinių bendrovių akcijos gali būti materialios (atspausdinti pagal vertybiniams popieriams nustatytus reikalavimus dokumentai) arba nematerialios (įrašai vertybinių popierių sąskaitose). Uždarosios akcinės bendrovės gali naudoti sertifikatus. Akcinių bendrovių akcijos turi būti nematerialios.
2. Akcijos nominali vertė turi būti nurodyta litais be jo dalių (centų). Akcijos emisijos kaina turi būti ne mažesnė už jos nominalią vertę.
3. Akcijos skirstomos į rūšis:
1) pagal disponavimo būdą – į vardines ir pareikštines;
2) pagal suteikiamas teises – į paprastąsias ir privilegijuotąsias.
>>> 4. Uždarosios akcinės bendrovės akcijos gali būti tik vardinės, jų perdavimo tvarka nustatoma įstatuose. Šios akcijos neregistruojamos Vertybinių popierių komisijoje. Akcinių bendrovių akcijų emisija turi būti įregistruota Vertybinių popierių komisijoje ir jai turi būti atidaryta bendroji sąskaita Lietuvos centriniame vertybinių popierių depozitoriume.
5. Nematerialios akcijos yra pažymimos įrašais vertybinių popierių sąskaitose, kurias tvarko jas išleidusi akcinė bendrovė arba finansų maklerio įmonė akcijų savininkų vardu. Kiekvienas akcinės bendrovės akcininkas turi teisę pasirinkti, kur turėti vertybinių popierių sąskaitą – toje akcinėje bendrovėje, kurios akcijų jis turi, ar finansų maklerio įmonėje. Nematerialioms akcijoms netaikomos šio įstatymo 39 straipsnio antrosios, penktosios ir šeštosios dalių nuostatos.
6. Įrašai vertybinių popierių sąskaitose yra nematerialių akcijų nuosavybės teisės įrodymas. Nematerialių akcijų perleidimas pažymimas debetiniu įrašu jų perleidėjo vertybinių popierių sąskaitoje ir kreditiniu įrašu jų įgijėjo sąskaitoje. Sudarydamos sandorį dėl akcijų perleidimo, sandorio šalys jų vertybinių popierių sąskaitas tvarkantiems asmenims turi pateikti sutartį, kurioje turi būti šio straipsnio aštuntosios dalies 2–5 punktuose nurodyti duomenys.
7. Bendrovė arba finansų maklerio įmonė, kurioje yra atidaryta akcininko vertybinių popierių sąskaita, akcininko pageidavimu turi išduoti išrašą iš šios sąskaitos, rodantį akcijų skaičių bei kitą informaciją apie sąskaitoje apskaitytas akcijas.
8. Materialioje akcijoje (sertifikate) turi būti nurodyta:
1) pavadinimas „Akcija“ arba „Uždarosios akcinės bendrovės akcija (sertifikatas)“;
2) bendrovės kodas ir pavadinimas;
3) nominali vertė;
4) numeris (kodas);
5) privilegijuotųjų akcijų dividendo dydis ir balsavimo teisė;
6) išleidimo į apyvartą data;
7) vardinės akcijos savininkas;
8) valdybos pirmininko ir stebėtojų tarybos pirmininko (jei stebėtojų taryba nesudaroma – valdybos pirmininko pavaduotojo) parašai ar jų parašų faksimilinės reprodukcijos.
Informaciją, kuri turi būti pateikta apie nematerialias akcijas vertybinių popierių sąskaitose, nustato norminiai aktai, reglamentuojantys vertybinių popierių ir jų cirkuliacijos apskaitą. Sertifikatas gali būti išduotas bet kokiam akcijų kiekiui, nurodant akcijų numerius.
9. Vienos rūšies akcijos pagal jų savininkams suteikiamas teises skirstomos į klases. Skirtingų klasių akcijų suteikiamos teisės turi būti nurodytos bendrovės įstatuose. Visų tos pačios klasės akcijų nominalios vertės turi būti vienodos.
10. Akcijos į apyvartą gali būti išleidžiamos įregistravus bendrovę ar padidinus jos įstatinį kapitalą ir visiškai apmokėjus šias akcijas emisijos kaina.
11. Bendrovei draudžiama išleisti akcijas, kurias galima keisti į obligacijas. Konvertuojamąsias obligacijas (kurias galima keisti į akcijas) bendrovė gali išleisti tik šio įstatymo 43 straipsnio trečiojoje dalyje numatytu atveju. Kitokias, šiame įstatyme nenumatytų rūšių akcijas išleisti draudžiama.
12. Likviduojamos bendrovės akcijų apyvarta leidžiama tik iki jos likvidatorių nustatyto atsiskaitymo su akcininkais termino pabaigos.

### 8d15f940d50a
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos vertybinių popierių komisija“, kuri paskutinį teisės aktą registre priėmė 2011-12-22
Register: „Lietuvos Respublikos vertybinių popierių komisija“ adopted 392 acts, the first 1996-11-04, the last 2011-12-22.
Adopted / register number of the citing law: Lietuvos Respublikos akcinių bendrovių įstatymas

---

## Lietuvos Respublikos planuojamos ūkinės veiklos poveikio aplinkai vertinimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
10 straipsnis. Tarpvalstybinio poveikio aplinkai vertinimas
1. Atliekant tarpvalstybinio poveikio aplinkai vertinimą, vadovaujamasi šiuo įstatymu, Jungtinių Tautų Organizacijos 1991 m. Konvencija dėl poveikio aplinkai vertinimo ta […]
2. Per atranką dėl poveikio aplinkai vertinimo paaiškėjus, kad Lietuvos Respublikos teritorijoje planuojamos ūkinės veiklos poveikis galėtų būti reikšmingas kitos Europos […]
3. Jeigu programos arba pranešimo apie PAV pradžią atsakingajai institucijai pateikimo metu paaiškėja, kad Lietuvos Respublikos teritorijoje planuojamos ūkinės veiklos po […]
4. Pradėjus poveikio aplinkai vertinimą ir nustačius šio straipsnio 3 dalyje nurodytas aplinkybes, atsakingoji institucija per 10 darbo dienų nuo programos arba pranešimo […]
5. Kai, pradėjus poveikio aplinkai vertinimą, reikia atlikti planuojamos ūkinės veiklos tarpvalstybinio poveikio aplinkai vertinimo procedūras, koordinuojančioji instituc […]
6. Koordinuojančioji institucija, gavusi šio straipsnio 5 dalyje nurodytą informaciją iš poveikio aplinkai vertinimo dokumentų rengėjo ar planuojamos ūkinės veiklos organ […]
7. Jeigu poveikį aplinkai patirianti valstybė neatsako per pranešime nurodytą terminą arba praneša, kad nedalyvaus planuojamos ūkinės veiklos tarpvalstybinio poveikio apl […]
8. Jeigu poveikį aplinkai patirianti valstybė praneša, kad dalyvaus planuojamos ūkinės veiklos tarpvalstybinio poveikio aplinkai vertinimo procese, koordinuojančioji inst […]
9. Jeigu poveikio aplinkai vertinimo dokumentų rengėjui rengiant ataskaitą paaiškėja, kad reikia papildomos informacijos apie poveikį aplinkai patiriančios valstybės apli […]
10. Koordinuojančioji institucija, gavusi iš poveikio aplinkai vertinimo dokumentų rengėjo ataskaitą ir netechninio pobūdžio ataskaitos santrauką, per 10 darbo dienų nuo  […]
>>> 11. Gavusi poveikį aplinkai patiriančios valstybės atsakymą, koordinuojančioji institucija per 5 darbo dienas nuo atsakymo gavimo dienos perduoda jį poveikio aplinkai vertinimo dokumentų rengėjui ir planuojamos ūkinės veiklos organizatoriui, informuoja apie su poveikį aplinkai patiriančia valstybe suderintas planuojamas tarpvalstybines konsultacijas. Pasibaigus tarpvalstybinėms konsultacijoms, koordinuojančioji institucija per 5 darbo dienas apie tai informuoja atsakingąją instituciją, poveikio aplinkai vertinimo dokumentų rengėją ir planuojamos ūkinės veiklos organizatorių, nurodo atsakingajai institucijai tęsti poveikio aplinkai vertinimą vadovaujantis šio įstatymo [[12 straipsnyje]] ir aplinkos ministro nustatyta tvarka.
>>> 12. Koordinuojančioji institucija, šio įstatymo [[12 straipsnio 14 dalyje]] ir aplinkos ministro nustatyta tvarka gavusi atsakingosios institucijos sprendimą dėl planuojamos ūkinės veiklos poveikio aplinkai, pateikia jį poveikį aplinkai patiriančiai valstybei dvišaliame susitarime su poveikį aplinkai patiriančia valstybe, jeigu toks susitarimas yra, nurodyta kalba, kitais atvejais – anglų kalba, o kai poveikį aplinkai patirianti valstybė to prašo, – ir jos valstybine kalba.
13. Kai kitos Europos Sąjungos valstybės narės ir (ar) užsienio valstybės, ne Europos Sąjungos valstybės narės, prisijungusios prie Konvencijos, teritorijoje planuojama ū […]
14. Koordinuojančioji institucija, gavusi iš poveikį darančios valstybės informaciją, susijusią su jos teritorijoje planuojamos ūkinės veiklos poveikio aplinkai vertinimu […]

### 43f966e2fd3d
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 10 str. 11 d. siunčia į 12 str., o 12 str. 14 d. ( planuojamos ūkinės veiklos poveikio aplinkai vert) siunčia atgal į 10 str.
Reference: „12 straipsnyje“ at 10 str. 11 d.
The other provision (12 str. 14 d.): Kai planuojamai ūkinei veiklai atliktos tarpvalstybinio poveikio aplinkai vertinimo procedūros pagal šio įstatymo 10 straipsnio nuostatas, atsakingoji institucija aplinkos ministro nustatyta tvarka informuoja apie sprendimą koordinuojančiąją instituciją per 5 darbo dienas nuo jo priėmimo dienos.
Adopted / register number of the citing law: Lietuvos Respublikos planuojamos ūkinės veiklos poveikio aplinkai vertinimo įstatymas

### f0a1243b328e
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 10 str. 12 d. siunčia į 12 str. 14 d., o 12 str. 14 d. ( planuojamos ūkinės veiklos poveikio aplinkai vert) siunčia atgal į 10 str.
Reference: „12 straipsnio 14 dalyje“ at 10 str. 12 d.
The other provision (12 str. 14 d.): Kai planuojamai ūkinei veiklai atliktos tarpvalstybinio poveikio aplinkai vertinimo procedūros pagal šio įstatymo 10 straipsnio nuostatas, atsakingoji institucija aplinkos ministro nustatyta tvarka informuoja apie sprendimą koordinuojančiąją instituciją per 5 darbo dienas nuo jo priėmimo dienos.
Adopted / register number of the citing law: Lietuvos Respublikos planuojamos ūkinės veiklos poveikio aplinkai vertinimo įstatymas

---

## Lietuvos Respublikos specialiųjų žemės naudojimo sąlygų įstatymas
Citing article, whole:
79 straipsnis. Specialiosios žemės naudojimo sąlygos botaniniuose-zoologiniuose draustiniuose
1. Botaniniuose-zoologiniuose draustiniuose draudžiama:
1) apsodinti mišku miško laukymes ir aikštes;
2) tręšti, naudoti augalų apsaugos produktus, išskyrus jų naudojimą dirbamojoje žemėje, urbanizuotose teritorijose, taip pat augalų apsaugos produktų naudojimo invaziniams augalams naikinti atvejus, numatytus aplinkos ministro nustatyta tvarka patvirtintuose invazinių rūšių populiacijų gausos reguliavimo veiksmų planuose ar saugomų teritorijų planavimo dokumentuose, taip pat išskyrus augalų apsaugos produktų naudojimą, kai nustatomas užkrėtimas kenksmingaisiais organizmais arba aplinkos ministro nustatyta tvarka masinis miško kenkėjų išplitimas;
3) vykdyti verslinę žvejybą;
>>> 4) įrengti šėryklas kanopiniams žvėrims šio straipsnio [[2 dalyje]] nurodyta tvarka negavus už botaninio-zoologinio draustinio apsaugą atsakingos institucijos pritarimo.
2. Šio straipsnio 1 dalies 4 punkte nurodytą veiklą vykdyti draudžiama, aplinkos ministro nustatyta tvarka negavus už botaninio-zoologinio draustinio apsaugą atsakingos institucijos pritarimo šiai veiklai. Už botaninio-zoologinio draustinio apsaugą atsakinga institucija nepritaria numatomai veiklai, jeigu nurodyti darbai sunaikins ir (ar) sužalos botaniniame-zoologiniame draustinyje saugomas gamtos vertybes arba neleis jų atkurti, eksponuoti ar tvarkyti.
DEVYNIOLIKTASIS SKIRSNIS
GENETINIUOSE DRAUSTINIUOSE TAIKOMOS SPECIALIOSIOS ŽEMĖS NAUDOJIMO SĄLYGOS

### 3f37e06eb581
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 79 str. 1 d. 4 p. siunčia į 79 str. 2 d., o 79 str. 2 d. ( specialiųjų žemės naudojimo sąlygų įstatymas) siunčia atgal į 79 str. 1 d. 4 p.
Reference: „2 dalyje“ at 79 str. 1 d. 4 p.
The other provision (79 str. 2 d.): Šio straipsnio 1 dalies 4 punkte nurodytą veiklą vykdyti draudžiama, aplinkos ministro nustatyta tvarka negavus už botaninio-zoologinio draustinio apsaugą atsakingos institucijos pritarimo šiai veiklai.
Adopted / register number of the citing law: Lietuvos Respublikos specialiųjų žemės naudojimo sąlygų įstatymas

---

## Lietuvos Respublikos piliečių nuosavybės teisių į išlikusį nekilnojamąjį turtą atkūrimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
16 straipsnis. Atlyginimas piliečiams už valstybės išperkamą nekilnojamąjį turtą
>>> 1. Už valstybės išperkamą išlikusį nekilnojamąjį turtą, taip pat už nekilnojamąjį turtą, kuris iki 1991 m. rugpjūčio 1 d. buvo išlikęs, tačiau po to jo neliko dėl valstybės, savivaldybės institucijų priimtų sprendimų, piliečiams atlygina valstybė.
2. Kai valstybė atlygina piliečiams už nekilnojamąjį turtą, kuris pagal šį įstatymą negrąžinamas natūra, laikomasi negrąžinamo turto ir vietoj jo perduodamo kito turto, k […]
3. Kai atlyginama už valstybės išperkamą nekilnojamąjį turtą ir už nekilnojamąjį turtą, kurio šio įstatymo nustatytais atvejais piliečiai nepageidauja susigrąžinti natūra […]
4. Kai atlyginama už pagal šį įstatymą negrąžinamą žemę, mišką, vandens telkinį, vietoj jų perduodamos nuosavybėn žemės, miško, vandens telkinio lygiavertiškumas nustatom […]
5. Už žemę, taip pat vandens telkinius saugomose teritorijose, kurių susigrąžinti natūra turėtoje vietoje piliečiai nepageidauja, jiems gali būti atlyginama perduodant nu […]
6. Miškas, kurio susigrąžinti natūra turėtoje vietoje piliečiai nepageidauja, jiems gali būti grąžinamas perduodant nuosavybėn lygiavertį miško plotą iš laisvo miško fond […]
7. Valstybiniuose parkuose ir valstybiniuose draustiniuose žemė, miškas ar vandens telkiniai perduodami nuosavybėn neatlygintinai lygiaverčiu žemės, miško ar vandens telk […]
8. Atlyginimas už pagal šį įstatymą negrąžinamus ūkinės-komercinės paskirties pastatus, gyvenamuosius namus, jų dalis, butus nustatomas pagal Vyriausybės patvirtintą meto […]
9. Už valstybės išperkamą žemę, miškus ir vandens telkinius valstybė piliečiams atlygina šiais būdais:
1) perduodama lygiavertį žemės, miško ar vandens telkinio plotą;
2) įskaitymu panaikindama piliečio pinigines prievoles valstybei, atsiradusias po nekilnojamojo turto nusavinimo iki sprendimo dėl nuosavybės teisių atkūrimo dienos;
3) (neteko galios);
4) perduodama neatlygintinai nuosavybėn lygiavertį turėtajam naują žemės sklypą individualiai statybai miestuose ir kaimo vietovėse, kur buvo turėtoji žemė, lygiavertį tu […]
5) pinigais - išpirkdami kaimo vietovėje žemę, mišką, išskyrus 4 straipsnio 7, 10 dalyse ir 6 straipsnio 3, 7 dalyse nurodytus atvejus, taip pat išskyrus atvejį, kai priv […]
>>> 6) pinigais – išpirkdama žemę, kuri nustatyta tvarka buvo priskirta miestų teritorijoms iki 1995 m. birželio 1 d.;
7) pinigais - Lietuvos Respublikos piliečiams politiniams kaliniams ir tremtiniams, sugrįžusiems iš tremties po šio įstatymo įsigaliojimo ir nepageidaujantiems susigrąžin […]
8) pinigais - piliečiams, atsisakiusiems jiems perduodamo neatlygintinai nuosavybėn naujo žemės sklypo individualiai statybai miestuose, kompensuojant Vyriausybės nustaty […]
9) perduodama neatlygintinai nuosavybėn lygiavertį turėtajam vandens telkinį - už išperkamą arba neišlikusį vandens telkinį.
10. Už valstybės išperkamus gyvenamuosius namus, jų dalis, butus valstybė atlygina piliečiams, teisingai kompensuodama pagal rinkos vertę remdamasi Turto ir verslo vertin […]
1) perduodama neatlygintinai nuosavybėn jų nuomojamus valstybės ar savivaldybės butų fondo butus, kurių vertės skirtumas padengiamas Vyriausybės nustatyta tvarka;
2) perduodama neatlygintinai nuosavybėn lygiaverčius turėtiesiems namams, jų dalims, butams butus Vyriausybės nustatyta tvarka;
3) perduodama neatlygintinai nuosavybėn lygiavertį turėtiesiems namams, jų dalims, butams naują žemės sklypą individualiai statybai toje vietovėje, kurioje jie buvo. Vyri […]
4) perduodama neatlygintinai nuosavybėn lygiaverčius turėtiesiems namams, jų dalims, butams tuščius nenuomojamus pastatus, statinius arba jų dalis. Šių pastatų, statinių  […]
5) įskaitymu panaikindama piliečio pinigines prievoles valstybei, atsiradusias po nekilnojamojo turto nusavinimo iki sprendimo dėl nuosavybės teisių atkūrimo priėmimo die […]
6) perduodama neatlygintinai nuosavybėn kitą turtą Vyriausybės nustatyta tvarka;
7) pinigais.
11. Už valstybės išperkamus ūkinės-komercinės paskirties pastatus ir jų priklausinius valstybė atlygina pinigais.
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2007-07-05, Žin., 2007, Nr. 76-3018 (2007-07-10), atitaisymas skelbtas: Žin., 2011, Nr. 33

### xa7458984829
Tool says: a time limit has passed.
Details: terminas 1991-08-01 ankstesnis už priėmimo datą 1997-07-01 | limit: 1991-08-01, adopted: 1997-07-01
Adopted / register number of the citing law: Lietuvos Respublikos piliečių nuosavybės teisių į išlikusį nekilnojamąjį turtą atkūrimo įstatymas

### x1580d0e17f0
Tool says: a time limit has passed.
Details: terminas 1995-06-01 ankstesnis už priėmimo datą 1997-07-01 | limit: 1995-06-01, adopted: 1997-07-01
Adopted / register number of the citing law: Lietuvos Respublikos piliečių nuosavybės teisių į išlikusį nekilnojamąjį turtą atkūrimo įstatymas

### x969cf2c125c
Tool says: a time limit has passed.
Details: terminas 1995-06-01 ankstesnis už priėmimo datą 1997-07-01 | limit: 1995-06-01, adopted: 1997-07-01
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS PILIEČIŲ NUOSAVYBĖS TEISIŲ Į IŠLIKUSĮ NEKILNOJAMĄJĮ TURTĄ ATKŪRIMO Į S T A T Y M A S

---

## Lietuvos Respublikos Konstitucinio Teismo įstatymas
Citing article, whole:
18 straipsnis. Konstitucinio Teismo veiklos viešumas
¶1 Apie Konstitucinio Teismo teisminius posėdžius paskelbiama Konstitucinio Teismo patalpose, taip pat Konstitucinio Teismo interneto svetainėje ir pranešama visuomenės informavimo priemonėms.
¶2 Konstitucinio Teismo posėdžiai yra vieši, juos gali stebėti pilnamečiai asmenys bei spaudos ir kitų visuomenės informavimo priemonių atstovai. Esantys posėdžių salėje asmenys iš savo vietų gali įrašinėti, stenografuoti ar užrašinėti posėdį.
¶3 Fotografuoti ir filmuoti, daryti videoįrašus, transliuoti posėdžius per radiją ar televiziją galima tik Konstituciniam Teismui leidus.
¶4 Konstitucinis Teismas gali paskirti uždarus posėdžius, jeigu tai būtina valstybės, profesinei, komercinei ar kitai įstatymų saugomai paslapčiai arba piliečių saugumui ar visuomenės dorovei garantuoti.
>>> ¶5 Jei yra pagrindo manyti, kad posėdžio metu gali kilti grėsmė Teismo ar jo dalyvių saugumui, Konstitucinio Teismo pirmininkas gali duoti nurodymą policijai ar kitiems valstybinės apsaugos darbuotojams tikrinti įeinančių į salę asmenų dokumentus, daiktus ar atlikti asmens apžiūrą.
¶6 Konstitucinis Teismas gali pašalinti iš salės asmenis, kliudančius normaliam Teismo darbui.
¶7 Konstitucinio Teismo teisėjų pasitarimai ir balsavimai, išskyrus šiame įstatyme numatytus atvejus, vyksta neviešai.
¶8 Konstitucinio Teismo nutarimas visada skelbiamas posėdžių salėje viešai.

### 069b2d6a421e
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos Konstitucinio Teismo įstatymas

---

## Lietuvos Respublikos finansinių priemonių rinkų įstatymas
Citing article, whole:
105^1^ straipsnis. Finansų maklerio įmonės, kuriai taikomas šio įstatymo 14 straipsnio 2 dalyje nurodytas pradinio kapitalo reikalavimas, pripažinimo nemokia sąlygos
>>> ¶1 Finansų maklerio įmonė, kuriai taikomas šio įstatymo [[14 straipsnio 2 dalyje]] nurodytas pradinio kapitalo reikalavimas, gali būti pripažinta nemokia, jeigu yra bent viena iš šių sąlygų:
1) finansų maklerio įmonė dėl to, kad patyrė arba, tikėtina, patirs nuostolių, kuriems padengti reikės visų jos nuosavų lėšų arba didelės jų dalies, arba dėl kitų su jos finansine būkle susijusių priežasčių pažeidžia arba, remiantis objektyviais tokį vertinimą pagrindžiančiais veiksniais, artimiausiu metu pažeis licencijai išduoti taikomus reikalavimus taip, kad priežiūros institucija turėtų pagrindą atšaukti licenciją;
2) finansų maklerio įmonės turtas yra arba, remiantis objektyviais veiksniais, nustatoma, kad artimiausiu metu bus mažesnis už jos įsipareigojimus;
3) finansų maklerio įmonė negali arba, remiantis objektyviais tokį vertinimą pagrindžiančiais veiksniais, nustatoma, kad artimiausiu metu negalės suėjus terminui apmokėti savo skolų arba įvykdyti kitų įsipareigojimų.

Cited law (Lietuvos Respublikos finansinių priemonių rinkų įstatymas), 14 straipsnis today:
14 straipsnis. Pradinio kapitalo reikalavimai
1. Finansų maklerio įmonės pradinis kapitalas sudaromas pagal Reglamento (ES) 2019/2033 9 straipsnio reikalavimus.
2. Finansų maklerio įmonės, kuri gali teikti vieną ar kelias šio įstatymo 3 straipsnio 26 dalies 3 ir 6 punktuose nurodytas investicines paslaugas ar vykdyti investicinę veiklą, pradinis kapitalas turi būti ne mažesnis kaip 750 tūkstančių eurų.
3. Finansų maklerio įmonės, kuri gali teikti vieną ar kelias šio įstatymo 3 straipsnio 26 dalies 1, 2, 4, 5 ir 7 punktuose nurodytas investicines paslaugas ar vykdyti investicinę veiklą, tačiau neturi teisės saugoti klientų pinigų ar jiems priklausančių finansinių priemonių, pradinis kapitalas turi būti ne mažesnis kaip 75 tūkstančiai eurų.
4. Finansų maklerio įmonės, išskyrus šio straipsnio 2, 3 ir 5 dalyse nurodytas įmones, pradinis kapitalas turi būti ne mažesnis kaip 150 tūkstančių eurų.
5. Finansų maklerio įmonės, kuri teikia investicines paslaugas ar vykdo šio įstatymo 3 straipsnio 26 dalies 9 punkte nurodytą veiklą ir turi teisę sudaryti sandorius savo sąskaita arba vykdo šią veiklą, pradinis kapitalas turi būti ne mažesnis kaip 750 tūkstančių eurų.

OLDER EDITION (2022-01-01) of the cited article:
14 straipsnis. Pradinio kapitalo reikalavimai
1. Finansų maklerio įmonės pradinį kapitalą sudaro vieno ar daugiau Reglamento (ES) Nr. 575/2013 26 straipsnio 1 dalies a–e punktuose nustatytų nuosavo kapitalo dalių suma.
2. Finansų maklerio įmonių, išskyrus nurodytas šio straipsnio 3, 4 ir 6 dalyse, pradinis kapitalas turi būti ne mažesnis kaip 730 tūkstančių eurų.
3. Finansų maklerio įmonių, kurios neturi teisės teikti šio įstatymo 3 straipsnio 26 dalies 3 arba 6 punkte nurodytų investicinių paslaugų, bet saugo klientų pinigus arba finansines priemones ir teikia vieną arba kelias šio įstatymo 3 straipsnio 26 dalies 1, 2, 4, 5 ir 7 punktuose nurodytas investicines paslaugas, pradinis kapitalas turi būti ne mažesnis kaip 125 tūkstančiai eurų.
4. Finansų maklerio įmonių, kurios gali teikti vieną ar kelias šio įstatymo 3 straipsnio 26 dalies 1, 4, 5 ir 7 punktuose nurodytas investicines paslaugas, tačiau neturi teisės teikti šio įstatymo 3 straipsnio 26 dalies 3 arba 6 punkte nurodytų investicinių paslaugų, taip pat neturi teisės saugoti klientų pinigų ar finansinių priemonių, pradinis kapitalas turi būti ne mažesnis kaip 50 tūkstančių eurų.
5. Pagal šio straipsnio 3 ir 4 dalis nustatant pradinio kapitalo dydį, finansinių priemonių pozicijų turėjimas, siekiant investuoti nuosavas lėšas, nelaikomas šio įstatymo 3 straipsnio 26 dalies 3 punkte nurodyta investicine paslauga.
6. Reglamento (ES) Nr. 575/2013 4 straipsnio 1 dalies 2 punkto c papunktyje nurodytos finansų maklerio įmonės turi tenkinti vieną iš šių reikalavimų:
1) turėti 50 tūkstančių eurų pradinį kapitalą;
2) turėti profesinės civilinės atsakomybės draudimą, galiojantį visą jų veiklos laikotarpį visoje Europos Sąjungos teritorijoje, ar kitą panašią atsakomybės už žalą apsaugą, siekiančią bent 1 milijoną eurų vienam draudžiamajam įvykiui ir 1,5 milijono eurų visiems draudžiamiesiems įvykiams per metus;
3) turėti pradinio kapitalo ir profesinės civilinės atsakomybės draudimo derinį, atitinkantį šios dalies 1 arba 2 punkte nurodytos apsaugos lygį.
7. Jeigu Reglamento (ES) Nr. 575/2013 4 straipsnio 1 dalies 2 punkto c papunktyje nurodyta įmonė taip pat vykdo draudimo ir perdraudimo tarpininkavimo veiklą Draudimo įstatymo nustatyta tvarka, ji, be šiai veiklai Draudimo įstatyme nustatytų reikalavimų, papildomai turi tenkinti vieną iš šių reikalavimų:
1) turėti 25 tūkstančių eurų pradinį kapitalą;
2) turėti profesinės civilinės atsakomybės draudimą, galiojantį visą jos veiklos laikotarpį visoje Europos Sąjungos teritorijoje, ar kitą panašią atsakomybės už žalą apsaugą, siekiančią bent 500 tūkstančių eurų vienam draudžiamajam įvykiui ir 750 tūkstančių eurų visiems draudžiamiesiems įvykiams per metus;
3) turėti pradinio kapitalo ir profesinės civilinės atsakomybės draudimo derinį, atitinkantį šios dalies 1 arba 2 punkte nurodytos apsaugos lygį.
8. Vietos įmonės turi turėti 50 tūkstančių eurų pradinį kapitalą, jeigu jos teikia investicines paslaugas kitose Europos Sąjungos valstybėse narėse per įsteigtą filialą arba jo neįsteigusios.

OLDER EDITION (2022-01-01) of the citing provision (105^1 str. 1 d.):
Finansų maklerio įmonė, kuriai taikomas šio įstatymo 14 straipsnio 2 dalyje nurodytas pradinio kapitalo reikalavimas, gali būti pripažinta nemokia, jeigu yra bent viena iš šių sąlygų:
1) finansų maklerio įmonė dėl to, kad patyrė arba, tikėtina, patirs nuostolių, kuriems padengti reikės visų jos nuosavų lėšų arba didelės jų dalies, arba dėl kitų su jos finansine būkle susijusių priežasčių pažeidžia arba, remiantis objektyviais tokį vertinimą pagrindžiančiais veiksniais, artimiausiu metu pažeis licencijai išduoti taikomus reikalavimus taip, kad priežiūros institucija turėtų pagrindą atšaukti licenciją;
2) finansų maklerio įmonės turtas yra arba, remiantis objektyviais veiksniais, nustatoma, kad artimiausiu metu bus mažesnis už jos įsipareigojimus;
3) finansų maklerio įmonė negali arba, remiantis objektyviais tokį vertinimą pagrindžiančiais veiksniais, nustatoma, kad artimiausiu metu negalės suėjus terminui apmokėti savo skolų arba įvykdyti kitų įsipareigojimų.

### d65ef08b0855
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „14 straipsnio 2 dalyje“ veda į  finansinių priemonių rinkų įstatymas 14 str. 2 d., bet tekstas, kuris ten buvo 2022-01-01 redakcijoje, dabar yra 14 str. 4 d.
Reference: „14 straipsnio 2 dalyje“ at 105^1 str. 1 d.
Adopted / register number of the citing law: Lietuvos Respublikos finansinių priemonių rinkų įstatymas

---

## Lietuvos Respublikos Lietuvos kariuomenės drausmės statuto patvirtinimo įstatymas
Citing article, whole:
40 straipsnis. Bendrieji nuobaudų už drausmės pažeidimus skyrimo reikalavimai
1. Vadas (viršininkas) drausminę nuobaudą skiria įsakymu, vadovaudamasis šio statuto straipsniu, numatančiu atsakomybę už padarytą drausmės pažeidimą, ir šio statuto I dalies bendrosiomis nuostatomis.
2. Pagrindas skirti drausminę nuobaudą yra šio statuto nustatyta tvarka atlikto tarnybinio patikrinimo išvada arba pažeidimą padariusio kario rašytinis paaiškinimas, patvirtinantys šiame statute numatyto drausmės pažeidimo faktą.
3. Jeigu vadas (viršininkas) nustatė, kad jam pavaldus karys padarė drausmės pažeidimą, už kurį turi būti skiriama griežtesnė drausminė nuobauda, negu jam suteikta teisė skirti, jis drausmės pažeidimo tyrimo medžiagą ir išvadą perduoda aukštesniajam vadui (viršininkui), kad šis skirtų drausminę nuobaudą.
4. Vadų (viršininkų) sprendimus skirti drausminę nuobaudą kontroliuoja aukštesnysis vadas (viršininkas) ir krašto apsaugos generalinis inspektorius. Aukštesnysis vadas (viršininkas) savo iniciatyva arba krašto apsaugos generalinio inspektoriaus teikimu:
1) sugriežtina paskirtą drausminę nuobaudą, neviršydamas šio statuto nustatytos sankcijos už padarytą drausmės pažeidimą, jeigu įvertinęs šio straipsnio 6 dalyje nurodytas aplinkybes nusprendžia, kad buvo paskirta per švelni drausminė nuobauda. Vadas (viršininkas), skirdamas griežtesnę drausminę nuobaudą, atsižvelgia į kariui paskirtą ir įvykdytą drausminę nuobaudą. Drausminė nuobauda negali būti griežtinama, jeigu nuo jos paskyrimo praėjo daugiau negu 30 dienų;
2) panaikina paskirtą drausminę nuobaudą, jeigu, ištyrus kario skundą, nustatoma, kad drausminė nuobauda paskirta pažeidžiant šio statuto ir kitų įstatymų nustatytus reikalavimus.
>>> 5. Tais atvejais, kai šiame statute už tam tikrą drausmės pažeidimą numatyta konkreti drausminė nuobauda nesuteikia vadui (viršininkui) galimybės rinktis iš kelių alternatyvių drausminių nuobaudų arba kai vadas (viršininkas) ar krašto apsaugos generalinis inspektorius nustato, kad skirta per griežta drausminė nuobauda, kario vado (viršininko) arba krašto apsaugos generalinio inspektoriaus teikimu, taip pat paties kario prašymu krašto apsaugos ministras ar Lietuvos kariuomenės vadas, atsižvelgdami į šio straipsnio 6 dalyje nurodytas aplinkybes, turi teisę skirti švelnesnę šio statuto 31 straipsnyje numatytą drausminę nuobaudą. Kai krašto apsaugos ministras ar Lietuvos kariuomenės vadas priima sprendimą skirti švelnesnę drausminę nuobaudą, už tą drausmės pažeidimą anksčiau paskirta drausminė nuobauda laikoma netekusia galios, o ta nuobauda apribotos, atimtos ar suvaržytos kario teisės atkuriamos tiek, kiek drausminė nuobauda švelninama. Drausminė nuobauda negali būti sušvelninama, jeigu nuo jos paskyrimo praėjo daugiau negu 30 dienų.
6. Skirdamas drausminę nuobaudą, vadas (viršininkas) atsižvelgia į:
1) padaryto drausmės pažeidimo pobūdį;
2) kaltės formą;
3) pažeidėjo asmenybę;
4) atsakomybę lengvinančias ir sunkinančias aplinkybes.
7. Drausminė nuobauda neskiriama, jeigu nuo drausmės pažeidimo padarymo praėjo vieni metai. Jeigu drausmės pažeidimas nustatomas atliekant auditą, piniginių ar kitokių vertybių reviziją (inventorizaciją) arba kitą kompetentingos institucijos patikrinimą, drausminė nuobauda gali būti skiriama ne vėliau kaip per trejus metus nuo drausmės pažeidimo padarymo dienos. Jeigu šio statuto 28 straipsnio 5 dalyje nustatyta tvarka tyrimas sustabdytas ir pradėtas baudžiamasis procesas, vienų metų senaties terminas sustabdomas iki to laiko, kol bus baigtas baudžiamasis procesas ir prokuroras ar teismas priims atitinkamą sprendimą, o nuo atitinkamų sprendimų priėmimo dienos, senaties terminas atnaujinamas.

### 23e5fe0fb8b4
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos kariuomenės vadas“, kuri paskutinį teisės aktą registre priėmė 2013-08-29
Register: „Lietuvos kariuomenės vadas“ adopted 19 acts, the first 2005-02-07, the last 2013-08-29.
Adopted / register number of the citing law: Lietuvos Respublikos Lietuvos kariuomenės drausmės statuto patvirtinimo įstatymas

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
95 straipsnis. Seimo posėdžių kalba
>>> ¶1 Seime posėdžiai vyksta lietuvių kalba. Jos nemokantys svečiai, ekspertai ir liudytojai turi teisę kalbėti kita kalba, jeigu ne vėliau kaip prieš 6 valandas apie tai praneša Seimo posėdžių sekretoriatui, kuris turi pasirūpinti vertimu.

### bc5d2bfdaac0
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Seimo posėdžių sekretoriatas“, kuri paskutinį teisės aktą registre priėmė 2012-06-15
Register: „Lietuvos Respublikos Seimo posėdžių sekretoriatas“ adopted 131 acts, the first 2008-05-28, the last 2012-06-15.
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

---

## Lietuvos Respublikos Konstitucinio Teismo įstatymas
Citing article, whole:
87 straipsnis. Konstitucinio Teismo apsauga
>>> ¶1 Konstitucinio Teismo pastatų, patalpų, o pagal Konstitucinio Teismo pirmininko nurodymą - ir Konstitucinio Teismo teisėjų apsauga pavedama Vidaus reikalų ministerijai.
¶2 Konstitucinis Teismas gali nuspręsti tokią apsaugą pavesti kitai specializuotai valstybinei apsaugos organizacijai.

### eebeff4a47c4
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos Konstitucinio Teismo įstatymas

---

## Lietuvos Respublikos prokuratūros įstatymas
Citing article, whole:
28 straipsnis. Tarnybos prokuroru stažas
>>> 1. Prokuroro tarnybos pradžia laikoma paskyrimo į prokuroro pareigas diena. Asmens, paskirto į prokuroro pareigas iki 1990 m. kovo 11 d., tarnybos pradžia laikoma jo paskyrimo į prokuroro pareigas diena.
2. Tarnybos prokuroru stažą, skaičiuojamą priimant asmenį į tarnybą prokuratūroje, nustatant stažuotės ir prokuroro karjeros tvarką, sudaro:
1) asmens darbo teisėju ir Lietuvos Respublikos Konstitucinio Teismo teisėju stažas;
2) įskaitytas asmens teisinio pedagoginio darbo turint teisės krypties socialinių mokslų daktaro ar habilituoto daktaro laipsnį stažas;
3) įskaitytas asmens tarnybos prokuroru ar darbo teisėju laikas užsienio valstybėje, Europos Sąjungos ar tarptautinėse institucijose;
4) įskaityti prokurorų tikslinių atostogų laikotarpiai, prokuroro stažuotės, prokuroro kvalifikacijos kėlimo, prokuroro delegavimo į tarptautines, Europos Sąjungos institucijas ar užsienio valstybių institucijas, prokuroro dalyvavimo Europos Sąjungos, tarptautinių organizacijų, užsienio valstybių finansuojamuose paramos teikimo arba Lietuvos vystomojo bendradarbiavimo ir paramos demokratijai projektuose, prokuroro nepagrįsto nušalinimo nuo pareigų laikotarpiai.
3. Tarnybos prokuroru stažą, skaičiuojamą nustatant prokurorų papildomų atostogų trukmę, sudaro:
1) šio straipsnio 2 dalyje nurodytas stažas (išskyrus vaiko priežiūros atostogų laikotarpį);
2) įskaitytas kitas asmens teisinio darbo stažas, įgijus šio Įstatymo 25 straipsnio 1 dalyje nurodytą išsilavinimą.
4. Asmens, kuris iki šio Įstatymo įsigaliojimo buvo paskirtas į respublikos prokuroro (jo pavaduotojo), miesto, rajono, tarprajoninės, transporto prokuratūros prokuroro (jo pavaduotojo, jo padėjėjo), prokuratūros stažuotojo, prokuratūros tardytojo (jo padėjėjo) pareigas, tarnybos prokuratūroje laikas yra įskaitomas į tarnybos prokuroru stažą.
5. Asmens darbo (tarnybos) laikas, nurodytas šio straipsnio 2 ir 3 dalyse, į tarnybos prokuroru stažą įskaitomas generalinio prokuroro įsakymu.
6. Asmuo, nesutikdamas su generalinio prokuroro įsakymu dėl stažo įskaitymo, gali jį apskųsti teismui Administracinių bylų teisenos įstatymo nustatyta tvarka.

### x240489a8c69
Tool says: a time limit has passed.
Details: terminas 1990-03-11 ankstesnis už priėmimo datą 1994-10-13 | limit: 1990-03-11, adopted: 1994-10-13
Adopted / register number of the citing law: Lietuvos Respublikos prokuratūros įstatymas

---

## LIETUVOS RESPUBLIKOS ELEKTROS ENERGETIKOS ĮSTATYMO NR. VIII-1881 2, 9, 16, 17, 21^1, 31, 39, 48^2, 48^6, 70, 73^3 STRAIPSNIŲ, PRIEDO PAKEITIMO IR ĮSTATYMO PAPIL
Citing article, long: the part in question whole, the rest shortened:
17 straipsnis. Įstatymo įsigaliojimas, įgyvendinimas ir taikymas
1. Šis įstatymas, išskyrus 4, 7 ir 11 straipsnius ir šio straipsnio 3 ir 4 dalis, įsigalioja 2026 m. lapkričio 1 d.
2. Šio įstatymo 4, 7 ir 11 straipsniai įsigalioja 2027 m. lapkričio 1 d.
3. Lietuvos Respublikos Vyriausybė, energetikos ministras, Valstybinė energetikos reguliavimo taryba iki 2026 m. spalio 31 d. priima šio įstatymo 3, 5, 6, 8–10, 13 ir 14  […]
4. Iki 2026 m. spalio 31 d. perdavimo sistemos operatorius ir elektros energijos skirstomųjų tinklų operatorius, įgyvendindami šio įstatymo 3, 5, 6 ir 10 straipsniuose iš […]
5. Valstybinė energetikos reguliavimo taryba iki 2027 m. spalio 31 d. priima šio įstatymo 4, 7 ir 11 straipsniuose išdėstytų Elektros energetikos įstatymo 16, 21^1 ir 48^ […]
6. Valstybinė energetikos reguliavimo taryba, vykdydama šio įstatymo 15 straipsnyje išdėstyto Elektros energetikos įstatymo 73^4 straipsnio nuostatas, ne vėliau kaip iki  […]
7. Prašymus pratęsti leidimo plėtoti elektros energijos gamybos pajėgumus ar leidimo plėtoti energijos kaupimo pajėgumus galiojimą gali teikti tinklų naudotojai, kuriems  […]
8. Tinklų naudotojų, kuriems iki 2026 m. spalio 31 d. išduotų leidimų galiojimas pratęsiamas šio įstatymo 3 straipsnio 4 dalyje išdėstytos Elektros energetikos įstatymo 1 […]
9. Prašymas sudaryti šio įstatymo 6 straipsnyje išdėstyto Elektros energetikos įstatymo 21^1 straipsnio 14 dalyje nurodytą susitarimą turi būti pateiktas ne vėliau kaip i […]
10. Tinklų operatorius iki 2026 m. gruodžio 1 d. elektroniniu paštu informuoja tinklų naudotojus apie numatomą prievolių įvykdymo užtikrinimo, pateikto pagal pasirašytus  […]
>>> 11. Šio straipsnio 10 dalyje nurodyta prievolių įvykdymo užtikrinimo dydžių perskaičiavimo tvarka netaikoma tinklų naudotojams, kurie prievolių įvykdymo užtikrinimą yra pateikę pagal iki 2022 m. liepos 7 d. galiojusias Elektros energetikos įstatymo nuostatas.
12. Iki 2026 m. spalio 31 d. pateikti prašymai gauti leidimą tiesti tiesioginę liniją baigiami nagrinėti vadovaujantis ankstesniu teisiniu reguliavimu.
13. Iki 2026 m. spalio 31 d. pradėti, bet nebaigti nagrinėti prašymai išduoti leidimą plėtoti elektros energijos gamybos pajėgumus, leidimą plėtoti energijos kaupimo pajė […]
14. Iki 2026 m. spalio 31 d. tinklų operatoriui pateikti prašymai sudaryti ketinimų protokolą, sumažinti pateikto prievolių įvykdymo užtikrinimo dydį šio įstatymo 6 strai […]
>>> 15. Tinklų naudotojui iki 2022 m. liepos 7 d. išduotų prijungimo sąlygų, pagal kurias buvo rezervuoti elektros tinklų pralaidumai ir kurioms taikytinas reikalavimas gauti leidimą gaminti elektros energiją arba leidimą generuoti elektros energiją iš energijos kaupimo įrenginių, pagrindu atlikta elektros tinklų pralaidumų rezervacija galioja iki 2027 m. spalio 31 d. Iki šio termino pabaigos tinklų naudotojas privalo gauti atitinkamai leidimą gaminti elektros energiją arba leidimą generuoti elektros energiją iš energijos kaupimo įrenginių arba su elektros tinklų operatoriumi sudaryti elektros įrenginių prijungimo prie elektros tinklų ketinimų protokolą ir pateikti Elektros energetikos įstatymo 21^1 straipsnio 4 dalyje nustatytą prievolių įvykdymo užtikrinimą. Tokiu atveju sudarant ketinimų protokolą ir jį įgyvendinant taikomos Elektros energetikos įstatymo 21^1 straipsnio 1–4 ir 7–28 dalių nuostatos. Jeigu per šioje dalyje nustatytą terminą tinklų naudotojas negauna atitinkamo leidimo arba nesudaro ketinimų protokolo ir nepateikia prievolių įvykdymo užtikrinimo, elektros tinklų pralaidumų rezervacija ir išduotos prijungimo sąlygos netenka galios. Ši dalis netaikoma tinklų naudotojams, pradėjusiems elektrinės ir (ar) energijos kaupimo įrenginių bandomąją eksploataciją.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
Respublikos Prezidentas Gitanas Nausėda

### x0e6f52b5222
Tool says: a time limit has passed.
Details: terminas 2022-07-07 ankstesnis už priėmimo datą 2026-09-24 | limit: 2022-07-07, adopted: 2026-09-24
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ELEKTROS ENERGETIKOS ĮSTATYMO NR. VIII-1881 2, 9, 16, 17, 21^1, 31, 39, 48^2, 48^6, 70, 73^3 STRAIPSNIŲ, PRIEDO PAKEITIMO IR ĮSTATYMO PAPILDYMO 73^4 STRAIPSNIU ĮSTATYMAS

### xbbb6d6d5c87
Tool says: a time limit has passed.
Details: terminas 2022-07-07 ankstesnis už priėmimo datą 2026-09-24 | limit: 2022-07-07, adopted: 2026-09-24
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ELEKTROS ENERGETIKOS ĮSTATYMO NR. VIII-1881 2, 9, 16, 17, 21^1, 31, 39, 48^2, 48^6, 70, 73^3 STRAIPSNIŲ, PRIEDO PAKEITIMO IR ĮSTATYMO PAPILDYMO 73^4 STRAIPSNIU ĮSTATYMAS

---

## Lietuvos Respublikos 2010 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas
Citing article, whole:
12 straipsnis. Vyriausybės ir kitų institucijų teisės vykdant biudžetą
1. Suteikti Vyriausybei arba jos įgaliotai institucijai teisę:
1) asignavimus, numatytus valstybės biudžete tradicinių Lietuvos religinių bendruomenių, bendrijų ir centrų maldos namams atstatyti ir kitoms reikmėms, atsižvelgiant į tradicinių Lietuvos bažnyčių ir religinių organizacijų kanonus ir statutus, paskirstyti tradicinių Lietuvos bažnyčių ir religinių organizacijų vadovybėms;
2) Valstybės investicijų 2010–2012 metų programoje numatytas 2010 metų kapitalo investicijas paskirstyti pagal asignavimų valdytojus ir investicijų projektus (investicijų projektų įgyvendinimo programas);
3) perskirstyti tarp asignavimų valdytojų, investavimo sričių ir ekonominės klasifikacijos straipsnių programų asignavimų dalį, numatytą priemonėms, remiamoms iš Europos Sąjungos ir kitos tarptautinės finansinės paramos ir bendrojo finansavimo lėšų, įgyvendinti;
4) paskirstyti Privatizavimo fondo lėšų dalį, Seimo patvirtintą Lietuvos Respublikos Vyriausybės patvirtintoms programoms įgyvendinti, Privatizavimo komisijos ir valstybės įmonės Valstybės turto fondo funkcijoms atlikti, ekspertams už paslaugas sumokėti ir objektams parengti privatizuoti, pagal programas ir asignavimų valdytojus;
5) paskirstyti savivaldybėms, valstybės institucijoms ir įstaigoms numatytus asignavimus piliečių nuosavybės teisėms į išlikusius gyvenamuosius namus, jų dalis, butus atkurti ir kompensacijoms už išperkamą nekilnojamąjį turtą religinėms bendrijoms išmokėti;
6) perskirstyti specialiąsias tikslines dotacijas, skirtas socialinėms išmokoms ir kompensacijoms skaičiuoti ir mokėti, socialinei paramai mokiniams teikti ir socialinėms paslaugoms finansuoti, tarp savivaldybių ir tarp specialiųjų tikslinių dotacijų;
7) perskirstyti tarp savivaldybių specialiąją tikslinę dotaciją mokinio krepšeliui finansuoti;
8) paskirstyti pagal universitetus studijų krepšeliui valstybės biudžete numatytus asignavimus, skirtus studentų, 2010 metais priimamų studijuoti pagal pirmosios pakopos, vientisųjų, antrosios pakopos ir laipsnio nesuteikiančių studijų programas, studijų ir kitoms išlaidoms;
9) valstybės biudžete išeitinėms išmokoms ir kompensacijoms už nepanaudotas kasmetines atostogas mokėti numatytus asignavimus prireikus paskirstyti pagal valstybės biudžeto asignavimų valdytojus;
10) valstybės biudžete numatytus asignavimus, susijusius su apskričių viršininkų administracijų funkcijų perskirstymu, prireikus paskirstyti ir (arba) perskirstyti pagal valstybės biudžeto asignavimų valdytojus ir savivaldybes;
11) perskirstyti asignavimus tarp asignavimų valdytojų pagal priimtus teisės aktus dėl biudžetinių įstaigų pertvarkymo, reorganizavimo, likvidavimo arba biudžetinės įstaigos savininko teisių ir pareigų perdavimo;
12) valstybės biudžete mokslinių tyrimų įstaigoms numatytus asignavimus, atsižvelgiant į šių įstaigų pertvarkymą arba reorganizavimą, perskirstyti tarp valstybės biudžeto asignavimų valdytojų arba skirti valstybiniams mokslinių tyrimų institutams, po pertvarkymo arba reorganizavimo perimantiems asignavimų valdytojo teises ir pareigas.
2. Suteikti Finansų ministerijai teisę:
1) laikantis Vyriausybės grynojo skolinimosi limito, išleisti Vyriausybės vertybinius popierius ir imti paskolas valstybės vardu valstybės biudžeto deficitui finansuoti ir valstybės piniginių išteklių srautams subalansuoti, valstybės investicijoms finansuoti, valstybės skolai dengti, su valstybės skola susijusioms išlaidoms apmokėti, uždarosios akcinės bendrovės „Būsto paskolų draudimas“ įstatiniam kapitalui didinti, valstybės socialinės apsaugos fondų skoliniams įsipareigojimams dengti ir šių fondų pinigų srautams subalansuoti, prireikus tiesioginėms išmokoms Lietuvos žemės ūkio veiklos subjektams mokėti, išlaidoms, susijusioms su priemonių, finansuojamų iš Europos Sąjungos ir kitos tarptautinės finansinės paramos ir bendrojo finansavimo lėšų, įgyvendinimu, finansuoti, turtinei ir neturtinei žalai, priteistai iš Lietuvos valstybės vykdant arbitražų ar teismų sprendimus, atlyginti;
2) leisti specialiųjų programų, Europos Sąjungos finansinės paramos, kitos gautos tarptautinės finansinės paramos laikinai laisvas lėšas grąžintinai naudoti valstybės biudžeto reikmėms, susijusioms su mokėjimais į Europos Sąjungos biudžetą ir Europos Sąjungos finansinės paramos specialiųjų programų finansavimu, ir biudžeto lėšų stygiui dengti, užtikrinant, kad specialiosios programos, programų asignavimų dalis, kurią sudaro Europos Sąjungos finansinė parama ir kita tarptautinė finansinė parama, iš valstybės biudžeto būtų finansuojamos laiku;
3) paimti į valstybės biudžetą iš savivaldybių biudžetų priklausančias pervesti, bet nepervestas valstybės biudžetui bendrosios dotacijos kompensacijas;
4) nenumatytoms įmokoms į Europos Sąjungos biudžetą panaudoti valstybės biudžeto apyvartos ir skolintas lėšas;
5) apyvartos lėšas papildyti 2009 metais nepanaudotais valstybės biudžeto asignavimais, 2010 metų valstybės biudžeto viršplaninėmis pajamomis ir jas panaudoti (išskyrus Europos Sąjungos finansinės paramos ir kitos tarptautinės finansinės paramos viršplanines įmokas, specialiųjų programų lėšų likučius) valstybės biudžeto deficitui mažinti ir savivaldybių biudžetų negautoms pajamoms kompensuoti;
6) nustatyta tvarka kompensuoti Lietuvos Respublikos atstovų kelionių į Europos Sąjungos Tarybos darbo organų susitikimus išlaidas iš šiam tikslui Finansų ministerijai numatytų asignavimų;
7) paskirstyti 2009 metais nepanaudotus Specialiajai lėšų Europos Sąjungos programoms įgyvendinti programai skirtus asignavimus pagal valstybės biudžeto asignavimų valdytojus ir (arba) savivaldybes ir leisti juos naudoti Europos Sąjungos projektams finansuoti.
>>> 3. Suteikti Švietimo ir mokslo ministerijai teisę iš ministerijai patvirtintų asignavimų teikti dotacijas užsienio subjektams užsienyje gyvenančių lietuvių, jų bendruomenių ir organizacijų švietimo, kultūros ir kitai veiklai finansuoti.

### 4610f00625c2
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2010 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

---

## LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 13, 16, 20, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 35, 37, 38, 39, 39^1, 40, 41, 42, 44, 45, 47, 48 IR 
Citing article, long: the part in question whole, the rest shortened:
23 straipsnis. 44 straipsnio pakeitimas
Pakeisti 44 straipsnį ir jį išdėstyti taip:
„44 straipsnis. Parama darbo vietoms steigti
1. Darbo vietoms steigti yra teikiama ši parama:
1) darbo vietų steigimo (pritaikymo) subsidijavimas;
2) vietinių užimtumo iniciatyvų projektų įgyvendinimas;
3) savarankiško užimtumo rėmimas.
2. Šio straipsnio 1 dalyje nurodyta parama teikiama Lietuvos Respublikos Vyriausybės ar jos įgaliotos institucijos nustatyta tvarka Užimtumo tarnybos atrinktiems darbdavi […]
3. Paramos darbo vietoms steigti dydis vienai darbo vietai negali viršyti 40 Lietuvos Respublikos Vyriausybės patvirtintos minimaliosios mėnesinės algos dydžių sumos. Šis […]
4. Panaikinę įsteigtą (pritaikytą) darbo vietą, subsidijos gavėjai, išskyrus sau darbo vietas įsteigusių subsidijos gavėjų mirties atvejus, turi Užimtumo tarnybai grąžint […]
1) visą subsidiją, kai darbo vieta panaikinama per 12 mėnesių laikotarpį nuo jos įsteigimo (pritaikymo) dienos;
2) 80 procentų subsidijos, kai darbo vieta panaikinama 13–24 mėnesį nuo jos įsteigimo (pritaikymo) dienos;
3) 50 procentų subsidijos, kai darbo vieta panaikinama 25–36 mėnesį nuo jos įsteigimo (pritaikymo) dienos.
5. Šio straipsnio 4 dalyje nurodytu darbo vietos panaikinimu laikomi atvejai, kai, nepraėjus 36 mėnesių laikotarpiui nuo darbo vietos įsteigimo dienos, atsiranda bent vie […]
1) darbo sutartis su įdarbintu asmeniu nutraukiama ir per 30 darbo dienų nuo darbo sutarties nutraukimo dienos į šią atsilaisvinusią darbo vietą nepriimamas nustatytus ar […]
2) įdarbinto asmens darbo vietoje prastova ne dėl darbuotojo kaltės tęsiasi ilgiau kaip 30 kalendorinių dienų iš eilės arba įdarbintas asmuo neatvyksta į darbą ilgiau kai […]
3) įdarbinto asmens darbo sutartyje keičiama darbo vieta ar funkcijos be Užimtumo tarnybos sutikimo (šiuo atveju darbo vieta laikoma panaikinta nuo darbo vietos ar funkci […]
4) neįgalusis ar bedarbis iki 29 metų, pradėjęs savo verslą sau įsteigtoje darbo vietoje, ilgiau kaip 120 dienų iš eilės arba daugiau kaip 140 dienų per pastaruosius 12 m […]
5) įsiteisėja teismo nutartis iškelti bankroto bylą subsidijos gavėjui arba kreditorių susirinkimas priima nutarimą bankroto procedūras vykdyti ne teismo tvarka ir dėl ši […]
6) kai priimamas sprendimas subsidijos gavėją likviduoti, darbo vieta laikoma panaikinta nuo likviduojamos įmonės statuso įregistravimo Juridinių asmenų registre dienos;
7) subsidijos gavėjas per 20 darbo dienų be pateisinamos priežasties neatsako į Užimtumo tarnybos raštu pateiktą kreipimąsi dėl informacijos, susijusios su darbo vietų st […]
6. Subsidijos gavėjas privalo grąžinti Užimtumo tarnybai visą jam pervestą subsidiją, jeigu jis:
1) subsidiją panaudojo ne pagal paskirtį. Jeigu nustatoma, kad ne pagal paskirtį panaudota tik subsidijos dalis, privalo būti grąžinama ne pagal paskirtį panaudota subsid […]
2) neįsteigė (nepritaikė) darbo vietos iki vienos iš paramos darbo vietoms steigti priemonių įgyvendinimo ir finansavimo sutartyje nurodyto laikotarpio;
3) raštu praneša Užimtumo tarnybai apie atsisakymą vykdyti sutartinius įsipareigojimus arba jų nevykdo, jeigu prieš tai nors kartą jam buvo išsiųstas Užimtumo tarnybos įs […]
4) nevykdo šio straipsnio 7 ir 8 dalyse nustatytų reikalavimų;
5) nesudaro sąlygų Užimtumo tarnybai atlikti darbo vietos steigimo arba šioje darbo vietoje vykdomos veiklos 36 mėnesius nuo jos įsteigimo (pritaikymo) patikros vietoje a […]
6) pateikė žinomai klaidingą informaciją apie tikslus ir išlaidas, dėl kurių buvo prašoma konkreti subsidija;
7) nuslėpė aplinkybes, svarbias priimant sprendimą skirti konkrečią subsidiją.
7. Subsidijos gavėjas privalo:
>>> 1) apmokėti ne mažiau kaip 35 procentus, išskyrus atvejus, kai įdarbinami neįgalieji (už kiekvieną neįgalų darbuotoją, kuriam nustatytas sunkus neįgalumo lygis ar 25 procentų neviršijantis darbingumo lygis (iki 2005 m. liepos 1 d. – I grupės invalidą), – 20 procentų; už neįgalų darbuotoją, kuriam nustatytas vidutinis neįgalumo lygis ar 30–40 procentų darbingumo lygis (iki 2005 m. liepos 1 d. – II grupės invalidą), – 30 procentų), darbo vietų steigimo (pritaikymo) išlaidų ir įsteigtą (pritaikytą) darbo vietą išlaikyti ne mažiau kaip 36 mėnesius nuo Užimtumo tarnybos siųstų asmenų įdarbinimo. Darbdavys savo sprendimu gali nustatyti didesnę, negu nurodyta šioje dalyje, nuosavų lėšų dalį, skiriamą darbo vietų steigimo (pritaikymo) išlaidoms apmokėti;
2) iki vienos iš paramos darbo vietoms steigti priemonių įgyvendinimo sutarčių pasirašymo dienos Užimtumo tarnybai pateikti šios sutarties galiojimo užtikrinimą ne mažiau […]
3) valstybės ir nuosavoms lėšoms atsidaryti specialią sąskaitą Lietuvos Respublikoje ar kitoje Europos Sąjungos valstybėje narėje veikiančioje kredito, mokėjimo ir (ar) e […]
4) darbo vietą įsteigti (pritaikyti) ir visiškai atsiskaityti su Užimtumo tarnyba už suteiktą subsidiją ne vėliau kaip per 10 mėnesių nuo vienos iš paramos darbo vietoms  […]
5) savo lėšomis apdrausti ilgalaikį materialųjį turtą, kuriam įsigyti steigiant darbo vietą ar ją pritaikant buvo naudota subsidija, maksimaliu turto atkuriamosios vertės […]
8. Subsidijos gavėjas per 36 mėnesių laikotarpį nuo darbo vietos įsteigimo (pritaikymo) dienos be Užimtumo tarnybos sutikimo neturi teisės:
1) parduoti, įkeisti, išnuomoti, dovanoti ar kitaip perleisti arba kitaip suvaržyti teises į už subsidiją darbo vietai steigti įgytą turtą;
2) išvežti už Lietuvos Respublikos teritorijos ribų ilgalaikį materialųjį turtą, kurį įsigijo steigdamas (pritaikydamas) darbo vietas;
3) keisti įdarbinto asmens darbo vietą ar darbo funkcijas, nustatyti ne visą darbo laiką arba ne visą darbo savaitę, kaip tai nurodyta Lietuvos Respublikos darbo kodekse, […]
9. Darbo vietai steigti (pritaikyti) ir asmeniui įdarbinti vienu metu gali būti taikomas tik vienas iš šio straipsnio 1 dalyje nurodytų paramos būdų. Darbdavys negali į u […]
10. Užimtumo tarnybai nustačius, kad darbdavys pažeidė šio straipsnio 6, 7 ar 8 dalies nuostatas, toks darbdavys kreiptis dėl paramos gavimo iš naujo gali ne anksčiau kai […]
11. Sprendimus dėl subsidijų grąžinimo priima Užimtumo tarnyba. Jos sprendimai gali būti skundžiami teismui.“

### xc9e4186d907
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2017-12-21 | limit: 2005-07-01, adopted: 2017-12-21
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 13, 16, 20, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 35, 37, 38, 39, 39^1, 40, 41, 42, 44, 45, 47, 48 IR 49 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### x44f34d01f59
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2017-12-21 | limit: 2005-07-01, adopted: 2017-12-21
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 13, 16, 20, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 35, 37, 38, 39, 39^1, 40, 41, 42, 44, 45, 47, 48 IR 49 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos 2009 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas
Citing article, whole:
4 straipsnis. Specialiosios tikslinės dotacijos valstybinėms (valstybės perduotoms savivaldybėms) funkcijoms atlikti ir mokinio krepšeliui finansuoti naudojimas
1. Nustatyti, kad vykdant savivaldybių biudžetus nepanaudotos specialiosios tikslinės dotacijos valstybinėms (valstybės perduotoms savivaldybėms) funkcijoms atlikti ketvirtąjį ketvirtį naudojamos tik savivaldybių biudžetų įsiskolinimams dengti, o nepanaudotos specialiosios tikslinės dotacijos mokinio krepšeliui finansuoti – tik švietimo reikmių įsiskolinimams dengti, įvykdžius ugdymo planą.
2. Įpareigoti savivaldybes atsiskaityti:
1) atitinkamoms valstybines (valstybės perduotas savivaldybėms) funkcijas kuruojančioms institucijoms už jų kuruojamų funkcijų atlikimą pagal šių institucijų patvirtintus atsiskaitymo tvarkos aprašus;
>>> 2) Švietimo ir mokslo ministerijai už savarankiškosios savivaldybių funkcijos – organizuoti vaikų, jaunimo ir suaugusiųjų bendrąjį lavinimą – dalies (mokinio krepšelis) atlikimą pagal šios ministerijos patvirtintą atsiskaitymo tvarkos aprašą.

### b10262b69b2f
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2009 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

---

## Lietuvos Respublikos papildomo savanoriško pensijų kaupimo įstatymas
Citing article, whole:
43 straipsnis. Valdymo įmonės atskyrimas nuo depozitoriumo
1. Depozitoriumas negali kartu verstis ir valdymo įmonės veikla, išskyrus šio įstatymo 42 straipsnyje numatytą atvejį.
2. Valdymo įmonės atskyrimui nuo depozitoriumo taikomi Kolektyvinio investavimo subjektų įstatyme ir Reglamente (ES) 2016/438 nustatyti reikalavimai, išskyrus šio straipsnio 3 dalyje numatytą atvejį.
>>> 3. Jeigu valdymo įmonė ir depozitoriumas priklauso tai pačiai įmonių grupei ir valdymo įmonė nevaldo suderintųjų kolektyvinio investavimo subjektų, valdymo įmonė ir depozitoriumas gali pasirinkti valdymo organų ir priežiūros funkcijų nepriklausomumą užtikrinti laikydamiesi arba Reglamento (ES) 2016/438 24 straipsnyje nustatytų reikalavimų, arba šio įstatymo [[55 straipsnio]] 3^1 dalyje nustatytų papildomų reikalavimų.

### 003c8a99199e
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 43 str. 3 d. siunčia į 55 str., o 55 str. 3^1 d. ( papildomo savanoriško pensijų kaupimo įstatymas) siunčia atgal į 43 str. 3 d.
Reference: „55 straipsnio“ at 43 str. 3 d.
The other provision (55 str. 3^1 d.): Šio įstatymo 43 straipsnio 3 dalyje nustatytu atveju valdymo įmonės audito ataskaitoje auditorius turi papildomai pateikti informaciją apie tai, ar valdymo įmonės ir depozitoriumo priklausymas tai pačiai įmonių grupei nedaro neigiamo poveikio patikimam ir veiksmingam pensijų fondo valdymui ir depozitoriumo funkcijų tinkamam atlikimui, įskaitant (bet neapsiribojant) tinkamą valdymo įmonės ir depozitoriumo funkcijų atskyrimą ir pareigų pasidalijimą.
Adopted / register number of the citing law: Lietuvos Respublikos papildomo savanoriško pensijų kaupimo įstatymas

---

## Lietuvos Respublikos teisėjų valstybinių pensijų įstatymas
Citing article, whole:
6 straipsnis. Teisėjų valstybinės pensijos dydis
1. Asmenims, turintiems teisę gauti teisėjų valstybinę pensiją ir atitinkantiems šio Įstatymo 3 straipsnyje nustatytas sąlygas bei įgijusiems ne mažesnį kaip 20 metų teisėjo darbo stažą, teisėjų valstybinė pensija apskaičiuojama iš paskutinių 5, prieš nustojant eiti teisėjo pareigas, metų teisėjo gauto darbo užmokesčio vidurkio ir skiriama 45 procentų šio dydžio.
2010-06-29, Žin., 2010, Nr. 134-6860 (2010-11-16); Žin., 2011, Nr. 33-0 (2011-03-19), i. k. 1101000NUTARG109450
2. Asmenims, turintiems teisę gauti teisėjų valstybinę pensiją, bet neįgijusiems 20 metų teisėjo darbo stažo ir atitinkantiems šio Įstatymo 3 straipsnyje nustatytas sąlygas, skiriama tokio dydžio teisėjų valstybinė pensija:
1) asmenims, įgijusiems 15 ir daugiau metų teisėjo darbo stažą, teisėjų valstybinė pensija apskaičiuojama iš paskutinių 5, prieš nustojant eiti teisėjo pareigas, metų teisėjo gauto darbo užmokesčio vidurkio ir skiriama 35 procentų šio dydžio;
2) asmenims, įgijusiems 10 ir daugiau metų teisėjo darbo stažą, teisėjų valstybinė pensija apskaičiuojama iš paskutinių 5, prieš nustojant eiti teisėjo pareigas, metų teisėjo gauto darbo užmokesčio vidurkio ir skiriama 20 procentų šio dydžio;
3) asmenims, įgijusiems 5 ir daugiau metų teisėjo darbo stažą, teisėjų valstybinė pensija apskaičiuojama iš paskutinių 5, prieš nustojant eiti teisėjo pareigas, metų teisėjo gauto darbo užmokesčio vidurkio ir skiriama 10 procentų šio dydžio.
2010-06-29, Žin., 2010, Nr. 134-6860 (2010-11-16); Žin., 2011, Nr. 33-0 (2011-03-19), i. k. 1101000NUTARG109450
>>> 3. Šio straipsnio 1 ir 2 dalyse nustatyta tvarka apskaičiuotos teisėjų valstybinės pensijos ir pagal kitus įstatymus paskirtų pensijų (valstybinių ir valstybinių socialinio draudimo pensijų) suma vienam asmeniui negali viršyti užpraeito ketvirčio prieš tą mėnesį, už kurį mokama teisėjų valstybinė pensija, Statistikos departamento paskelbto šalies ūkio vidutinio mėnesinio darbo užmokesčio 1,5 dydžio. Pensijos dydžio ribojimą taiko teisėjų valstybines pensijas mokanti institucija.
2010-06-29, Žin., 2010, Nr. 134-6860 (2010-11-16); Žin., 2011, Nr. 33-0 (2011-03-19), i. k. 1101000NUTARG109450

### 0d9519e51928
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Statistikos departamentas“, kuri paskutinį teisės aktą registre priėmė 2011-05-13
Register: „Statistikos departamentas“ adopted 63 acts, the first 2010-09-03, the last 2011-05-13.
Adopted / register number of the citing law: Lietuvos Respublikos teisėjų valstybinių pensijų įstatymas

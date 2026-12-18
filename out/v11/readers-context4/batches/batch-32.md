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

## LIETUVOS RESPUBLIKOS PARAMOS BŪSTUI ĮSIGYTI AR IŠSINUOMOTI ĮSTATYMO NR. XII-1215 25 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Citing article, whole:
1 straipsnis. 25 straipsnio pakeitimas
¶1 Pakeisti 25 straipsnio 1 dalį ir ją išdėstyti taip:
>>> ¶2 „1. Savivaldybei nuosavybės teise priklausantis būstas parduodamas laikantis nuostatos, kad jo pardavimo kaina nebus didesnė negu kaina, kuri Lietuvos Respublikos butų privatizavimo įstatyme nustatyta tvarka galėjo būti apskaičiuota iki 1998 m. liepos 1 d. ir patikslinta atsižvelgiant į infliaciją, šiais atvejais:
>>> 1) kai būstą perka nuomininkai, kuriems Butų privatizavimo įstatyme nustatyta tvarka Lietuvos Respublikos Seimo sudaryta Butų privatizavimo komisija iki 1998 m. liepos 1 d. buvo išdavusi leidimus privatizuoti nuomojamus būstus pagal Butų privatizavimo įstatymą;
2) kai būstą perka nuomininkai, kuriems teismo sprendimu pripažinta teisė privatizuoti jų nuomojamus būstus pagal Butų privatizavimo įstatymą;
3) kai būstą perka nuomininkai, kurie yra iškeldinti arba dėl kurių yra priimtas sprendimas iškeldinti juos iš avarinių būstų ir patalpų, įrašytų į griaunamų namų sąrašą pagal miesto (miestelio) plėtros planą arba į visuomenės poreikiams paimamų pastatų, kurių dėl to nebuvo galima privatizuoti pagal Butų privatizavimo įstatymą, sąrašą;
4) kai patalpų savininkai perka pagal Butų privatizavimo įstatymą privatizuotų būstų papildomą naudingąjį plotą, atsiradusį atlikus privatizuoto buto inventorizaciją, taip pat plotą, atsiradusį savivaldybės tarybos sutikimu išplėtus privatizuoto buto naudingąjį plotą arba sumažinus gyvenamojo namo bendrojo naudojimo patalpų plotą (bendrabučių privatizavimo ir pertvarkymo į butus atvejais);
5) kai Vyriausybės ar jos įgaliotos institucijos nustatyta tvarka parduodami nuomos pagrindais suteikti būstai grįžusiems į Lietuvos Respubliką reabilituotiems politiniams kaliniams, tremtiniams ar jų našlėms (našliams) ir jų vaikams;
6) kai būstą perka nuomininkai, gyvenantys būstuose, kurie negrąžinti religinėms bendruomenėms ar bendrijoms, taip pat nuomininkai, kuriems suteikti kiti būstai, iškeldinus juos iš religinėms bendruomenėms ar bendrijoms grąžintų būstų;
7) atvejais, kurie yra nustatyti Lietuvos Respublikos piliečių nuosavybės teisių į išlikusį nekilnojamąjį turtą atkūrimo įstatyme ir (arba) kituose teisės aktuose, susijusiuose su jo įgyvendinimu.“

### x021c82d417b
Tool says: a time limit has passed.
Details: terminas 1998-07-01 ankstesnis už priėmimo datą 2020-06-25 | limit: 1998-07-01, adopted: 2020-06-25
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS PARAMOS BŪSTUI ĮSIGYTI AR IŠSINUOMOTI ĮSTATYMO NR. XII-1215 25 STRAIPSNIO PAKEITIMO ĮSTATYMAS

### x760143871e4
Tool says: a time limit has passed.
Details: terminas 1998-07-01 ankstesnis už priėmimo datą 2020-06-25 | limit: 1998-07-01, adopted: 2020-06-25
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS PARAMOS BŪSTUI ĮSIGYTI AR IŠSINUOMOTI ĮSTATYMO NR. XII-1215 25 STRAIPSNIO PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos metrologijos įstatymas
Citing article, whole:
12 straipsnis. Notifikuotosios įstaigos
1. Lietuvos Respublikoje įregistruotas juridinis asmuo, siekiantis būti paskirtas atlikti matavimo priemonės atitikties įvertinimą pagal techniniuose reglamentuose nustatytus reikalavimus, turi:
1) būti apsidraudęs civilinės atsakomybės draudimu;
2) turėti už matavimo priemonės atitikties įvertinimą atsakingus darbuotojus, turinčius techninių ir profesinių žinių bei tinkamos patirties atliekant atitikties įvertinimo užduotis, kurioms atlikti jis siekia būti paskirtas;
3) užtikrinti Lietuvos Respublikoje įregistruoto juridinio asmens vadovo, valdymo organo narių ir darbuotojų, atsakingų už matavimo priemonės atitikties įvertinimo atlikimą, nešališkumą;
4) turėti technines galimybes, tinkamas patalpas ir kitą infrastruktūrą, reikalingą matavimo priemonės atitikties įvertinimo procedūroms atlikti;
5) turėti parengtus procedūrų, pagal kurias atliekamas matavimo priemonės atitikties įvertinimas, taip pat pagal kurias užtikrinamas užduočių, kurias jis siekia atlikti kaip notifikuotoji įstaiga, ir kitų jo atliekamų užduočių atskyrimas, aprašymus;
6) turėti parengtus procedūrų, pagal kurias jis savo veiklą galėtų vykdyti tinkamai atsižvelgdamas į savo dydį, veiklos sektorių ir veiklos struktūrą, vertinamos matavimo priemonės technologijos sudėtingumą ir tai, ar matavimo priemonių gamyba yra masinė, ar serijinė, aprašymus;
>>> 7) atitikti kitus techniniuose reglamentuose ir šio straipsnio [[2 dalyje]] nurodyta tvarka Lietuvos Respublikoje įregistruotiems juridiniams asmenims, siekiantiems būti paskirtiems atlikti matavimo priemonės atitikties įvertinimą, nustatytus reikalavimus.
2. Šio straipsnio 1 dalyje nurodytus reikalavimus atitinkančios įstaigos notifikuojamos Europos Komisijai, kitoms Europos Sąjungos valstybėms narėms ir Europos ekonominės erdvės valstybėms, jų notifikavimas stabdomas ir atšaukiamas Lietuvos Respublikos Vyriausybės nustatyta tvarka.

### df54b2f6a89e
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 12 str. 1 d. 7 p. siunčia į 12 str. 2 d., o 12 str. 2 d. ( metrologijos įstatymas) siunčia atgal į 12 str. 1 d.
Reference: „2 dalyje“ at 12 str. 1 d. 7 p.
The other provision (12 str. 2 d.): Šio straipsnio 1 dalyje nurodytus reikalavimus atitinkančios įstaigos notifikuojamos Europos Komisijai, kitoms Europos Sąjungos valstybėms narėms ir Europos ekonominės erdvės valstybėms, jų notifikavimas stabdomas ir atšaukiamas Lietuvos Respublikos Vyriausybės nustatyta tvarka.
Adopted / register number of the citing law: Lietuvos Respublikos metrologijos įstatymas

---

## Lietuvos Respublikos alkoholio kontrolės įstatymas
Citing article, long: the part in question whole, the rest shortened:
17 straipsnis. Alkoholio produktų pardavimo, įsigijimo, laikymo ir gabenimo reikalavimai
1. Lietuvos Respublikoje parduoti draudžiama:
1) alkoholio produktus be Lietuvos Respublikos Vyriausybės ar jos įgaliotos institucijos nustatyta tvarka išduotų alkoholio produktų atitiktį patvirtinančių dokumentų;
2) alkoholio produktus, kurie neįrašyti į licencijas juos gaminti, importuoti, parduoti, ir alkoholio produktus neturint juridinę galią turinčių privalomų tų produktų įsi […]
3) alkoholinius gėrimus, išskyrus alų, alaus mišinius su nealkoholiniais gėrimais ir natūralios fermentacijos sidrą, kurių tūrinė etilo alkoholio koncentracija neviršija  […]
4) alkoholinius gėrimus, kurie pagaminti naudojant ne žemės ūkio kilmės etilo alkoholį;
5) alkoholio produktus, kurių saugos ir (ar) kokybės rodikliai neatitinka Lietuvos Respublikoje galiojančių reikalavimų;
6) alkoholinius gėrimus, kurių ženklinimas neatitinka Lietuvos Respublikoje galiojančių reikalavimų;
7) falsifikuotus alkoholio produktus;
8) naminius alkoholinius gėrimus, ūkininkų teikiamus sertifikuoti tradicinių alkoholinių gėrimų pavyzdžius bei pagamintus tradicinius alkoholinius gėrimus;
9) etilo alkoholį fiziniams asmenims, išskyrus nedenatūruotą žemės ūkio kilmės etilo alkoholį, parduodamą fiziniams asmenims vaistinėse Lietuvos Respublikos sveikatos aps […]
10) kontrabandinius alkoholio produktus;
11) alkoholio produktus neturint Lietuvos Respublikos Vyriausybės nustatyta tvarka išduotos licencijos;
12) alkoholio produktus neturint prekybos (sandėliavimo) vietoje juridinę galią turinčių privalomų tų produktų įsigijimo arba gabenimo dokumentų egzemplioriaus.
2. Įmonėms, Europos juridiniams asmenims ir jų filialams, užsienio juridinių asmenų atstovybėms Lietuvos Respublikoje, ūkininkams laikyti, gabenti Lietuvos Respublikoje draudžiama:
1) alkoholio produktus be Lietuvos Respublikos Vyriausybės ar jos įgaliotos institucijos nustatyta tvarka išduotų alkoholio produktų atitiktį patvirtinančių dokumentų;
2) alkoholio produktus, kurie neįrašyti į licencijas juos gaminti, importuoti, parduoti, ir alkoholio produktus neturint juridinę galią turinčių privalomų tų produktų įsigijimo arba gabenimo dokumentų;
3) alkoholinius gėrimus, išskyrus alų, alaus mišinius su nealkoholiniais gėrimais ir natūralios fermentacijos sidrą, kurio tūrinė etilo alkoholio koncentracija neviršija 8,5 procento, ūkininkų teikiamus sertifikuoti tradicinių alkoholinių gėrimų pavyzdžius bei pagamintus tradicinius alkoholinius gėrimus, nepaženklintus Lietuvos Respublikos Vyriausybės nustatyta tvarka specialiais ženklais – banderolėmis;
4) alkoholinius gėrimus, kurie pagaminti naudojant ne žemės ūkio kilmės etilo alkoholį;
5) alkoholinius gėrimus, kurių ženklinimas neatitinka Lietuvos Respublikoje galiojančių reikalavimų;
6) falsifikuotus alkoholio produktus;
7) naminius alkoholinius gėrimus, išskyrus ūkininkų teikiamus sertifikuoti tradicinių alkoholinių gėrimų pavyzdžius, laikomus tik ūkininkų kaimo turizmo sodybose ir gabenamus tik sertifikavimo tikslu, ir pagamintus tradicinius alkoholinius gėrimus, laikomus tik ūkininkų kaimo turizmo sodybose;
8) kontrabandinius alkoholio produktus;
>>> 9) alkoholio produktus, neturint Lietuvos Respublikos Vyriausybės nustatyta tvarka išduotos alkoholio produktų gamybos, importo, didmeninės ar mažmeninės prekybos licencijos, išskyrus šio straipsnio [[3 dalyje]] nustatytus atvejus;
10) alkoholio produktus neturint prekybos (sandėliavimo) vietoje ir (ar) jų gabenimo metu juridinę galią turinčių privalomų tų produktų įsigijimo arba gabenimo dokumentų egzemplioriaus;
11) alkoholinius gėrimus atidarytoje pakuotėje automobilių salonuose.
3. Šio straipsnio 2 dalies 9 punkte nustatyti reikalavimai netaikomi:
1) alkoholiniams gėrimams, kuriuos laiko ir gabena įmonės, naudojančios šiuos gėrimus kaip žaliavą, įmonės, Europos juridiniai asmenys ir jų filialai, užsienio juridinių  […]
2) etilo alkoholiui, kurį laiko ir gabena įmonės, turinčios licencijas importuoti žemės ūkio kilmės etilo alkoholį;
3) žaliavoms, kurias laiko ir gabena įmonės, turinčios licencijas gaminti alkoholio produktus, taip pat įmonės, naudojančios sidro, vynuogių, vaisių ir uogų vyno žaliavas […]
4) alkoholiniams tirpalams, kuriuos laiko ir gabena įmonės, naudojančios alkoholinius tirpalus gamybos reikmėms, taip pat įmonės, kurios verčiasi mažmenine prekyba alkoho […]
5) alkoholio produktams, kuriuos, turėdami juridinę galią turinčius privalomus tų produktų įsigijimo arba gabenimo dokumentus, laiko ar gabena transportavimo paslaugas te […]
6) alkoholiniams gėrimams, kuriuos laiko ir gabena laivų valdytojai ir orlaivių savininkai (ar naudotojai), tiekiantys alkoholinius gėrimus kaip atsargas savo laivams ar  […]
7) etilo alkoholiui, naudojamam gamybos (įskaitant Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo reikalavimus atitinkančių biodegalų ir (ar) biodegal […]
4. Fiziniams asmenims draudžiama Lietuvos Respublikoje įsigyti alkoholinius gėrimus, teisės aktų nustatyta tvarka nepaženklintus specialiais ženklais – banderolėmis. Fizi […]
5. Įmonėms, turinčioms licencijas gaminti alkoholio produktus, verstis didmenine prekyba jais, taip pat įmonėms, Europos juridiniams asmenims ir jų filialams, turintiems  […]
6. Įmonėms, turinčioms licencijas verstis didmenine prekyba alkoholiniais gėrimais, Lietuvos Respublikoje leidžiama juos įsigyti tik iš įmonių, turinčių licencijas versti […]
7. Licencijas verstis mažmenine prekyba alkoholiniais gėrimais turinčioms įmonėms, Europos juridiniams asmenims ir jų filialams Lietuvos Respublikoje leidžiama įsigyti al […]
7^1. Licencijų verstis didmenine prekyba alkoholio produktais ar licencijų verstis mažmenine prekyba alkoholiniais gėrimais turėtojai savo turimose licencijose nurodytus  […]
8. Įmonėms, turinčioms licencijas verstis alkoholio produktų gamyba, leidžiama juos parduoti:
1) įmonėms, turinčioms licencijas verstis didmenine ar mažmenine prekyba alkoholiniais gėrimais, Europos juridiniams asmenims ir jų filialams, turintiems licencijas verst […]
2) įmonėms, naudojančioms šiuos gėrimus kaip žaliavą;
3) Lietuvos Respublikos Vyriausybės ar jos įgaliotos institucijos nustatyta tvarka įmonėms, Europos juridiniams asmenims ir jų filialams, užsienio juridinių asmenų atstov […]
4) kitų Europos ekonominės erdvės valstybių ir Turkijos ūkio subjektams;
5) laivų valdytojams ir orlaivių savininkams (ar naudotojams), tiekiantiems alkoholinius gėrimus kaip atsargas savo laivams ar orlaiviams, vežantiems keleivius tarptautin […]
9. Įmonėms, turinčioms licencijas gaminti etilo alkoholį arba verstis didmenine prekyba juo, leidžiama jį parduoti:
1) Lietuvos Respublikos Vyriausybės nustatyta tvarka įmonėms, Europos juridiniams asmenims ir jų filialams, naudojantiems etilo alkoholį gamybos, techninėms, medicinos, v […]
2) įmonėms, turinčioms licencijas verstis didmenine prekyba juo;
3) kitų Europos ekonominės erdvės valstybių ir Turkijos ūkio subjektams.
10. Įmonėms, turinčioms licencijas gaminti žaliavas arba verstis didmenine prekyba jomis, leidžiama jas parduoti:
1) įmonėms, turinčioms licencijas gaminti alkoholio produktus, licencijas verstis didmenine prekyba žaliavomis;
2) įmonėms, naudojančioms sidro, vynuogių, vaisių ir uogų vyno žaliavas actui gaminti;
3) kitų Europos ekonominės erdvės valstybių ir Turkijos ūkio subjektams.
11. Įmonėms, turinčioms licencijas gaminti alkoholinius tirpalus arba verstis didmenine prekyba jais, leidžiama juos (supilstytus į didesnę negu 20 mililitrų vienkartinę  […]
1) įmonėms, naudojančioms alkoholinius tirpalus gamybos reikmėms;
2) įmonėms, turinčioms licencijas verstis didmenine prekyba alkoholiniais tirpalais;
3) kitų Europos ekonominės erdvės valstybių ir Turkijos ūkio subjektams.
12. Įmonėms, turinčioms licencijas gaminti alkoholio produktus ir licencijas verstis didmenine prekyba jais, taip pat leidžiama šiuos produktus ir eksportuoti.
13. Įmonėms, Europos juridiniams asmenims ir jų filialams, nustatyta tvarka įsigijusiems etilo alkoholio gamybos, techninėms, medicinos, veterinarijos reikmėms arba moksl […]
14. Turgavietes administruojantys fiziniai asmenys, Lietuvos Respublikoje įsteigtų juridinių asmenų vadovai, užsienio juridinių asmenų ar jų filialų vadovai arba jų įgali […]
15. Įmonėms, turinčioms licencijas gaminti alkoholio produktus, verstis didmenine prekyba jais, taip pat įmonėms, Europos juridiniams asmenims ir jų filialams, turintiems […]

### 6e29117d72bb
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 17 str. 2 d. 9 p. siunčia į 17 str. 3 d., o 17 str. 3 d. ( alkoholio kontrolės įstatymas) siunčia atgal į 17 str. 2 d. 9 p.
Reference: „3 dalyje“ at 17 str. 2 d. 9 p.
The other provision (17 str. 3 d.): Šio straipsnio 2 dalies 9 punkte nustatyti reikalavimai netaikomi:
Adopted / register number of the citing law: Lietuvos Respublikos alkoholio kontrolės įstatymas

---

## LIETUVOS RESPUBLIKOS PAREIGŪNŲ IR KARIŲ VALSTYBINIŲ PENSIJŲ ĮSTATYMO NR. I-693 1, 3, 6, 7, 12 IR 16 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, whole:
7 straipsnis. Įstatymo įsigaliojimas ir taikymas
1. Šis įstatymas įsigalioja 2020 m. liepos 1 d.
2. Šio įstatymo 6 straipsnio 2 dalies nuostatos taikomos pareigūnų ir karių valstybinės pensijos gavėjams, kuriems paskirtos pareigūnų ir karių valstybinės pensijos, tačiau tarnybos Lietuvos Respublikos vadovybės apsaugos tarnyboje stažas nebuvo įskaitytas kaip tarnybos laikas pensijai skirti.
>>> 3. Tarnyba, įstaiga, karinis padalinys, kuriuose pareigūnų ir karių valstybinės pensijos gavėjas tarnavo paskiausiai, ne vėliau kaip per 3 mėnesius nuo asmens (jo mirties atveju – jo įpėdinių) prašymo gavimo dienos Lietuvos Respublikos pareigūnų ir karių valstybinių pensijų įstatymo 12 straipsnio 1 dalyje nurodytai pareigūnų ir karių valstybines pensijas skiriančiai institucijai (toliau – pensijas skirianti institucija) perduoda duomenis apie šio asmens šio įstatymo 3 straipsnyje išdėstytoje Pareigūnų ir karių valstybinių pensijų įstatymo 6 straipsnio 1 dalyje nurodytos tarnybos laiką Lietuvos Respublikos vadovybės apsaugos tarnyboje nuo 1990 m. balandžio 11 d. iki 1990 m. birželio 7 d.
4. Pensijas skirianti institucija, gavusi šio straipsnio 3 dalyje nurodytus duomenis, iki šio įstatymo įsigaliojimo paskirtas pareigūnų ir karių valstybines pensijas perskaičiuoja nuo šio įstatymo įsigaliojimo dienos.
5. Perskaičiuojant pareigūno ar kario valstybinės pensijos dydį, taikomi darbo užmokesčio dydžiai, pagal kuriuos buvo apskaičiuota pareigūno ar kario valstybinė pensija.
6. Dėl šio straipsnio 4 dalyje nurodyto perskaičiavimo susidariusį paskirtosios ir, jeigu buvo ar turi būti taikomas ribojimas, apribotos pagal Lietuvos Respublikos valstybinių pensijų įstatymo 3 straipsnio 3 dalį pareigūnų ir karių valstybinių pensijų dydžių skirtumą (toliau – pensijų skirtumas) apskaičiuoja ir išmoka Valstybinio socialinio draudimo fondo valdybos prie Socialinės apsaugos ir darbo ministerijos įgaliota Valstybinio socialinio draudimo fondo administravimo įstaiga (toliau – pensijas mokanti įstaiga).
7. Pensijų skirtumas išmokamas nereikalaujant iš pareigūnų ir karių valstybinių pensijų gavėjų pateikti prašymą. Pensijų skirtumas asmenims, kuriems pareigūnų ir karių valstybinių pensijų mokėjimas yra nutrauktas (sustabdytas), išmokamas, kai jie pensijas mokančiai įstaigai pateikia prašymą dėl pensijų skirtumo išmokėjimo ir teisės aktų nustatytais būdais patvirtina savo tapatybę. Pensijų skirtumas asmenims, kuriems paveldėjimo tvarka pereina (perėjo) mirusio pareigūnų ir karių valstybinės pensijos gavėjo turtas, išmokamas, kai jie pensijas mokančiai įstaigai pateikia prašymą dėl pensijų skirtumo, priklausiusio mirusiajam, išmokėjimo, asmens tapatybės dokumentą ar teisės aktų nustatyta tvarka patvirtintą asmens tapatybės dokumento kopiją ir paveldėjimo teisės liudijimą.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
Respublikos Prezidentas Gitanas Nausėda

### xbf9598a7735
Tool says: a time limit has passed.
Details: terminas 1990-06-07 ankstesnis už priėmimo datą 2020-05-07 | limit: 1990-06-07, adopted: 2020-05-07
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS PAREIGŪNŲ IR KARIŲ VALSTYBINIŲ PENSIJŲ ĮSTATYMO NR. I-693 1, 3, 6, 7, 12 IR 16 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
214 straipsnis. Rašytinio klausimo ir paklausimo pateikimas
>>> 1. Rašytinius klausimus ir paklausimus užregistruoja Seimo posėdžių sekretoriatas ir persiunčia atitinkamam pareigūnui.
2. Seimo Pirmininkas Seimo posėdžio metu informuoja Seimą apie iki posėdžio įregistruotus naujus Seimo narių rašytinius klausimus ir paklausimus, taip pat apie gautus atsakymus raštu.
3. Informacija apie Seimo narių rašytinius klausimus ir paklausimus Vyriausybei, valstybės institucijoms ir šių atsakymus į Seimo narių paklausimus skelbiama Seimo interneto svetainėje.
4. Rašytinio klausimo ar paklausimo teikėjas turi nurodyti konkretų pareigūną, į kurį jis kreipiasi.
5. Paklausimo teikėjas turi teisę bet kuriuo metu savo paklausimą atšaukti.

### ffcfe20fe6f5
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Seimo posėdžių sekretoriatas“, kuri paskutinį teisės aktą registre priėmė 2012-06-15
Register: „Lietuvos Respublikos Seimo posėdžių sekretoriatas“ adopted 131 acts, the first 2008-05-28, the last 2012-06-15.
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

---

## Lietuvos Respublikos 2016 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
12 straipsnis. Vyriausybės ir kitų institucijų teisės vykdant biudžetą
1. Vyriausybei arba jos įgaliotai institucijai suteikiama teisė:
1) paskirstyti tradicinių Lietuvos bažnyčių ir religinių organizacijų vadovybėms lėšas, numatytas Finansų ministerijos asignavimuose tradicinių Lietuvos religinių bendruo […]
2) paskirstyti pagal asignavimų valdytojus ir investicijų projektus (investicijų projektų įgyvendinimo programas) Valstybės investicijų 2016–2018 metų programoje 2016 met […]
3) paskirstyti savivaldybėms Finansų ministerijos asignavimuose numatytas lėšas 2015 metais savivaldybių negautoms pajamoms padengti;
4) paskirstyti Europos Sąjungos ir kitos tarptautinės finansinės paramos programų ir projektų įgyvendinimo užtikrinimo programai skirtus asignavimus pagal valstybės biudž […]
5) perskirstyti Europos Sąjungos ir kitos tarptautinės finansinės paramos programoms (priemonėms), projektams ir subsidijų schemoms valstybės biudžete numatytus Europos S […]
6) perskirstyti Europos Sąjungos struktūrinių fondų lėšomis finansuotų finansų inžinerijos priemonių arba finansinių instrumentų grįžusias lėšas, grąžintas asignavimų val […]
7) perskirstyti valstybės biudžeto asignavimus tarp asignavimų valdytojų, jų programų, investavimo sričių, valstybės funkcijų ir ekonominės klasifikacijos straipsnių paga […]
8) Teisėjų tarybos teikimu ne dažniau kaip kartą per ketvirtį perskirstyti valstybės biudžeto asignavimus, numatytus šio įstatymo 3 priede, tarp teismų, atsižvelgiant į t […]
9) paskirstyti asignavimų valdytojams Finansų ministerijos šio straipsnio 4 dalies 1 punkte nustatytiems tikslams pasiskolintas lėšas;
10) perskirstyti Lietuvos Respublikos krašto apsaugos ministerijos (toliau – Krašto apsaugos ministerija) asignavimus turtui, įskaitant ginklus, karinę įrangą ir karines  […]
11) paskirstyti asignavimų valdytojams ir savivaldybėms Finansų ministerijos asignavimuose numatytas lėšas minimaliajai mėnesinei algai padidinti, Lietuvos Respublikos va […]
2. Valstybės institucijoms ir įstaigoms, nurodytoms šio įstatymo 4 priede, suteikiama teisė perskirstyti specialias tikslines dotacijas tarp savivaldybių ir tarp speciali […]
3. Valstybės institucijoms ir įstaigoms, nurodytoms šio įstatymo 5 priede, suteikiama teisė perskirstyti šio įstatymo 5 priede nurodytas prognozuojamas valstybės biudžeto […]
4. Finansų ministerijai suteikiama teisė:
1) skolintis valstybės vardu esant poreikiui ir laikantis Vyriausybės grynojo skolinių įsipareigojimų pokyčio limito: su valstybės skola susijusioms išlaidoms apmokėti; s […]
2) leisti įmokėtų biudžetinių įstaigų pajamų, valstybės biudžeto pajamų iš mokesčių dalies ir kitų lėšų, įstatymais ir kitais teisės aktais skiriamų programoms finansuoti […]
3) kompensuoti nustatyta tvarka Lietuvos Respublikos atstovų kelionių į Europos Sąjungos Tarybos darbo organų susitikimus išlaidas iš šiam tikslui Finansų ministerijos as […]
4) kompensuoti nustatyta tvarka 2009–2014 metų Europos ekonominės erdvės ir Norvegijos finansinių mechanizmų programų operatorių ir kitų susijusių institucijų atstovų kom […]
>>> 5. Švietimo ir mokslo ministerijai suteikiama teisė:
>>> 1) paskirstyti pagal aukštąsias mokyklas Švietimo ir mokslo ministerijos asignavimuose numatytas lėšas, skirtas studentų, 2016 metais priimamų studijuoti pagal pirmosios pakopos, vientisųjų, antrosios pakopos ir laipsnio nesuteikiančių studijų programas, ir tiksliniu būdu valstybės finansuojamų studijų programų studentų studijų ir kitoms išlaidoms;
>>> 2) Vyriausybės patvirtintoje metodikoje nustatyta tvarka perskirstyti specialią tikslinę dotaciją mokinio (klasės, grupės) krepšeliui finansuoti tarp savivaldybių, taip pat tarp savivaldybių ir Švietimo ir mokslo ministerijos ir atvirkščiai;
>>> 3) Švietimo ir mokslo ministerijos nustatyta tvarka paskirstyti pagal savivaldybes ir valstybines bendrojo ugdymo mokyklas Švietimo ir mokslo ministerijos asignavimuose numatytas lėšas, skirtas išlaidoms, susijusioms su valstybinių ir savivaldybių mokyklų bendrojo ugdymo mokytojų skaičiaus optimizavimu, apmokėti.
6. Krašto apsaugos ministerijai, suderinus su Finansų ministerija, suteikiama teisė:
1) perskirstyti asignavimus išlaidoms ir juos naudoti turtui, įskaitant ginklus, karinę įrangą ir karines atsargas, įsigyti ir investicijų projektams, jeigu tai būtina na […]
2) perskirstyti asignavimus turtui įsigyti ir juos naudoti investicijų projektams, jeigu tai būtina nacionaliniam saugumui užtikrinti ar tarptautiniams įsipareigojimams v […]
3) naudoti paliekamus 3 mėnesių išlaidų dydžio pereinamuosius 2015 metų lėšų likučius, esančius tarptautinių operacijų karinio vieneto, dislokuoto užsienio valstybėje, są […]
4) naudoti 2015 metais planuotas, bet nepanaudotas valstybės biudžeto asignavimų sumas pagal su užsienio tiekėjais sudarytas sutartis dėl investicijų projektų, ginklų ir  […]
7. Lietuvos Respublikos aplinkos ministerijai (toliau – Aplinkos ministerija) suteikiama teisė įgalioti Lietuvos Respublikos aplinkos ministerijos Aplinkos projektų valdy […]
8. Lietuvos Respublikos susisiekimo ministerijai (toliau – Susisiekimo ministerija) suteikiama teisė:
1) įgalioti Transporto investicijų direkciją vykdyti lėšų susigrąžinimą pagal įgyvendintas asignavimų valdytojo programas, kuriose buvo numatytos lėšos 2000–2006 metų San […]
2) įgalioti Informacinės visuomenės plėtros komitetą prie Susisiekimo ministerijos priimti sprendimus dėl projektų finansavimo, vykdyti lėšų mokėjimą ir susigrąžinimą įgy […]
3) skirti iš Kelių priežiūros ir plėtros programos lėšų 70 000 tūkst. eurų „Valstybinės reikšmės žvyrkelių asfaltavimo kelių atkarpoms, jungiančioms asfaltuotus kelių ruo […]
>>> 9. Lietuvos Respublikos kultūros ministerijai (toliau – Kultūros ministerija), Švietimo ir mokslo ministerijai ir Lietuvos Respublikos užsienio reikalų ministerijai (toliau – Užsienio reikalų ministerija) suteikiama teisė teikti dotacijas užsienio subjektams užsienio lietuvių, jų bendruomenių, organizacijų ir įstaigų kultūros, švietimo veiklai finansuoti, tautiniam tapatumui išsaugoti, lietuvių kultūrai puoselėti ir pristatyti pasauliui, bendruomeniškumui stiprinti, prisidėti užtikrinant lietuvių kultūrai reikšmingo paveldo užsienyje priežiūrą, įsitraukimo į Lietuvos politinį, visuomeninį, ekonominį, kultūrinį gyvenimą ir kitai veiklai finansuoti iš Kultūros ministerijos, Švietimo ir mokslo ministerijos ir Užsienio reikalų ministerijos asignavimuose numatytų lėšų.
>>> 10. Lietuvos Respublikos ūkio ministerijai (toliau – Ūkio ministerija) suteikiama teisė skirti lėšas investuotojams, vykdant įsipareigojimus, nustatytus investicijų sutartyse, sudarytose vadovaujantis Lietuvos Respublikos investicijų įstatymo 13 straipsnio 1 dalies 6 punktu, iš Ūkio ministerijos asignavimuose tam tikslui numatytų lėšų.
11. Užsienio reikalų ministerijai, suderinus su Finansų ministerija ir kai dėl to nėra pažeidžiamos šio įstatymo 19 straipsnio nuostatos, suteikiama teisė naudoti palieka […]
12. Asignavimų valdytojams, suderinus su Finansų ministerija, suteikiama teisė Europos Sąjungos ir kitos tarptautinės finansinės paramos lėšų viršplanines įmokas į biudže […]

### b02a509b1a34
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos ūkio ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-31
Register: „Lietuvos Respublikos ūkio ministerija“ adopted 4849 acts, the first 1997-01-21, the last 2018-12-31.
Adopted / register number of the citing law: Lietuvos Respublikos 2016 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

### b10d8f51db3f
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2016 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

### 6162eb910272
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2016 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

### 71f78dd5d8f6
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2016 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

### 948442b217ed
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2016 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

### c8576caa81ab
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2016 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

---

## Geležinkelių transporto kodeksas
Citing article, long: the part in question whole, the rest shortened:
29^1 straipsnis. Paraiškų skirti viešosios geležinkelių infrastruktūros pajėgumus pateikimas, nagrinėjimas ir paraiškų skirti viešosios geležinkelių infrastruktūros pajėgumus ar dalies šiomis paraiškomis prašomų viešosios geležinkelių infrastruktūros pajėgumų atšaukimas
1. Paraiškas skirti viešosios geležinkelių infrastruktūros pajėgumus, tarp jų ir pajėgumus daugiau kaip vienos valstybės geležinkelių tinkle, pareiškėjai gali pateikti vi […]
>>> 2. Jeigu pareiškėjai pateikia paraiškas skirti viešosios geležinkelių infrastruktūros pajėgumus daugiau kaip vienos valstybės geležinkelių tinkle, viešosios geležinkelių infrastruktūros valdytojas, prieš pradėdamas rengti pirminį tarnybinio traukinių tvarkaraščio projektą, kreipiasi į tų valstybių geležinkelių infrastruktūros valdytojus, geležinkelių infrastruktūros valdytojo funkcijas vykdančias įmones ar pajėgumus skiriančias įstaigas, kad jie patvirtintų galimybę kirsti atitinkamos valstybės sieną, išskyrus atvejus, kai galimybė kirsti atitinkamos valstybės sieną yra suderinta viešosios geležinkelių infrastruktūros valdytojui šio Kodekso [[29^7 straipsnio 6 dalyje]] nustatyta tvarka nustačius preliminarias tarptautines traukinio linijas krovinių vežimo tarptautiniais maršrutais paslaugoms teikti.
3. Dėl viešosios geležinkelių infrastruktūros pajėgumų skyrimo krovinių vežimo koridoriuose pagal Reglamentą (ES) Nr. 913/2010 pareiškėjai gali kreiptis tiesiogiai į subj […]
4. Paraiškos skirti viešosios geležinkelių infrastruktūros pajėgumus formą, kartu su paraiška teikiamų dokumentų, patvirtinančių teisės aktuose nustatytų reikalavimų gele […]
5. Jeigu pareiškėjas su viešosios geležinkelių infrastruktūros valdytoju yra sudaręs bendrąjį susitarimą, paraiškos skirti viešosios geležinkelių infrastruktūros pajėgumu […]
6. Viešosios geležinkelių infrastruktūros valdytojas, nustatęs, kad paraiškoje skirti viešosios geležinkelių infrastruktūros pajėgumus nurodyti ne visi reikiami duomenys  […]
7. Viešosios geležinkelių infrastruktūros valdytojas ne vėliau kaip per 20 darbo dienų nuo prašymo sudaryti naudojimosi viešąja geležinkelių infrastruktūra sutartį gavimo […]
8. Viešosios geležinkelių infrastruktūros valdytojas priima sprendimą atsisakyti nagrinėti pateiktą paraišką skirti viešosios geležinkelių infrastruktūros pajėgumus, jeig […]
9. Pareiškėjas likus ne mažiau kaip 7 mėnesiams iki tarnybinio traukinių tvarkaraščio įsigaliojimo dienos turi teisę raštu informuoti viešosios geležinkelių infrastruktūr […]
10. Viešosios geležinkelių infrastruktūros valdytojas privalo saugoti nagrinėjant paraiškas skirti viešosios geležinkelių infrastruktūros pajėgumus, šio Kodekso 29^5 stra […]
29^2^ straipsnis. Tarnybinio traukinių tvarkaraščio rengimas, įsigaliojimas ir keitimas
1. Viešosios geležinkelių infrastruktūros valdytojas, prieš pradėdamas rengti pirminį tarnybinio traukinių tvarkaraščio projektą, savo nustatyta ir Tinklo nuostatuose nur […]
2. Identifikavęs šio straipsnio 1 dalyje nurodytas traukinio linijas ir (ar) laiko intervalus, viešosios geležinkelių infrastruktūros valdytojas į rengiamą pirminį tarnyb […]
1) preliminarios tarptautinės traukinio linijos krovinių vežimo tarptautiniais maršrutais paslaugoms teikti, nustatytos pagal šio Kodekso 29^7 straipsnio 6 dalį;
2) traukinio linijos, būtinos nuvykti į viešosios geležinkelių infrastruktūros techninės priežiūros darbų atlikimo vietą ir parvykti iš jos, ir (ar) laiko intervalas šiem […]
3) traukinio linijos keleivių, bagažo vežimo tarptautiniais maršrutais paslaugoms ir keleivių, bagažo vežimo tranzitu paslaugoms teikti;
4) traukinio linijos keleivių, bagažo vežimo vietiniais maršrutais paslaugoms teikti;
5) traukinio linijos krovinių vežimo tarptautiniais maršrutais paslaugoms ir krovinių vežimo tranzitu paslaugoms teikti;
6) traukinio linijos krovinių vežimo vietiniais maršrutais paslaugoms teikti;
7) traukinio linijos šio Kodekso 28 straipsnio 3 dalyje nurodytų įmonių geležinkelių riedmenims važiuoti į geležinkelių infrastruktūros objektų statybos, remonto ir (ar)  […]
8) rezervinės traukinio linijos paskutinės minutės paraiškoms tenkinti.
3. Jeigu rengiant pirminį tarnybinio traukinių tvarkaraščio projektą yra žinomas traukinio linijų viešosios geležinkelių infrastruktūros techninės priežiūros darbams atli […]
4. Viešosios geležinkelių infrastruktūros valdytojas, rengdamas pirminį tarnybinio traukinių tvarkaraščio projektą, savo nustatyta ir Tinklo nuostatuose nurodyta tvarka į […]
5. Siekdamas skirti viešosios geležinkelių infrastruktūros pajėgumus pagal visas gautas paraiškas skirti viešosios geležinkelių infrastruktūros pajėgumus, viešosios gelež […]
6. Viešosios geležinkelių infrastruktūros valdytojas, parengęs pirminį tarnybinio traukinių tvarkaraščio projektą, likus ne mažiau kaip 5 mėnesiams iki tarnybinio traukin […]
7. Suinteresuotieji asmenys, gavę pirminio tarnybinio traukinių tvarkaraščio projekto išrašus ar šio straipsnio 6 dalyje nurodytą informaciją, savo pastabas ir (ar) pasiū […]
8. Viešosios geležinkelių infrastruktūros valdytojas nevertina suinteresuotųjų asmenų pastabų ir (ar) pasiūlymų dėl pirminio tarnybinio traukinių tvarkaraščio projekto, k […]
9. Viešosios geležinkelių infrastruktūros valdytojas, įvertinęs suinteresuotųjų asmenų pastabas ir (ar) pasiūlymus dėl pirminio tarnybinio traukinių tvarkaraščio projekto […]
10. Tarnybinis traukinių tvarkaraštis įsigalioja kiekvienų metų gruodžio mėnesio antrojo šeštadienio 24 val. 00 min. Viešosios geležinkelių infrastruktūros valdytojas šio […]
11. Viešosios geležinkelių infrastruktūros valdytojas likus ne mažiau kaip 35 kalendorinėms dienoms iki tarnybinio traukinių tvarkaraščio įsigaliojimo dienos privalo pare […]
29^3^ straipsnis. Paraiškų skirti viešosios geležinkelių infrastruktūros pajėgumus, kuriomis prašoma skirti tuos pačius viešosios geležinkelių infrastruktūros pajėgumus,  […]
1. Viešosios geležinkelių infrastruktūros valdytojas, siekdamas suteikti teisę visiems paraiškas skirti viešosios geležinkelių infrastruktūros pajėgumus pateikusiems pare […]
2. Viešosios geležinkelių infrastruktūros valdytojas visiems derinimo procedūroje dalyvaujantiems pareiškėjams raštu ar elektroninių ryšių priemonėmis pateikia informacij […]
1) tuos pačius viešosios geležinkelių infrastruktūros pajėgumus, kurių prašo ir visi kiti pareiškėjai, perpildytoje viešosios geležinkelių infrastruktūros dalyje;
2) pareiškėjams perpildytoje viešosios geležinkelių infrastruktūros dalyje preliminariai planuojamus skirti viešosios geležinkelių infrastruktūros pajėgumus taikant prior […]
3) alternatyvias traukinio linijas, siūlomas skirti tame pačiame maršrute;
4) tų pačių viešosios geležinkelių infrastruktūros pajėgumų skyrimo tvarką, prioriteto taisykles ir jų taikymą.
3. Šio straipsnio 2 dalyje nurodyta informacija pareiškėjams teikiama neatskleidžiant paraiškas skirti tuos pačius viešosios geležinkelių infrastruktūros pajėgumus pateik […]
4. Paraiškos skirti viešosios geležinkelių infrastruktūros pajėgumus, kuriomis prašoma skirti tuos pačius viešosios geležinkelių infrastruktūros pajėgumus, derinamos vieš […]
5. Ginčų, kurie kyla derinimo procedūros metu, sprendimo tvarką parengia ir Tinklo nuostatuose nurodo viešosios geležinkelių infrastruktūros valdytojas. Sprendimas dėl gi […]
6. Jeigu derinimo procedūros metu viešosios geležinkelių infrastruktūros valdytojas negali patenkinti visų prašymų skirti viešosios geležinkelių infrastruktūros pajėgumus […]
7. Perpildyta paskelbtos viešosios geležinkelių infrastruktūros dalyje viešosios geležinkelių infrastruktūros pajėgumai skiriami taikant prioriteto taisykles, kurias susi […]
29^4^ straipsnis. Viešosios geležinkelių infrastruktūros pajėgumų analizė ir pajėgumų didinimo planas
1. Viešosios geležinkelių infrastruktūros valdytojas per 6 mėnesius po tam tikros viešosios geležinkelių infrastruktūros dalies paskelbiamo perpildyta dienos atlieka vieš […]
2. Atlikdamas viešosios geležinkelių infrastruktūros pajėgumų analizę, viešosios geležinkelių infrastruktūros valdytojas nustato priežastis, dėl kurių tam tikra viešosios […]
3. Viešosios geležinkelių infrastruktūros valdytojas ne vėliau kaip per 6 mėnesius nuo viešosios geležinkelių infrastruktūros pajėgumų analizės atlikimo dienos, pasikonsu […]
4. Pajėgumų didinimo plane nurodoma:
1) atitinkamos viešosios geležinkelių infrastruktūros dalies perpildymo priežastys;
2) numatomos vežimo geležinkelių transportu plėtros kryptys;
3) viešosios geležinkelių infrastruktūros plėtros apribojimai;
4) galimybės padidinti viešosios geležinkelių infrastruktūros pajėgumus atitinkamoje viešosios geležinkelių infrastruktūros dalyje ir su tuo susijusios išlaidos, taip pat […]
5) remiantis ekonominės naudos analize, numatomos priemonės, kurių būtina imtis siekiant padidinti viešosios geležinkelių infrastruktūros pajėgumus atitinkamoje viešosios […]
29^5^ straipsnis. Paskutinės minutės paraiškų ir pavėluotų paraiškų pateikimas ir nagrinėjimas
1. Pareiškėjas po tarnybinio traukinių tvarkaraščio, kurio galiojimo laikotarpiu būtų naudojami prašomi viešosios geležinkelių infrastruktūros pajėgumai, parengimo ir lai […]
2. Paraiškos skirti viešosios geležinkelių infrastruktūros pajėgumus, pateiktos likus mažiau kaip 8 mėnesiams, tačiau ne mažiau kaip 3 mėnesiams iki tarnybinio traukinių  […]
3. Tuo atveju, kai pareiškėjas prašo patvirtinti jo pateiktos paskutinės minutės paraiškos ar pavėluotos paraiškos pateikimo faktą, viešosios geležinkelių infrastruktūros […]
4. Pareiškėjas, kuris nėra geležinkelio įmonė (vežėjas), kartu su paskutinės minutės paraiška arba pavėluota paraiška arba likus ne mažiau kaip 3 mėnesiams iki tarnybinio […]
5. Pareiškėjas, kuriam skirti viešosios geležinkelių infrastruktūros pajėgumai buvo panaikinti vienu iš šio Kodekso 29^6 straipsnio 5 dalies 1, 2 ar 4 punktuose nustatytų […]
6. Viešosios geležinkelių infrastruktūros valdytojas paskutinės minutės paraiškų ir pavėluotų paraiškų, pateiktų nesilaikant šio straipsnio 1 ir 2 dalyse nustatytų termin […]
7. Viešosios geležinkelių infrastruktūros valdytojas, nustatęs, kad paskutinės minutės paraiškoje nurodyti ne visi reikiami duomenys ir (ar) kartu su paskutinės minutės p […]
8. Viešosios geležinkelių infrastruktūros valdytojas, atlikdamas paskutinės minutės paraiškos vertinimą, turi teisę elektroninių ryšių priemonėmis pareiškėjui siūlyti kit […]
9. Jeigu vertinant paskutinės minutės paraišką nustatoma, kad yra pateikta kita (kitos) paskutinės minutės paraiška (paraiškos), pagal kurią (kurias) prašoma skirti tuos  […]
10. Pavėluotų paraiškų vertinimas turi būti pradėtas ne vėliau kaip per 10 darbo dienų nuo visų sprendimų dėl viešosios geležinkelių infrastruktūros pajėgumų skyrimo paga […]
11. Jeigu vertinant pavėluotą paraišką nustatoma, kad yra pateikta kita (kitos) pavėluota (pavėluotos) paraiška (paraiškos), pagal kurią (kurias) prašoma skirti tuos pači […]
12. Jeigu pareiškėjai pateikia paskutinės minutės ar pavėluotas paraiškas, kuriomis prašoma skirti viešosios geležinkelių infrastruktūros pajėgumų daugiau kaip vienos val […]
13. Paskutinės minutės paraiškos ir pavėluotos paraiškos formą, kartu su šiomis paraiškomis teikiamų dokumentų, patvirtinančių teisės aktuose nustatytų reikalavimų geleži […]
29^6^ straipsnis. Viešosios geležinkelių infrastruktūros pajėgumų skyrimas, atsisakymas juos skirti, skirtų viešosios geležinkelių infrastruktūros pajėgumų panaikinimas
1. Viešosios geležinkelių infrastruktūros valdytojas sprendimą skirti viešosios geležinkelių infrastruktūros pajėgumus ar atsisakyti juos skirti priima likus ne mažiau ka […]
2. Sprendimą atsisakyti skirti viešosios geležinkelių infrastruktūros pajėgumus viešosios geležinkelių infrastruktūros valdytojas priima, jeigu:
1) geležinkelio įmonė (vežėjas) nepateikia viešosios geležinkelių infrastruktūros valdytojui dokumentų, pagrindžiančių, kad bus laikomasi šio Kodekso 28 straipsnio 1 ir 2 […]
2) paaiškėja, kad dėl šio Kodekso 29 straipsnio 7 dalyje nurodytos sąlygos naudojimosi viešąja geležinkelių infrastruktūra sutartis negali būti sudaryta arba kad atlikus  […]
3) prašomų viešosios geležinkelių infrastruktūros pajėgumų nėra ir pareiškėjas nesutinka, kad jam būtų skirti kiti viešosios geležinkelių infrastruktūros valdytojo siūlom […]
4) prašomi viešosios geležinkelių infrastruktūros pajėgumai taikant prioriteto taisykles buvo skirti kitam pareiškėjui;
5) esami viešosios geležinkelių infrastruktūros pajėgumai neatitinka paraiškoje skirti viešosios geležinkelių infrastruktūros pajėgumus nurodytų charakteristikų;
6) viešosios geležinkelių infrastruktūros valdytojas yra nustatęs, kad pareiškėjas yra pažeidęs šio Kodekso 29 straipsnio 2 dalyje nustatytą draudimą paskirtus viešosios  […]
7) šio Kodekso 29^1 straipsnio 2 dalyje nustatyta tvarka negaunama kitų valstybių geležinkelių infrastruktūros valdytojų, geležinkelių infrastruktūros valdytojo funkcijas […]
8) pareiškėjas šio Kodekso 29^1 straipsnio 1 dalyje ir 29^5 straipsnio 4 dalyje nustatyta tvarka nenurodo jo interesais veiksiančios geležinkelio įmonės (vežėjo);
9) šio Kodekso 29^2 straipsnio 3 dalyje nustatytu atveju viešosios geležinkelių infrastruktūros valdytojas neturi kitų viešosios geležinkelių infrastruktūros pajėgumų;
10) šio Kodekso 29^2 straipsnio 9 dalyje nustatytu atveju negaunama pareiškėjo sutikimo dėl galutiniame tarnybinio traukinių tvarkaraščio projekte numatytų viešosios gele […]
11) šio Kodekso 29 straipsnio 5 dalyje nustatytu atveju su pareiškėju, kuris nėra geležinkelio įmonė (vežėjas), nesudaroma sutartis dėl viešosios geležinkelių infrastrukt […]
3. Sprendimas atsisakyti skirti viešosios geležinkelių infrastruktūros pajėgumus pagal paskutinės minutės paraišką priimamas šio straipsnio 2 dalies 1–3 ir 5–8 punktuose  […]
1) pareiškėjo prašomi skirti viešosios geležinkelių infrastruktūros pajėgumai, vadovaujantis šio Kodekso 29^5 straipsnio 8 dalimi, buvo skirti kitam pareiškėjui;
2) esami viešosios geležinkelių infrastruktūros pajėgumai neatitinka pareiškėjo pateiktoje paskutinės minutės paraiškoje nurodytų charakteristikų;
3) šio Kodekso 29 straipsnio 5^ dalyje nustatytu atveju su pareiškėju, kuris nėra geležinkelio įmonė (vežėjas), nesudaroma sutartis dėl viešosios geležinkelių infrastrukt […]
4. Sprendimas atsisakyti skirti viešosios geležinkelių infrastruktūros pajėgumus pagal pavėluotas paraiškas priimamas šio straipsnio 2 dalies 1–3 ir 5–9 punktuose nurodyt […]
1) pareiškėjo prašomi skirti viešosios geležinkelių infrastruktūros pajėgumai, vadovaujantis šio Kodekso 29^5 straipsnio 11 dalimi, buvo skirti kitam pareiškėjui;
2) likusių laisvų viešosios geležinkelių infrastruktūros pajėgumų nėra ir Tinklo nuostatuose nurodyta tvarka pareiškėjas, kuriam skirti viešosios geležinkelių infrastrukt […]
5. Viešosios geležinkelių infrastruktūros valdytojas priima sprendimą panaikinti skirtus viešosios geležinkelių infrastruktūros pajėgumus, jeigu:
1) paaiškėja, kad geležinkelio įmonė (vežėjas), pareiškėjo interesais veikianti geležinkelio įmonė (vežėjas) nesilaiko šio Kodekso 28 straipsnio 1 ir 2 dalyse nustatytų n […]
2) paaiškėja, kad dėl šio Kodekso 29 straipsnio 7 dalyje nurodytos sąlygos naudojimosi viešąja geležinkelių infrastruktūra sutartis negali būti sudaryta arba kad atlikus  […]
3) viešosios geležinkelių infrastruktūros valdytojas nustato, kad pareiškėjas yra pažeidęs šio Kodekso 29 straipsnio 2 dalyje nustatytą draudimą paskirtus viešosios gelež […]
4) pažeidžiama užmokesčio už minimalųjį prieigos paketą mokėjimo tvarka – viešosios geležinkelių infrastruktūros valdytojui įspėjus pareiškėją ir nustačius jam papildomą  […]
5) perpildytoje viešosios geležinkelių infrastruktūros dalyje pareiškėjas antrą kalendorinį mėnesį iš eilės naudoja mažiau viešosios geležinkelių infrastruktūros pajėgumų […]
6) perpildytoje viešosios geležinkelių infrastruktūros dalyje pareiškėjui šios dalies 5 punkte numatytu pagrindu vieną kartą buvo panaikinti viešosios geležinkelių infras […]
7) neįmanoma naudotis pareiškėjui skirtais viešosios geležinkelių infrastruktūros pajėgumais dėl nenumatytų viešosios geležinkelių infrastruktūros pajėgumų apribojimų, ku […]
8) pareiškėjui skirti viešosios geležinkelių infrastruktūros pajėgumai yra reikalingi kariniams kroviniams ir negabaritiniams kroviniams, kurių vežimas yra būtinas ypatin […]
6. Viešosios geležinkelių infrastruktūros valdytojas, priėmęs sprendimą panaikinti skirtus viešosios geležinkelių infrastruktūros pajėgumus, informaciją apie dėl šių pajė […]
7. Viešosios geležinkelių infrastruktūros valdytojas apie priimtą sprendimą skirti viešosios geležinkelių infrastruktūros pajėgumus, atsisakyti juos skirti arba panaikint […]
29^7^ straipsnis. Bendradarbiavimas, kai viešosios geležinkelių infrastruktūros pajėgumai skiriami daugiau kaip vienos Europos Sąjungos valstybės narės geležinkelių tinkl […]
1. Viešosios geležinkelių infrastruktūros valdytojas turi bendradarbiauti su kitų Europos Sąjungos valstybių narių geležinkelių infrastruktūros valdytojais ar viešosios g […]
2. Kol pradedamos konsultacijos dėl tarnybinio traukinių tvarkaraščio projekto, viešosios geležinkelių infrastruktūros valdytojas susitaria su kitų Europos Sąjungos valst […]
3. Bendradarbiavimo procedūros nustatomos siekiant tarptautiniu lygiu koordinuoti viešosios geležinkelių infrastruktūros pajėgumų skyrimą, kai dalyvauja Europos Sąjungos  […]
4. Posėdžiuose, taip pat atliekant kitus veiksmus, kuriais siekiama sudaryti sąlygas skirti viešosios geležinkelių infrastruktūros pajėgumus daugiau kaip vienos Europos S […]
5. Kai viešosios geležinkelių infrastruktūros pajėgumai skiriami daugiau kaip vienos Europos Sąjungos valstybės narės geležinkelių tinkle, viešosios geležinkelių infrastr […]
6. Viešosios geležinkelių infrastruktūros valdytojas, likus ne mažiau kaip 11 mėnesių iki tarnybinio traukinių tvarkaraščio įsigaliojimo dienos, bendradarbiaudamas su kit […]

### 816991cde8b6
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 29^1 str. 2 d. siunčia į 29^7 str. 6 d., o 29^7 str. 6 d. ( geležinkelių transporto kodekso patvirtinimo, įsi) siunčia atgal į 29^1 str.
Reference: „29^7 straipsnio 6 dalyje“ at 29^1 str. 2 d.
The other provision (29^7 str. 6 d.): 913/2010 nustatyta tvarka nustato preliminarias tarptautines traukinio linijas, o prireikus sudaryti geresnes sąlygas vežti krovinius geležinkelių transportu, gali siūlyti nustatyti tarptautines traukinio linijas, kurių pareiškėjai gali prašyti pateikdami paraiškas šio Kodekso 29^1 straipsnyje ir Tinklo nuostatuose nurodyta tvarka.
Adopted / register number of the citing law: Lietuvos Respublikos geležinkelių transporto kodekso patvirtinimo, įsigaliojimo ir taikymo įstatymas. Geležinkelių transporto kodeksas

---

## LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 ST
Citing article, long: the part in question whole, the rest shortened:
19 straipsnis. 41 straipsnio pakeitimas
1. Pakeisti 41 straipsnio 2 dalį ir ją išdėstyti taip:
„2. Įgyvendinant šio straipsnio 1 dalies 1 punkte nurodytą remiamojo įdarbinimo priemonę, darbdaviams, įdarbinusiems Užimtumo tarnybos siųstus asmenis, nurodytus šio įsta […]
1) 75 procentai draudžiamųjų pajamų, kai įdarbinami šio įstatymo 25 straipsnio 1 punkte nurodyti asmenys arba dirba šio įstatymo 25 straipsnio 11 punkte nurodyti asmenys;
2) 60 procentų draudžiamųjų pajamų, kai įdarbinami šio įstatymo 25 straipsnio 2 punkte nurodyti asmenys arba dirba šio įstatymo 25 straipsnio 12 punkte nurodyti asmenys;
3) 50 procentų draudžiamųjų pajamų, kai įdarbinami šio įstatymo 25 straipsnio 3–9 punktuose nurodyti asmenys arba dirba šio įstatymo 25 straipsnio 13 punkte nurodyti asme […]
2. Pakeisti 41 straipsnio 3 dalį ir ją išdėstyti taip:
„3. Darbdaviams, dėl Lietuvos Respublikos Vyriausybės paskelbtos ekstremaliosios situacijos ir karantino paskelbtos prastovos metu išlaikantiems darbo vietas šio įstatymo […]
3. Pakeisti 41 straipsnio 5 dalį ir ją išdėstyti taip:
„5. Asmuo, dalyvavęs šio straipsnio 1 dalies 1 punkte nurodytoje priemonėje, negali būti pakartotinai siunčiamas dalyvauti šioje priemonėje pas tą patį darbdavį, išskyrus […]
1) šio įstatymo 25 straipsnio 1 ir 11 punktuose nurodytus asmenis;
2) šio įstatymo 25 straipsnio 2 ir 12 punktuose nurodytus asmenis, jeigu bendra subsidijos darbo užmokesčiui mokėjimo tam pačiam darbdaviui už šį asmenį trukmė neviršija  […]
4. Pakeisti 41 straipsnio 6 dalį ir ją išdėstyti taip:
„6. Darbdaviai, kuriems, įgyvendinus šio straipsnio 1 dalies 1 punkte nurodytą remiamojo įdarbinimo priemonę, šio straipsnio 2 dalyje nurodytos subsidijos darbo užmokesči […]
5. Pakeisti 41 straipsnio 10 dalies nuostatą iki dvitaškio ir ją išdėstyti taip:
„10. Šio straipsnio 2 dalyje nurodytos subsidijos darbo užmokesčiui mokėjimas, kai įdarbinami šio įstatymo 25 straipsnio 1–9 punktuose nurodyti asmenys arba dirba šio įst […]
6. Pakeisti 41 straipsnio 10 dalies 10 punktą ir jį išdėstyti taip:
„10) jeigu darbdaviui paskirta bauda už šio įstatymo 56, 56^1,^ 57, 58 ar 59^1 straipsnyje nurodytą pažeidimą;“.
7. Pakeisti 41 straipsnio 10 dalies 11 punktą ir jį išdėstyti taip:
„11) jeigu darbdavio vadovui ar kitam atsakingam asmeniui paskirta administracinė nuobauda pagal Lietuvos Respublikos administracinių nusižengimų kodeksą už nelegalų darb […]
8. Pakeisti 41 straipsnio 10 dalies 12 punktą ir jį išdėstyti taip:
>>> „12) jeigu subsidija darbo užmokesčiui buvo mokama ilgiau kaip 36 mėnesius ir pasikeitė asmens dalyvumo lygis (iki 2023 m. gruodžio 31 d. – darbingumo lygis) arba neįgalumo lygis – jam nustatytas didesnis kaip 30 procentų dalyvumo lygis (iki 2023 m. gruodžio 31 d. – 30 procentų darbingumo lygis) arba vidutinio ar lengvo neįgalumo lygis (iki 2023 m. gruodžio 31 d. – vidutinis ar lengvas neįgalumo lygis);“.
9. Pakeisti 41 straipsnio 10 dalies 13 punktą ir jį išdėstyti taip:
>>> „13) jeigu subsidija darbo užmokesčiui buvo mokama ilgiau kaip 6 mėnesius ir pasikeitė asmens dalyvumo lygis (iki 2023 m. gruodžio 31 d. – darbingumo lygis) arba neįgalumo lygis – jam nustatytas didesnis kaip 45 procentų dalyvumo lygis (iki 2023 m. gruodžio 31 d. – 45 procentų darbingumo lygis) arba lengvo neįgalumo lygis (iki 2023 m. gruodžio 31 d. – lengvas neįgalumo lygis);“.
10. Papildyti 41 straipsnio 10 dalį 14 punktu:
„14) jeigu darbdavys nebeatitinka Europos Sąjungos valstybės pagalbos taisyklėse nustatytų reikalavimų ar juos pažeidžia.“
11. Pakeisti 41 straipsnio 11 dalies nuostatą iki dvitaškio ir ją išdėstyti taip:
„11. Šio straipsnio 3 dalyje nurodytos subsidijos darbo užmokesčiui mokėjimas, kai darbo vietos išlaikomos šio įstatymo 25 straipsnio 10 punkte nurodytiems užimtiems asme […]
12. Pakeisti 41 straipsnio 11 dalies 9 punktą ir jį išdėstyti taip:
„9) jeigu darbdaviui paskirta bauda už šio įstatymo 56, 56^1, 57, 58 ar 59^1 straipsnyje nurodytą pažeidimą;“.
13. Pakeisti 41 straipsnio 11 dalies 10 punktą ir jį išdėstyti taip:
„10) jeigu darbdavio vadovui ar kitam atsakingam asmeniui paskirta administracinė nuobauda pagal Lietuvos Respublikos administracinių nusižengimų kodeksą už nelegalų darb […]
14. Pakeisti 41 straipsnio 12 dalies 7 punktą ir jį išdėstyti taip:
„7) jeigu darbdaviui paskirta bauda už šio įstatymo 56, 56^1, 57, 58 ar 59^1 straipsnyje nurodytą pažeidimą;“.
15. Pakeisti 41 straipsnio 12 dalies 8 punktą ir jį išdėstyti taip:
„8) jeigu darbdavio vadovui ar kitam atsakingam asmeniui paskirta administracinė nuobauda pagal Lietuvos Respublikos administracinių nusižengimų kodeksą už nelegalų darbą […]
16. Papildyti 41 straipsnio 12 dalį 9 punktu:
„9) jeigu darbdavys nebeatitinka Europos Sąjungos valstybės pagalbos taisyklėse nustatytų reikalavimų ar juos pažeidžia.“

### x919d1194faf
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-05-16 | limit: 2023-12-31, adopted: 2024-05-16
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 STRAIPSNIŲ, IV SKYRIAUS PAKEITIMO IR ĮSTAT

### x55bbb821d76
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-05-16 | limit: 2023-12-31, adopted: 2024-05-16
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 STRAIPSNIŲ, IV SKYRIAUS PAKEITIMO IR ĮSTAT

### xab8e99f03f3
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-05-16 | limit: 2023-12-31, adopted: 2024-05-16
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 STRAIPSNIŲ, IV SKYRIAUS PAKEITIMO IR ĮSTAT

### xd320a7bbbe0
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-05-16 | limit: 2023-12-31, adopted: 2024-05-16
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 STRAIPSNIŲ, IV SKYRIAUS PAKEITIMO IR ĮSTAT

### x47bac73ca9d
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-05-16 | limit: 2023-12-31, adopted: 2024-05-16
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 STRAIPSNIŲ, IV SKYRIAUS PAKEITIMO IR ĮSTAT

### x78322debce1
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-05-16 | limit: 2023-12-31, adopted: 2024-05-16
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 STRAIPSNIŲ, IV SKYRIAUS PAKEITIMO IR ĮSTAT

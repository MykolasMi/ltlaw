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

## Lietuvos Respublikos kelių transporto kodeksas
Citing article, long: the part in question whole, the rest shortened:
8^1 straipsnis. Licencijos (licencijos kopijos) vežti keleivius ir (arba) krovinius išdavimas, licencijos (licencijos kopijos) galiojimo sustabdymas, licencijos (licencijos kopijos) galiojimo sustabdymo panaikinimas, licencijos (licencijos kopijos) galiojimo panaikinimas
1. Šio kodekso 8 straipsnio 2 dalies 1–5 punktuose nurodytas licencijas siekiantis gauti vežėjas privalo atitikti Reglamento (EB) Nr. 1071/2009 3 straipsnio 1 dalyje nuro […]
2. Sprendimas dėl licencijos (licencijos kopijos) išdavimo ar atsisakymo ją išduoti priimamas per 20 darbo dienų nuo Vyriausybės tvirtinamose kelių transporto veiklos lic […]
3. Licencijos išduodamos dešimčiai metų. Licencijos kopijos galioja iki licencijos galiojimo laiko pabaigos.
4. Lietuvos Respublikoje registruotas vežėjas, pageidaujantis gauti šio kodekso 8 straipsnio 2 dalies 1–5 punktuose nurodytą licenciją ir ją gavęs, visą laikotarpį, kol t […]
5. Transporto vadybininkas gali vadovauti ne daugiau kaip dviejų skirtingų vežėjų, kurie bendrai turi ne daugiau kaip 30 licencijos kopijų, profesinei vežimo kelių transp […]
6. Licencijos (licencijų kopijos) neišduodamos bet kuriuo iš toliau nurodytų atvejų:
1) pateikiami ne visi arba nustatytų reikalavimų neatitinkantys ar neteisingai užpildyti dokumentai ir vežėjas neįvykdo Transporto saugos administracijos reikalavimo per  […]
2) dokumentuose pateikti klaidingi duomenys ir vežėjas neįvykdo Transporto saugos administracijos reikalavimo per jos nustatytą terminą pašalinti šiuos trūkumus;
3) vežėjas neatitinka Reglamento (EB) Nr. 1071/2009 3 straipsnio 1 dalyje nurodytų reikalavimų (kai vežėjas turi šio kodekso 8 straipsnio 2 dalies 4 ir 5 punktuose nurody […]
4) vežėjo licencijos galiojimas buvo panaikintas pagal šio straipsnio 9 dalies 5 punktą; licencija neišduodama vienus metus nuo turėtos licencijos galiojimo panaikinimo d […]
5) yra sustabdytas bent vienos licencijos kopijos galiojimas vadovaujantis šio straipsnio 10 dalimi (nauja licencijos kopija neišduodama 3 mėnesius nuo administracinio sp […]
>>> 7. Paaiškėjus, kad vežėjas nebeatitinka bent vieno iš Reglamento (EB) Nr. 1071/2009 3 straipsnyje nustatytų reikalavimų (kai vežėjas turi šio kodekso [[8 straipsnio 4 dalies 4 ir 5 punktuose]] nurodytas licencijas, Reglamento (EB) Nr. 1071/2009 3 straipsnio 1 dalies c punkte nustatyto reikalavimo atitikti nereikia) ar netenkina bent vienos iš Reglamento (EB) Nr. 1071/2009 5 straipsnyje, 6 straipsnio 1 dalyje, 7 straipsnio 1 dalyje (kai vežėjas turi šio kodekso 8 straipsnio 4 dalies 4 ir 5 punktuose nurodytas licencijas, Reglamento (EB) Nr. 1071/2009 3 straipsnio 1 dalies c punkte nustatyto reikalavimo atitikti nereikia) ir 8 straipsnio 1 dalyje nurodytų sąlygų ar šio kodekso 8 straipsnio 6 dalyje nurodytos sąlygos, ar bent vienos iš šio kodekso 8 straipsnio 7 dalyje nurodytų sąlygų, vežėjas ne vėliau kaip per 3 darbo dienas įspėjamas apie galimą licencijos galiojimo sustabdymą ir jam suteikiamas Vyriausybės tvirtinamose kelių transporto veiklos licencijavimo taisyklėse nustatytas terminas trūkumams pašalinti. Paaiškėjus, kad vežėjas tik iš dalies netenkina Reglamento (EB) Nr. 1071/2009 7 straipsnio 1 dalyje nurodytų sąlygų (kai vežėjas turi šio kodekso 8 straipsnio 4 dalies 4 ir 5 punktuose nurodytas licencijas, Reglamento (EB) Nr. 1071/2009 3 straipsnio 1 dalies c punkte nustatyto reikalavimo atitikti nereikia), jis ne vėliau kaip per 3 darbo dienas įspėjamas apie galimą dalies licencijos kopijų, kurių skaičius priklauso nuo to, kiek vežėjas neatitinka nurodytos sąlygos, galiojimo sustabdymą ir jam suteikiamas Vyriausybės tvirtinamose kelių transporto veiklos licencijavimo taisyklėse nustatytas terminas trūkumams pašalinti.
8. Licencijos galiojimas sustabdomas:
1) iki trūkumų pašalinimo dienos, bet ne ilgiau kaip 12 mėnesių, jeigu vežėjas, gavęs šio straipsnio 7 dalyje nurodytą įspėjimą apie galimą licencijos galiojimo sustabdym […]
2) iki vežėjo nepriekaištingos reputacijos atgavimo dienos.
9. Licencijos galiojimas panaikinamas bet kuriuo iš toliau nurodytų pagrindų:
1) vežėjas pateikia prašymą panaikinti licencijos galiojimą;
2) vežėjas, kuris yra fizinis asmuo, miršta;
3) vežėjas likviduojamas, baigia savo veiklą ar bankrutuoja;
4) vežėjas, kurio licencijos galiojimas yra sustabdytas šio straipsnio 8 dalies 1 punkte nurodytais pagrindais, per 12 mėnesių nuo administracinio sprendimo sustabdyti li […]
5) paaiškėja Reglamento (EB) Nr. 1072/2009 7 straipsnio 2 dalyje ar Reglamento (EB) Nr. 1073/2009 21 straipsnyje nurodyti atvejai.
10. Vienos licencijos kopijos galiojimas sustabdomas iki trūkumų pašalinimo dienos, bet ne ilgiau kaip 12 mėnesių, jeigu vežėjas, gavęs šio straipsnio 7 dalyje nurodytą į […]
11. Vienos licencijos kopijos galiojimas panaikinamas bet kuriuo iš toliau nurodytų pagrindų:
1) vežėjas pateikia prašymą panaikinti licencijos kopijos galiojimą;
2) vežėjas, kurio licencijos kopijos galiojimas yra sustabdytas šio straipsnio 10 dalyje nurodytu pagrindu, per 12 mėnesių nuo administracinio sprendimo sustabdyti licenc […]
3) paaiškėja sunkiausias pažeidimas, nurodytas 2016 m. kovo 18 d. Komisijos reglamento (ES) 2016/403, kuriuo Europos Parlamento ir Tarybos reglamentas (EB) Nr. 1071/2009  […]
12. Sustabdžius licencijos galiojimą, laikoma, kad yra sustabdytas ir visų licencijos kopijų galiojimas. Panaikinus licencijos sustabdymo galiojimą, sustabdomas ir licenc […]
13. Jeigu licencijos kopijos galiojimas buvo panaikintas šio straipsnio 11 dalies 3 punkte nurodytu pagrindu, vežėjas dėl naujos licencijos kopijos gali kreiptis ne anksč […]
14. Pasikeitus į licenciją (licencijos kopiją) įrašytiems duomenims, vežėjas per 5 darbo dienas privalo informuoti Transporto saugos administraciją apie licencijų (licenc […]
15. Kai reikia pakeisti Reglamento (EB) Nr. 1071/2009 16 straipsnio 2 dalies pirmosios pastraipos a ir b punktuose nurodytus duomenis, Transporto saugos administracija tu […]

Cited law (Lietuvos Respublikos kelių transporto kodeksas), 8 straipsnis today:
8 straipsnis. Profesinės vežimo kelių transportu veiklos licencijavimas
1. Profesinę vežimo kelių transportu veiklą gali vykdyti tik vežėjai, turintys šio straipsnio 2 dalyje nurodytą galiojančią licenciją ar leidimą.
2. Licencijų ir leidimų rūšys:
1) Lietuvos Respublikoje išduota Bendrijos licencija vežti keleivius, kuria suteikiama teisė vežti keleivius už atlygį autobusais tarptautiniais maršrutais ir Lietuvos Respublikos teritorijoje;
2) Lietuvos Respublikoje išduota Bendrijos licencija vežti krovinius, kuria suteikiama teisė vežti krovinius už atlygį tarptautiniais maršrutais ir Lietuvos Respublikos teritorijoje krovininėmis kelių transporto priemonėmis, kurių didžiausioji leidžiamoji masė, įskaitant priekabą (puspriekabę), didesnė kaip 3,5 tonos;
3) Lietuvos Respublikoje išduota Bendrijos licencija vežti krovinius, kuria suteikiama teisė vežti krovinius už atlygį tarptautiniais maršrutais krovininėmis kelių transporto priemonėmis, kurių didžiausioji leidžiamoji masė, įskaitant priekabą (puspriekabę), didesnė kaip 2,5 tonos, bet ne didesnė kaip 3,5 tonos;
4) Lietuvos Respublikoje išduota licencija vežti keleivius, kuria suteikiama teisė vežti keleivius už atlygį autobusais Lietuvos Respublikos teritorijoje;
5) Lietuvos Respublikoje išduota licencija vežti krovinius, kuria suteikiama teisė vežti krovinius už atlygį Lietuvos Respublikos teritorijoje krovininėmis kelių transporto priemonėmis, kurių didžiausioji leidžiamoji masė, įskaitant priekabą (puspriekabę), didesnė kaip 3,5 tonos;
6) Lietuvos Respublikoje išduotas leidimas vykdyti keleivių vežimo už atlygį lengvaisiais automobiliais taksi veiklą;
7) Lietuvos Respublikoje išduotas leidimas vykdyti keleivių vežimo už atlygį lengvaisiais automobiliais pagal užsakymą veiklą.
3. Šio straipsnio 1 dalyje nurodyta licencija ar leidimas nereikalingi:
1) įmonėms, teikiančioms keleivių vežimo kelių transportu paslaugas ne komerciniais tikslais arba kurioms keleivių vežimas kelių transportu nėra pagrindinė veikla; laikoma, kad įmonės vykdoma keleivių vežimo veikla nėra pagrindinė, kai įmonė taip pat teikia kitas socialines paslaugas arba įmonė yra kelionių organizatorė, teikianti keleivių vežimo paslaugą pagal turizmo paslaugų rinkinį; socialinės paslaugos suprantamos taip, kaip nustatyta Lietuvos Respublikos socialinių paslaugų įstatyme, o turizmo paslaugų rinkinys – kaip nustatyta Lietuvos Respublikos turizmo įstatyme;
2) įmonėms, kurios profesinei vežimo kelių transportu veiklai vykdyti naudoja tik motorines transporto priemones, kurių didžiausias leidžiamas greitis neviršija 40 km/h;
3) Reglamento (EB) Nr. 1072/2009 1 straipsnio 5 dalyje nurodytais atvejais.
4. Šio straipsnio 2 dalies 1–5 punktuose nurodytą galiojančią licenciją turinčiam vežėjui, išskyrus šio straipsnio 7 dalyje numatytus atvejus, išduodamos licencijos kopijos, kurios turi būti naudojamos vykdant profesinę vežimo kelių transportu veiklą. Laikoma, kad licencijos kopija yra naudojama, kai Lietuvos vežėjų informacinėje sistemoje ji yra susieta su konkrečia vežėjo kelių transporto priemone. Šio straipsnio 2 dalies 1–5 punktuose nurodytą licenciją turintys vežėjai neturi teisės perleisti suteiktos teisės vykdyti licencijuojamą veiklą ir licencijų kopijų kitiems asmenims. Priekaboms ir puspriekabėms licencijų kopijų nereikia.
5. Viena galiojanti licencijos kopija naudojama vienai konkrečiai kelių transporto priemonei, kuri yra įregistruota Lietuvos Respublikoje, turi transporto priemonės bendrojo naudojimo valstybinio registracijos numerio ženklus ir kuri valdoma ar naudojama vežėjo nuosavybės, patikėjimo teise ar pagal išperkamosios nuomos, nuomos ar lizingo sutartį ar kitais teisėtais pagrindais neterminuotai arba laikinai, jeigu transporto priemonės valdymą patvirtinančiame dokumente nustatytas ribotas jos valdymo terminas, neteikiant vairavimo ar techninės priežiūros paslaugos.
6. Šio straipsnio 2 dalies 2 ir 3 punktuose nurodytą galiojančią licenciją turintis vežėjas gali turėti ne daugiau kaip 5 vairuotojus kiekvienai kelių transporto priemonei, turinčiai galiojančią licencijos kopiją.
7. Šio straipsnio 2 dalies 2 ir 3 punktuose nurodytą galiojančią licenciją turintis vežėjas gali naudoti krovinines transporto priemones, kurias jis išsinuomoja iš kitų Europos Sąjungos valstybių narių teritorijose įsisteigusių įmonių, su sąlyga, kad:
1) jos yra įregistruotos arba pradėtos naudoti pagal bet kurios Europos Sąjungos valstybės narės teisės aktų nuostatas ir turi galiojančią licencijos kopiją;
2) jos nuomojamos be vairuotojo;
3) per visą nuomos laikotarpį jomis naudosis tik vežėjas;
4) jos bus vairuojamos vežėjo darbuotojų;
5) jos sudarys ne daugiau kaip 25 procentus vežėjo naudojamų krovininių transporto priemonių, kurios turi galiojančią licencijos kopiją, parko tą dieną, kai vežėjas išsinuomotą transporto priemonę pradeda naudoti profesinei krovinių vežimo veiklai; tuo atveju, kai visą vežėjo naudojamų krovininių transporto priemonių, kurios turi galiojančią licencijos kopiją, parką sudaro daugiau kaip viena transporto priemonė ir mažiau kaip keturios transporto priemonės, vežėjas gali naudoti bent vieną tokią transporto priemonę
8. Šio straipsnio 2 dalies 2 ir 3 punktuose nurodytą galiojančią licenciją turintis vežėjas gali savo nuosavybės teise ar kitais teisėtais pagrindais valdomas ar naudojamas krovinines transporto priemones išnuomoti kitų Europos Sąjungos valstybių narių teritorijose įsisteigusioms įmonėms.

### a6abb33be058
Tool says: the cited place does not exist in the same law.
Details: „8 straipsnio 4 dalies 4 ir 5 punktuose“ → Lietuvos Respublikos kelių transporto kodeksas 8 str. 4 d. 4 p.
Reference: „8 straipsnio 4 dalies 4 ir 5 punktuose“ at 8^1 str. 7 d.

### 9a84e79c9b55
Tool says: the cited place does not exist in the same law.
Details: „8 straipsnio 4 dalies 4 ir 5 punktuose“ → Lietuvos Respublikos kelių transporto kodeksas 8 str. 4 d. 5 p.
Reference: „8 straipsnio 4 dalies 4 ir 5 punktuose“ at 8^1 str. 7 d.

### e0a93eafc72d
Tool says: the cited place does not exist in the same law.
Details: „8 straipsnio 4 dalies 4 ir 5 punktuose“ → Lietuvos Respublikos kelių transporto kodeksas 8 str. 4 d. 4 p.
Reference: „8 straipsnio 4 dalies 4 ir 5 punktuose“ at 8^1 str. 7 d.

### bbac0377fa99
Tool says: the cited place does not exist in the same law.
Details: „8 straipsnio 4 dalies 4 ir 5 punktuose“ → Lietuvos Respublikos kelių transporto kodeksas 8 str. 4 d. 5 p.
Reference: „8 straipsnio 4 dalies 4 ir 5 punktuose“ at 8^1 str. 7 d.

### ddce016f8a18
Tool says: the cited place does not exist in the same law.
Details: „8 straipsnio 4 dalies 4 ir 5 punktuose“ → Lietuvos Respublikos kelių transporto kodeksas 8 str. 4 d. 4 p.
Reference: „8 straipsnio 4 dalies 4 ir 5 punktuose“ at 8^1 str. 7 d.

### e38e4923e7fb
Tool says: the cited place does not exist in the same law.
Details: „8 straipsnio 4 dalies 4 ir 5 punktuose“ → Lietuvos Respublikos kelių transporto kodeksas 8 str. 4 d. 5 p.
Reference: „8 straipsnio 4 dalies 4 ir 5 punktuose“ at 8^1 str. 7 d.

---

## Lietuvos Respublikos geriamojo vandens tiekimo ir nuotekų tvarkymo įstatymas
Citing article, long: the part in question whole, the rest shortened:
3 straipsnis. Pagrindinės šio įstatymo sąvokos
1. Abonentas – fizinis arba juridinis asmuo, Lietuvos Respublikoje įsteigtas užsienio valstybės juridinio asmens ar kitos organizacijos padalinys, perkantys geriamojo van […]
2. Aglomeracija – urbanizuotose ar urbanizuojamose teritorijose esanti viešojo geriamojo vandens tiekimo ir nuotekų tvarkymo teritorija ar jos dalis, kurioje susidaro ar  […]
3. Asmuo – Lietuvos Respublikos ar užsienio valstybės fizinis asmuo, Lietuvos Respublikoje įsteigtas juridinis asmuo, užsienio valstybės juridinis asmuo arba organizacija […]
4. Bazinis nuotekų užterštumas – nuotekų teršalų koncentracija, atitinkanti didžiausią leidžiamą buitinių ir paviršinių nuotekų teršalų koncentraciją.
5. Centralizuotoji geriamojo vandens tiekimo sistema – geriamojo vandens tiekėjui ir nuotekų tvarkytojui arba viešajam geriamojo vandens tiekėjui ir nuotekų tvarkytojui,  […]
6. Centralizuotoji nuotekų surinkimo sistema – geriamojo vandens tiekėjui ir nuotekų tvarkytojui arba viešajam geriamojo vandens tiekėjui ir nuotekų tvarkytojui, arba reg […]
7. Didelė tarša – abonento išleidžiamose nuotekose geriamojo vandens tiekėjo ir nuotekų tvarkytojo arba viešojo geriamojo vandens tiekėjo ir nuotekų tvarkytojo, arba regi […]
8. Garantinis geriamojo vandens tiekėjas ir nuotekų tvarkytojas (toliau – garantinis vandens tiekėjas) – viešasis geriamojo vandens tiekėjas ir nuotekų tvarkytojas, iš an […]
9. Garantinis geriamojo vandens tiekimas ir nuotekų tvarkymas – geriamojo vandens tiekimas ir nuotekų tvarkymas, vykdomas garantinio geriamojo vandens tiekėjo ir nuotekų  […]
10. Geriamojo vandens apskaitos prietaisai – abonentų ir (arba) vartotojų sunaudoto geriamojo vandens kiekio matavimo priemonės, kurioms taikomas teisinis metrologinis re […]
11. Geriamojo vandens tiekėjas ir nuotekų tvarkytojas – juridinis asmuo, tiekiantis geriamąjį vandenį ir (arba) teikiantis nuotekų tvarkymo paslaugas ir turintis geriamoj […]
12. Geriamojo vandens tiekėjo ir nuotekų tvarkytojo veiklos planas (toliau – veiklos planas) – veiklos planavimo dokumentas, sudaromas ne trumpesniam kaip penkerių metų l […]
13. Geriamojo vandens tiekimas – geriamojo vandens tiekėjo ir nuotekų tvarkytojo arba viešojo geriamojo vandens tiekėjo ir nuotekų tvarkytojo, arba regioninio viešojo ger […]
14. Geriamojo vandens tiekimo infrastruktūra – statinių, įrenginių ir komunikacijų kompleksas (vandens išgavimo, ruošimo įrenginiai, siurblinės, vamzdynai, šuliniai, geri […]
15. Geriamojo vandens tiekimo ir (arba) nuotekų tvarkymo licencija (toliau – licencija) – valstybės institucijos išduodamas oficialus dokumentas, kuriuo juridiniam asmeni […]
16. Geriamojo vandens tiekimo ir (arba) nuotekų tvarkymo viešoji sutartis (toliau – viešoji sutartis) – geriamojo vandens tiekimo ir (arba) nuotekų tvarkymo, ir (arba) pa […]
17. Geriamojo vandens tiekimo ir nuotekų tvarkymo infrastruktūros plėtros planas (toliau – infrastruktūros plėtros planas) – specialiojo teritorijų planavimo dokumentas,  […]
18. Geriamojo vandens tiekimo ir nuotekų tvarkymo paslaugų bazinė kaina – penkerių metų reguliavimo laikotarpiui nustatyta geriamojo vandens tiekimo ir (arba) nuotekų (iš […]
19. Geriamojo vandens tiekimo ir vartojimo riba – geriamojo vandens tiekimo infrastruktūros vieta, kurioje baigiasi abonentui ar vartotojui nuosavybės teise priklausančio […]
20. Gyventojų ekvivalentas – sutartinis vienetas taršos nuotekomis šaltinio dydžiui išreikšti. Vienas gyventojų ekvivalentas reiškia taršos šaltinį, kuriame per parą susi […]
21. Individualiojo nuotekų tvarkymo įrenginiai – inžineriniai įrenginiai nuotekoms individualiai tvarkyti (surinkti, kaupti, valyti).
22. Individualus apsirūpinimas geriamuoju vandeniu – geriamojo vandens išgavimas iš požeminio vandens telkinių nuosavybės teise ar kitaip valdomais ir (arba) naudojamais  […]
23. Individualusis nuotekų tvarkymas – buityje, ūkio ar gamybinėje veikloje panaudoto vandens išleidimas į nuosavybės teise ar kitaip valdomus ir (arba) naudojamus nuotek […]
24. Nepertraukiamas geriamojo vandens tiekimas ir (arba) nuotekų tvarkymas – nuolatinis geriamojo vandens tiekimas ir (arba) nuotekų (išskyrus paviršines nuotekas) tvarky […]
25. Nuotekos – buityje, ūkio ar gamybinėje veikloje naudotas vanduo, taip pat kritulių ir kitoks (nuo teritorijų dangos ar transporto priemonių plovimo ir panašiai, išsky […]
26. Nuotekų apskaitos prietaisai – abonentų ir (arba) vartotojų išleistų nuotekų kiekio matavimo priemonės, kurioms taikomas teisinis metrologinis reglamentavimas ir paga […]
27. Nuotekų atidavimo riba – nuotekų tvarkymo infrastruktūros vieta, kurioje baigiasi abonentui ar vartotojui nuosavybės teise priklausančio ar kitaip valdomo ir (arba) n […]
28. Nuotekų transportavimo paslaugų teikimas – individualiųjų nuotekų ir (ar) valant nuotekas susidariusių atliekų (dumblo) surinkimas, transportavimas ir išleidimas į ge […]
29. Nuotekų tvarkymas – nuotekų surinkimas, laikymas, transportavimas, valymas, apskaita, tyrimas, išleidimas į aplinką ir (arba) valant susidariusių atliekų (dumblo) tva […]
30. Nuotekų tvarkymo informacinė sistema – individualiojo nuotekų tvarkymo įrenginių apskaitos ir kontrolės valstybės informacinė sistema.
31. Nuotekų tvarkymo infrastruktūra – statinių, įrenginių ir komunikacijų kompleksas, atskiros komplekso dalys, skirtos nuotekoms surinkti, laikyti, transportuoti, valyti […]
32. Nuotekų tvarkymo paslaugų teikimas – geriamojo vandens tiekėjo ir nuotekų tvarkytojo arba viešojo geriamojo vandens tiekėjo ir nuotekų tvarkytojo, arba regioninio vie […]
33. Nuotekų valymo ir (arba) kaupimo įrenginiai – įrenginiai, kuriais valomos ir (arba) kuriuose kaupiamos nuotekos.
34. Nuotekų valymo kaina už padidėjusią ir savitąją nuotekų taršą – konkretiems abonentams apskaičiuota papildoma kaina už nuotekų valymą, kai abonentų nuotekų teršalų ko […]
35. Pastatų vidaus vandentiekio sistema – vamzdynas ir kita patalpų naudotojų pastatų viduje esanti geriamojo vandens ruošimo, slėgio pakėlimo įranga ir skirstomoji įrang […]
36. Paviršinės nuotekos – ant urbanizuotos teritorijos paviršiaus (išskyrus žaliuosius plotus, kuriuose neįrengta vandens surinkimo infrastruktūra, ir žemės ūkio naudmena […]
37. Paviršinių nuotekų atidavimo riba – paviršinių nuotekų tvarkymo infrastruktūros vieta, kurioje baigiasi abonentui nuosavybės teise priklausančio ar jo kitaip valdomo  […]
38. Paviršinių nuotekų tvarkymo paslaugų bazinė kaina – penkerių metų reguliavimo laikotarpiui abonentams nustatyta paviršinių nuotekų tvarkymo paslaugų kaina, apskaičiuo […]
39. Paviršinių nuotekų tvarkytojas – savivaldybės valdoma įmonė, šio įstatymo nustatyta tvarka įgijusi teisę ir pareigą tvarkyti paviršines nuotekas savivaldybės teritori […]
40. Pažeidžiamos ir marginalizuotos grupės – grupės žmonių, kurie bėga nuo karinių konfliktų ar persekiojimo arba neturi gyvenamosios vietos (pavyzdžiui, pabėgėliai, bena […]
41. Prioritetinės patalpos – viešajame pastate esančios patalpos, kuriomis naudojasi asmenys, galintys patirti su geriamuoju vandeniu susijusią riziką žmonių sveikatai.
42. Regioninis viešasis geriamojo vandens tiekėjas ir nuotekų tvarkytojas (toliau – regioninis viešasis vandens tiekėjas) – savivaldybių tarybų paskirtas viešasis geriamo […]
43. Reguliavimo apskaitos sistemos patikra – geriamojo vandens tiekėjui ir nuotekų tvarkytojui arba viešajam geriamojo vandens tiekėjui ir nuotekų tvarkytojui, arba regio […]
44. Reguliuojamoji veikla – geriamojo vandens tiekimo ir nuotekų tvarkymo, paviršinių nuotekų tvarkymo veikla, kuriai taikomos valstybės reguliuojamos kainos ir kuriai (i […]
45. Reguliuojamosios veiklos ataskaitos – geriamojo vandens tiekėjo ir nuotekų tvarkytojo arba viešojo geriamojo vandens tiekėjo ir nuotekų tvarkytojo, arba regioninio vi […]
46. Reguliuojamosios veiklos ataskaitų patikra – geriamojo vandens tiekėjui ir nuotekų tvarkytojui arba viešajam geriamojo vandens tiekėjui ir nuotekų tvarkytojui, arba r […]
47. Savitoji nuotekų tarša – teršiančių medžiagų, kurių bazinė koncentracija, vadovaujantis Valstybinės energetikos reguliavimo tarybos patvirtintu nuotekų valymo kainos  […]
48. Taršos šaltinis – teršiantis objektas.
49. Techninė užduotis – Valstybinės energetikos reguliavimo tarybos kiekvienais metais, iki kovo 31 dienos, tvirtinamas ar pratęsiamas galioti dokumentas, o atliekant reg […]
50. Teršėjas – asmuo, išleidžiantis nuotekas į aplinką arba į kito asmens nuotekų tvarkymo infrastruktūrą.
51. Teršiančios medžiagos – medžiagos (cheminiai junginiai) ar medžiagų grupės, kurios, patekusios į aplinką, dėl savo savybių gali būti kenksmingos aplinkai ar žmonių sv […]
52. Urbanizuotos teritorijos paviršiaus valdytojas – abonentas, nuosavybės teise valdantis ar kitaip naudojantis teritoriją, kurioje susidaro paviršinės nuotekos.
53. Vartotojas – fizinis asmuo, perkantis geriamojo vandens tiekimo ir (arba) nuotekų tvarkymo paslaugas asmeninėms, šeimos ar namų ūkio reikmėms ir sudaręs geriamojo van […]
54. Viešasis geriamojo vandens tiekėjas ir nuotekų tvarkytojas (toliau – viešasis vandens tiekėjas) – valstybės ar savivaldybės valdoma įmonė, vykdanti viešąjį geriamojo  […]
55. Viešasis geriamojo vandens tiekimas ir (arba) nuotekų tvarkymas – geriamojo vandens tiekimas ir (arba) nuotekų tvarkymo paslaugų teikimas viešojo geriamojo vandens ti […]
56. Viešojo geriamojo vandens tiekimo ir nuotekų tvarkymo regionas (toliau – viešojo geriamojo vandens tiekimo regionas) – Lietuvos Respublikos teritorijos administracini […]
57. Viešojo geriamojo vandens tiekimo ir nuotekų tvarkymo teritorija (toliau – viešojo geriamojo vandens tiekimo teritorija) – šio įstatymo nustatyta tvarka išskirta teri […]
>>> 58. Kitos šiame įstatyme vartojamos sąvokos suprantamos taip, kaip jos apibrėžiamos Lietuvos Respublikos aplinkos apsaugos įstatyme, Lietuvos Respublikos akcinių bendrovių įstatyme, Lietuvos Respublikos atliekų tvarkymo įstatyme, Lietuvos Respublikos civiliniame kodekse, Lietuvos Respublikos geriamojo vandens įstatyme, Lietuvos Respublikos metrologijos įstatyme, Lietuvos Respublikos nacionaliniam saugumui užtikrinti svarbių objektų apsaugos įstatyme, Lietuvos Respublikos paslaugų įstatyme, Lietuvos Respublikos pirkimų, atliekamų vandentvarkos, energetikos, transporto ar pašto paslaugų srities perkančiųjų subjektų, įstatyme, Lietuvos Respublikos savivaldybių infrastruktūros plėtros įstatyme, Lietuvos Respublikos statybos įstatyme, Lietuvos Respublikos regioninės plėtros įstatyme, Teritorijos administracinių vienetų ir jų ribų įstatyme, Lietuvos Respublikos teritorijų planavimo įstatyme, Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatyme, Lietuvos Respublikos valstybės informacinių išteklių valdymo įstatyme, Lietuvos Respublikos vandens įstatyme, Lietuvos Respublikos viešųjų pirkimų įstatyme.
ANTRASIS SKIRSNIS
GERIAMOJO VANDENS TIEKIMO IR NUOTEKŲ TVARKYMO REGULIAVIMAS

### 67114b471c63
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2026-05-01: Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas
Register: the cited law is not in force since 2026-05-01.

---

## LIETUVOS RESPUBLIKOS POLITINIŲ ORGANIZACIJŲ ĮSTATYMO NR. XIV-1415 2, 4, 5, 6, 7, 8, 9, 10, 21, 23, 24, 26, 33, 35 IR 38 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, long: the part in question whole, the rest shortened:
15 straipsnis. 38 straipsnio pakeitimas
Pakeisti 38 straipsnį ir jį išdėstyti taip:
„38 straipsnis. Įstatymo įsigaliojimas ir taikymas
1. 2026 m. balandžio 1 d. netenka galios šio įstatymo 8 straipsnio 9 dalis.
2. 2026 m. balandžio 1 d. netenka galios šio įstatymo 8 straipsnio 10 dalis.
3. 2026 m. balandžio 1 d. šis įstatymas papildomas 8^1 straipsniu:
„8^1 straipsnis. Politinių organizacijų narių registras
1. Politinių organizacijų narių registras – tai Politinių organizacijų narių registro informacinėje sistemoje tvarkomas duomenų apie politinių organizacijų narius rinkiny […]
2. Politinių organizacijų narių registro informacinės sistemos objektas – politinių organizacijų nariai. Šioje informacinėje sistemoje tvarkomi šie politinės organizacijo […]
3. Politinių organizacijų narių registro informacinės sistemos paskirtis – registruoti šio straipsnio 2 dalyje nurodytus objektus, rinkti, kaupti, apdoroti, sisteminti, s […]
4. Politinių organizacijų narių registro informacinės sistemos, jos duomenų ir šioje informacinėje sistemoje tvarkomų asmens duomenų valdytoja yra Teisingumo ministerija.
5. Politinių organizacijų narių registro informacinės sistemos tvarkytojas ir registro duomenų tvarkytojas paskiriami teisingumo ministro įsakymu, kuriuo tvirtinami Polit […]
6. Politinių organizacijų narių įregistravimo Politinių organizacijų narių registro informacinėje sistemoje ir išregistravimo iš jos tvarka nustatoma šios informacinės si […]
7. Asmuo tampa politinės organizacijos nariu nuo jo duomenų įregistravimo Politinių organizacijų narių registro informacinėje sistemoje dienos. Asmens narystė politinėje  […]
8. Politinei organizacijai įstatuose nustatyta tvarka priėmus sprendimą priimti asmenį į politinę organizaciją arba gavus politinės organizacijos nario prašymą nutraukti  […]
9. Politinės organizacijos narys narystę politinėje organizacijoje gali nutraukti politinės organizacijos įstatuose nustatyta tvarka arba pateikdamas prašymą Politinių or […]
10. Politinių organizacijų narių registro duomenų tvarkytojas gali atsisakyti įregistruoti Politinių organizacijų narių registro informacinės sistemos objektą tik šiais a […]
1) politinės organizacijos vadovas arba jo įgaliotas asmuo pateikė prašymą įregistruoti šios informacinės sistemos objektą arba pakeisti šio objekto duomenis neturėdamas  […]
2) pateiktas netinkamos formos prašymas;
3) pateiktame prašyme nurodyti ne visi šio straipsnio 2 dalyje nurodyti duomenys arba jie yra netikslūs ar klaidingi;
4) pateikti asmens duomenys įtraukti į kitos politinės organizacijos narių sąrašą;
5) asmuo neatitinka šio įstatymo 5 straipsnyje nustatytų reikalavimų;
6) asmuo pripažintas neveiksniu politinės veiklos srityje arba apribotas jo veiksnumas dalyvauti politinėje veikloje;
7) inicijuojamas politinės organizacijos likvidavimas arba politinė organizacija turi reorganizuojamos ar likviduojamos organizacijos teisinį statusą.
11. Atsisakymas įregistruoti Politinių organizacijų narių registro informacinės sistemos objektą, keisti jo duomenis ar išregistruoti šį objektą gali būti skundžiamas tei […]
12. Politinių organizacijų narių registro informacinėje sistemoje tvarkomi duomenys turi prima facie galią ir tvarkomi bei saugomi vadovaujantis šiuo įstatymu, Politinių  […]
13. Politinių organizacijų narių registro informacinės sistemos objektai įregistruojami Politinių organizacijų narių registro informacinėje sistemoje ir išregistruojami i […]
14. Politinių organizacijų narių registro informacinėje sistemoje tvarkomi duomenys, informacija, šiai informacinei sistemai pateikti dokumentai ir (ar) jų kopijos teikia […]
>>> 15. Žurnalistai Lietuvos Respublikos visuomenės informavimo įstatymo nustatytomis sąlygomis iš Politinių organizacijų narių registro informacinės sistemos turi teisę gauti esamus ir buvusius politinių organizacijų narių duomenis, išskyrus fizinio asmens asmens kodą, deklaruotos gyvenamosios vietos adresą ir duomenis apie fizinio asmens neveiksnumą politinės veiklos srityje arba civilinio veiksnumo apribojimą politinės veiklos srityje.“
4. 2026 m. balandžio 1 d. įsigalioja tokia šio įstatymo 9 straipsnio 5 dalies redakcija:
„5. Jeigu politinėje organizacijoje ilgiau kaip 6 mėnesius yra mažiau narių, negu jai įsteigti būtinas steigėjų skaičius, ir šios politinės organizacijos suvažiavimas (su […]
5. Šio įstatymo 21 straipsnio 1 dalyje nustatytus kriterijus atitinkanti politinė partija, kuri iki šio įstatymo įsigaliojimo dienos, vadovaujantis Lietuvos Respublikos p […]

### x74317614868
Tool says: the same word twice.
Details: pasikartojantis žodis ar neįmanoma data | word: asmens

---

## Lietuvos Respublikos mažųjų bendrijų įstatymas
Citing article, whole:
13 straipsnis. Mažosios bendrijos narių susirinkimo išimtinė kompetencija
¶1 Mažosios bendrijos narių susirinkimas turi išimtinę teisę:
1) keisti mažosios bendrijos nuostatus;
2) keisti mažosios bendrijos buveinę;
3) nustatyti informaciją, kuri laikoma mažosios bendrijos komercine (gamybine) paslaptimi ir konfidencialia informacija;
4) priimti sprendimą dėl naujų mažosios bendrijos narių priėmimo;
5) priimti sprendimą dėl nepiniginio įnašo vertės, jo įnešimo sąlygų ir terminų;
6) priimti sprendimą dėl mažosios bendrijos nario ar kito asmens, kuris tvarkys mažosios bendrijos finansinę apskaitą;
7) spręsti, ar mažajai bendrijai reikalingi darbuotojai. Jeigu taip, – nustatyti mažosios bendrijos struktūrą, etatų sąrašą ir darbuotojams mokamų atlyginimų dydžius;
8) tvirtinti finansinių ataskaitų rinkinį, išskyrus atvejus, kai Civilinio kodekso 2.106 straipsnio 2, 3, 4 ir 7 punktuose nustatytais atvejais mažoji bendrija likviduojama. Jeigu mažosios bendrijos metinių finansinių ataskaitų auditas privalomas pagal Lietuvos Respublikos finansinių ataskaitų audito ir kitų užtikrinimo paslaugų įstatymą, tvirtinamas tik audituotas metinių finansinių ataskaitų rinkinys;
9) priimti sprendimą dėl pelno (nuostolių) paskirstymo;
10) priimti sprendimą dėl mažosios bendrijos reorganizavimo ir patvirtinti reorganizavimo sąlygas;
11) priimti sprendimą pertvarkyti mažąją bendriją;
12) priimti sprendimą restruktūrizuoti mažąją bendriją;
13) priimti sprendimą nutraukti mažosios bendrijos veiklą ir ją likviduoti, atšaukti mažosios bendrijos likvidavimą, išskyrus įstatymuose nustatytas išimtis;
14) išskyrus šiame įstatyme nustatytas išimtis, skirti ir atšaukti mažosios bendrijos likvidatorių ar likvidatorius, kai sudaroma likvidacinė komisija, ir vieną iš jų – likvidacinės komisijos pirmininku, ir juos atšaukti;
15) priimti sprendimą dėl:
¶2 a) mažosios bendrijos metinių finansinių ataskaitų audito kitais, nei nurodyta Finansinių ataskaitų audito ir kitų užtikrinimo paslaugų įstatyme ir mažosios bendrijos nuostatuose, atvejais;
¶3 b) auditoriaus ar audito įmonės parinkimo.
15) priimti sprendimus kitais šiame įstatyme ir mažosios bendrijos nuostatuose jo kompetencijai priskirtais klausimais.

### fbe22b554c78
Tool says: two units in force carry the same number.
Details: level: point; number(s) printed twice: ['15']

---

## Lietuvos Respublikos vidaus tarnybos statuto patvirtinimo įstatymas
Citing article, whole:
49 straipsnis. Pareigūnų viršvalandinis darbas
1. Pareigūnai privalo vykdyti pareigūną į pareigas skiriančio asmens arba jo įgalioto asmens įsakymą ar nurodymą dirbti viršvalandinį darbą, kai būtina:
1) gelbėti žmonių gyvybę ar sveikatą;
2) užtikrinti Krizių valdymo ir civilinės saugos įstatymo 31 straipsnio 1 dalies nuostatų įgyvendinimą;
3) užkirsti kelią masinėms riaušėms ar jas nutraukti;
4) užtikrinti viešąją tvarką per masinius renginius;
5) įvykdyti tarnybinę užduotį, kurios vykdymas dėl jos ypatumų negali būti sustabdytas ar nutrauktas;
6) sustiprinti valstybės sienos apsaugą;
7) ruoštis ginkluotai krašto gynybai;
8) sustiprinti svarbių valstybės objektų apsaugą;
9) užtikrinti oficialių užsienio svečių saugumą;
10) nepaprastosios padėties, karo padėties ir kitais įstatymuose nustatytais atvejais;
11) kitais neatidėliotinais atvejais, kai nepavedus dirbti viršvalandžių nebūtų užtikrintas statutinei įstaigai įstatymuose nustatytų uždavinių ir funkcijų įgyvendinimas.
>>> 2. Pareigūną į pareigas skiriantis asmuo ar jo įgaliotas asmuo šio straipsnio [[1 dalyje]] nurodytais atvejais gali pavesti pareigūnams dirbti poilsio ir švenčių dienomis.
3. Nėščioms, neseniai pagimdžiusioms ir krūtimi maitinančioms pareigūnėms, pareigūnams, auginantiems vaiką (įvaikį) iki 3 metų, pareigūnams, vieniems auginantiems vaiką (įvaikį) iki 14 metų arba vaiką (įvaikį) su negalia iki 18 metų, ir Statuto 33 straipsnio 7 dalyje nurodytą pareigūno šeimos narį su negalia slaugantiems pareigūnams galima pavesti dirbti viršvalandžius tik jų rašytiniu sutikimu.

Cited place: in the same article, shown above.

OLDER EDITION (2019-01-01) of the cited article:
49 straipsnis. Kasmetinės atostogos
1. Pareigūnams nustatomos tokios trukmės kasmetinės atostogos, atsižvelgiant į pareigūnų vidaus tarnybos stažą:
1) 22 darbo dienų – ištarnavusiems iki 5 metų;
2) 25 darbo dienų – ištarnavusiems nuo 5 iki 10 metų;
3) 29 darbo dienų – ištarnavusiems nuo 10 iki 15 metų;
4) 33 darbo dienų – ištarnavusiems nuo 15 iki 20 metų;
5) 37 darbo dienų – ištarnavusiems 20 metų ir daugiau.
2. Pareigūnui, vienam auginančiam vaiką (įvaikį) iki 14 metų arba neįgalų vaiką (įvaikį) iki 18 metų, suteikiamos papildomos 5 darbo dienų kasmetinės atostogos.
3. Pareigūnams, tarnaujantiems laisvės atėmimo vietų gydymo įstaigose, kuriose laikomi asmenys, sergantys pavojingomis infekcinėmis ligomis, centrinės statutinės įstaigos vadovo nustatyta tvarka ir sąlygomis šio straipsnio 1 dalyje nurodytos trukmės kasmetinės atostogos pailginamos 8 darbo dienomis.
4. Viena iš kasmetinių atostogų dalių negali būti trumpesnė kaip 10 darbo dienų.
5. Pareigūnui, kuriam dėl ligos, nelaimingo atsitikimo ar slaugos kasmetinių atostogų metu yra išduotas laikinojo nedarbingumo pažymėjimas, kasmetinės atostogos pratęsiamos tiek, kiek truko laikinasis nedarbingumas, o kai nėra galimybės kasmetines atostogas pratęsti, jos nukeliamos.
6. Pareigūnams, kurie šio statuto 36 straipsnyje nustatyta tvarka tarnauja užsienyje ir kuriems kasmetinės atostogos suteikiamos pagal tarptautinių sutarčių sąlygas, šio straipsnio 1 dalyje nurodytos trukmės kasmetinės atostogos atitinkamais metais sutrumpinamos tiek dienų, kiek jų tais metais buvo suteikta pagal tarptautinių sutarčių sąlygas.
7. Šakos kolektyvinėje sutartyje gali būti nustatyta kitokia kasmetinių atostogų suteikimo tvarka.

Cited law (where the old text stands now), 51 straipsnis today:
51 straipsnis. Kasmetinės atostogos
1. Pareigūnams nustatomos tokios trukmės kasmetinės atostogos, atsižvelgiant į pareigūnų vidaus tarnybos stažą:
1) 22 darbo dienų – ištarnavusiems iki 5 metų;
2) 25 darbo dienų – ištarnavusiems nuo 5 iki 10 metų;
3) 29 darbo dienų – ištarnavusiems nuo 10 iki 15 metų;
4) 33 darbo dienų – ištarnavusiems nuo 15 iki 20 metų;
5) 37 darbo dienų – ištarnavusiems 20 metų ar ilgiau.
2. Pareigūnui, vienam auginančiam vaiką (įvaikį) iki 14 metų arba vaiką (įvaikį) su negalia iki 18 metų, suteikiamos papildomos 5 darbo dienų kasmetinės atostogos.
3. Pareigūnams, tiesiogiai dirbantiems su specializuotame laisvės atėmimo vietų įstaigos asmens sveikatos priežiūros padalinyje laikomais asmenimis, sergančiais pavojingomis ar ypač pavojingomis užkrečiamosiomis ligomis, centrinės statutinės įstaigos vadovo nustatyta tvarka ir sąlygomis šio straipsnio 1 dalyje nurodytos trukmės kasmetinės atostogos pailginamos 8 darbo dienomis.
4. Viena iš kasmetinių atostogų dalių negali būti trumpesnė kaip 10 darbo dienų, o Statuto 48 straipsnio 3 dalyje nurodytiems pareigūnams – ne trumpesnė kaip 2 savaitės.
5. Pareigūnui, kuriam dėl ligos, nelaimingo atsitikimo ar slaugos kasmetinių atostogų metu yra išduodamas laikinojo nedarbingumo pažymėjimas, jo prašymu kasmetinės atostogos pratęsiamos, kiek truko laikinasis nedarbingumas, o kai nėra galimybės kasmetines atostogas pratęsti, jos nukeliamos.
6. Pareigūnams, kurie Statuto 38 straipsnyje nustatyta tvarka tarnauja užsienyje ir kuriems kasmetinės atostogos suteikiamos pagal tarptautinių sutarčių sąlygas, šio straipsnio 1 dalyje nurodytos trukmės kasmetinės atostogos atitinkamais metais sutrumpinamos tiek darbo dienų, kiek jų tais metais buvo suteikta pagal tarptautinių sutarčių sąlygas.
7. Kasmetinių atostogų suteikimo tvarką Statuto 48 straipsnio 3 dalyje nurodytiems pareigūnams, suderinęs su teisingumo ir finansų ministrais, nustato vidaus reikalų ministras.
8. Perkeliant pareigūną į kitas pareigūno pareigas kitoje statutinėje įstaigoje, esančioje toje pačioje statutinių įstaigų sistemoje, kompensacija už nepanaudotas kasmetines atostogas nemokama, bet toje kitoje statutinėje įstaigoje išsaugoma pareigūno teisė į šias nepanaudotas kasmetines atostogas.
9. Šakos kolektyvinėje sutartyje gali būti nustatyta kitokia kasmetinių atostogų suteikimo tvarka.

### e4f28ba9fe1f
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „1 dalyje“ veda į  vidaus tarnybos statuto patvirtinimo įstatymas 49 str. 1 d., bet tekstas, kuris ten buvo 2019-01-01 redakcijoje, dabar yra 51 str. 1 d.
Reference: „1 dalyje“ at 49 str. 2 d.

---

## Civilinis kodeksas
Citing article, whole:
3.38 straipsnis. Asmenys, turintys teisę pareikšti ieškinį dėl santuokos pripažinimo negaliojančia pažeidus jos sudarymo sąlygas
1. Santuoka, sudaryta pažeidžiant šio kodekso 3.16 ir 3.17 straipsniuose nustatytas santuokos sudarymo sąlygas, gali būti pripažinta negaliojančia pagal sutuoktinio, nežinojusio apie kliūtis santuokai sudaryti, prokuroro arba bet kurio kito asmens, kurio teisės ar teisėti interesai buvo pažeisti santuoka, ieškinį.
2. Santuoka, sudaryta pažeidžiant šio kodekso 3.14 straipsnyje nustatytą santuokos sudarymo sąlygą, gali būti pripažinta negaliojančia pagal nepilnamečio sutuoktinio, jo tėvų, globėjų ar rūpintojų, valstybinės vaiko teisių apsaugos institucijos arba prokuroro ieškinį. Kai nepilnamečiam sutuoktiniui sukanka aštuoniolika metų, ieškinį dėl santuokos pripažinimo negaliojančia gali pareikšti tik pats sutuoktinis.
3. Santuoka, sudaryta pažeidžiant šio kodekso 3.15 straipsnyje nustatytą santuokos sudarymo sąlygą, gali būti pripažinta negaliojančia pagal neveiksnaus šioje srityje sutuoktinio globėjo, ribotai veiksnaus šioje srityje sutuoktinio rūpintojo, prokuroro arba bet kurio kito asmens, kurio teisės ar teisėti interesai buvo pažeisti santuoka, ieškinį.
4. Santuoka, sudaryta pažeidžiant šio kodekso 3.13 straipsnyje nustatytą santuokos sudarymo sąlygą, gali būti pripažinta negaliojančia pagal sutuoktinio, neišreiškusio savo tikrosios valios, arba prokuroro ieškinį. Jeigu sutuoktinis, neišreiškęs savo tikrosios valios, yra nepilnametis, ieškinį gali pareikšti jo tėvai, globėjai, rūpintojai arba valstybinė vaiko teisių apsaugos institucija.
>>> 5. Reikalauti pripažinti santuoką negaliojančia šio kodekso [[3.21 straipsnio 3 dalyje]] numatytu pagrindu turi teisę sutuoktinis, kuriam iki santuokos sudarymo nebuvo praneštas ligos faktas.

Cited law (Civilinis kodeksas), 3.21 straipsnis today:
3.21 straipsnis. Neteko galios nuo 2017-01-01
¶1 Straipsnio naikinimas:

### b78608d8dd15
Tool says: the cited place of the same law has been repealed.
Details: „3.21 straipsnio 3 dalyje“ → Lietuvos Respublikos civilinio kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Civilinis kodeksa 3.21
Reference: „3.21 straipsnio 3 dalyje“ at 3.38 str. 5 d.

---

## Lietuvos Respublikos juridinių asmenų nemokumo įstatymas
Citing article, whole:
161 straipsnis. Viešieji juridiniai asmenys, turintys teisę teikti įmonių bankroto administravimo paslaugas arba įmonių restruktūrizavimo administravimo paslaugas
>>> 1. Viešieji juridiniai asmenys, turintys teisę teikti įmonių bankroto administravimo paslaugas pagal Įmonių bankroto įstatymą ir (arba) įmonių restruktūrizavimo paslaugas pagal Įmonių restruktūrizavimo įstatymą, nuo 2020 m. sausio 1 d. neturi teisės būti paskirti nemokumo administratoriais.
>>> 2. Lietuvos Respublikoje įsteigti viešieji juridiniai asmenys, turintys teisę teikti įmonių bankroto administravimo paslaugas pagal Įmonių bankroto įstatymą ir (arba) įmonių restruktūrizavimo administravimo paslaugas pagal Įmonių restruktūrizavimo įstatymą, nuo 2020 m. sausio 1 d. tęsia juridinių asmenų nemokumo procesų, kurių administratoriais jie yra paskirti iki 2019 m. gruodžio 31 d., administravimą iki teismo nutarties nutraukti juridinio asmens nemokumo bylą arba teismo sprendimo dėl juridinio asmens pabaigos ar juridinio asmens restruktūrizavimo pabaigos įsiteisėjimo dienos.

### 111692136b9d
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2020-01-01: Lietuvos Respublikos įmonių bankroto įstatymas
Register: the cited law is not in force since 2020-01-01.

### 961ba4725f0a
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2020-01-01: Lietuvos Respublikos įmonių bankroto įstatymas
Register: the cited law is not in force since 2020-01-01.

---

## LIETUVOS RESPUBLIKOS NEKILNOJAMOJO TURTO KADASTRO ĮSTATYMO NR. VIII-1764 2, 3, 4, 6, 8, 11, 12, 13, 14, 17 IR 19 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, whole:
7 straipsnis. 12 straipsnio pakeitimas
Pakeisti 12 straipsnį ir jį išdėstyti taip:
„12 straipsnis. Nekilnojamojo daikto kadastro duomenų įrašymo į nekilnojamojo turto kadastrą ir jų pakeitimo teisiniai pagrindai
1. Atskiru nekilnojamojo turto kadastro objektu formuojamo nekilnojamojo daikto kadastro duomenų įrašymo į nekilnojamojo turto kadastrą ir jų pakeitimo dokumentai yra:
1) valstybės valdžios ar valdymo institucijos sprendimas;
2) teismo sprendimas, nutartis, nutarimas, nuosprendis;
3) rašytiniai sandoriai;
4) kitų valstybės kadastrų ir registrų duomenys, informacija, kadastrams ir registrams pateikti dokumentai;
5) kiti įstatymų ir Vyriausybės nustatyti dokumentai.
2. Kartu su prašymu įrašyti nekilnojamojo daikto kadastro duomenis į nekilnojamojo turto kadastrą ar juos pakeisti Kadastro tvarkytojui turi būti pateikti šio straipsnio 1 dalyje nurodyti dokumentai dėl nekilnojamojo daikto kadastro duomenų įrašymo į nekilnojamojo turto kadastrą ar jų pakeitimo ir nekilnojamojo daikto kadastro duomenų byla. Dokumentų dėl nekilnojamojo daikto kadastro duomenų įrašymo į nekilnojamojo turto kadastrą ar jų pakeitimo pateikti nereikia šio straipsnio 3 dalyje nurodytu atveju, o nekilnojamojo daikto kadastro duomenų bylos – šio straipsnio 4 dalyje nurodytais atvejais.
3. Kai prašoma nekilnojamojo turto kadastre pakeisti nekilnojamojo daikto kadastro duomenis dėl skirtingo tikslumo kadastrinių matavimų, Kadastro tvarkytojas šiuos duomenis pakeičia pagal nekilnojamojo daikto kadastro duomenų bylą Kadastro nuostatų nustatyta tvarka.
4. Kai prašoma nekilnojamojo turto kadastre įrašyti ir (ar) pakeisti pagrindinę žemės naudojimo paskirtį ir (ar) žemės sklypo naudojimo būdą, Kadastro tvarkytojas šiuos duomenis įrašo ir (ar) pakeičia pagal pateiktą šio straipsnio 1 dalyje nurodytą dokumentą.
>>> 5. Kadastro tvarkytojui pateikiamų dokumentų sąrašą, kai yra prašoma įrašyti į nekilnojamojo turto kadastrą duomenis apie statinius, kurie buvo įgyti ar pastatyti iki 1991 m. liepos 25 d., nustato Vyriausybė.“

### xfacf00380cb
Tool says: a time limit had passed before the law was adopted.
Details: terminas 1991-07-25 ankstesnis už priėmimo datą 2021-11-18 | limit: 1991-07-25, adopted: 2021-11-18

---

## Lietuvos Respublikos Lietuvos banko įstatymas
Citing article, whole:
8 straipsnis. Lietuvos banko funkcijos ir veikla
1. Vykdydamas Sutarties dėl Europos Sąjungos veikimo nuostatas ir veikdamas kaip sudedamoji Europos centrinių bankų sistemos dalis, Lietuvos bankas atlieka šias funkcijas:
1) išleidžia banknotus ir vykdo kitą su tuo susijusią veiklą;
2) įgyvendina pinigų politiką;
3) valdo, naudoja Lietuvos banko oficialiąsias užsienio atsargas (toliau – užsienio atsargos) ir jomis disponuoja;
4) skatina patvarų ir veiksmingą mokėjimo ir vertybinių popierių atsiskaitymo sistemų veikimą, įskaitant Lietuvos banko valdomų mokėjimo ir kitų mokėjimų infrastruktūrą sudarančių informacinių sistemų vystymą;
5) renka Europos centrinių bankų sistemos uždaviniams vykdyti reikalingą statistinę informaciją iš valstybės ir savivaldybių institucijų ir ūkio subjektų.
2. Lietuvos bankas taip pat:
1) pagal susitarimus su Sutarties dėl Europos Sąjungos veikimo Protokolo dėl Europos centrinių bankų sistemos ir Europos centrinio banko statuto 21.1 straipsnyje nustatytais viešaisiais subjektais (toliau – viešieji subjektai) atlieka fiskalinio agento funkcijas;
2) atlieka finansų rinkos priežiūrą, išskyrus atvejus, kai pagal 2013 m. spalio 15 d. Tarybos reglamento (ES) Nr. 1024/2013, kuriuo Europos Centriniam Bankui pavedami specialūs uždaviniai, susiję su rizikos ribojimu pagrįstos kredito įstaigų priežiūros politika, nuostatas šias funkcijas atlieka Europos Centrinis Bankas ar pagal Reglamento (ES) 2024/1620 nuostatas priežiūrą atlieka Europos Sąjungos Kovos su pinigų plovimu ir teroristų finansavimu institucija, taip pat pagal Reglamentą (ES) Nr. 1024/2013 nacionalinei priežiūros institucijai priskirtas funkcijas;
3) ne teismo tvarka nagrinėja vartotojų ir finansų rinkos dalyvių ginčus;
4) renka Lietuvos banko funkcijoms, nesusijusioms su Europos centrinių bankų sistemos veikla, vykdyti reikalingą statistinę informaciją iš valstybės ir savivaldybių institucijų ir ūkio subjektų, nustato jos rinkimo, sudarymo ir platinimo tvarką, taip pat sudaro Lietuvos Respublikos mokėjimų ir tarptautinių investicijų balansus ir finansines sąskaitas;
5) savo nustatyta tvarka, sąlygomis ir terminais gali duoti paskolas, užtikrintas įkeičiamu Lietuvos bankui pakankamu turtu, Lietuvos Respublikoje įregistruotoms kredito ir kitoms finansų įstaigoms, draudimo ar perdraudimo veikla užsiimančioms įmonėms, jei tai neprieštarauja reikalavimams, atsirandantiems dėl Lietuvos banko dalyvavimo Europos centrinių bankų sistemoje, ypač reikalavimams, atsirandantiems dėl viešosios teisės subjektų vardu atliekamų operacijų;
6) išleidžia monetas, laikydamasis Sutarties dėl Europos Sąjungos veikimo reikalavimų, ir vykdo kitą su tuo susijusią veiklą;
7) vykdo politiką, kuria siekia prisidėti prie visos finansų sistemos stabilumo apsaugos, įskaitant finansų sistemos atsparumo stiprinimą ir sisteminės rizikos susidarymo mažinimą, kad būtų užtikrintas tvarus finansų sektoriaus įnašas į ekonomikos augimą (toliau – makroprudencinė politika);
8) atlieka Lietuvos Respublikos įstatymais finansų sektoriaus subjektų pertvarkymo institucijai priskirtas funkcijas, išskyrus atvejus, kai pagal 2014 m. liepos 15 d. Europos Parlamento ir Tarybos reglamento (ES) Nr. 806/2014, kuriuo nustatomos kredito įstaigų ir tam tikrų investicinių įmonių pertvarkymo vienodos taisyklės ir vienoda procedūra, kiek tai susiję su bendru pertvarkymo mechanizmu ir Bendru pertvarkymo fondu, ir iš dalies keičiamas Reglamentas (ES) Nr. 1093/2010 (su visais pakeitimais), nuostatas šias funkcijas atlieka Bendra pertvarkymo valdyba, taip pat pagal Reglamentą (ES) Nr. 806/2014 atlieka nacionalinei pertvarkymo institucijai priskirtas funkcijas, o pagal Reglamentą (ES) 2021/23 – pagrindinių sandorio šalių pertvarkymo institucijai priskirtas funkcijas.
>>> 3. Lietuvos bankas vykdo veiklą, reikalingą šio straipsnio 1 ir 2 dalyse nurodytoms funkcijoms įgyvendinti ir tam reikalingai infrastruktūrai sukurti bei palaikyti. Už Lietuvos banko teikiamas paslaugas, išskyrus paslaugas, už kurias atlyginimas pagal Lietuvos Respublikos viešojo administravimo įstatymo [[15 straipsnio 5 dalį]] negali būti nustatomas, Lietuvos bankas turi teisę gauti Lietuvos banko valdybos nutarimu nustatytą atlyginimą, jeigu Europos Sąjungos teisės aktai nenustato kitaip.
4. Lietuvos bankas, atlikdamas savo funkcijas ir vykdydamas veiklą, dalyvauja palaikant visos finansų sistemos stabilumą ir patikimumą ir pagal savo kompetenciją imasi atitinkamų priemonių.

Cited law (Lietuvos Respublikos viešojo administravimo įstatymas), 15 straipsnis today:
15 straipsnis. Administracinio sprendimo klaidų ištaisymo procedūra
1. Administracinį sprendimą priėmęs viešojo administravimo subjektas, gavęs motyvuotą informaciją apie administraciniame sprendime esančius rašymo apsirikimus ar aiškias aritmetines klaidas (toliau šiame straipsnyje – klaidos), imasi priemonių klaidoms ištaisyti.
2. Jeigu klaida gali turėti esminės įtakos vykdyti administracinį sprendimą, viešojo administravimo subjektas, priėmęs administracinį sprendimą, sustabdo šio sprendimo vykdymą, iki klaidos bus ištaisytos.
3. Per 3 darbo dienas nuo klaidų ištaisymo dienos asmeniui ar asmenų grupei, kuriems buvo skirtas administracinis sprendimas, tokiu pačiu būdu, kaip ir buvo įteiktas su klaidomis buvęs administracinis sprendimas, įteikiamas pataisytas administracinis sprendimas.
4. Jeigu klaidos ištaisymas pakeistų administracinio sprendimo turinį iš esmės, klaidų ištaisymo procedūra negalima, o administracinis sprendimas gali būti pripažintas netekusiu galios vadovaujantis šio įstatymo 16 straipsniu arba kitų įstatymų, reglamentuojančių ginčų, kylančių iš administracinių teisinių santykių, nagrinėjimą, nustatyta tvarka.

### fa1902097356
Tool says: the cited place does not exist in the other law.
Details: „15 straipsnio 5 dalį“ → Lietuvos Respublikos viešojo administravimo įstatymas 15 str. 5 d.
Reference: „15 straipsnio 5 dalį“ at 8 str. 3 d.

---

## Lietuvos Respublikos Vilniaus universiteto statuto patvirtinimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
44 straipsnis. Rektoriaus išrinkimas ir įgaliojimų pasibaigimas
1. Rektoriumi gali būti renkamas mokslo (meno) laipsnį ir pedagoginės bei vadybinės patirties turintis nepriekaištingos reputacijos asmuo, per pastaruosius 10 metų ne maž […]
2. Rektorius renkamas 5 metams.
3. Rektoriaus pareigoms asmuo renkamas viešo konkurso būdu. Rektoriaus rinkimų tvarką, vadovaudamasi šio statuto nuostatomis, nustato Taryba.
4. Viešą konkursą rektoriaus pareigoms eiti skelbia Taryba likus ne mažiau kaip 4 mėnesiams iki kadenciją baigiančio rektoriaus įgaliojimų pabaigos.
5. Viešą konkursą rektoriaus pareigoms eiti ir rinkimus organizuoja (taip pat ir kandidatus į rektoriaus pareigas registruoja) ir jų rezultatus nustato Centrinė rinkimų k […]
6. Savo kandidatūrą į rektoriaus pareigas asmuo iškelia pats.
7. Pasibaigus Rektoriaus rinkimų tvarkos apraše nustatytam laikui, per kurį galima kelti kandidatūras į rektoriaus pareigas, Centrinės rinkimų komisijos pirmininkas prist […]
>>> 8. Taryba renka rektorių slaptu balsavimu, išskyrus šio straipsnio 10, 11 ir 12 dalyse numatytus atvejus. Jeigu iki tol, kol baigiasi kadenciją baigiančio rektoriaus įgaliojimai, naujas rektorius neišrenkamas, taip pat ir kai Tarybos nariai negali susirinkti į teisėtą posėdį dėl ligos ar force majeure aplinkybių, taikomos šio straipsnio [[23 dalies]] nuostatos.
9. Rektorius laikomas išrinktu, jeigu už jį balsavo ne mažiau kaip septyni Tarybos nariai, išskyrus šio straipsnio 10, 11 ir 12 dalyse numatytus atvejus.
10. Jeigu rektoriaus rinkimuose dalyvauja ne daugiau kaip du kandidatai ir nė vienas iš jų Tarybos narių slaptu balsavimu nesurenka šio straipsnio 9 dalyje nustatytos bal […]
11. Jeigu rektoriaus rinkimuose dalyvauja trys ar daugiau kandidatų ir nė vienas iš jų Tarybos narių slaptu balsavimu nesurenka šio straipsnio 9 dalyje nustatytos balsų d […]
12. Jeigu rektoriaus rinkimuose dalyvauja trys ar daugiau kandidatų ir Tarybos narių slaptu balsavimu vienas kandidatas surenka daugiausia balsų, tačiau mažiau negu šio s […]
13. Darbo sutartį su išrinktu rektoriumi Universiteto vardu pasirašo Tarybos pirmininkas.
14. Tas pats asmuo gali būti rektoriumi ne daugiau kaip dvi kadencijas iš eilės. Ši nuostata taikoma ir tais atvejais, kai asmuo rektoriumi buvo ne visą kadenciją (kurią  […]
15. Naujai išrinkto rektoriaus inauguracija rengiama kitą dieną po paskutinės ankstesniojo rektoriaus kadencijos dienos.
16. Prieš pradėdamas eiti pareigas, išrinktasis rektorius iškilmingai prisiekia Universitetui – perskaito rektoriaus priesaiką Universitetui ir ją pasirašo. Ši nuostata t […]
17. Išrinkto rektoriaus atsisakymas žodžiu perskaityti rektoriaus priesaiką Universitetui ar ją pasirašyti, rektoriaus priesaikos Universitetui perskaitymas ar pasirašyma […]
18. Rektoriaus priesaikos Universitetui tekstas ir rektoriaus inauguracijos tvarka nustatomi Universiteto akademinių apeigų protokole.
19. Rektoriaus įgaliojimai pasibaigia:
1) pasibaigus šio straipsnio 2 dalyje nurodytam laikui;
2) rektoriui mirus;
3) rektoriui atsistatydinus;
4) Tarybai nutraukus rektoriaus įgaliojimus vienu iš šio straipsnio 21 dalyje nustatytų pagrindų.
20. Tarybos nutarimas dėl rektoriaus įgaliojimų nutraukimo priimamas ne mažesne kaip septynių Tarybos narių balsų dauguma.
21. Rektoriaus įgaliojimai gali būti nutraukti Tarybos nutarimu:
1) dėl rektoriaus padaryto šiurkštaus darbo pareigų pažeidimo;
2) Tarybai nepatvirtinus rektoriaus iš naujo pateiktos Universiteto einamųjų metų pajamų ir išlaidų sąmatos, iš naujo pateiktos Universiteto praėjusių metų pajamų ir išla […]
3) kitais Lietuvos Respublikos darbo kodekse, Mokslo ir studijų įstatyme ir Statute nustatytais pagrindais.
22. Rektoriaus įgaliojimams pasibaigus vienu iš šio straipsnio 19 dalies 2–4 punktuose nustatytų pagrindų arba kitais atvejais pasibaigus darbo sutarčiai, Taryba nedelsda […]

Cited place: in the same article, shown above.

### c94f2589b773
Tool says: the cited place does not exist in the same law.
Details: „23 dalies“ → Lietuvos Respublikos Vilniaus universiteto statuto patvirtinimo įstatymas 44 str. 23 d.
Reference: „23 dalies“ at 44 str. 8 d.

---

## Lietuvos Respublikos prokuratūros įstatymas
Citing article, whole:
36 straipsnis. Perkėlimas į kitas pareigas
1. Prokuroras generalinio prokuroro įsakymu gali būti perkeltas į lygiavertes ar žemesnes pareigas.
2. Į lygiavertes pareigas prokuroras, kuris neina vyriausiojo prokuroro (jo pavaduotojo) pareigų, gali būti perkeltas:
1) jo prašymu, kai jis yra ištarnavęs ne mažiau kaip trejus metus ir į šias pareigas nėra pretenduojančių kitų prokurorų;
2) jo sutikimu, kai į šias pareigas nėra pretenduojančių kitų prokurorų;
3) kai dėl prokuratūros darbo organizavimo pakeitimų panaikinamos jo pareigos.
3. Prokuroras į žemesnes pareigas, išskyrus vyriausiojo prokuroro ar jo pavaduotojo pareigas, gali būti perkeltas:
1) jo prašymu ar sutikimu;
2) kai dėl prokuratūros darbo organizavimo pakeitimų panaikinamos jo pareigos ir nėra galimybių perkelti į lygiavertes pareigas;
3) kai yra Atestacijos komisijos siūlymas perkelti į žemesnes pareigas;
4) kai jam paskirta tarnybinė nuobauda – perkėlimas į žemesnes pareigas;
5) pasibaigus paskyrimo į pareigas terminui.
4. Nėščią prokurorę perkelti į kitas pareigas be jos sutikimo, išskyrus šio straipsnio 3 dalies 3 ir 4 punktuose nustatytus atvejus, draudžiama.
5. Prokurorą, kuris vienas augina vaiką iki trejų metų, perkelti į kitas pareigas be jo sutikimo, išskyrus šio straipsnio 3 dalies 3 ir 4 punktuose nustatytus atvejus, draudžiama.
>>> 6. Generalinio prokuroro įsakyme dėl prokuroro perkėlimo į kitas pareigas turi būti nurodytas perkėlimo pagrindas.

### 93303a238ab1
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos generalinis prokuroras“, kuri paskutinį teisės aktą registre priėmė 2013-11-13
Register: „Lietuvos Respublikos generalinis prokuroras“ adopted 82 acts, the first 1999-12-29, the last 2013-11-13.

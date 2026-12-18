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

## Lietuvos Respublikos alkoholio kontrolės įstatymas
Citing article, long: the part in question whole, the rest shortened:
34 straipsnis. Ekonominių sankcijų už šio Įstatymo pažeidimus taikymas
1. Ekonominės sankcijos yra ekonominė piniginė sankcija (toliau – bauda) ir ekonominė nepiniginė sankcija (licencijos ar leidimo sustabdymas arba panaikinimas). Už šio Įs […]
2. Už alkoholio produktų, neatitinkančių Lietuvos Respublikoje galiojančių saugos ar kokybės reikalavimų, gaminimą ir pardavimą, žemės ūkio kilmės etilo alkoholio importą […]
3. Už šio Įstatymo 17 straipsnio 1 dalies 1 ir 12 punktuose, 2 dalies 1, 10 ir 11 punktuose, 18 straipsnio 1, 3 dalyse, 4 dalies 1, 2 punktuose, 9 dalyje, 18^6 straipsnio […]
4. Už šio Įstatymo 18 straipsnio 4 dalies 2, 3, 4, 5 punktuose nustatytų reikalavimų nesilaikymą įmonės, Europos juridiniai asmenys ir jų filialai baudžiami nuo dviejų ši […]
TAR pastaba. 4 dalis taikoma Lietuvos Respublikos alkoholio kontrolės įstatymo 18 straipsnio 4 dalies 2, 3, 4, 5 punktų pažeidimams, padarytiems įsigaliojus įstatymui Nr. […]
5. Už šio Įstatymo 28 straipsnio reikalavimų nesilaikymą įmonės, Europos juridiniai asmenys ir jų filialai baudžiami nuo dviejų šimtų aštuoniasdešimt devynių eurų iki dvi […]
6. Už šio Įstatymo 29 straipsnio reikalavimų nesilaikymą įmonės, Europos juridiniai asmenys ir jų filialai, užsienio juridinių asmenų atstovybės Lietuvos Respublikoje bau […]
7. Konkretus skiriamos baudos dydis nustatomas atsižvelgiant į Lietuvos Respublikos viešojo administravimo įstatymo 37 straipsnio 1 dalyje nurodytas aplinkybes ir šio str […]
8. Atsakomybę lengvinančiomis aplinkybėmis laikoma tai, kad įmonės, Europos juridiniai asmenys ir jų filialai, užsienio juridinių asmenų atstovybės, padarę pažeidimą, Lie […]
9. Atsakomybę sunkinančiomis aplinkybėmis laikoma tai, kad padarę pažeidimą įmonės, Europos juridiniai asmenys ir jų filialai, užsienio juridinių asmenų atstovybės Lietuv […]
9^1. Laikoma, kad pažeidimas padarytas pakartotinai, jeigu asmuo, kuriam buvo paskirta ekonominė sankcija, per dvejus metus nuo nutarimo byloje dėl ekonominės sankcijos s […]
9^2. Kai vienas juridinis asmuo padaro du arba daugiau pažeidimų, ekonominė sankcija skiriama už kiekvieną teisės pažeidimą atskirai. Jeigu asmens vienu metu padaryta vei […]
10. Baudas už alkoholio produktų, neatitinkančių saugos ir kokybės reikalavimų, gamybą ir realizavimą, šio Įstatymo 17 straipsnio 1 dalies 1–6, 9, 11, 12 punktuose, 2 dal […]
11. Baudas už šio Įstatymo 17 straipsnio 1 dalies 2, 3, 7–12 punktuose, 2 dalies 2, 3, 6–11 punktuose, 5–11, 13 ir 15 dalyse, 18 straipsnio 1, 3, 4 ir 9 dalyse, 18^6 stra […]
12. Baudas už šio Įstatymo 17 straipsnio 1 dalies 2, 3, 7, 9–12 punktuose, 2 dalies 2, 3, 6, 8, 9, 10 punktuose, 5–11 ir 13 dalyse, 18 straipsnio 1 dalyje, 3 dalies 6, 7, […]
13. Baudas už alkoholio produktų gamybą neturint šiai veiklai reikalingos licencijos, už šio Įstatymo 17 straipsnio 1 dalies 6 punkte, 2 dalies 5 punkte ir 28 straipsnyje […]
14. Baudas už šio Įstatymo 29 straipsnyje nustatytų reikalavimų pažeidimus skiria Narkotikų, tabako ir alkoholio kontrolės departamentas ir savivaldybių administracijos ( […]
15. Baudas už žemės ūkio kilmės etilo alkoholio importą neturint šiai veiklai reikalingos licencijos skiria Lietuvos Respublikos Vyriausybės įgaliota institucija.
16. Įmonėms, turinčioms licencijas verstis alkoholio produktų gamyba ar licencijas verstis didmenine prekyba alkoholio produktais ir pažeidusioms šio Įstatymo 17 straipsn […]
17. Įmonėms, Europos juridiniams asmenims ir jų filialams licencijų galiojimas panaikinamas, jeigu nustatoma, kad:
1) įmonei, Europos juridiniam asmeniui ar jo filialui per pastaruosius vienus metus pagal šį Įstatymą buvo paskirta ekonominė sankcija už alkoholio produktų kontrabandą, alkoholinių gėrimų be banderolių neteisėtą laikymą, gabenimą ar pardavimą, taip pat falsifikuotų alkoholio produktų pardavimą, gabenimą ar laikymą. Šiuo atveju įmonė, Europos juridinis asmuo ar jo filialas kreiptis dėl naujos licencijos išdavimo gali po vienų metų nuo turimos licencijos galiojimo panaikinimo;
2) įmonei, Europos juridiniam asmeniui ar jo filialui per pastaruosius trejus metus yra priimtas ir įsiteisėjęs apkaltinamasis teismo nuosprendis pagal Baudžiamajame kodekse nustatytas nusikalstamas veikas už neteisėtą vertimąsi ūkine komercine veikla, svetimo prekių ženklo naudojimą, kai nusikalstamos veikos susijusios su falsifikuotais alkoholio produktais, alkoholio produktų kontrabandą, neteisėtą disponavimą akcizais apmokestinamomis prekėmis ar už analogiškas veikas, nustatytas kitų valstybių baudžiamuosiuose įstatymuose. Šiuo atveju įmonė, Europos juridinis asmuo ar jo filialas kreiptis dėl naujos licencijos išdavimo gali po trejų metų nuo turimos licencijos galiojimo panaikinimo;
>>> 3) įmonės, Europos juridinio asmens ar jo filialo vadovui ar šio Įstatymo [[34 straipsnio 17 dalyje]] nurodytiems darbuotojams per pastaruosius vienus metus buvo paskirta administracinė nuobauda pagal Administracinių nusižengimų kodeksą už alkoholinių produktų kontrabandą, neteisėtą disponavimą akcizais apmokestinamomis prekėmis, neteisėtą vertimąsi ūkine komercine veikla, svetimo prekių ženklo naudojimą, kai administraciniai nusižengimai yra susiję su falsifikuotais alkoholio produktais. Šiuo atveju įmonė, Europos juridinis asmuo ar jo filialas kreiptis dėl naujos licencijos išdavimo gali po vienų metų nuo turimos licencijos galiojimo panaikinimo;
4) įmonės, Europos juridinio asmens ar jo filialo vadovui ar šio Įstatymo 34 straipsnio 17 dalyje nurodytiems darbuotojams yra priimtas ir įsiteisėjęs apkaltinamasis teismo nuosprendis pagal Baudžiamajame kodekse nustatytas nusikalstamas veikas už alkoholio produktų kontrabandą, neteisėtą disponavimą akcizais apmokestinamomis prekėmis, neteisėtą vertimąsi ūkine komercine veikla, svetimo prekių ženklo naudojimą, kai nusikalstamos veikos yra susijusios su falsifikuotais alkoholio produktais, ar už analogiškas veikas, nustatytas kitų valstybių baudžiamuosiuose įstatymuose, ir už šias veikas jie neturi neišnykusio ar nepanaikinto teistumo. Šiuo atveju įmonė, Europos juridinis asmuo ar jo filialas kreiptis dėl naujos licencijos išdavimo gali išnykus teistumui ar jį panaikinus;
18. Licencijas verstis mažmenine prekyba alkoholiniais gėrimais turinčioms įmonėms, Europos juridiniams asmenims ir jų filialams (išskyrus turinčius vienkartines licencij […]
19. Licencijos gaminti alkoholio produktus, verstis didmenine prekyba jais ar verstis mažmenine prekyba alkoholiniais gėrimais galiojimas panaikinamas ir šiais atvejais:
1) paaiškėja, kad licencijai gauti įmonė, Europos juridinis asmuo ar jo filialas pateikė neteisingus duomenis;
2) įmonė, Europos juridinis asmuo ar jo filialas, kuriems buvo sustabdytas licencijos verstis didmenine prekyba alkoholio produktais ar mažmenine prekyba alkoholiniais gė […]
3) įmonė, Europos juridinis asmuo ar jo filialas nesilaiko šio Įstatymo 17 straipsnio 5–11 ir 15 dalyse nustatytų reikalavimų;
4) pasikeitus įmonės, Europos juridinio asmens ar jo filialo vadovui paaiškėja, kad naujam vadovui yra nustatytos šio straipsnio 17 dalies 3 ir (ar) 4 punktuose nurodytos […]
5) įmonė, Europos juridinis asmuo ar jo filialas verčiasi licencijoje nurodyta veikla arba laiko licencijoje nurodytus alkoholio produktus ne toje vietoje, kuri nurodyta  […]
6) yra gautas Valstybinės maisto ir veterinarijos tarnybos departamento pranešimas apie įmonės, Europos juridinio asmens ar jo filialo kaip maisto tvarkymo subjekto regis […]
7) įmonė, Europos juridinis asmuo ar jo filialas pateikia paraišką panaikinti licencijos galiojimą;
8) įmonė, Europos juridinis asmuo yra likviduojami ar išregistruoti iš Juridinių asmenų registro arba Europos juridinio asmens filialas baigia veiklą;
9) įmonė, Europos juridinis asmuo ar jo filialas, kurie buvo įspėti apie galimą licencijos galiojimo panaikinimą, per nustatytą terminą nepašalina nurodytų pažeidimų.
20. Leidimai pirkti ir naudoti nedenatūruotą etilo alkoholį, leidimai pirkti ir naudoti denatūruotą etilo alkoholį ir leidimai naudoti denatūruotą etilo alkoholį panaikin […]
1) nesilaiko šio Įstatymo 17 straipsnio 13 dalyje nustatyto reikalavimo;
2) neturi juridinę galią turinčių privalomų nedenatūruoto etilo alkoholio ir (ar) denatūruoto etilo alkoholio įsigijimo arba gabenimo dokumentų egzemplioriaus.
21. Licencijų ir leidimų panaikinimas neatleidžia įmonių, Europos juridinių asmenų ir jų filialų nuo šio straipsnio 2, 3, 4, 5 ir 6 dalyse nustatytų ir jiems skirtų pinig […]
22. Licencijos ir leidimo galiojimą panaikina juos išdavusi institucija.

Cited place: in the same article, shown above.

### 8acb3ad4f18c
Tool says: the provision refers to itself.
Details: 34 str. 17 d. 3 p. nurodo pats save: „34 straipsnio 17 dalyje“ veda į 34 str. 17 d. (į dalį, kurioje pats yra)
Reference: „34 straipsnio 17 dalyje“ at 34 str. 17 d. 3 p.
Adopted / register number of the citing law: Lietuvos Respublikos alkoholio kontrolės įstatymas

---

## Lietuvos Respublikos socialinio draudimo pensijų įstatymas
Citing article, whole:
51 straipsnis. Asmens, kuris teisę gauti pensiją įgyja nuo 2018 m. sausio 1 d., apskaitos vienetų skaičiaus nustatymas
>>> 1. Asmens, kuris teisę gauti pensiją įgyja nuo 2018 m. sausio 1 d. ir yra įgijęs stažo iki 1994 m. sausio 1 d. ir laikotarpiu nuo 1994 m. sausio 1 d. iki 2017 m. gruodžio 31 d., apskaitos vienetų, įgytų iki 2017 m. gruodžio 31 d., skaičius apskaičiuojamas pagal formulę AV1 + (AV1 : S1) S2, kurioje:
1) AV1 – dydis, gautas sudėjus laikotarpiu nuo 1994 m. sausio 1 d. iki 2017 m. gruodžio 31 d. Valstybinio socialinio draudimo fondo informacinėje sistemoje fiksuotas kiekvienų kalendorinių metų asmens draudžiamąsias pajamas (įskaitant ir pakaitines pajamas, apskaičiuotas pagal netekto darbingumo pensijos byloje fiksuotą asmens draudžiamųjų pajamų koeficientą), padalintas iš 12 atitinkamų metų draudžiamųjų pajamų dydžių (iki 2002 m. – 12 vidutinių tų metų mėnesinių draudžiamųjų pajamų dydžių);
2) S1 – metų skaičius, per 1994–2017 metų laikotarpį asmeniui įskaitomas į stažą;
>>> 3) S2 – metų skaičius iki 1994 m. sausio 1 d., įskaitomas asmeniui į stažą.
>>> 2. Kai visas asmens stažas yra įgytas iki 1994 m. sausio 1 d., jo įgytų apskaitos vienetų skaičiumi laikomas dydis S2, suapvalintas iki dviejų skaitmenų po kablelio. Kai, apskaičiuojant apskaitos vienetų skaičių pagal šio straipsnio 1 ir 3 dalis, sandauga (AV1 : S1) S2 yra mažesnė už dydį S2, suapvalintą dviejų skaitmenų po kablelio tikslumu, asmens įgytų apskaitos vienetų skaičius apskaičiuojamas pagal formulę AV1 + S2 (pensijų kaupimo dalyviams – pagal formulę AV2 + S2).
>>> 3. Jei duomenų apie asmens stažą iki 1994 m. sausio 1 d. nėra, jo įgytais apskaitos vienetais 2017 m. gruodžio 31 d. laikomas dydis AV1 tol, kol asmuo pateiks duomenis apie stažą iki 1994 metų patvirtinančius dokumentus, o juos pateikus, apskaitos vienetų skaičius apskaičiuojamas pagal šio straipsnio 1 dalyje nurodytą formulę.
4. Jei asmuo pagal Pensijų sistemos reformos įstatymą buvo pasirinkęs dalyvavimą pensijų kaupime, apskaitos vienetų skaičius apskaičiuojamas pagal formulę AV2 + (AV1 : S1) · S2, kurioje:
1) AV2 – dydis, gautas sudėjus laikotarpiu nuo 1994 m. sausio 1 d. iki 2017 m. gruodžio 31 d. Valstybinio socialinio draudimo fondo informacinėje sistemoje fiksuotas kiekvienų kalendorinių metų asmens draudžiamąsias pajamas, padaugintas iš atitinkamų metų kaupimo dalyvio daugiklio, nurodyto šio įstatymo 4 priede, ir padalintas iš 12 atitinkamų metų draudžiamųjų pajamų dydžių (iki 2002 m. – 12 vidutinių tų metų mėnesinių draudžiamųjų pajamų dydžių). Jei pensijų kaupimo įmoka buvo pervesta ne nuo visų draudžiamųjų pajamų, iš nurodyto daugiklio dauginama tik ta jų dalis, nuo kurios į pensijų fondą buvo pervesta kaupiamoji pensijų įmoka;
2) AV1, S1 ir S2 reikšmės apibrėžtos šio straipsnio 1 dalyje.
5. Jei dalmuo AV1 : S1 ir (arba) dalmuo AV2 : S1 yra didesnis už 5, dydis AV1 nustatomas S1 padauginus iš 5 ir (arba) dydis AV2 nustatomas S1 padauginus iš 5.
6. Asmens apskaitos vienetų, įgytų iki šio įstatymo įsigaliojimo, skaičiumi laikomas šio straipsnio nustatyta tvarka apskaičiuotas asmens apskaitos vienetų skaičius 2017 m. gruodžio 31 d., padaugintas iš koregavimo koeficiento 0,78.

### x16d15be73cb
Tool says: a time limit has passed.
Details: terminas 1994-01-01 ankstesnis už priėmimo datą 1994-07-18 | limit: 1994-01-01, adopted: 1994-07-18
Adopted / register number of the citing law: Lietuvos Respublikos socialinio draudimo pensijų įstatymas

### x6663fa24803
Tool says: a time limit has passed.
Details: terminas 1994-01-01 ankstesnis už priėmimo datą 1994-07-18 | limit: 1994-01-01, adopted: 1994-07-18
Adopted / register number of the citing law: Lietuvos Respublikos socialinio draudimo pensijų įstatymas

### xb111c0b2b8e
Tool says: a time limit has passed.
Details: terminas 1994-01-01 ankstesnis už priėmimo datą 1994-07-18 | limit: 1994-01-01, adopted: 1994-07-18
Adopted / register number of the citing law: Lietuvos Respublikos socialinio draudimo pensijų įstatymas

### x1113d6b3ce7
Tool says: a time limit has passed.
Details: terminas 1994-01-01 ankstesnis už priėmimo datą 1994-07-18 | limit: 1994-01-01, adopted: 1994-07-18
Adopted / register number of the citing law: Lietuvos Respublikos socialinio draudimo pensijų įstatymas

---

## LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 47 IR 49 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, whole:
3 straipsnis. Įstatymo įsigaliojimas ir taikymas
1. Šis įstatymas įsigalioja 2022 m. sausio 1 d.
2. Įsigaliojus šiam įstatymui:
>>> 1) nuo 2018 m. sausio 1 d. iki 2021 m. gruodžio 31 d. paskirtos socialinio draudimo senatvės pensijos ir netekto darbingumo pensijos, kurių gavėjams iki 2017 m. gruodžio 31 d. buvo paskirtos netekto darbingumo (invalidumo) pensijos, perskaičiuojamos nuo 2022 m. sausio 1 d. pagal šio įstatymo nuostatas, jeigu jų gavėjams tai naudinga;
2) šio straipsnio 2 dalies 1 punkte nurodytos perskaičiuotos socialinio draudimo senatvės pensijos ir netekto darbingumo pensijos jų gavėjams pradedamos mokėti ne vėliau kaip 2022 m. vasario 28 d., kartu su perskaičiuota socialinio draudimo senatvės pensija arba netekto darbingumo pensija išmokant pensijos nepriemoką, susidariusią nuo 2022 m. sausio 1 d.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
Respublikos Prezidentas Gitanas Nausėda

### x9b41a555230
Tool says: a time limit has passed.
Details: terminas 2017-12-31 ankstesnis už priėmimo datą 2021-06-29 | limit: 2017-12-31, adopted: 2021-06-29
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 47 IR 49 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos administracinių nusižengimų kodeksas
Citing article, long: the part in question whole, the rest shortened:
589 straipsnis. Administracinius nusižengimus tiriantys ir protokolus surašantys pareigūnai
¶1 Administracinių nusižengimų teiseną pradeda, administracinių nusižengimų tyrimą atlieka ir administracinių nusižengimų protokolus surašo, išskyrus šio kodekso 611 straipsnio 4 dalyje nustatytus atvejus, šių institucijų pareigūnai:
1) Lietuvos Respublikos Seimo kontrolierių įstaigos – dėl šio kodekso 505, 507 straipsniuose numatytų administracinių nusižengimų;
2) Vaiko teisų apsaugos kontrolieriaus įstaigos – dėl šio kodekso 505, 507 straipsniuose numatytų administracinių nusižengimų;
3) Lygių galimybių kontrolieriaus tarnybos – dėl šio kodekso 81, 505, 507 straipsniuose numatytų administracinių nusižengimų;
4) Lietuvos Respublikos vyriausiosios rinkimų komisijos (toliau – Vyriausioji rinkimų komisija) pirmininkas ir šios komisijos nariai ar Vyriausiosios rinkimų komisijos pi […]
5) Vyriausiosios rinkimų komisijos pirmininkas ar jo įgaliotas šios komisijos narys – dėl šio kodekso 224 straipsnio 2 dalyje, 544, 545 straipsniuose numatytų administrac […]
6) prokurorai – dėl šio kodekso 505, 507 ir 555^1 straipsniuose numatytų administracinių nusižengimų;
7) Lietuvos banko – dėl šio kodekso 196, 198, 207^2, 221, 222, 224, 505, 507 straipsniuose numatytų administracinių nusižengimų;
8) Lietuvos radijo ir televizijos komisijos – dėl šio kodekso 79 straipsnio 5, 6 dalyse, 122 straipsnyje (kai pažeidimai padaryti dėl autorių teisių ar gretutinių teisių  […]
9) Lietuvos Respublikos konkurencijos tarybos – dėl šio kodekso 199, 224, 505, 507, 546 straipsniuose numatytų administracinių nusižengimų;
10) Lietuvos Respublikos specialiųjų tyrimų tarnybos – dėl šio kodekso 505, 507 straipsniuose numatytų administracinių nusižengimų;
11) Lietuvos Respublikos valstybės kontrolės – dėl šio kodekso 186, 505, 507 straipsniuose numatytų administracinių nusižengimų;
12) Lietuvos Respublikos valstybės saugumo departamento – dėl šio kodekso 393 straipsnio 4, 5, 8, 9 dalyse, 506 straipsnio 4 dalyje, 508, 509, 553, 554, 555, 557^1 straip […]
13) Lietuvos Respublikos valstybinės kultūros paveldo komisijos – dėl šio kodekso 505, 507 straipsniuose numatytų administracinių nusižengimų;
14) Valstybinės energetikos reguliavimo tarybos – dėl šio kodekso 188^2 straipsnyje, 324, 325, 326, 327, 328, 329, 330, 331, 505, 507 straipsniuose numatytų administracin […]
15) Vyriausiosios tarnybinės etikos komisijos nariai ar jos įgalioti tarnautojai – dėl šio kodekso 126 straipsnyje, 224 straipsnio 2 dalyje, 505, 507, 533 straipsniuose n […]
16) žurnalistų etikos inspektorius – dėl šio kodekso 79 straipsnio 1, 2 dalyse, 226^1, 505, 507 straipsniuose, 548 straipsnio 1, 2 dalyse numatytų administracinių nusižen […]
17) Lietuvos Respublikos finansų ministerijos – dėl šio kodekso 185, 195 straipsniuose, 205 straipsnio 7 dalyje, 505, 507 straipsniuose numatytų administracinių nusižengi […]
18) Lietuvos Respublikos kultūros ministerijos – dėl šio kodekso 135, 136 straipsniuose, 496 straipsnio 2 dalyje, 505, 507, 515 straipsniuose numatytų administracinių nus […]
19) Lietuvos Respublikos susisiekimo ministerijos ar jos įgaliotos įstaigos – dėl šio kodekso 48 straipsnio 1, 2 dalyse, 359, 360, 505, 507 straipsniuose numatytų adminis […]
20) Lietuvos Respublikos sveikatos apsaugos ministerijos – dėl šio kodekso 68^1 straipsnyje numatytų administracinių nusižengimų;
21) Lietuvos Respublikos švietimo, mokslo ir sporto ministerijos ar jos įgaliotos įstaigos – dėl šio kodekso 72 straipsnio 4, 5, 6, 7 dalyse, 80, 98^1, 226^1, 505, 507, 5 […]
22) Lietuvos Respublikos ekonomikos ir inovacijų ministerijos – dėl šio kodekso 505, 507, 515 straipsniuose numatytų administracinių nusižengimų;
23) Lietuvos Respublikos žemės ūkio ministerijos ar jos įgaliotų įstaigų – dėl šio kodekso 48 straipsnio 1, 2 dalyse, 121, 178, 181, 256, 312, 313, 335, 336, 505, 507 str […]
24) Lietuvos Respublikos ryšių reguliavimo tarnybos – dėl šio kodekso 79 straipsnio 3, 4 dalyse, 79^1, 147, 147^1 straipsniuose, 224 straipsnio 1 dalyje, 464, 465, 466, 4 […]
25) Valstybės duomenų agentūros – dėl šio kodekso 221, 222, 505, 507 straipsniuose numatytų administracinių nusižengimų;
26) Lietuvos vyriausiojo archyvaro tarnybos ir valstybės archyvų – dėl šio kodekso 116, 117, 118, 504, 505, 507, 522 straipsniuose numatytų administracinių nusižengimų;
27) Narkotikų, tabako ir alkoholio kontrolės departamento – dėl šio kodekso 65, 70, 127, 132, 137, 138, 145, 152, 168, 170 straipsniuose, 209 straipsnio 1, 2, 3, 4, 5, 6, […]
28) Valstybinės atominės energetikos saugos inspekcijos – dėl šio kodekso 47 straipsnio 3 dalyje, 127 straipsnio 1, 2 dalyse, 141, 242, 245, 320, 322, 359, 360, 505, 507, […]
29) Valstybinės duomenų apsaugos inspekcijos – dėl šio kodekso 83 straipsnyje, 224 straipsnio 1 dalyje, 505, 507 straipsniuose numatytų administracinių nusižengimų;
30) Valstybinės maisto ir veterinarijos tarnybos – dėl šio kodekso 45 straipsnyje, 49 straipsnio 1, 2 dalyse, 51, 69, 70, 78 straipsniuose, 127 straipsnio 1, 2 dalyse, 13 […]
31) aplinkos apsaugos valstybinės priežiūros pareigūnai – dėl šio kodekso 48 straipsnio 1, 2 dalyse, 92 straipsnio 1 dalyje, 114 straipsnyje, 235, 236, 236^1, 237, 238, 2 […]
32) Finansinių nusikaltimų tyrimo tarnybos prie Vidaus reikalų ministerijos – dėl šio kodekso 95, 99, 127, 143, 150, 155, 158, 160, 161, 162, 163, 164, 165, 166, 168, 171 […]
33) Valstybės skaitmeninių sprendimų agentūros – dėl šio kodekso 478, 505, 507, 552 straipsniuose numatytų administracinių nusižengimų;
33^1) Lietuvos kalėjimų tarnybos – dėl šio kodekso 71, 76, 77, 108, 109, 115, 137, 226, 481, 485, 490, 492 straipsniuose, 506 straipsnio 4, 4^1 dalyse, 507, 508 straipsni […]
34) Karo policijos – dėl šio kodekso 45 straipsnio 4 dalyje, 46 straipsnio 3 dalyje, 71, 108 straipsniuose, 385 straipsnio 4, 5 dalyse, 393 straipsnio 2, 3, 4, 5, 6, 7, 8 […]
35) Kultūros paveldo departamento prie Kultūros ministerijos – dėl šio kodekso 92 straipsnio 1 dalyje, 144 straipsnio 1, 4, 5 dalyse, 177, 198, 224, 256, 314, 314^1, 351, […]
36) Neteko galios nuo 2020-09-01
37) Lietuvos geologijos tarnybos prie Aplinkos ministerijos įgalioti valstybės tarnautojai – dėl šio kodekso 253, 263 straipsniuose, 265 straipsnio 5 dalyje, 505, 507 str […]
38) Lietuvos metrologijos inspekcijos – dėl šio kodekso 140, 505, 507, 546 straipsniuose numatytų administracinių nusižengimų;
38^1) Lietuvos probacijos tarnybos – dėl šio kodekso 71, 137, 481, 484 ir 485 straipsniuose, 506 straipsnio 4, 4^1 dalyse, 507, 508 straipsniuose numatytų administracinių […]
39) netenka galios 2020-07-01;
40) Lietuvos Respublikos muitinės – dėl šio kodekso 47 straipsnio 3 dalyje, 49 straipsnio 5 dalyje, 63 straipsnio 6 dalyje, 64 straipsnyje, 65 straipsnio 3 dalyje, 66 str […]
41) neteko galios nuo 2017-12-01;
42) Lošimų priežiūros tarnybos prie Lietuvos Respublikos finansų ministerijos – dėl šio kodekso 134, 188^4, 198, 505, 507 straipsniuose numatytų administracinių nusižengi […]
43) valstybinių miškų apsaugos pareigūnai – dėl šio kodekso 110 straipsnyje, 247 straipsnio 1, 2, 3, 4, 5, 6, 6^1, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16 dalyse, 256 straips […]
44) Mobilizacijos ir pilietinio pasipriešinimo departamento prie Krašto apsaugos ministerijos – dėl šio kodekso 505, 507, 516, 517, 517^4 straipsniuose numatytų administr […]
45) Nacionalinės žemės tarnybos prie Aplinkos ministerijos – dėl šio kodekso 113, 333^1, 334, 364, 505, 507 straipsniuose numatytų administracinių nusižengimų;
46) Nacionalinio kibernetinio saugumo centro – dėl šio kodekso 480 straipsnio 3, 4 dalyse, 480^1, 507 straipsniuose numatytų administracinių nusižengimų;
47) Nacionalinio transplantacijos biuro prie Sveikatos apsaugos ministerijos – dėl šio kodekso 60 straipsnio 1, 2 dalyse, 505, 507 straipsniuose numatytų administracinių  […]
48) Nacionalinio visuomenės sveikatos centro prie Sveikatos apsaugos ministerijos – dėl šio kodekso 45 straipsnyje, 48 straipsnio 1, 2 dalyse, 49 straipsnio 1, 2, 4 dalys […]
49) policijos – dėl šio kodekso 45 straipsnio 4 dalyje, 46 straipsnio 3 dalyje, 48, 62, 63, 65, 69, 71 straipsniuose, 72 straipsnio 1, 2, 3 dalyse, 73, 74 straipsniuose,  […]
50) Priešgaisrinės apsaugos ir gelbėjimo departamento prie Vidaus reikalų ministerijos – dėl šio kodekso 254, 279, 286, 288, 491, 493, 505 straipsniuose, 506 straipsnio 4 […]
51) Radiacinės saugos centro – dėl šio kodekso 47, 53 straipsniuose, 127 straipsnio 1, 2 dalyse, 139, 236, 240, 242, 245, 358, 359, 505, 507, 546 straipsniuose numatytų a […]
52) Socialinių paslaugų priežiūros departamento prie Socialinės apsaugos ir darbo ministerijos – dėl šio kodekso 72 straipsnio 4, 5, 6, 7 dalyse, 107, 224, 505, 507 strai […]
53) Vadovybės apsaugos tarnybos – dėl šio kodekso 505 straipsnyje, 506 straipsnio 4, 4^1 dalyse, 507, 514 straipsniuose numatytų administracinių nusižengimų;
54) Valstybės garantuojamos teisinės pagalbos tarnybos – dėl šio kodekso 507, 531 straipsniuose numatytų administracinių nusižengimų;
55) Valstybės sienos apsaugos tarnybos prie Lietuvos Respublikos vidaus reikalų ministerijos – dėl šio kodekso 45 straipsnio 4 dalyje, 46 straipsnio 3 dalyje, 47 straipsn […]
56) Valstybinės akreditavimo sveikatos priežiūros veiklai tarnybos prie Sveikatos apsaugos ministerijos – dėl šio kodekso 54, 55, 59, 61, 72 straipsnio 4, 5, 6, 7 dalyse, […]
>>> 57) Valstybinės augalininkystės tarnybos prie Žemės ūkio ministerijos – dėl šio kodekso 224 straipsnyje, 308^1 straipsnio 5, 7 dalyse, 312, 337, 338, 341, 342, 342^1, 342^2, 342^3, 342^4, 342^5, 342^6, 342^7, 342^8, 342^9, 505, 507 straipsniuose numatytų administracinių nusižengimų;
58) Valstybinės darbo inspekcijos prie Socialinės apsaugos ir darbo ministerijos – dėl šio kodekso 47^1 straipsnyje, 72 straipsnio 4, 5, 6, 7 dalyse, 95, 96, 97, 98, 98^1 […]
59) Valstybės dokumentų technologinės apsaugos tarnybos prie Finansų ministerijos – dėl šio kodekso 505, 507, 550, 551 straipsniuose numatytų administracinių nusižengimų;
60) neteko galios 2019-07-01;
61) neteko galios;
62) neteko galios 2020-01-01;
63) Lietuvos transporto saugos administracijos – dėl šio kodekso 101 straipsnio 5, 6 dalyse, 139 straipsnio 1, 2, 3, 4, 5, 6 dalyse, 150, 256, 307 straipsniuose, 369 stra […]
64) Valstybinės kalbos inspekcijos – dėl šio kodekso 497, 498, 499, 500, 501, 502, 503, 505, 507 straipsniuose numatytų administracinių nusižengimų;
65) Valstybinės ligonių kasos prie Sveikatos apsaugos ministerijos – dėl šio kodekso 56, 57, 57^1, 58, 505, 507 straipsniuose numatytų administracinių nusižengimų;
66) Valstybinės mokesčių inspekcijos – dėl šio kodekso 93, 95, 99, 127, 132, 137, 143, 150, 151, 159, 160, 161, 162, 163, 164, 165, 166, 167, 168, 170, 172, 173, 174, 176 […]
67) Valstybinės teritorijų planavimo ir statybos inspekcijos prie Aplinkos ministerijos – dėl šio kodekso 110, 113, 261 straipsniuose, 333 straipsnio 1, 2, 3, 4, 5, 6 dal […]
68) Valstybinės vaistų kontrolės tarnybos prie Sveikatos apsaugos ministerijos – dėl šio kodekso 60 straipsnio 3 dalyje, 62, 63, 66, 66^1, 67, 68 straipsniuose, 224 strai […]
69) Valstybinės miškų tarnybos įgalioti valstybės tarnautojai – dėl šio kodekso 253 straipsnyje, 271 straipsnio 5 dalyje, 505, 507 straipsniuose numatytų administracinių  […]
70) Valstybinės vartotojų teisių apsaugos tarnybos – dėl šio kodekso 45 straipsnyje, 49 straipsnio 3, 4, 5 dalyse, 49^1 straipsnyje, 50 straipsnio 1, 2, 3, 4, 13, 14, 15, […]
71) Valstybės vaiko teisių apsaugos ir įvaikinimo tarnybos – dėl šio kodekso 72, 73, 74, 75, 80, 505, 507 straipsniuose numatytų administracinių nusižengimų;
72) Valstybinio socialinio draudimo fondo valdybos prie Socialinės apsaugos ir darbo ministerijos ir jos teritorinių skyrių – dėl šio kodekso 187 straipsnio 4 dalyje, 193 […]
73) neteko galios 2019-03-22;
74) Viešojo saugumo tarnybos prie Vidaus reikalų ministerijos – dėl šio kodekso 45 straipsnio 4 dalyje, 46 straipsnio 3 dalyje, 321 straipsnyje, 393 straipsnio 4, 5, 8, 9 […]
75) Viešųjų pirkimų tarnybos – dėl šio kodekso 175, 184, 505, 507, 515 straipsniuose numatytų administracinių nusižengimų;
76) Žuvininkystės tarnybos prie Lietuvos Respublikos žemės ūkio ministerijos – dėl šio kodekso 291, 292, 294 straipsniuose, 295 straipsnio 4, 5 dalyse, 296, 297, 298, 299 […]
77) biudžetinių įstaigų ir viešųjų įstaigų, atsakingų už Viešojo sektoriaus atskaitomybės įstatyme nustatytų viešojo sektoriaus subjektų grupių metinių ataskaitų rinkinių […]
¶2 TAR pastaba. 77 punktas taikomas, kai Lietuvos Respublikos viešojo sektoriaus atskaitomybės įstatymo ir jo įgyvendinamųjų teisės aktų pažeidimai padaryti dėl 2023 metų ir […]
78) Lietuvos kariuomenės Karinių jūrų pajėgų Jūrų gelbėjimo koordinavimo centro – dėl šio kodekso 401^1 straipsnyje numatytų administracinių nusižengimų;
79) Lietuvos kariuomenės struktūrinio padalinio, administruojančio karo prievolę, – dėl šio kodekso 558, 559, 560, 560^1, 561 straipsniuose numatytų administracinių nusiž […]
79^1) alternatyviąją krašto apsaugos tarnybą administruojančios institucijos – dėl alternatyviosios krašto apsaugos tarnybos prievolininkų padarytų šio kodekso 558, 560,  […]
80) Lietuvos Respublikos akademinės etikos ir procedūrų kontrolieriaus tarnybos – dėl šio kodekso 123, 505, 507 straipsniuose numatytų administracinių nusižengimų;
81) saugos ir paskirties reikalavimų valstybinės priežiūros institucijos – dėl šio kodekso 359, 360, 505, 507 straipsniuose numatytų administracinių nusižengimų;
82) savivaldybių administracijų – dėl šio kodekso 45, 46, 48, 78, 114 straipsniuose, 144 straipsnio 1, 4, 5 dalyse, 148, 149, 150, 152, 153, 154, 155, 156, 166, 167, 168  […]
83) savivaldybių vykdomųjų institucijų įgaliotų įstaigų ar įmonių – dėl šio kodekso 224, 319 straipsniuose, 434 straipsnio 2 dalyje, 426 straipsnio 4 dalyje, 439, 445, 44 […]
84) statinių naudojimo priežiūros viešojo administravimo subjektų – dėl šio kodekso 359, 505, 507 straipsniuose numatytų administracinių nusižengimų;
85) teritorijų planavimo valstybinės priežiūros institucijų – dėl šio kodekso 364, 505, 507 straipsniuose numatytų administracinių nusižengimų;
86) neteko galios 2019-01-01;
87) valstybinės priešgaisrinės priežiūros pareigūnai – dėl šio kodekso 224, 279, 286, 288, 505 straipsniuose, 506 straipsnio 4, 4^1 dalyse, 508, 525, 526 straipsniuose nu […]
88) valstybinę kelių transporto kontrolę atliekančių viešojo administravimo subjektų ar jų įgaliotų valstybės ar savivaldybių įstaigų ir įmonių – dėl šio kodekso 434 stra […]
89) Neteko galios nuo 2021-07-01
90) centralizuotai valdomo valstybės turto valdytojo – dėl šio kodekso 148, 149, 505 straipsniuose numatytų administracinių nusižengimų;
91) saugos tyrimus atliekančio Lietuvos Respublikos teisingumo ministerijos struktūrinio padalinio – dėl šio kodekso 376, 376^1, 396, 396^1, 401^1, 413^1, 413^2, 505 stra […]
92) Neteko galios nuo 2025-01-01
93) neteko galios nuo 2019-01-01;
94) Neteko galios nuo 2025-01-01
95) jūrų uostų kapitonai – dėl šio kodekso 399, 400 straipsniuose, 434 straipsnio 3 dalyje, 458, 505 straipsniuose numatytų administracinių nusižengimų;
96) viešosios įstaigos Lietuvos prabavimo rūmų – dėl šio kodekso 142, 198 straipsniuose, 308 straipsnio 20 dalyje, 505 straipsnyje numatytų administracinių nusižengimų;
97) valstybės įmonės Registrų centro – dėl šio kodekso 223 straipsnio 1, 2 dalyse, 505 straipsnyje numatytų administracinių nusižengimų;
98) Audito, apskaitos, turto vertinimo ir nemokumo valdymo tarnybos prie Lietuvos Respublikos finansų ministerijos – dėl šio kodekso 127, 196^1 straipsniuose, 223 straips […]
99) antstoliai – dėl 507 straipsnyje numatytų administracinių nusižengimų;
100) Lietuvos kino centro prie Kultūros ministerijos – dėl šio kodekso 496 straipsnio 1 dalyje, 505, 507 straipsniuose numatytų administracinių nusižengimų;
101) kitų oficialiąją statistiką tvarkančių įstaigų – dėl šio kodekso 221 straipsnyje numatytų administracinių nusižengimų;
102) Migracijos departamento prie Lietuvos Respublikos vidaus reikalų ministerijos – dėl šio kodekso 224, 505, 507, 528, 530, 532, 535, 538, 539, 541, 542 straipsniuose n […]
103) Lietuvos Respublikos žvalgybos kontrolierių įstaigos – dėl šio kodekso 505, 507 straipsniuose numatytų administracinių nusižengimų;
104) Žemės ūkio agentūros prie Žemės ūkio ministerijos – dėl šio kodekso 345, 348 straipsniuose numatytų administracinių nusižengimų;

### 9f47f6fb0f21
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Valstybinės augalininkystės tarnyba prie Žemės ūkio ministerijos“, kuri paskutinį teisės aktą registre priėmė 2013-12-02
Register: „Valstybinės augalininkystės tarnyba prie Žemės ūkio ministerijos“ adopted 232 acts, the first 2010-07-02, the last 2013-12-02.
Adopted / register number of the citing law: Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusižengimų kodeksas

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
171^3 straipsnis. Konstitucinių įstatymų projektų pateikimo ir svarstymo ypatumai
>>> 1. 50 tūkstančių Lietuvos Respublikos piliečių, turinčių rinkimų teisę, Piliečių įstatymų leidybos iniciatyvos konstitucinio įstatymo nustatyta tvarka Seime inicijuotą konstitucinio įstatymo projektą Seimas privalo svarstyti. Šis projektas turi būti pateiktas artimiausiame eilinės Seimo sesijos posėdyje, bet ne anksčiau kaip po 10 darbo dienų nuo jo įregistravimo Seimo posėdžių sekretoriate dienos.
2. Konstitucinių įstatymų projektai po jų pateikimo Seimo posėdyje skelbiami visuomenei svarstyti šio statuto 126 straipsnyje nustatyta tvarka.
3. Konstitucinių įstatymų projektai negali būti svarstomi ir priimami skubos ar ypatingos skubos tvarka.
4. Pagrindinis konstitucinių įstatymų projektus svarstantis komitetas yra Teisės ir teisėtvarkos komitetas. Komitetai, Seimo paskirti papildomais svarstyti konstitucinio įstatymo projektą, savo sprendimą dėl šio projekto privalo priimti likus ne mažiau kaip vienam mėnesiui iki šio projekto svarstymo Teisės ir teisėtvarkos komitete.
5. Teisės ir teisėtvarkos komitetas konstitucinio įstatymo projektą privalo apsvarstyti ne vėliau kaip prieš 10 dienų iki šio projekto svarstymo Seimo posėdyje. Teisės ir teisėtvarkos komiteto išvados ir, jei projektui pritarta, konstitucinio įstatymo projektas ir jo lyginamasis variantas užregistruojami Seimo posėdžių sekretoriate ir paskelbiami Seimo interneto svetainėje.
6. Svarstant konstitucinio įstatymo projektą, Seimo posėdyje neleidžiama riboti diskusijų dėl šio projekto, išskyrus atvejus, kai toks sprendimas priimamas ne mažesne kaip 1/3 visų Seimo narių balsų dauguma.

### cd96a0a871b0
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Seimo posėdžių sekretoriatas“, kuri paskutinį teisės aktą registre priėmė 2012-06-15
Register: „Lietuvos Respublikos Seimo posėdžių sekretoriatas“ adopted 131 acts, the first 2008-05-28, the last 2012-06-15.
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

---

## Lietuvos Respublikos kriminalinės žvalgybos įstatymas
Citing article, whole:
22 straipsnis. Kriminalinės žvalgybos koordinavimas ir teisėtumo kontrolė
>>> 1. Kriminalinės žvalgybos subjektų veiklą koordinuoja ir jų veiklos teisėtumą kontroliuoja prokurorai, rengdami motyvuotus teikimus, numatytus šio įstatymo 10, 11 ir 12 straipsniuose, sankcionuodami ar atsisakydami sankcionuoti veiksmus, nustatytus šio įstatymo 13, 14 ir 15 straipsniuose, ir gaudami informaciją apie veiksmų, nustatytų šio įstatymo 10, 11, 12, 13, 14 ir 15 straipsniuose, atlikimo eigą ir rezultatus, nagrinėdami asmenų skundus dėl galimai pažeistų žmogaus teisių ir laisvių atliekant šio įstatymo 10, 11, 12, 13, 14 ir 15 straipsniuose nustatytus veiksmus. Generalinis prokuroras nustato šio įstatymo 10, 11, 12, 13, 14 ir 15 straipsniuose nustatytų veiksmų koordinavimo ir teisėtumo kontrolės tvarką.
2. Tirdamas asmenų skundus ir kai yra pagrindas dėl kriminalinės žvalgybos subjektų galbūt atliktų neteisėtų veiksmų, prokuroras gali reikalauti kriminalinės žvalgybos subjekto pateikti visą informaciją, susijusią su nagrinėjamu skundu, išskyrus duomenis, galinčius atskleisti kriminalinės žvalgybos slaptųjų dalyvių asmens tapatybę. Šie duomenys gali būti pateikti kriminalinės žvalgybos pagrindinės institucijos vadovo sprendimu generaliniam prokurorui arba jo įgaliotam prokurorui jų motyvuotu prašymu.

### a2ffd9fbe221
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos generalinis prokuroras“, kuri paskutinį teisės aktą registre priėmė 2013-11-13
Register: „Lietuvos Respublikos generalinis prokuroras“ adopted 82 acts, the first 1999-12-29, the last 2013-11-13.
Adopted / register number of the citing law: Lietuvos Respublikos kriminalinės žvalgybos įstatymas

---

## Lietuvos Respublikos sveikatos draudimo įstatymas
Citing article, whole:
31 straipsnis. Valstybinės ligonių kasos teisės
1. Valstybinė ligonių kasa turi teisę:
1) įstatymų ir kitų teisės aktų, reglamentuojančių Privalomojo sveikatos draudimo fondo biudžeto sudarymą, vykdymą bei atskaitomybę, nustatyta tvarka naudoti jai perduotas Privalomojo sveikatos draudimo fondo biudžeto lėšas, kitas teisėtai įgytas lėšas ir turtą;
2) įstatymų ir kitų teisės aktų, reglamentuojančių sutarčių sudarymą, nustatyta tvarka sudaryti sutartis;
3) tikrinti, ar teisingai išrašomos asmens sveikatos priežiūros įstaigų, vaistinių ir šio Įstatymo 26^1 ir 26^2 straipsniuose nurodytų ūkio subjektų sąskaitos, ir su tuo susijusius finansinės apskaitos bei kitus dokumentus;
4) reikalauti grąžinti neteisėtai gautas Privalomojo sveikatos draudimo fondo biudžeto lėšas ir (ar) išieškoti Privalomojo sveikatos draudimo fondo biudžetui padarytą žalą, inter alia, žalą, atsiradusią tais atvejais, kai už sveikatos priežiūros paslaugas, suteiktas apdraustajam dėl fizinių ar juridinių asmenų jo sveikatai padarytos žalos, sumokama iš Privalomojo sveikatos draudimo fondo biudžeto lėšų. Privalomojo sveikatos draudimo fondo biudžetui padaryta žala pripažįstama mažareikšme ir neišieškoma, jeigu jos išieškojimo išlaidos yra didesnės už išieškomą sumą. Žalos Privalomojo sveikatos draudimo fondo biudžetui pripažinimo mažareikšme žala tvarką ir mažareikšmės žalos dydį nustato sveikatos apsaugos ministras;
5) įstatymų, reglamentuojančių vertybinių popierių valdymą ir disponavimą jais, nustatyta tvarka valdyti vertybinius popierius ir jais disponuoti;
6) tvarkyti draudžiamųjų privalomuoju sveikatos draudimu asmens duomenis, įskaitant specialiųjų kategorijų asmens duomenis, privalomojo sveikatos draudimo vykdymo tikslais;
7) įstatymų ir kitų teisės aktų, reglamentuojančių informacijos teikimą, nustatyta tvarka nemokamai gauti iš ministerijų, Vyriausybės įstaigų, savivaldybių institucijų, Valstybinio socialinio draudimo fondo administravimo įstaigų, asmens sveikatos priežiūros įstaigų, kitų įmonių, įstaigų bei organizacijų informaciją, būtiną Valstybinės ligonių kasos funkcijoms atlikti. Tokios informacijos sąrašas nustatomas Valstybinės ligonių kasos nuostatuose;
8) Lietuvos Respublikos civilinio proceso kodekso nustatyta tvarka teikti ieškinius;
>>> 9) teikti siūlymus Sveikatos apsaugos ministerijai, Privalomojo sveikatos draudimo tarybai ir kitoms institucijoms dėl privalomojo sveikatos draudimo organizavimo, šį draudimą reglamentuojančių teisės aktų tobulinimo.
2. Valstybinė ligonių kasa turi ir kitų teisių, kurios nustatytos įstatymuose, Valstybinės ligonių kasos nuostatuose ir kituose teisės aktuose.

### a18073ced03c
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Privalomojo sveikatos draudimo taryba“, kuri paskutinį teisės aktą registre priėmė 2002-04-23
Register: „Privalomojo sveikatos draudimo taryba“ adopted 36 acts, the first 1999-02-11, the last 2002-04-23.
Adopted / register number of the citing law: Lietuvos Respublikos sveikatos draudimo įstatymas

---

## Lietuvos Respublikos įstatymas dėl amnestijos akto
Citing article, whole:
14 straipsnis. Šio amnestijos akto taikymas
1. Amnestija pagal šį įstatymą gali būti taikoma ir tuo atveju, kai asmeniui iki šio įstatymo įsigaliojimo dienos buvo taikytas anksčiau priimtas įstatymas dėl amnestijos.
>>> 2. Amnestija taikoma asmenims, nuteistiems už nusikalstamas veikas, padarytas iki 2018 m. spalio 1 d.

### xb3a98d22ace
Tool says: a time limit has passed.
Details: terminas 2018-10-01 ankstesnis už priėmimo datą 2018-11-15 | limit: 2018-10-01, adopted: 2018-11-15
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
>>> 73 straipsnis. Seimo posėdžių sekretoriatas techniškai
¶1 aptarnauja Seimo posėdžius ir vykdo su tuo susijusius Seimo
¶2 Pirmininko, jo pavaduotojų ir kanclerio nurodymus. Sekretoriatas
¶3 sudaromas iš Seimo darbuotojų.
¶4 Seimo posėdžių sekretoriatas:
1) rūpinasi tinkamu techniniu posėdžių parengimu ir pagalba
¶5 Seimo nariams posėdžių metu;
2) rūpinasi, kad posėdžiui reikalinga medžiaga būtų laiku
¶6 pateikta Seimo nariams ir posėdžio pirmininkui;
3) registruoja posėdyje dalyvaujančius Seimo narius, priima
¶7 iš Seimo narių pareiškimus dėl negalėjimo dalyvauti posėdyje ir
¶8 praneša apie tai posėdžio pirmininkui bei Seimo Pirmininkui;
4) priima iš Seimo narių raštiškus pageidavimus pasisakyti
¶9 ir perduoda juos posėdžio pirmininkui;
5) priima ir registruoja Seimo narių klausimus bei
¶10 paklausimus, perduoda juos atitinkamai Seimo Pirmininkui ar
¶11 kancleriui ir padeda kontroliuoti jų eigą;
6) priima iš Seimo narių kitus raštiškus pareiškimus,
¶12 pasiūlymus, protestus bei pageidavimus ir perduoda juos
¶13 adresatams;
7) pasirūpina posėdžių vertimu;
8) teikia informaciją apie posėdį Seimo aparato padaliniams;
9) registruoja teikiamus įstatymų projektus;
10) vykdo kitus Seimo Pirmininko, posėdžio pirmininko,
¶14 Seimo kanclerio pavedimus. 11a skirsnis. Sesijos darbų
¶15 programa ir posėdžių darbotvarkė

### e846cdbc3b22
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Seimo posėdžių sekretoriatas“, kuri paskutinį teisės aktą registre priėmė 2012-06-15
Register: „Lietuvos Respublikos Seimo posėdžių sekretoriatas“ adopted 131 acts, the first 2008-05-28, the last 2012-06-15.
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

---

## Lietuvos Respublikos prokuratūros įstatymas
Citing article, whole:
23 straipsnis. Generalinio prokuroro ir jo pavaduotojų tarnybos ypatumai
>>> 1. Generalinis prokuroras Generalinės prokuratūros, teritorinių prokuratūrų, generalinio prokuroro ir jo pavaduotojų, prokurorų kompetenciją nustato įsakymu patvirtindamas Kompetencijos nuostatus.
2. Kai nėra generalinio prokuroro, šias pareigas eina generalinio prokuroro paskirtas generalinio prokuroro pavaduotojas, o jeigu generalinis prokuroras jį pavaduojančio asmens nepaskyrė, – didesnį tarnybos Generalinėje prokuratūroje stažą turintis generalinio prokuroro pavaduotojas.
>>> 3. Generaliniam prokurorui ir jo pavaduotojams netaikomos šio Įstatymo 25 straipsnio 1 dalies, 26 straipsnio, 30 straipsnio 3 dalies, 31–34, 36, 37 straipsnių, 39 straipsnio 3 dalies, 40–44 straipsnių, 45 straipsnio 1–6 dalių, 46, 48 straipsnių ir 53 straipsnio 2 dalies nuostatos.
>>> 4. Generalinio prokuroro ir jo pavaduotojų asmens ir jų šeimos narių ar turto apsauga užtikrinama Vyriausybės ar jos įgaliotos institucijos nustatyta tvarka ir sąlygomis.
5. Buvęs generalinis prokuroras ir jo pavaduotojas be egzaminų ir atrankos gali būti paskirti į bet kurias laisvas prokuroro pareigas.
Penktasis skirsnis
Priėmimas į tarnybą prokuratūroje

### 206b9dd54058
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos generalinis prokuroras“, kuri paskutinį teisės aktą registre priėmė 2013-11-13
Register: „Lietuvos Respublikos generalinis prokuroras“ adopted 82 acts, the first 1999-12-29, the last 2013-11-13.
Adopted / register number of the citing law: Lietuvos Respublikos prokuratūros įstatymas

### 07a69df96414
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos generalinis prokuroras“, kuri paskutinį teisės aktą registre priėmė 2013-11-13
Register: „Lietuvos Respublikos generalinis prokuroras“ adopted 82 acts, the first 1999-12-29, the last 2013-11-13.
Adopted / register number of the citing law: Lietuvos Respublikos prokuratūros įstatymas

### dd48d3f726de
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos generalinis prokuroras“, kuri paskutinį teisės aktą registre priėmė 2013-11-13
Register: „Lietuvos Respublikos generalinis prokuroras“ adopted 82 acts, the first 1999-12-29, the last 2013-11-13.
Adopted / register number of the citing law: Lietuvos Respublikos prokuratūros įstatymas

---

## Lietuvos Respublikos vienkartinių kompensacijų asmenims, kurių sveikatai padaryta žala likviduojant Černobylio atominės elektrinės avarijos padarinius, ir jų še
Citing article, whole:
3 straipsnis. Asmenys, turintys teisę į vienkartinę kompensaciją dalyviui ir jo šeimos nariams
1. Teisę į vienkartinę kompensaciją dalyviui turi asmenys, atitinkantys visas šias sąlygas:
1) dalyvavę likviduojant Černobylio atominės elektrinės avarijos padarinius (buvę atsargos ir būtinosios karinės tarnybos kariai ir (arba) gyventojai, laikinai išsiųsti dirbti į 30 kilometrų nuo avarijos židinio esančią zoną arba statyti Slavutičiaus miesto Ukrainoje):
a) išsiųsti iš Lietuvos, o jeigu buvo išsiųsti ne iš Lietuvos, yra Lietuvos Respublikos piliečiai, kuriems panašaus pobūdžio kompensacijos ar išmokos neišmokėjo užsienio valstybė, ir
>>> b) kurių sveikatai padaryta žala: šio įstatymo 5 straipsnyje nustatyta tvarka nustatyta liga, susijusi su dalyvavimu likviduojant Černobylio atominės elektrinės avarijos padarinius, arba Asmens su negalia teisių apsaugos pagrindų įstatymo nustatyta tvarka nustatytas 45 procentų ar didesnis netektas dalyvumas (iki 2023 m. gruodžio 31 d. – 45 procentų ar didesnis netektas darbingumas; iki 2005 m. birželio 30 d. pripažinti I, II ar III grupės invalidais) dėl ligos, susijusios su dalyvavimu likviduojant Černobylio atominės elektrinės avarijos padarinius;
2) kreipimosi dėl vienkartinės kompensacijos dalyviui skyrimo dieną ir sprendimo dėl šios kompensacijos skyrimo priėmimo dieną deklaravę gyvenamąją vietą Lietuvos Respublikoje arba įtraukti į gyvenamosios vietos nedeklaravusių asmenų apskaitą Lietuvos Respublikos gyvenamosios vietos deklaravimo įstatymo nustatyta tvarka.
2. Teisę į vienkartinę kompensaciją dalyvio šeimos nariams turi asmenų, nurodytų šio straipsnio 1 dalyje, (toliau – dalyviai) mirusių nuo ligos, susijusios su dalyvavimu likviduojant Černobylio atominės elektrinės avarijos padarinius, šeimos nariai: tėvai (įtėviai), kitos santuokos nesudaręs sutuoktinis, vaikai (įvaikiai) (toliau kartu – šeimos nariai), atitinkantys visas šias sąlygas:
1) panašaus pobūdžio kompensacijos ar išmokos jiems neišmokėjo užsienio valstybė;
2) kreipimosi dėl vienkartinės kompensacijos dalyvio šeimos nariams skyrimo dieną ir sprendimo dėl šios kompensacijos skyrimo priėmimo dieną deklaravę gyvenamąją vietą Lietuvos Respublikoje arba įtraukti į gyvenamosios vietos nedeklaravusių asmenų apskaitą Gyvenamosios vietos deklaravimo įstatymo nustatyta tvarka.

### x7cdebdb5bcf
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-10-17 | limit: 2023-12-31, adopted: 2024-10-17
Adopted / register number of the citing law: Lietuvos Respublikos vienkartinių kompensacijų asmenims, kurių sveikatai padaryta žala likviduojant Černobylio atominės elektrinės avarijos padarinius, ir jų šeimos nariams, taip pat asmenims, Antrojo

### x36f59e4f86e
Tool says: a time limit has passed.
Details: terminas 2005-06-30 ankstesnis už priėmimo datą 2024-10-17 | limit: 2005-06-30, adopted: 2024-10-17
Adopted / register number of the citing law: Lietuvos Respublikos vienkartinių kompensacijų asmenims, kurių sveikatai padaryta žala likviduojant Černobylio atominės elektrinės avarijos padarinius, ir jų šeimos nariams, taip pat asmenims, Antrojo

---

## Lietuvos Respublikos elektros energetikos įstatymas
Citing article, whole:
74^1 straipsnis. Viešuosius interesus atitinkančių paslaugų kaina
1. Taryba, atsižvelgdama į šio straipsnio nuostatas, nustato viešuosius interesus atitinkančių paslaugų kainą ir ją sudarančių atskirų sudedamųjų dalių kainas pagal šio įstatymo 74 straipsnio 2 dalyje nustatytą viešuosius interesus atitinkančių paslaugų sąrašą.
>>> 2. Vartotojai, atitinkantys šio straipsnio [[3 dalyje]] nustatytus reikalavimus, iki kiekvienų metų liepos 1 dienos už vartotojo suvartotą elektros energijos kiekį, viršijantį 1 GWh per praėjusius kalendorinius metus, turi teisę Vyriausybės nustatyta tvarka už praėjusius kalendorinius metus susigrąžinti 85 procentus sumokėtos Tarybos nustatytos viešuosius interesus atitinkančių paslaugų kainos dalies, susijusios su elektros energijos gamyba naudojant atsinaujinančius energijos išteklius.
3. Šio straipsnio 2 dalyje nustatyta viešuosius interesus atitinkančių paslaugų kainos dalies susigrąžinimo tvarka, viešuosius interesus atitinkančių paslaugų kainos dalies administravimo ir elektros energijos naudojimo intensyvumo bendrojoje pridėtinėje vertėje apskaičiavimo tvarka taikoma vartotojams, kurie atitinka šiuos reikalavimus:
1) pagrindinę veiklą vykdo Vyriausybės patvirtintuose elektros energiją intensyviai naudojančiuose sektoriuose, kaip jie apibrėžti 2014 m. birželio 28 d. Europos Komisijos komunikato „2014–2020 m. Valstybės pagalbos aplinkos apsaugai ir energetikai gairės“ (2014/C 200/01) 3 priede. Vyriausybė nustato kitus sektorius, kaip jie apibrėžti 2014 m. birželio 28 d. Europos Komisijos komunikato „2014–2020 m. Valstybės pagalbos aplinkos apsaugai ir energetikai gairės“ (2014/C 200/01) 5 priede, kuriuose pagrindinę veiklą vykdantiems vartotojams taikoma šio straipsnio 2 dalyje nustatyta tvarka, jeigu jų elektros energijos naudojimo intensyvumas yra ne mažesnis kaip 20 procentų bendrosios pridėtinės vertės;
2) per kalendorinius metus suvartoja ne mažiau kaip 1 GWh elektros energijos;
3) neturi pradelstų mokėjimų viešuosius interesus atitinkančių paslaugų lėšų administratoriui už viešuosius interesus atitinkančias paslaugas;
4) Energijos vartojimo efektyvumo didinimo įstatymo 13 straipsnyje nustatyta tvarka pateikia energijos vartojimo audito ataskaitą ir su energetikos ministro įgaliota institucija ar įstaiga sudaro šio straipsnio 5 dalyje nurodytą sutartį, kuria įsipareigoja pateikti energijos vartojimo audito ataskaitą ne rečiau kaip kas 4 metai po anksčiau atlikto energijos vartojimo audito, ir numato šio straipsnio 5 dalyje nurodytų energijos vartojimo efektyvumo didinimo priemonių diegimo tvarką;
5) yra įsidiegę energijos vartojimo audito ataskaitoje nurodytas geriausias esamas energijos vartojimo efektyvumo didinimo priemones arba jas diegia šio straipsnio 5 dalyje nustatyta tvarka;
6) nėra priskiriami sunkumų patiriančios įmonės kategorijai, kaip tai apibrėžta 2004 m. spalio 1 d. Europos Komisijos komunikate „Bendrijos gairės dėl valstybės pagalbos sunkumus patiriančioms įmonėms sanuoti ir restruktūrizuoti“ (2004/C 244/02);
7) jiems nėra išduotas vykdomasis raštas sumoms išieškoti pagal Europos Komisijos sprendimą, kuriame valstybės pagalba skelbiama neteisėta ir nesuderinama su vidaus rinka. Viešuosius interesus atitinkančių paslaugų kainos dalies susigrąžinimo tvarka negali būti taikoma tol, kol nebus sugrąžinta neteisėta ir nesuderinama su vidaus rinka gauta valstybės pagalba.
4. Vartotojų atitikties šio straipsnio 3 dalyje nustatytiems reikalavimams vertinimą atlieka Energetikos ministerijos įgaliota institucija ar įstaiga Vyriausybės nustatyta tvarka.
5. Šio straipsnio 3 dalyje nustatytus reikalavimus atitinkantys vartotojai, kurie nėra įsidiegę energijos vartojimo audito ataskaitoje nurodytų geriausių esamų energijos vartojimo efektyvumo didinimo priemonių ir kuriems atliktose energijos vartojimo audito ataskaitose nustatytos rekomendacijos dėl energijos vartojimo efektyvumo didinimo priemonių, gali pasinaudoti šio straipsnio 2 dalyje nustatyta teise, jeigu su Energetikos ministerijos įgaliota institucija ar įstaiga sudaro sutartį, kuria įsipareigoja geriausioms esamoms energijos vartojimo efektyvumo didinimo priemonėms įsidiegti per 4 metų laikotarpį nuo sutarties sudarymo skirti ne mažiau kaip 75 procentus šio straipsnio 2 dalies pagrindu galimos susigrąžintos sumos ir ne mažiau kaip pusę jos investuoti per laikotarpio pirmuosius 2 metus.
6. Vartotojai, neatitinkantys nors vieno iš šio straipsnio 3 dalyje numatytų reikalavimų, ir (ar) vartotojai, kurie šio straipsnio 5 dalyje nustatyta tvarka neįsidiegia geriausių esamų energijos vartojimo efektyvumo didinimo priemonių, moka visą pagal šio straipsnio 1 dalį Tarybos nustatytą viešuosius interesus atitinkančių paslaugų kainą. Vartotojai privalo Energetikos ministerijos įgaliotai institucijai ar įstaigai per 60 kalendorinių dienų nuo jos pareikalavimo grąžinti šio straipsnio 5 dalyje nustatyta tvarka geriausioms esamoms energijos vartojimo efektyvumo didinimo priemonėms diegti skirtą, bet nepanaudotą viešuosius interesus atitinkančių paslaugų lėšų dalį.
7. Elektros energiją intensyviai naudojančių sektorių sąrašą, sektorių, kuriuose veikiantiems vartotojams taip pat taikoma šio straipsnio 2 dalyje nustatyta tvarka, sąrašą, pagal šį straipsnį nustatytos viešuosius interesus atitinkančių paslaugų kainos dalies administravimo, susigrąžinimo ir elektros energijos naudojimo intensyvumo bendrojoje pridėtinėje vertėje apskaičiavimo, kuriuos atlieka Energetikos ministerijos įgaliota institucija ar įstaiga, tvarką nustato Vyriausybė.
TAR pastaba. 74^1 straipsnio nuostatos taikomos gavus Europos Komisijos pritarimą pagal Sutarties dėl Europos Sąjungos veikimo 108 straipsnio 3 dalies nuostatas, bet ne anksčiau kaip 2019 m. sausio 1 d.

### 765cc597694d
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 74^1 str. 2 d. siunčia į 74^1 str. 3 d., o 74^1 str. 3 d. 1 p. ( elektros energetikos įstatymas) siunčia atgal į 74^1 str. 2 d.
Reference: „3 dalyje“ at 74^1 str. 2 d.
The other provision (74^1 str. 3 d. 1 p.): Valstybės pagalbos aplinkos apsaugai ir energetikai gairės“ (2014/C 200/01) 5 priede, kuriuose pagrindinę veiklą vykdantiems vartotojams taikoma šio straipsnio 2 dalyje nustatyta tvarka, jeigu jų elektros energijos naudojimo intensyvumas yra ne mažesnis kaip 20 procentų bendrosios pridėtinės vertės;
Adopted / register number of the citing law: Lietuvos Respublikos elektros energetikos įstatymas

---

## Lietuvos Respublikos geležinkelių transporto eismo saugos įstatymas
Citing article, whole:
1 straipsnis. Įstatymo paskirtis ir taikymo sritis
1. Šis įstatymas nustato valstybės institucijų ir įstaigų teises ir pareigas įgyvendinant geležinkelių transporto eismo saugos politiką, geležinkelių transporto eismo saugos reikalavimus, geležinkelių infrastruktūros valdytojų, geležinkelio įmonių (vežėjų) ir kitų asmenų, kurie gali turėti įtakos geležinkelių sistemos saugiam eksploatavimui, teises ir pareigas užtikrinant eismo saugą.
2. Šio įstatymo tikslas – apsaugoti fizinių asmenų gyvybę, sveikatą ir turtą, gerinti geležinkelių transporto eismo sąlygas, taip pat mažinti neigiamą poveikį aplinkai ir užtikrinti bendrųjų geležinkelių transporto eismo saugos tikslų įgyvendinimą ir geležinkelių sistemos sąveikumą.
>>> 3. Šio įstatymo nuostatos, taikytinos geležinkelio įmonėms (vežėjams), mutandis mutandis taikomos kitoms įmonėms (juridiniams asmenims, kitoms organizacijoms, juridinių asmenų, kitų organizacijų filialams), kurios neįgijusios geležinkelio įmonės (vežėjo) licencijos naudojasi geležinkelių infrastruktūra, manevruodamos ir (ar) važiuodamos į geležinkelių infrastruktūros objektų statybos, remonto ir (ar) techninės priežiūros darbų atlikimo vietą ar iš jos.
4. Šio įstatymo, išskyrus 16^1 straipsnį, reikalavimai taikomi 1 435 mm ir 1 520 mm pločio vėžių Lietuvos Respublikos geležinkelių tinklui, o šio įstatymo 13 straipsnis taip pat taikomas ir kitokio negu 1 435 mm ir 1 520 mm pločio vėžių Lietuvos Respublikos geležinkelių tinklui.
5. Šio įstatymo nuostatos yra suderintos su šio įstatymo priede nurodytais Europos Sąjungos teisės aktais.

### c3793e4c4f8f
Tool says: the same word twice.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos geležinkelių transporto eismo saugos įstatymas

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

## Lietuvos Respublikos politinių organizacijų įstatymas
Citing article, whole:
8^1 straipsnis. Politinių organizacijų narių registras
1. Politinių organizacijų narių registras – tai Politinių organizacijų narių registro informacinėje sistemoje tvarkomas duomenų apie politinių organizacijų narius rinkinys.
2. Politinių organizacijų narių registro informacinės sistemos objektas – politinių organizacijų nariai. Šioje informacinėje sistemoje tvarkomi šie politinės organizacijos narių duomenys: vardas, pavardė, asmens kodas, deklaruotos gyvenamosios vietos adresas, pilietybė, duomenys apie neveiksnumą politinės veiklos srityje arba civilinio veiksnumo politinės veiklos srityje apribojimą, narystės politinėje organizacijoje pradžios ir pabaigos datos.
3. Politinių organizacijų narių registro informacinės sistemos paskirtis – registruoti šio straipsnio 2 dalyje nurodytus objektus, rinkti, kaupti, apdoroti, sisteminti, saugoti Politinių organizacijų narių registro duomenis ir teikti juos valstybės ir savivaldybių institucijoms ir įstaigoms, kitiems valstybės registrams ir valstybės informacinėms sistemoms, įstatymų nustatytas funkcijas atliekantiems valstybės įgaliotiems asmenims, taip pat fiziniams ir juridiniams asmenims įstatymų ir kitų teisės aktų nustatyta tvarka.
4. Politinių organizacijų narių registro informacinės sistemos, jos duomenų ir šioje informacinėje sistemoje tvarkomų asmens duomenų valdytoja yra Teisingumo ministerija.
5. Politinių organizacijų narių registro informacinės sistemos tvarkytojas ir registro duomenų tvarkytojas paskiriami teisingumo ministro įsakymu, kuriuo tvirtinami Politinių organizacijų narių registro informacinės sistemos nuostatai.
6. Politinių organizacijų narių įregistravimo Politinių organizacijų narių registro informacinėje sistemoje ir išregistravimo iš jos tvarka nustatoma šios informacinės sistemos nuostatuose.
7. Asmuo tampa politinės organizacijos nariu nuo jo duomenų įregistravimo Politinių organizacijų narių registro informacinėje sistemoje dienos. Asmens narystė politinėje organizacijoje pasibaigia jo duomenų išregistravimo iš šios informacinės sistemos dieną.
8. Politinei organizacijai įstatuose nustatyta tvarka priėmus sprendimą priimti asmenį į politinę organizaciją arba gavus politinės organizacijos nario prašymą nutraukti narystę politinėje organizacijoje, politinės organizacijos vadovas arba jo įgaliotas asmuo naujo politinės organizacijos nario arba narystę nutraukusio asmens duomenis Politinių organizacijų narių registro duomenų tvarkytojui pateikia ne vėliau kaip per 5 darbo dienas nuo sprendimo priimti narį į politinę organizaciją priėmimo dienos arba nuo politinės organizacijos nario prašymo nutraukti narystę gavimo dienos. Įsteigta politinė organizacija savo narių sąrašą Politinių organizacijų narių registro duomenų tvarkytojui pateikia ne vėliau kaip per 5 darbo dienas nuo politinės organizacijos įregistravimo Juridinių asmenų registro informacinėje sistemoje dienos.
9. Politinės organizacijos narys narystę politinėje organizacijoje gali nutraukti politinės organizacijos įstatuose nustatyta tvarka arba pateikdamas prašymą Politinių organizacijų narių registro duomenų tvarkytojui. Kai politinės organizacijos vadovas arba jo įgaliotas asmuo per šio straipsnio 8 dalyje nustatytą terminą Politinių organizacijų narių registro duomenų tvarkytojui nepateikia duomenų dėl narystės politinėje organizacijoje nutraukimo, politinės organizacijos narys, Politinių organizacijų narių registro informacinės sistemos nuostatuose nustatyta tvarka gavęs patvirtinimą dėl savo narystės, prašymą nutraukti narystę politinėje organizacijoje gali pateikti Politinių organizacijų narių registro duomenų tvarkytojui šios informacinės sistemos nuostatuose nustatyta tvarka.
10. Politinių organizacijų narių registro duomenų tvarkytojas gali atsisakyti įregistruoti Politinių organizacijų narių registro informacinės sistemos objektą tik šiais atvejais:
1) politinės organizacijos vadovas arba jo įgaliotas asmuo pateikė prašymą įregistruoti šios informacinės sistemos objektą arba pakeisti šio objekto duomenis neturėdamas tokios teisės;
2) pateiktas netinkamos formos prašymas;
3) pateiktame prašyme nurodyti ne visi šio straipsnio 2 dalyje nurodyti duomenys arba jie yra netikslūs ar klaidingi;
4) pateikti asmens duomenys įtraukti į kitos politinės organizacijos narių sąrašą;
5) asmuo neatitinka šio įstatymo 5 straipsnyje nustatytų reikalavimų;
6) asmuo pripažintas neveiksniu politinės veiklos srityje arba apribotas jo veiksnumas dalyvauti politinėje veikloje;
7) inicijuojamas politinės organizacijos likvidavimas arba politinė organizacija turi reorganizuojamos ar likviduojamos organizacijos teisinį statusą.
11. Atsisakymas įregistruoti Politinių organizacijų narių registro informacinės sistemos objektą, keisti jo duomenis ar išregistruoti šį objektą gali būti skundžiamas teismui įstatymų nustatyta tvarka.
12. Politinių organizacijų narių registro informacinėje sistemoje tvarkomi duomenys turi prima facie galią ir tvarkomi bei saugomi vadovaujantis šiuo įstatymu, Politinių organizacijų narių registro informacinės sistemos nuostatais ir kitais teisės aktais. Bet kokie duomenų pakeitimai įsigalioja tik nuo jų įregistravimo šioje informacinėje sistemoje dienos.
13. Politinių organizacijų narių registro informacinės sistemos objektai įregistruojami Politinių organizacijų narių registro informacinėje sistemoje ir išregistruojami iš šios informacinės sistemos, taip pat registro informacinės sistemos duomenys įrašomi ir keičiami neatlygintinai.
14. Politinių organizacijų narių registro informacinėje sistemoje tvarkomi duomenys, informacija, šiai informacinei sistemai pateikti dokumentai ir (ar) jų kopijos teikiami už atlyginimą, išskyrus Lietuvos Respublikos valstybės informacinių išteklių valdymo įstatyme, Europos Sąjungos teisės aktuose ir Politinių organizacijų narių registro informacinės sistemos nuostatuose nustatytas išimtis.
>>> 15. Žurnalistai Lietuvos Respublikos visuomenės informavimo įstatymo nustatytomis sąlygomis iš Politinių organizacijų narių registro informacinės sistemos turi teisę gauti esamus ir buvusius politinių organizacijų narių duomenis, išskyrus fizinio asmens asmens kodą, deklaruotos gyvenamosios vietos adresą ir duomenis apie fizinio asmens neveiksnumą politinės veiklos srityje arba civilinio veiksnumo apribojimą politinės veiklos srityje.

### ad19be306e24
Tool says: the same word twice.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos politinių organizacijų įstatymas

---

## Dėl Lietuvos Respublikos religinių bendruomenių ir bendrijų įstatymo įgyvendinimo tvarkos
Citing article, whole:
5 straipsnis
>>> ¶1 Statistikos departamentas iki 1996 m. sausio 1 d. pateikia Teisingumo ministerijai tikslų tradicinių Lietuvoje egzistuojančių religinių bendruomenių ir bendrijų sąrašą. Jame turi būti nurodyta religinės bendruomenės ar bendrijos visas pavadinimas, vadovybė, valdymo institucija, adresai.
¶2 Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
¶3 RESPUBLIKOS PREZIDENTAS ALGIRDAS BRAZAUSKAS
¶4 ______________

### f7573a5b610c
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Statistikos departamentas“, kuri paskutinį teisės aktą registre priėmė 2011-05-13
Register: „Statistikos departamentas“ adopted 63 acts, the first 2010-09-03, the last 2011-05-13.
Adopted / register number of the citing law: Dėl Lietuvos Respublikos religinių bendruomenių ir bendrijų įstatymo įgyvendinimo tvarkos

---

## Lietuvos Respublikos vaikų išlaikymo išmokų įstatymas
Citing article, whole:
2 straipsnis. Pagrindinės šio įstatymo sąvokos
1. Išmokų administratorius – Valstybinio socialinio draudimo fondo valdyba prie Socialinės apsaugos ir darbo ministerijos ir jos paskirta Valstybinio socialinio draudimo fondo administravimo įstaiga.
>>> 2. Pareiškėjas – vienas iš tėvų, su kuriuo teismo sprendimu arba tėvų susitarimu nustatyta vaiko gyvenamoji vieta, arba vyresnis negu 18 metų asmuo, kuriam nustatytas 0–25 procentų dalyvumo lygis (iki 2023 m. gruodžio 31 d. – 0–25 procentų darbingumo lygis ar didelių specialiųjų poreikių lygis arba iki 2005 m. birželio 30 d. – I invalidumo grupė) ir kuriam iki sukankant 18 metų buvo nustatytas neįgalumo lygis, arba globėjas (rūpintojas), kurie kreipiasi į išmokų administratorių dėl išmokų.
3. Skolininkas – asmuo, kuris teismo sprendimu arba pagal teismo patvirtintą vaiko išlaikymo sutartį privalo mokėti vaiko išlaikymo lėšas, bet nevykdo teismo sprendimo arba nemoka visos teismo priteistos sumos.
4. Vaiko išlaikymo lėšos – lėšos vaikui išlaikyti, kurias privalo skirti asmuo pagal teismo sprendimą arba teismo patvirtintą vaiko išlaikymo sutartį ir kurios mokamos kiekvieną mėnesį.
5. Kitos šiame įstatyme vartojamos sąvokos suprantamos taip, kaip jos apibrėžtos Lietuvos Respublikos valstybinio socialinio draudimo įstatyme.
II SKYRIUS
IŠMOKŲ ŠALTINIAI, IŠMOKŲ ADMINISTRATORIAUS SĄNAUDŲ KOMPENSAVIMAS, IŠMOKŲ ADMINISTRATORIAUS TEISĖS

### x740b9902057
Tool says: a time limit has passed.
Details: terminas 2005-06-30 ankstesnis už priėmimo datą 2006-12-19 | limit: 2005-06-30, adopted: 2006-12-19
Adopted / register number of the citing law: Lietuvos Respublikos vaikų išlaikymo išmokų įstatymas

---

## LIETUVOS RESPUBLIKOS STATYBOS ĮSTATYMO NR. I-1240 1, 2, 3, 4, 5, 6, 11^1, 12, 14, 15, 17, 18, 22, 24, 26, 27, 27^1, 28, 34, 37, 39, 47, 49, 51, 52^1, 53, 55, 56
Citing article, long: the part in question whole, the rest shortened:
15 straipsnis. 24 straipsnio pakeitimas
1. Pakeisti 24 straipsnio 1 dalies nuostatą iki dvitaškio ir ją išdėstyti taip:
„1. Atsižvelgiant į statinio kategoriją ir statybos darbų rūšį, rengiami statinio projektai:“.
2. Papildyti 24 straipsnio 1 dalį 13 punktu:
„13) nekilnojamojo turto kadastro objektų formavimo projektas – šio įstatymo 28 straipsnyje nustatyta tvarka užbaigtame statyti statinyje atskirais nekilnojamojo turto ka […]
3. Papildyti 24 straipsnį 2^2, 2^3 ir 2^4 dalimis:
>>> „2^2. Nekilnojamojo turto registre registruotiems statiniams (jų dalims), kurie, turint statybą leidžiantį dokumentą, pradėti statyti iki 2010 m. sausio 1 d. ir neužbaigti ir kurių statybą leidžiantis dokumentas nebegalioja, leidžiama parengti statinių (jų dalių) rekonstravimo arba remonto projektus, aprašus ir pagal juos gauti statybą leidžiančius dokumentus. Statinių (jų dalių), kurie pradėti statyti iki 2010 m. sausio 1 d., statybos pradžia nustatoma vadovaujantis aplinkos ministro nustatyta tvarka.
2^3. Kai projektiniuose pasiūlymuose numatyta atskirus statinius statyti etapais, galima rengti atskirų statinių techninius darbo projektus.
2^4. Kai šio įstatymo nustatyta tvarka privaloma gauti statybą leidžiantį dokumentą, statinio projektas rengiamas dviem etapais: pirma rengiami projektiniai pasiūlymai, p […]
4. Pakeisti 24 straipsnio 3 dalį ir ją išdėstyti taip:
„3. Statinio projektas turi būti parengtas, kai privaloma gauti šio įstatymo 27 straipsnio 1 dalies 1–7 punktuose nurodytus statybą leidžiančius dokumentus, šio įstatymo  […]
5. Pakeisti 24 straipsnio 4 dalį ir ją išdėstyti taip:
„4. Specialiesiems reikalavimams gauti statytojas (užsakovas) pateikia savivaldybės administracijai prašymą ir aplinkos ministro nustatytą užpildytą formą su žemės sklypo […]
6. Pakeisti 24 straipsnio 6 dalies nuostatą iki dvitaškio ir ją išdėstyti taip:
„6. Savivaldybės administracija, gavusi šio straipsnio 4 dalyje nurodytus duomenis, per 3 darbo dienas pateikia aplinkos ministro patvirtintos formos paraiškas:“.
7. Pakeisti 24 straipsnio 7 dalį ir ją išdėstyti taip:
„7. Specialieji paveldosaugos reikalavimai ir specialieji saugomos teritorijos tvarkymo ir apsaugos reikalavimai parengiami per 7 darbo dienas gavus savivaldybės administ […]
8. Pakeisti 24 straipsnio 8 dalį ir ją išdėstyti taip:
„8. Specialiuosius paveldosaugos reikalavimus, specialiuosius saugomos teritorijos tvarkymo ir apsaugos reikalavimus, specialiuosius architektūros reikalavimus nagrinėja, […]
9. Pakeisti 24 straipsnio 9 dalį ir ją išdėstyti taip:
„9. Savivaldybės mero sudarytoje komisijoje, kurios darbo nuostatus tvirtina aplinkos ministras, turi dalyvauti specialiuosius paveldosaugos reikalavimus, specialiuosius  […]
1) siūlyti savivaldybės vyriausiajam architektui išduoti specialiuosius reikalavimus vadovaujantis šios komisijos suderintais specialiaisiais paveldosaugos reikalavimais, […]
2) perduoti ginčą nagrinėti aplinkos ministro ir kultūros ministro sudarytai komisijai (jeigu nepriimamas šios dalies 1 punkte nurodytas sprendimas ar atsiranda bent vien […]
10. Pakeisti 24 straipsnio 11 dalį ir ją išdėstyti taip:
„11. Per 10 darbo dienų išnagrinėjusi ginčą dėl specialiųjų paveldosaugos reikalavimų, specialiųjų saugomos teritorijos tvarkymo ir apsaugos reikalavimų ir specialiųjų ar […]
11. Papildyti 24 straipsnį 11^1 ir 11^2 dalimis:
„11^1. Specialieji architektūros reikalavimai, taikomi statinio projektui, privalomi šio įstatymo 37 straipsnio 1 dalyje nustatytais atvejais. Kitais atvejais specialieji […]
11^2. Kai specialieji reikalavimai (specialieji architektūros reikalavimai, specialieji paveldosaugos reikalavimai, specialieji saugomos teritorijos tvarkymo ir apsaugos  […]
12. Pakeisti 24 straipsnio 21 dalies 2 punktą ir jį išdėstyti taip:
„2) šiame įstatyme nurodyti projektinius pasiūlymus tikrinantys subjektai, kai pagal šio įstatymo 27^1 straipsnyje nurodytą kompetenciją jie privalėjo tikrinti projektini […]
13. Pakeisti 24 straipsnio 24 dalį ir ją išdėstyti taip:
„24. Šio straipsnio 1 dalyje nurodyti statinio projektai turi atitikti Lietuvos Respublikos įstatymų, kitų teisės aktų, normatyvinių statybos techninių dokumentų reikalav […]

### x21111d53a20
Tool says: a time limit has passed.
Details: terminas 2010-01-01 ankstesnis už priėmimo datą 2023-12-19 | limit: 2010-01-01, adopted: 2023-12-19
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS STATYBOS ĮSTATYMO NR. I-1240 1, 2, 3, 4, 5, 6, 11^1, 12, 14, 15, 17, 18, 22, 24, 26, 27, 27^1, 28, 34, 37, 39, 47, 49, 51, 52^1, 53, 55, 56, 57, 59 STRAIPSNIŲ, ŠEŠTOJO SKIRSNIO PA

### x028908500b2
Tool says: a time limit has passed.
Details: terminas 2010-01-01 ankstesnis už priėmimo datą 2023-12-19 | limit: 2010-01-01, adopted: 2023-12-19
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS STATYBOS ĮSTATYMO NR. I-1240 1, 2, 3, 4, 5, 6, 11^1, 12, 14, 15, 17, 18, 22, 24, 26, 27, 27^1, 28, 34, 37, 39, 47, 49, 51, 52^1, 53, 55, 56, 57, 59 STRAIPSNIŲ, ŠEŠTOJO SKIRSNIO PA

---

## LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 1, 2, 5, 6, 10, 13, 20, 23, 35, 36, 38, 39, 40, 41, 58, 59 STRAIPSNIŲ, III SKYRIAUS IR ĮSTAT
Citing article, whole:
4 straipsnis. 6 straipsnio pakeitimas
Pakeisti 6 straipsnį ir jį išdėstyti taip:
„6 straipsnis. Pensijų mokėjimas asmenims, turintiems teisę gauti daugiau negu vieną pensiją
1. Asmenims, kuriems mokamos netekto darbingumo (invalidumo) pensijos ir kurie gaudami šią pensiją po 2018 m. sausio 1 d. sukanka senatvės pensijos amžių ir įgyja teisę gauti senatvės pensiją, mokama didesnioji iš šių pensijų: arba senatvės pensija, apskaičiuota šio įstatymo 17 ir 18 straipsniuose nustatyta tvarka, arba iki 2023 m. gruodžio 31 d. paskirta socialinio draudimo senatvės pensija neįgaliajam (toliau – senatvės pensija neįgaliajam), arba senatvės pensija asmeniui su negalia, apskaičiuota šio įstatymo 34 straipsnyje nustatyta tvarka. Kartu su senatvės pensija, skiriama ir mokama pagal šio įstatymo 14 arba 20 straipsnį, ar senatvės pensija neįgaliajam arba senatvės pensija asmeniui su negalia, apskaičiuota pagal šio įstatymo 34 straipsnį, pensijų kaupime dalyvavusiems asmenims mokama kaupiamoji pensijų išmoka pagal Pensijų kaupimo įstatymo nuostatas. Kartu su senatvės pensija, senatvės pensija neįgaliajam, senatvės pensija asmeniui su negalia ar negalios, netekto darbingumo, invalidumo pensija gali būti mokamos našlių ir (ar) našlaičių pensijos, jeigu kituose įstatymuose nenustatyta kitaip. Asmenims, tuo pačiu metu turintiems teisę gauti ir negalios, netekto darbingumo ar invalidumo pensiją, ir senatvės pensiją, senatvės pensiją neįgaliajam ar senatvės pensiją asmeniui su negalia, mokama didesnioji iš šių pensijų arba asmens prašymu – viena iš šių pensijų.
2. Asmenims, tuo pačiu metu turintiems teisę gauti našlių pensijas ir našlaičių pensijas, mokama didesnioji pensija arba jų pasirinkimu viena iš šių pensijų.
>>> 3. Asmenims, turintiems teisę gauti arba gaunantiems valstybines maitintojo netekimo pensijas ar valstybines socialinio draudimo maitintojo netekimo pensijas už mirusį iki 1994 m. gruodžio 31 d. maitintoją ir tuo pačiu metu turintiems teisę gauti socialinio draudimo senatvės, negalios, netekto darbingumo, invalidumo, ištarnauto laiko, našlių arba našlaičių pensiją, mokama jų pasirinkimu viena iš šių pensijų, išskyrus našlaičių pensiją, kuri mokama kartu su maitintojo netekimo pensija už kitą mirusį iki 1994 m. gruodžio 31 d. tėvą (motiną).
4. Asmenys, turintys teisę gauti socialinio draudimo pensiją, nepraranda teisės gauti valstybines pensijas ar kitas pensijų išmokas, jeigu šių pensijų ir kitų pensijų išmokų skyrimą ir mokėjimą nustatančiuose įstatymuose nenustatyta kitaip.“

### x4084caa3593
Tool says: a time limit has passed.
Details: terminas 1994-12-31 ankstesnis už priėmimo datą 2023-12-14 | limit: 1994-12-31, adopted: 2023-12-14
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 1, 2, 5, 6, 10, 13, 20, 23, 35, 36, 38, 39, 40, 41, 58, 59 STRAIPSNIŲ, III SKYRIAUS IR ĮSTATYMO 3, 6 PRIEDŲ PAKEITIMO ĮSTATYMAS

### xaf2c1baf55e
Tool says: a time limit has passed.
Details: terminas 1994-12-31 ankstesnis už priėmimo datą 2023-12-14 | limit: 1994-12-31, adopted: 2023-12-14
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 1, 2, 5, 6, 10, 13, 20, 23, 35, 36, 38, 39, 40, 41, 58, 59 STRAIPSNIŲ, III SKYRIAUS IR ĮSTATYMO 3, 6 PRIEDŲ PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos cheminio ginklo uždraudimo įstatymas
Citing article, whole:
3 straipsnis. Draudžiama veikla
1. Lietuvos Respublikoje draudžiama:
1) kurti, gaminti, kitokiu būdu įgyti, kaupti, saugoti, gabenti cheminį ginklą, parduoti ar perduoti jį kitam asmeniui;
2) naudoti cheminį ginklą;
3) vykdyti pasiruošimus cheminiam ginklui panaudoti;
4) padėti, skatinti ar raginti kitus užsiimti veikla, kurią draudžia šis įstatymas;
5) naudoti kaip kariavimo priemonę medžiagas, skirtas masiniams neramumams malšinti.
>>> 2. Juridiniai ir fiziniai asmenys privalo leisti teisės aktų nustatyta tvarka susipažinti bei tikrinti jiems priklausančius objektus ir suteikti šiam įstatymui vykdyti būtiną informaciją tarptautinėms inspekcijoms ir jas lydintiems Ūkio ministerijos paskirtiems atstovams.

### 7a4524bbc37b
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos ūkio ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-31
Register: „Lietuvos Respublikos ūkio ministerija“ adopted 4849 acts, the first 1997-01-21, the last 2018-12-31.
Adopted / register number of the citing law: Lietuvos Respublikos cheminio ginklo uždraudimo įstatymas

---

## Lietuvos Respublikos 2015 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
12 straipsnis. Vyriausybės ir kitų institucijų teisės vykdant biudžetą
1. Vyriausybei arba jos įgaliotai institucijai suteikiama teisė:
1) paskirstyti tradicinių Lietuvos bažnyčių ir religinių organizacijų vadovybėms lėšas, numatytas Finansų ministerijos asignavimuose tradicinių Lietuvos religinių bendruo […]
2) paskirstyti pagal asignavimų valdytojus ir investicijų projektus (investicijų projektų įgyvendinimo programas) Valstybės investicijų 2015–2017 metų programoje numatyta […]
3) paskirstyti savivaldybėms Finansų ministerijos asignavimuose numatytas lėšas 2014 metais savivaldybių negautoms pajamoms padengti;
4) paskirstyti Europos Sąjungos ir kitos tarptautinės finansinės paramos programų ir projektų įgyvendinimo užtikrinimo programai skirtus asignavimus pagal valstybės biudž […]
5) perskirstyti Europos Sąjungos ir kitos tarptautinės finansinės paramos programoms (priemonėms), projektams ir subsidijų schemoms valstybės biudžete numatytus Europos S […]
6) perskirstyti Europos Sąjungos struktūrinės paramos lėšomis finansuotų finansų inžinerijos priemonių arba finansinių instrumentų grįžusias lėšas, grąžintas asignavimų v […]
7) perskirstyti valstybės biudžeto asignavimus tarp asignavimų valdytojų, jų programų, investavimo sričių, valstybės funkcijų ir ekonominės klasifikacijos straipsnių paga […]
8) Teisėjų tarybos teikimu ne dažniau kaip kartą per ketvirtį perskirstyti valstybės biudžeto asignavimus, numatytus šio įstatymo 3 priede, tarp teismų, atsižvelgiant į t […]
9) paskirstyti asignavimų valdytojams Finansų ministerijos asignavimuose numatytas lėšas priemonėms, susijusioms su euro įvedimu;
10) paskirstyti asignavimų valdytojams Finansų ministerijos pasiskolintas šio straipsnio 3 dalies 1 punkte nustatytiems tikslams lėšas;
11) perskirstyti Lietuvos Respublikos krašto apsaugos ministerijos (toliau – Krašto apsaugos ministerija) asignavimus turtui, įskaitant ginklus, karinę įrangą ir karines  […]
12) paskirstyti asignavimų valdytojams ir savivaldybėms Finansų ministerijos asignavimuose numatytas lėšas minimaliajai mėnesinei algai nuo 2015 m. liepos 1 d. padidinti;
13) paskirstyti asignavimų valdytojams ir savivaldybėms Lietuvos Respublikos kultūros ministerijos (toliau – Kultūros ministerija) asignavimuose numatytas lėšas kultūros  […]
2. Valstybės institucijoms ir įstaigoms, nurodytoms šio įstatymo 4 ir 5 prieduose, suteikiama teisė:
1) perskirstyti specialias tikslines dotacijas tarp savivaldybių ir tarp specialių tikslinių dotacijų, nurodytų šio įstatymo 4 priede;
2) perskirstyti 5 priede nurodytas prognozuojamas valstybės biudžeto specialias tikslines dotacijas tarp savivaldybių ir tarp dotacijų, o Valstybės investicijų 2015–2017  […]
3. Finansų ministerijai suteikiama teisė:
1) skolintis valstybės vardu esant poreikiui ir laikantis Vyriausybės grynojo skolinių įsipareigojimų pokyčio limito: su valstybės skola susijusioms išlaidoms apmokėti; s […]
2) leisti įmokėtų biudžetinių įstaigų pajamų, valstybės biudžeto pajamų iš mokesčių dalies ir kitų lėšų, įstatymais ir kitais teisės aktais skiriamų programoms finansuoti […]
3) kompensuoti nustatyta tvarka Lietuvos Respublikos atstovų kelionių į Europos Sąjungos Tarybos darbo organų susitikimus išlaidas iš šiam tikslui Finansų ministerijos as […]
4) kompensuoti nustatyta tvarka 2009–2014 metų Europos ekonominės erdvės ir Norvegijos finansinių mechanizmų programų operatorių ir kitų susijusių institucijų atstovų kom […]
>>> 4. Švietimo ir mokslo ministerijai suteikiama teisė:
>>> 1) paskirstyti pagal aukštąsias mokyklas Švietimo ir mokslo ministerijos asignavimuose numatytas lėšas, skirtas studentų, 2015 metais priimamų studijuoti pagal pirmosios pakopos, vientisųjų, antrosios pakopos ir laipsnio nesuteikiančių studijų programas, ir tiksliniu būdu valstybės finansuojamų studijų programų studentų studijų ir kitoms išlaidoms;
>>> 2) Vyriausybės patvirtintoje metodikoje nustatyta tvarka perskirstyti specialią tikslinę dotaciją mokinio krepšeliui finansuoti tarp savivaldybių, taip pat tarp savivaldybių ir Švietimo ir mokslo ministerijos ir atvirkščiai;
>>> 3) Švietimo ir mokslo ministerijos nustatyta tvarka paskirstyti pagal valstybines mokslo ir studijų institucijas Švietimo ir mokslo ministerijos asignavimuose numatytas administravimo ir ūkio lėšas, skirtas sudėtingos infrastruktūros objektams finansuoti;
>>> 4) Švietimo ir mokslo ministerijos nustatyta tvarka paskirstyti pagal savivaldybes ir valstybines bendrojo ugdymo mokyklas Švietimo ir mokslo ministerijos asignavimuose numatytas lėšas, skirtas išlaidoms, susijusioms su pedagoginių darbuotojų skaičiaus optimizavimu, apmokėti.
5. Krašto apsaugos ministerijai, suderinus su Finansų ministerija, suteikiama teisė:
1) perskirstyti asignavimus išlaidoms ir juos naudoti turtui, įskaitant ginklus, karinę įrangą ir karines atsargas, įsigyti ir investicijų projektams, jeigu tai būtina na […]
2) perskirstyti asignavimus turtui įsigyti ir juos naudoti investicijų projektams, jeigu tai būtina nacionaliniam saugumui užtikrinti ar tarptautiniams įsipareigojimams v […]
3) naudoti paliekamus 3 mėnesių išlaidų dydžio pereinamuosius 2014 metų lėšų likučius, esančius tarptautinių operacijų karinio vieneto, dislokuoto užsienio valstybėje, są […]
4) naudoti 2014 metais planuotas, bet nepanaudotas valstybės biudžeto asignavimų sumas pagal su užsienio tiekėjais sudarytas sutartis dėl investicijų projektų, ginklų ir  […]
6. Lietuvos Respublikos aplinkos ministerijai (toliau – Aplinkos ministerija) suteikiama teisė įgalioti Lietuvos Respublikos aplinkos ministerijos Aplinkos projektų valdy […]
7. Lietuvos Respublikos susisiekimo ministerijai (toliau – Susisiekimo ministerija) suteikiama teisė:
1) įgalioti Transporto investicijų direkciją vykdyti lėšų susigrąžinimą pagal įgyvendintas asignavimų valdytojo programas, kuriose buvo numatytos lėšos 2000–2006 metų San […]
2) įgalioti Informacinės visuomenės plėtros komitetą prie Susisiekimo ministerijos priimti sprendimus dėl projektų finansavimo, vykdyti lėšų mokėjimą ir susigrąžinimą įgy […]
>>> 8. Kultūros ministerijai, Švietimo ir mokslo ministerijai ir Lietuvos Respublikos užsienio reikalų ministerijai (toliau – Užsienio reikalų ministerija) suteikiama teisė teikti dotacijas užsienio subjektams užsienio lietuvių, jų bendruomenių, organizacijų ir įstaigų kultūros, švietimo veiklai finansuoti, tautiniam tapatumui išsaugoti, lietuvių kultūrai puoselėti ir pristatyti pasauliui, bendruomeniškumui stiprinti, prisidėti užtikrinant lietuvių kultūrai reikšmingo paveldo užsienyje priežiūrą, įsitraukimo į Lietuvos politinį, visuomeninį, ekonominį, kultūrinį gyvenimą ir kitai veiklai finansuoti iš Kultūros ministerijos, Švietimo ir mokslo ministerijos ir Užsienio reikalų ministerijos asignavimuose numatytų lėšų.
>>> 9. Lietuvos Respublikos ūkio ministerijai (toliau – Ūkio ministerija) suteikiama teisė skirti lėšas investuotojams, vykdant įsipareigojimus, nustatytus investicijų sutartyse, sudarytose vadovaujantis Lietuvos Respublikos investicijų įstatymo 13 straipsnio 1 dalies 6 punktu, iš Ūkio ministerijos asignavimuose tam tikslui numatytų lėšų.
10. Asignavimų valdytojams, suderinus su Finansų ministerija, suteikiama teisė naudoti viršijant Seimo patvirtintas bendras asignavimų sumas:
1) Vyriausybės paskirstytas lėšas, nurodytas šio straipsnio 1 dalies 10 punkte;
2) Europos Sąjungos ir kitos tarptautinės finansinės paramos lėšų viršplanines įmokas į biudžetą.

### 7726433d6efb
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2015 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

### cce5f720507f
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2015 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

### d1e7284215b4
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2015 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

### 192c3cc22bbf
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2015 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

### cb93e3258c95
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2015 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

### cd154d42fd62
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2015 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

### 07b43b32a81c
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos ūkio ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-31
Register: „Lietuvos Respublikos ūkio ministerija“ adopted 4849 acts, the first 1997-01-21, the last 2018-12-31.
Adopted / register number of the citing law: Lietuvos Respublikos 2015 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

---

## Lietuvos Respublikos asmenų, nukentėjusių nuo 1939-1990 metų okupacijų, teisinio statuso įstatymas
Citing article, whole:
7 straipsnis. Kiti nuo okupacijų nukentėję asmenys
1. Kitais nuo okupacijų nukentėjusiais asmenimis pripažįstami:
1) asmenys, nukentėję represinių ar baudžiamųjų akcijų metu, kurie dėl šių akcijų vykdytojų – okupacinės kariuomenės dalinių ar okupacinio režimo represinių struktūrų ginkluotų būrių veiksmų arba dėl slaptų pogrindžio ginkluotų ar neginkluotų struktūrų, veikusių prieš Lietuvos valstybingumą bei jos gyventojus ir kitų valstybių naudai, taip pat dėl karo veiksmų fronto metu ar dėl karo padarinių bei okupacinės valdžios ir represinių struktūrų vykdytų slaptų operacijų, baudžiamųjų akcijų ar partizaninio karo aplinkybių nulemtų veiksmų metu:
a) buvo suluošinti ar sužaloti;
b) prarado kilnojamąjį ar nekilnojamąjį turtą;
c) taip pat kurių tėvai (įtėviai), sutuoktinis ar vaikai (įvaikiai) buvo nužudyti arba įkalinimo metu mirė;
2) pasipriešinimo dalyvių, žuvusių kovos lauke, suėmimo ar trėmimo metu, nužudytų ar mirusių tardymo ar įkalinimo bei okupacinės valdžios ir represinių struktūrų vykdytų slaptų operacijų, baudžiamųjų akcijų ar partizaninio karo veiksmų metu, nuteistų mirties bausme (bausmė įvykdyta), tėvai (įtėviai), sutuoktiniai, vaikai (įvaikiai), žuvimo metu buvę nepilnamečiai broliai ir seserys;
3) asmenys, kurių kilnojamasis ar nekilnojamasis turtas politiniais ar kilmės motyvais okupacinio režimo administracinių ir kitų struktūrų ar teismų atskirais ir specialiais sprendimais buvo nacionalizuotas, konfiskuotas ar kitaip atimtas arba sunaikintas;
4) asmenys, kurie dėl diskriminacijos politiniais ar kilmės motyvais arba dėl to, kad neteko namų ar būsto, negalėjo legaliai gyventi ir gauti darbo savo nuolatinėje gyvenamojoje vietoje arba Lietuvoje;
5) asmenys, kurie dėl diskriminacijos politiniais ar kilmės motyvais negalėjo mokytis ar buvo pašalinti iš mokymo įstaigų ir negalėjo įgyti mokslo cenzo vidurinėse ir aukštosiose mokyklose arba negalėjo gauti mokslo laipsnių, arba dėl šių motyvų negalėjo dirbti pagal turimą specialybę ar buvo atleisti iš pareigų;
6) asmenys, kurie prarado sveikatą ar tapo invalidais okupacijų laikotarpiu:
a) priverstinės karinės tarnybos ar karinių mokymų metu;
b) prievarta paimti į karines formuotes;
c) prievartiniu būdu dalyvavę likviduojant katastrofų ar stichinių nelaimių padarinius;
d) dirbę priverstiniuose darbuose Lietuvoje arba už jos ribų;
e) vėliau pripažinti invalidais dėl ligų, susijusių su šio punkto a-d papunkčiuose nurodytais atvejais;
7) asmenys, kurie dėl represijų ir persekiojimų grėsmės politiniais ar kilmės motyvais arba dėl vykdomų represinių ar baudžiamųjų akcijų buvo priversti pasitraukti iš savo nuolatinės gyvenamosios vietos arba iš Lietuvos, o vėliau dėl draudimo ar represijų bei persekiojimų grėsmės nebegalėjo grįžti;
8) taip pat šie asmenys:
a) dėl represijų ir persekiojimų politiniais ar kilmės motyvais grėsmės priversti pakeisti pavardę ir gyventi svetima pavarde ar naudotis svetimais bei suklastotais dokumentais;
b) okupacinių režimų struktūrų sprendimais dėl režimo zonų ar kitų motyvų iškelti iš savo nuolatinės gyvenamosios vietos į kitas vietas šalies viduje ar už jos ribų;
c) pilnamečiai ištremtų šeimų nariai, įrašyti į tremiamųjų sąrašus, tačiau išvengę ištrėmimo, jeigu jie vėliau nebuvo persekiojami ir galėjo gyventi savo nuolatinėje gyvenamojoje vietoje;
d) partizanų, jų ryšininkų ir rėmėjų bei politinių kalinių šeimų nariai;
e) dėl prievartavimo dirbti okupacinių režimų struktūrų informatoriais arba dėl prievartavimo stoti į komjaunimą ar komunistų partiją turėję pasitraukti iš darbo ar mokymo įstaigų arba persikelti į kitą gyvenamąją vietą;
f) šio punkto b ir c papunkčiuose išvardytų asmenų šeimų represavimo metu buvę nepilnamečiai nariai;
g) paimti priverstiniams darbams, taip pat kartu su jais buvę nepilnamečiai – vaikai (įvaikiai), broliai ir seserys ar išlaikytiniai;
h) nukentėję ar persekioti už okupacinių režimų persekiojamų nepilnamečių asmenų gelbėjimą ir globą;
i. Neteko galios nuo 2015-01-01
Papunkčio naikinimas:
j) kurie dalyvavo likviduojant Černobylio atominės elektrinės avarijos padarinius ir statant Slavutičiaus miestą Ukrainoje;
>>> k) kurie nuo 1990 m. kovo 11 d. atsisakė prievartinės tarnybos sovietų armijoje (pasitraukė iš jos arba boikotavo šaukimą tarnauti joje) ir dėl to buvo prievarta paimti į sovietų armijos dalinius arba iki 1991 m. rugsėjo 7 d. priversti grįžti tęsti (išvykti atlikti) tarnybą juose.
Papildyta papunkčiu:
2. Šio straipsnio 1 dalyje išvardytiems asmenims pripažįstamas nuo okupacijų nukentėjusio asmens teisinis statusas.
7^1^ straipsnis. Buvę beglobiai vaikai
1. Buvusiais beglobiais vaikais pripažįstami:
1) pasipriešinimo 1940–1990 metų okupacijoms dalyvių, žuvusių kovos lauke ar suėmimo metu, nužudytų ar mirusių tardymo ar kalinimo metu, nuteistų mirties bausme, jei bausmė įvykdyta, nepilnamečiai vaikai (įvaikiai), likę be tėvų globos;
2) pasipriešinimo 1940–1990 metų okupacijoms dalyvių likę be tėvų (įtėvių) globos nepilnamečiai vaikai (įvaikiai), jeigu jų abu tėvai (įtėviai) arba turėtas vienintelis iš tėvų (įtėvių) tuo metu priklausė ginkluoto pasipriešinimo struktūroms ir gyveno nelegaliai, taip pat jeigu vienas iš tėvų (įtėvių) buvo miręs, žuvęs, dingęs be žinios, kalėjo ar buvo ištremtas, o kitas priklausė ginkluoto pasipriešinimo struktūroms ir gyveno nelegaliai;
3) politinių kalinių vaikai (įvaikiai), jeigu jie abiejų tėvų (įtėvių) arba turėto vienintelio iš tėvų (įtėvių) kalinimo metu (taip pat jeigu vienas iš tėvų (įtėvių) buvo miręs, dingęs be žinios ar ištremtas, o kitas kalėjo) buvo nepilnamečiai;
4) nepilnamečiai vaikai, kurie Antrojo pasaulinio karo metu ar vėliau be tėvų pasitraukė iš Vokietijos Rytprūsių krašto karo veiksmų zonos į Lietuvos teritoriją ir šiuo metu yra Lietuvos Respublikos piliečiai;
5) nepilnamečiai vaikai, kurių abu tėvai (įtėviai) buvo nužudyti represinių, baudžiamųjų akcijų ar okupacinės valdžios ir represinių struktūrų vykdytų slaptų operacijų ar partizaninio karo aplinkybių nulemtų veiksmų metu arba įkalinimo metu mirė;
6) paimtų priverstiniams darbams asmenų be tėvų globos likę vaikai (įvaikiai), jeigu jie abiejų tėvų buvimo priverstiniuose darbuose metu (taip pat jeigu vienas iš tėvų buvo miręs, dingęs be žinios ar kalėjo) buvo nepilnamečiai.
2. Šio straipsnio 1 dalyje išvardytiems asmenims pripažįstamas nuo okupacijų nukentėjusio asmens – buvusio beglobio vaiko teisinis statusas.

### xbe9549f62ed
Tool says: a time limit has passed.
Details: terminas 1991-09-07 ankstesnis už priėmimo datą 1997-06-30 | limit: 1991-09-07, adopted: 1997-06-30
Adopted / register number of the citing law: Lietuvos Respublikos asmenų, nukentėjusių nuo 1939-1990 metų okupacijų, teisinio statuso įstatymas

---

## Lietuvos Respublikos akcinių bendrovių įstatymas
Citing article, whole:
10 straipsnis. Bendrovės reorganizavimas
1. Reorganizavimas – tai bendrovės kaip juridinio asmens pertvarkymas be likvidavimo procedūros. Reorganizuotų bendrovių visų teisių ir prievolių perėmėjai yra reorganizuojant įsteigtos naujos ir po reorganizavimo tęsiančios veiklą bendrovės.
2. Bendrovės gali būti reorganizuojamos šiais būdais:
1) jungiant bendroves;
2) skaidant bendroves;
3) keičiant bendrovės rūšį ar statusą.
3. Reorganizavimas bendrovių jungimo būdu galimas:
1) prie bendrovės, kuri tęsia veiklą, prijungiant kitas (vieną ar kelias) bendroves, kurios kaip juridiniai asmenys baigia veiklą;
2) iš bendrovių, kurios kaip juridiniai asmenys baigia veiklą, įsteigiant naują bendrovę.
4. Reorganizavimas bendrovių skaidymo būdu galimas:
1) bendrovę, kuri baigia veiklą, išdalijant kitoms bendrovėms, kurios tęsia veiklą;
2) iš bendrovės, kuri baigia veiklą, steigiant naujas bendroves;
3) Neteko galios nuo 1998-04-17
5. Kai keičiama bendrovės rūšis, ji gali būti reorganizuojama:
>>> 1) iš uždarosios akcinės bendrovės į akcinę bendrovę – įregistruojant akcijas Vertybinių popierių komisijoje;
>>> 2) iš akcinės bendrovės į uždarąją akcinę bendrovę - panaikinant akcijų emisijos įregistravimą Vertybinių popierių komisijoje.
6. Reorganizavimas keičiant bendrovės statusą – tai bendrovės specialios paskirties statuso panaikinimas keičiant jos įstatus.
7. Reorganizuojamos bendrovės turi parengti reorganizavimo projektą, kuriame turi būti nurodyta:
1) kiekvienos reorganizuojamos bendrovės pavadinimas, rūšis, buveinė;
2) kiekvienos reorganizuojamos bendrovės turto įvertinimas, atliktas Vyriausybės nustatyta tvarka;
3) prievolių, įskaitant nesumokėtas į valstybinio socialinio draudimo fondo biudžetą, taip pat mokesčio administratoriaus pareigūnų ir kitų valstybės institucijų priskaičiuotas sumas, tarp jų baudas ir delspinigius, iki reorganizuojamos įmonės išregistravimo įstatymų nustatyta tvarka, perėmimas ir perėmimo terminai;
4) bendrovių, kurios susijusios su reorganizavimu, akcininkų ir jų akcijų skirstymo po reorganizavimo veiksiančioms bendrovėms kriterijai ir taisyklės. Jeigu akcininkų akcijos skirstomos veiksiančioms po reorganizavimo bendrovėms neproporcingai jų įstatiniam kapitalui, projekte turi būti nustatyta tvarka, sudaranti galimybę kiekvienam akcininkui pasirinkti bendroves, kuriose jis nori turėti akcijų. Jei iki bendrovės reorganizavimo valstybei ar savivaldybei nuosavybės teise priklausė akcijų, suteikiančių 2/3 visų balsų arba daugiau kaip 1/2 ar 1/3 visų balsų, tai bendrovę reorganizavus šio straipsnio ketvirtosios dalies 2 punkte nurodytu būdu, visose naujai įsteigtose bendrovėse valstybei ar savivaldybei nuosavybės teise turi priklausyti akcijų, suteikiančių atitinkamai ne mažiau kaip 2/3 visų balsų ar daugiau kaip 1/2 ar 1/3 visų balsų;
5) turimų akcijų keitimo į naujas, atkreipiant dėmesį į jų kainos skirtumą, santykis, naujų akcijų skaičius pagal klases bei jų nominali vertė;
6) akcininkų turimų ir gaunamų po reorganizavimo akcijų kainos skirtumas, išmokamas pinigais. Išmokos pinigais negali būti didesnės kaip 10 procentų akcijų nominalios vertės;
7) naujų akcijų išdavimo tvarka ir terminai;
8) turtinės ir neturtinės akcininkų ir kitų vertybinių popierių savininkų teisės po bendrovės reorganizavimo, jų įgijimo terminai;
9) po reorganizavimo veiksiančių bendrovių laukiami ūkinės veiklos rodikliai;
10) teisės, reorganizavimo laikotarpiu suteikiamos bendrovių valdymo organams, revizoriams ir ekspertams.
8. Kartu su reorganizavimo projektu turi būti parengti kiekvienos po reorganizavimo veiksiančios bendrovės įstatai.
9. Kiekvienos reorganizuojamos bendrovės valdyba parašo išsamų reorganizavimo projekto vertinimą, taip pat skiria vieną ar daugiau ekspertų reorganizavimo projektų ekspertizei. Ekspertai turi teisę gauti iš reorganizuojamų bendrovių bet kokią su tuo susijusią informaciją. Ekspertizės aktą, kuriame privalo būti išvados dėl turto įvertinimo, kreditavimo sąlygų ir akcijų kainos pasikeitimo, ekspertai pateikia valdybai raštu iki visuotinio akcininkų susirinkimo paskelbimo. Bendrovę reorganizuojant šio straipsnio antrosios dalies 3 punkte nurodytu būdu, turto įvertinimas reorganizavimo projekte ir projekto ekspertizė nėra privalomi, jeigu to nereikalauja akcininkai paprasta balsų dauguma.
9. Apie numatomą reorganizavimą kiekviena bendrovė privalo viešai paskelbti ir kiekvienam kreditoriui pranešti raštu ne vėliau kaip prieš 30 dienų iki visuotinio akcininkų susirinkimo, kurio darbotvarkėje numatyta svarstyti jos reorganizavimą. Kiekvienas akcininkas turi teisę per tą laikotarpį susipažinti su reorganizavimo projektu, jo vertinimais, reorganizuojamų įmonių veiklos rodikliais ir ekspertizės aktais bei kopijuoti šiuos dokumentus.
11. Priimti nutarimą reorganizuoti bendrovę ir kartu patvirtinti reorganizavimo projektą bei parengtus įstatus gali dalyvaujantys visuotiniame akcininkų susirinkime akcininkai ne mažiau kaip 2/3 kiekvienos klasės akcijų balsų. Patvirtintas reorganizavimo projektas ir jį patvirtinusio visuotinio akcininkų susirinkimo protokolas turi būti perduoti Lietuvos Respublikos įmonių rejestro tvarkytojui ne vėliau kaip per 15 dienų nuo susirinkimo, patvirtinusio projektą, dienos. Gavusių paskolas, laidavimus ar garantijas bendrovių, išskyrus bankus, visuotiniai akcininkų susirinkimai neturi teisės priimti sprendimų dėl bendrovių reorganizavimo, jei nėra gauti visų paskolas, laidavimus ar garantijas suteikusių subjektų ar jų įgaliotų atstovų raštiški sutikimai. Paskolą, laidavimą ar garantiją suteikęs ūkio subjektas sutikimą ar prieštaravimą dėl bendrovės reorganizavimo turi pateikti ne vėliau kaip per 30 dienų nuo pranešimo apie bendrovės reorganizavimą gavimo.
12. Bendrovė, kuriai iškelta bankroto byla arba kuriai taikoma neteisminė bankroto procedūra, gali būti reorganizuojama Lietuvos Respublikos įmonių bankroto įstatymo nustatyta tvarka.
13. Apie bendrovės reorganizavimą viešai skelbiama tris kartus su ne mažesniu kaip 2 mėnesių intervalu arba kiekvienam akcininkui ir kreditoriui pranešama raštu. Bendrovė privalo suteikti papildomas savo prievolių įvykdymo garantijas kiekvienam to pareikalavusiam kreditoriui.
14. Po reorganizavimo veikiančių bendrovių įstatai registruojami po pirmojo visuotinio akcininkų susirinkimo. Reorganizuojamų įmonių registravimą reglamentuoja Įmonių rejestro įstatymas. Bendrovės ar jos įstatų registravimui po reorganizavimo vietoj steigimo sutarties pateikiamas visuotinio akcininkų susirinkimo, patvirtinusio reorganizavimo projektą, protokolas.

### 387b908ee67a
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos vertybinių popierių komisija“, kuri paskutinį teisės aktą registre priėmė 2011-12-22
Register: „Lietuvos Respublikos vertybinių popierių komisija“ adopted 392 acts, the first 1996-11-04, the last 2011-12-22.
Adopted / register number of the citing law: Lietuvos Respublikos akcinių bendrovių įstatymas

### 0d6b0dcec51c
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos vertybinių popierių komisija“, kuri paskutinį teisės aktą registre priėmė 2011-12-22
Register: „Lietuvos Respublikos vertybinių popierių komisija“ adopted 392 acts, the first 1996-11-04, the last 2011-12-22.
Adopted / register number of the citing law: Lietuvos Respublikos akcinių bendrovių įstatymas

---

## Lietuvos Respublikos valstybės kontrolės įstatymas
Citing article, whole:
26 straipsnis. Šiurkštus darbo pareigų pažeidimas, Valstybės kontrolės darbuotojo nušalinimas nuo darbo, nušalinimo nuo darbo teisinės pasekmės
1. Be Darbo kodekse nurodytų atvejų, šiurkščiu darbo pareigų pažeidimu gali būti laikoma:
1) Lietuvos Respublikos viešųjų ir privačių interesų derinimo įstatymo reikalavimų pažeidimas;
2) šio ir kitų įstatymų, Valstybės kontrolės darbuotojų etikos kodekso pažeidimas ir (ar) kiti Valstybės kontrolės darbuotojo veiksmai, kuriais pažemintas Valstybės kontrolės darbuotojo vardas ir (ar) diskredituotas Valstybės kontrolės autoritetas ir (ar) pasitikėjimas ja;
3) savo ir šeimos narių turto ir pajamų nedeklaravimas įstatymų nustatyta tvarka;
4) apgaulingas duomenų pateikimas. Ši nuostata taikoma tik valstybiniams auditoriams ir Valstybės kontrolės darbuotojams, atliekantiems kitus vertinimus.
2. Be Darbo kodekse nurodytų atvejų, Valstybės kontrolės darbuotojas valstybės kontrolieriaus sprendimu privalo būti nušalintas nuo darbo, kai nėra pareigų, į kurias Valstybės kontrolės darbuotojas gali būti perkeltas Lietuvos Respublikos valstybės ir tarnybos paslapčių įstatymo nustatyta tvarka uždraudus jam dirbti ar susipažinti su įslaptinta informacija, arba Valstybės kontrolės darbuotojas nesutinka būti perkeltas į kitas pareigas. Šiuo atveju Valstybės kontrolės darbuotojas nušalinamas nuo darbo Valstybės ir tarnybos paslapčių įstatymo nustatyta tvarka atliekamo patikrinimo laikotarpiui.
3. Valstybės kontrolės darbuotojas nuo darbo gali būti nušalintas, kai iš pareigūno, turinčio įgaliojimus pagal Baudžiamojo proceso kodeksą pareikšti įtarimus ar kaltinimus, gauna informacijos, kad darbuotojas įtariamas ar kaltinamas padaręs tyčinį sunkų arba labai sunkų nusikaltimą arba įtariamas ar kaltinamas padaręs nusikaltimą arba baudžiamąjį nusižengimą valstybės tarnybai ar viešiesiems interesams. Šiuo atveju, įvertinus darbuotojo einamų pareigų pobūdį, atliekamas funkcijas ir kitas svarbias aplinkybes, dėl kurių tolesnis jo pareigų vykdymas būtų nesuderinamas su pareikštais įtarimais ar kaltinimais, darbuotojas gali būti nušalinamas iki 6 mėnesių laikotarpiui. Prireikus šios priemonės taikymas gali būti pratęstas iki 3 mėnesių. Pratesimų skaičius neribojamas, bet visais atvejais nušalinimas negali trukti ilgiau kaip iki baudžiamojo proceso pabaigos.
>>> 4. Valstybės kontrolieriaus sprendime nušalinti Valstybės kontrolės darbuotoją nuo darbo turi būti nurodytas laikotarpis, kuriam Valstybės kontrolės darbuotojas nušalinamas nuo darbo, nušalinimo priežastys, teisinis pagrindas, sprendimo apskundimo tvarka ir terminai.
5. Sprendimą nušalinti Valstybės kontrolės darbuotoją nuo darbo priėmusio subjekto reikalavimu nušalintas Valstybės kontrolės darbuotojas grąžina darbuotojo pažymėjimą, visas jam patikėtas darbo funkcijoms atlikti reikalingas priemones ir jo žinioje esančius dokumentus.
6. Pasibaigus nušalinimo nuo darbo terminui, Valstybės kontrolės darbuotojas grąžinamas į eitas pareigas, jeigu po nušalinimo nėra pagrindo nutraukti darbo sutartį.
7. Už nušalinimo nuo darbo laikotarpį Valstybės kontrolės darbuotojui darbo užmokestis nemokamas, išskyrus Darbo kodekse nustatytus atvejus. Valstybės kontrolės darbuotojas, nuo darbo nušalintas nepagrįstai ar nepasitvirtinus nušalinimą lėmusioms aplinkybėms, grąžinamas į eitas pareigas ir per 10 darbo dienų nuo dienos, kurią Valstybės kontrolės darbuotojas vėl pradėjo dirbti, jam išmokamas darbo užmokestis už nušalinimo nuo darbo laikotarpį, taip pat delspinigiai, kurių dydis tvirtinamas teisės aktų nustatyta tvarka.
VIII SKYRIUS
KVALIFIKACIJOS TOBULINIMAS

### 977017eaa5ec
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos valstybės kontrolierius“, kuri paskutinį teisės aktą registre priėmė 2013-09-09
Register: „Lietuvos Respublikos valstybės kontrolierius“ adopted 10 acts, the first 2002-02-21, the last 2013-09-09.
Adopted / register number of the citing law: Lietuvos Respublikos valstybės kontrolės įstatymas

---

## Lietuvos Respublikos prokuratūros įstatymas
Citing article, whole:
22 straipsnis. Generalinio prokuroro, jo pavaduotojų skyrimo ir atleidimo tvarka
>>> 1. Generaliniu prokuroru ir jo pavaduotoju gali būti skiriamas asmuo, kuris yra ne jaunesnis kaip 35 metų, nepriekaištingos reputacijos, moka valstybinę lietuvių kalbą, turi Lietuvos Respublikos pilietybę, turi aukštąjį universitetinį teisinį išsilavinimą ir yra įgijęs teisės bakalauro ir teisės magistro ar teisininko profesinį kvalifikacinį laipsnį, turi ne mažesnį kaip dešimties metų tarnybos prokuroru ir (arba) teisėjo arba kito teisinio darbo stažą.
>>> 2. Generalinį prokurorą penkeriems metams skiria ir iš pareigų atleidžia Respublikos Prezidentas Seimo pritarimu. Generalinis prokuroras į tas pačias pareigas gali būti skiriamas ne daugiau kaip dviem kadencijoms iš eilės.
>>> 3. Generalinio prokuroro pavaduotojus skiria ir iš pareigų atleidžia Respublikos Prezidentas generalinio prokuroro teikimu. Generalinio prokuroro pavaduotojų įgaliojimų trukmė yra susieta su generalinio prokuroro įgaliojimų trukme. Nutrūkus generalinio prokuroro įgaliojimams arba atleidus jį iš pareigų, generalinio prokuroro pavaduotojai pareigas eina tol, kol įstatymų nustatyta tvarka paskiriamas kitas generalinis prokuroras.
>>> 4. Generalinis prokuroras ir jo pavaduotojai, prieš pradėdami eiti pareigas, prisiekia Lietuvos valstybei perskaitydami šio Įstatymo 30 straipsnio 1 dalyje nurodytą tekstą. Generalinio prokuroro ir jo pavaduotojų priesaiką priima Respublikos Prezidentas.
>>> 5. Generalinio prokuroro įgaliojimai nutrūksta, kai:
1) pasibaigia įgaliojimų laikas arba generalinis prokuroras sulaukia 65 metų;
2) generalinis prokuroras miršta;
3) generalinis prokuroras išrenkamas į kitas pareigas arba jo sutikimu perkeliamas į kitą darbą.
>>> 6. Generalinis prokuroras gali būti atleistas Seimo siūlymu.
>>> 7. Generalinio prokuroro pavaduotojo įgaliojimai nutrūksta, kai:
1) nutrūkus generalinio prokuroro įgaliojimams arba atleidus jį iš pareigų įstatymų nustatyta tvarka paskiriamas kitas generalinis prokuroras;
2) generalinio prokuroro pavaduotojas sulaukia 65 metų;
3) generalinio prokuroro pavaduotojas miršta;
4) generalinio prokuroro pavaduotojas išrenkamas į kitas pareigas arba jo sutikimu perkeliamas į kitą darbą.
>>> 8. Generalinis prokuroras ir jo pavaduotojas atleidžiami iš pareigų, kai:
1) atsistatydina;
2) dėl sveikatos būklės nebegali eiti pareigų;
3) netenka Lietuvos Respublikos pilietybės;
4) savo poelgiu sulaužo priesaiką;
5) jam įsiteisėja apkaltinamasis teismo nuosprendis.

### 5bf395095a2b
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos generalinis prokuroras“, kuri paskutinį teisės aktą registre priėmė 2013-11-13
Register: „Lietuvos Respublikos generalinis prokuroras“ adopted 82 acts, the first 1999-12-29, the last 2013-11-13.
Adopted / register number of the citing law: Lietuvos Respublikos prokuratūros įstatymas

### db24151256df
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos generalinis prokuroras“, kuri paskutinį teisės aktą registre priėmė 2013-11-13
Register: „Lietuvos Respublikos generalinis prokuroras“ adopted 82 acts, the first 1999-12-29, the last 2013-11-13.
Adopted / register number of the citing law: Lietuvos Respublikos prokuratūros įstatymas

### 4b02e6d2cace
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos generalinis prokuroras“, kuri paskutinį teisės aktą registre priėmė 2013-11-13
Register: „Lietuvos Respublikos generalinis prokuroras“ adopted 82 acts, the first 1999-12-29, the last 2013-11-13.
Adopted / register number of the citing law: Lietuvos Respublikos prokuratūros įstatymas

### 458f698aa29c
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos generalinis prokuroras“, kuri paskutinį teisės aktą registre priėmė 2013-11-13
Register: „Lietuvos Respublikos generalinis prokuroras“ adopted 82 acts, the first 1999-12-29, the last 2013-11-13.
Adopted / register number of the citing law: Lietuvos Respublikos prokuratūros įstatymas

### ab776d07d11c
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos generalinis prokuroras“, kuri paskutinį teisės aktą registre priėmė 2013-11-13
Register: „Lietuvos Respublikos generalinis prokuroras“ adopted 82 acts, the first 1999-12-29, the last 2013-11-13.
Adopted / register number of the citing law: Lietuvos Respublikos prokuratūros įstatymas

### 3998e42b2e79
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos generalinis prokuroras“, kuri paskutinį teisės aktą registre priėmė 2013-11-13
Register: „Lietuvos Respublikos generalinis prokuroras“ adopted 82 acts, the first 1999-12-29, the last 2013-11-13.
Adopted / register number of the citing law: Lietuvos Respublikos prokuratūros įstatymas

### 17ee97703b75
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos generalinis prokuroras“, kuri paskutinį teisės aktą registre priėmė 2013-11-13
Register: „Lietuvos Respublikos generalinis prokuroras“ adopted 82 acts, the first 1999-12-29, the last 2013-11-13.
Adopted / register number of the citing law: Lietuvos Respublikos prokuratūros įstatymas

### 1b1b3dd54d96
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos generalinis prokuroras“, kuri paskutinį teisės aktą registre priėmė 2013-11-13
Register: „Lietuvos Respublikos generalinis prokuroras“ adopted 82 acts, the first 1999-12-29, the last 2013-11-13.
Adopted / register number of the citing law: Lietuvos Respublikos prokuratūros įstatymas

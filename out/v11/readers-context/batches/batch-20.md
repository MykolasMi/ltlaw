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

## Lietuvos Respublikos viešųjų pirkimų įstatymas
Citing article, whole:
21 straipsnis. Interesų konfliktas perkančiojoje organizacijoje
1. Atliekant pirkimus, kylantiems perkančiosios organizacijos interesų konfliktams priskiriami atvejai, kai perkančiosios organizacijos ar pagalbinės pirkimų veiklos paslaugų teikėjo darbuotojai, pirkimo iniciatoriai, Komisijos nariai ar ekspertai, stebėtojai, dalyvaujantys pirkime ar galintys daryti įtaką jo rezultatams, turi tiesioginį ar netiesioginį finansinį, ekonominį ar kitokio pobūdžio asmeninį suinteresuotumą, galintį pakenkti jų nešališkumui ir nepriklausomumui pirkimo metu.
2. Perkančioji organizacija, siekdama užkirsti kelią pirkimuose kylantiems interesų konfliktams, turi:
1) reikalauti, kad kiekvienas šio straipsnio 1 dalyje nurodytas asmuo pirkime dalyvautų ar su pirkimu susijusius sprendimus priimtų tik prieš tai pasirašęs konfidencialumo pasižadėjimą, Viešųjų ir privačių interesų derinimo įstatymo nustatyta tvarka deklaravęs privačius interesus, o asmenys, kuriems neprivaloma deklaruoti privačius interesus, – pasirašę Viešųjų pirkimų tarnybos kartu su Vyriausiąja tarnybinės etikos komisija nustatytos formos nešališkumo deklaraciją;
>>> 2) pateikti šio įstatymo 96 straipsnio 2 dalies 1 punkte nurodytoje ataskaitoje Viešųjų ir privačių interesų derinimo įstatymo [[4 straipsnio 3 dalies 8 punkte]] nurodytų asmenų, kurie susiję su pirkimu, už kurį teikiama ataskaita, vardus, pavardes.
3. Šio straipsnio 1 dalyje nurodyti asmenys, patekę į interesų konflikto situaciją, privalo nusišalinti ar gali būti nušalinami nuo su atitinkamu pirkimu susijusių sprendimų rengimo, svarstymo, priėmimo proceso ar jo stebėjimo vadovaujantis Viešųjų ir privačių interesų derinimo įstatymu.

Cited law (Lietuvos Respublikos viešųjų ir privačių interesų derinimo įstatymas), 4 straipsnis today:
4 straipsnis. Privačių interesų deklaracija
1. Privatūs interesai deklaruojami Vyriausiajai tarnybinės etikos komisijai (toliau – VTEK) arba kitiems šio įstatymo 5 straipsnyje nurodytiems subjektams pateikiant privačių interesų deklaraciją (toliau – deklaracija). Už deklaracijoje pateiktų duomenų tikrumą atsako deklaruojantis asmuo.
2. Valstybės ir savivaldybių institucijų ir įstaigų, kitų viešojo sektoriaus subjektų ir šio įstatymo 2 straipsnio 5 dalyje nurodytų juridinių asmenų, kuriuose dirba deklaruojantys asmenys, (toliau visi kartu – institucijos ir įstaigos) vadovai ar jų įgalioti asmenys informuoja į pareigas renkamus, priimamus ir skiriamus asmenis ir asmenis, kuriems privaloma deklaruoti privačius interesus kitais pagrindais (deklaruojančio asmens statusą turintis asmuo), apie pareigą pateikti deklaraciją. Deklaruojantis asmuo apie šią pareigą informuojamas priėmimo, skyrimo į pareigas ar deklaruojančio asmens statuso įgijimo metu.
3. Šio įstatymo nuostatos dėl privačių interesų deklaravimo ir šio įstatymo 11 ir 13 straipsniai taip pat taikomi:
1) politinių partijų pirmininkams ir pirmininkų pavaduotojams;
2) valstybės politikų visuomeniniams konsultantams, padėjėjams, patarėjams;
3) Lietuvos Respublikos Seimo komitetų patvirtintiems ekspertams;
4) ministerijų kolegijų nariams;
5) biudžetinių įstaigų stebėtojų tarybų nariams;
6) akcinių bendrovių ir uždarųjų akcinių bendrovių, kurių akcijos, suteikiančios daugiau kaip 1/2 balsų visuotiniame akcininkų susirinkime, nuosavybės teise priklauso valstybei ar savivaldybei (savivaldybėms), šių bendrovių patronuojamųjų (dukterinių) akcinių bendrovių ar uždarųjų akcinių bendrovių stebėtojų tarybų, valdybų nariams, struktūrinių padalinių vadovams ir jų pavaduotojams;
7) valstybės ar savivaldybių įmonių valdybų nariams;
8) viešųjų įstaigų, kurių savininkė ar dalininkė yra valstybė ar savivaldybė, valdybų ar kitų kolegialių valdymo organų nariams;
9) Privalomojo sveikatos draudimo tarybos nariams, Privalomojo sveikatos draudimo tarybos visuomeniniams patarėjams, Nacionalinės sveikatos tarybos nariams, gydytojams, odontologams ir farmacijos specialistams, dirbantiems asmens sveikatos priežiūros ar vaistinės veiklos licenciją turinčiose biudžetinėse ir viešosiose įstaigose, kurių savininkė yra valstybė ar savivaldybė, valstybės ir savivaldybių įmonėse ir įmonėse, kurių valstybei ar savivaldybei nuosavybės teise priklausančių akcijų suteikiami balsai visuotiniame akcininkų susirinkime ar turimos juridinio asmens dalyvio teisės kitų teisinių formų juridiniuose asmenyse leidžia daryti lemiamą įtaką šių juridinių asmenų veiklai;
10) perkančiosios organizacijos ar perkančiojo subjekto (toliau kartu – perkantysis subjektas) vadovams, perkančiojo subjekto pirkimų komisijų nariams, perkančiojo subjekto vadovo paskirtiems atlikti supaprastintus pirkimus asmenims, perkančiojo subjekto atliekamų pirkimų procedūrose dalyvaujantiems ekspertams, viešojo pirkimo, pirkimo, atliekamo vandentvarkos, energetikos, transporto ar pašto paslaugų srities perkančiojo subjekto, koncesijos iniciatoriams (toliau – pirkimo iniciatorius);
11) institucijos ar įstaigos sprendimu sudarytų ar valstybės pareigūnų paskirtų nuolatinių komisijų ir tarybų, turinčių viešojo administravimo įgaliojimus ir priimančių privalomo pobūdžio sprendimus nepavaldiems asmenims, nariams;
12) aukštųjų mokyklų, kurių bent vienas iš steigėjų yra valstybė ar savivaldybė, valdymo organų nariams;
13) kitiems viešojo sektoriaus subjektų darbuotojams, kurių pareigų sąrašą tvirtina institucijos ar įstaigos vadovas, suderinęs su VTEK. Į šį sąrašą gali būti įtraukiamos pareigos, kurioms priskirtos funkcijos yra susijusios su valstybės ar savivaldybių biudžetų ir valstybės pinigų fondų lėšų valdymu, valstybės ir savivaldybių turto valdymu, naudojimu ir disponavimu juo, administracinių sprendimų rengimu bei priėmimu ar viešųjų paslaugų teikimu.

OLDER EDITION (2020-07-11) of the cited article:
4 straipsnis. Privačių interesų deklaracija
1. Privatūs interesai deklaruojami Vyriausiajai tarnybinės etikos komisijai (toliau – VTEK) arba kitiems šio įstatymo 5 straipsnyje nurodytiems subjektams pateikiant priv […]
2. Valstybės ir savivaldybių institucijų ir įstaigų, kitų viešojo sektoriaus subjektų ir šio įstatymo 2 straipsnio 5 dalyje nurodytų juridinių asmenų, kuriuose dirba dekl […]
3. Šio įstatymo nuostatos dėl privačių interesų deklaravimo ir šio įstatymo 11 ir 13 straipsniai taip pat taikomi:
1) politinių partijų pirmininkams ir pirmininkų pavaduotojams;
2) valstybės politikų visuomeniniams konsultantams, padėjėjams, patarėjams;
3) Lietuvos Respublikos Seimo komitetų patvirtintiems ekspertams;
4) ministerijų kolegijų nariams;
5) akcinių bendrovių ir uždarųjų akcinių bendrovių, kurių akcijos, suteikiančios daugiau kaip 1/2 balsų visuotiniame akcininkų susirinkime, nuosavybės teise priklauso valstybei ar savivaldybei (savivaldybėms), šių bendrovių patronuojamųjų (dukterinių) akcinių bendrovių ar uždarųjų akcinių bendrovių stebėtojų tarybų, valdybų nariams, struktūrinių padalinių vadovams ir jų pavaduotojams;
6) valstybės ar savivaldybių įmonių valdybų nariams;
7) Privalomojo sveikatos draudimo tarybos nariams, Privalomojo sveikatos draudimo tarybos visuomeniniams patarėjams, Nacionalinės sveikatos tarybos nariams, gydytojams, odontologams ir farmacijos specialistams, dirbantiems asmens sveikatos priežiūros ar vaistinės veiklos licenciją turinčiose biudžetinėse ir viešosiose įstaigose, kurių savininkė yra valstybė ar savivaldybė, valstybės ir savivaldybių įmonėse ir įmonėse, kurių valstybei ar savivaldybei nuosavybės teise priklausančių akcijų suteikiami balsai visuotiniame akcininkų susirinkime ar turimos juridinio asmens dalyvio teisės kitų teisinių formų juridiniuose asmenyse leidžia daryti lemiamą įtaką šių juridinių asmenų veiklai;
8) perkančiosios organizacijos ar perkančiojo subjekto (toliau kartu – perkantysis subjektas) vadovams, perkančiojo subjekto pirkimų komisijų nariams, perkančiojo subjekto vadovo paskirtiems atlikti supaprastintus pirkimus asmenims, perkančiojo subjekto atliekamų pirkimų procedūrose dalyvaujantiems ekspertams, viešojo pirkimo, pirkimo, atliekamo vandentvarkos, energetikos, transporto ar pašto paslaugų srities perkančiojo subjekto, koncesijos iniciatoriams (toliau – pirkimo iniciatorius);
9) institucijos ar įstaigos sprendimu sudarytų ar valstybės pareigūnų paskirtų nuolatinių komisijų ir tarybų, turinčių viešojo administravimo įgaliojimus ir priimančių privalomo pobūdžio sprendimus nepavaldiems asmenims, nariams;
10) aukštųjų mokyklų, kurių bent vienas iš steigėjų yra valstybė ar savivaldybė, valdymo organų nariams;
11) kitiems viešojo sektoriaus subjektų darbuotojams, kurių pareigų sąrašą tvirtina institucijos ar įstaigos vadovas, suderinęs su VTEK. Į šį sąrašą gali būti įtraukiamos pareigos, kurioms priskirtos funkcijos yra susijusios su valstybės ar savivaldybių biudžetų ir valstybės pinigų fondų lėšų valdymu, valstybės ir savivaldybių turto valdymu, naudojimu ir disponavimu juo, administracinių sprendimų rengimu bei priėmimu ar viešųjų paslaugų teikimu.

### 748658101ee8
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „4 straipsnio 3 dalies 8 punkte“ veda į  viešųjų ir privačių interesų derinimo įstatymas 4 str. 3 d. 8 p., bet tekstas, kuris ten buvo 2020-07-11 redakcijoje, dabar yra 4 str. 3 d. 10 p.
Reference: „4 straipsnio 3 dalies 8 punkte“ at 21 str. 2 d. 2 p.

---

## Lietuvos Respublikos tarptautinių sankcijų įstatymas
Citing article, whole:
11 straipsnis. Kompetentingos institucijos įgyvendinant tarptautines sankcijas, jų funkcijos bei veiklos sritys
1. Kompetentingos institucijos, nurodytos šio straipsnio 3, 4 ir 5 dalyse, pagal kompetenciją užtikrindamos tarptautinių sankcijų įgyvendinimą:
1) priima sprendimus, nurodytus tarptautines sankcijas nustatančiuose teisės aktuose;
2) sprendžia dėl išimčių ar leidimų netaikyti apribojimų ir įpareigojimų, nurodytų tarptautines sankcijas nustatančiuose teisės aktuose, suteikimo ir atlieka visas tuo tikslu reikalingas procedūras;
3) atsako į fizinių ir juridinių asmenų paklausimus, susijusius su šių kompetentingų institucijų veiklos sričiai priskiriamų tarptautinių sankcijų įgyvendinimu Lietuvos Respublikoje;
4) gauna ir teikia informaciją šio įstatymo 12 straipsnyje nustatyta tvarka.
2. Tarptautinių sankcijų įgyvendinimo tvarką nustato Vyriausybė.
3. Kompetentingos institucijos, užtikrinančios tarptautinių sankcijų Lietuvos Respublikoje įgyvendinimą pagal joms priskirtas veiklos sritis, inter alia, yra šios:
>>> 1) Finansinių nusikaltimų tyrimo tarnyba prie Lietuvos Respublikos vidaus reikalų ministerijos, taip pat Finansų ministerija, Muitinės departamentas prie Lietuvos Respublikos finansų ministerijos ir kitos institucijos pagal joms priskirtas veiklos sritis, užtikrinantys apribojimų disponuoti lėšomis ir ekonominiais ištekliais, mokėjimų apribojimų, kitų finansinės veiklos apribojimų (finansinių sankcijų) įgyvendinimą;
2) Migracijos departamentas prie Lietuvos Respublikos vidaus reikalų ministerijos, užtikrinantis apribojimų atvykti į Lietuvos Respubliką ar keliauti per jos teritoriją tranzitu asmenims, kuriems taikomos tarptautinės sankcijos, įgyvendinimą;
3) Lietuvos Respublikos ekonomikos ir inovacijų ministerija, Muitinės departamentas prie Lietuvos Respublikos finansų ministerijos, Užsienio reikalų ministerija, taip pat kitos institucijos pagal joms priskirtas veiklos sritis, užtikrinantys ekonominės veiklos, kuriai taikomos tarptautinės sankcijos, apribojimų, taikomų fiziniams ir juridiniams asmenims, ir subjektų, kuriems taikomos tarptautinės sankcijos, ekonominės veiklos Lietuvos Respublikoje apribojimų, civilinių, dvejopo naudojimo prekių, karinės įrangos, paslaugų ir technologijų importo, eksporto, reeksporto ir tranzito apribojimų, prekybos apribojimų (ekonominių sankcijų) įgyvendinimą;
4) Užsienio reikalų ministerija, taip pat kitos institucijos pagal joms priskirtas veiklos sritis, užtikrinančios diplomatinių santykių apribojimų ir kitų politinio ir diplomatinio poveikio priemonių įgyvendinimą;
5) Lietuvos Respublikos susisiekimo ministerija, Lietuvos transporto saugos administracija, Lietuvos Respublikos ryšių reguliavimo tarnyba, Lietuvos radijo ir televizijos komisija, taip pat kitos institucijos pagal joms priskirtas veiklos sritis, užtikrinančios ryšių ir susisiekimo apribojimų įgyvendinimą;
6) kitos institucijos pagal joms priskirtas veiklos sritis, užtikrinančios kultūrinių, mokslo, švietimo, sporto ir kitokių visuomeninių ryšių su subjektais, kuriems taikomos tarptautinės sankcijos, apribojimų įgyvendinimą.
4. Finansinių nusikaltimų tyrimo tarnyba prie Lietuvos Respublikos vidaus reikalų ministerijos koordinuoja, prižiūri ir užtikrina finansinių sankcijų (apribojimų disponuoti lėšomis ir ekonominiais ištekliais) įgyvendinimą Lietuvos Respublikoje. Užtikrindama finansinių sankcijų įgyvendinimą, Finansinių nusikaltimų tyrimo tarnyba prie Lietuvos Respublikos vidaus reikalų ministerijos atlieka šiame straipsnyje nurodytas kompetentingos institucijos funkcijas, įskaitant informacijos, kurią pagal kompetenciją yra išsiaiškinusi analizuodama fizinių ir (ar) juridinių asmenų sąsajas su subjektais, kuriems paskirtos tarptautinės sankcijos, teikimą finansines sankcijas įgyvendinantiems subjektams.
5. Jeigu tam tikrų tarptautinių sankcijų įgyvendinimas nepatenka į nė vienos institucijos veiklos sritį, Vyriausybė paskiria kompetentingą tų tarptautinių sankcijų įgyvendinimą užtikrinančią instituciją.
6. Šio straipsnio 3, 4 ir 5 dalyse nurodytos kompetentingos institucijos patvirtina tvarkos aprašus dėl tarptautinių sankcijų įgyvendinimo užtikrinimo savo veiklos srityje.
7. Lietuvos bankas ir kitos Vyriausybės nustatytos ūkio subjektų veiklos priežiūros institucijos, atlikdamos priežiūros funkciją, pagal kompetenciją prižiūri, kaip laikomasi šio įstatymo 4 straipsnio nuostatų, ir pagal kompetenciją konsultuoja šio straipsnio 3 ir 5 dalyse nurodytas kompetentingas institucijas tarptautinių sankcijų įgyvendinimo klausimais.

### cd67437d0cf2
Tool says: the text of the article changed but the notes name no amending act for it.
Details: 11 str. tekstas redakcijoje nuo 2022-05-17 skiriasi nuo ankstesnės (2022-04-27), bet pastabose nenurodytas joks naujas keičiantis aktas
Edition from 2022-04-27: sankcijų įgyvendinimo administravimas 1. Lietuvos Respublikos užsienio reikalų ministerija koordinuoja tarptautinių sankcijų įgyvendinimą Lietuvos Respublikoje ir teikia informaciją
Edition from 2022-05-17: nusikaltimų tyrimo tarnyba prie Lietuvos Respublikos vidaus reikalų ministerijos, taip pat Finansų ministerija, Muitinės departamentas prie Lietuvos Respublikos finansų ministerijos ir kitos institucijos pagal joms priskirtas veiklos sritis, užtikrinantys apribojimų disponuoti lėšomis ir ekonominiais ištekliais, mokėjimų apribojimų, kitų finansinės veiklos apribojimų (finansinių sankcijų) įgyvendinimą; 2) Migracijos departamentas prie Lietuvos Respublikos vidaus reikalų ministerijos, užtikrinantis apribojimų atvykti į Lietuvos Respubliką ar keliauti per jos teritoriją tranzitu asmenims, kuriem

---

## Lietuvos Respublikos branduolinės energijos įstatymas
Citing article, long: the part in question whole, the rest shortened:
36 straipsnis. Teisė patekti į branduolinės energetikos objekto apsaugos zonas, išskyrus riboto patekimo zoną, ar branduolinės energetikos objekto aikštelę, dalyvauti vežant branduolines ir (ar) branduolinio kuro ciklo medžiagas ir kitos su branduolinės energetikos objektais ir branduolinėmis ir (ar) branduolinio kuro ciklo medžiagomis susijusios saugumo priemonės
1. Kad būtų užtikrinta fizinė sauga, fiziniai asmenys ir transporto priemonės patekti į branduolinės energetikos objekto apsaugos zonas, išskyrus riboto patekimo zoną, ar […]
2. Teisė patekti į branduolinės energetikos objekto apsaugos zonas, išskyrus riboto patekimo zoną, ar branduolinės energetikos objekto aikštelę su palyda, teisė dalyvauti […]
3. Pareiškėjo ar licencijos turėtojo juridinio asmens darbuotojams, kolegialių organų nariams, šiam pareiškėjui ar licencijos turėtojui paslaugas teikiantiems, prekes tie […]
4. Priežiūrą vykdančios institucijos ar įstaigos darbuotojams, kuriems jų funkcijoms atlikti būtina įgyti teisę be palydos patekti į branduolinės energetikos objekto apsa […]
5. Fiziniam asmeniui turi būti panaikinama teisė be palydos patekti į branduolinės energetikos objekto apsaugos zonas, išskyrus riboto patekimo zoną, ar branduolinės energetikos objekto aikštelę, teisė be palydos dalyvauti vežant Branduolinės saugos įstatymo 1 priede nurodytas branduolines medžiagas nustatytais kiekiais ir (ar) branduolinio kuro ciklo medžiagas, kai:
1) paaiškėja bent viena iš aplinkybių, nurodytų šio įstatymo 50 straipsnio 3 dalyje;
2) su fiziniu asmeniu nutraukiami darbo santykiai, su kolegialaus organo nariu nutraukiama veiklos sutartis, fizinis asmuo nustoja pareiškėjui ar licencijos turėtojui juridiniam asmeniui teikti paslaugas, tiekti prekes, atlikti darbus ir (ar) vykdyti kitas su branduolinėmis ir (arba) branduolinio kuro ciklo medžiagomis susijusias veiklas, įskaitant atvejus, kai fizinis asmuo yra juridinio asmens, nustojusio nurodytam pareiškėjui ar licencijos turėtojui teikti paslaugas, tiekti prekes, atlikti darbus ir (ar) vykdyti kitas su branduolinėmis ir (arba) branduolinio kuro ciklo medžiagomis susijusias veiklas, darbuotojas, arba pasikeitus fizinių asmenų funkcijoms, kai funkcijoms ar pavestam darbui atlikti nebūtina turėti teisę be palydos patekti į branduolinės energetikos objekto apsaugos zonas, išskyrus riboto patekimo zoną, ar branduolinės energetikos objekto aikštelę, teisę be palydos dalyvauti vežant Branduolinės saugos įstatymo 1 priede nurodytas branduolines medžiagas nustatytais kiekiais ir (ar) branduolinio kuro ciklo medžiagas;
3) nustatoma, kad fizinis asmuo, būdamas branduolinės energetikos objekto aikštelėje ar branduolinės energetikos objekto apsaugos zonose, išskyrus riboto patekimo zoną, ar dalyvaudamas vežant Branduolinės saugos įstatymo 1 priede nurodytas branduolines medžiagas nustatytais kiekiais ar branduolinio kuro ciklo medžiagas, savo elgesiu kelia realų pavojų branduolinės energetikos objekto arba branduolinių ar branduolinio kuro ciklo medžiagų saugai.
6. Pareiškėjas ar licencijos turėtojas juridinis asmuo panaikina šio straipsnio 3 dalyje nurodytiems asmenims teisę be palydos patekti į branduolinės energetikos objekto  […]
>>> 7. Priežiūrą vykdanti institucija ar įstaiga panaikina šio straipsnio 4 dalyje nurodytiems asmenims teisę be palydos patekti į branduolinės energetikos objekto apsaugos zonas, išskyrus riboto patekimo zoną, ar branduolinės energetikos objekto aikštelę, teisę be palydos dalyvauti vežant Branduolinės saugos įstatymo 1 priede nurodytas branduolines medžiagas nustatytais kiekiais ir (ar) branduolinio kuro ciklo medžiagas, kai paaiškėja bent viena iš aplinkybių, nurodytų šio straipsnio [[5 dalyje]], ir apie tai informuoja pareiškėją ar licencijos turėtoją juridinį asmenį. Pareiškėjas ar licencijos turėtojas juridinis asmuo, gavęs informaciją iš priežiūrą vykdančios institucijos ar įstaigos apie teisės be palydos patekti į branduolinės energetikos objekto apsaugos zonas, išskyrus riboto patekimo zoną, ar branduolinės energetikos objekto aikštelę, teisės be palydos dalyvauti vežant Branduolinės saugos įstatymo 1 priede nurodytas branduolines medžiagas nustatytais kiekiais ir (ar) branduolinio kuro ciklo medžiagas panaikinimą arba tiesiogiai gavęs informaciją iš Vidaus reikalų ministerijos ar vidaus reikalų ministro įgaliotų institucijų arba Valstybės saugumo departamento, kad atsirado ar paaiškėjo aplinkybių, nurodytų šio straipsnio 5 dalies 1 ir 3 punktuose, privalo neįleisti be palydos šio straipsnio 4 dalyje nurodytų asmenų į branduolinės energetikos objekto apsaugos zonas, išskyrus riboto patekimo zoną, ar branduolinės energetikos objekto aikštelę, neleisti be palydos dalyvauti vežant Branduolinės saugos įstatymo 1 priede nurodytas branduolines medžiagas nustatytais kiekiais ir (ar) branduolinio kuro ciklo medžiagas.
8. Pareiškėjas ar licencijos turėtojas juridinis asmuo užtikrina, kad TATENA, Euratomo inspektoriai ir Valstybinės atominės energetikos saugos inspekcijos ir kitų priežiū […]
9. Užtikrinant nusikalstamų veikų, galinčių sutrikdyti branduolinės energetikos objekto eksploatavimą ir eksploatavimo nutraukimą, prevenciją, branduolinės energetikos ob […]
10. Visų rūšių orlaiviams, išskyrus valstybės orlaivius ir valstybės bepiločius orlaivius, galima skristi draudžiamojoje zonoje, nustatytoje dėl Nacionaliniam saugumui už […]
SEPTINTASIS SKIRSNIS
BRANDUOLINIŲ IR RADIOLOGINIŲ AVARIJŲ IR JŲ PADARINIŲ LIKVIDAVIMAS

Cited place: in the same article, shown above.

OLDER EDITION (2023-01-01) of the cited article:
36 straipsnis. Teisė patekti į branduolinės energetikos objekto apsaugos zonas ir (ar) branduolinės energetikos objekto aikštelę, dalyvauti vežant branduolines ir (ar) branduolinio kuro ciklo medžiagas ir kitos su branduolinės energetikos objektais ir branduolinėmis ir (ar) branduolinio kuro ciklo medžiagomis susijusios saugumo priemonės
1. Kad būtų užtikrinta fizinė sauga, asmenys ir transporto priemonės patekti į branduolinės energetikos objekto apsaugos zonas ir (ar) branduolinės energetikos objekto ai […]
2. Šiame straipsnyje nustatytas teisės patekti į branduolinės energetikos objektų apsaugos zonas ribojimo režimas netaikomas riboto patekimo zonai.
3. Teisė be palydos patekti į branduolinės energetikos objekto apsaugos zonas ir (ar) branduolinės energetikos objekto aikštelę, teisė be palydos dalyvauti vežant Branduo […]
4. Pareiškėjo ar licencijos turėtojo darbuotojams ir kitiems fiziniams asmenims, susijusiems su pareiškėju ar licencijos turėtoju darbo santykių esmę atitinkančiais santy […]
5. Priežiūrą vykdančios institucijos ar įstaigos darbuotojams, kuriems jų funkcijoms atlikti būtina įgyti teisę be palydos patekti į branduolinės energetikos objekto apsaugos zonas ir (ar) branduolinės energetikos objekto aikštelę, teisę be palydos dalyvauti vežant Branduolinės saugos įstatymo 1 priede nurodytas branduolines medžiagas nustatytais kiekiais ir (ar) branduolinio kuro ciklo medžiagas, tokia teisė suteikiama tik atlikus šio asmens patikrinimą šio įstatymo nustatyta tvarka ir nenustačius šio įstatymo 50 straipsnio 3 dalyje nurodytų aplinkybių. Atlikus darbuotojo patikrinimą šio įstatymo nustatyta tvarka ir nenustačius šio įstatymo 50 straipsnio 3 dalyje nurodytų aplinkybių, priežiūrą vykdančios institucijos ar įstaigos sprendimas dėl teisės be palydos patekti į branduolinės energetikos objekto apsaugos zonas ir (ar) branduolinės energetikos objekto aikštelę, teisės be palydos dalyvauti vežant Branduolinės saugos įstatymo 1 priede nurodytas branduolines medžiagas nustatytais kiekiais ir (ar) branduolinio kuro ciklo medžiagas suteikimo šioje dalyje nurodytiems darbuotojams turi būti priimamas ne vėliau kaip per 20 darbo dienų, skaičiuojant nuo informacijos iš Valstybės saugumo departamento ir Vidaus reikalų ministerijos ar jos įgaliotų institucijų (paskutiniosios iš šių institucijų) gavimo dienos. Pareiškėjas ar licencijos turėtojas privalo sudaryti sąlygas priežiūrą vykdančios institucijos ar įstaigos darbuotojams be palydos patekti į branduolinės energetikos objekto apsaugos zonas ir (ar) branduolinės energetikos objekto aikštelę, be palydos dalyvauti vežant Branduolinės saugos įstatymo 1 priede nurodytas branduolines medžiagas nustatytais kiekiais ir (ar) branduolinio kuro ciklo medžiagas, tik gavę informaciją iš priežiūrą vykdančios institucijos ar įstaigos apie tai, kad darbuotojui buvo suteikta teisė be palydos patekti į branduolinės energetikos objekto apsaugos zonas ir (ar) branduolinės energetikos objekto aikštelę, teisė be palydos dalyvauti vežant Branduolinės saugos įstatymo 1 priede nurodytas branduolines medžiagas nustatytais kiekiais ir (ar) branduolinio kuro ciklo medžiagas.
6. Fiziniam asmeniui turi būti panaikinama teisė be palydos patekti į branduolinės energetikos objekto apsaugos zonas ir (ar) branduolinės energetikos objekto aikštelę, t […]
1) paaiškėja bent viena iš aplinkybių, nurodytų šio įstatymo 50 straipsnio 3 dalyje;
2) su fiziniu asmeniu nutraukiami darbo santykiai ar tokių santykių esmę atitinkantys santykiai arba pasikeitus fizinių asmenų funkcijoms, kai funkcijoms ar pavestam darb […]
3) nustatoma, kad fizinis asmuo, būdamas branduolinės energetikos objekto aikštelėje ir (ar) branduolinės energetikos objekto apsaugos zonose ar dalyvaudamas vežant Brand […]
7. Pareiškėjas ar licencijos turėtojas panaikina šio straipsnio 4 dalyje nurodytiems asmenims teisę be palydos patekti į branduolinės energetikos objekto apsaugos zonas i […]
8. Priežiūrą vykdanti institucija ar įstaiga panaikina šio straipsnio 5 dalyje nurodytiems asmenims teisę be palydos patekti į branduolinės energetikos objekto apsaugos z […]
9. Pareiškėjas ar licencijos turėtojas užtikrina, kad TATENA, Euratomo inspektoriai ir Valstybinės atominės energetikos saugos inspekcijos ir kitų priežiūrą vykdančių ins […]
10. Užtikrinant nusikalstamų veikų, galinčių sutrikdyti branduolinės energetikos objekto eksploatavimą, prevenciją, branduolinės energetikos objekto riboto patekimo zonos […]
11. Visų rūšių orlaiviams ir kitiems skraidymo aparatams draudžiama skraidyti virš branduolinės (atominės) elektrinės ir Vyriausybės ar jos įgaliotos institucijos ar įsta […]
SEPTINTASIS SKIRSNIS
BRANDUOLINIŲ IR RADIOLOGINIŲ AVARIJŲ IR JŲ PADARINIŲ LIKVIDAVIMAS

OLDER EDITION (2023-01-01) of the citing provision (36 str. 7 d.):
8. Priežiūrą vykdanti institucija ar įstaiga panaikina šio straipsnio 5 dalyje nurodytiems asmenims teisę be palydos patekti į branduolinės energetikos objekto apsaugos zonas ir (ar) branduolinės energetikos objekto aikštelę, teisę be palydos dalyvauti vežant Branduolinės saugos įstatymo 1 priede nurodytas branduolines medžiagas nustatytais kiekiais ir (ar) branduolinio kuro ciklo medžiagas, kai paaiškėja bent viena iš aplinkybių, nurodytų šio straipsnio 6 dalyje, ir apie tai informuoja pareiškėją ar licencijos turėtoją. Pareiškėjas ar licencijos turėtojas, gavęs informaciją iš priežiūrą vykdančios institucijos ar įstaigos apie teisės be palydos patekti į branduolinės energetikos objekto apsaugos zonas ir (ar) branduolinės energetikos objekto aikštelę, teisės be palydos dalyvauti vežant Branduolinės saugos įstatymo 1 priede nurodytas branduolines medžiagas nustatytais kiekiais ir (ar) branduolinio kuro ciklo medžiagas panaikinimą arba tiesiogiai gavęs informaciją iš Vidaus reikalų ministerijos ar jos įgaliotų institucijų arba Valstybės saugumo departamento, kad atsirado ar paaiškėjo aplinkybės, nurodytos šio straipsnio 6 dalies 1 ir 3 punktuose, privalo neįleisti be palydos šio straipsnio 5 dalyje nurodytų asmenų į branduolinės energetikos objekto apsaugos zonas ir (ar) branduolinės energetikos objekto aikštelę, neleisti be palydos dalyvauti vežant Branduolinės saugos įstatymo 1 priede nurodytas branduolines medžiagas nustatytais kiekiais ir (ar) branduolinio kuro ciklo medžiagas.

### be2239c880ff
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „5 dalyje“ veda į  branduolinės energijos įstatymas 36 str. 5 d., bet tekstas, kuris ten buvo 2023-01-01 redakcijoje, dabar yra 36 str. 4 d.
Reference: „5 dalyje“ at 36 str. 7 d.

---

## Lietuvos Respublikos elektros energetikos įstatymas
Citing article, long: the part in question whole, the rest shortened:
43 straipsnis. Visuomeninis elektros energijos tiekimas
1. Visuomeninis tiekėjas privalo sudaryti sutartis ir šioje dalyje nurodytais terminais tiekti elektros energiją visuomenine elektros energijos kaina jam išduotoje licenc […]
1) 2026 m. sausio 1 d. – visiems buitiniams vartotojams, kurių faktinis elektros energijos suvartojimas objekte laikotarpiu nuo 2024 m. sausio 1 d. iki 2024 m. gruodžio 3 […]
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
1) iš visuomeninio tiekėjo gavęs informaciją apie numatomą elektros energijos tiekimo visuomenine elektros energijos kaina nutraukimą konkretiems šio straipsnio 1 dalies  […]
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
>>> 2) šio straipsnio [[3 dalies 2 punkte]] nurodytus duomenis skirstomųjų tinklų operatorius perduoda nepriklausomiems tiekėjams ne anksčiau kaip 2026 m. balandžio 1 d., kai apie sutarties su visuomeniniu tiekėju nutraukimą vartotojas buvo informuotas šio straipsnio 2 dalies 3 punkte nustatyta tvarka;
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
19. Kai pažeidžiamo vartotojo, kuris turi teisę į visuomeninį elektros energijos tiekimą šiame straipsnyje nustatyta tvarka, su nepriklausomu tiekėju sudarytoje fiksuotos […]

Cited place: in the same article, shown above.

OLDER EDITION (2025-01-17) of the cited article:
43 straipsnis. Visuomeninis elektros energijos tiekimas
1. Visuomeninis tiekėjas privalo sudaryti sutartis ir šioje dalyje nurodytais terminais tiekti elektros energiją visuomenine elektros energijos kaina visiems jam išduotoj […]
1) 2021 m. sausio 1 d. – visiems buitiniams vartotojams, kurių faktinis elektros energijos suvartojimas objekte laikotarpiu nuo 2019 m. birželio 1 d. iki 2020 m. gegužės  […]
2) 2022 m. liepos 1 d. – visiems buitiniams vartotojams, kurių faktinis elektros energijos suvartojimas objekte laikotarpiu nuo 2020 m. birželio 1 d. iki 2021 m. gegužės  […]
3) 2026 m. sausio 1 d. – visiems likusiems vartotojams, kuriems elektros energija tiekiama visuomenine elektros energijos kaina, įskaitant vartotojus, nurodytus šio įstat […]
2. Visuomeninis tiekėjas:
1) ne vėliau kaip iki 2021 m. rugpjūčio 1 d. raštu ir (ar) elektroninių ryšių priemonėmis informuoja šio straipsnio 1 dalies 2 ir 3 punktuose nurodytus vartotojus apie su […]
2) elektroninių ryšių priemonėmis pateikdamas vartotojų objektų numerius ne vėliau kaip iki 2021 m. rugpjūčio 1 d. informuoja skirstomųjų tinklų operatorių apie šio strai […]
3) ne vėliau kaip iki 2022 m. gegužės 1 d. raštu ir (ar) elektroninių ryšių priemonėmis šio straipsnio 1 dalies 3 punkte nurodytiems vartotojams pateikia šios dalies 1 pu […]
4) ne vėliau kaip iki 2025 m. kovo 1 d. raštu ir (ar) elektroninių ryšių priemonėmis informuoja šio straipsnio 1 dalies 3 punkte nurodytus vartotojus apie sutarties su vi […]
5) elektroninių ryšių priemonėmis pateikdamas vartotojų objektų numerius ne vėliau kaip iki 2025 m. kovo 1 d. informuoja skirstomųjų tinklų operatorių apie šio straipsnio […]
3. Skirstomųjų tinklų operatorius:
1) iš visuomeninio tiekėjo gavęs informaciją apie numatomą elektros energijos tiekimo visuomenine elektros energijos kaina nutraukimą konkretiems šio straipsnio 1 dalies 2 ir 3 punktuose nurodytiems vartotojams, duomenų teikimo sutartyje nustatyta tvarka perduoda visiems to pageidaujantiems nepriklausomiems tiekėjams šių vartotojų duomenis: objekto numerį, objekto adresą, kontaktinę informaciją: telefono ryšio numerį ir elektroninio pašto adresą, jeigu tokius duomenis skirstomųjų tinklų operatorius turi, vartotojo pasirinktą tarifą ar tarifo planą, įskaitant laiko zonų skaičių, per kalendorinį mėnesį objekte suvartotos elektros energijos kiekį per 12 kalendorinių mėnesių nuo 2020 m. birželio 1 d. iki 2021 m. gegužės 31 d. (kai nepriklausomiems tiekėjams perduodami šio straipsnio 1 dalies 2 ir 3 punktuose nurodytų vartotojų duomenys) ir nuo 2021 m. sausio 1 d. iki 2021 m. gruodžio 31 d. (kai nepriklausomiems tiekėjams perduodami šio straipsnio 1 dalies 3 punkte nurodytų vartotojų duomenys) laikotarpį;
2) nepriklausomiems tiekėjams perduoda vartotojų, kurių elektros įrenginiai pirmą kartą prie skirstomųjų tinklų prijungiami po 2022 m. gegužės 1 d., duomenis, nurodytus šios dalies 1 punkte;
3) iš visuomeninio tiekėjo ne vėliau kaip iki 2025 m. kovo 1 d. gavęs informaciją apie numatomą elektros energijos tiekimo visuomenine elektros energijos kaina nutraukimą konkretiems šio straipsnio 1 dalies 3 punkte nurodytiems vartotojams, duomenų teikimo sutartyje nustatyta tvarka perduoda visiems to pageidaujantiems nepriklausomiems tiekėjams šių vartotojų duomenis: objekto numerį, objekto adresą, kontaktinę informaciją: telefono ryšio numerį ir elektroninio pašto adresą, jeigu tokius duomenis skirstomųjų tinklų operatorius turi, vartotojo pasirinktą tarifą ar tarifo planą, įskaitant laiko zonų skaičių, per kalendorinį mėnesį objekte suvartotos elektros energijos kiekį per 12 kalendorinių mėnesių nuo 2024 m. sausio 1 d. iki 2024 m. gruodžio 31 d. laikotarpį;
4) nepriklausomiems tiekėjams perduoda vartotojų, kurių elektros įrenginiai pirmą kartą prie skirstomųjų tinklų prijungiami po 2025 m. kovo 1 d., duomenis, nurodytus šios dalies 3 punkte.
4. Skirstomųjų tinklų operatorius neteikia vartotojų duomenų nepriklausomam tiekėjui, jeigu vartotojas nesutinka, kad jo duomenys būtų perduoti, ir apie tai jis ne vėliau […]
5. Skirstomųjų tinklų operatorius neteikia vartotojų duomenų nepriklausomam tiekėjui, jeigu vartotojas nesutinka, kad jo duomenys būtų perduoti, ir apie tai jis ne vėliau […]
6. Šio straipsnio 3 dalies 1 punkte nurodytus duomenis skirstomųjų tinklų operatorius perduoda nepriklausomiems tiekėjams ne anksčiau kaip 2021 m. rugsėjo 1 d., kai apie  […]
7. Šio straipsnio 3 dalies 3 punkte nurodytus duomenis skirstomųjų tinklų operatorius perduoda nepriklausomiems tiekėjams ne anksčiau kaip 2025 m. balandžio 1 d., kai api […]
8. Kai vartotojo duomenys šio straipsnio 6 ir 7 dalyse nustatyta tvarka yra perduoti nepriklausomam tiekėjui, apie savo nesutikimą tvarkyti vartotojo duomenis vartotojas  […]
9. Nepriklausomi tiekėjai šiame straipsnyje nustatyta tvarka gautus vartotojų duomenis turi teisę tvarkyti (įskaitant teisę ir pareigą juos saugoti) tiek, kiek to reikia  […]
10. Nepriklausomi tiekėjai, pasibaigus šio straipsnio 9 dalyje nurodytam terminui, vartotojų, kurie per šio straipsnio 1 dalies 1, 2 ir 3 punktuose nurodytą terminą nepas […]
11. Nepriklausomi tiekėjai turi naudotis tik aktualiais skirstomųjų tinklų operatoriaus nepriklausomiems tiekėjams perduotais vartotojų duomenimis.
12. Kol šio straipsnio 6 ir 7 dalyse nustatyta tvarka ir terminais skirstomųjų tinklų operatorius vartotojų duomenų neperdavė nepriklausomiems tiekėjams, visuomeniniam ti […]
13. Jeigu vienas asmuo vykdo visuomeninio tiekimo veiklą ir nepriklausomo tiekimo veiklą, šis asmuo negali naudotis jo valdomais visuomeninio tiekimo veiklos vartotojų du […]
14. Buitiniams vartotojams, nepasirinkusiems nepriklausomo elektros energijos tiekėjo ar kai jų pasirinktas nepriklausomas tiekėjas nevykdo prisiimtų įsipareigojimų tiekt […]
15. Tinklų operatorius ne vėliau kaip prijungimo prie elektros tinklų dieną informuoja buitinį vartotoją, nepasirinkusį nepriklausomo tiekėjo, apie visuomeninį tiekėją, u […]
16. Visuomeninis tiekėjas neprivalo vykdyti šiame straipsnyje nurodytų reikalavimų, jeigu tai padaryti trukdo nuo visuomeninio tiekėjo nepriklausančios aplinkybės, tarp j […]

### 8e86dbf3d7c3
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „3 dalies 2 punkte“ veda į  elektros energetikos įstatymas 43 str. 3 d. 2 p., bet tekstas, kuris ten buvo 2025-01-17 redakcijoje, dabar yra 43 str. 3 d. 6 p.
Reference: „3 dalies 2 punkte“ at 43 str. 5 d. 2 p.

---

## Lietuvos Respublikos mokslo ir studijų įstatymas
Citing article, whole:
82^1^ straipsnis. Aukštojo mokslo socialinės dimensijos plėtra
1. Aukštojo mokslo socialinės dimensijos plėtra grindžiama įtraukios aukštojo mokslo aplinkos formavimu pagal Europos aukštojo mokslo erdvės socialinės dimensijos plėtros nuostatas ir gaires. Plėtojant aukštojo mokslo socialinę dimensiją numatomos socialinės, akademinės, fizinės, informacinės, aplinkos prieinamumo, finansinės pagalbos priemonės, kurios yra finansuojamos iš valstybės biudžeto lėšų pagal švietimo, mokslo ir sporto ministro nustatytus aukštojo mokslo socialinės dimensijos plėtros prioritetus. Šios priemones yra skiriamos asmeniui, atitinkančiam bent vieną iš šių kriterijų:
1) jis priklauso asmenų, kurių reprezentavimas aukštosiose mokyklose yra nepakankamas, grupei;
2) įgyti aukštojo mokslo kvalifikaciją jam trukdo akademiniai, socialiniai, finansiniai, geografiniai, informaciniai ar su požiūriu susiję barjerai.
2. Aukštųjų mokyklų trumposios, pirmosios, antrosios, trečiosios pakopų, vientisųjų ir profesinių studijų studentams dėl jų finansinės ir socialinės padėties kylančių barjerų iš valstybės biudžeto lėšų mokamos socialinės stipendijos. Socialinės stipendijos dydis – 6,5 bazinės socialinės išmokos per mėnesį. Socialinės stipendijos skiriamos studijų semestrui.
3. Socialinė stipendija skiriama, kai prašymų skirti socialinę stipendiją priėmimo metu studentas atitinka bent vieną iš kriterijų:
1) jis yra vienas iš bendrai gyvenančių asmenų arba vienas gyvenantis asmuo, turintys teisę gauti arba gaunantys socialinę pašalpą pagal Lietuvos Respublikos piniginės socialinės paramos nepasiturintiems gyventojams įstatymą;
2) turi 45 procentų ar mažesnį dalyvumo lygį (iki 2023 m. gruodžio 31 d. nustatytą 45 procentų ar mažesnį darbingumo lygį) arba sunkaus ar vidutinio neįgalumo lygį (iki 2023 m. gruodžio 31 d. – sunkų ar vidutinį neįgalumo lygį);
3) yra ne vyresnis kaip 25 metų ir jam iki pilnametystės įstatymų nustatyta tvarka buvo nustatyta globa (rūpyba) arba jo abu tėvai (turėtas vienintelis iš tėvų) yra mirę.
4. Socialinės stipendijos neturi teisės gauti šie studentai:
1) šio įstatymo 80 straipsnio 2 dalyje nurodyti asmenys;
2) išėję akademinių atostogų;
3) aukštosios mokyklos nustatyta tvarka turintys daugiau kaip 3 akademines skolas;
4) studentai, kurie įvykdė studijų programos reikalavimus, tačiau jiems atidėtas baigiamojo darbo gynimas ar baigiamojo egzamino laikymas.
>>> 5. Studentui, atitinkančiam daugiau kaip vieną šio straipsnio [[3 dalyje]] nustatytų kriterijų arba vienu metu studijuojančiam pagal kelias studijų programas, skiriama tik viena socialinė stipendija per studijų semestrą.
6. Socialinės stipendijos mokėjimas nutraukiamas:
1) studentui baigus studijas anksčiau, negu numatyta studijų baigimo data, nutraukus studijas ar pašalinus studentą iš aukštosios mokyklos;
2) atsiradus ir (arba) paaiškėjus šio straipsnio 4 dalyje nustatytoms aplinkybėms, dėl kurių studentui negalėjo būti skirta socialinė stipendija;
3) studentui mirus.
7. Socialinių stipendijų skyrimo ir administravimo tvarką nustato Vyriausybė.

Cited place: in the same article, shown above.

### f4ebf3f42f19
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „3 dalyje“ veda į  mokslo ir studijų įstatymas 82^1 str. 3 d., bet tekstas, kuris ten buvo 2022-05-01 redakcijoje, dabar yra 82^1 str. 4 d.
Reference: „3 dalyje“ at 82^1 str. 5 d.

---

## Lietuvos Respublikos 2010 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas
Citing article, whole:
9 straipsnis. Valstybės garantijų ir garantijų institucijų prisiimtų įsipareigojimų su valstybės garantija limitai
1. Nustatyti, kad 2010 metais valstybės garantijos gali būti teikiamos suteiktoms paskoloms su valstybės garantija grąžinti ir šio straipsnio 2, 3 ir 5 dalyse nurodytiems prisiimtiems įsipareigojimams užtikrinti.
2. Nustatyti, kad suteiktų garantijų pagal Lietuvos Respublikos finansinio tvarumo įstatymą suma negali viršyti 3 000 000 tūkst. litų.
>>> 3. Nustatyti, kad garantijų institucijų prisiimtų įsipareigojimų, kuriems suteikta valstybės garantija, suma negali viršyti 1 597 000 tūkst. litų, iš kurių 100 000 tūkst. litų limitas nustatomas garantijų institucijos (institucijų) išduodamoms garantijoms pagal Lietuvos Respublikos valstybės specialiųjų garantijų dėl eksporto kredito draudimo įstatymą.
4. Nustatyti, kad į garantijų institucijų prisiimtų įsipareigojimų su valstybės garantija limitą neįtraukiama garantijų institucijų įsipareigojimų dalis, kuri yra pergarantuota finansinių institucijų, turinčių aukščiausią kredito reitingą (AAA), suteiktą tarptautinių reitingų agentūrų Moody’s ir (arba) Standard & Poor’s.
5. Nustatyti, kad valstybės prisiimtų garantinių įsipareigojimų dėl studentams teikiamų paskolų suma negali viršyti 150 000 tūkst. litų.

### 11944ac3ca65
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2013-01-01: Lietuvos Respublikos valstybės specialiųjų garantijų dėl eksporto kredito draudimo įstatymas
Register: the cited law is not in force since 2013-01-01.

---

## Lietuvos Respublikos akcinių bendrovių įstatymas
Citing article, whole:
29 straipsnis. Administracija
1. Bendrovės ūkinę veiklą organizuoja ir vykdo administracija. Administracijos darbo reglamentą tvirtina valdyba.
2. Administracija dirba vadovaudamasi Lietuvos Respublikos įstatymais, bendrovės įstatais, darbo reglamentu, padalinių bei pareigybių nuostatais, valdybos nutarimais ir administracijos vadovo sprendimais.
3. Bendrovėje turi būti administracijos vadovas ir vyriausiasis finansininkas (buhalteris). Draudžiama derinti administracijos vadovo pareigas su vyriausiojo finansininko pareigomis.
4. Administracijos veiklai vadovauja administracijos vadovas (prezidentas, generalinis direktorius, direktorius). Administracijos vadovu gali būti fizinis asmuo, jei su juo sudaroma darbo sutartis, taip pat fizinis asmuo, turintis patentą teikti vadovavimo paslaugas, arba personalinė įmonė, jei su bet kuriuo iš jų (turinčiu patentą fiziniu asmeniu ar personaline įmone) sudaroma vadovavimo sutartis. Vadovavimo sutartį sudaro bendrovė ir įmonė, kuriai pavedama teikti vadovavimo paslaugas bendrovei, ar fizinis asmuo, turintis patentą teikti vadovavimo paslaugas. Vadovavimo paslaugas turi teisę teikti personalinė įmonė, kurios pajamos iš tokios veiklos sudaro ne mažiau kaip 60 procentų visų šios personalinės įmonės pajamų per ūkinius metus.
5. Administracijos vadovą skiria ir atleidžia bendrovės valdyba. Administracijos vadovui parinkti valdyba gali organizuoti konkursą.
6. Administracijos vadovo darbo apmokėjimo ir skatinimo tvarką nustato valdyba vadovavimo ar darbo sutartyje. Vadovavimo ar darbo sutartį su administracijos vadovu, turėdamas valdybos įgaliojimus, pasirašo valdybos įgaliotas asmuo. Darbo užmokestį ir skatinimo tvarką administracijos vadovui, kuris yra bendrovės valdybos narys, nustato stebėtojų taryba.
7. Administracijos vadovu negali būti skiriamas asmuo, kuris pagal Lietuvos Respublikos įstatymus neturi teisės eiti tokių pareigų. Administracijos vadovas negali būti kitos įmonės vadovu bei revizoriumi. Jeigu jis tokiu buvo, tai per vieną mėnesį po paskyrimo privalo iš tų pareigų atsistatydinti.
>>> 8. Sutartį su administracijos vadovu bendrovės valdyba ar visuotinis akcininkų susirinkimas gali nutraukti vadovaudamiesi šio įstatymo 19 straipsnio trečiosios dalies 3 punkto ar šio straipsnio penktosios dalies nuostatomis Darbo sutarties įstatymo arba vadovavimo sutartyje nustatyta tvarka. Iki sutarties nutraukimo bendrovės valdyba gali apriboti administracijos vadovo įgaliojimus. Apie administracijos vadovo įgaliojimų apribojimą ir terminus bendrovės valdyba ne vėliau kaip per 2 darbo dienas privalo raštiškai informuoti įmonių rejestro tvarkytoją. „
9. Vyriausiąjį finansininką (buhalterį) skiria, nustato jo pareiginį atlyginimą ir sudaro darbo sutartį bendrovės valdyba. Kitus administracijos darbuotojus priima į darbą ir sudaro su jais darbo sutartis administracijos vadovas.
10. Administracijos vadovas, vadovaudamasis bendrovės įstatais, valdybos nutarimais ir darbo reglamentu, turi teisę sudaryti bendrovės sandorius. Bendrovės įstatuose gali būti nustatytos veiklos sritys, kuriose savarankiškai veikti ir sudaryti bendrovės sandorius turi teisę administracijos vadovo pavaduotojai. Administracijos vadovas dalyvauja bendrovės valdybos posėdžiuose su patariamojo balso teise, jeigu jis nėra valdybos narys.
11. Jei administracijos vadovas ar jo įgaliotas asmuo sudarė sandorį ar atliko kitus neteisėtus veiksmus, viršijusius normalią gamybinę-ūkinę riziką, ir tuo bendrovei padarė žalos (įskaitant ir negautą pelną) arba dėl to šie asmenys gauna tiesioginės ar netiesioginės naudos bendrovės ar kitų jos akcininkų sąskaita, bendrovės akcininkas ar akcininkai turi teisę teismine tvarka reikalauti atlyginti dėl tokio sandorio arba tokių veiksmų jos patirtą žalą (įskaitant ir negautą pelną).
12. Neteko galios nuo 1998-04-17
V SKIRSNIS
BENDROVĖS KAPITALAS

### 55cde59bdc1d
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2003-01-01: Lietuvos Respublikos darbo sutarties įstatymas
Register: the cited law is not in force since 2003-01-01.

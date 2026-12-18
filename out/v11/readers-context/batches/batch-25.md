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

## Lietuvos Respublikos finansų rinkos priežiūros sistemos pertvarkos įstatymas
Citing article, whole:
2 straipsnis. Priežiūros institucijų likvidavimas
1. Lietuvos Respublikos draudimo priežiūros komisijos (toliau – Draudimo priežiūros komisija) likvidatorius yra Draudimo priežiūros komisijos pirmininkas. Lietuvos Respublikos vertybinių popierių komisijos (toliau – Vertybinių popierių komisija) likvidatorius yra Vertybinių popierių komisijos pirmininkas.
>>> 2. Priežiūros institucijų likvidatoriai yra atsakingi už sprendimo dėl priežiūros institucijų likvidavimo paskelbimą viešai, pranešimą Juridinių asmenų registrui ir visiems kreditoriams, kaip tai numatyta Lietuvos Respublikos biudžetinių įstaigų įstatymo [[15 straipsnio 7 ir 8 dalyse]], ir turi kitas įstatymuose ir kituose teisės aktuose nustatytas pareigas ir teises.
3. Nuo šio įstatymo įsigaliojimo Lietuvos Respublikos finansų ministerija įgyvendina priežiūros institucijų savininko ir priežiūros institucijų pirmininkų ir narių darbdavio teises ir pareigas, taip pat ir teisę pakeisti šio straipsnio 1 dalyje nurodytus likvidatorius.

Cited law (Lietuvos Respublikos biudžetinių įstaigų įstatymas), 15 straipsnis today:
15 straipsnis. Reikalavimai stebėtojų tarybos nariams
1. Stebėtojų tarybos nariu negali būti skiriamas biudžetinės įstaigos vadovas, jam, biudžetinės įstaigos savininko teises ir pareigas įgyvendinančios institucijos vadovui ar kitam stebėtojų tarybos nariui artimas asmuo – sutuoktinis, sugyventinis, partneris, kai partnerystė įregistruota įstatymų nustatyta tvarka, taip pat jų tėvai (įtėviai), vaikai (įvaikiai), broliai (įbroliai), seserys (įseserės), seneliai, vaikaičiai ir jų sutuoktiniai, sugyventiniai ar partneriai, kai partnerystė įregistruota įstatymų nustatyta tvarka.
2. Stebėtojų tarybos nariu, išskyrus biudžetinės įstaigos darbuotojų atstovus, gali būti tik toks asmuo, kuris atitinka visus šio įstatymo 10 straipsnio 3 dalyje nurodytus reikalavimus. Stebėtojų tarybos nariams, kurie yra biudžetinės įstaigos darbuotojų atstovai, nėra taikomas šio įstatymo 10 straipsnio 3 dalies 3 punkte nustatytas reikalavimas.
3. Kandidatas į stebėtojų tarybos narius ar stebėtojų tarybos narys yra laikomas nepriekaištingos reputacijos šio įstatymo tikslais, jeigu jis atitinka Valstybės tarnybos įstatyme nustatytus nepriekaištingos reputacijos reikalavimus įstaigų vadovams.
4. Kandidatas į nepriklausomus stebėtojų tarybos narius ir nepriklausomas stebėtojų tarybos narys turi atitikti šiuos nepriklausomumo reikalavimus:
1) ne trumpiau kaip vienus metus neturi būti biudžetinės įstaigos, į kurios stebėtojų tarybą pretenduoja, šios biudžetinės įstaigos savininko teises ir pareigas įgyvendinančios institucijos ar juridinio asmens, kurio dalyvio turtines ir neturtines teises ir pareigas įgyvendina biudžetinės įstaigos savininko teises ir pareigas įgyvendinanti institucija, vadovu, valstybės tarnautoju ar darbuotoju;
2) neturėti reikšmingų verslo ryšių su biudžetine įstaiga, į kurios stebėtojų tarybą pretenduoja, su biudžetinės įstaigos savininko teises ir pareigas įgyvendinančia institucija ar juridiniu asmeniu, kurio dalyvio turtines ir neturtines teises ir pareigas įgyvendina biudžetinės įstaigos savininko teises ir pareigas įgyvendinanti institucija, nei tiesiogiai, nei kaip turinčio tokių ryšių juridinio asmens dalyvis, kolegialaus organo narys ar vadovas. Turinčiu reikšmingų verslo ryšių laikomas fizinis ar juridinis asmuo, kuris yra prekių tiekėjas arba paslaugų teikėjas (įskaitant finansines, teisines, patariamąsias ir konsultacines paslaugas) ir kurio pajamos, gautos iš šiame punkte nurodytų juridinių asmenų per praėjusius finansinius metus, yra didesnės kaip 1 000 eurų, išskyrus atlygį už veiklą atliekant kolegialaus organo nario pareigas;
3) paskutinius 2 metus neturi būti audito įmonės, kuri atlieka ar atliko biudžetinės įstaigos, į kurios stebėtojų tarybą pretenduoja, šios biudžetinės įstaigos savininko teises ir pareigas įgyvendinančios institucijos ar juridinio asmens, kurio dalyvio turtines ir neturtines teises ir pareigas įgyvendina biudžetinės įstaigos savininko teises ir pareigas įgyvendinanti institucija, auditą, partneris, dalyvis, vadovas, kolegialaus organo narys arba darbuotojas.

### ac89a88c68df
Tool says: the cited place does not exist in the other law.
Details: „15 straipsnio 7 ir 8 dalyse“ → Lietuvos Respublikos biudžetinių įstaigų įstatymas 15 str. 7 d.
Reference: „15 straipsnio 7 ir 8 dalyse“ at 2 str. 2 d.

### 8b204d881953
Tool says: the cited place does not exist in the other law.
Details: „15 straipsnio 7 ir 8 dalyse“ → Lietuvos Respublikos biudžetinių įstaigų įstatymas 15 str. 8 d.
Reference: „15 straipsnio 7 ir 8 dalyse“ at 2 str. 2 d.

---

## Lietuvos Respublikos alkoholio kontrolės įstatymas
Citing article, long: the part in question whole, the rest shortened:
18 straipsnis. Mažmeninės prekybos alkoholiniais gėrimais tvarka
1. Lietuvos Respublikoje prekiauti leidžiama:
1) alkoholiniais gėrimais – stacionariosiose alkoholinių gėrimų parduotuvėse, stacionariųjų parduotuvių alkoholinių gėrimų skyriuose, stacionariosiose viešojo maitinimo v […]
2) gamyklų supilstytais į tarą natūralios fermentacijos sidru, alumi ir alaus mišiniais su nealkoholiniais gėrimais, kurių tūrinė etilo alkoholio koncentracija neviršija  […]
3) alumi, alaus mišiniais su nealkoholiniais gėrimais, natūralios fermentacijos midumi ir natūralios fermentacijos sidru, kurių tūrinė etilo alkoholio koncentracija nevir […]
4) Neteko galios nuo 2024-06-01
5) alkoholiniais gėrimais, kurių tūrinė etilo alkoholio koncentracija neviršija 15 procentų, – nestacionariosiose viešojo maitinimo vietose savivaldybės tarybos nustatyto […]
2. Neteko galios nuo 2007 m. rugpjūčio 1 d.
3. Lietuvos Respublikoje prekiauti alkoholiniais gėrimais draudžiama:
1) laisvės atėmimo, karinėse ir sukarintos tarnybos, policijos ir kitose statutinėse, sveikatos priežiūros, ugdymo įstaigose, šių įstaigų ir maldos namų teritorijose. Sav […]
2) mažmeninės prekybos vietose, kuriose vaikams ir paaugliams skirtų prekių dalis sudaro 30 arba daugiau procentų mažmeninės prekių apyvartos;
3) alkoholiniais gėrimais, kurių tūrinė etilo alkoholio koncentracija viršija 15 procentų, – parodose, mugėse ir masiniuose renginiuose, išskyrus parodas ir muges, rengia […]
4) iš prekybos automatų;
5) asmenims, jaunesniems kaip 18 metų;
>>> 6) nestacionariosiose mažmeninės prekybos ir viešojo maitinimo vietose. Šis draudimas netaikomas alkoholiniams gėrimams, parduodamiems tarptautinio susisiekimo traukiniuose, siaurojo geležinkelio traukiniuose ir laivuose, kuriuose yra atskirai įrengtos viešojo maitinimo vietos, orlaiviuose, vežančiuose keleivius tarptautiniais maršrutais, parodose ir mugėse, vykstančiose stacionariuose pastatuose, viešbučių kambariuose įrengtuose minibaruose, taip pat šio straipsnio [[1 dalies 2, 3, 4, 5 punktuose]] nurodytais atvejais;
7) mažmeninės prekybos, viešojo maitinimo vietose, įrengtose didmeninės prekybos įmonių ir importuotojų sandėliuose, kuriuose verčiamasi didmenine prekyba alkoholiniais g […]
8) mažmeninės prekybos vietose, kurios nėra visiškai izoliuotos nuo gyvenamųjų ar kitų patalpų, nesusijusių su prekių pardavimo organizavimu ar jų sandėliavimu;
9) sporto renginių metu. Šis draudimas netaikomas alkoholiniams gėrimams, kurių tūrinė etilo alkoholio koncentracija neviršija 8,5 procento;
10) kiekvienų metų rugsėjo 1 dieną. Šis draudimas netaikomas alkoholiniams gėrimams, parduodamiems viešojo maitinimo vietose, tarptautinio susisiekimo traukiniuose, laivu […]
11) pirmadieniais–šeštadieniais iki 10 valandos ir nuo 20 valandos, o sekmadieniais – iki 10 valandos ir nuo 15 valandos mažmeninės prekybos vietose (išskyrus savivaldybi […]
12) švenčių, masinių renginių, parodų, koncertų, teatro spektaklių, cirko ir kitų renginių, skirtų nepilnamečiams, metu;
13) pirmadieniais–šeštadieniais iki 10 valandos ir nuo 20 valandos, o sekmadieniais – iki 10 valandos ir nuo 15 valandos viešojo maitinimo vietose, turinčiose licencijas  […]
14) švenčių, parodų, koncertų, teatro spektaklių, cirko ir kitų masinių renginių, dėl kurių yra priimtas savivaldybės tarybos sprendimas, numatytas šio straipsnio 8 dalyj […]
15) paplūdimiuose, išskyrus alkoholinius gėrimus, kurių tūrinė etilo alkoholio koncentracija neviršija 15 procentų, – nestacionariosiose paplūdimiuose įrengtose viešojo m […]
4. Lietuvos Respublikoje draudžiama parduoti:
1) pilstomus alkoholinius gėrimus. Šis draudimas netaikomas alkoholiniams gėrimams, parduodamiems stacionariosiose viešojo maitinimo vietose, stacionariuose pastatuose re […]
2) alkoholinius gėrimus neblaiviems asmenims;
3) alkoholinius gėrimus asmenims, jaunesniems kaip 20 metų;
4) alaus, fermentuotų gėrimų, alkoholinių kokteilių grupėms priklausančius alkoholinius gėrimus, kurių tūrinė etilo alkoholio koncentracija yra didesnė kaip 6 procentai,  […]
5) alaus, fermentuotų gėrimų, alkoholinių kokteilių grupėms priklausančius alkoholinius gėrimus, kurių tūrinė etilo alkoholio koncentracija yra ne didesnė kaip 6 procenta […]
6) alkoholinius gėrimus, kurių tūrinė etilo alkoholio koncentracija yra didesnė kaip 22 procentai, gamyklų supilstytus į stiklines, taures ir kitą gėrimams tiesiogiai var […]
5. Alkoholinių gėrimų pardavėjai turi teisę iš visų alkoholinius gėrimus perkančių asmenų reikalauti pateikti asmens tapatybę liudijantį dokumentą, o kai yra abejonių, ka […]
6. Alkoholinių gėrimų pirkėjai turi teisę pardavimo vietoje gauti išsamią, teisingą, tikslią ir aiškią informaciją apie perkamą prekę.
7. Neteko galios nuo 2015-11-01
8. Savivaldybių tarybos turi teisę riboti ar uždrausti prekybą alkoholiniais gėrimais švenčių, parodų, koncertų, teatro spektaklių, cirko ir kitų masinių renginių metu.
9. Savivaldybių tarybos, siekdamos užtikrinti viešąją tvarką ir visuomenės saugumą ir įvertinusios prekybos alkoholiniais gėrimais vietą, gyventojų, bendrijų, bendruomeni […]
KETVIRTASIS SKIRSNIS
REIKALAVIMAI ASMENIMS, SIEKIANTIEMS GAUTI LICENCIJĄ, LEIDIMŲ RŪŠYS IR JŲ IŠDAVIMO TVARKA, REIKALAVIMAI ASMENIMS, SIEKIANTIEMS GAUTI LEIDIMĄ, ATSISAKYMAS IŠDUOTI LICENCIJĄ […]

Cited place: in the same article, shown above.

### 080f9f57457f
Tool says: the cited place of the same law has been repealed.
Details: „1 dalies 2, 3, 4, 5 punktuose“ → Lietuvos Respublikos alkoholio kontrolės įstatymas 18 str. 1 d. 4 p.
Reference: „1 dalies 2, 3, 4, 5 punktuose“ at 18 str. 3 d. 6 p.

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

### x0d98c714cba
Tool says: the same word twice.
Details: pasikartojantis žodis ar neįmanoma data | word: asmens

---

## Lietuvos Respublikos muitinės įstatymas
Citing article, whole:
20 straipsnis. Muitinės pareigūnų, turinčių įgaliojimus vykdyti kriminalinę žvalgybą ir (arba) atlikti ikiteisminį tyrimą, teisės ir pareigos
1. Muitinės pareigūnas, turintis įgaliojimus vykdyti kriminalinę žvalgybą ir (arba) atlikti ikiteisminį tyrimą, įtardamas, kad yra daroma ar padaryta nusikalstama veika, be kitų muitinės pareigūnui suteiktų teisių, turi teisę:
1) asmenis persekioti, sulaikyti, pristatyti į muitinės ar kitų teisėsaugos institucijų patalpas jų asmens tapatybei nustatyti, protokolams, aktams ar kitiems dokumentams surašyti ar jų turimiems daiktams apžiūrėti;
2) nekliudomas įeiti į visų nuosavybės formų ir rūšių įmonių, įstaigų, organizacijų patalpas jų darbo metu, o ne darbo metu – su tos įmonės, įstaigos ar organizacijos administracijos atstovu, savininku arba jo atstovu, atidaryti šias patalpas, taip pat transporto priemones ir į jas patekti;
3) reikalauti pateikti muitiniam tikrinimui dokumentus, kompiuterinių duomenų laikmenas arba prekes, daryti dokumentų nuorašus, kopijuoti kompiuterinius duomenis, antspauduoti ar plombuoti prekių, dokumentų, kompiuterinių duomenų laikmenų, vertybinių popierių ir pinigų saugojimo vietas;
4) įtardamas, kad asmuo savo vidaus organuose gabena draudžiamų arba ribojamų platinti medžiagų, skirti medicininį tikrinimą šiam faktui nustatyti;
5) sulaikyti ir tikrinti asmenis, prekes, dokumentus, sulaikyti ir tikrinti transporto priemones bet kurioje Lietuvos Respublikos teritorijos vietoje, taip pat už jos ribų, kai tai numatyta muitinės įgyvendinamuose Europos Sąjungos teisės aktuose arba Lietuvos Respublikos tarptautinėse sutartyse;
6) laikinai apriboti asmenų teisę patekti į tam tikrą teritoriją, patalpą ar transporto priemonę, sustabdyti vykdomus darbus, jeigu tai trukdo atlikti tiesiogines muitinės pareigūno funkcijas;
7) jeigu yra būtina muitinės uždaviniams įgyvendinti, laikydamasis Lietuvos Respublikos baudžiamojo proceso kodekse ir Lietuvos Respublikos kriminalinės žvalgybos įstatyme nustatytos tvarkos pagal savo kompetenciją vykdyti kriminalinę žvalgybą ir (arba) atlikti ikiteisminį tyrimą;
8) vykdamas į nusikalstamos veikos padarymo vietą, persekiodamas įtariamą nusikalstamą veiką padariusį asmenį, veždamas asmenį, kuriam būtina skubi medicinos pagalba, į gydymo įstaigą, nekliudomas naudotis visiems asmenims, išskyrus užsienio valstybių diplomatines arba konsulines atstovybes, priklausančiomis visų rūšių transporto arba ryšių priemonėmis;
9) nustatydamas asmenis, susijusius su neteisėtu prekių, kurioms taikomi draudimai arba apribojimai, gabenimu, laikymu ar naudojimu, taikyti kontroliuojamąjį gabenimą Lietuvos Respublikos kriminalinės žvalgybos įstatyme nustatyta tokio gabenimo tvarka;
10) naudotis kitomis Lietuvos Respublikos baudžiamojo proceso kodekse, Lietuvos Respublikos kriminalinės žvalgybos įstatyme ir kituose Lietuvos Respublikos įstatymuose nustatytomis teisėmis.
>>> 2. Muitinės pareigūnas, turintis įgaliojimus vykdyti kriminalinę žvalgybą ir (arba) atlikti ikiteisminį tyrimą, tirdamas nusikalstamas veikas, be pareigų, išvardytų šio įstatymo [[19 straipsnio 1 ir 3 dalyse]], taip pat privalo vykdyti kitas pareigas, numatytas Lietuvos Respublikos baudžiamojo proceso kodekse, Lietuvos Respublikos kriminalinės žvalgybos įstatyme ir kituose Lietuvos Respublikos įstatymuose.
V SKYRIUS
MUITINĖS PAREIGŪNŲ TEISINĖ APSAUGA

Cited law (Lietuvos Respublikos muitinės įstatymas), 19 straipsnis today:
19 straipsnis. Muitinės pareigūnų įgaliojimai
1. Muitinės pareigūnai, atlikdami tarnybines pareigas, privalo:
1) vykdyti muitinės įgyvendinamų teisės aktų reikalavimus;
2) dirbdami su muitinės informacinėmis sistemomis, teisės aktų nustatyta tvarka tvarkyti, analizuoti, priimti ir perduoti į muitinės informacines sistemas įkeliamus ir jose sukauptus duomenis (informaciją), užtikrinti jų apsaugą ir autentiškumą;
3) turėti tarnybinį pažymėjimą ir (arba) tarnybos ženklą;
4) asmens, kurio prekės, transporto priemonė ar veikla tikrinami arba kuriam duoti muitinės pareigūno nurodymai, prašymu prisistatyti, parodyti savo tarnybinį pažymėjimą ir (arba) tarnybos ženklą;
5) laikytis Muitinės pareigūnų etikos kodekso reikalavimų;
6) atlikti kitas muitinės pareigūno tarnybines pareigas, nustatytas muitinės įgyvendinamuose teisės aktuose;
7) gavęs pranešimą arba pareiškimą apie rengiamą ar daromą teisės aktų pažeidimą arba pats tiesiogiai jį atskleidęs ar būdamas teisės aktų pažeidimo liudytoju, imtis neatidėliotinų priemonių rengiamam ar daromam teisės aktų pažeidimui užkardyti, įvykio vietai, dokumentams ir kitiems įrodymams apsaugoti, įvykio liudytojams nustatyti arba pranešti apie įvykį kitoms kompetentingoms institucijoms;
8) užtikrinti sulaikytų asmenų teises ir teisėtus interesus, suteikti neatidėliotiną medicinos ar kitą būtiną pagalbą nukentėjusiems nuo teisės aktų pažeidimų asmenims ir asmenims, kurių būklė yra bejėgiška;
9) Lietuvos Respublikos teisės aktų nustatyta tvarka imtis priemonių teisės aktų pažeidimų priežastims ir sąlygoms šalinti.
2. Muitinės pareigūnas turi teisę Lietuvos Respublikos teisės aktų nustatytais atvejais ir tvarka duoti asmenims privalomus vykdyti nurodymus ir:
1) reikalauti iš asmenų deklaruoti ir (arba) pateikti muitiniam tikrinimui į Sąjungos muitų teritoriją įvežamas, iš jos išvežamas arba tranzitu vežamas, taip pat šioje teritorijoje laikomas ir naudojamas muitinės prižiūrimas prekes, su jų gabenimu, laikymu ir naudojimu susijusius dokumentus ir kitą muitiniam tikrinimui reikalingą informaciją bei paaiškinimus;
2) stabdyti, apžiūrėti ir tikrinti transporto priemones, gabenamas prekes bei su jų gabenimu susijusius dokumentus ir jas gabenančius asmenis, jeigu sprendžiant pagal teisės aktuose nustatytus rizikos požymius yra pagrindas manyti, kad gabenamoms prekėms taikomos ar taikytinos muitinės priežiūros priemonės;
3) tikrindamas transporto priemones ir (arba) gabenamas prekes, teisės aktų nustatytais atvejais ir tvarka naudoti technines ir kitas priemones;
4) imti gabenamų, tikrinamų asmenų patalpose arba kitose saugojimo vietose laikomų ir naudojamų prekių pavyzdžius (mėginius);
5) reikalauti, kad prekes gabenantys, perkraunantys, laikantys arba naudojantys asmenys sudarytų muitinei tinkamas sąlygas prekėms ir transporto priemonėms patikrinti;
6) sulaikyti asmenis, gabenamas prekes, su jų gabenimu susijusius dokumentus ir jas gabenančias transporto priemones visoje Lietuvos Respublikos teritorijoje;
7) atlikti asmens apžiūrą;
8) atlikti Lietuvos Respublikos teritorijoje savo veiklą vykdančių asmenų ūkinės komercinės veiklos, jos apskaitos, finansinių ataskaitų rinkinių, susijusių su muitinės įgyvendinamų teisės aktų taikymu, tikrinimus, susipažinti su buhalterinės apskaitos, prekių gabenimo, įsigijimo ir (arba) kitais dokumentais, kompiuterinių duomenų laikmenomis, patikrinimų, revizijų medžiaga ir juos paimti, daryti šių dokumentų nuorašus, kopijuoti kompiuterinius duomenis, antspauduoti ir plombuoti prekių vietas;
9) atlikdamas asmenų ūkinės komercinės veiklos ir prekių, kurioms taikomos arba taikytinos muitinės priežiūros priemonės, tikrinimus, netrukdomai įeiti į tikrinamų arba prekes laikančių ar naudojančių asmenų administracines, gamybines ir kitas (tarp jų ir asmenų užplombuotas) patalpas ir teritorijas, naudojamas ūkinei komercinei veiklai;
10) gauti iš tikrinamų asmenų žodinius ir rašytinius paaiškinimus, pažymas, dokumentus arba jų kopijas, kompiuterinius duomenis ir kitą informaciją;
11) prašyti ir gauti muitinės uždaviniams vykdyti būtiną informaciją ir pagalbą;
12) atlikdamas tarnybines pareigas, patekti į Lietuvos Respublikos pasienio kontrolės punktų teritoriją;
13) muitinės įgyvendinamų teisės aktų pažeidimo atvejais atidaryti patalpas, naudojamas ūkinei komercinei veiklai, ar transporto priemones ir į jas patekti;
14) atlikti prekių kontrolinius matavimus, inventorizacijas, asmenų ūkinės komercinės veiklos tikrinimo metu tikrinti jų patalpose laikomas ir naudojamas prekes ir transporto priemones;
15) asmenų ūkinės komercinės veiklos tikrinimo ar inventorizacijos metu prekių identifikavimo priemonėmis (muitinės plombomis ir kitomis prekių identifikavimo priemonėmis) žymėti dokumentų, pinigų, vertybinių popierių, prekių saugojimo vietas (patalpas, specialias saugyklas ir pan.), įrangą ir matavimo prietaisus;
16) tikrinti asmenų, prekiaujančių su kitomis Europos Sąjungos valstybėmis narėmis, muitinei teikiamų statistinių duomenų kokybę;
17) naudoti specialius šviesos ir (arba) garso signalus;
18) Muitinės departamento generalinio direktoriaus nustatyta tvarka atsisakyti vykdyti neteisėtus tiesioginio vadovo arba kito aukštesnio pagal pavaldumą asmens nurodymus;
19) teisės aktų nustatytais atvejais ir tvarka naudotis kitomis muitinės pareigūnams suteiktomis teisėmis ir įgaliojimais.

### f111a7524e3e
Tool says: the cited place does not exist in the same law.
Details: „19 straipsnio 1 ir 3 dalyse“ → Lietuvos Respublikos muitinės įstatymas 19 str. 3 d.
Reference: „19 straipsnio 1 ir 3 dalyse“ at 20 str. 2 d.

---

## Lietuvos banko valdyba 2008-01-24 nutarimas Nr. 7: Dėl Minimalių banko strateginio veiklos plano sudarymo reikalavimų patvirtinimo
Citing article, whole:
>>> 2.2. Lietuvos banko valdybos 2004 m. sausio 29 d. nutarimą Nr. 4 „Dėl Lietuvos banko valdybos

### x6eedf3f48a2
Tool says: the date of a cited EU act differs from other citations.
Details: cituojamo akto data ar numeris nesutampa | cited: 2004-01-29, key: ['LT', 'nutarim', '4', 2004], issuer: lietuvos banko valdybos, dates: {'2004-01-29': 1, '2004-02-12': 1}

---

## LIETUVOS RESPUBLIKOS KONCESIJŲ ĮSTATYMO NR. I-1510 PAKEITIMO ĮSTATYMAS
Citing article, whole:
15 straipsnis. 30 straipsnio pakeitimas
Pakeisti 30 straipsnį ir jį išdėstyti taip:
„30 straipsnis. Koncesijos skelbimų, skelbimų apie koncesijos suteikimą ir skelbimų dėl koncesijos pakeitimo rengimas ir skelbimas
>>> 1. Informacija, kuri turi būti nurodyta šio įstatymo 29 straipsnio 1 dalyje nurodytuose skelbimuose, skelbimų standartinės formos, klaidų ištaisymo formos ir skelbimų reikalavimai nustatyti 2019 m. rugsėjo 11 d. Komisijos įgyvendinimo reglamente (ES) 2019/1780, kuriuo nustatomos standartinės formos, naudojamos skelbiant su viešaisiais pirkimais susijusius pranešimus, ir panaikinamas Įgyvendinimo reglamentas (EB) Nr. 2015/1986 (e. formos).
2. Sudarant tarptautinės koncesijos sutartį, koncesijos skelbimai, skelbimai apie koncesijos suteikimą ir skelbimai dėl koncesijos pakeitimo skelbiami per Europos Sąjungos leidinių biurą ir Centrinėje viešųjų pirkimų informacinėje sistemoje.
3. Sudarant supaprastintos koncesijos sutartį, koncesijos skelbimai, skelbimai apie koncesijos suteikimą ir skelbimai dėl koncesijos pakeitimo skelbiami Centrinėje viešųjų pirkimų informacinėje sistemoje.
4. Koncesijos skelbimai, skelbimai apie koncesijos suteikimą ir skelbimai dėl koncesijos pakeitimo rengiami ir teikiami elektroninėmis priemonėmis Viešųjų pirkimų tarnybos nustatyta tvarka. Visus skelbimus, kurie skelbiami Europos Sąjungos leidinių biuro ir Centrinėje viešųjų pirkimų informacinėje sistemoje, suteikiančioji institucija pateikia Viešųjų pirkimų tarnybai.
5. Viešųjų pirkimų tarnyba, gavusi suteikiančiosios institucijos pateiktus skelbimus, privalo:
1) kai sudaroma tarptautinės koncesijos sutartis, – per 3 darbo dienas nuo jų gavimo dienos Europos Komisijos nustatytu formatu išsiųsti Europos Sąjungos leidinių biurui ir po 48 valandų nuo patvirtinimo apie skelbimo gavimą Europos Sąjungos leidinių biure paskelbti juos Centrinėje viešųjų pirkimų informacinėje sistemoje. Skelbimo paskelbimo data yra laikoma Europos Sąjungos leidinių biuro suteikiančiajai institucijai atsiųstoje informacijoje nurodyta paskelbimo data;
2) kai sudaroma supaprastintos koncesijos sutartis, – per 3 darbo dienas nuo jų gavimo dienos paskelbti Centrinėje viešųjų pirkimų informacinėje sistemoje. Skelbimo paskelbimo data yra laikoma jo paskelbimo Centrinėje viešųjų pirkimų informacinėje sistemoje data.
6. Koncesijos skelbimai, skelbimai apie koncesijos suteikimą ir skelbimai dėl koncesijos pakeitimo turi būti skelbiami lietuvių kalba. Papildomai jie gali būti skelbiami ir kitomis suteikiančiosios institucijos pasirinktomis oficialiosiomis Europos Sąjungos institucijų kalbomis. Autentišku skelbimo tekstu laikomas tik suteikiančiosios institucijos parengtas skelbimų tekstas.
7. Koncesijų skelbimai, skelbimai apie koncesijos suteikimą ir skelbimai dėl koncesijos pakeitimo papildomai gali būti skelbiami suteikiančiosios institucijos interneto svetainėje, kitur internete ir (ar) leidiniuose. Kita su koncesijomis susijusi informacija, įskaitant informaciją apie galiojančius kvietimus teikti paraiškas ir pasiūlymus, planuojamas koncesijas, sudarytas koncesijos sutartis ir kitą bendrojo pobūdžio informaciją, papildomai gali būti skelbiama suteikiančiosios institucijos interneto svetainėje.
8. Kai sudaroma tarptautinės koncesijos sutartis, skelbiant koncesijų skelbimus, skelbimus apie koncesijos suteikimą ir skelbimus dėl koncesijos pakeitimo Centrinėje viešųjų pirkimų informacinėje sistemoje, suteikiančiosios institucijos interneto svetainėje, kitur internete ir (ar) leidiniuose, turi būti laikomasi šių reikalavimų:
1) prieš tai juos turi paskelbti Europos Sąjungos leidinių biuras;
2) juose turi būti nurodyta skelbimo išsiuntimo Europos Sąjungos leidinių biurui data;
3) to paties skelbimo turinys visur turi būti tapatus.
9. Sudarant supaprastintos koncesijos sutartį, koncesijos skelbimai, skelbimai apie koncesijos suteikimą ir skelbimai dėl koncesijos pakeitimo prieš skelbiant suteikiančiosios institucijos interneto svetainėje, kitur internete ir (ar) leidiniuose turi būti paskelbti Centrinėje viešųjų pirkimų informacinėje sistemoje ir to paties skelbimo turinys visur turi būti tapatus.“

### x8fa8d8c75e4
Tool says: the date of a cited EU act differs from other citations.
Details: cituojamo akto data ar numeris nesutampa | cited: 2019-09-11, key: ['EU', 'reglament', '2019/1780'], issuer: ir skelbimų reikalavimai nustatyti, dates: {'2019-09-23': 5, '2019-09-11': 2}

---

## Lietuvos Respublikos finansinio tvarumo įstatymas
Citing article, whole:
62 straipsnis. Įsigyjantysis asmuo ir jam keliami reikalavimai
1. Įsigyjantysis asmuo turi turėti teisės aktuose nurodytą veiklos licenciją, kad galėtų užsiimti verslu, įsigyjamu taikant verslo perleidimo priemonę. Jeigu įsigyjantysis asmuo, prieš įsigydamas perleidžiamą verslą, tokios licencijos neturi, jis turi pateikti priežiūros institucijai paraišką reikiamai veiklos licencijai gauti, o priežiūros institucija privalo tokią paraišką kartu su įsigyjančiojo asmens vertinimu svarstyti skubos tvarka, vadovaudamasi šio straipsnio nuostatomis.
>>> 2. Jeigu, perleidus pertvarkomo subjekto nuosavybės priemones, kvalifikuotoji tokio subjekto įstatinio kapitalo ir (arba) balsavimo teisių dalis būtų įsigyjama arba didinama taip, kaip nurodyta Bankų įstatymo 24 straipsnio 1 dalyje arba Finansinių priemonių rinkų įstatymo 10 straipsnio 1 dalyje ir dėl to įsigyjantysis asmuo turėtų gauti minėtuose įstatymuose nustatytą priežiūros institucijos sprendimą neprieštarauti siūlomam įsigijimui, priežiūros institucija turi per trumpesnius negu Bankų įstatymo 25 straipsnyje ir Finansinių priemonių rinkų įstatymo [[10 straipsnyje]] nustatytus terminus atlikti įsigyjančiojo asmens vertinimą, kad verslo perleidimo priemonė būtų taikoma kuo skubiau ir nebūtų užkertamas kelias tam, kad įgyvendinant pertvarkymo priemones būtų pasiekti pertvarkymo tikslai.
3. Priežiūros institucijai neužbaigus įsigyjančiojo asmens vertinimo iki nuosavybės priemonių perdavimo dienos, kaip tai nurodyta šio straipsnio 2 dalyje, taikant verslo perleidimo priemonę laikomasi šių reikalavimų:
1) pertvarkomo subjekto nuosavybės priemonių perdavimas įsigyjančiajam asmeniui laikomas įvykusiu nuo perdavimo momento;
2) įsigyjančiojo asmens vertinimo laikotarpiu ir šio straipsnio 5 dalies 2 punkte numatytu turto pardavimo laikotarpiu įsigyjančiojo asmens balsavimo teisės, kylančios iš perleidžiamų pertvarkomo subjekto nuosavybės priemonių, sustabdomos ir šios balsavimo teisės suteikiamos pertvarkymo institucijai. Pertvarkymo institucija neturi pareigos naudotis tokiomis balsavimo teisėmis. Pertvarkymo institucija neatsako už teisės naudotis suteiktomis balsavimo teisėmis įgyvendinimą ar tokios teisės nepanaudojimą;
3) įsigyjančiojo asmens vertinimo laikotarpiu ir šio straipsnio 5 dalies 2 punkte numatytu turto pardavimo laikotarpiu Lietuvos Respublikos įstatymuose numatytos baudos ir kitos poveikio priemonės už kvalifikuotosios įstatinio kapitalo ir (arba) balsavimo teisių dalies įsigijimo ar perleidimo reikalavimų pažeidimus netaikomos;
4) užbaigusi įsigyjančiojo asmens vertinimą, priežiūros institucija nedelsdama raštu praneša pertvarkymo institucijai ir įsigyjančiajam asmeniui apie sprendimą prieštarauti arba neprieštarauti nuosavybės priemonių perdavimui įsigyjančiajam asmeniui.
4. Priežiūros institucijai priėmus sprendimą neprieštarauti nuosavybės priemonių perdavimui įsigyjančiajam asmeniui pagal šio straipsnio 3 dalies 4 punktą, visos su perleistomis nuosavybės priemonėmis susijusios balsavimo teisės iš karto be apribojimų suteikiamos įsigyjančiajam asmeniui, kai pertvarkymo institucija ir įsigyjantysis asmuo gauna priežiūros institucijos pranešimą dėl neprieštaravimo.
5. Priežiūros institucijai priėmus sprendimą prieštarauti nuosavybės priemonių perdavimui įsigyjančiajam asmeniui pagal šio straipsnio 3 dalies 4 punktą, taikomi šie reikalavimai:
1) balsavimo teisės toliau lieka pertvarkymo institucijai, kaip numatyta šio straipsnio 3 dalies 2 punkte;
2) pertvarkymo institucija turi teisę reikalauti, kad įsigyjantysis asmuo parduotų nuosavybės priemones, kurios jam buvo perleistos taikant verslo perleidimo priemonę, ir nustatyti jų pardavimo terminą, atsižvelgdama į vyraujančias rinkos sąlygas;
3) įsigyjančiajam asmeniui nepardavus nuosavybės priemonių laikantis šios dalies 2 punkte nurodytų reikalavimų, priežiūros institucija, gavusi pertvarkymo institucijos pranešimą dėl neprieštaravimo, gali įsigyjančiajam asmeniui taikyti Lietuvos Respublikos įstatymuose numatytas poveikio priemones.

Cited law (Lietuvos Respublikos finansinių priemonių rinkų įstatymas), 10 straipsnis today:
10 straipsnis. Informavimo apie šaukiamą finansų maklerio įmonės neeilinį visuotinį akcininkų susirinkimą ypatumai
1. Finansų maklerio įmonės, kuriai taikomas šio įstatymo 14 straipsnio 2 dalyje nurodytas reikalavimas, visuotinis akcininkų susirinkimas ne mažesne kaip 2/3 visų susirinkime dalyvaujančių akcininkų akcijų suteikiamų balsų dauguma gali nuspręsti, kad, jeigu pagal šio įstatymo 104^ straipsnį yra paskiriamas laikinasis administratorius arba, priežiūros institucijos vertinimu, yra tenkinamos šio įstatymo 102 straipsnio 7 dalyje nurodytos sąlygos ir būtina padidinti įstatinį kapitalą, siekiant išvengti Finansinio tvarumo įstatymo 42 straipsnyje nustatytų pertvarkymo sąlygų, apie šaukiamą neeilinį visuotinį akcininkų susirinkimą dėl įstatinio kapitalo didinimo būtų pranešama per trumpesnį laikotarpį, negu nustatyta Akcinių bendrovių įstatymo 26 straipsnio 4, 5 ir 6 dalyse ar 26^1 straipsnio 3, 4 ir 5 dalyse, arba priimti sprendimą dėl įstatų keitimo, numatant tokio trumpesnio pranešimo laikotarpio galimybę. Pranešimas apie šaukiamą neeilinį visuotinį akcininkų susirinkimą bet kokiu atveju turi būti paskelbtas likus ne mažiau kaip 10 dienų iki susirinkimo.
2. Šio straipsnio 1 dalyje nurodytu atveju sutrumpintais terminais šaukiant visuotinį akcininkų susirinkimą netaikoma: Akcinių bendrovių įstatymo 21 straipsnio 1 dalies nuostatos dėl visuotinio akcininkų susirinkimo apskaitos dienos; Akcinių bendrovių įstatymo 25 straipsnio 3 dalyje nustatytas terminas pateikti siūlymą papildyti visuotinio akcininkų susirinkimo darbotvarkę ir 5 dalyje nustatyta pareiga ne vėliau kaip likus 10 dienų iki visuotinio akcininkų susirinkimo pranešti akcininkams apie visuotinio akcininkų susirinkimo darbotvarkės papildymus; Akcinių bendrovių įstatymo 26 straipsnio 7 dalyje nustatytas reikalavimas gauti visų akcininkų rašytinį sutikimą norint sušaukti visuotinį akcininkų susirinkimą nesilaikant Akcinių bendrovių įstatymo 26 straipsnio 4, 5 ir 6 dalyse nustatytų terminų.

OLDER EDITION (2015-12-03) of the cited article:
10 straipsnis. Finansų maklerio įmonės akcijų įsigijimas ir perleidimas
1. Fizinis ar juridinis asmuo arba kartu veikiantys asmenys, nusprendę tiesiogiai ar netiesiogiai įsigyti arba tiesiogiai ar netiesiogiai padidinti turimą finansų makleri […]
2. Nustatant, ar tenkinami finansų maklerio įmonės akcijų paketui pagal šį straipsnį taikomi kriterijai, neatsižvelgiama į balsavimo teises ar akcijas, kurias finansų mak […]
3. Įsigyjantis asmuo privalo pateikti priežiūros institucijai rašytinį pranešimą apie siūlomą įsigijimą, nurodydamas ketinamo įsigyti finansų maklerio įmonės akcijų paket […]
4. Asmuo, nusprendęs tiesiogiai ar netiesiogiai perleisti arba sumažinti jam priklausantį finansų maklerio įmonės akcijų paketą, jeigu dėl planuojamo įmonės akcijų neteki […]
5. Priežiūros institucija nustato kartu su pranešimu apie siūlomą įsigijimą pateikiamų dokumentų ir duomenų, būtinų įsigyjančio asmens ir siūlomo įsigijimo vertinimui atl […]
6. Priežiūros institucija, gavusi pranešimą apie siūlomą įsigijimą, taip pat vėliau gavusi šio straipsnio 8 dalyje nurodytus dokumentus ir duomenis, nedelsdama, ne vėliau […]
7. Priežiūros institucija ne vėliau kaip per 60 darbo dienų nuo rašytinio patvirtinimo, kad gauti pranešimas ir visi dokumentai bei duomenys, nurodyti šio straipsnio 5 da […]
8. Vertinimo laikotarpiu priežiūros institucija prireikus, ne vėliau kaip penkiasdešimtą vertinimo laikotarpio darbo dieną, gali prašyti papildomų vertinimui užbaigti rei […]
9. Šio straipsnio 8 dalyje nurodytą vertinimo laikotarpio trukmės skaičiavimo sustabdymą priežiūros institucija gali pratęsti ne ilgiau kaip 30 darbo dienų tokiu atveju,  […]
10. Nagrinėdama šio straipsnio 3 dalyje nurodytą pranešimą apie siūlomą įsigijimą ir dokumentus bei duomenis, būtinus įsigyjančio asmens ir siūlomo įsigijimo vertinimui a […]
1) įsigyjančio asmens nepriekaištingą reputaciją;
2) asmens, kuris po siūlomo įsigijimo bus finansų maklerio įmonės vadovas, nepriekaištingą reputaciją ir patirtį. Vertindama asmens, kuris po siūlomo įsigijimo bus finans […]
3) įsigyjančio asmens finansinį patikimumą, ypač pagal finansų maklerio įmonės, kurios akcijų paketą siūloma įsigyti ar padidinti, vykdomos ar numatomos vykdyti veiklos r […]
4) ar finansų maklerio įmonė galės nuolat laikytis riziką ribojančių reikalavimų, ar grupės, kurios dalimi finansų maklerio įmonė taps po siūlomo įsigijimo, struktūra sud […]
5) ar yra pagrindas įtarti, kad, siekiant įgyvendinti siūlomą įsigijimą, vykdoma ar įvykdyta arba buvo bandyta įvykdyti pinigų plovimo ar teroristų finansavimo veikla, ka […]
11. Priežiūros institucija neturi teisės nustatyti jokių išankstinių sąlygų dėl privalomo įsigyti finansų maklerio įmonės akcijų paketo dydžio ir nenagrinėja siūlomo įsig […]
12. Priežiūros institucija turi teisę prieštarauti siūlomam įsigijimui tik remdamasi šio straipsnio 10 dalyje nurodytais kriterijais arba tuo atveju, jeigu įsigyjantis as […]
13. Priežiūros institucija, prieš priimdama sprendimą dėl siūlomo įsigijimo, konsultuojasi su kitų valstybių narių priežiūros institucijomis, jeigu įsigyjantis asmuo yra  […]
14. Priežiūros institucija, konsultuodamasi pagal šio straipsnio 13 dalį, kitų priežiūros institucijų prašo pateikti visą įsigyjančio asmens tinkamumui ir siūlomo įsigiji […]
15. Jeigu priežiūros institucija per šio straipsnio 7 dalyje nurodytą vertinimo laikotarpį nepriima sprendimo prieštarauti siūlomam įsigijimui, laikoma, kad priežiūros in […]
16. Jeigu priežiūros institucija priima sprendimą neprieštarauti siūlomam įsigijimui, ji gali nustatyti ir prireikus pratęsti asmens ketinimo įsigyti arba padidinti finan […]
17. Jeigu baigusi vertinimą priežiūros institucija priima sprendimą prieštarauti siūlomam įsigijimui, ji per 2 darbo dienas nuo sprendimo priėmimo ir neviršydama vertinim […]
18. Priežiūros institucijos sprendime dėl siūlomo įsigijimo nurodomos visos po konsultacijų pagal šio straipsnio 13 ir 14 dalis gautos kitų priežiūros institucijų nuomonė […]
19. Jeigu priežiūros institucija gauna daugiau negu vieną pranešimą apie siūlomą įsigijimą toje pačioje finansų maklerio įmonėje, visi pranešimai nagrinėjami tokia pačia  […]
20. Jeigu finansų maklerio įmonei tampa žinoma apie jos akcijų įgijimą ar netekimą, dėl kurio įmonės akcininkų turimi akcijų paketai peržengia šio straipsnio 1 dalyje nus […]
21. Finansų maklerio įmonė privalo ne rečiau kaip kartą per metus pateikti priežiūros institucijai pranešimą, kuriame nurodomi įmonės akcininkai, valdantys įmonės akcijų  […]
22. Jeigu asmenų, nurodytų šio straipsnio 1 dalyje, daroma įtaka kelia grėsmę patikimam ir skaidriam finansų maklerio įmonės valdymui, priežiūros institucija privalo imti […]
23. Asmens, įsigijusio finansų maklerio įmonės akcijų paketą arba padidinusio akcijų paketą peržengiant šiame straipsnyje numatytas ribas negavus priežiūros institucijos  […]

Cited law (where the old text stands now), 11 straipsnis today:
11 straipsnis. Finansų maklerio įmonės akcijų įsigijimas ir perleidimas
1. Įsigyjantysis asmuo turi gauti priežiūros institucijos sprendimą neprieštarauti siūlomajam įsigijimui. Tokio reikalavimo nesilaikymas nepadaro sandorio negaliojančio,  […]
2. Nustatant, ar tenkinami finansų maklerio įmonės kvalifikuotajai įstatinio kapitalo ir (arba) balsavimo teisių daliai pagal šį straipsnį taikomi kriterijai, neatsižvelg […]
3. Įsigyjantysis asmuo privalo pateikti priežiūros institucijai rašytinį pranešimą apie siūlomąjį įsigijimą, nurodydamas ketinamo įsigyti finansų maklerio įmonės kvalifik […]
4. Asmuo, nusprendęs tiesiogiai ar netiesiogiai perleisti arba sumažinti jam priklausančią finansų maklerio įmonės kvalifikuotąją įstatinio kapitalo ir (arba) balsavimo t […]
5. Priežiūros institucija nustato kartu su pranešimu apie siūlomąjį įsigijimą pateikiamų dokumentų ir duomenų, būtinų įsigyjančiojo asmens ir siūlomojo įsigijimo vertinim […]
6. Priežiūros institucija, gavusi pranešimą apie siūlomąjį įsigijimą, taip pat vėliau gavusi šio straipsnio 8 dalyje nurodytus dokumentus ir duomenis, nedelsdama, bet ne  […]
7. Priežiūros institucija ne vėliau kaip per 60 darbo dienų nuo rašytinio patvirtinimo, kad gauti pranešimas ir visi dokumentai bei duomenys, nurodyti šio straipsnio 5 da […]
8. Vertinimo laikotarpiu priežiūros institucija prireikus, bet ne vėliau kaip penkiasdešimtą vertinimo laikotarpio darbo dieną, gali prašyti papildomų vertinimui užbaigti […]
9. Šio straipsnio 8 dalyje nurodytą vertinimo laikotarpio trukmės skaičiavimo sustabdymą priežiūros institucija gali pratęsti ne ilgiau kaip 30 darbo dienų tuo atveju, ka […]
10. Nagrinėdama šio straipsnio 3 dalyje nurodytą pranešimą apie siūlomąjį įsigijimą ir dokumentus bei duomenis, būtinus įsigyjančiojo asmens ir siūlomojo įsigijimo vertin […]
1) įsigyjančiojo asmens nepriekaištingą reputaciją;
2) asmens, kuris įvykus siūlomajam įsigijimui bus finansų maklerio įmonės vadovas, nepriekaištingą reputaciją ir patirtį. Tai vertindama priežiūros institucija vadovaujas […]
3) įsigyjančiojo asmens finansinį patikimumą, visais atvejais vertindama ir finansų maklerio įmonės, kurios kvalifikuotąją įstatinio kapitalo ir (arba) balsavimo teisių d […]
4) ar finansų maklerio įmonė galės nuolat laikytis riziką ribojančių reikalavimų, ar grupės, kurios dalimi finansų maklerio įmonė taps įvykus siūlomajam įsigijimui, struk […]
5) ar yra pagrindas įtarti, kad, siekiant įgyvendinti siūlomąjį įsigijimą, vykdoma ar įvykdyta arba buvo bandyta įvykdyti pinigų plovimo ar teroristų finansavimo veikla,  […]
11. Priežiūros institucija neturi teisės nustatyti jokių išankstinių sąlygų dėl privalomo įsigyti finansų maklerio įmonės kvalifikuotosios įstatinio kapitalo ir (arba) ba […]
12. Priežiūros institucija turi teisę prieštarauti siūlomajam įsigijimui tik remdamasi šio straipsnio 10 dalyje nurodytais kriterijais arba tuo atveju, jeigu įsigyjantysi […]
13. Priežiūros institucija, prieš priimdama sprendimą dėl siūlomojo įsigijimo, konsultuojasi su kitų valstybių narių priežiūros institucijomis, jeigu įsigyjantysis asmuo  […]
14. Priežiūros institucija, konsultuodamasi pagal šio straipsnio 13 dalį, kitų priežiūros institucijų prašo pateikti visą įsigyjančiojo asmens tinkamumui ir siūlomojo įsi […]
15. Jeigu priežiūros institucija per vertinimo laikotarpį nepriima sprendimo prieštarauti siūlomajam įsigijimui, laikoma, kad ji siūlomajam įsigijimui neprieštarauja. Jei […]
16. Jeigu priežiūros institucija priima sprendimą neprieštarauti siūlomajam įsigijimui, ji gali nustatyti ir prireikus pratęsti asmens ketinimo įsigyti arba padidinti fin […]
17. Jeigu baigusi vertinimą priežiūros institucija priima sprendimą prieštarauti siūlomajam įsigijimui, ji per 2 darbo dienas nuo sprendimo priėmimo ir neviršydama vertin […]
18. Priežiūros institucijos sprendime dėl siūlomojo įsigijimo nurodomos visos po konsultacijų pagal šio straipsnio 13 ir 14 dalis gautos kitų priežiūros institucijų nuomo […]
19. Jeigu priežiūros institucija gauna daugiau negu vieną pranešimą apie siūlomąjį įsigijimą iš tos pačios finansų maklerio įmonės, visi pranešimai nagrinėjami tokia pači […]
20. Jeigu finansų maklerio įmonei tampa žinoma apie jos akcijų įgijimą ar netekimą, dėl kurio įmonės akcininkų turimos kvalifikuotosios įstatinio kapitalo ir (arba) balsa […]
21. Finansų maklerio įmonė privalo ne rečiau kaip kartą per metus pateikti priežiūros institucijai pranešimą, kuriame nurodomi įmonės akcininkai, valdantys įmonės kvalifi […]
22. Jeigu įsigyjančiųjų asmenų daroma įtaka kelia grėsmę patikimam ir skaidriam finansų maklerio įmonės valdymui, priežiūros institucija turi teisę duoti privalomus nurod […]
23. Asmens, įsigijusio finansų maklerio įmonės kvalifikuotąją įstatinio kapitalo ir (arba) balsavimo teisių dalį arba padidinusio kvalifikuotąją įstatinio kapitalo ir (ar […]

OLDER EDITION (2015-12-03) of the citing provision (62 str. 2 d.):
2. Jeigu, perleidus pertvarkomo subjekto nuosavybės priemones, kvalifikuotoji tokio subjekto įstatinio kapitalo ir (arba) balsavimo teisių dalis būtų įsigyjama arba didinama taip, kaip nurodyta Bankų įstatymo 24 straipsnio 1 dalyje arba Finansinių priemonių rinkų įstatymo 10 straipsnio 1 dalyje ir dėl to įsigyjantysis asmuo turėtų gauti minėtuose įstatymuose nustatytą priežiūros institucijos sprendimą neprieštarauti siūlomam įsigijimui, priežiūros institucija turi per trumpesnius negu Bankų įstatymo 25 straipsnyje ir Finansinių priemonių rinkų įstatymo 10 straipsnyje nustatytus terminus atlikti įsigyjančiojo asmens vertinimą, kad verslo perleidimo priemonė būtų taikoma kuo skubiau ir nebūtų užkertamas kelias tam, kad įgyvendinant pertvarkymo priemones būtų pasiekti pertvarkymo tikslai.

### 873ca483f745
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „10 straipsnyje“ veda į  finansinių priemonių rinkų įstatymas 10 str., bet tekstas, kuris ten buvo 2015-12-03 redakcijoje, dabar yra 11 str.
Reference: „10 straipsnyje“ at 62 str. 2 d.

---

## Lietuvos Respublikos akcinių bendrovių įstatymas
Citing article, whole:
42 straipsnis. Įstatinio kapitalo didinimas
1. Bendrovės įstatinis kapitalas didinamas, jeigu visuotinis akcininkų susirinkimas ne mažiau kaip 2/3 balsų nutaria išleisti naujas akcijas arba padidinti išleistų akcijų nominalią vertę ir atitinkamai pakeisti įstatus. Išleisti naujas akcijas arba didinti akcijų nominalią vertę bendrovė gali tik tuomet, kai visiškai apmokėtas jos įstatinis kapitalas (paskutinės laidos akcijų emisijos kaina).
>>> 2. Bendrovės įstatų pakeitimai dėl įstatinio kapitalo padidinimo registruojami Įmonių rejestro įstatymo nustatyta tvarka po to, kai pasirašytos akcijos ir surinkti pradiniai įnašai. Jeigu per akcijoms pasirašyti skirtą laiką išplatintos ne visos akcijos, tai visuotinio akcininkų susirinkimo nutarimu keičiami įstatai ir nustatomas įstatinio kapitalo dydis. Šiuo atveju įstatinio kapitalo padidėjimas gali būti ne didesnis kaip išplatintų akcijų nominali vertė.
3. Įstatinis kapitalas laikomas padidintu tik įregistravus bendrovės įstatų pakeitimus Lietuvos Respublikos įmonių rejestre.
4. Jeigu per 12 mėnesių nuo visuotinio akcininkų susirinkimo, priėmusio nutarimą padidinti įstatinį kapitalą, dienos bendrovės įstatų pakeitimai dėl įstatinio kapitalo padidinimo Lietuvos Respublikos įmonių rejestre nebuvo įregistruoti, tai kapitalas laikomas nepadidintu. Šiuo atveju įnašai turi būti grąžinti.
5. Nutarimas išleisti naujos klasės privilegijuotąsias akcijas gali būti priimamas, jeigu jam pritaria susirinkime dalyvaujantys privilegijuotųjų akcijų, tarp jų ir nesuteikiančių balsavimo teisės, savininkai 2/3 balsų.

### a44376b16708
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2004-01-01: Lietuvos Respublikos įmonių rejestro įstatymas
Register: the cited law is not in force since 2004-01-01.

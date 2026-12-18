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

## Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymas
Citing article, long: the part in question whole, the rest shortened:
60 straipsnis. Karių tarnybos apmokėjimas
1. Privalomosios pradinės karo tarnybos kariams krašto apsaugos ministro nustatyta tvarka kiekvieną mėnesį mokama 4,6 bazinės socialinės išmokos dydžio išmoka buitinėms i […]
2. Profesinės karo tarnybos karių tarnybos apmokėjimo tvarką nustato šis įstatymas. Šis straipsnis netaikomas žvalgybos pareigūnams, tarnaujantiems pagal profesinės karo  […]
3. Profesinės karo tarnybos karių pareiginę algą sudaro tarnybinis atlyginimas ir šio straipsnio 4 dalyje nustatyti priedai ir priemokos. Tarnybinis atlyginimas apskaičiu […]
4. Profesinės karo tarnybos kariams skiriami:
1) priedas už atsakomybę. Kariuomenės vadui už atsakomybę mokamas 0,47 bazinio dydžio priedas per mėnesį, Gynybos štabo viršininkui, pajėgų vadams, Lietuvos kariuomenės v […]
>>> 2) priedas už ypatingą pareigų specifiką. Profesinės karo tarnybos karių tiesiogiai vykdomos pareigos, susijusios su ypatinga pareigų specifika, šias pareigas atitinkančių priedų dydžiai nustatyti šio įstatymo 2 priede. Profesinės karo tarnybos kariams, atliekantiems kelias su ypatinga pareigų specifika susijusias pareigas, už kurias nustatyti skirtingo dydžio priedai, mokamas didesnis priedas. Priedas profesinės karo tarnybos kariams, atliekantiems skrydžius orlaivio įgulos sudėtyje ir krašto apsaugos ministro ar jo įgalioto asmens pasiųstiems atlikti tarnybinės užduoties tarptautinės operacijos vietovėje, didinamas 0,02 bazinio dydžio už kiekvieną tarnybos dieną, kai siunčiama iki 90 kalendorinių dienų laikotarpiui. Priedas profesinės karo tarnybos kariams, vykdantiems pratybas ar kovinį budėjimą kartu su laivo įgula bei atliekantiems tarnybą karinių jūrų pajėgų karo laive, plaukiojančiame Lietuvos Respublikos teritorinėje jūroje ar išskirtinėje ekonominėje zonoje, taip pat kitų valstybių teritorinėje jūroje ar išskirtinėje ekonominėje zonoje arba atviroje jūroje, didinamas 0,03 bazinio dydžio už kiekvieną plaukiojimo dieną (išskyrus dienas, kai įplaukiama į kitų valstybių uostus), kai išplaukiama ne trumpiau kaip vienai kalendorinei dienai. Profesinės karo tarnybos kariams, vykdantiems pareigas, susijusias su ypatinga specifika, priedo dydžius ir skyrimo tvarką, atsižvelgdamas į atliekamų veiksmų sudėtingumą, kiekį ir trukmę, nustato Lietuvos kariuomenės vadas, neviršydamas šio įstatymo 2 priede nustatytų dydžių. Priedas profesinės karo tarnybos kariams, atliekantiems šio įstatymo 2 priede nustatytas užduotis, kurioms atlikti reikia ypatingos psichologinės ir fizinės ištvermės, apskaičiuojamas proporcingai nustatytam koeficientui, mėnesio kalendorinių dienų skaičiui ir dienų skaičiui, kai Lietuvos Respublikos teritorijoje tiesiogiai buvo vykdomos užduotys, kurioms atlikti reikia ypatingos psichologinės ir fizinės ištvermės. Profesinės karo tarnybos kariams gali būti mokamas tik vienas šio įstatymo 2 priede nustatytas priedas;
3) priedas už karinių specialybių kvalifikacines kategorijas – 0,27 bazinio dydžio per mėnesį už pirmą kvalifikacinę kategoriją, 0,21 bazinio dydžio per mėnesį už antrą k […]
3^1) priedas už tarnybinio šuns priežiūrą. Profesinės karo tarnybos kariams, prižiūrintiems priskirtą tarnybinį šunį ne tarnybos (poilsio) metu, mokamas 0,21 bazinio dydž […]
>>> 3^2) priedas už bazinį karinį rengimą. Profesinės karo tarnybos kariams, vedantiems bazinį karinį rengimą, mokamas ne didesnis kaip 0,11 bazinio dydžio priedas per mėnesį. Priedas apskaičiuojamas proporcingai nustatytam priedo už bazinį karinį rengimą dydžiui per mėnesį, mėnesio darbo dienų skaičiui ir dienų skaičiui atliekant nustatytas funkcijas. Priedo skyrimo sąlygas ir tvarką nustato Lietuvos kariuomenės vadas;
4) iki vieno tarnybinio atlyginimo dydžio priemoka per mėnesį, trūkstant darbo rinkoje atitinkamų profesijų, atsižvelgiant į Vyriausybės ar jos įgaliotos institucijos nus […]
5) priemoka už pavadavimą, kai raštu pavedama laikinai atlikti ir kito profesinės karo tarnybos kario, valstybės tarnautojo ar darbuotojo, dirbančio pagal darbo sutartį,  […]
5. Profesinės karo tarnybos kariams, nepriekaištingai atliekantiems tarnybines pareigas ir ne mažiau kaip 6 mėnesius ištarnavusiems krašto apsaugos sistemoje, gali būti d […]
6. Profesinės karo tarnybos kariams už pavyzdingą tarnybą gali būti skiriamos premijos, jeigu kario tarnyba vertinama puikiai – vieno tarnybinio atlyginimo dydžio, labai  […]
7. Karių savanorių ir kitų savanoriškos nenuolatinės karo tarnybos karių, taip pat aktyviojo kariuomenės personalo rezervo karių ir rezervo karių, pašauktų į pratybas, mo […]
8. Krašto apsaugos ministras už ypatingą pasižymėjimą tarnyboje gali apdovanoti karius iki vieno tarnybinio atlyginimo dydžio premijomis ar vardinėmis dovanomis.
8^1. Profesinės karo tarnybos kariams, kariams savanoriams ir kitiems savanoriškos nenuolatinės karo tarnybos kariams už kiekvieną 5 metų tarnybos laikotarpį mokama šio į […]
9. Neteko galios nuo 2022-08-01
10. Pirmą kartą į pareigas profesinėje karo tarnyboje paskirtiems kariams, baigusiems karo mokymo įstaigą arba Lietuvos ar užsienio valstybės aukštąją mokyklą ir karinio  […]
1) 0,77 bazinio dydžio – įvertinus puikiai;
2) 0,58 bazinio dydžio – įvertinus labai gerai;
3) 0,35 bazinio dydžio – įvertinus gerai.
11. Neteko galios nuo 2022-08-01
12. Išmokos ir premijos, numatytos šio straipsnio 1, 5, 6, 8, 8^1 ir 10 dalyse, mokamos ar dovanos perkamos iš Krašto apsaugos ministerijai skirtų asignavimų. Premijos, n […]
13. Išmokos, numatytos šio straipsnio 8^1 ir 10 dalyse, išmokamos per 30 kalendorinių dienų po teisės į šias išmokas įgijimo.
14. Profesinės karo tarnybos kariui skiriamų priedų, nurodytų šio straipsnio 4 dalies 1–3^2 punktuose, suma negali viršyti 100 procentų tarnybinio atlyginimo.

### 99749682b8cc
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos kariuomenės vadas“, kuri paskutinį teisės aktą registre priėmė 2013-08-29
Register: „Lietuvos kariuomenės vadas“ adopted 19 acts, the first 2005-02-07, the last 2013-08-29.
Adopted / register number of the citing law: Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymas

### e44649e0c17f
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos kariuomenės vadas“, kuri paskutinį teisės aktą registre priėmė 2013-08-29
Register: „Lietuvos kariuomenės vadas“ adopted 19 acts, the first 2005-02-07, the last 2013-08-29.
Adopted / register number of the citing law: Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymas

---

## LIETUVOS RESPUBLIKOS VALSTYBĖS TARNYBOS ĮSTATYMO NR. VIII-1316 PAKEITIMO ĮSTATYMO NR. XIII-1370 1, 2 IR 3 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, whole:
8 straipsnis. 1 straipsnyje išdėstyto Lietuvos Respublikos valstybės tarnybos įstatymo 49 straipsnio pakeitimas
¶1 Pakeisti 1 straipsnyje išdėstyto Lietuvos Respublikos valstybės tarnybos įstatymo 49 straipsnio 2 dalį ir ją išdėstyti taip:
>>> ¶2 „2. Valstybės tarnautojas, žuvęs atlikdamas tarnybines pareigas arba miręs dėl priežasčių, susijusių su tarnybinių pareigų atlikimu, laidojamas valstybės lėšomis. Valstybės tarnautojas pripažįstamas žuvusiu atliekant tarnybines pareigas arba mirusiu dėl priežasčių, susijusių su tarnybinių pareigų atlikimu, jeigu įvykis, kuris buvo valstybės tarnautojo žūties (mirties) priežastis, įvyko jam atliekant jo pareigybės aprašyme nustatytas funkcijas arba dėl šių funkcijų atlikimo, išskyrus atvejus, kai valstybės tarnautojas žuvo (mirė) darydamas tyčinę nusikalstamą veiką ar kitą teisės pažeidimą, taip pat jeigu valstybės tarnautojo žūties (mirties) priežastis buvo apsvaigimas nuo alkoholio, narkotinių, psichotropinių ar toksinių medžiagų arba jeigu valstybės tarnautojas nusižudė dėl priežasčių, nesusijusių su tarnyba. Valstybės tarnautojas pripažįstamas žuvusiu atliekant tarnybines pareigas arba mirusiu dėl priežasčių, susijusių su tarnybinių pareigų atlikimu, Vyriausybės nustatyta tvarka. Valstybės apmokamų laidojimo išlaidų aprašą tvirtina Vyriausybė ar jos įgaliota institucija. Valstybės tarnautojo, kuris žuvo arba mirė užsienyje atlikdamas tarnybines pareigas, palaikų pervežimo į Lietuvą išlaidas apmoka valstybė Vyriausybės nustatyta tvarka. Paramos teikimo valstybės tarnautojui žuvus ar mirus užsienyje dėl priežasčių, nesusijusių su tarnybinių pareigų atlikimu, paramos suteikimo palaikams pervežti į Lietuvą tvarką nustato Vyriausybė. Žuvusio atliekant tarnybines pareigas arba mirusio dėl priežasčių, susijusių su tarnybinių pareigų atlikimu, valstybės tarnautojo (išskyrus valstybės tarnautojus, Vyriausybės nustatyta tvarka apdraustus valstybės lėšomis) šeimos nariams (sutuoktiniui, partneriui, sugyventiniui, nepilnamečiams vaikams (įvaikiams), iki jiems sukaks 18 metų, taip pat vyresniems vaikams (įvaikiams), jeigu jie mokosi pagal bendrojo ugdymo programą, pagal formaliojo profesinio mokymo programą pirmajai kvalifikacijai įgyti ar studijuoja aukštojoje mokykloje pagal nuolatinės studijų formos programą (įskaitant ir akademinių atostogų laikotarpį), – iki jiems sukaks 24 metai, mirusiojo vaikams (įvaikiams), vyresniems kaip 18 metų, jeigu jie pripažinti neįgaliaisiais (iki 2005 m. liepos 1 d. – invalidais) iki 18 metų, žuvusiojo (mirusiojo) vaikams, gimusiems po jo mirties, tėvui (įtėviui), motinai (įmotei) išmokama vienkartinė 9,31 mėnesio jo vidutinio darbo užmokesčio dydžio kompensacija, o žuvusio atliekant tarnybines pareigas arba mirusio dėl priežasčių, susijusių su tarnybinių pareigų atlikimu užsienio valstybėje, kurioje vyksta ginkluotas konfliktas, ar dėl užsienio valstybėje įvykdyto teroro akto, – 77,58 mėnesio jo vidutinio darbo užmokesčio dydžio kompensacija. Valstybės tarnautojui, kuris buvo sužalotas atlikdamas tarnybines pareigas arba susirgo sunkia liga dėl priežasčių, susijusių su tarnybinių pareigų atlikimu užsienio valstybėje, kurioje vyksta ginkluotas konfliktas, ar dėl užsienio valstybėje įvykdyto teroro akto, atsižvelgiant į jo sveikatos sutrikimo laipsnį, Vyriausybės nustatyta tvarka išmokama vienkartinė nuo 23,28 iki 38,79 mėnesio jo vidutinio darbo užmokesčio dydžio kompensacija. Visais atvejais bendra valstybės tarnautojui žuvus atliekant tarnybines pareigas arba mirus dėl priežasčių, susijusių su tarnybinių pareigų atlikimu, išmokamos kompensacijos suma negali viršyti 101 370 eurų. Kompensacija gali būti išmokama dalimis, bet ne ilgiau kaip per 3 metus. Išmokėjusi kompensaciją valstybės ar savivaldybės institucija ar įstaiga įgyja regreso (atgręžtinio reikalavimo) teisę iš žalą padariusių juridinių ir fizinių asmenų. Kompensacija įskaitoma į atlygintinos žalos dydį. Tais atvejais, kai žalos dydis yra mažesnis negu išmokėta kompensacija, valstybės ar savivaldybės institucija ar įstaiga regreso tvarka iš kalto dėl žalos asmens gali reikalauti tos kompensacijos dalies, kuria atlyginta žala. Mirusio, išskyrus žuvusį atliekant tarnybines pareigas arba mirusį dėl priežasčių, susijusių su tarnybinių pareigų atlikimu, valstybės tarnautojo šeimos nariams išmokama vieno mėnesio jo vidutinio darbo užmokesčio dydžio kompensacija. Šios kompensacijos mokamos neatsižvelgiant į kitų įstatymų nustatytas ir išmokėtas išmokas ir pašalpas.“

### x217e2fd4403
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2018-12-18 | limit: 2005-07-01, adopted: 2018-12-18
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VALSTYBĖS TARNYBOS ĮSTATYMO NR. VIII-1316 PAKEITIMO ĮSTATYMO NR. XIII-1370 1, 2 IR 3 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos valstybės sienos ir jos apsaugos įstatymas
Citing article, whole:
6 straipsnis. Reikalavimai ir draudimai laivams, plaukiantiems teritorine jūra, vidaus vandenimis į Lietuvos Respublikos jūros, upių uostus ar iš jų
1. Laivams, kertantiems valstybės sieną, plaukiantiems iki atvirų tarptautinei laivybai Lietuvos Respublikos jūros, upių uostų, kuriuose yra pasienio kontrolės punktai, ar atgal, išskyrus atvejus, nurodytus šio įstatymo 4 straipsnio 7 dalyje, draudžiama:
1) įplaukti ar išplaukti iš neskirtų tarptautinei laivybai uostų (reidų);
>>> 2) įplaukti į uždraustas plaukioti teritorijas, apie kurias buvo paskelbta Lietuvos saugios laivybos administracijos interneto svetainėje;
3) plaukti teritorine jūra, neiškėlus laivo įregistravimo valstybės vėliavos;
4) išplaukti iš uosto, nepatikrinus laivo pasienio kontrolės punkte;
5) sustoti, išlaipinti arba įlaipinti žmones, iškrauti arba pakrauti daiktus, krovinius tam nenustatytose vietose arba nustatytose vietose be reikiamo leidimo, nuleisti į vandenį plaukiojimo priemones, leisti pakilti ar priimti į laivą orlaivius;
6) įgulos nariams arba laive esantiems keleiviams gadinti navigacinius ženklus, ryšių kabelius, Lietuvos Respublikai priklausančius objektus bei įrangą, esančius jūros dugne, povandeninėje jos dalyje arba vandens paviršiuje.
2. Šio straipsnio 1 dalyje nurodytų laivų kapitonai – škiperiai, laivavedžiai (toliau – kapitonas), jeigu Valstybės sienos apsaugos tarnyba pareikalauja, privalo:
1) teikti informaciją apie laivo įplaukimo į Lietuvos Respublikos vandenis tikslus;
2) pakeisti kursą, jeigu laivas plaukia į teritoriją, kurioje uždrausta plaukioti, arba plaukia kursu, kurio laikantis galima pažeisti plaukimo režimą;
3) sustabdyti laivą ir leisti patikrinimų įstaigoms atlikti patikrinimus;
4) plaukti į nurodytą uostą arba leisti vilkti laivą.
3. Reikalavimai ir draudimai, nurodyti šio straipsnio 1 dalies 4 punkte ir 2 dalies 3 ir 4 punktuose, netaikomi užsienio valstybėms priklausantiems karo laivams ar laivams, naudojamiems nekomerciniais tikslais.
4. Šio straipsnio 1 dalyje nurodyti laivai (išskyrus užsienio valstybėms priklausančius karo laivus ar laivus, naudojamus nekomerciniais tikslais) gali būti sustabdyti siekiant sulaikyti asmenį arba atlikti tyrimą dėl nusikalstamų veikų ar administracinių nusižengimų, padarytų laivo plaukimo metu, jeigu:
1) nusikalstamų veikų, administracinių nusižengimų padariniai yra susiję su Lietuvos Respublikos, fizinių ar juridinių asmenų, juridinių asmenų filialų, atstovybių bei juridinio asmens statuso neturinčių asmenų interesais;
2) padaryta ar daroma nusikalstama veika trikdo viešąją tvarką arba pažeidžia taikaus plaukimo teritorine jūra tvarką;
3) būtina užkirsti kelią neteisėtai ginklų, šaudmenų, sprogmenų, sprogstamųjų, narkotinių, psichotropinių, radioaktyviųjų, branduolinio kuro ciklo, branduolinių, daliųjų, pavojingų ir (ar) kenksmingų medžiagų apyvartai;
4) to prašo į teritorinę jūrą įplaukusio laivo kapitonas arba laivo įregistravimo valstybės diplomatinis atstovas ar konsulinis pareigūnas.
5. Šio straipsnio 1 dalyje nurodyti laivai (išskyrus užsienio valstybėms priklausančius karo laivus ar laivus, naudojamus nekomerciniais tikslais) gali būti sustabdyti ar sulaikyti, jeigu:
1) laivas, plaukdamas per teritorinę jūrą, padarė žalą Lietuvos Respublikos, fizinių ar juridinių asmenų, juridinių asmenų filialų, atstovybių bei juridinio asmens statuso neturinčių asmenų turtui, aplinkai ar gyviesiems ištekliams ir vengia ją atlyginti;
2) reikia priverstinai įvykdyti teismo sprendimą ar areštuoti laivą po to, kai jis paliko vidaus vandenis;
3) pateiktas Klaipėdos valstybinio jūrų uosto kapitono reikalavimas, kai laivas nevykdo uosto kapitono reikalavimo sustoti ir (arba) pakeisti plaukimo kryptį ir (arba) kai tokio reikalavimo priežastis yra reali grėsmė saugiai laivybai bei uosto saugumui.
6. Šio straipsnio 4 dalyje nurodytos priemonės negali būti taikomos vien tam, kad būtų pasinaudota civiline jurisdikcija asmenims, esantiems šiame straipsnyje nurodytuose laivuose.
7. Valstybės sienos kirtimo tvarka pasienio vandenyse, neįplaukiant į Lietuvos Respublikos uostus, nustatoma Lietuvos Respublikos tarptautinėse sutartyse su gretimomis valstybėmis.

### 35db09f2c091
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos saugios laivybos administracija“, kuri paskutinį teisės aktą registre priėmė 2017-11-24
Register: „Lietuvos saugios laivybos administracija“ adopted 258 acts, the first 2004-03-30, the last 2017-11-24.
Adopted / register number of the citing law: Lietuvos Respublikos valstybės sienos ir jos apsaugos įstatymas

---

## Lietuvos Respublikos Konstitucija
Citing article, whole:
103 straipsnis
¶1 Konstitucinį Teismą sudaro 9 teisėjai, skiriami devyneriems metams ir tik vienai kadencijai. Konstitucinis Teismas kas treji metai atnaujinamas vienu trečdaliu. Po tris kandidatus į Konstitucinio Teismo teisėjus skiria Seimas iš kandidatų, kuriuos pateikia Respublikos Prezidentas, Seimo Pirmininkas ir Aukščiausiojo Teismo pirmininkas, o teisėjais juos skiria Seimas.
>>> ¶2 Konstitucinio Teismo pirmininką iš šio teismo teisėjų skiria Seimas Respublikos Prezidento teikimu.
¶3 Konstitucinio Teismo teisėjais gali būti skiriami nepriekaištingos reputacijos Lietuvos Respublikos piliečiai, turintys aukštąjį teisinį išsilavinimą ir ne mažesnį kaip 10 metų teisinio ar mokslinio pedagoginio darbo pagal teisininko specialybę stažą.

### 5d7606e78f7b
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos Konstitucija

---

## Lietuvos Respublikos vienkartinių kompensacijų asmenims, kurių sveikatai padaryta žala likviduojant Černobylio atominės elektrinės avarijos padarinius, ir jų še
Citing article, whole:
4 straipsnis. Vienkartinių kompensacijų dalyviams ir jų šeimos nariams dydžiai
1. Dalyviams, išskyrus šio straipsnio 3 dalyje ir šio įstatymo 6 straipsnio 2 dalyje nustatytus atvejus, skiriamos ir išmokamos šių dydžių vienkartinės kompensacijos dalyviams:
>>> 1) kai jiems nustatytas 100–75 procentų netektas dalyvumas (iki 2023 m. gruodžio 31 d. – 100–75 procentų netektas darbingumas; iki 2005 m. birželio 30 d. pripažinti I grupės invalidais) dėl ligos, susijusios su dalyvavimu likviduojant Černobylio atominės elektrinės avarijos padarinius, – 2 086 eurai;
>>> 2) kai jiems nustatytas 70–60 procentų netektas dalyvumas (iki 2023 m. gruodžio 31 d. – 70–60 procentų netektas darbingumas; iki 2005 m. birželio 30 d. pripažinti II grupės invalidais) dėl ligos, susijusios su dalyvavimu likviduojant Černobylio atominės elektrinės avarijos padarinius, – 1 669 eurai;
>>> 3) kai jiems nustatytas 55–45 procentų netektas dalyvumas (iki 2023 m. gruodžio 31 d. – 55–45 procentų netektas darbingumas; iki 2005 m. birželio 30 d. pripažinti III grupės invalidais) dėl ligos, susijusios su dalyvavimu likviduojant Černobylio atominės elektrinės avarijos padarinius, – 1 252 eurai;
>>> 4) kai jiems šio įstatymo 5 straipsnyje nustatyta tvarka nustatyta liga, susijusi su dalyvavimu likviduojant Černobylio atominės elektrinės avarijos padarinius, bet nenustatytas 45 procentų ar didesnis netektas dalyvumas (iki 2023 m. gruodžio 31 d. – 45 procentų ar didesnis netektas darbingumas; iki 2005 m. birželio 30 d. nepripažinti I, II ar III grupės invalidais), susijęs su dalyvavimu likviduojant Černobylio atominės elektrinės avarijos padarinius, – 835 eurai.
2. Šeimos nariams skiriama ir išmokama vienkartinė kompensacija dalyvio šeimos nariams, kurios bendra suma yra lygi 4 171 eurui, išskyrus šio įstatymo 6 straipsnio 3 dalyje nustatytą atvejį. Konkretus kiekvienam šeimos nariui tenkantis vienkartinės kompensacijos dalyvio šeimos nariams dydis apskaičiuojamas šioje dalyje nurodytą bendrą vienkartinės kompensacijos dalyvio šeimos nariams dydį padalijant iš šeimos narių skaičiaus ir skiriant ją visiems šeimos nariams lygiomis dalimis, išskyrus atvejį, kai šeimos narys, turintis teisę į vienkartinę kompensaciją dalyvio šeimos nariams, atsisako savo vienkartinės kompensacijos dalyvio šeimos nariams dalies visų kitų šeimos narių naudai, tada šioje dalyje nurodytas bendras vienkartinės kompensacijos dydis padalijamas iš šios vienkartinės kompensacijos neatsisakiusių šeimos narių skaičiaus ir skiriamas jiems lygiomis dalimis, o jeigu šeimos nariui jau buvo paskirta ir išmokėta vienkartinė kompensacija dalyvio šeimos nariams, jam išmokamas skirtumas, apskaičiuotas iš perskaičiuotos jam priklausančios vienkartinės kompensacijos dalyvio šeimos nariams dalies atėmus jam paskirtos ir išmokėtos vienkartinės kompensacijos dalyvio šeimos nariams sumą.
3. Jeigu šio įstatymo 3 straipsnyje nurodytiems asmenims buvo paskirtos ir išmokėtos kompensacijos pagal Lietuvos Respublikos įstatymą „Dėl socialinės paramos asmenims, sužalotiems atliekant būtinąją karinę tarnybą sovietinėje armijoje, ir šioje armijoje žuvusiųjų šeimoms (1945 07 22–1991 12 31)“, Lietuvos Respublikos Vyriausybės 1992 m. balandžio 22 d. nutarimą Nr. 281 „Dėl kompensacijų ir lengvatų asmenims, patyrusiems žalą likviduojant Černobylio atominės elektrinės avarijos padarinius“ ir (ar) Lietuvos Respublikos Vyriausybės 1998 m. vasario 18 d. nutarimą Nr. 198 „Dėl vienkartinių kompensacijų ir lengvatų asmenims, patyrusiems žalą likviduojant Černobylio atominės elektrinės avarijos padarinius“, skirtinas ir išmokėtinas vienkartinės kompensacijos dalyviui ir (ar) vienkartinės kompensacijos dalyvio šeimos nariams dydis mažinamas šiems asmenims pagal šioje dalyje nurodytus teisės aktus išmokėtomis kompensacijų sumomis.

### xb027b124acc
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-10-17 | limit: 2023-12-31, adopted: 2024-10-17
Adopted / register number of the citing law: Lietuvos Respublikos vienkartinių kompensacijų asmenims, kurių sveikatai padaryta žala likviduojant Černobylio atominės elektrinės avarijos padarinius, ir jų šeimos nariams, taip pat asmenims, Antrojo

### xbc0110001ae
Tool says: a time limit has passed.
Details: terminas 2005-06-30 ankstesnis už priėmimo datą 2024-10-17 | limit: 2005-06-30, adopted: 2024-10-17
Adopted / register number of the citing law: Lietuvos Respublikos vienkartinių kompensacijų asmenims, kurių sveikatai padaryta žala likviduojant Černobylio atominės elektrinės avarijos padarinius, ir jų šeimos nariams, taip pat asmenims, Antrojo

### x9a3354306c6
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-10-17 | limit: 2023-12-31, adopted: 2024-10-17
Adopted / register number of the citing law: Lietuvos Respublikos vienkartinių kompensacijų asmenims, kurių sveikatai padaryta žala likviduojant Černobylio atominės elektrinės avarijos padarinius, ir jų šeimos nariams, taip pat asmenims, Antrojo

### xd27f89ef1df
Tool says: a time limit has passed.
Details: terminas 2005-06-30 ankstesnis už priėmimo datą 2024-10-17 | limit: 2005-06-30, adopted: 2024-10-17
Adopted / register number of the citing law: Lietuvos Respublikos vienkartinių kompensacijų asmenims, kurių sveikatai padaryta žala likviduojant Černobylio atominės elektrinės avarijos padarinius, ir jų šeimos nariams, taip pat asmenims, Antrojo

### x3dbfd7354fe
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-10-17 | limit: 2023-12-31, adopted: 2024-10-17
Adopted / register number of the citing law: Lietuvos Respublikos vienkartinių kompensacijų asmenims, kurių sveikatai padaryta žala likviduojant Černobylio atominės elektrinės avarijos padarinius, ir jų šeimos nariams, taip pat asmenims, Antrojo

### xc6ebfb503af
Tool says: a time limit has passed.
Details: terminas 2005-06-30 ankstesnis už priėmimo datą 2024-10-17 | limit: 2005-06-30, adopted: 2024-10-17
Adopted / register number of the citing law: Lietuvos Respublikos vienkartinių kompensacijų asmenims, kurių sveikatai padaryta žala likviduojant Černobylio atominės elektrinės avarijos padarinius, ir jų šeimos nariams, taip pat asmenims, Antrojo

### x8d6e96c961a
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-10-17 | limit: 2023-12-31, adopted: 2024-10-17
Adopted / register number of the citing law: Lietuvos Respublikos vienkartinių kompensacijų asmenims, kurių sveikatai padaryta žala likviduojant Černobylio atominės elektrinės avarijos padarinius, ir jų šeimos nariams, taip pat asmenims, Antrojo

### xe6756dba86d
Tool says: a time limit has passed.
Details: terminas 2005-06-30 ankstesnis už priėmimo datą 2024-10-17 | limit: 2005-06-30, adopted: 2024-10-17
Adopted / register number of the citing law: Lietuvos Respublikos vienkartinių kompensacijų asmenims, kurių sveikatai padaryta žala likviduojant Černobylio atominės elektrinės avarijos padarinius, ir jų šeimos nariams, taip pat asmenims, Antrojo

---

## Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas
Citing article, whole:
41 straipsnis. Akušerių įgytos teisės
1. Lietuvos Respublikos kompetentinga institucija pripažįsta kaip pakankamą valstybės narės piliečių akušerio formalios kvalifikacijos įrodymą, tos valstybės narės išduotą iki šio įstatymo 3 priedo 3.5.2 papunktyje nurodytos atskaitos datos, pateikiamą kartu su pažymėjimu, patvirtinančiu, kad šie piliečiai veiksmingai ir teisėtai užsiėmė atitinkama veikla ne trumpiau kaip dvejus metus iš eilės per penkerius metus iki pažymėjimo išdavimo, tuo atveju, jeigu akušerio formalios kvalifikacijos įrodymas atitinka visus šio įstatymo 38 straipsnyje nustatytus akušerių būtiniausius rengimo reikalavimus, tačiau pagal šio įstatymo 39 straipsnį nepripažįstamas, jeigu kartu nepateikiamas šio įstatymo 39 straipsnio 2 dalies 3 punkte nurodytas profesinės praktikos pažymėjimas.
2. Lietuvos Respublikos kompetentinga institucija automatiškai pripažįsta akušerių formalios kvalifikacijos įrodymą, jeigu jį turintis asmuo pradėjo rengimą iki 2016 m. sausio 18 d. ir priėmimo sąlyga į jį pagal akušerių rengimo I būdą taip, kaip nurodyta šio įstatymo 38 straipsnio 1 dalies 1 punkte, buvo dešimt metų bendrasis išsilavinimas ar jam lygiavertis, arba užbaigtas bendrosios praktikos slaugytojo rengimas, kuris patvirtintas formalios kvalifikacijos įrodymu, kaip nurodyta 3 priedo 3.2.2 papunktyje, prieš pradedant akušerių rengimą pagal II būdą, kaip nurodyta šio įstatymo 38 straipsnio 1 dalies 2 punkte.
>>> 3. Šio straipsnio 1 dalyje nustatyti reikalavimai taikomi valstybių narių piliečiams, kurių akušerio formalios kvalifikacijos įrodymas patvirtina, kad baigtas rengimas buvusios Vokietijos Demokratinės Respublikos teritorijoje, atitinkantis visus šio įstatymo 38 straipsnyje nustatytus akušerių būtiniausius rengimo reikalavimus, jeigu pagal šio įstatymo 39 straipsnį formalios kvalifikacijos įrodymas, patvirtinantis, kad rengimas buvo pradėtas iki 1990 m. spalio 3 d., nepripažįstamas, išskyrus atvejus, kai kartu pateikiamas šio įstatymo 39 straipsnio 2 dalies 3 punkte nurodytas profesinės praktikos pažymėjimas.
4. Lietuvos Respublikos kompetentinga institucija pripažįsta akušerių formalios kvalifikacijos įrodymus, kurie:
>>> 1) išduoti Lenkijoje akušeriams, kurie iki 2004 m. gegužės 1 d. baigė rengimą, neatitinkantį šio įstatymo 38 straipsnyje nustatytų būtiniausių rengimo reikalavimų, ir
2) patvirtinti „bakalauro“ diplomu, gautu pagal specialią tobulinimo programą, nurodytą:
a) 2004 m. balandžio 20 d. Akto, kuriuo iš dalies keičiamas „Aktas „Dėl slaugytojo ir akušerio profesijų ir kitų teisės aktų“ dalinio pakeitimo“, 11 straipsnyje (2004 m. Lenkijos Respublikos oficialusis leidinys Nr. 92, 885 pozicija, ir 2007 m. Lenkijos Respublikos oficialusis leidinys Nr. 176, 1237 pozicija) ir 2004 m. gegužės 11 d. Sveikatos apsaugos ministro reglamente „Dėl slaugytojų ir akušerių, turinčių vidurinės mokyklos baigimo pažymėjimą (brandos egzaminai – matura) ir baigusių medicinos licėjų ir medicinos profesines mokyklas, kuriuose mokoma slaugytojo ir akušerio profesijų, išsamių studijų reikalavimų“ (2004 m. Lenkijos Respublikos oficialusis leidinys Nr. 110, 1170 pozicija, ir 2010 m. Lenkijos Respublikos oficialusis leidinys Nr. 65, 420 pozicija), arba
b) 2011 m. liepos 15 d. Įstatymo „Dėl slaugytojo ir akušerio profesijų“ 53 straipsnio 3 dalyje (2011 m. Lenkijos Respublikos oficialusis leidinys Nr. 174, 1039 pozicija) ir 2012 m. birželio 14 d. Sveikatos apsaugos ministro reglamente „Dėl slaugytojų ir akušerių, turinčių vidurinės mokyklos baigimo pažymėjimą (brandos egzaminai – matura) ir baigusių medicinos vidurinę mokyklą arba aukštesniąją mokyklą, kurioje mokoma slaugytojo ir akušerio profesijų, išsamių aukštojo mokslo studijų reikalavimų“ (2012 m. Lenkijos Respublikos oficialusis leidinys, 770 pozicija), siekiant patikrinti, ar atitinkamo akušerio žinios ir kompetencijos prilygsta akušerių, turinčių kvalifikaciją, kuri Lenkijai išvardyta šio įstatymo 3 priedo 3.5.2 papunktyje, žinioms ir kompetencijoms.
>>> 5. Lietuvos Respublikos kompetentinga institucija pripažįsta Rumunijos akušerių profesinę kvalifikaciją patvirtinančius dokumentus, kurie neatitinka šio įstatymo 38 straipsnyje numatytų akušerių būtiniausių rengimo reikalavimų, kaip tinkamą įrodymą užsiimti akušerių veikla, jeigu prie jų pridedamas pažymėjimas, patvirtinantis, kad tie valstybių narių piliečiai iš tiesų ir teisėtai vertėsi šia veikla Rumunijoje bent penkerius metus iš eilės per septynerius metus iki pažymėjimo išdavimo. Formalią akušerijos-ginekologijos slaugytojų (asistent medical obstetrică-ginecologie) kvalifikaciją patvirtinantys dokumentai turi būti išduoti Rumunijoje iki 2007 m. sausio 1 d. Rumunijos akušerių profesinėms kvalifikacijoms taikomos tik šioje dalyje numatytos nuostatos dėl įgytų teisių.
SEPTINTASIS SKIRSNIS
VAISTININKAI

### x27e57248f4b
Tool says: a time limit has passed.
Details: terminas 1990-10-03 ankstesnis už priėmimo datą 2008-04-03 | limit: 1990-10-03, adopted: 2008-04-03
Adopted / register number of the citing law: Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas

### x31667554f11
Tool says: a time limit has passed.
Details: terminas 2004-05-01 ankstesnis už priėmimo datą 2008-04-03 | limit: 2004-05-01, adopted: 2008-04-03
Adopted / register number of the citing law: Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas

### xa5e806c109d
Tool says: a time limit has passed.
Details: terminas 2007-01-01 ankstesnis už priėmimo datą 2008-04-03 | limit: 2007-01-01, adopted: 2008-04-03
Adopted / register number of the citing law: Lietuvos Respublikos reglamentuojamų profesinių kvalifikacijų pripažinimo įstatymas

---

## LIETUVOS RESPUBLIKOS ŽEMĖS ĮSTATYMO NR. I-446 2, 7, 8, 9, 10, 11, 13, 13^1, 15, 22, 23, 29, 30^1, 31, 32, 34, 35, 36^1, 36^2, 37, 39, 40, 45, 46, 47, 49, 50, 51
Citing article, long: the part in question whole, the rest shortened:
6 straipsnis. 10 straipsnio pakeitimas
Pakeisti 10 straipsnį ir jį išdėstyti taip:
„10 straipsnis. Galimybė statyti išnuomotoje valstybinėje žemėje, kai valstybinė žemė išnuomota šio įstatymo 9 straipsnio 6 dalies 1 punkte, 23 ir 24 dalyse nustatytais a […]
1. Valstybinės žemės, išnuomotos šio įstatymo 9 straipsnio 6 dalies 1 punkte, 23 ir 24 dalyse nustatytu atveju, nuomos sutartyje galimybė statyti naujus ir (ar) rekonstru […]
2. Valstybinės žemės sklype ar jo dalyje, išnuomotame (-oje) esamiems statiniams ar įrenginiams eksploatuoti, naujų statinių ar įrenginių statyba ir (ar) esamų rekonstrav […]
3. Valstybinės žemės nuomininkas, pageidaujantis įgyvendinti valstybinės žemės nuomos sutartyje numatytą galimybę statyti naujus ir (ar) rekonstruoti esamus statinius, ik […]
1) kai statant naują ir (ar) rekonstruojant esamą statinį keičiama jo paskirtis, užstatytas žemės plotas nedidėja arba sumažėja, palyginti su iki statybos ir (ar) rekonst […]
2) kai statant naują ir (ar) rekonstruojant esamą statinį juo užstatytas žemės plotas didėja iki 10 procentų, palyginti su iki statybos ir (ar) rekonstravimo Nekilnojamoj […]
3) kai statant naują ir (ar) rekonstruojant esamą statinį juo užstatytas žemės plotas didėja nuo daugiau kaip 10 iki 20 procentų, palyginti su iki statybos ir (ar) rekons […]
4) kai statant naują ir (ar) rekonstruojant esamą statinį juo užstatytas žemės plotas didėja nuo daugiau kaip 20 iki 30 procentų, palyginti su iki statybos ir (ar) rekons […]
5) kai statant naują ir (ar) rekonstruojant esamą statinį juo užstatytas žemės plotas didėja nuo daugiau kaip 30 iki 40 procentų, palyginti su iki statybos ir (ar) rekons […]
6) kai statant naują ir (ar) rekonstruojant esamą statinį juo užstatytas žemės plotas didėja daugiau kaip 40 procentų, palyginti su iki statybos ir (ar) rekonstravimo Nek […]
4. Jeigu statant naujus ir (ar) rekonstruojant esamus statinius didėja statiniais užstatytas žemės plotas ir statinio (-ių) bendras plotas, atlyginimą už galimybę statyti […]
5. Atlyginimas už galimybę statyti valstybinėje žemėje mokamas kiekvienu šio straipsnio 3 dalyje nustatytu atveju, išskyrus šio straipsnio 7 dalyje nustatytas išimtis, ka […]
6. Jeigu pastatytų naujų ir (ar) rekonstruotų esamų statinių bendras plotas ir (ar) naujais pastatytais ir (ar) rekonstruotais statiniais užstatytas plotas viršija dydį,  […]
7. Atlyginimas už galimybę statyti valstybinėje žemėje nemokamas:
1) atnaujinant (modernizuojant) pastatus pagal Lietuvos Respublikos valstybės paramos daugiabučiams namams atnaujinti (modernizuoti) įstatymą;
2) statant ar rekonstruojant: valstybei svarbaus projekto statinį (-ius) ir (ar) valstybei svarbiam projektui įgyvendinti skirtą statinį (-ius) valstybei svarbaus projekt […]
3) įgyvendinant atsinaujinančių išteklių energetikos plėtros projektus, vykdomus atsinaujinančių išteklių energijos bendrijos ir jos narių, kai dalininkų ar dalyvių susir […]
>>> 4) statant, rekonstruojant inžinerinius statinius, skirtus šiame žemės sklype iki 2023 m. birželio 30 d. pastatytų ir naudojamų daugiabučių gyvenamųjų namų gyventojų reikmėms (sporto ir vaikų žaidimo aikštelėms, dviračių ir pėsčiųjų takams, šaligatviams, laiptams, pandusams, keltuvams, liftams, įvažoms į daugiabučių gyvenamųjų namų kiemus, automobilių stovėjimo ir dviračių laikymo vietoms įrengti);
5) kai nuomojami valstybinės žemės sklypai negali būti privatizuojami ir siekiamų pastatyti statinių sukuriama ekonominė ir (ar) socialinė nauda savivaldybei yra didesnė  […]
6) atstatant sunykusius statinius, jeigu statiniai sunyko ne dėl statinių savininko ar naudotojo valios (gaisro, ekstremaliojo įvykio) ir nesikeičia valstybinės žemės skl […]
7) kai statant naują ir (ar) rekonstruojant esamą statinį nekeičiama jo paskirtis ir užstatytas žemės plotas nedidėja arba sumažėja, palyginti su iki statybos ir (ar) rek […]
8. Draudžiama keisti statybos objekto, dėl kurio buvo pritaikyta šio straipsnio 7 dalyje nurodyta išimtis, paskirtį, kol nesumokėtas atlyginimas už galimybę statyti valst […]

### xdafab5deef2
Tool says: a time limit has passed.
Details: terminas 2023-06-30 ankstesnis už priėmimo datą 2025-12-18 | limit: 2023-06-30, adopted: 2025-12-18
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ŽEMĖS ĮSTATYMO NR. I-446 2, 7, 8, 9, 10, 11, 13, 13^1, 15, 22, 23, 29, 30^1, 31, 32, 34, 35, 36^1, 36^2, 37, 39, 40, 45, 46, 47, 49, 50, 51, 52 STRAIPSNIŲ PAKEITIMO IR 55 STRAIPSN

---

## LIETUVOS RESPUBLIKOS MOKĖJIMO ĮSTAIGŲ ĮSTATYMAS 2009 m. gruodžio 10 d. Nr. XI-549 Vilnius
Citing article, whole:
37 straipsnis. Laikinasis administratorius
1. Priežiūros institucija turi teisę mokėjimo įstaigai paskirti laikinąjį administratorių. Laikinuoju administratoriumi gali būti paskirtas juridinis ar fizinis asmuo. Laikinuoju administratoriumi negali būti paskirtas priežiūros institucijos tarnautojas.
2. Laikinuoju administratoriumi skiriamam fiziniam asmeniui, juridiniam asmeniui ar juridinio asmens vadovui mutatis mutandis taikomi Bankų įstatymo 34 straipsnio 12 ir 13 dalyse nustatyti nepriekaištingos reputacijos reikalavimai ir šio įstatymo 9 straipsnio 3 dalyje nustatyti kvalifikacijos ir patirties reikalavimai, jo neturi saistyti interesų konfliktas, tai yra laikinojo administratoriaus asmeniniai interesai negali prieštarauti mokėjimo įstaigos ar priežiūros institucijos interesams.
3. Laikinojo administratoriaus veiklos sąlygos, funkcijos ir jų apribojimai nustatomi priežiūros institucijos ir laikinojo administratoriaus sudaromoje laikinojo administravimo sutartyje. Tokioje sutartyje turi būti nustatyti priežiūros institucijos įsipareigojimai, susiję su laikinojo administratoriaus veiksmais atlyginant tretiesiems asmenims padarytą žalą. Bet kuriuo atveju laikinasis administratorius neatsako už žalą, atsiradusią dėl veiksmų, atliktų vykdant priežiūros institucijos duotus nurodymus. Tokiu atveju už padarytą žalą, kai yra įstatymuose, reglamentuojančiuose civilinės atsakomybės atsiradimą, nustatytos sąlygos, atsako priežiūros institucija.
4. Laikinasis administratorius savo funkcijoms tinkamai atlikti turi teisę savo nuožiūra pasitelkti padėjėjų ir paslaugų teikėjų (įskaitant teisės, apskaitos, audito, valdymo konsultantus).
5. Atlyginimas ir kitos išlaidos (įskaitant išlaidas paslaugų teikėjams) laikinajam administratoriui ir jo padėjėjams, atsižvelgiant į laikinojo administratoriaus veiklos mastą, kvalifikaciją, veiklos terminus, nustatomi laikinojo administravimo sutartyje. Atlyginimas išmokamas ir išlaidos (įskaitant išlaidas paslaugų teikėjams) apmokamos iš mokėjimo įstaigos lėšų prieš bet kokius kitus mokėjimo įstaigos mokėjimus.
6. Jeigu administruojamai mokėjimo įstaigai iškeliama bankroto byla, mokėjimai laikinajam administratoriui išmokami prieš bet kokius kitus mokėjimo įstaigos mokėjimus. Jeigu mokėjimo įstaiga laikinajam administratoriui nesumoka laiku, laikinajam administratoriui privalo sumokėti priežiūros institucija, kuri turi teisę reikalauti sumokėtų sumų iš mokėjimo įstaigos.
7. Priežiūros institucija, remdamasi proporcingumo principu, priimdama sprendimą skirti laikinąjį administratorių, gali nustatyti, kad:
1) laikinai sustabdomi mokėjimo įstaigos stebėtojų tarybos, valdybos ir administracijos vadovų įgaliojimai ir šių organų įgaliojimus laikinai perima paskirtas laikinasis administratorius. Tokiu atveju šiame punkte nurodytų mokėjimo įstaigos organų atitinkami sprendimai, priimti po sprendimo paskirti laikinąjį administratorių įsigaliojimo dienos, yra negaliojantys ir nevykdytini arba
2) mokėjimo įstaigos stebėtojų tarybos, valdybos ir administracijos vadovų įgaliojimai nesustabdomi, o paskirtas laikinasis administratorius laikinai veikia kartu su šiais mokėjimo įstaigos organais.
8. Priežiūros institucija sprendime dėl laikinojo administratoriaus paskyrimo turi nustatyti laikinojo administratoriaus įgaliojimus, funkcijas, veiksmus, kuriuos laikinasis administratorius gali atlikti tik gavęs išankstinį priežiūros institucijos pritarimą, ir laikinojo administratoriaus paskyrimo terminą.
9. Jeigu laikinasis administratorius skiriamas pagal šio straipsnio 7 dalies 1 punktą, jam gali būti suteikiami kai kurie ar visi šiame įstatyme, kituose teisės aktuose, reglamentuojančiuose įmonių veiklą, ir mokėjimo įstaigos įstatuose nustatyti mokėjimo įstaigos stebėtojų tarybos, valdybos ir administracijos vadovų įgaliojimai. Laikinajam administratoriui gali būti pavedama išsiaiškinti ir įvertinti mokėjimo įstaigos finansinę būklę, vadovauti mokėjimo įstaigos veiklai (arba jos daliai), siekiant išsaugoti arba atkurti mokėjimo įstaigos finansinę būklę ir užtikrinant patikimą ir riziką ribojantį mokėjimo įstaigos veiklos valdymą, ir (arba) atlikti kitas funkcijas.
10. Jeigu laikinasis administratorius skiriamas pagal šio straipsnio 7 dalies 2 punktą, priežiūros institucija sprendime turi nurodyti, kuriuos sprendimus priimti ar kitus veiksmus atlikti mokėjimo įstaigos stebėtojų taryba, valdyba ir administracijos vadovas gali tik gavę išankstinį laikinojo administratoriaus pritarimą. Laikinasis administratorius nesutinka su šių mokėjimo įstaigos organų sprendimais, jeigu jie, jo nuomone, prieštarauja patikimą ir riziką ribojančią mokėjimo įstaigų veiklą reglamentuojantiems teisės aktams ar dėl kitų priežasčių kelia grėsmę mokėjimo įstaigos veiklos stabilumui ir patikimumui arba mokėjimo paslaugų vartotojų interesams.
11. Laikinasis administratorius skiriamas ne ilgesniam negu vienų metų laikotarpiui. Išimtiniais atvejais, kai nustatoma, kad laikinojo administratoriaus skyrimo priežastimi buvusios aplinkybės nėra išnykusios, laikinojo administratoriaus paskyrimo terminas motyvuotu priežiūros institucijos sprendimu gali būti pratęstas vieną kartą ne ilgesniam negu vienų metų laikotarpiui.
12. Priežiūros institucija bet kuriuo metu gali pakeisti sprendimo dėl laikinojo administratoriaus paskyrimo nuostatas, taip pat bet kuriuo metu ir dėl bet kokios priežasties gali atšaukti laikinąjį administratorių. Laikinasis administratorius turi teisę atsistatydinti laikinojo administravimo sutartyje nustatytais atvejais ir tvarka. Jeigu laikinasis administratorius atsistatydina, priežiūros institucija nedelsdama priima sprendimą dėl naujo laikinojo administratoriaus paskyrimo.
13. Apie pagal šio straipsnio 7 dalies 1 punktą priimtą sprendimą paskirti laikinąjį administratorių arba jį atšaukti ne vėliau kaip kitą darbo dieną po sprendimo priėmimo dienos priežiūros institucija raštu praneša mokėjimo įstaigai, Juridinių asmenų registro tvarkytojui ir paskelbia savo interneto svetainėje.
14. Pagal šio straipsnio 7 dalies 1 punktą paskirtas laikinasis administratorius gali sušaukti mokėjimo įstaigos visuotinį akcininkų susirinkimą ir nustatyti tokio susirinkimo darbotvarkę tik gavęs išankstinį priežiūros institucijos pritarimą. Laikinojo administratoriaus paskyrimas taip pat neriboja teisės aktuose, reglamentuojančiuose įmonių veiklą, nustatytų mokėjimo įstaigos akcininkų teisių.
15. Priežiūros institucija gali reikalauti, kad laikinasis administratorius priežiūros institucijos nustatytais terminais jai teiktų informaciją apie mokėjimo įstaigos finansinę būklę ir savo atliktus veiksmus.
16. Laikinasis administratorius privalo savo funkcijas atlikti apdairiai ir sąžiningai. Laikinasis administratorius negali jam suteiktų teisių panaudoti savo asmeniniams ar trečiųjų asmenų poreikiams tenkinti. Laikinojo administratoriaus ir mokėjimo įstaigos, kurią administruoti jis paskirtas, nesieja pasitikėjimo (fiduciariniai) santykiai, jis neturi pareigos veikti mokėjimo įstaigos ir jos akcininkų interesais.

### xb5fe64dc441
Tool says: a time limit has passed.
Details: terminas 2007-12-25 ankstesnis už priėmimo datą 2009-12-10 | limit: 2007-12-25, adopted: 2009-12-10
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS MOKĖJIMO ĮSTAIGŲ ĮSTATYMAS 2009 m. gruodžio 10 d. Nr. XI-549 Vilnius

### x256e41a64e9
Tool says: a time limit has passed.
Details: terminas 2007-12-25 ankstesnis už priėmimo datą 2009-12-10 | limit: 2007-12-25, adopted: 2009-12-10
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS MOKĖJIMO ĮSTAIGŲ ĮSTATYMAS 2009 m. gruodžio 10 d. Nr. XI-549 Vilnius

---

## LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 ST
Citing article, whole:
10 straipsnis. 25 straipsnio pakeitimas
¶1 Pakeisti 25 straipsnį ir jį išdėstyti taip:
¶2 „25 straipsnis. Darbo rinkoje papildomai remiami asmenys
¶3 Darbo rinkoje papildomai remiamais asmenimis laikomi:
>>> 1) bedarbiai, kurie yra darbingo amžiaus asmenys su negalia, kuriems nustatytas iki 25 procentų dalyvumo lygis (iki 2023 m. gruodžio 31 d. – 0–25 procentų darbingumo lygis) arba sunkaus neįgalumo lygis (iki 2023 m. gruodžio 31 d. – sunkus neįgalumo lygis);
>>> 2) bedarbiai, kurie yra darbingo amžiaus asmenys su negalia, kuriems nustatytas 30–40 procentų dalyvumo lygis (iki 2023 m. gruodžio 31 d. – 30–40 procentų darbingumo lygis) arba vidutinio neįgalumo lygis (iki 2023 m. gruodžio 31 d. – vidutinis neįgalumo lygis);
>>> 3) bedarbiai, kurie yra darbingo amžiaus asmenys su negalia, kuriems nustatytas 45–55 procentų dalyvumo lygis (iki 2023 m. gruodžio 31 d. – 45–55 procentų darbingumo lygis) arba lengvo neįgalumo lygis (iki 2023 m. gruodžio 31 d. – lengvas neįgalumo lygis);
4) nekvalifikuoti bedarbiai, kurie nėra įgiję jokios profesinės kvalifikacijos arba jų užsienyje įgyta profesinė kvalifikacija nėra pripažinta įstatymų, reglamentuojančių profesinės kvalifikacijos pripažinimą, nustatyta tvarka, taip pat bedarbiai, kurie neturi jokios neformaliu būdu įgytos kompetencijos, pripažintos įstatymų, reglamentuojančių įgytos kompetencijos pripažinimą, nustatyta tvarka;
5) bedarbiai, kurie paskutinius 6 mėnesius nedirbo pagal darbo sutartį ar darbo santykiams prilygintų teisinių santykių pagrindu arba nebuvo savarankiškai dirbantys asmenys;
6) vyresni kaip 50 metų bedarbiai;
7) 16–24 metų bedarbiai;
8) pirmą kartą darbo veiklą pradedantys bedarbiai, kvalifikaciją įgiję ne daugiau kaip prieš 2 metus;
9) vaiko motina (įmotė) arba tėvas (įtėvis), vaiko globėjas, rūpintojas ir asmenys, faktiškai vieni auginantys vaiką (įvaikį) iki 8 metų arba vaiką (įvaikį) su negalia iki 18 metų, taip pat asmenys, prižiūrintys šeimos narius su negalia, kuriems Asmens su negalia teisių apsaugos agentūros prie Lietuvos Respublikos socialinės apsaugos ir darbo ministerijos (toliau – Asmens su negalia teisių apsaugos agentūra) sprendimu nustatytas individualios pagalbos teikimo išlaidų kompensacijos poreikis;
10) užimti asmenys, kuriems Lietuvos Respublikos darbo kodekso 47 straipsnio 1 dalies 2 punkte nustatytu atveju paskelbta prastova;
>>> 11) darbingo amžiaus asmenys su negalia, kuriems nustatytas iki 25 procentų dalyvumo lygis (iki 2023 m. gruodžio 31 d. – 0–25 procentų darbingumo lygis) arba sunkaus neįgalumo lygis (iki 2023 m. gruodžio 31 d. – sunkus neįgalumo lygis) ir kurie 2022 m. gruodžio 31 d. buvo socialinės įmonės darbuotojai, kurių darbo sutartis su darbdaviu, turėjusiu socialinės įmonės statusą, nenutraukta;
12) darbingo amžiaus asmenys su negalia, kuriems nustatytas 30–40 procentų dalyvumo lygis (iki 2023 m. gruodžio 31 d. – 30–40 procentų darbingumo lygis) arba vidutinio neįgalumo lygis (iki 2023 m. gruodžio 31 d. – vidutinis neįgalumo lygis) ir kurie 2022 m. gruodžio 31 d. buvo socialinės įmonės darbuotojai, kurių darbo sutartis su darbdaviu, turėjusiu socialinės įmonės statusą, nenutraukta;
13) darbingo amžiaus asmenys su negalia, kuriems nustatytas 45–55 procentų dalyvumo lygis (iki 2023 m. gruodžio 31 d. – 45–55 procentų darbingumo lygis) arba lengvo neįgalumo lygis (iki 2023 m. gruodžio 31 d. – lengvas neįgalumo lygis) ir kurie 2022 m. gruodžio 31 d. buvo socialinės įmonės darbuotojai, kurių darbo sutartis su darbdaviu, turėjusiu socialinės įmonės statusą, nenutraukta.“

### x47a1d44ddb5
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-05-16 | limit: 2023-12-31, adopted: 2024-05-16
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 STRAIPSNIŲ, IV SKYRIAUS PAKEITIMO IR ĮSTAT

### x11a6fb3ed73
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-05-16 | limit: 2023-12-31, adopted: 2024-05-16
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 STRAIPSNIŲ, IV SKYRIAUS PAKEITIMO IR ĮSTAT

### x6d48492913b
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-05-16 | limit: 2023-12-31, adopted: 2024-05-16
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 STRAIPSNIŲ, IV SKYRIAUS PAKEITIMO IR ĮSTAT

### xb19bb8072a3
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-05-16 | limit: 2023-12-31, adopted: 2024-05-16
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 STRAIPSNIŲ, IV SKYRIAUS PAKEITIMO IR ĮSTAT

### xac01a687a80
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-05-16 | limit: 2023-12-31, adopted: 2024-05-16
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 STRAIPSNIŲ, IV SKYRIAUS PAKEITIMO IR ĮSTAT

### x312409e02b3
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-05-16 | limit: 2023-12-31, adopted: 2024-05-16
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 STRAIPSNIŲ, IV SKYRIAUS PAKEITIMO IR ĮSTAT

### x1a98ac1b2ab
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-05-16 | limit: 2023-12-31, adopted: 2024-05-16
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 STRAIPSNIŲ, IV SKYRIAUS PAKEITIMO IR ĮSTAT

### xc07c137affa
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-05-16 | limit: 2023-12-31, adopted: 2024-05-16
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 STRAIPSNIŲ, IV SKYRIAUS PAKEITIMO IR ĮSTAT

---

## Lietuvos Respublikos pilietybės įstatymas
Citing article, whole:
2 straipsnis. Pagrindinės šio įstatymo sąvokos
1. Asmuo be pilietybės – asmuo, kuris nėra jokios valstybės pilietis.
1^1. Asmuo, iki 1940 m. birželio 15 d. turėjęs Lietuvos Respublikos pilietybę, – asmuo, bet kuriuo metu iki 1940 m. birželio 15 d. turėjęs Lietuvos Respublikos pilietybę. Ši sąvoka neapima asmenų, kurie Lietuvos Respublikos pilietybės neteko atlikus Lietuvos Respublikos įstatymuose nustatytas privalomas procedūras ir dėl kurių yra priimti Lietuvos Respublikos įstatymuose numatyti sprendimai dėl Lietuvos Respublikos pilietybės netekimo.
2. Asmuo, ištremtas iš okupuotos Lietuvos Respublikos iki 1990 m. kovo 11 d., – iki 1940 m. birželio 15 d. Lietuvos Respublikos pilietybę turėjęs asmuo ar jo palikuonis, kurie 1940 m. birželio 15 d. – 1990 m. kovo 11 d. okupacinių režimų institucijų arba teismų sprendimais buvo prievarta iškeldinti iš Lietuvos dėl pasipriešinimo okupaciniams režimams, politinių, socialinių ar kilmės motyvų.
3. Asmuo, išvykęs iš Lietuvos iki 1990 m. kovo 11 d., – iki 1940 m. birželio 15 d. Lietuvos Respublikos pilietybę turėjęs asmuo ar jo palikuonis, iki 1990 m. kovo 11 d. išvykę iš dabartinės Lietuvos Respublikos teritorijos nuolat gyventi į kitą valstybę, jeigu 1990 m. kovo 11 d. jų nuolatinė gyvenamoji vieta buvo ne Lietuvoje. Ši sąvoka neapima asmenų, kurie po 1940 m. birželio 15 d. išvyko iš Lietuvos teritorijos į buvusią Sovietų Sąjungos teritoriją.
4. Kitos valstybės pilietis – asmuo, turintis kitos valstybės, ne Lietuvos Respublikos, pilietybę.
5. Kitos valstybės tarnyba – tarnyba, kai kitos valstybės institucijose einamos tos valstybės politiko, pareigūno ar kitos pareigos, susijusios su teisingumo ar viešojo administravimo funkcijų įgyvendinimu, ir toms pareigoms eiti reikalaujama turėti tos valstybės pilietybę ir (ar) duoti priesaiką tai valstybei. Kitos valstybės tarnyba apima karo tarnybą ir kitokią statutinę tarnybą. Kitos valstybės tarnyba neapima politiko pareigų vietos savivaldos institucijose, į kurias Lietuvos Respublikos pilietis gali būti renkamas pagal Europos Sąjungos teisę.
6. Lietuvių kilmės asmuo – asmuo, kurio tėvai ar seneliai arba vienas iš tėvų ar senelių yra ar buvo lietuviai ir kuris pats laiko save lietuviu ir deklaruoja tai rašytiniu pareiškimu.
7. Lietuvos Respublikos piliečio palikuonis – iki 1940 m. birželio 15 d. Lietuvos Respublikos pilietybę turėjusio asmens vaikas, vaikaitis ar provaikaitis.
8. Lietuvos Respublikos pilietybė – asmens nuolatinis teisinis ryšys su Lietuvos Respublika, grindžiamas abipusėmis teisėmis ir pareigomis.
9. Lietuvos Respublikos pilietis – asmuo, turintis Lietuvos Respublikos pilietybę.
10. Lietuvos Respublikos pilietybės atkūrimas – teisės atkurti Lietuvos Respublikos pilietybę įgyvendinimas šio įstatymo nustatytais pagrindais ir tvarka.
11. Lietuvos Respublikos pilietybės grąžinimas – Lietuvos Respublikos pilietybės grąžinimas asmeniui, kuris yra netekęs turėtos Lietuvos Respublikos pilietybės.
11^1. Lietuvos Respublikos pilietybės išsaugojimas – Lietuvos Respublikos pilietybės išlaikymas ypatingų nuopelnų Lietuvos valstybei turinčiam Lietuvos Respublikos piliečiui, įgijusiam kitos valstybės pilietybę.
12. Lietuvos Respublikos pilietybės suteikimas – Lietuvos Respublikos pilietybės suteikimas natūralizacijos, supaprastinta ar išimties tvarka.
13. Lietuvos Respublikos pilietybės suteikimas natūralizacijos tvarka – Lietuvos Respublikos pilietybės suteikimas asmeniui, atitinkančiam šiame įstatyme nustatytas Lietuvos Respublikos pilietybės suteikimo sąlygas.
14. Lietuvos Respublikos pilietybės suteikimas supaprastinta tvarka – Lietuvos Respublikos pilietybės suteikimas netaikant natūralizacijos sąlygų lietuvių kilmės asmeniui, kuris nėra buvęs Lietuvos Respublikos piliečiu.
15. Lietuvos Respublikos pilietybės suteikimas išimties tvarka – Lietuvos Respublikos pilietybės suteikimas ypatingų nuopelnų Lietuvos valstybei turinčiam kitos valstybės piliečiui ar asmeniui be pilietybės, kurie yra integravęsi į Lietuvos visuomenę, netaikant natūralizacijos sąlygų.
16. Prašymai dėl Lietuvos Respublikos pilietybės – prašymai dėl Lietuvos Respublikos pilietybės atkūrimo, suteikimo, atsisakymo, grąžinimo, išsaugojimo.
>>> 17. Teisė atkurti Lietuvos Respublikos pilietybę – iki 1940 m. birželio 15 d. turėjusio Lietuvos Respublikos pilietybę asmens ir jo palikuonių teisė atkurti Lietuvos Respublikos pilietybę šio įstatymo nustatyta tvarka.
18. Teisėtas nuolatinis gyvenimas Lietuvos Respublikoje – kitos valstybės piliečio ar asmens be pilietybės, turinčių įstatymų nustatytą dokumentą, suteikiantį ar patvirtinantį teisę gyventi Lietuvos Respublikoje, gyvenimas Lietuvos Respublikoje be pertraukos šiame įstatyme nustatytą laiką. Laikoma, kad asmuo gyvena Lietuvos Respublikoje be pertraukos vienus metus, jeigu jis per tuos metus yra gyvenęs Lietuvos Respublikoje ne mažiau kaip šešis mėnesius. Asmens pragyventą laikotarpį Lietuvos Respublikoje nutraukia teismo paskirtos laisvės atėmimo bausmės atlikimo laikas.

### x3e6d0956959
Tool says: a time limit has passed.
Details: terminas 1940-06-15 ankstesnis už priėmimo datą 2010-12-02 | limit: 1940-06-15, adopted: 2010-12-02
Adopted / register number of the citing law: Lietuvos Respublikos pilietybės įstatymas

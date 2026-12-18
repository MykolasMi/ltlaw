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

## Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymas
Citing article, long: the part in question whole, the rest shortened:
38 straipsnis. Atsinaujinančių išteklių kuro ir kuro iš perdirbtų neatsinaujinančių išteklių atliekų tvarumo ir išmetamųjų šiltnamio efektą sukeliančių dujų kiekio sumažėjimo kriterijai
1. Atsinaujinančių išteklių kuras ir kuras iš perdirbtų neatsinaujinančių išteklių atliekų šio įstatymo 37 straipsnio 1 dalyje nurodytais tikslais turi atitikti šio strai […]
2. Išmetamųjų šiltnamio efektą sukeliančių dujų, susidarančių dėl biodegalų ir skystųjų bioproduktų naudojimo, kiekis, palyginti su išmetamųjų dujų, susidarančių dėl iška […]
1) mažiausiai 50 procentų, jeigu biodegalai ir transporto sektoriuje naudojamos biodujos ir skystieji bioproduktai pagaminti įrenginiuose, kurie pradėti eksploatuoti iki  […]
2) mažiausiai 60 procentų, jeigu biodegalai ir transporto sektoriuje naudojamos biodujos ir skystieji bioproduktai pagaminti įrenginiuose, kurie pradėti eksploatuoti nuo  […]
3) mažiausiai 65 procentais, kai biodegalai, transporto sektoriuje naudojamos biodujos ir skystieji bioproduktai pagaminti įrenginiuose, kurie pradėti eksploatuoti nuo 20 […]
4) mažiausiai 70 procentų, kai elektros energija, šilumos ir vėsumos energija pagaminta įrenginiuose, kurie naudoja biomasės kurą ir kurie pradėti eksploatuoti nuo 2021 m […]
3. Išmetamųjų šiltnamio efektą sukeliančių dujų, susidarančių dėl iš atsinaujinančių energijos išteklių pagaminto nebiologinės kilmės kuro ir kuro iš perdirbtų neatsinauj […]
4. Laikoma, kad biodegalų, skystųjų bioproduktų, transporto sektoriuje naudojamų biodujų ir energijos iš atsinaujinančių išteklių gamybos įrenginiai yra pradėti eksploatu […]
5. Šio straipsnio 2 ir 3 dalyje nurodytas išmetamųjų šiltnamio efektą sukeliančių dujų kiekio sumažėjimas dėl biodegalų, transporto sektoriuje naudojamų biodujų, atsinauj […]
6. Biodegalai, skystieji bioproduktai ir biomasės kuras neturi būti pagaminti iš žaliavos, gautos užauginus žaliavai skirtus augalus labai didelės biologinės įvairovės že […]
1) pirmykštis miškas, sengirė ir kitos miškingos vietovės, tai yra miškas ir kitos miškingos vietovės, kuriose auga vietinės rūšys ir nėra aiškiai matomų žmogaus veiklos  […]
2) didelės biologinės įvairovės miškas ir kita medžiais apsodinta žemė, kurioje gausu rūšių ir kuri nėra nuniokota arba kuri Vyriausybės įgaliotos institucijos yra pripaž […]
3) vietovės, nustatytos pagal konkrečios valstybės teisės aktus arba Vyriausybės įgaliotos institucijos pripažintos saugomomis gamtos apsaugos tikslais, arba saugomos vie […]
4) daugiau kaip vieno hektaro didelės biologinės įvairovės natūralios pievos, tai yra pievos, kurios išliktų pievomis ir be žmogaus įsikišimo ir kuriose išlikusi natūrali […]
5) daugiau kaip vieno hektaro didelės biologinės įvairovės nenatūralios pievos, tai yra pievos, kurios neišliktų pievomis be žmogaus įsikišimo ir kurios pasižymi rūšių įv […]
6) viržynai;
7) jeigu šio straipsnio 10 dalies 6 ir 7 punktuose nustatytos sąlygos netenkinamos, šios dalies 1, 2, 4 ir 5 punktai taip pat taikomi biodegalams, skystiesiems bioprodukt […]
7. Biodegalai, skystieji bioproduktai ir biomasės kuras neturi būti pagaminti iš žaliavų, gautų iš žemės, kurioje yra didelės anglies sankaupos, tai yra iš žemės, kuriai  […]
1) šlapžemė, tai yra žemė, kuri nuolat arba didelę metų dalį yra apsemta arba permirkusi;
2) ištisai mišku apaugusi vietovė, tai yra žemė, kurioje daugiau kaip vieno hektaro plote medžiai aukštesni negu 5 metrai, o medžių lajos projekcija apima daugiau kaip 30 […]
3) žemė, kurioje daugiau kaip vieno hektaro plote medžiai aukštesni negu 5 metrai, o medžių lajos projekcija apima nuo 10 iki 30 procentų žemės ploto, arba žemė, kurioje  […]
4) jeigu šio straipsnio 10 dalies 6 ir 7 punktuose nustatytos sąlygos netenkinamos, šios dalies 1 punktas ir šio straipsnio 8 dalis taip pat taikomi biodegalams, skysties […]
8. Šio straipsnio 7 dalies nuostatos netaikomos, jeigu žaliavų gavimo laikotarpiu žemei taikytas toks pat apibūdinimas kaip ir 2008 m. sausio mėnesį.
9. Biodegalai, skystieji bioproduktai ir biomasės kuras neturi būti pagaminti iš žaliavų, užaugintų žemėje, kuri 2008 m. sausio mėnesį buvo durpynas, išskyrus atvejus, ka […]
10. Miško biomasė, naudojama kaip žaliava biodegalams, biomasės kurui ar skystiesiems bioproduktams gaminti, turi būti paruošta teritorijoje, kuriai taikomi teisės aktai ir stebėsenos sistemos, užtikrinantys:
1) miško kirtimų teisėtumą;
2) miško kirtaviečių atkūrimą;
3) vietovių, nustatytų pagal tarptautinius ar konkrečios valstybės teisės aktus arba Valstybinės saugomų teritorijų tarnybos prie Aplinkos ministerijos sprendimu, tarp jų šlapžemių, pievų, pelkių viržynų ir durpynų, biologinės įvairovės išsaugojimą ir apsaugą nuo buveinių naikinimo;
4) kirtimų vykdymą atsižvelgiant į dirvožemio kokybės išlaikymą ir biologinės įvairovės išsaugojimą pagal tvaraus ir subalansuoto miškų ūkio principus, nurodytus Lietuvos Respublikos miškų įstatyme, siekiant išvengti neigiamo poveikio – vengti rauti kelmus ir šaknis, alinti pirmykščius miškus ir sengires ar juos paversti miško želdiniais, kirsti pažeidžiamuose dirvožemiuose augantį medyną, kirtimus vykdyti laikantis didžiausio leistino pagrindinių plynųjų ir atvejinių miško kirtimų biržėms nustatytų ploto ir pločių reikalavimų, taikant vietos ir ekologijos požiūriu priimtinas paliktinos negyvos medienos gavybos ribines vertes ir laikantis reikalavimų naudoti medienos ruošos sistemas, kuriomis kuo labiau mažinamas neigiamas poveikis dirvožemio kokybei, įskaitant dirvožemio tankinimą, biologinei įvairovei bei buveinėms;
5) kad atliekami miško kirtimai išlaikytų ar didintų miško produktyvumą;
6) kad miškai, kuriuose kertama miško biomasė, neaugtų žemėje, kuriai taikomi šio straipsnio 6 dalies 1, 2, 4, 5 ir 6 punktuose, 7 dalies 1 punkte ir 9 dalyje nurodyti apibūdinimai ir sąlygos;
7) kad biodegalų, skystųjų bioproduktų ir biomasės kuro gamintojai, naudojantys miško biomasę, audito, atliekamo pagal šio įstatymo 37 straipsnio 7 dalį, 39^4 straipsnio 2 dalį ir 39^5 straipsnio 3 dalį, metu pateiktų pareiškimą, grindžiamą įmonės lygmens vidaus procesais, patikinantį, kad biodegalų, skystųjų bioproduktų ir biomasės kuro gamybai naudojama miško biomasė nėra gaunama iš šios dalies 6 punkte nurodytų žemės plotų.
>>> 11. Jeigu šio straipsnio [[10 dalyje]] nurodytų teisės aktų ir stebėsenos sistemų nėra, teritorijose, kuriose ruošiama miško biomasė kaip žaliava biomasės kuro, biodegalų ar skystųjų bioproduktų gamybai, turi būti įdiegtos valdymo sistemos, kurios užtikrina:
1) miško kirtimų teisėtumą;
2) miško kirtaviečių atkūrimą;
3) vietovių, nustatytų pagal tarptautinius ar konkrečios valstybės teisės aktus arba Valstybinės saugomų teritorijų tarnybos prie Aplinkos ministerijos sprendimu, tarp jų šlapžemių, pievų, viržynų ir durpynų, biologinės įvairovės išsaugojimą ir apsaugą nuo buveinių naikinimo, išskyrus atvejus, kai pateikiama įrodymų, kad žaliavos derliaus nuėmimas neturi neigiamo poveikio aplinkai;
4) kirtimų vykdymą atsižvelgiant į dirvožemio kokybės išlaikymą ir biologinės įvairovės išsaugojimą pagal tvaraus ir subalansuoto miškų ūkio principus, nurodytus Miškų įstatyme, siekiant išvengti neigiamo poveikio – vengti rauti kelmus ir šaknis, alinti pirmykščius miškus ir sengires ar juos paversti miško želdiniais, kirsti pažeidžiamuose dirvožemiuose augantį medyną, kirtimus vykdyti laikantis didžiausio leistino pagrindinių plynųjų ir atvejinių miško kirtimų biržėms nustatytų ploto ir pločių reikalavimų, taikant vietos ir ekologijos požiūriu priimtinus paliktinos negyvos medienos kiekius ir laikantis reikalavimų naudoti medienos ruošos sistemas, kuriomis kuo labiau mažinamas neigiamas poveikis dirvožemio kokybei, įskaitant dirvožemio tankinimą, ir biologinei įvairovei bei buveinėms;
5) kad atliekami miško kirtimai išlaikytų ar didintų miško produktyvumą.
12. Miško biomasė, naudojama kaip žaliava biomasės kurui, biodegalams ar skystiesiems bioproduktams gaminti, turi būti paruošta teritorijoje ar ekonominės integracijos re […]
1) yra 2015 m. Paryžiaus susitarimo (toliau – Paryžiaus susitarimas) šalis;
2) pagal 1992 m. Jungtinių Tautų bendrąją klimato kaitos konvenciją yra pateikusi numatomus įgyvendinti nacionaliniu lygmeniu nustatomus įpareigojančius veiksmus, kurie a […]
3) pagal Paryžiaus susitarimo 5 straipsnį yra priimti nacionaliniai arba kiti biomasės paruošimą reglamentuojantys teisės aktai, kuriais saugomos ir didinamos anglies san […]
13. Nesant atitikties šio straipsnio 12 dalyje nurodytiems kriterijams, teritorijose, kuriose ruošiama miško biomasė kaip žaliava biomasės kuro, biodegalų ir skystųjų bio […]
14. Nustatant didelę netiesioginio žemės paskirties naudojimo keitimo riziką keliančias pradines žaliavas, kurių auginimo teritorija plečiama į teritorijas, kuriose yra d […]

Cited place: in the same article, shown above.

OLDER EDITION (2025-06-01) of the cited article:
38 straipsnis. Biodegalų ir skystųjų bioproduktų tvarumo ir išmetamųjų šiltnamio efektą sukeliančių dujų kiekio sumažėjimo kriterijai
1. Biodegalai ir skystieji bioproduktai šio įstatymo 37 straipsnio 1 dalyje nurodytais tikslais turi atitikti šio straipsnio 2, 4, 5, 7, 8, 9, 10, 11 ir 12 dalyse nustaty […]
2. Išmetamųjų šiltnamio efektą sukeliančių dujų, susidarančių dėl biodegalų ir skystųjų bioproduktų naudojimo, kiekis, palyginti su išmetamųjų dujų, susidarančių dėl iška […]
1) mažiausiai 50 procentų, jeigu biodegalai ir transporto sektoriuje naudojamos biodujos ir skystieji bioproduktai pagaminti įrenginiuose, kurie pradėti eksploatuoti iki  […]
2) mažiausiai 60 procentų, jeigu biodegalai ir transporto sektoriuje naudojamos biodujos ir skystieji bioproduktai pagaminti įrenginiuose, kurie pradėti eksploatuoti laik […]
3) mažiausiai 65 procentais, kai biodegalai, transporto sektoriuje naudojamos biodujos ir skystieji bioproduktai pagaminti įrenginiuose, kurie pradėti eksploatuoti nuo 20 […]
4) mažiausiai 70 procentų, kai elektros energija, šilumos ir vėsumos energija pagaminta įrenginiuose, kurie naudoja biomasės kurą ir kurie pradėti eksploatuoti nuo 2021 m […]
3. Šio straipsnio 2 dalyje nurodytas išmetamųjų šiltnamio efektą sukeliančių dujų kiekio sumažėjimas dėl biodegalų, transporto sektoriuje naudojamų biodujų ir skystųjų bi […]
4. Biodegalai ir skystieji bioproduktai neturi būti pagaminti iš žaliavos, gautos užauginus žaliavai skirtus augalus labai didelės biologinės įvairovės žemėje, tai yra že […]
1) pirmykštis miškas ir kitos miškingos vietovės, tai yra miškas ir kitos miškingos vietovės, kuriose auga vietinės rūšys ir nėra aiškiai matomų žmogaus veiklos požymių,  […]
2) labai didelės biologinės įvairovės miškas ir kita medžiais apsodinta žemė, kurioje gausu rūšių ir kuri nėra nuniokota arba kuri Vyriausybės įgaliotos institucijos yra  […]
3) vietovės, nustatytos pagal konkrečios valstybės teisės aktus arba Vyriausybės įgaliotos institucijos pripažintos saugomomis gamtos apsaugos tikslais, arba saugomos vie […]
4) daugiau kaip vieno hektaro labai didelės biologinės įvairovės natūralios pievos, tai yra pievos, kurios išliktų pievomis ir be žmogaus įsikišimo ir kuriose išlikusi na […]
5) daugiau kaip vieno hektaro labai didelės biologinės įvairovės nenatūralios pievos, tai yra pievos, kurios neišliktų pievomis be žmogaus įsikišimo ir kurios pasižymi rū […]
5. Biodegalai ir skystieji bioproduktai neturi būti pagaminti iš žaliavų, gautų iš žemės, kurioje yra didelės anglies sankaupos, tai yra iš žemės, kuriai 2008 m. sausio m […]
1) šlapžemė, tai yra žemė, kuri nuolat arba didelę metų dalį yra apsemta arba permirkusi;
2) ištisai mišku apaugusi vietovė, tai yra žemė, kurioje daugiau kaip vieno hektaro plote medžiai aukštesni negu 5 metrai, o medžių lajos projekcija apima daugiau kaip 30 […]
3) žemė, kurioje daugiau kaip vieno hektaro plote medžiai aukštesni negu 5 metrai, o medžių lajos projekcija apima nuo 10 iki 30 procentų žemės ploto, arba žemė, kurioje  […]
6. Šio straipsnio 5 dalies nuostatos netaikomos, jeigu žaliavų gavimo laikotarpiu žemei taikytas toks pat apibūdinimas kaip ir 2008 m. sausio mėnesį.
7. Biodegalai ir skystieji bioproduktai neturi būti pagaminti iš žaliavų, užaugintų žemėje, kuri 2008 m. sausio mėnesį buvo durpynas, išskyrus atvejus, kai pateikiama įro […]
8. Miško biomasė, naudojama kaip žaliava biodegalams ar skystiesiems bioproduktams gaminti, turi būti paruošta teritorijoje, kuriai taikomi teisės aktai ir stebėsenos sis […]
1) miško kirtimų teisėtumą;
2) kirtaviečių miško atkūrimą;
3) vietovių, nustatytų pagal tarptautinius ar konkrečios valstybės teisės aktus arba Valstybinės saugomų teritorijų tarnybos prie Aplinkos ministerijos sprendimu, tarp jų […]
4) kirtimų vykdymą atsižvelgiant į dirvožemio kokybės ir biologinės įvairovės išsaugojimą;
5) kad atliekami miško kirtimai išlaikytų ar didintų miško produktyvumą.
9. Jeigu šio straipsnio 8 dalyje nurodytų teisės aktų ir stebėsenos sistemų nėra, teritorijose, kuriose ruošiama miško biomasė kaip žaliava biodegalų ar skystųjų bioprodu […]
1) miško kirtimų teisėtumą;
2) kirtaviečių miško atkūrimą;
3) vietovių, nustatytų pagal tarptautinius ar konkrečios valstybės teisės aktus arba Valstybinės saugomų teritorijų tarnybos prie Aplinkos ministerijos sprendimu, tarp jų […]
4) kirtimų vykdymą atsižvelgiant į dirvožemio kokybės ir biologinės įvairovės išsaugojimą;
5) kad atliekami miško kirtimai išlaikytų ar didintų miško produktyvumą.
10. Miško biomasė, naudojama kaip žaliava biodegalams ar skystiesiems bioproduktams gaminti, turi būti paruošta teritorijoje ar ekonominės integracijos regioninėje organizacijoje, kuri atitinka šiuos žemės paskirties, žemės paskirties keitimo ir miškininkystės kriterijus:
1) yra Paryžiaus susitarimo, ratifikuoto Lietuvos Respublikos įstatymu „Dėl Paryžiaus susitarimo, priimto pagal Jungtinių Tautų Bendrąją klimato kaitos konvenciją, ratifikavimo“ (toliau – Paryžiaus susitarimas), šalis;
2) pagal Jungtinių Tautų Bendrąją klimato kaitos konvenciją, ratifikuotą Lietuvos Respublikos Seimo 1995 m. vasario 23 d. nutarimu Nr. I-812 „Dėl Jungtinių Tautų Bendrosios klimato kaitos konvencijos ratifikavimo“, yra pateikusi numatomus įgyvendinti nacionaliniu lygmeniu nustatomus įpareigojančius veiksmus, kurie apima žemės ūkio, miškininkystės ir žemės naudojimo išmetamųjų šiltnamio efektą sukeliančių dujų kiekio sumažinimą ir absorbavimą ir užtikrina, kad bet kuris anglies sankaupų, susijusių su paruošta biomase, pokytis būtų įskaičiuojamas į valstybės įsipareigojimą mažinti arba apriboti išmetamųjų šiltnamio efektą sukeliančių dujų kiekį, kaip numatyta nacionaliniu lygmeniu nustatytuose įpareigojančiuose veiksmuose;
3) pagal Paryžiaus susitarimo 5 straipsnį yra priimti nacionaliniai arba kiti biomasės paruošimą reglamentuojantys teisės aktai, kuriais saugomos ir didinamos anglies sankaupos ir absorbentai ir kuriuose pateikiami įrodymai, kad deklaruojamas žemės paskirties, žemės paskirties keitimo ir miškininkystės sektoriuje išmetamųjų šiltnamio efektą sukeliančių dujų kiekis neviršija absorbuojamo tokių dujų kiekio.
11. Nesant atitikties šio straipsnio 10 dalyje nurodytiems kriterijams, teritorijose, kuriose ruošiama miško biomasė kaip žaliava biodegalų ir skystųjų bioproduktų gamyba […]
12. Nustatant didelę netiesioginio žemės paskirties naudojimo keitimo riziką keliančias pradines žaliavas, kurių auginimo teritorija plečiama į teritorijas, kuriose yra d […]

### 8e75cd6b5691
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „10 dalyje“ veda į  atsinaujinančių išteklių energetikos įstatymas 38 str. 10 d., bet tekstas, kuris ten buvo 2025-06-01 redakcijoje, dabar yra 38 str. 12 d.
Reference: „10 dalyje“ at 38 str. 11 d.
Adopted / register number of the citing law: Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymas

---

## Lietuvos Respublikos įstatymas dėl užsieniečių teisinės padėties
Citing article, whole:
6^1 straipsnis. Reikalavimai užsieniečio sveikatos draudimui
>>> ¶1 Užsieniečio sveikatos draudimas, kai pagal šio Įstatymo reikalavimus jį turi turėti užsienietis, atvykstantis į Lietuvos Respubliką ar siekiantis joje apsigyventi, turi garantuoti būtinosios medicinos pagalbos, kaip ji apibrėžiama Lietuvos Respublikos sveikatos sistemos įstatyme, išlaidų ir išlaidų, galinčių atsirasti dėl užsieniečio grąžinimo į užsienio valstybę dėl sveikatos priežasčių (transportavimo, įskaitant asmens sveikatos priežiūros specialisto (specialistų) palydą), apmokėjimą ir galioti visą užsieniečio buvimo ar gyvenimo Lietuvos Respublikoje laikotarpį.

### e7ce92f81f65
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „turi garantuoti būtinosios medicinos pagalbos“ apibrėžiama pagal  sveikatos sistemos įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta
A possible definition in the cited law: ['heading', '17 str.']
Every line of the cited law that uses the term in a defining sentence: 4. Greitosios medicinos pagalbos paslaugos – Greitosios medicinos pagalbos tarnybos teikiamos asmens sveikatos priežiūros paslaugos, siekiant laiku suteikti pacientui reikalingą medicinos pagalbą jo buvimo vietoje ir prireikus transportuoti sergantį ar sužeistą pacientą į asmens sveikatos priežiūros įstaigą. Greitosios medicinos pagalbos paslaugos laikomos paslaugomis, skirtomis gyvybei gelbėti ir išsaugoti. | 4^1. Ilgalaikis paciento sveikatos būklės stebėjimas – reguliarus paciento, kuriam diagnozuota sveikatos apsaugos ministro patvirtintame sąraše nurodyta lėtinė liga ir kuriam dėl tos lėtinės ligos ar jos paūmėjimo baigtos teikti stacionarinės aktyviojo gydymo asmens sveikatos priežiūros paslaugos arba specializuotos ambulatorinės asmens sveikatos priežiūros paslaugos, sveikatos būklės stebėjimas, kurį sveikatos apsaugos ministro nustatytu periodiškumu ir tvarka vykdo gydytojas specialistas, pagal poreikį skirdamas pacientui tyrimus ir (ar) gydymą ir teikdamas rekomendacijas šeimos medicinos pa […] | 6. Medicinos priemonės techninės būklės tikrinimas – medicinos priemonių naudojimą reglamentuojančių teisės aktų ir medicinos priemonės gamintojo nustatyta tvarka ir terminais atliekama privaloma medicinos priemonės apžiūra, taip pat visų medicinos priemonės parametrų patikrinimas ir jos saugos bandymai. | 7. Medicinos priemonių rinkos subjektai – medicinos priemonių gamintojai, jų įgaliotieji atstovai, importuotojai, platintojai ir sveikatos priežiūros įstaigos, taip pat procedūrinius rinkinius ir (arba) sistemas surenkantys ir (arba) sterilizuojantys asmenys. | 8. Medicinos priemonių rinkos subjektų veikla – veikla, kuriai taikomi medicinos priemonių saugą, kokybę, veikimą, naudojimą, pateikimą rinkai, tiekimą, atitikties įvertinimą, klinikinių tyrimų ir veiksmingumo tyrimų atlikimą reglamentuojantys teisės aktai. | 8^1. Paciento pavėžėjimas – paciento nuvežimo į Lietuvos nacionalinės sveikatos sistemos asmens sveikatos priežiūros įstaigą ir (ar) parvežimo iš jos, taip pat paciento pervežimo tarp skirtingų Lietuvos nacionalinės sveikatos sistemos asmens sveikatos priežiūros įstaigų, kai pacientui nereikalinga skubioji medicinos pagalba, paslauga.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl užsieniečių teisinės padėties

---

## Lietuvos Respublikos akcinių bendrovių įstatymas
Citing article, whole:
50 straipsnis.
1. Akcinės bendrovės ir uždarosios akcinės bendrovės turi pataisyti savo įstatus pagal šį įstatymą ir įregistruoti juos per 9 mėnesius nuo šio įstatymo įsigaliojimo Įmonių rejestro įstatymo nustatyta tvarka. Per šį laiką neperregistravusios įstatų bendrovės likviduojamos Lietuvos Respublikos Vyriausybės nustatyta tvarka.
2. Akcinės bendrovės ir uždarosios akcinės bendrovės, kurių įstatinis kapitalas mažesnis už šio įstatymo nustatytą minimalų dydį, per 2 metus nuo įstatymo paskelbimo turi atitinkamai padidinti bendrovės įstatinį kapitalą. Bendrovės, neįvykdžiusios šio reikalavimo, turi būti reorganizuotos arba likviduotos Lietuvos Respublikos įstatymų nustatyta tvarka.
3. Valstybinės ir valstybinės akcinės įmonės, išskyrus valstybines įmones, kurių Lietuvos Respublikos Vyriausybė nenumato iki 2000 metų nei akcionuoti, nei privatizuoti, taip pat individualios (personalinės) įmonės, kurioms suteiktos juridinio asmens teisės, turi būti reorganizuotos į bendroves Lietuvos Respublikos Vyriausybės nustatyta tvarka ir per 9 mėnesius nuo šio įstatymo įsigaliojimo įregistruotos Lietuvos Respublikos įmonių rejestre. Nurodytas laikas įmonėms, tęsiančioms privatizavimą pagal Valstybinio turto pirminio privatizavimo įstatymą, skaičiuojamas nuo jų privatizavimo termino pabaigos. Lietuvos Respublikos Vyriausybė turi parengti ir iki 1994 m. lapkričio 1 d. pateikti Seimui tvirtinti tokių įmonių sąrašą (nurodydama įstatinį kapitalą) ir Lietuvos Respublikos valstybės ir savivaldybių įmonių įstatymo projektą.
4. Lietuvos Respublikoje įregistruoto komercinio (akcinio) banko akcijų bendra vertė kitose bendrovėse, išskyrus komercinius (akcinius) bankus ir tiesiogiai bankus aptarnaujančias bendroves, negali būti didesnė kaip 10 procentų banko pagrindinio kapitalo, įregistruoto Lietuvos banke.
5. Lietuvos Respublikos akcinių bendrovių įstatymą (Žin., 1990, Nr. 24-594; 1993, Nr. 52-996, Nr. 62-1169) pripažinti netekusiu galios.
6. Neteko galios 1994-12-31.
6. Lietuvos Respublikos valstybinių įmonių įstatymas (Žin., 1990, Nr. 30-709; 1991, Nr. 4-107; 1992, Nr. 30-914; 1993, Nr. 31-710, Nr. 32-730, Nr. 49-963, Nr. 52-995, Nr. 62-1169) galioja tik valstybinėms įmonėms, kurios įrašytos šio straipsnio trečiojoje dalyje nustatytame įmonių sąraše.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS ALGIRDAS BRAZAUSKAS
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Dėl Lietuvos Respublikos akcinių bendrovių įstatymo pakeitimo
2.
Lietuvos Respublikos Seimas, Įstatymas
Dėl Lietuvos Respublikos akcinių bendrovių įstatymo papildymo
3.
Lietuvos Respublikos Seimas, Įstatymas
Dėl Lietuvos Respublikos akcinių bendrovių įstatymo 50 straipsnio pakeitimo ir papildymo
4.
Lietuvos Respublikos Seimas, Įstatymas
Dėl Lietuvos Respublikos akcinių bendrovių įstatymo pakeitimo ir papildymo
5.
Lietuvos Respublikos Seimas, Įstatymas
Dėl Lietuvos Respublikos akcinių bendrovių įstatymo 45 straipsnio laikino papildymo
6.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos akcinių bendrovių įstatymo 20, 45 straipsnių pakeitimo ir papildymo laikinasis įstatymas
7.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos akcinių bendrovių įstatymo 20 ir 27 straipsnių pakeitimo ir papildymo įstatymas
8.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos akcinių bendrovių įstatymo 43 straipsnio papildymo įstatymas
9.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos akcinių bendrovių įstatymo 10 ir 11 straipsnių papildymo įstatymas
10.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos akcinių bendrovių įstatymo pakeitimo ir papildymo įstatymas
11.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos akcinių bendrovių įstatymo 13 straipsnio papildymo įstatymas
12.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos akcinių bendrovių įstatymo 13 straipsnio pakeitimo įstatymas
13.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos akcinių bendrovių įstatymo 43 ir 45 straipsnių pakeitimo įstatymas
14.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos akcinių bendrovių įstatymo 24 ir 26 straipsnių papildymo įstatymas
15.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos akcinių bendrovių įstatymo 10, 20, 37, 37(1), 43, 45 straipsnių pakeitimo ir papildymo įstatymas

### 3af29300db92
Tool says: two units in force carry the same number.
Details: level: part; number(s) printed twice: ['6']
Adopted / register number of the citing law: Lietuvos Respublikos akcinių bendrovių įstatymas

---

## Lietuvos Respublikos teismų įstatymas
Citing article, whole:
122 straipsnis. Teisėjų garbės teismas
1. Teisėjų garbės teismas – teisėjų drausmės bylas ir teisėjų prašymus dėl teisėjo garbės gynimo nagrinėjanti teismų savivaldos institucija.
>>> 2. Teisėjų garbės teismas sudaromas Teisėjų tarybos įgaliojimų laikui iš dešimties narių. Į Teisėjų garbės teismo narius du kandidatus skiria Respublikos Prezidentas, du kandidatus – Seimo Pirmininkas, šešis kandidatus – Teisėjų taryba. Respublikos Prezidentas ir Seimo Pirmininkas Teisėjų garbės teismo nariais skiria visuomenės atstovus. Po vieną narį iš Aukščiausiojo Teismo, Apeliacinio teismo ir Vyriausiojo administracinio teismo, tris narius iš Regionų administracinio teismo, visų apygardų teismų ir apylinkių teismų teisėjų į Teisėjų garbės teismą renka Teisėjų taryba. Teisėjų garbės teismo pirmininką renka Teisėjų taryba iš Teisėjų garbės teismo narių teisėjų. Teisėjų garbės teismo nariais gali būti skiriami nepriekaištingos reputacijos, kaip tai apibrėžta Valstybės tarnybos įstatyme, asmenys ne daugiau kaip dviem kadencijoms iš eilės. Kandidatų į Teisėjų garbės teismą kėlimo ir Teisėjų garbės teismo narių rinkimo tvarką nustato Teisėjų taryba. Teisėjų garbės teismo nariu negali būti renkamas Teisėjų tarybos narys, drausmės bylos iškėlimo iniciatyvos teisę turintis subjektas, Teisėjų etikos ir drausmės komisijos narys, taip pat teisėjas, kuriam buvo taikytos drausminės nuobaudos. Teisėjų garbės teismo narių darbas Teisėjų garbės teisme apmokamas valstybės ir savivaldybių įstaigų darbuotojų ir komisijų narių darbo apmokėjimą nustatančio įstatymo nustatyta tvarka.
3. Teisėjų garbės teismo posėdis teisėtas, jeigu jame dalyvauja ne mažiau kaip šeši Teisėjų garbės teismo nariai ir iš jų bent vienas visuomenės atstovas. Teisėjų garbės teismo sprendimai priimami paprasta posėdyje dalyvaujančių Teisėjų garbės teismo narių teisėjų dauguma. Tais atvejais, kai balsai pasiskirsto po lygiai, priimtu laikomas sprendimas, už kurį balsavo Teisėjų garbės teismo pirmininkas. Teisėjų garbės teismo narys, turintis kitą nuomonę dėl priimamo Teisėjų garbės teismo sprendimo, turi teisę ją išdėstyti raštu kaip atskirąją nuomonę. Ši atskiroji nuomonė skelbiant Teisėjų garbės teismo sprendimą neskaitoma, bet pridedama prie bylos ir kartu su sprendimu paskelbiama atskiroje Nacionalinės teismų administracijos interneto tinklalapio skiltyje.
4. Teisėjų garbės teismas bylas nagrinėja viešai, išskyrus atvejus, kai tai pažeistų valstybės, tarnybos, komercinę paslaptį arba asmens privataus gyvenimo apsaugą. Teisėjų garbės teismo sprendimų, priimtų neviešai išnagrinėjus bylą, rezoliucinės dalys visais atvejais paskelbiamos viešai.
5. Informacija apie Teisėjų garbės teismo posėdžiuose numatomus svarstyti klausimus skelbiama Nacionalinės teismų administracijos interneto tinklalapyje ne vėliau kaip prieš 3 darbo dienas iki posėdžio. Informacija apie Teisėjų garbės teismo priimtus sprendimus skelbiama Nacionalinės teismų administracijos interneto tinklalapyje per 10 dienų po posėdžio.
6. Teisėjų garbės teismo nario įgaliojimai pasibaigia, kai:
1) pasibaigia jo, kaip teisėjo, įgaliojimai;
2) pasibaigia terminas, kuriam jis buvo paskirtas Teisėjų garbės teismo nariu;
3) jis savo noru atsistatydina iš Teisėjų garbės teismo nario pareigų;
4) įsiteisėja Teisėjų garbės teismo sprendimas paskirti teisėjui drausminę nuobaudą;
5) jis atšaukiamas iš Teisėjų garbės teismo nario pareigų.
7. Teisėjų garbės teismas laikinai atlieka savo pareigas iki naujos sudėties Teisėjų garbės teismo sudarymo.
8. Teisėjų garbės teismo narys atšaukiamas iš Teisėjų garbės teismo nario pareigų, jeigu jį paskyręs ar išrinkęs subjektas priima motyvuotą sprendimą, kad šis Teisėjų garbės teismo narys netinkamai atlieka jam priskirtas Teisėjų garbės teismo nario funkcijas, arba paaiškėja aplinkybių, dėl kurių jis negalėjo būti paskirtas ar išrinktas Teisėjų garbės teismo nariu.
Nr. Nr. XII-748, 2013-12-23, paskelbta TAR 2014-01-03, i. k. 2014-00013, iki šio įstatymo įsigaliojimo sudaryto ir veikiančio Teisėjų garbės teismo įgaliojimai tęsiasi tol, kol bus sudarytas 122 straipsnyje nustatytos sudėties Teisėjų garbės teismas, tačiau ne ilgiau kaip 6 mėnesius nuo šio įstatymo įsigaliojimo.

### d22a4e55c5a4
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „gali būti skiriami nepriekaištingos reputacijos“ apibrėžiama pagal  valstybės tarnybos įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta
A possible definition in the cited law: ['heading', '5 str.']
Every line of the cited law that uses the term in a defining sentence: 4. Lietuvos Respublikos Seimo, Respublikos Prezidento ar Lietuvos Respublikos Vyriausybės paskirtiems valstybės institucijų ir įstaigų vadovams – valstybės pareigūnams, kitiems Seimo, Respublikos Prezidento, Vyriausybės ar Lietuvos Respublikos Ministro Pirmininko paskirtiems valstybės pareigūnams, valstybinių (nuolatinių) komisijų ir tarybų pirmininkams, jų pavaduotojams ir nariams, taip pat pagal specialiuosius įstatymus įsteigtų komisijų, tarybų, fondų valdybų pirmininkams ir nariams mutatis mutandis taikomi šio įstatymo 5 straipsnis (tiek, kiek jų nepriekaištingos reputacijos nereglamentuoj […] | 2. Valstybės tarnautojas arba asmuo, pretenduojantis tapti valstybės tarnautoju, nelaikomas nepriekaištingos reputacijos, jeigu jis: | 3. Įstaigų vadovams ar asmenims, pretenduojantiems tapti įstaigų vadovais, taikomi griežtesni nepriekaištingos reputacijos reikalavimai – šio straipsnio 2 dalyje nustatyti terminai pailginami vienais metais. | 1) jeigu iš Lietuvos Respublikos korupcijos prevencijos įstatymo nustatytais atvejais ir tvarka pateiktos informacijos, iš Viešojo sektoriaus darbuotojų registro informacinės sistemos gautos informacijos apie asmenis, atleistus iš valstybės tarnautojo pareigų už šiurkštų tarnybinį nusižengimą ar pripažintus padariusiais tarnybinį nusižengimą, už kurį jiems turėtų būti skirta tarnybinė nuobauda – atleidimas iš pareigų, iš asmens, siekiančio tapti valstybės tarnautoju, užpildytos deklaracijos ar kitų duomenų, gautų šio įstatymo 5 straipsnio 5 dalyje nustatyta tvarka, paaiškėja, kad jis neatitink […] | 1. Už nepriekaištingą tarnybinių pareigų atlikimą valstybės tarnautojus į pareigas priimantis asmuo, o kai valstybės tarnautoją į pareigas priima Vyriausybė arba savivaldybės taryba, – atitinkamai Ministras Pirmininkas arba savivaldybės taryba gali skatinti šio įstatymo ir kitų teisės aktų nustatyta tvarka. | 18) iš Korupcijos prevencijos įstatymo nustatytais atvejais ir tvarka pateiktos informacijos, iš Viešojo sektoriaus darbuotojų registro informacinės sistemos gautos informacijos apie asmenis, atleistus iš valstybės tarnautojo pareigų už šiurkštų tarnybinį nusižengimą ar pripažintus padariusiais tarnybinį nusižengimą, už kurį jiems turėtų būti skirta tarnybinė nuobauda – atleidimas iš pareigų, iš kitų duomenų, gautų šio įstatymo 5 straipsnio 5 dalyje nustatyta tvarka, paaiškėja, kad valstybės tarnautojas neatitinka nepriekaištingos reputacijos reikalavimų;
Adopted / register number of the citing law: Lietuvos Respublikos teismų įstatymas

---

## Lietuvos Respublikos švietimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
2 straipsnis. Pagrindinės šio įstatymo sąvokos
1. Akreditavimas – procedūra, kurios metu įgaliota institucija pripažįsta, kad įvertinta švietimo programa, švietimo teikėjas atitinka nustatytus reikalavimus.
2. Bendrasis ugdymas – pradinis ugdymas, pagrindinis ugdymas, vidurinis ugdymas.
3. Formalusis švietimas – švietimas, vykdomas pagal Lietuvos Respublikos teisės aktų nustatyta tvarka patvirtintas ir įregistruotas švietimo programas, kurias baigus įgyj […]
4. Išsilavinimas – Lietuvos Respublikos teisės aktų nustatyta tvarka pripažįstama asmens tam tikro lygio branda, kompetencija, kvalifikacija.
5. Karjera – asmeniui ir visuomenei reikšminga jo mokymosi, saviraiškos ir darbo veiklų bei vaidmenų visuma per visą jo gyvenimą.
6. Karjeros specialistas – asmuo, teikiantis profesinio informavimo ir konsultavimo, ugdymo karjerai paslaugas.
7. Kompetencija – gebėjimas atlikti tam tikrą veiklą, remiantis įgytų žinių, mokėjimų, įgūdžių, vertybinių nuostatų visuma.
8. Kvalifikacija – Lietuvos Respublikos teisės aktų nustatyta tvarka pripažįstama asmens turimų kompetencijų arba profesinės patirties ir turimų kompetencijų, reikalingų  […]
9. Laisvasis mokytojas – fizinis asmuo, užsiimantis individualia švietimo teikėjo veikla.
10. Lietuvos kvalifikacijų sandara – Lietuvos Respublikoje nustatytų kvalifikacijų, grindžiamų asmens veiklai reikalingomis kompetencijomis, lygių sistema.
11. Lituanistinis švietimas – lietuvių kalbos, Lietuvos valstybės istorijos, kultūros mokymas ir supažindinimas su Lietuvos dabartimi, taip pat sąlygų saviraiškai lietuvi […]
12. Mokykla – juridinis asmuo, valstybės narės juridinio asmens ar kitos organizacijos padalinys, įsteigtas Lietuvos Respublikoje teisės aktų nustatyta tvarka, kurio pagr […]
13. Mokyklos bendruomenė – mokyklos mokytojai, mokiniai, jų tėvai (globėjai, rūpintojai) ir kiti asmenys, vienijami mokymo santykių ir bendrų švietimo tikslų.
14. Mokyklos ūkio lėšos – netiesiogiai su švietimo procesu susijusios lėšos mokyklos ūkiui valdyti ir naudoti, mokiniams vežioti ir kitoms ūkio išlaidoms skiriamos lėšos.
15. Mokymo lėšos – tiesiogiai švietimo procesui būtinos lėšos: darbo užmokesčiui pagal ugdymo planą, mokytojų ir kitų ugdymo procese dalyvaujančių asmenų kvalifikacijai t […]
16. Mokymosi forma – švietimo teikėjo siūlomas ir asmens pasirinktas mokymosi organizavimo būdas.
16^1. Mokymo(si) programinė įranga – programinė įranga, skirta ugdymo programose nustatytų mokomųjų dalykų mokymui(si) ir mokymo(si) tikslams pasiekti.
16^2. Mokinių taryba – mokyklos savivaldos institucija, susidedanti iš rinkimais išrinktų mokinių, atstovaujanti mokinių interesams, sprendžianti mokiniams aktualias prob […]
17. Mokinys – asmuo, kuris mokosi.
18. Mokytojas – asmuo, ugdantis mokinius pagal formaliojo arba neformaliojo švietimo programas.
18^1. Mokytojų taryba – mokyklos savivaldos institucija, susidedanti iš rinkimais išrinktų mokytojų, atstovaujanti mokytojų interesams ir sprendžianti mokytojams aktualia […]
19. Neformalusis švietimas – švietimas pagal įvairias švietimo poreikių tenkinimo, kvalifikacijos tobulinimo, papildomos kompetencijos įgijimo programas, išskyrus formali […]
20. Nevalstybinė mokykla – mokykla, kurios savininkė ar viena iš dalininkų nėra valstybė ar savivaldybė.
21. Pedagogas – asmuo, įgijęs aukštąjį (aukštesnįjį, įgytą iki 2009 metų, arba specialųjį vidurinį, įgytą iki 1995 metų) išsilavinimą ir pedagogo kvalifikaciją.
22. Pedagogo kvalifikacija – Lietuvos Respublikos teisės aktų nustatyta tvarka pripažįstama asmens turimų kompetencijų arba profesinės patirties ir turimų kompetencijų, r […]
22^1. Prevencinė programa – planingų ir sistemingų priemonių, padedančių stiprinti mokinio asmenybės ir aplinkos apsauginius veiksnius ir mažinti rizikos veiksnių įtaką,  […]
23. Privalomasis švietimas – Lietuvos Respublikos piliečiams, gyvenantiems Lietuvos Respublikoje, užsieniečiams, turintiems teisę nuolat ar laikinai gyventi Lietuvos Resp […]
24. Savišvieta – savarankiškas mokymasis, kuris remiasi asmens iš įvairių šaltinių gaunamomis žiniomis ir jo praktine patirtimi.
25. Savivaldybės mokykla – mokykla, kurios savininkė arba viena iš dalininkų yra savivaldybė (kai valstybė nedalyvauja dalininkės teisėmis).
>>> 25^1. Smurtas – kaip ši sąvoka apibrėžta Lietuvos Respublikos apsaugos nuo smurto artimoje aplinkoje įstatyme. Šiame įstatyme išskiriamos šios smurto formos:
1) patyčios – psichologinę ar fizinę jėgos persvarą turinčio asmens ar asmenų grupės kitam asmeniui daromi tyčiniai pasikartojantys veiksmai, kuriais siekiama pažeminti jo reputaciją ar orumą, jį įžeisti, įskaudinti ar kitaip sukelti jam psichologinę ar fizinę žalą;
2) patyčios kibernetinėje erdvėje – patyčios iš kito asmens naudojantis informacinėmis technologijoms ir (ar) informacinės visuomenės informavimo priemonėmis, siekiant įbauginti tą asmenį, pakenkti jo reputacijai ar kitokiu būdu jį pažeminti, neatsižvelgiant į tai, ar patyčių informacija siunčiama asmeniškai, ar paskleidžiama neapibrėžtam gavėjų skaičiui;
3) vaiko nepriežiūra – vaiko atstovo pagal įstatymą ir (ar) už vaiko priežiūrą atsakingo asmens nuolatinis nepakankamas pagrindinių vaiko fizinių ir dvasinių poreikių tenkinimas ar netenkinimas, keliantis grėsmę vaiko fizinei, protinei, emocinei ir socialinei sveikatai ir raidai.
26. Specialieji ugdymosi poreikiai – pagalbos ir paslaugų ugdymo procese reikmė, atsirandanti dėl išskirtinių asmens gabumų, įgimtų ar įgytų sutrikimų, nepalankių aplinko […]
26^1. Sveikatinimo programa – visuma priemonių, skirtų mokinių fizinei ir psichikos sveikatai stiprinti, sveikos gyvensenos vertybinėms nuostatoms ir įgūdžiams ugdyti bei […]
27. Švietimas – ugdymas ir išsilavinimo teikimas, savišvieta; taip pat mokinių, jų tėvų (globėjų, rūpintojų), švietimo įstaigų, mokytojų ir kitų švietimo teikėjų, švietim […]
28. Švietimo įstaiga – mokykla arba švietimo pagalbos įstaiga.
29. Švietimo pagalba – mokiniams, jų tėvams (globėjams, rūpintojams), mokytojams ir švietimo teikėjams specialistų teikiama pagalba, kurios tikslas – didinti švietimo vei […]
30. Švietimo pagalbos įstaiga – įstaiga, kurios pagrindinė veikla – švietimo pagalbos teikimas.
31. Švietimo programa – iš anksto apibrėžtos formaliojo arba neformaliojo švietimo veiklos, kuria siekiama numatyto rezultato, aprašymas.
32. Švietimo programos modulis – iš anksto apibrėžta savarankiška švietimo programos dalis.
33. Švietimo stebėsena – nuolatinė švietimo būklės ir kaitos analizė, vertinimas, prognozavimas.
34. Švietimo teikėjas – mokykla, laisvasis mokytojas arba kitas švietimo teikėjas (įstaiga, įmonė, organizacija, taip pat valstybės narės juridinis asmuo ar kita organiza […]
34^1. Tėvų taryba – mokyklos savivaldos institucija, susidedanti iš rinkimais išrinktų tėvų (globėjų, rūpintojų), atstovaujanti tėvų (globėjų, rūpintojų) interesams ir sp […]
35. Ugdymas – dvasinių, intelektinių, fizinių asmens galių auginimas bendraujant ir mokant.
36. Valstybė narė – bet kuri Europos Sąjungos valstybė narė ar kita Europos ekonominės erdvės valstybė.
37. Valstybinė mokykla – mokykla, kurios savininkė arba viena iš dalininkų yra valstybė.
37^1. Virtualioji mokymo(si) priemonė – mokymo(si) programinė įranga ar kita informacinių technologijų pagrindu sukurta ne fizinė mokymo(si) priemonė.
37^2.^ Virtualiosios mokymo(si) priemonės interaktyvumas – virtualiosios mokymo(si) priemonės savybė palaikyti abipusę sąveiką su ugdymo proceso dalyviu ir reaguoti į jo  […]
38. Visuotinis švietimas – visiems Lietuvos Respublikos piliečiams, užsieniečiams, turintiems teisę nuolat ar laikinai gyventi Lietuvos Respublikoje, ir užsieniečiams, tu […]
39. Kitos šiame įstatyme vartojamos sąvokos suprantamos taip, kaip jos apibrėžtos Visuomenės informavimo įstatyme, Lietuvos Respublikos kibernetinio saugumo įstatyme, Lie […]

### 85b335b0602a
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „Smurtas“ apibrėžiama pagal  apsaugos nuo smurto artimoje aplinkoje įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta
A possible definition in the cited law: ['heading', '3 str.']
Every line of the cited law that uses the term in a defining sentence: 4. Smurtą artimoje aplinkoje patyręs asmuo – asmuo, prieš kurį panaudotas smurtas artimoje aplinkoje, taip pat vaikas, tapęs smurto artimoje aplinkoje liudininku, ir (ar) vaikas, gyvenantis artimoje aplinkoje, kurioje buvo smurtauta. | 5. Smurtas artimoje aplinkoje – artimoje aplinkoje veikimu ar neveikimu asmeniui daromas tyčinis fizinis, psichinis, seksualinis, ekonominis ar kitas poveikis, dėl kurio asmuo patiria fizinę, turtinę ir (ar) neturtinę žalą. | 7. Smurto artimoje aplinkoje pavojų patiriantis asmuo – asmuo, prieš kurį, pagrįstai įtariama, gali būti panaudotas smurtas artimoje aplinkoje.
Adopted / register number of the citing law: Lietuvos Respublikos švietimo įstatymas

---

## Lietuvos Respublikos teismų įstatymas
Citing article, whole:
85 straipsnis. Teisėjų etikos ir drausmės komisija
1. Teisėjų etikos ir drausmės komisija yra teismų savivaldos institucija, sprendžianti drausmės bylų teisėjams iškėlimo klausimus, konsultuojanti teisėjus etikos klausimais.
>>> 2. Teisėjų etikos ir drausmės komisija sudaroma iš septynių narių. Į šios komisijos narius du kandidatus skiria Respublikos Prezidentas, vieną kandidatą – Seimo Pirmininkas, keturis kandidatus – Teisėjų taryba. Respublikos Prezidentas ir Seimo Pirmininkas šios komisijos nariais skiria visuomenės atstovus. Teisėjų etikos ir drausmės komisijos nariu skiriamas nepriekaištingos reputacijos, kaip tai apibrėžta Valstybės tarnybos įstatyme, asmuo jį skiriančio subjekto įgaliojimų laikui. Tas pats asmuo Teisėjų etikos ir drausmės komisijos nariu negali būti skiriamas daugiau kaip dviem kadencijoms iš eilės. Iš paskirtų Teisėjų etikos ir drausmės komisijos narių Teisėjų taryba tvirtina komisijos pirmininką. Teisėjų etikos ir drausmės komisijos nariu negali būti Teisėjų tarybos narys, drausmės bylos iškėlimo iniciatyvos teisę turintis pareigūnas, Teisėjų garbės teismo narys, taip pat teisėjas, kuriam buvo taikytos drausminės nuobaudos.
3. Teisėjų etikos ir drausmės komisijos sprendimas laikomas priimtu, kai už jį balsuoja ne mažiau kaip keturi komisijos nariai.
4. Teisėjų etikos ir drausmės komisijos veiklą reglamentuoja Teisėjų tarybos tvirtinami Teisėjų etikos ir drausmės komisijos nuostatai. Teisėjų etikos ir drausmės komisijos narių darbas Teisėjų etikos ir drausmės komisijoje apmokamas valstybės ir savivaldybių įstaigų darbuotojų ir komisijų narių darbo apmokėjimą nustatančio įstatymo nustatyta tvarka.
5. Teisėjų etikos ir drausmės komisijos nario įgaliojimai pasibaigia, kai:
1) pasibaigia jo, kaip teisėjo, įgaliojimai;
2) pasibaigia terminas, kuriam jis buvo paskirtas Teisėjų etikos ir drausmės komisijos nariu;
3) jis savo noru atsistatydina iš Teisėjų etikos ir drausmės komisijos nario pareigų;
4) įsiteisėja Teisėjų garbės teismo sprendimas paskirti jam drausminę nuobaudą;
5) jis atšaukiamas iš Teisėjų etikos ir drausmės komisijos nario pareigų.
6. Teisėjų etikos ir drausmės komisijos narys atšaukiamas iš Teisėjų etikos ir drausmės komisijos nario pareigų, jeigu jį paskyręs subjektas priima motyvuotą sprendimą, kad šis komisijos narys netinkamai atlieka jam priskirtas Teisėjų etikos ir drausmės komisijos nario funkcijas.

### 1a846a328491
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „komisijos nariu skiriamas nepriekaištingos reputacijos“ apibrėžiama pagal  valstybės tarnybos įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta
A possible definition in the cited law: ['heading', '5 str.']
Every line of the cited law that uses the term in a defining sentence: 4. Lietuvos Respublikos Seimo, Respublikos Prezidento ar Lietuvos Respublikos Vyriausybės paskirtiems valstybės institucijų ir įstaigų vadovams – valstybės pareigūnams, kitiems Seimo, Respublikos Prezidento, Vyriausybės ar Lietuvos Respublikos Ministro Pirmininko paskirtiems valstybės pareigūnams, valstybinių (nuolatinių) komisijų ir tarybų pirmininkams, jų pavaduotojams ir nariams, taip pat pagal specialiuosius įstatymus įsteigtų komisijų, tarybų, fondų valdybų pirmininkams ir nariams mutatis mutandis taikomi šio įstatymo 5 straipsnis (tiek, kiek jų nepriekaištingos reputacijos nereglamentuoj […] | 2. Valstybės tarnautojas arba asmuo, pretenduojantis tapti valstybės tarnautoju, nelaikomas nepriekaištingos reputacijos, jeigu jis: | 3. Įstaigų vadovams ar asmenims, pretenduojantiems tapti įstaigų vadovais, taikomi griežtesni nepriekaištingos reputacijos reikalavimai – šio straipsnio 2 dalyje nustatyti terminai pailginami vienais metais. | 1) jeigu iš Lietuvos Respublikos korupcijos prevencijos įstatymo nustatytais atvejais ir tvarka pateiktos informacijos, iš Viešojo sektoriaus darbuotojų registro informacinės sistemos gautos informacijos apie asmenis, atleistus iš valstybės tarnautojo pareigų už šiurkštų tarnybinį nusižengimą ar pripažintus padariusiais tarnybinį nusižengimą, už kurį jiems turėtų būti skirta tarnybinė nuobauda – atleidimas iš pareigų, iš asmens, siekiančio tapti valstybės tarnautoju, užpildytos deklaracijos ar kitų duomenų, gautų šio įstatymo 5 straipsnio 5 dalyje nustatyta tvarka, paaiškėja, kad jis neatitink […] | 1. Už nepriekaištingą tarnybinių pareigų atlikimą valstybės tarnautojus į pareigas priimantis asmuo, o kai valstybės tarnautoją į pareigas priima Vyriausybė arba savivaldybės taryba, – atitinkamai Ministras Pirmininkas arba savivaldybės taryba gali skatinti šio įstatymo ir kitų teisės aktų nustatyta tvarka. | 18) iš Korupcijos prevencijos įstatymo nustatytais atvejais ir tvarka pateiktos informacijos, iš Viešojo sektoriaus darbuotojų registro informacinės sistemos gautos informacijos apie asmenis, atleistus iš valstybės tarnautojo pareigų už šiurkštų tarnybinį nusižengimą ar pripažintus padariusiais tarnybinį nusižengimą, už kurį jiems turėtų būti skirta tarnybinė nuobauda – atleidimas iš pareigų, iš kitų duomenų, gautų šio įstatymo 5 straipsnio 5 dalyje nustatyta tvarka, paaiškėja, kad valstybės tarnautojas neatitinka nepriekaištingos reputacijos reikalavimų;
Adopted / register number of the citing law: Lietuvos Respublikos teismų įstatymas

---

## Lietuvos Respublikos žemės įstatymas
Citing article, long: the part in question whole, the rest shortened:
7 straipsnis. Valstybinės žemės valdymas, naudojimas ir disponavimas ja patikėjimo teise
1. Valstybinės žemės patikėjimo teisės subjektai (patikėtiniai) yra:
1) Nacionalinė žemės tarnyba prie Aplinkos ministerijos (toliau – Nacionalinė žemės tarnyba) – visos Lietuvos Respublikos valstybinės žemės, išskyrus žemę, kuri šio ir kitų įstatymų nustatyta tvarka patikėjimo teise perduota kitiems subjektams;
>>> 2) savivaldybės – savivaldybės teritorijoje esančių miestų ir miestelių teritorijų ribose valstybinės žemės, perduotos Vyriausybės nutarimu, išskyrus žemę, kuri šio ir kitų įstatymų nustatyta tvarka patikėjimo teise perduota kitiems subjektams, ir valstybinės žemės, perduotos savivaldybėms patikėjimo teise Vyriausybės nustatyta tvarka šio straipsnio 2 dalyje nurodytoms reikmėms ar kitų įstatymų nustatytais atvejais ir sąlygomis šio straipsnio [[3 dalyje]] nurodytoms reikmėms, taip pat valstybinės miško žemės sklypų, perduotų savivaldybėms patikėjimo teise Vyriausybės nutarimais šio straipsnio 5 dalyje nustatyta tvarka ir sąlygomis;
3) centralizuotai valdomo valstybės turto valdytojas – kai valstybinė žemė priskirta centralizuotai valdomo valstybės turto valdytojo patikėjimo teise valdomam valstybės nekilnojamajam turtui arba kai valstybinė žemė, kuri, pritarus Nacionalinei žemės tarnybai Vyriausybės nustatyta tvarka, gali būti parduodama, priskirta įstatymų nustatyta tvarka parduodamam valstybės nekilnojamajam turtui ir viešųjų įstaigų, kurių savininkė ar dalininkė, turinti pusę ar daugiau balsų visuotiniame dalininkų susirinkime, yra valstybė, nuosavybės teise priklausantiems statiniams, patalpoms ar jų dalims, arba kai valstybinė žemė reikalinga administracinės paskirties valstybės nekilnojamojo turto atnaujinimo projektams įgyvendinti;
4) Neteko galios nuo 2025-07-01
5) kiti šio straipsnio 5 ir 6 dalyse nurodyti subjektai;
6) kiti įstatymų nustatyti subjektai.
2. Valstybinė žemė perduodama savivaldybėms patikėjimo teise Vyriausybės nustatyta tvarka Nacionalinės žemės tarnybos vadovo sprendimu šioms reikmėms:
1) viešosios paskirties rekreacijai ir poilsiui;
2) viešojo naudojimo poilsio objektams;
3) gatvėms ir vietiniams keliams;
4) komunaliniams inžineriniams tinklams tiesti ir (ar) eksploatuoti;
5) gyvenamiesiems namams statyti ir (ar) eksploatuoti;
6) ūkinei komercinei veiklai;
7) kapinių priežiūrai;
8) piliakalnių ir kitų nekilnojamųjų kultūros vertybių tvarkymui ir apsaugai.
3. Valstybinė žemė perduodama savivaldybėms patikėjimo teise Vyriausybės nutarimu kitoms reikmėms, nenumatytoms šio straipsnio 2 dalyje ir įtvirtintoms įstatymuose.
4. Valstybinę žemę miestų ir miestelių teritorijų ribose patikėjimo teise perduodant šio straipsnio 1 dalies 2 punkte nurodytam subjektui, parengiamas Vyriausybės nutarim […]
5. Vyriausybės nutarimais valstybinės žemės sklypai miškui veisti ir (ar) kuriuose yra miško žemė perduodami patikėjimo teise Miškų įstatymo nustatytiems subjektams valst […]
6. Valstybinės žemės sklypai, reikalingi viešosios transporto infrastruktūros valdytojo veiklą reglamentuojančiuose įstatymuose nustatytoms valstybinėms funkcijoms atlikt […]
7. Nacionalinė žemės tarnyba privalo prižiūrėti, kad Nacionalinės žemės tarnybos vadovo sprendimas ar Vyriausybės nutarimas, kuriuo buvo perduoti valstybinės žemės sklypa […]
8. Šio straipsnio 5 dalyje nurodyti patikėtiniai negali perduotų miško žemės sklypų ar kitų valstybinės žemės sklypų parduoti ar kitaip perleisti, išnuomoti, perduoti pan […]
9. Viešosios transporto infrastruktūros valdytojas negali jam perduotų patikėjimo teise valstybinės žemės sklypų parduoti ar kitaip perleisti, išnuomoti, perduoti panaudo […]
10. Valstybinės žemės sklypo, perduodamo patikėjimo teise šio straipsnio 2 ir 6 dalyse nurodytiems subjektams, priėmimo–perdavimo aktą parengia ir pasirašo Nacionalinės ž […]
11. Patikėjimo teise savivaldybėms perduodama valstybinės žemės teritorija, esanti miestų ir miestelių teritorijų ribose, kuriose nesuformuoti žemės sklypai, yra identifi […]
12. Kai valstybinė žemė reikalinga valstybei svarbiems projektams įgyvendinti, Lietuvos Respublikos regioninės plėtros įstatyme nustatyta tvarka regioninės plėtros tarybo […]
12^1. Kai valstybinės žemės sklypą patikėjimo teise valdo savivaldybė, tačiau jis reikalingas centralizuotai valdomo valstybės turto valdytojo veiklą reglamentuojančiuose […]
13. Kai valstybinė žemė patikėjimo teise perduota valdyti savivaldybėms, tačiau yra reikalinga viešosios transporto infrastruktūros valdytojo veiklą reglamentuojančiuose  […]
14. Valstybinės žemės patikėtiniai valdo, naudoja jiems patikėjimo teise perduotą žemę ir ja disponuoja šio ir kitų įstatymų nustatyta tvarka ir sąlygomis visuomeninei na […]
15. Valstybinės žemės patikėtiniai žemės valdymo, administravimo ir naudojimo funkcijas atlieka naudodamiesi šio įstatymo 34 straipsnyje nurodyta Žemės informacine sistem […]
16. Savivaldybėms miestų ir miestelių teritorijų ribose patikėjimo teise valdyti neperduodama valstybinė žemė, kuri:
1) suteikta kitiems patikėtiniams;
2) skirta šio įstatymo 45 straipsnio 1 dalyje nurodytoms reikmėms ar kitoms valstybės reikmėms;
3) skirta valstybei svarbiais pripažintiems projektams ar kitiems teisės aktų nustatyta tvarka valstybei svarbiais pripažintiems projektams įgyvendinti;
4) skirta regioninės svarbos projektams, kuriuos tokiais projektais pripažįsta regiono plėtros taryba, vadovaudamasi Regioninės plėtros įstatymu, įgyvendinti;
5) Investicijų įstatyme nustatytais atvejais, kai jos reikia stambiems projektams arba gynybos ir saugumo pramonės projektams įgyvendinti;
6) skirta valstybės funkcijoms atlikti ir kitiems atvejams, kai to reikia valstybės poreikiams įgyvendinti: užsienio valstybių diplomatinėms ir konsulinėms atstovybėms įk […]
7) yra Lietuvos Respublikos jūrinė teritorija;
8) Miškų įstatyme nustatytais atvejais perduotina miškų urėdijai;
9) šio įstatymo 13^1 straipsnio 3 dalyje nustatyta tvarka įtraukta į rezervuotų investicinių valstybinės žemės sklypų sąrašą.
17. Neteko galios nuo 2025-07-01

Cited place: in the same article, shown above.

OLDER EDITION (2023-09-01) of the cited article:
7 straipsnis. Valstybinės žemės valdymas, naudojimas ir disponavimas ja patikėjimo teise
1. Valstybinės žemės patikėjimo teisės subjektai (patikėtiniai) yra:
1) Nacionalinė žemės tarnyba prie Aplinkos ministerijos (toliau – Nacionalinė žemės tarnyba) – visos Lietuvos Respublikos valstybinės žemės, išskyrus žemę, kuri šio ir ki […]
2) savivaldybės – valstybinės žemės sklypų, perduotų savivaldybėms patikėjimo teise Vyriausybės nustatyta tvarka šio straipsnio 2 dalies 1 punkte nurodytoms reikmėms ar k […]
3) centralizuotai valdomo valstybės turto valdytojas – kai valstybinė žemė priskirta centralizuotai valdomo valstybės turto valdytojo patikėjimo teise valdomam valstybės  […]
4) valstybės įmonė Žemės ūkio duomenų centras (toliau – Žemės ūkio duomenų centras) – valstybinės žemės sklypų, šio įstatymo nustatyta tvarka priskirtų žemės konsolidacij […]
5) kiti šio straipsnio 3 dalyje nurodyti subjektai;
6) kiti įstatymų nustatyti subjektai.
2. Valstybinės žemės sklypai perduodami savivaldybėms patikėjimo teise:
1) Vyriausybės nustatyta tvarka Nacionalinės žemės tarnybos vadovo sprendimu, suderintu su Lietuvos Respublikos aplinkos ministerija, šioms reikmėms:
a) viešosios paskirties rekreacijai ir poilsiui;
b) viešojo naudojimo poilsio objektams;
c) gatvėms ir vietiniams keliams;
d) komunaliniams inžineriniams tinklams tiesti ir (ar) eksploatuoti;
e) gyvenamiesiems namams statyti ir (ar) eksploatuoti;
f) ūkinei komercinei veiklai;
g) kapinių priežiūrai;
h) piliakalnių ir kitų nekilnojamųjų kultūros vertybių tvarkymui ir apsaugai;
2) Vyriausybės nutarimu kitoms reikmėms, nenumatytoms šio straipsnio 2 dalies 1 punkte ir įtvirtintoms įstatymuose.
3. Vyriausybės nutarimais valstybinės miško žemės sklypai perduodami patikėjimo teise Miškų įstatymo nustatytiems subjektams valstybinėms funkcijoms atlikti. Valstybinės žemės sklypai Vyriausybės nutarimais gali būti perduodami patikėjimo teise ir kitiems Lietuvos Respublikos valstybės ir savivaldybių turto valdymo, naudojimo ir disponavimo juo įstatyme nurodytiems subjektams, kai įstatymais jiems priskiriamos valstybinės funkcijos.
4. Valstybinės žemės sklypai, reikalingi viešosios transporto infrastruktūros valdytojo veiklą reglamentuojančiuose įstatymuose nustatytoms valstybinėms funkcijoms atlikt […]
5. Nacionalinė žemės tarnyba privalo prižiūrėti, kad Nacionalinės žemės tarnybos vadovo sprendimas ar Vyriausybės nutarimas perduoti valstybinės žemės sklypą patikėjimo t […]
6. Šio straipsnio 3 dalyje nurodyti patikėtiniai negali perduotų valstybinės miško žemės sklypų ar kitų valstybinės žemės sklypų parduoti ar kitaip perleisti, išnuomoti,  […]
7. Viešosios transporto infrastruktūros valdytojas negali jam perduotų patikėjimo teise valstybinės žemės sklypų parduoti ar kitaip perleisti, išnuomoti, perduoti panaudo […]
8. Valstybinės žemės sklypo, perduodamo patikėjimo teise šio straipsnio 2, 3 ir 4 dalyse nurodytiems subjektams, priėmimo–perdavimo aktą pasirašo Nacionalinės žemės tarny […]
9. Aplinkos ministerija gali atsisakyti derinti Nacionalinės žemės tarnybos vadovo sprendimą perduoti savivaldybei patikėjimo teise valstybinės žemės sklypą, jeigu toks p […]
10. Aplinkos ministerija gali atsisakyti derinti Nacionalinės žemės tarnybos vadovo sprendimą dėl savivaldybės ar viešosios transporto infrastruktūros valdytojo patikėjim […]
11. Jeigu Aplinkos ministerija atsisako derinti Nacionalinės žemės tarnybos vadovo sprendimą perduoti savivaldybei arba viešosios transporto infrastruktūros valdytojui pa […]
12. Nacionalinės žemės tarnybos vadovo sprendimai perduoti savivaldybėms patikėjimo teise valstybinės žemės sklypus ir Nacionalinės žemės tarnybos vadovo sprendimai dėl s […]
13. Valstybinės žemės patikėtiniai valdo, naudoja jiems patikėjimo teise perduotą žemę ir ja disponuoja šio ir kitų įstatymų nustatyta tvarka ir sąlygomis visuomeninei na […]

### 28928cb001c3
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „3 dalyje“ veda į  žemės įstatymas 7 str. 3 d., bet tekstas, kuris ten buvo 2023-09-01 redakcijoje, dabar yra 7 str. 5 d.
Reference: „3 dalyje“ at 7 str. 1 d. 2 p.
Adopted / register number of the citing law: Lietuvos Respublikos žemės įstatymas

---

## Lietuvos Respublikos mokesčių administravimo įstatymo 50 straipsnio 5 dalies taikymo įstatymas
Citing article, whole:
1 straipsnis. Sprendimo paskirti baudą panaikinimas
>>> 1. Ūkio subjektui, kuriam po 1997 m. vasario 26 d. už Mokesčių administravimo įstatymo [[49 straipsnio 6 punkto]] pažeidimą, t.y. už prekių laikymą, pardavimą ar įsigijimą be norminiuose aktuose nustatytų privalomų dokumentų, banderolių, kitų specialių ženklų, paskirta bauda vadovaujantis Mokesčių administravimo įstatymo [[50 straipsnio 5 dalimi]], sprendimas paskirti baudą panaikinamas, jei tų prekių vertė neviršijo 3 minimalių gyvenimo lygių (MGL) dydžio sumos ir jei tas pažeidimas padarytas pirmą kartą.
>>> 2. Ūkio subjektui, kuriam už šio straipsnio 1 dalyje nurodytą pažeidimą buvo paskirta bauda, sprendimą ją paskirti panaikina jį priėmusi teritorinė valstybinė mokesčių inspekcija. Panaikinimas įforminamas teritorinės valstybinės mokesčių inspekcijos sprendimu. Jei kyla ginčas dėl prekių, už kurių laikymą, pardavimą ar įsigijimą be norminiuose aktuose nustatytų privalomų dokumentų, banderolių, kitų specialių ženklų buvo paskirta bauda, vertės, tai faktą, kad prekių vertė neviršijo 3 minimalių gyvenimo lygių (MGL) dydžio sumos, turi įrodyti pats ūkio subjektas, kuriam paskirta Mokesčių administravimo įstatymo [[50 straipsnio 5 dalyje]] nurodyta bauda.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS ALGIRDAS BRAZAUSKAS
______________

### 8272a062a386
Tool says: the reference is older than the law that has this title today.
Details: „49 straipsnio 6 punkto“ → Lietuvos Respublikos mokesčių administravimo įstatymas mokesčių administravimo įstatymo
Reference: „49 straipsnio 6 punkto“ at 1 str. 1 d.
Register: the law that has this title today is in force since 2004-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos mokesčių administravimo įstatymas; būsena – galioja; priimtas 2004-04-13; įsigaliojo 2004-05-01; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.3EB34933E485). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos mokesčių administravimo įstatymo 50 straipsnio 5 dalies taikymo įstatymas

### 8ebe563bb7b5
Tool says: the reference is older than the law that has this title today.
Details: „50 straipsnio 5 dalimi“ → Lietuvos Respublikos mokesčių administravimo įstatymas mokesčių administravimo įstatymo
Reference: „50 straipsnio 5 dalimi“ at 1 str. 1 d.
Register: the law that has this title today is in force since 2004-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos mokesčių administravimo įstatymas; būsena – galioja; priimtas 2004-04-13; įsigaliojo 2004-05-01; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.3EB34933E485). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos mokesčių administravimo įstatymo 50 straipsnio 5 dalies taikymo įstatymas

### 9aeec132f924
Tool says: the reference is older than the law that has this title today.
Details: „50 straipsnio 5 dalyje“ → Lietuvos Respublikos mokesčių administravimo įstatymas mokesčių administravimo įstatymo
Reference: „50 straipsnio 5 dalyje“ at 1 str. 2 d.
Register: the law that has this title today is in force since 2004-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos mokesčių administravimo įstatymas; būsena – galioja; priimtas 2004-04-13; įsigaliojo 2004-05-01; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.3EB34933E485). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos mokesčių administravimo įstatymo 50 straipsnio 5 dalies taikymo įstatymas

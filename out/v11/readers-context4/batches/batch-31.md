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

## Lietuvos Respublikos metrologijos įstatymas
Citing article, long: the part in question whole, the rest shortened:
27 straipsnis. Teisės atlikti tipo įvertinimą, patikrą, kontrolės sistemos įvertinimą ir (arba) patikrinimus įgijimas ir juridinių asmenų, jų filialų, padalinių, įgijusių teisę atlikti tipo įvertinimą, patikrą, kontrolės sistemos įvertinimą ir (arba) patikrinimus, veiklos priežiūra
1. Juridinis asmuo, jo filialas, padalinys, siekiantis tapti paskirtąja įstaiga ir įgyti teisę atlikti tipo įvertinimą, patikrą, kontrolės sistemos įvertinimą ir (arba) p […]
1^1. Paskirtoji įstaiga, kuriai buvo panaikinta teisė atlikti tipo įvertinimą, patikrą, kontrolės sistemos įvertinimą ir (arba) patikrinimus šio įstatymo 30 straipsnio 1  […]
>>> 2. Juridinis asmuo, jo filialas, padalinys laikomas įgijusiu teisę atlikti tipo įvertinimą, patikrą, kontrolės sistemos įvertinimą ir (arba) patikrinimus kitą dieną po jo prašymo ir kitų dokumentų, nurodytų šio straipsnio 1 dalyje, pateikimo Lietuvos Respublikos Vyriausybės įgaliotai institucijai dienos arba nuo prašyme nurodytos dienos, jeigu ši diena yra vėlesnė negu kita diena po prašymo ir kitų dokumentų pateikimo Lietuvos Respublikos Vyriausybės įgaliotai institucijai dienos, išskyrus atvejus, jeigu šio įstatymo [[30 straipsnyje]] nustatyta tvarka juridiniam asmeniui, jo filialui, padaliniui yra panaikinta teisė atlikti tipo įvertinimą, patikrą, kontrolės sistemos įvertinimą ir (arba) patikrinimus ir taikomas šio straipsnio 1^1 dalyje nustatytas ribojimas pakartotinai kreiptis dėl šios teisės suteikimo. Jeigu juridinis asmuo, jo filialas, padalinys, kuriam taikomas šio straipsnio 1^1 dalyje nustatytas ribojimas pakartotinai kreiptis dėl teisės atlikti tipo įvertinimą, patikrą, kontrolės sistemos įvertinimą ir (arba) patikrinimus suteikimo, Lietuvos Respublikos Vyriausybės įgaliotai institucijai pateikia prašymą ir kitus dokumentus, nurodytus šio straipsnio 1 dalyje, Lietuvos Respublikos Vyriausybės įgaliota institucija šiame prašyme nurodytu būdu nedelsdama, ne vėliau kaip per 3 darbo dienas nuo prašymo ir kitų dokumentų gavimo dienos, informuoja juridinį asmenį, jo filialą, padalinį, kad jis teisės atlikti tipo įvertinimą, patikrą, kontrolės sistemos įvertinimą ir (arba) patikrinimus neįgijo, ir nurodo galimybę kreiptis iš naujo suėjus vienų metų terminui nuo šios teisės panaikinimo dienos.
3. Juridiniam asmeniui, jo filialui, padaliniui, įgijusiam teisę atlikti matavimo priemonės patikrą, Lietuvos Respublikos Vyriausybės įgaliota institucija kitą darbo dien […]
4. Paaiškėjus, kad paskirtosios įstaigos prašyme ir (arba) kituose dokumentuose pateikta netiksli, neišsami informacija, klaidingi duomenys ar yra redakcinio pobūdžio nea […]
5. Juridinis asmuo, jo filialas, padalinys, šio įstatymo 10 straipsnio 1, 3 ir 4 dalyse numatytais atvejais savo kompetenciją įrodęs akreditavimo būdu, įgyja teisę atlikt […]
6. Juridinis asmuo, jo filialas, padalinys, šio įstatymo 10 straipsnio 2 dalyje nurodytu atveju įrodęs savo kompetenciją kitu negu akreditavimas būdu, įgyja teisę atlikti […]
7. Juridinis asmuo, jo filialas, padalinys, šio įstatymo 10 straipsnio 5 dalies 1 punkte nurodytu atveju savo kompetenciją įrodęs kitu negu akreditavimas būdu, teisę atli […]
7^1. Juridinis asmuo, jo filialas, padalinys, šio įstatymo 10 straipsnio 5 dalies 2 punkte nurodytu atveju savo kompetenciją įrodęs kitu negu akreditavimas būdu, teisę at […]
8. Juridinis asmuo, jo filialas, padalinys, šio įstatymo 10 straipsnio 5 dalies 3 punkte nurodytu atveju įrodęs savo kompetenciją kitu negu akreditavimas būdu, įgyja teis […]
9. Paskyrimo sritis (sritys), kurioje (kuriose) juridinis asmuo, jo filialas, padalinys įgijo teisę atlikti tipo įvertinimą, patikrą, kontrolės sistemos įvertinimą ir (ar […]
1) keičiama juridinio asmens, jo filialo, padalinio akreditavimo sritis;
2) pakeičiamos paskyrimo srityje (srityse) vykdomai veiklai naudojamos etaloninės matavimo priemonės ir (arba) jų metrologinės charakteristikos (matavimų neapibrėžtis, ma […]
3) keičiamos paskyrimo srityje (srityse) nurodytos tikrinamos matavimo priemonių metrologinės charakteristikos (matavimų ribos, paklaida).
10. Juridinio asmens, jo filialo, padalinio įgyta teisė atlikti tipo įvertinimą, patikrą, kontrolės sistemos įvertinimą ir (arba) patikrinimus negali būti perleidžiama ki […]
11. Juridinio asmens, jo filialo, padalinio, įgijusio teisę atlikti tipo įvertinimą, patikrą, kontrolės sistemos įvertinimą ir (arba) patikrinimus, veiklos priežiūrą atli […]

### 920717e78d3d
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 27 str. 2 d. siunčia į 30 str., o 30 str. 1 d. 5 p. ( metrologijos įstatymas) siunčia atgal į 27 str. 2 d.
Reference: „30 straipsnyje“ at 27 str. 2 d.
The other provision (30 str. 1 d. 5 p.): 5) kai paskirtoji įstaiga yra likviduojama ar yra likviduota arba juridinių asmenų ar kitų organizacijų, įsisteigusių kitose Europos Sąjungos valstybėse narėse ar Europos ekonominės erdvės valstybėse, filialas Lietuvos Respublikoje, kuriam šio įstatymo 27 straipsnio 2 dalyje nustatyta tvarka suteikta teisė atlikti tipo įvertinimą, patikrą, kontrolės sistemos įvertinimą ir (arba) patikrinimus, baigia ar baigė veiklą ir yra išregistruoti iš Juridinių asmenų registro;
Adopted / register number of the citing law: Lietuvos Respublikos metrologijos įstatymas

---

## Lietuvos Respublikos vartotojų teisių apsaugos  įstatymas
Citing article, whole:
22 straipsnis. Vartojimo ginčus nagrinėjančios institucijos
1. Vartojimo ginčus ne teismo tvarka nagrinėja šios institucijos (toliau – vartojimo ginčus nagrinėjančios institucijos):
1) Lietuvos Respublikos ryšių reguliavimo tarnyba – vartotojų ir elektroninių ryšių paslaugų teikėjų arba pašto paslaugos teikėjų ginčus dėl Lietuvos Respublikos elektroninių ryšių įstatymo ir Lietuvos Respublikos pašto įstatymo reglamentuojamų santykių;
2) Lietuvos bankas – vartojimo ginčus dėl finansinių paslaugų ir kitus Lietuvos Respublikos Lietuvos banko įstatyme nurodytus vartojimo ginčus;
3) Valstybinė energetikos reguliavimo taryba – vartotojų ir energetikos įmonių, geriamojo vandens tiekimo ir (ar) nuotekų tvarkymo įmonių ginčus dėl apmokėjimo už suvartotą energiją ar paslaugas, dėl valstybės reguliuojamų kainų ir (ar) tarifų taikymo, dėl energetikos įmonių veiklos ar neveikimo tiekiant, skirstant, perduodant, laikant energiją, dėl prisijungimo, energijos ir energijos išteklių tiekimo srautų balansavimo, vartotojų ir energetikos įmonių ginčus dėl energetikos objektų, įrenginių ir apskaitos priemonių naudojimo, energijos tiekimo nutraukimo, sustabdymo ar ribojimo, taip pat vartotojų ir energijos taupymo paslaugų teikėjų ginčus dėl energijos taupymo paslaugų teikimo ir kitus vartotojų ir energetikos įmonių ginčus energetikos srityje;
4) netenka galios 2019-07-01;
5) Lietuvos advokatūros advokatų taryba ar jos sudarytas organas – vartotojų ir advokatų ginčus dėl teisinių paslaugų;
6) Valstybinė vartotojų teisių apsaugos tarnyba – ginčus kitose, šio straipsnio 1 dalies 1–5 punktuose nenurodytose, vartotojų teisių apsaugos srityse.
2. Nagrinėdamos vartojimo ginčus, vartojimo ginčus nagrinėjančios institucijos turi teisę:
1) kreiptis į vartotoją dėl papildomos informacijos pateikimo ir nurodyti šios informacijos pateikimo terminą;
2) pareikalauti iš pardavėjo ar paslaugų teikėjo, kuriam pateiktas vartotojo reikalavimas, per nurodytą terminą pateikti paaiškinimus žodžiu ar raštu ir pateikti įrodymus, reikalingus ginčui išspręsti;
3) gauti iš valstybės ir savivaldybių institucijų ir įstaigų, kitų juridinių ar fizinių asmenų informaciją, reikalingą ginčui išnagrinėti ir sprendimui priimti;
4) gauti iš valstybės ir savivaldybių institucijų ir įstaigų, atsakingų už su ginču susijusią vartojimo sritį, išvadas dėl tos institucijos (įstaigos) kompetencijai priskirtų klausimų;
5) pavesti įgaliotajai vartotojų asociacijai atlikti vartojimo ginčų neteisminio sprendimo procedūros veiksmus, išskyrus sprendimų dėl ginčo esmės, sprendimų atsisakyti nagrinėti vartojimo ginčą, sustabdyti ar nutraukti vartojimo ginčo nagrinėjimą priėmimą.
3. Vartojimo ginčus nagrinėjančios institucijos privalo:
1) užtikrinti interneto svetainės, kurioje būtų aiškiai pateikta informacija apie vartojimo ginčų neteisminio sprendimo procedūrą ir kurioje vartotojai galėtų elektroniniu būdu pateikti prašymus dėl ginčų sprendimo ir jų priedus, veikimą;
2) gavusios prašymą, pateikti patvariojoje laikmenoje informaciją apie vartojimo ginčų neteisminio sprendimo procedūrą;
3) sudaryti galimybę ginčo šalims elektroniniu būdu keistis informacija su vartojimo ginčus nagrinėjančia institucija;
4) spręsti tarptautinius vartojimo ginčus, įskaitant ginčus, kuriems taikomas Reglamentas (ES) Nr. 524/2013;
5) užtikrinti, kad asmens duomenys būtų tvarkomi laikantis asmens duomenų apsaugą reglamentuojančių teisės aktų reikalavimų.
4) spręsti tarptautinius vartojimo ginčus;
5. Šio įstatymo 23–29 straipsniai taikomi tik vartojimo ginčus nagrinėjančioms institucijoms.
6. Vartojimo ginčus nagrinėjančios institucijos nagrinėja visus vartotojų reikalavimus, kylančius iš vartojimo teisinių santykių, dėl kurių gali būti sprendžiama teisme, įskaitant turtinės ir (ar) neturtinės žalos atlyginimo, taip pat netesybų klausimus. Sprendžiant turtinės ir (ar) neturtinės žalos atlyginimo klausimus, taikomos Civilinio kodekso nuostatos dėl civilinės atsakomybės.

### 25eb0dc41b74
Tool says: a number is skipped.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos vartotojų teisių apsaugos  įstatymas

---

## LIETUVOS RESPUBLIKOS ŽEMĖS ĮSTATYMO NR. I-446 2, 7, 8, 9, 10, 11, 13, 13^1, 15, 22, 23, 29, 30^1, 31, 32, 34, 35, 36^1, 36^2, 37, 39, 40, 45, 46, 47, 49, 50, 51
Citing article, long: the part in question whole, the rest shortened:
5 straipsnis. 9 straipsnio pakeitimas
Pakeisti 9 straipsnį ir jį išdėstyti taip:
„9 straipsnis. Valstybinės žemės išnuomojimas
1. Valstybinės žemės sklypus (jų dalis) įstatymų ir kitų teisės aktų nustatyta tvarka išnuomoja:
1) merai – valstybinės žemės sklypus (jų dalis), perduotus patikėjimo teise savivaldybėms. Valstybinės žemės nuomos sutartį sudaro meras arba jo įgaliotas savivaldybės ad […]
2) centralizuotai valdomo valstybės turto valdytojas – kai valstybinės žemės sklypas (jo dalis) yra priskirtas centralizuotai valdomo valstybės turto valdytojo patikėjimo […]
3) kituose įstatymuose nurodyti valstybinės žemės patikėtiniai – šių įstatymų nustatytais atvejais, kai valstybinės žemės sklypai (jų dalys) jiems perduoti patikėjimo tei […]
4) Nacionalinė žemės tarnyba – visais kitais atvejais. Sprendimą išnuomoti valstybinės žemės sklypą (jo dalį) priima ir valstybinės žemės nuomos sutartį sudaro Nacionalin […]
2. Valstybinės žemės nuomos sutartyje turi būti numatyta, kad ši sutartis Lietuvos Respublikos nekilnojamojo turto registro įstatyme nustatyta tvarka per 3 mėnesius nuo j […]
3. Valstybinės žemės sklypo (jo dalies) nuomos terminas nustatomas nuomotojo ir nuomininko susitarimu, ne ilgiau kaip 99 metams. Kai išnuomojamas valstybinės žemės ūkio p […]
4. Valstybinės žemės nuomos sutarties terminas pratęsiamas Vyriausybės nustatyta tvarka. Jeigu valstybinės žemės sklypą šio įstatymo 13^1 straipsnio 3 dalyje nustatyta tv […]
5. Valstybinės žemės sklypas (jo dalis), išskyrus šio straipsnio 6–9^1, 23–24^1 ir 28 dalyse nustatytus atvejus, išnuomojamas aukciono būdu asmeniui, kuris pasiūlo didžia […]
6. Valstybinė žemė išnuomojama be aukciono, jeigu:
1) ji užstatyta fiziniams ir juridiniams asmenims nuosavybės teise priklausančiais ar jų nuomojamais statiniais ar įrenginiais (išskyrus laikinuosius statinius, inžinerin […]
2) Lietuvos Respublikos žemės gelmių įstatymo nustatyta tvarka gautas leidimas naudoti žemės gelmių išteklius ar ertmes;
3) jos reikia įgyvendinti valstybei svarbiais pripažintiems projektams, regioninės svarbos projektams, kuriuos tokiais projektais pripažįsta regiono plėtros taryba, vadov […]
4) šio straipsnio 7 dalyje nustatyto dydžio neviršijantys žemės plotai yra įsiterpę tarp išnuomotų valstybinės žemės sklypų – šių sklypų valstybinės žemės nuomininkams;
5) ji reikalinga koncesijos projektui įgyvendinti – Lietuvos Respublikos koncesijų įstatymo nustatytais atvejais;
6) ji reikalinga valdžios ir privataus subjektų partnerystės sutarčiai įgyvendinti – Investicijų įstatymo nustatytais atvejais;
7) ji yra su įrengtais akvakultūros tvenkiniais (įskaitant užtvankos įrenginių užimtą žemę) – šioje žemėje esančių akvakultūrai naudojamų statinių ar įrenginių savininkam […]
8) ji yra reikalinga pelno nesiekiančiam juridiniam asmeniui, vadovaujantis Atsinaujinančių išteklių energetikos įstatymo 20^2 straipsnio arba Lietuvos Respublikos elektr […]
9) ji šio įstatymo 13^1 straipsnyje nustatyta tvarka yra reikalinga Investicijų įstatymo 13 straipsnio 1 dalies 14 punkte numatytiems privačių investicijų projektams įgyv […]
10) ji reikalinga Lietuvos Respublikos savivaldybės infrastruktūros plėtros įstatyme nurodytai savivaldybės infrastruktūrai vystyti;
11) valstybinė žemė be aukciono gali būti nuomojama ir kitais šiame įstatyme nustatytais atvejais.
7. Įsiterpęs žemės plotas, esantis teritorijose, kuriose pagal teritorijų planavimo dokumentus ar žemės valdos projektus numatoma formuoti vienbučių ir dvibučių gyvenamųj […]
8. Vykdant žemės reformą, valstybinės žemės ūkio paskirties žemės sklypai kaimo gyvenamojoje vietovėje, formuojami pagal žemės reformos žemėtvarkos projektus ar kitus žem […]
1) fiziniai asmenys, įregistravę ūkininko ūkį Ūkininko ūkio įstatymo nustatyta tvarka arba turintys Vyriausybės įgaliotos institucijos nustatytą pasirengimą ūkininkauti;
2) juridiniai asmenys – žemės ūkio produkcijos gamintojai, kurių metinės įplaukos iš prekinės žemės ūkio produkcijos realizavimo sudaro daugiau kaip 50 procentų visų gaun […]
9. Jeigu keli vienodą pirmumo teisę turintys asmenys pageidauja išsinuomoti tą patį valstybinės žemės ūkio paskirties žemės sklypą, jis išnuomojamas tam asmeniui, kuris t […]
9^1. Nacionalinės žemės tarnybos vadovas ar jo įgaliotas viešojo administravimo funkcijas vykdančiame Nacionalinės žemės tarnybos padalinyje vadovaujamas pareigas einanti […]
10. Su žemės sklypų naudotojais, kuriems teisės aktų nustatyta tvarka šie žemės sklypai suteikti asmeniniam ūkiui, valstiečio ūkiui steigti, tarnybinėms daloms ar sodinin […]
11. Prieš merui priimant sprendimą dėl patikėjimo teise perduotų valstybinės žemės sklypų, kurie atitinka šio įstatymo 36^2 straipsnio 8 dalyje nustatytus kriterijus, nuo […]
12. Savivaldybėms išnuomojus joms patikėjimo teise perduotus valstybinės žemės sklypus, valstybinės žemės nuomos sutarčių sąlygų vykdymą prižiūri savivaldybės. Savivaldyb […]
13. Valstybinė miško žemė išnuomojama tik Miškų įstatyme nustatytai veiklai vykdyti.
14. Valstybinės žemės nuomos sutartis nutraukiama prieš terminą valstybinės žemės nuomotojo reikalavimu, kai į šią žemę atkuriamos nuosavybės teisės, išskyrus įstatymų, r […]
15. Vyriausybė nustato be aukciono išnuomotos valstybinės žemės nuomos mokesčio dydžio nustatymo ir mokėjimo tvarką. Nuomininkas valstybinės žemės, išnuomotos be aukciono […]
16. Valstybinės žemės nuomininkai turi teisę naudoti išnuomotą valstybinės žemės sklypą savo veiklai vykdyti nepažeisdami nustatytos pagrindinės žemės naudojimo paskirtie […]
17. Valstybinės žemės nuomos sutartis turi būti nutraukiama prieš terminą valstybinės žemės nuomotojo reikalavimu, jeigu:
1) valstybinės žemės nuomininkas naudoja žemę ne pagal sutartyje ir ne pagal Nekilnojamojo turto kadastre įrašytą pagrindinę žemės naudojimo paskirtį ir (ar) būdą ir vals […]
2) valstybinės žemės nuomininko iniciatyva keičiama pagrindinė žemės sklypo naudojimo paskirtis ir (ar) būdas, išskyrus šio straipsnio 26 dalyje ir šio įstatymo 23 straip […]
3) valstybinės žemės nuomininkas naudoja statinius ir (ar) įrenginius ne pagal Nekilnojamojo turto kadastro informacinėje sistemoje įrašytą jų tiesioginę paskirtį ir gavę […]
4) valstybinės žemės nuomotojui nustačius, kad išnuomoto valstybinės žemės sklypo plotas turi būti sumažintas, nes buvo sunaikinti statiniai ar jų dalis, kuriems eksploat […]
4^1) valstybės valdomos įmonės, kurių daugiau kaip 50 procentų akcijų priklauso valstybei, yra privatizuojamos ir valstybei priklausiančių akcijų bendrovėje lieka mažiau  […]
5) panaikinamas energetikos bendrijos statusas ar ji nevykdo veiklos šio straipsnio 6 dalies 8 punkte nurodytiems tikslams įgyvendinti ir gavusi valstybinės žemės patikėt […]
6) kitais Civiliniame kodekse nustatytais žemės nuomos sutarties nutraukimo pagrindais.
17^1. Valstybinės žemės nuomotojui inicijavus valstybinės žemės nuomos sutarties nutraukimą prieš terminą šio straipsnio 17 dalyje nurodytais atvejais, valstybinės žemės  […]
17^2. Jeigu, pasibaigus valstybinės žemės sklypo (jo dalies) nuomos terminui, valstybinės žemės sklypo (jo dalies) nuomininkas neprašo jo pratęsti, valstybinės žemės skly […]
18. Rezervuoto investicinio valstybinės žemės sklypo nuomos sutartis galioja tol, kol galioja Investicijų įstatymo nustatyta tvarka sudaryta investicijų sutartis. Dėl inv […]
18^1. Ne aukciono būdu išnuomoto valstybinės žemės sklypo nuomos sutartis, sudaryta gynybos ir saugumo pramonės produktų gamybos vystymo projektui įgyvendinti, galioja to […]
19. Laikoma, kad pagal pakeistus pagrindinę žemės naudojimo paskirtį ir (ar) būdą vykdomai veiklai eksploatuojamų žemės sklype esančių statinių ar įrenginių matmenys nepa […]
20. Per 2 metus arba 5 metus, kai vadovaujantis Teritorijų planavimo įstatymu turi būti rengiamas vietovės lygmens teritorijų planavimo dokumentas, nuo sprendimo pakeisti […]
21. Valstybinės žemės nuomos sutartis nutraukiama šio straipsnio 17 dalyje nustatyta tvarka, kai per 2 metus arba 5 metus, kai vadovaujantis Teritorijų planavimo įstatymu […]
22. Jeigu išnuomota valstybinė žemė paimama naudoti visuomenės poreikiams, valstybinės žemės nuomos sutartis nutraukiama prieš terminą, žemės sklype esančių statinių bei  […]
23. Valstybinės žemės nuomotojas išnuomoja be aukciono valstybinės žemės sklypą ar jo dalį, kuriame yra tik apleisti statiniai, išskyrus šio straipsnio 25 dalyje nustatyt […]
1) valstybinės žemės nuomos mokestis, apskaičiuojamas pagal žemės sklypo vertę, nustatytą atliekant privalomąjį turto arba verslo vertinimą Privalomojo turto ir verslo ve […]
2) 2 metų arba 5 metų, kai vadovaujantis Teritorijų planavimo įstatymu turi būti rengiamas vietovės lygmens teritorijų planavimo dokumentas, terminas statybos darbams atl […]
3) įpareigojimas valstybinės žemės nuomininkui iki sutartyje nustatyto termino pabaigos užbaigti statinių statybą ir pateikti tai patvirtinantį dokumentą. Nepateikus stat […]
24. Valstybinės žemės nuomotojas be aukciono išnuomoja valstybinės žemės sklypą ar jo dalį, kuriame yra tik sunykę statiniai, jeigu statiniai sunyko ne dėl statinių savin […]
1) valstybinės žemės nuomos mokestis, apskaičiuojamas pagal žemės sklypo vertę, nustatytą taikant masinį turto vertinimą Nekilnojamojo turto kadastro įstatyme nustatyta t […]
2) 2 metų arba 5 metų, kai vadovaujantis Teritorijų planavimo įstatymu turi būti rengiamas vietovės lygmens teritorijų planavimo dokumentas, terminas statybos darbams atl […]
3) įpareigojimas valstybinės žemės nuomininkui iki sutartyje nustatyto termino pabaigos užbaigti statinių statybą ir pateikti tai patvirtinantį dokumentą. Nepateikus stat […]
24^1. Valstybinės žemės nuomotojas be aukciono išnuomoja valstybinės žemės sklypą ar jo dalį, kuriame yra teisėtai pradėti nebaigti statyti statiniai, jeigu tokio statini […]
1) nuomojamo valstybinės žemės sklypo ar jo dalies dydis, kuris nustatomas pagal statinių duomenis jiems statyti išduodamame statybą leidžiančiame dokumente;
2) įpareigojimas sumokėti atlyginimą už statybą valstybinėje žemėje, apskaičiuotą pagal šio įstatymo 10 straipsnį;
3) valstybinės žemės nuomos mokestis, apskaičiuojamas pagal žemės sklypo vertę, nustatytą taikant masinį turto vertinimą Nekilnojamojo turto kadastro įstatyme nustatyta t […]
4) 2 metų arba 5 metų terminas statybos darbams atlikti, kai vadovaujantis Teritorijų planavimo įstatymu turi būti rengiamas vietovės lygmens teritorijų planavimo dokumen […]
5) įpareigojimas valstybinės žemės nuomininkui per sutartyje nustatytą terminą užbaigti būtent tų statinių, kuriems valstybinės žemės sklypas (jo dalis) buvo išnuomotas,  […]
25. Žemės sklypai neformuojami:
1) Nekilnojamojo turto registro informacinėje sistemoje įregistruotiems statiniams ir (ar) įrenginiams eksploatuoti, kurie turi būti griaunami vadovaujantis teritorijų pl […]
>>> 2) Nekilnojamojo turto registro informacinėje sistemoje įregistruotiems apleistiems statiniams ir (ar) įrenginiams eksploatuoti (išskyrus atvejus, kai siekiant naudoti apleistą statinį pagal paskirtį reikia atlikti tik paprastąjį, kapitalinį remontą ar rekonstravimą nedidinant statinio faktinių ir (ar) statinio projekte, pagal kurį statinys buvo pradėtas statyti iki 2010 m. sausio 1 d., kai statybą leidžiantis dokumentas nebegalioja, numatytų išorės matmenų: ilgio, aukščio, pločio ir pan.). Valstybinės žemės patikėtinis kreipiasi dėl šiame punkte nurodytų statinių ir (ar) įrenginių nugriovimo (nukėlimo ar pašalinimo) į statinių naudojimo priežiūrą vykdančią instituciją dėl statinių naudotojų pareigų įgyvendinimo. Statinių ir (ar) įrenginių savininkas moka padidintą valstybinės žemės nuomos mokestį, kuris taikomas tol, kol statiniai ir (ar) įrenginiai nėra nugriauti (nukelti ar pašalinti). Padidintas mokestis apskaičiuojamas šio straipsnio 17^1 dalyje nustatyta tvarka.
26. Valstybinės žemės nuomotojas išnuomoja valstybinės žemės sklypą statiniams ir (ar) įrenginiams eksploatuoti, kurių paskirtis neatitinka valstybinės žemės sklypo pagri […]
1) valstybinės žemės nuomos mokestis, apskaičiuojamas pagal nekilnojamojo turto vertę, nustatytą atliekant privalomąjį turto arba verslo vertinimą Privalomojo turto ir ve […]
2) 2 metų arba 5 metų, kai vadovaujantis Teritorijų planavimo įstatymu turi būti rengiamas vietovės lygmens teritorijų planavimo dokumentas, terminas, per kurį statinių s […]
3) įpareigojimas valstybinės žemės nuomininkui iki sutartyje nustatyto termino pabaigos pateikti dokumentą apie statinio paskirties atitiktį valstybinės žemės sklypo pagr […]
27. Valstybinė ne miško žemė, apaugusi medžių savaiminukais, kurie yra inventorizuoti, žemės ūkio veiklai nenuomojama.
28. Žemės ūkio paskirties rezervuotas investicinis valstybinės žemės sklypas ar jo dalis iki jo perdavimo neatlygintinai naudotis ar savivaldybėms šio įstatymo 8 straipsn […]
29. Nacionalinės žemės tarnybos vadovas arba jo įgaliotas viešojo administravimo funkcijas vykdančiame Nacionalinės žemės tarnybos padalinyje vadovaujamas pareigas einant […]
1) stambų projektą įgyvendinsiantis investuotojas. Jeigu rezervuotą investicinį valstybinės žemės sklypą pageidauja išsinuomoti keli stambius projektus įgyvendinsiantys i […]
2) investuotojas, įgyvendinsiantis naudingesnį apdirbamosios gamybos ir (ar) mokslinių tyrimų ar taikomosios veiklos privačių investicijų projektą. Ekonomikos ir inovacij […]
3) gynybos ir saugumo pramonės produktų gamybos vystymo projekto vystytojas. Jeigu rezervuotą investicinį valstybinės žemės sklypą pageidauja išsinuomoti keli gynybos ir  […]
30. Šio straipsnio 23, 24 ir 26 dalių nuostatos taikomos ir sudarant susitarimus dėl valstybinės žemės nuomos sutarčių pakeitimo.
31. Kai pagal teritorijų planavimo dokumentą ar žemės valdos projektą keliems savarankiškai funkcionuojantiems statiniams ir (ar) įrenginiams, Nekilnojamojo turto registr […]

### xf3aeba4ee7c
Tool says: a time limit has passed.
Details: terminas 2010-01-01 ankstesnis už priėmimo datą 2025-12-18 | limit: 2010-01-01, adopted: 2025-12-18
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ŽEMĖS ĮSTATYMO NR. I-446 2, 7, 8, 9, 10, 11, 13, 13^1, 15, 22, 23, 29, 30^1, 31, 32, 34, 35, 36^1, 36^2, 37, 39, 40, 45, 46, 47, 49, 50, 51, 52 STRAIPSNIŲ PAKEITIMO IR 55 STRAIPSN

---

## LIETUVOS RESPUBLIKOS VIDAUS TARNYBOS STATUTO PAKEITIMO ĮSTATYMAS
Citing article, whole:
46 straipsnis. Vidaus tarnybos stažas
>>> 1. Pareigūno vidaus tarnybos stažas skaičiuojamas tarnybos pradžia laikant jo priėmimo į vidaus tarnybą datą ir į vidaus tarnybos stažą papildomai įskaitant (tarp jų ir laikotarpius, buvusius iki 1990 m. kovo 11 d.):
1) faktinį tarnybos vidaus reikalų, krašto apsaugos, valstybės saugumo, prokuratūros sistemose, Specialiųjų tyrimų tarnyboje, Kalėjimų departamente prie Lietuvos Respublikos teisingumo ministerijos (toliau – Kalėjimų departamentas), jam pavaldžiose įstaigose ir valstybės įmonėse ir Lietuvos muitinėje laiką nuo paskyrimo į pareigūno pareigas ar kario statuso įgijimo dienos;
2) darbo įstaigose ir organizacijose laiką, jeigu pareigūnas buvo nusiųstas dirbti į jas būdamas įtrauktas į Vidaus reikalų ministerijos, Lietuvos Respublikos valstybės saugumo departamento ar Lietuvos Respublikos krašto apsaugos ministerijos kadrų rezervą ar Specialiųjų tyrimų tarnybos personalo rezervą;
3) nuteisto pareigūno ar kario bausmės atlikimo laiką, jeigu vėliau jis išteisintas;
4) faktinį tarnybos kitų valstybių ginkluotosiose pajėgose, pasienio tarnyboje, vidaus reikalų ir kitose tarnybose (išskyrus tarnybą naikintojų būriuose ir batalionuose) laiką – Vyriausybės nustatyta tvarka;
5) darbo policijoje (milicijoje), Valstybės sienos apsaugos tarnyboje, vidaus tarnybos, valstybės saugumo, krašto apsaugos ir prokuratūros sistemose, Kalėjimų departamente ir jam pavaldžiose įstaigose ir valstybinėse įmonėse laiką Darbo sutarties įstatymo pagrindais, jeigu vėliau tos pareigos priskirtos pareigūno pareigoms;
6) darbo laiką, dirbtą profesionaliosios priešgaisrinės apsaugos padalinio vadovu, operatyviniu budėtoju, profilaktikos instruktoriumi, sargybos viršininku, skyrininku, ugniagesiu (gaisrininku), vairuotoju, dispečeriu, dujų ir dūmų apsaugos tarnybos meistru (priešdūminės ir priešdujinės tarnybos meistru) Darbo sutarties įstatymo pagrindais, jeigu vėliau šis darbuotojas buvo paskirtas statutiniu priešgaisrinės apsaugos pareigūnu;
>>> 7) vieną tarnybos ar darbo dieną Lietuvos Respublikos krašto apsaugos departamento struktūriniuose padaliniuose nuo 1990 m. balandžio 25 d. iki 1991 m. rugpjūčio 23 d., Valstybės saugumo departamento prie Lietuvos Respublikos Vyriausybės sistemoje nuo 1990 m. kovo 26 d. iki 1991 m. rugpjūčio 23 d. ir Lietuvos Respublikos Aukščiausiosios Tarybos Apsaugos skyriuje nuo 1990 m. birželio 8 d. iki 1991 m. rugpjūčio 23 d. – kaip tris tarnybos dienas;
>>> 8) pareigūnui, pradėjusiam tarnauti ar dirbti Lietuvos Respublikos krašto apsaugos sistemoje, ir asmeniui, pradėjusiam tarnauti ar dirbti Lietuvos Respublikos Aukščiausiosios Tarybos Apsaugos skyriuje iki 1991 m. gruodžio 31 d., taip pat Valstybės saugumo departamente prie Lietuvos Respublikos Vyriausybės nuo 1990 m. kovo 26 d. iki 1991 m. gruodžio 2 d. ir Lietuvos Respublikos nacionalinio saugumo tarnyboje nuo 1991 m. gruodžio 2 d. iki 1991 m. gruodžio 31 d., – 80 procentų iki šio laiko turėto darbo stažo;
9) mokymosi vidaus reikalų profesinio mokymo įstaigose, aukštosiose, specialiosiose vidurinėse, aukštesniosiose Lietuvos Respublikos policijos (vidaus reikalų), saugumo ir karo mokyklose laiką. Mokymosi tokiose pat kitų valstybių mokyklose laikas gali būti įskaitytas į vidaus tarnybos stažą Vyriausybės nustatyta tvarka. Į vidaus tarnybos stažą taip pat įskaitoma pusė mokymosi kitose aukštosiose mokyklose laiko, jeigu jas baigę asmenys per 3 mėnesius raštu pareiškė valią stoti į vidaus tarnybą, pailginant šį 3 mėnesių laikotarpį ligos, nėštumo ir gimdymo bei tėvystės atostogų, taip pat būtinosios tarnybos kariuomenėje ar dalyvavimo kariniuose mokymuose trukme;
10) pareigūno laikinojo nedarbingumo laiką, kasmetinių, papildomų, nėštumo ir gimdymo, tėvystės, vaiko priežiūros, mokymosi, persikėlimo ir nemokamų atostogų laiką, priverstinės pravaikštos dėl neteisėto atleidimo iš pareigų laiką, taip pat buvimo Vidaus reikalų ministerijos personalo žinioje laiką;
11) vieną tarnybos dieną tarptautinių organizacijų misijose Vyriausybės siuntimu taikos įvedimo misijose – kaip 3 dienas, taikos palaikymo misijose ir patarėjų bei stebėtojų misijose – kaip 2 dienas.
2. Priedo už tarnybos Lietuvos valstybei stažą dydis yra 3 procentai pareiginės algos už kiekvienus 3 metus, įskaičiuojamus į pagal šio straipsnio 1 dalyje nustatytą vidaus tarnybos stažą, į jį papildomai įskaitant Valstybės tarnybos įstatyme nustatytą valstybės tarnautojo tarnybos stažą. Priedas už tarnybos Lietuvos valstybei stažą negali viršyti 30 procentų pareiginės algos.

### x064585b7972
Tool says: a time limit has passed.
Details: terminas 1990-03-11 ankstesnis už priėmimo datą 2015-06-25 | limit: 1990-03-11, adopted: 2015-06-25
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VIDAUS TARNYBOS STATUTO PAKEITIMO ĮSTATYMAS

### xcdc979f1eb4
Tool says: a time limit has passed.
Details: terminas 1991-08-23 ankstesnis už priėmimo datą 2015-06-25 | limit: 1991-08-23, adopted: 2015-06-25
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VIDAUS TARNYBOS STATUTO PAKEITIMO ĮSTATYMAS

### x3c183bd3f07
Tool says: a time limit has passed.
Details: terminas 1991-08-23 ankstesnis už priėmimo datą 2015-06-25 | limit: 1991-08-23, adopted: 2015-06-25
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VIDAUS TARNYBOS STATUTO PAKEITIMO ĮSTATYMAS

### xf3ce1e78da7
Tool says: a time limit has passed.
Details: terminas 1991-08-23 ankstesnis už priėmimo datą 2015-06-25 | limit: 1991-08-23, adopted: 2015-06-25
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VIDAUS TARNYBOS STATUTO PAKEITIMO ĮSTATYMAS

### xccadb444167
Tool says: a time limit has passed.
Details: terminas 1991-12-31 ankstesnis už priėmimo datą 2015-06-25 | limit: 1991-12-31, adopted: 2015-06-25
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VIDAUS TARNYBOS STATUTO PAKEITIMO ĮSTATYMAS

### x020750d256b
Tool says: a time limit has passed.
Details: terminas 1991-12-02 ankstesnis už priėmimo datą 2015-06-25 | limit: 1991-12-02, adopted: 2015-06-25
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VIDAUS TARNYBOS STATUTO PAKEITIMO ĮSTATYMAS

### xa8de33dafc1
Tool says: a time limit has passed.
Details: terminas 1991-12-31 ankstesnis už priėmimo datą 2015-06-25 | limit: 1991-12-31, adopted: 2015-06-25
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VIDAUS TARNYBOS STATUTO PAKEITIMO ĮSTATYMAS

---

## LIETUVOS RESPUBLIKOS DRAUDIMO Į S T A T Y M A S
Citing article, whole:
>>> Asmenys, iki 2000 m. rugsėjo 1 d. tapę draudimo brokerių įmonių vadovais ir iki šiol einantys šias pareigas, per 30 dienų nuo šio Įstatymo įsigaliojimo be kvalifikacinio egzamino įrašomi į draudimo brokerių sąrašą ir jiems išduodamas nustatytos formos pažymėjimas, jei Valstybinės draudimo priežiūros tarnybos prie Finansų ministerijos valdyba nuo 2000 m.

### x13c904fe8d3
Tool says: a time limit has passed.
Details: terminas 2000-09-01 ankstesnis už priėmimo datą 2003-09-18 | limit: 2000-09-01, adopted: 2003-09-18
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS DRAUDIMO Į S T A T Y M A S

---

## Lietuvos Respublikos sveikatos draudimo įstatymas
Citing article, whole:
12^2 straipsnis. Medicinos priemonių, būtinų apdraustųjų sveikatos priežiūrai namuose užtikrinti, nuomos išlaidų kompensavimas
1. Medicinos priemonių nuomos išlaidos kompensuojamos Privalomojo sveikatos draudimo fondo biudžeto lėšomis apdraustiesiems, kuriems šios medicinos priemonės pagal gydytojų konsiliumo išvadą yra būtinos sveikatos priežiūrai namuose užtikrinti.
>>> 2. Privalomojo sveikatos draudimo fondo biudžeto lėšomis kompensuojamos tik tų medicinos priemonių nuomos išlaidos apdraustiesiems, kurios įrašytos į Privalomojo sveikatos draudimo fondo biudžeto lėšomis nuomojamų medicinos priemonių, būtinų sveikatos priežiūrai namuose užtikrinti, sąrašą. Šį sąrašą ir nurodytų medicinos priemonių nuomos išlaidų kompensavimo tvarką tvirtina sveikatos apsaugos ministras, įvertinęs Valstybinės ligonių kasos ir Privalomojo sveikatos draudimo tarybos nuomones.
>>> 3. Medicinos priemonės į šio straipsnio 2 dalyje nurodytą sąrašą įrašomos ir iš jo išbraukiamos įvertinus Valstybinės ligonių kasos bei Privalomojo sveikatos draudimo tarybos nuomones ir vadovaujantis visais šiais kriterijais:
1) medicinos priemonė turi būti skirta apdraustųjų gyvybinėms funkcijoms namuose palaikyti ar ilgalaikei medicininei intervencijai namuose atlikti;
2) medicinos priemonės turi atitikti Sveikatos sistemos įstatyme, sveikatos apsaugos ministro ar jo įgaliotos institucijos patvirtintuose teisės aktuose nustatytus medicinos priemonių pateikimo rinkai ir platinimo reikalavimus;
3) turi būti finansinės galimybės kompensuoti medicinos priemonės nuomos išlaidas (jos įvertinamos atsižvelgiant į Privalomojo sveikatos draudimo fondo biudžetą).
4. Į šio straipsnio 2 dalyje nurodytą sąrašą įtrauktų medicinos priemonių nuomos bazines kainas ir bazinių kainų nustatymo metodiką tvirtina sveikatos apsaugos ministras.
5. Apdraustiesiems medicinos priemonių, įrašytų į šio straipsnio 2 dalyje nurodytą sąrašą, nuomos bazinė kaina kompensuojama 100 procentų, neviršijant faktinių medicinos priemonių nuomos išlaidų.
III SKYRIUS
PRIVALOMOJO SVEIKATOS DRAUDIMO FINANSAI

### 94cbf1ebdc84
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Privalomojo sveikatos draudimo taryba“, kuri paskutinį teisės aktą registre priėmė 2002-04-23
Register: „Privalomojo sveikatos draudimo taryba“ adopted 36 acts, the first 1999-02-11, the last 2002-04-23.
Adopted / register number of the citing law: Lietuvos Respublikos sveikatos draudimo įstatymas

### 5efa5c823b27
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Privalomojo sveikatos draudimo taryba“, kuri paskutinį teisės aktą registre priėmė 2002-04-23
Register: „Privalomojo sveikatos draudimo taryba“ adopted 36 acts, the first 1999-02-11, the last 2002-04-23.
Adopted / register number of the citing law: Lietuvos Respublikos sveikatos draudimo įstatymas

---

## Lietuvos Respublikos saugiųjų dokumentų ir saugiųjų dokumentų blankų gamybos įstatymas
Citing article, whole:
6 straipsnis. Technologinės apsaugos lygiai ir polygiai
1. Saugieji dokumentai ir saugieji dokumentų blankai skirstomi pagal technologinės apsaugos lygius į:
1) aukščiausio technologinės apsaugos lygio;
2) aukštesniojo technologinės apsaugos lygio;
3) vidutinio technologinės apsaugos lygio;
4) žemiausio technologinės apsaugos lygio.
2. Technologinės apsaugos lygiai skirstomi į polygius.
>>> 3. Saugiųjų dokumentų ir saugiųjų dokumentų blankų technologinės apsaugos nustatymo komisija (toliau – Komisija) suskirsto technologinės apsaugos lygius į polygius, nustato technologinės apsaugos priemonių kiekį polygiuose, paskirstydama technologinės apsaugos priemones polygiuose pagal technologinės apsaugos priemonių lygius.
4. Vyriausybės vertybinius popierius, banderoles, keleivinio transporto bilietus, oficialiuosius žymėjimo ženklus, dokumentų blankus vertina ir technologinės apsaugos lygiui ir polygiui priskiria Komisija po Vyriausybės vertybinių popierių, banderolių, keleivinio transporto bilietų, oficialiųjų žymėjimo ženklų, dokumentų blankų privalomąją formą patvirtinančio teisės akto paskelbimo, jei toks skelbimas teisės aktais yra numatytas.
5. Komisijos sprendimai skelbiami leidinio „Valstybės žinios“ priede „Informaciniai pranešimai“.
6. Komisiją sudaro 6 nariai – po vieną atstovą iš Tarnybos, Migracijos departamento prie Lietuvos Respublikos vidaus reikalų ministerijos, Finansų ministerijos, Lietuvos Respublikos užsienio reikalų ministerijos, Lietuvos teismo ekspertizės centro ir Policijos departamento prie Lietuvos Respublikos vidaus reikalų ministerijos. Komisijos personalinę sudėtį, pirmininką ir darbo reglamentą tvirtina Lietuvos Respublikos Vyriausybė ar jos įgaliota institucija.
7. Komisijos posėdžiuose privalo dalyvauti tvirtinančios įstaigos atstovas. Prireikus į Komisijos posėdžius gali būti kviečiami ir kitų institucijų atstovai, nepriklausomi ekspertai.

### 514d5f3c3892
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Saugiųjų dokumentų ir saugiųjų dokumentų blankų technologinės apsaugos nustatymo komisija“, kuri paskutinį teisės aktą registre priėmė 2013-12-19
Register: „Saugiųjų dokumentų ir saugiųjų dokumentų blankų technologinės apsaugos nustatymo komisija“ adopted 73 acts, the first 2008-01-25, the last 2013-12-19.
Adopted / register number of the citing law: Lietuvos Respublikos saugiųjų dokumentų ir saugiųjų dokumentų blankų gamybos įstatymas

---

## Lietuvos Respublikos Konstitucinio Teismo įstatymas
Citing article, whole:
26 straipsnis. Respublikos Prezidento, Seimo ir Vyriausybės aktų galiojimo
¶1 sustabdymas
¶2 Tais atvejais, kai Konstitucinis Teismas gauna Respublikos Prezidento teikimą ištirti, ar Vyriausybės aktas atitinka Konstituciją ir įstatymus, arba kai Konstitucinis Teismas gauna Seimo nutarimą, kuriame prašoma ištirti, ar Lietuvos Respublikos įstatymas, kitas Seimo priimtas aktas atitinka Konstituciją, ar Respublikos Prezidento aktas, Vyriausybės aktas atitinka Konstituciją ir įstatymus, ne vėliau kaip per 3 dienas turi būti atliktas išankstinis tos medžiagos tyrimas ir tvarkomajame Konstitucinio Teismo posėdyje išspręstas klausimas, ar priimti prašymą nagrinėti Konstituciniame Teisme.
>>> ¶3 Jeigu Konstitucinis Teismas priima sprendimą priimti nagrinėti prašymą, Konstitucinio Teismo pirmininkas tuoj pat apie tai paskelbia Konstitucinio Teismo interneto svetainėje ir Teisės aktų registro tvarkytojui pateikia pranešimą, kuriame nurodo tikslų ginčijamo akto pavadinimą, jo priėmimo datą ir tai, kad pagal Lietuvos Respublikos Konstitucijos 106 straipsnį minėto akto galiojimas sustabdomas nuo šio pranešimo oficialaus paskelbimo Teisės aktų registre dienos iki Konstitucinio Teismo nutarimo dėl šios bylos paskelbimo. Teisės aktų registro tvarkytojo gautas Konstitucinio Teismo pirmininko pranešimas nedelsiant paskelbiamas Teisės aktų registre.
>>> ¶4 Tais atvejais, kai Konstitucinis Teismas, išnagrinėjęs bylą, priima nutarimą, kad ginčijamas aktas neprieštarauja Konstitucijai, Konstitucinio Teismo pirmininkas tuoj pat apie tai oficialiai paskelbia šio straipsnio antrojoje dalyje nustatyta tvarka. Šiame Konstitucinio Teismo pirmininko pranešime nurodomas tikslus ginčijamo akto pavadinimas, priėmimo data, Konstitucinio Teismo nutarimo šiuo klausimu esmė, jo priėmimo data, taip pat tai, kad nuo šio nutarimo paskelbimo dienos atstatomas sustabdytojo akto galiojimas.

### 252e84e2aee5
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos Konstitucinio Teismo įstatymas

### 830a14234ac0
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos Konstitucinio Teismo įstatymas

---

## Lietuvos Respublikos koncesijų įstatymas
Citing article, whole:
24 straipsnis. Pasiūlymų ir paraiškų elektroninio gavimo priemonėms ir prietaisams keliami reikalavimai
¶1 Pasiūlymų ir paraiškų elektroninio gavimo priemonės ir prietaisai, naudojant technines priemones ir laikantis atitinkamų procedūrų, turi bent jau užtikrinti, kad:
1) būtų galima nustatyti tikslų pasiūlymų ir paraiškų pateikimo laiką ir datą;
2) būtų tinkamai užtikrinta, kad iki nustatyto termino pabaigos niekas negalėtų susipažinti su duomenimis, perduotais pagal šiame straipsnyje nustatytus reikalavimus;
3) tik valstybės informacinės sistemos tvarkytojo ar analogiškas funkcijas atliekančio asmens, jeigu naudojama ne valstybės informacinė sistema, įgalioti asmenys (toliau šiame straipsnyje – įgalioti asmenys) galėtų nustatyti arba pakeisti datas, kada galima pirmą kartą peržiūrėti gautus duomenis;
4) skirtingais koncesijos suteikimo procedūrų etapais visi pateikti duomenys ar jų dalis būtų peržiūrimi tik įgaliotų asmenų;
5) tik įgalioti asmenys ir tik po nustatyto termino galėtų sudaryti galimybę susipažinti su gautais duomenimis;
6) gauti ir remiantis šiais reikalavimais peržiūrėti duomenys būtų prieinami tik asmenims, įgaliotiems su tokiais duomenimis susipažinti;
7) būtų įmanoma tiksliai nustatyti draudimo peržiūrėti informaciją ar šio straipsnio 2–6 punktų pažeidimus, ar bandymus padaryti tokius pažeidimus;
8) suinteresuotiems asmenims būtų prieinamos instrukcijos dėl paraiškų ir pasiūlymų teikimo, įskaitant šifravimą ir laiko žymas;
>>> 9) atsižvelgiant į susijusią riziką įvairiais koncesijos suteikimo procedūros etapais, būtų laikomasi įstatymuose reikalaujamo elektroninių priemonių saugumo. Šiuo tikslu suteikiančioji institucija gali reikalauti iš ekonominės veiklos vykdytojo patvirtinti teikiamus pasiūlymus, paraiškas saugiu elektroniniu parašu, laikantis šio įstatymo [[25 straipsnio 2 dalyje]] nustatytų reikalavimų.

### 611aa8c92e36
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 24 str. 1 d. 9 p. siunčia į 25 str. 2 d., o 25 str. 2 d. ( koncesijų įstatymas) siunčia atgal į 24 str. 1 d. 9 p.
Reference: „25 straipsnio 2 dalyje“ at 24 str. 1 d. 9 p.
The other provision (25 str. 2 d.): Jeigu suteikiančioji institucija prašo iš ekonominės veiklos vykdytojo saugaus elektroninio parašo pagal šio įstatymo 24 straipsnio 9 punktą, parašas turi būti patvirtintas galiojančiu kvalifikuotu sertifikatu ir turi atitikti Lietuvos Respublikos elektroninio parašo įstatymo nustatytus reikalavimus.
Adopted / register number of the citing law: Lietuvos Respublikos koncesijų įstatymas

---

## Lietuvos Respublikos asmenų, nukentėjusių nuo 1939-1990 metų okupacijų, teisinio statuso įstatymas
Citing article, whole:
5 straipsnis. Tremtiniai ir jiems prilyginti asmenys
1. Tremtiniais pripažįstami:
1) asmenys, okupacinių režimų struktūrų arba teismų sprendimais dėl politinių ar kilmės motyvų priversti išsikelti iš Lietuvos arba prievarta iškeldinti iš nuolatinės gyvenamosios vietos (ištremti) už Lietuvos ribų;
2) asmenys, okupacinių režimų struktūrų arba teismo sprendimais dėl politinių ar kilmės motyvų priversti išsikelti arba prievarta iškeldinti iš nuolatinės gyvenamosios vietos ir priversti apsigyventi arba prievarta apgyvendinti nurodytoje vietoje (nutremti), pritaikius specialios įskaitos (komendantūros) sąlygas arba apribojus gyvenamosios vietos pasirinkimo teisę (uždraudus grįžti ir gyventi Lietuvoje);
3) asmenys, kurie, pasibaigus jų įkalinimo laikui, dėl politinių ar kilmės motyvų buvo prievarta apgyvendinti nustatytoje vietoje (nutremti), pritaikius specialios įskaitos (komendantūros) sąlygas;
4) asmenys, kuriems, pasibaigus jų įkalinimo laikui arba panaikinus specialios įskaitos (komendantūros) sąlygas, dėl politinių ar kilmės motyvų buvo uždrausta grįžti ir gyventi Lietuvoje (ištremti);
5) asmenys, gimę tremtinių šeimose trėmimo metu ir tremtyje, jeigu bent vienas iš tėvų buvo tremtinys ir jeigu bent vienam iš tėvų buvo taikomas specialios įskaitos (komendantūros) sąlygos arba buvo apribota gyvenamosios vietos pasirinkimo teisė (uždrausta grįžti ir gyventi Lietuvoje);
6) asmenys, savo noru nuvykę pas savo šeimos narius į tremtį ir patekę į tremtinio teisinę padėtį, tai yra jiems buvo taikomos specialios įskaitos (komendantūros) sąlygos arba buvo apribota gyvenamosios vietos pasirinkimo teisė (uždrausta grįžti ir gyventi Lietuvoje).
2. Tremtiniams prilygintais asmenimis pripažįstami:
1) tremtinių šeimos nariai, kurie nebuvo įrašyti į tremiamųjų sąrašus, atvykę ir nuolat gyvenę pas savo šeimos narius (tėvus, įtėvius, globėjus, vaikus, įvaikius ar sutuoktinius), kuriems tuo metu buvo taikomos specialios įskaitos (komendantūros) sąlygos arba buvo apribota gyvenamosios vietos pasirinkimo teisė (uždrausta grįžti ir gyventi Lietuvoje);
2) asmenys, įrašyti į tremiamųjų sąrašus ir trėmimo metu pabėgę, pasislėpę arba kitaip išvengę trėmimo, jeigu jie trėmimo metu buvo nepilnamečiai arba pilnamečiai, tačiau toliau negalėjo legaliai gyventi savo ankstesnėje nuolatinėje gyvenamojoje vietoje, taip pat įkalintų, ištremtų ar įrašytų į tremiamųjų sąrašus asmenų nepilnamečiai vaikai. Įrašymo į tremiamųjų sąrašus sąlyga nebūtina nepilnamečiams vaikams, išvengusiems tremties, jei abu tėvai (įtėviai) buvo įkalinti, ištremti arba vienas įkalintas, o kitas ištremtas ar įrašytas į tremiamųjų sąrašus arba turėtas vienintelis iš tėvų (įtėvių) buvo įkalintas, ištremtas ar įrašytas į tremiamųjų sąrašus;
3) bent vieno iš tėvų (įtėvių) įkalinimo metu buvę nepilnamečiai politinių kalinių vaikai (įvaikiai) ir politinių kalinių sutuoktiniai, jeigu šeima tuo metu negalėjo legaliai gyventi ankstesnėje nuolatinėje gyvenamojoje vietoje;
4) asmenys, okupacinių režimų struktūrų arba teismų sprendimais dėl politinių ar kilmės motyvų priversti išsikelti arba prievarta iškeldinti iš nuolatinės gyvenamosios vietos (ištremti), arba prievarta apgyvendinti nurodytoje vietoje (nutremti), pritaikius specialios įskaitos (komendantūros) sąlygas arba apribojus gyvenamosios vietos pasirinkimo teisę, jeigu šiuo metu jie yra Lietuvos Respublikos piliečiai;
5) asmenys, gimę (įvaikinti):
a) politinių kalinių ar tremtinių šeimose tremtyje arba už Lietuvos ribų, jeigu bent vienas iš tėvų (įtėvių) tuo metu buvo politinis kalinys ar tremtinys, kuriam pasibaigė įkalinimo ar tremties (ištrėmimo, nutrėmimo) laikas, kai nėra archyvinių įrodymų, kad abiem tėvams (įtėviams) arba turėtam vieninteliam iš tėvų (įtėvių) buvo leista grįžti ir gyventi Lietuvoje;
b) 1965 m. sausio 1 d. ir vėliau buvusių politinių kalinių ar tremtinių šeimose už Lietuvos ribų, jeigu bent vienam iš tėvų (įtėvių) buvo suvaržytos galimybės grįžti į Lietuvą, buvo ribojamas gyvenamosios vietos įregistravimas ir įsidarbinimas Lietuvoje ir dėl šių aplinkybių jis per 6 metus nuo leidimo grįžti į Lietuvą datos nebuvo grįžęs į Lietuvą, kai šias aplinkybes asmenys pagrindžia dokumentais (jeigu tokių dokumentų nėra, aplinkybės turi būti nustatomos bendrosios kompetencijos teismo sprendimu kaip juridinę reikšmę turintis faktas);
>>> c) iki 1964 m. gruodžio 31 d. buvusių politinių kalinių ar tremtinių šeimose už Lietuvos ribų, jeigu bent vienam iš tėvų (įtėvių) tuo metu buvo pasibaigęs įkalinimo ar tremties (ištrėmimo, nutrėmimo, uždraudimo grįžti į Lietuvą) laikas ir kuris iki vaiko gimimo nebuvo grįžęs nuolat gyventi į Lietuvą.
>>> 3. Asmeniui, kuriam buvo apribota gyvenamosios vietos pasirinkimo teisė (uždrausta grįžti ir gyventi Lietuvoje), pateikus Lietuvos Aukščiausiojo Teismo, Generalinės prokuratūros ir Lietuvos ypatingojo archyvo bei kitų valstybių įgaliotų institucijų išduotus dokumentus, kad nėra duomenų apie šio apribojimo panaikinimo datą, leidimo grįžti ir gyventi data šio straipsnio 1 dalyje ir 2 dalies 1 punkte išvardytais atvejais laikoma faktinio grįžimo į Lietuvą data, bet ne vėlesnė kaip iki 1990 m. kovo 11 d.
4. Šio straipsnio 1 ir 2 dalyse išvardytiems asmenims pripažįstamas nuo okupacijų nukentėjusio asmens – tremtinio teisinis statusas.

### x4829c65b742
Tool says: a time limit has passed.
Details: terminas 1964-12-31 ankstesnis už priėmimo datą 1997-06-30 | limit: 1964-12-31, adopted: 1997-06-30
Adopted / register number of the citing law: Lietuvos Respublikos asmenų, nukentėjusių nuo 1939-1990 metų okupacijų, teisinio statuso įstatymas

### x1f362ff9590
Tool says: a time limit has passed.
Details: terminas 1990-03-11 ankstesnis už priėmimo datą 1997-06-30 | limit: 1990-03-11, adopted: 1997-06-30
Adopted / register number of the citing law: Lietuvos Respublikos asmenų, nukentėjusių nuo 1939-1990 metų okupacijų, teisinio statuso įstatymas

---

## Lietuvos Respublikos tautinio paveldo produktų įstatymas
Citing article, whole:
2 straipsnis. Pagrindinės šio įstatymo sąvokos
1. Autentiškas tradicinis gaminys – išlikęs natūra arba dokumentuotas etninės kultūros tradicijoje gyvavęs tipiškas gaminys, kuriam būdingas tam tikras sukūrimo būdas ir (arba) kiti kokybiniai ypatumai.
2. Gamtos gėrybių produktas – tradiciniais būdais surinkti ir paruošti grybai, laukiniai augalai ar jų dalys.
>>> 3. Senoji tradicinio gaminio gamybos technologija – visuma gamybos būdų ir priemonių, įprastai naudotų tradicinio gaminio gamybai iki 1925 m. gruodžio 31 d. visoje Lietuvoje ar jos etnografiniame regione.
4. Tautinio paveldo produktas – tradicinis gaminys, tradicinės veislės augalas, gyvūnas ar jų produktas, gamtos gėrybių produktas, taip pat tradicinė paslauga, tradicinė mugė, pasižymintys istoriškai Lietuvoje ar jos etnografiniame regione susiklosčiusia forma, sudėtimi ar kitais kokybiniais ypatumais ir sertifikuoti pagal šio įstatymo nuostatas.
5. Tautinio paveldo produkto ženklas – vaizdinis žymuo, kuriuo žymimas tautinio paveldo produktas.
6. Tautinio paveldo produktų kūrėjas – tradicinis amatininkas arba Lietuvos Respublikoje įsteigtas juridinis asmuo, kita organizacija ar jos filialas (-ai), kuriantys ar gaminantys sertifikuotus tradicinius gaminius, veisiantys ir auginantys sertifikuotų tradicinių veislių augalus ar gyvūnus, tradiciniais būdais ruošiantys gamtos gėrybių produktus ir (arba) teikiantys sertifikuotas tradicines paslaugas Lietuvos Respublikoje.
7. Tautinis paveldas – praeityje tautos sukurtas ir iki šių dienų išlikęs materialusis ir nematerialusis etninės kultūros paveldas.
>>> 8. Tradicinė augalų ar gyvūnų auginimo technologija – tradicinių veislių augalų ar gyvūnų auginimo būdas, taikytas iki 1925 m. gruodžio 31 d. visoje Lietuvoje ar jos etnografiniame regione.
9. Tradicinė augalų ar gyvūnų veislė – nacionalinė senoji augalų ar gyvūnų veislė.
10. Tradicinė mugė – istoriškai susiklosčiusias kultūros tradicijas turintis Lietuvos etnografiniame regione organizuojamas renginys, kurio pagrindinis tikslas – demonstruoti ir (arba) realizuoti sertifikuotus tradicinius gaminius, sertifikuotų tradicinių veislių augalus, gyvūnus ar jų produktus, gamtos gėrybių produktus ir teikti sertifikuotas tradicines paslaugas.
11. Tradicinė paslauga – etnine kultūra grindžiama paslauga, įskaitant folkloro (muzikinio, sakytinio ir kitokio) kūrinių atlikimą, tradicinių renginių (kalendorinių ir šeimos švenčių) organizavimą.
>>> 12. Tradicinės žaliavos – medžiagos, įprastai naudotos tradicinių gaminių gamybai iki 1925 m. gruodžio 31 d. visoje Lietuvoje ar jos etnografiniame regione.
13. Tradicinis amatas – iš kartos į kartą perduodama patirtimi ir specialiais įgūdžiais grindžiama individuali ar kolektyvinė veikla, skirta tradiciniams gaminiams kurti ar gaminti, tradicinių veislių augalams ar gyvūnams veisti ir auginti, gamtos gėrybių produktams tradiciniais būdais ruošti, tradicinėms paslaugoms teikti.
14. Tradicinis amatininkas – fizinis asmuo, kuriantis ar gaminantis sertifikuotus tradicinius gaminius, veisiantis ir auginantis sertifikuotų tradicinių veislių augalus ar gyvūnus, tradiciniais būdais ruošiantis gamtos gėrybių produktus ir (arba) teikiantis sertifikuotas tradicines paslaugas Lietuvos Respublikoje.
15. Tradicinis gaminys – nemasinės gamybos etninio materialiojo paveldo gaminys, pagamintas iš tradicinių žaliavų rankomis arba naudojant senąsias ar jas atitinkančias naujas technologijas, išsaugant unikalias kokybines gaminių savybes ir sudėtį.
16. Tradicinių amatų centras – Lietuvos Respublikoje įsteigtas juridinis asmuo, kita organizacija ar jos filialas (-ai), vienijantys tautinio paveldo produktų kūrėjus ir atliekantys kitas šio įstatymo 21 straipsnio 4 dalyje nustatytas pareigas.
17. Tradicinių amatų meistras – tradicinis amatininkas, kuris geba perduoti tradicinių amatų įgūdžius kitiems asmenims ir kuris pagal šio įstatymo nuostatas yra pripažintas tradicinių amatų meistru.
18. Sąvokos „etninė kultūra“, „etninės kultūros gyvoji tradicija“ ir „etnografinis regionas“ suprantamos taip, kaip apibrėžiamos Lietuvos Respublikos etninės kultūros valstybinės globos pagrindų įstatyme.

### xd29c3157231
Tool says: a time limit has passed.
Details: terminas 1925-12-31 ankstesnis už priėmimo datą 2007-06-26 | limit: 1925-12-31, adopted: 2007-06-26
Adopted / register number of the citing law: Lietuvos Respublikos tautinio paveldo produktų įstatymas

### xb377e7dbde6
Tool says: a time limit has passed.
Details: terminas 1925-12-31 ankstesnis už priėmimo datą 2007-06-26 | limit: 1925-12-31, adopted: 2007-06-26
Adopted / register number of the citing law: Lietuvos Respublikos tautinio paveldo produktų įstatymas

### xba521e9c9b8
Tool says: a time limit has passed.
Details: terminas 1925-12-31 ankstesnis už priėmimo datą 2007-06-26 | limit: 1925-12-31, adopted: 2007-06-26
Adopted / register number of the citing law: Lietuvos Respublikos tautinio paveldo produktų įstatymas

---

## LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 1, 2, 5, 6, 10, 13, 20, 23, 35, 36, 38, 39, 40, 41, 58, 59 STRAIPSNIŲ, III SKYRIAUS IR ĮSTAT
Citing article, whole:
11 straipsnis. 36 straipsnio pakeitimas
1. Pakeisti 36 straipsnio 1 dalies 2 punktą ir jį išdėstyti taip:
>>> „2) pripažinti asmenimis su negalia (iki 2023 m. gruodžio 31 d. – nedarbingais ar iš dalies darbingais, iki 2005 m. liepos 1 d. – invalidais) našlė arba našlys, jeigu jie atitinka vieną iš šių sąlygų:
>>> a) buvo pripažinti asmenimis su negalia (iki 2023 m. gruodžio 31 d. – nedarbingais ar iš dalies darbingais, iki 2005 m. liepos 1 d. – invalidais) iki sutuoktinio mirties arba per 5 metus po sutuoktinio mirties;
>>> b) buvo pripažinti asmenimis su negalia (iki 2023 m. gruodžio 31 d. – nedarbingais ar iš dalies darbingais, iki 2005 m. liepos 1 d. – invalidais) tuo metu, kai slaugė namuose mirusiojo vaikus (įvaikius) iki 18 metų, kuriems buvo nustatytas neįgalumo lygis, arba pripažintus asmenimis su negalia (iki 2023 m. gruodžio 31 d. – neįgaliaisiais, iki 2005 m. liepos 1 d. – invalidais), taip pat mirusiojo vaikus (įvaikius), kuriems nustatytas 75–100 procentų netekto dalyvumo lygis (iki 2023 m. gruodžio 31 d. – 75–100 procentų netekto darbingumo lygis, iki 2005 m. liepos 1 d. – I invalidumo grupė), jeigu šiems vaikams (įvaikiams) neįgalumo lygis nustatytas arba šie vaikai (įvaikiai) buvo pripažinti asmenimis su negalia (iki 2023 m. gruodžio 31 d. – neįgaliaisiais, iki 2005 m. liepos 1 d. – invalidais), iki jiems sukako 18 metų.“
2. Pakeisti 36 straipsnio 2 dalį ir ją išdėstyti taip:
„2. Našlei ir našliui teisė gauti našlių pensiją išlieka, kai po našlių pensijos paskyrimo nurodytos pensijos mokėjimas nutraukiamas, nes našlei ar našliui nustatytas didesnis negu 55 procentų dalyvumo lygis, tačiau nepraėjus 3 metams nuo dienos, kurią buvo nutrauktas našlių pensijos mokėjimas, jie pripažįstami asmenimis su negalia. Jeigu našlys arba našlė senatvės pensijos amžių sukanka našlių pensijos gavimo laikotarpiu, teisė gauti jiems paskirtą ir iki pat senatvės pensijos amžiaus sukakties mokėtą našlių pensiją išlieka iki gyvos galvos.“

### x31b44185e4d
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2023-12-14 | limit: 2005-07-01, adopted: 2023-12-14
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 1, 2, 5, 6, 10, 13, 20, 23, 35, 36, 38, 39, 40, 41, 58, 59 STRAIPSNIŲ, III SKYRIAUS IR ĮSTATYMO 3, 6 PRIEDŲ PAKEITIMO ĮSTATYMAS

### x5a00ce711e7
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2023-12-14 | limit: 2005-07-01, adopted: 2023-12-14
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 1, 2, 5, 6, 10, 13, 20, 23, 35, 36, 38, 39, 40, 41, 58, 59 STRAIPSNIŲ, III SKYRIAUS IR ĮSTATYMO 3, 6 PRIEDŲ PAKEITIMO ĮSTATYMAS

### x8b5a3b5a708
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2023-12-14 | limit: 2005-07-01, adopted: 2023-12-14
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 1, 2, 5, 6, 10, 13, 20, 23, 35, 36, 38, 39, 40, 41, 58, 59 STRAIPSNIŲ, III SKYRIAUS IR ĮSTATYMO 3, 6 PRIEDŲ PAKEITIMO ĮSTATYMAS

### x513786119b9
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2023-12-14 | limit: 2005-07-01, adopted: 2023-12-14
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 1, 2, 5, 6, 10, 13, 20, 23, 35, 36, 38, 39, 40, 41, 58, 59 STRAIPSNIŲ, III SKYRIAUS IR ĮSTATYMO 3, 6 PRIEDŲ PAKEITIMO ĮSTATYMAS

### xc53de74fd7a
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2023-12-14 | limit: 2005-07-01, adopted: 2023-12-14
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 1, 2, 5, 6, 10, 13, 20, 23, 35, 36, 38, 39, 40, 41, 58, 59 STRAIPSNIŲ, III SKYRIAUS IR ĮSTATYMO 3, 6 PRIEDŲ PAKEITIMO ĮSTATYMAS

### xbbd1e7d9972
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2023-12-14 | limit: 2005-07-01, adopted: 2023-12-14
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 1, 2, 5, 6, 10, 13, 20, 23, 35, 36, 38, 39, 40, 41, 58, 59 STRAIPSNIŲ, III SKYRIAUS IR ĮSTATYMO 3, 6 PRIEDŲ PAKEITIMO ĮSTATYMAS

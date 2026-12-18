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

## Lietuvos Respublikos 2014 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo ĮSTATYMAS
Citing article, whole:
6 straipsnis. Valstybės biudžeto asignavimų perskirstymas, asmeniui keičiant studijų programą
1. Asmeniui, kurio studijos yra valstybės finansuojamos, Lietuvos Respublikos mokslo ir studijų įstatymo (toliau – Mokslo ir studijų įstatymas) ir kitų teisės aktų nustatyta tvarka keičiant studijų programą, valstybės biudžeto asignavimų sumos perskirstomos tarp valstybės biudžeto asignavimų valdytojų aukštosioms mokykloms suderinus tarpusavyje.
2. Finansų ministerija valstybės biudžeto asignavimų sumas perskirsto tarp:
1) valstybinių universitetų, kai asmuo pereina iš vieno valstybinio universiteto į kitą;
>>> 2) valstybinių universitetų ir Lietuvos Respublikos švietimo ir mokslo ministerijos (toliau – Švietimo ir mokslo ministerija), kai asmuo pereina iš valstybinio universiteto į nevalstybinę aukštąją mokyklą ar atvirkščiai.
>>> 3. Švietimo ir mokslo ministerija asignavimų sumas perskirsto tarp:
1) kolegijų, kai asmuo pereina iš vienos kolegijos į kitą;
2) nevalstybinių aukštųjų mokyklų, kai asmuo pereina iš vienos nevalstybinės aukštosios mokyklos į kitą.

### 81152be2b430
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2014 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo ĮSTATYMAS

### ed5ea2628b4b
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2014 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo ĮSTATYMAS

---

## Lietuvos Respublikos 2017 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas
Citing article, whole:
12 straipsnis. Valstybinių aukštųjų mokyklų ir valstybinių profesinio mokymo įstaigų skolinimosi limitai
>>> ¶1 2017 metais valstybinės aukštosios mokyklos ir valstybinės profesinio mokymo įstaigos gali pasirašyti paskolų sutartis ir kitus įsipareigojamuosius skolos dokumentus, suteikiančius teisę skolintis ne daugiau kaip 11 615 tūkst. eurų, kurie būtų skirti valstybinių aukštųjų mokyklų ir valstybinių profesinio mokymo įstaigų bendrabučių atnaujinimui pagal patvirtintas programas ir kitoms reikmėms finansuoti. 2017 metais valstybinių aukštųjų mokyklų ir valstybinių profesinio mokymo įstaigų pasiskolintų (išimtų) lėšų pagal 2017 ir ankstesniais metais pasirašytas paskolų sutartis ir kitus įsipareigojamuosius skolos dokumentus limitas – 11 640 tūkst. eurų. Švietimo ir mokslo ministerija paskirsto šiame straipsnyje nurodytus skolinimosi limitus valstybinėms aukštosioms mokykloms ir valstybinėms profesinio mokymo įstaigoms jos nustatyta tvarka. Valstybinės aukštosios mokyklos ir valstybinės profesinio mokymo įstaigos už prisiimtus skolinius įsipareigojimus atsiskaito Švietimo ir mokslo ministerijai jos nustatyta tvarka.

### 20ea960050ad
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2017 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

---

## Lietuvos Respublikos karo prievolės ir alternatyviosios krašto apsaugos tarnybos įstatymas
Citing article, whole:
16 straipsnis. Tarnybos aktyviajame rezerve atlikimo ypatumai
1. Aktyviojo rezervo kario atliekamos tarnybos aktyviajame rezerve trukmė – 15 metų nuo skyrimo į aktyvųjį rezervą.
>>> 2. Į aktyvųjį rezervą paskirti karo prievolininkai dalyvauja mokymuose ar pratybose nuo 20 iki 90 dienų per tarnybos aktyviajame rezerve laikotarpį, vykdo Krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo 18 straipsnio 1 dalies 1 ir 2 punktuose ir Lietuvos Respublikos karinės jėgos naudojimo statuto 9 straipsnio 1 dalyje nustatytas užduotis bei atlieka karo tarnybą mobilizacijos ir karo padėties metu. Mokymų ar pratybų trukmę, periodiškumą ir programas nustato Lietuvos kariuomenės vadas.
3. Tarnyba aktyviajame rezerve atliekama Krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo nustatytomis sąlygomis ir tvarka.

### f4688b1b6291
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos kariuomenės vadas“, kuri paskutinį teisės aktą registre priėmė 2013-08-29
Register: „Lietuvos kariuomenės vadas“ adopted 19 acts, the first 2005-02-07, the last 2013-08-29.
Adopted / register number of the citing law: Lietuvos Respublikos karo prievolės ir alternatyviosios krašto apsaugos tarnybos įstatymas

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
287 straipsnis. Išklausęs specialiosios tyrimo komisijos išvadą, kad yra pagrindo pradėti apkaltos procesą, Seimas atlieka reikalingus tvarkomuosius veiksmus ir priima sprendimus, būtinus šiai procedūrai vykdyti:
1) priima nutarimą pradėti Seime apkaltos procesą konkrečiam asmeniui;
2) nustato apkaltos proceso pradžią ne vėliau kaip po 15 dienų ir posėdžių tvarkaraštį;
>>> 3) priima nutarimą pakviesti Aukščiausiojo Teismo pirmininką ar kitą šio teismo teisėją pirmininkauti šios procedūros posėdžiams, o kai apkalta taikoma Aukščiausiojo Teismo pirmininkui ar šio teismo teisėjui – pakviesti pirmininkauti Konstitucinio Teismo pirmininką ar kitą šio teismo teisėją;
4) prireikus paprašo Konstitucinio Teismo išvados apie tai, ar Seimo nario arba valstybės pareigūno konkretūs veiksmai prieštarauja Konstitucijai;
5) atlieka kitus reikalingus parengiamuosius veiksmus.

### a7608fdd260e
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

---

## Lietuvos Respublikos 2013 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
13 straipsnis. Vyriausybės ir kitų institucijų teisės vykdant biudžetą
1. Vyriausybei arba jos įgaliotai institucijai suteikiama teisė:
1) paskirstyti tradicinių Lietuvos bažnyčių ir religinių organizacijų vadovybėms lėšas, numatytas Finansų ministerijos asignavimuose tradicinių Lietuvos religinių bendruo […]
2) paskirstyti pagal asignavimų valdytojus ir investicijų projektus (investicijų projektų įgyvendinimo programas) Valstybės investicijų 2013–2015 metų programoje numatyta […]
3) paskirstyti Privatizavimo fondo lėšų dalį Privatizavimo komisijos ir valstybės įmonės Valstybės turto fondo funkcijoms atlikti, ekspertams už paslaugas mokėti ir objek […]
4) paskirstyti savivaldybėms, valstybės institucijoms ir įstaigoms Finansų ministerijos asignavimuose numatytas lėšas piliečių nuosavybės teisėms į išlikusius gyvenamuosi […]
5) paskirstyti Europos Sąjungos ir kitos tarptautinės finansinės paramos programų ir projektų įgyvendinimo užtikrinimo programai skirtus asignavimus pagal valstybės biudž […]
6) perskirstyti Europos Sąjungos ir kitos tarptautinės finansinės paramos programoms (priemonėms), projektams ir subsidijų schemoms valstybės biudžete numatytus Europos S […]
7) perskirstyti valstybės biudžeto asignavimus tarp asignavimų valdytojų, jų programų, investavimo sričių, valstybės funkcijų ir ekonominės klasifikacijos straipsnių paga […]
8) perskirstyti Lietuvos Respublikos ūkio ministerijos, atliekančios valstybės rezervo koordinatoriaus funkcijas, teikimu, suderinus su valstybės rezervo tvarkytojais, su […]
9) Teisėjų tarybos teikimu ne dažniau kaip kartą per ketvirtį perskirstyti valstybės biudžeto asignavimus, numatytus šio įstatymo 3 priedėlyje, tarp teismų, atsižvelgiant […]
2. Valstybės institucijoms ir įstaigoms, nurodytoms šio įstatymo 4 priedėlyje, pavedama:
1) paskirstyti per 3 darbo dienas nuo šio įstatymo įsigaliojimo dienos specialias tikslines dotacijas tarp savivaldybių, o specialias tikslines dotacijas Valstybės invest […]
2) perskirstyti specialias tikslines dotacijas tarp savivaldybių ir tarp specialių tikslinių dotacijų, o specialias tikslines dotacijas Valstybės investicijų 2013–2015 me […]
3) Mokinio krepšelio lėšų apskaičiavimo ir paskirstymo metodikoje nustatyta tvarka sustabdyti specialios tikslinės dotacijos mokinio krepšeliui finansuoti pervedimą šviet […]
3. Finansų ministerijai suteikiama teisė:
1) skolintis valstybės vardu esant reikalui ir laikantis Vyriausybės grynojo skolinių įsipareigojimų pokyčio limito su valstybės skola susijusioms išlaidoms apmokėti, su  […]
2) leisti įmokėtų biudžetinių įstaigų pajamų, valstybės biudžeto pajamų iš mokesčių dalies ir kitų lėšų, įstatymais ir kitais teisės aktais skiriamų programoms finansuoti […]
3) panaudoti valstybės biudžeto apyvartos ir skolintas lėšas nenumatytoms įmokoms į Europos Sąjungos biudžetą;
4) papildyti apyvartos lėšas 2012 metais nepanaudotais valstybės biudžeto asignavimais, 2012 metų valstybės biudžeto planą viršijančiomis pajamomis ir jas panaudoti (išsk […]
5) kompensuoti nustatyta tvarka Lietuvos Respublikos atstovų kelionių į Europos Sąjungos Tarybos darbo organų susitikimus išlaidas iš šiam tikslui Finansų ministerijos as […]
6) kompensuoti nustatyta tvarka 2009–2014 metų Europos ekonominės erdvės ir Norvegijos finansinių mechanizmų programų operatorių ir kitų susijusių institucijų atstovų kom […]
>>> 4. Švietimo ir mokslo ministerijai suteikiama teisė:
>>> 1) paskirstyti pagal aukštąsias mokyklas Švietimo ir mokslo ministerijos asignavimuose numatytas lėšas, skirtas studentų, 2013 metais priimamų studijuoti pagal pirmosios pakopos, vientisųjų, antrosios pakopos ir laipsnio nesuteikiančių studijų programas, ir tiksliniu būdu valstybės finansuojamų studijų programų studentų studijų ir kitoms išlaidoms;
>>> 2) teikti dotacijas užsienio subjektams užsienyje gyvenančių lietuvių, jų bendruomenių ir organizacijų švietimo, kultūros ir kitai veiklai finansuoti iš Švietimo ir mokslo ministerijos asignavimuose numatytų lėšų.
5. Asignavimų valdytojams suteikiama teisė, suderinus su Finansų ministerija, Europos Sąjungos ir kitos tarptautinės finansinės paramos lėšų viršplanines įmokas į biudžet […]
6. Lietuvos Respublikos krašto apsaugos ministerijai suteikiama teisė:
1) naudoti, suderinus su Finansų ministerija, paliekamus 3 mėnesių išlaidų dydžio pereinamuosius 2012 metų lėšų likučius, esančius tarptautinių operacijų karinio vieneto, […]
2) naudoti, suderinus su Finansų ministerija, 2012 metais planuotas, bet nepanaudotas valstybės biudžeto asignavimų sumas pagal su užsienio tiekėjais sudarytas sutartis d […]
7. Lietuvos Respublikos aplinkos ministerijai (toliau – Aplinkos ministerija) suteikiama teisė įgalioti Aplinkos ministerijos Aplinkos projektų valdymo agentūrą vykdyti l […]
8. Lietuvos Respublikos susisiekimo ministerijai (toliau – Susisiekimo ministerija) suteikiama teisė:
1) įgalioti Transporto investicijų direkciją vykdyti lėšų susigrąžinimą įgyvendinant asignavimų valdytojo programas, kuriose numatytos lėšos 2000–2006 metų Sanglaudos fon […]
2) įgalioti Informacinės visuomenės plėtros komitetą prie Susisiekimo ministerijos priimti sprendimus dėl projektų finansavimo, vykdyti lėšų mokėjimą ir susigrąžinimą įgy […]
9. Lietuvos Respublikos kultūros ministerijai suteikiama teisė teikti dotacijas užsienio subjektams ir paramą lietuvių bendruomenėms lietuvių tautiniam tapatumui išsaugot […]

### 2b7f8cb5e9c3
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2013 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

### 73bef47d740e
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2013 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

### 232533206fe1
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2013 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

---

## Lietuvos Respublikos euro įvedimo Lietuvos Respublikoje įstatymas
Citing article, whole:
29 straipsnis. Atsakomybė už šio įstatymo pažeidimus
1. Asmenys, pažeidę šio įstatymo 5, 7, 10, 13, 14, 17, 18, 19, 26 ir 27 straipsniuose nustatytus reikalavimus, traukiami administracinėn atsakomybėn šio įstatymo nustatyta tvarka.
2. Už šio įstatymo pažeidimą fiziniams asmenims skiriamas įspėjimas, juridinių asmenų vadovams ar jų įgaliotiems asmenims – įspėjimas arba bauda iki dviejų šimtų aštuoniasdešimt devynių eurų.
3. Už pakartotinį šio įstatymo pažeidimą fiziniams asmenims skiriama bauda iki vieno tūkstančio keturių šimtų keturiasdešimt aštuonių eurų, juridinių asmenų vadovams ar jų įgaliotiems asmenims – bauda nuo dviejų šimtų aštuoniasdešimt devynių eurų iki dviejų tūkstančių aštuonių šimtų devyniasdešimt šešių eurų.
>>> 4. Šiame įstatyme nustatytų reikalavimų laikymosi priežiūrą pagal kompetenciją atlieka Valstybinė ne maisto produktų inspekcija prie Ūkio ministerijos, Informacinės visuomenės plėtros komitetas prie Susisiekimo ministerijos, Narkotikų, tabako ir alkoholio kontrolės departamentas, Valstybinė augalininkystės tarnyba prie Žemės ūkio ministerijos, Valstybinė maisto ir veterinarijos tarnyba, Visuomenės sveikatos priežiūros centrai apskrityse, Valstybinė akreditavimo sveikatos priežiūros veiklai tarnyba prie Sveikatos apsaugos ministerijos, Lietuvos Respublikos ryšių reguliavimo tarnyba, Lietuvos bankas, Valstybinė energetikos inspekcija prie Energetikos ministerijos, Valstybinė kainų ir energetikos kontrolės komisija, Valstybinis turizmo departamentas prie Ūkio ministerijos, savivaldybių vykdomųjų institucijų įgalioti pareigūnai, Lietuvos Respublikos konkurencijos taryba, Valstybinė vartotojų teisių apsaugos tarnyba, transporto kontrolę atliekantys subjektai, Valstybinė vaistų kontrolės tarnyba.
5. Už šio įstatymo 5, 7, 10, 13, 14, 17, 26 ir 27 straipsniuose nustatytų reikalavimų pažeidimą prižiūrimų finansų rinkos dalyvių vadovams ar jų įgaliotiems asmenims šio straipsnio 2 ir 3 dalyse nustatytas administracines nuobaudas skiria Lietuvos bankas.
6. Už šio įstatymo 5, 18, 26 ir 27 straipsniuose nustatytų reikalavimų pažeidimą elektroninių ryšių, pašto ir pasiuntinių paslaugų teikėjų vadovams šio straipsnio 2 ir 3 dalyse nustatytas administracines nuobaudas skiria Lietuvos Respublikos ryšių reguliavimo tarnyba.
>>> 7. Už šio įstatymo 7, 17, 19 ir 26 straipsniuose nustatytų reikalavimų pažeidimą šio straipsnio 2 ir 3 dalyse nustatytas administracines nuobaudas skiria Valstybinė ne maisto produktų inspekcija prie Ūkio ministerijos, Informacinės visuomenės plėtros komitetas prie Susisiekimo ministerijos, Narkotikų, tabako ir alkoholio kontrolės departamentas, Valstybinė augalininkystės tarnyba prie Žemės ūkio ministerijos, Valstybinė maisto ir veterinarijos tarnyba, Visuomenės sveikatos priežiūros centrai apskrityse, Valstybinė akreditavimo sveikatos priežiūros veiklai tarnyba prie Sveikatos apsaugos ministerijos, Lietuvos Respublikos ryšių reguliavimo tarnyba, Valstybinė energetikos inspekcija prie Energetikos ministerijos, Valstybinė kainų ir energetikos kontrolės komisija, Valstybinis turizmo departamentas prie Ūkio ministerijos, savivaldybių vykdomųjų institucijų įgalioti pareigūnai, Konkurencijos taryba, Valstybinė vartotojų teisių apsaugos tarnyba, transporto kontrolę atliekantys subjektai, Valstybinė vaistų kontrolės tarnyba.
8. Administracinių nusižengimų protokolus dėl šio įstatymo pažeidimų surašo šio straipsnio 4 dalyje nurodytų institucijų tam įgalioti pareigūnai ar darbuotojai, dirbantys pagal darbo sutartis.
9. Šio įstatymo pažeidimų bylų teisena vyksta, šio straipsnio 2 ir 3 dalyse numatytos administracinės nuobaudos parenkamos ir baudų dydžiai nustatomi bei nutarimai skirti administracines nuobaudas vykdomi vadovaujantis Lietuvos Respublikos administracinių nusižengimų kodeksu.
DEVINTASIS SKIRSNIS
BAIGIAMOSIOS NUOSTATOS

### 544a29a23239
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos ūkio ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-31
Register: „Lietuvos Respublikos ūkio ministerija“ adopted 4849 acts, the first 1997-01-21, the last 2018-12-31.
Adopted / register number of the citing law: Lietuvos Respublikos euro įvedimo Lietuvos Respublikoje įstatymas

### 9849f8539a60
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Valstybinis turizmo departamentas prie Ūkio ministerijos“, kuri paskutinį teisės aktą registre priėmė 2018-10-22
Register: „Valstybinis turizmo departamentas prie Ūkio ministerijos“ adopted 67 acts, the first 2014-07-02, the last 2018-10-22.
Adopted / register number of the citing law: Lietuvos Respublikos euro įvedimo Lietuvos Respublikoje įstatymas

### 9f1403966d47
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Valstybinės augalininkystės tarnyba prie Žemės ūkio ministerijos“, kuri paskutinį teisės aktą registre priėmė 2013-12-02
Register: „Valstybinės augalininkystės tarnyba prie Žemės ūkio ministerijos“ adopted 232 acts, the first 2010-07-02, the last 2013-12-02.
Adopted / register number of the citing law: Lietuvos Respublikos euro įvedimo Lietuvos Respublikoje įstatymas

### ea2f1cb3a54b
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Valstybinė kainų ir energetikos kontrolės komisija“, kuri paskutinį teisės aktą registre priėmė 2019-06-28
Register: „Valstybinė kainų ir energetikos kontrolės komisija“ adopted 2806 acts, the first 1999-06-17, the last 2019-06-28.
Adopted / register number of the citing law: Lietuvos Respublikos euro įvedimo Lietuvos Respublikoje įstatymas

### 897d8df6f3c1
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Valstybinės augalininkystės tarnyba prie Žemės ūkio ministerijos“, kuri paskutinį teisės aktą registre priėmė 2013-12-02
Register: „Valstybinės augalininkystės tarnyba prie Žemės ūkio ministerijos“ adopted 232 acts, the first 2010-07-02, the last 2013-12-02.
Adopted / register number of the citing law: Lietuvos Respublikos euro įvedimo Lietuvos Respublikoje įstatymas

### b9730491d54c
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Valstybinis turizmo departamentas prie Ūkio ministerijos“, kuri paskutinį teisės aktą registre priėmė 2018-10-22
Register: „Valstybinis turizmo departamentas prie Ūkio ministerijos“ adopted 67 acts, the first 2014-07-02, the last 2018-10-22.
Adopted / register number of the citing law: Lietuvos Respublikos euro įvedimo Lietuvos Respublikoje įstatymas

### be5b47f1bafa
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Valstybinė kainų ir energetikos kontrolės komisija“, kuri paskutinį teisės aktą registre priėmė 2019-06-28
Register: „Valstybinė kainų ir energetikos kontrolės komisija“ adopted 2806 acts, the first 1999-06-17, the last 2019-06-28.
Adopted / register number of the citing law: Lietuvos Respublikos euro įvedimo Lietuvos Respublikoje įstatymas

### d775b55d3659
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos ūkio ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-31
Register: „Lietuvos Respublikos ūkio ministerija“ adopted 4849 acts, the first 1997-01-21, the last 2018-12-31.
Adopted / register number of the citing law: Lietuvos Respublikos euro įvedimo Lietuvos Respublikoje įstatymas

---

## Lietuvos Respublikos aplinkos apsaugos įstatymas
Citing article, whole:


### 79e6c8ab4c4e
Tool says: a number is skipped.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos aplinkos apsaugos įstatymas

---

## LIETUVOS RESPUBLIKOS PAPILDOMO SAVANORIŠKO PENSIJŲ KAUPIMO ĮSTATYMO NR. VIII-1212 2, 6, 7, 13, 20, 21, 31, 32, 35, 40, 45, 46, 47, 50, 52, 58, 58^2 IR 58^3 STRA
Citing article, whole:
11 straipsnis. 35 straipsnio pakeitimas
¶1 Pakeisti 35 straipsnio 2 dalį ir ją išdėstyti taip:
>>> ¶2 „2. Dalyvis, kuriam nustatytas 55 procentų ar mažesnis dalyvumo lygis (iki 2023 m. gruodžio 31 d. nustatytas 55 procentų ar mažesnis darbingumo lygis; kuris iki 2005 m. liepos 1 d. pripažintas I arba II grupės invalidu), įgyja teisę į pensijų išmokas nuo dalyvumo (darbingumo) lygio nustatymo (invalidumo pripažinimo) dienos.“

### xe99b61c9f2b
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2025-10-16 | limit: 2023-12-31, adopted: 2025-10-16
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS PAPILDOMO SAVANORIŠKO PENSIJŲ KAUPIMO ĮSTATYMO NR. VIII-1212 2, 6, 7, 13, 20, 21, 31, 32, 35, 40, 45, 46, 47, 50, 52, 58, 58^2 IR 58^3 STRAIPSNIŲ PAKEITIMO IR ĮSTATYMO PAPILDYMO 5

### x13d625d5b32
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2025-10-16 | limit: 2005-07-01, adopted: 2025-10-16
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS PAPILDOMO SAVANORIŠKO PENSIJŲ KAUPIMO ĮSTATYMO NR. VIII-1212 2, 6, 7, 13, 20, 21, 31, 32, 35, 40, 45, 46, 47, 50, 52, 58, 58^2 IR 58^3 STRAIPSNIŲ PAKEITIMO IR ĮSTATYMO PAPILDYMO 5

---

## Lietuvos Respublikos maisto įstatymas
Citing article, whole:
9 straipsnis. Valdymo institucijų kompetencija
1. Valdymo institucijos, atlikdamos šio įstatymo ir kitų Lietuvos Respublikos teisės aktų joms pavestų sričių valstybės valdymo funkcijas, siekdamos užtikrinti, kad į rinką būtų pateikiamas saugos reikalavimus atitinkantis maistas, įgyvendina Europos Sąjungos, Jungtinių Tautų Maisto ir žemės ūkio organizacijos, Pasaulio prekybos organizacijos, Maisto kodekso (Codex Alimentarius) komisijos dokumentų ir kitų tarptautinių teisės aktų reikalavimus.
2. Sveikatos apsaugos ministerija pagal savo kompetenciją:
1) formuoja valstybės politiką maisto saugos bei su maistu ir mityba susijusių ligų prevencijos srityse ir koordinuoja jos įgyvendinimą;
2) reglamentuoja, kiek tai neprieštarauja Europos Sąjungos teisės aktams, geriamojo vandens (įskaitant natūralų mineralinį vandenį ir šaltinio vandenį) saugą ir kokybę, teršalų, maisto priedų, fermentų, kvapiųjų medžiagų, ekstrahentų, maisto papildų, maisto papildymo vitaminais, mineralais ir kitomis medžiagomis, kūdikiams ir mažiems vaikams skirtų maisto produktų, specialiosios medicininės paskirties maisto produktų ir viso paros raciono pakaitalų svoriui kontroliuoti, apdoroto jonizuojančiąja spinduliuote, genetiškai modifikuoto, naujo maisto, su maistu besiliečiančių gaminių ir medžiagų saugą, bendruosius maisto higienos ir informacijos apie maistą teikimo vartotojams (įskaitant teiginių apie maisto produktų sveikumą ir maistingumą vartojimą) reikalavimus, maistą tvarkančių fizinių asmenų sveikatos, sveikatos tikrinimo, privalomųjų higienos bei sveikos mitybos žinių reikalavimus ir šių žinių įgijimo tvarką;
3) nustato tikslinių grupių maitinimo organizavimo reikalavimus, rekomenduojamas paros maistinių medžiagų ir energijos normas, derina kitų institucijų parengtas mitybos normas, atlieka gyventojų mitybos, su ja susijusio sergamumo bei gyventojų mitybos raštingumo stebėseną, rengia sveikos mitybos rekomendacijas, ugdo sveikos mitybos įgūdžius, rengia ir tvirtina programas, skirtas gyventojų mitybai gerinti;
4) atlieka kitas funkcijas, kurias reglamentuoja įstatymai bei kiti teisės aktai.
3. Žemės ūkio ministerija pagal savo kompetenciją:
1) formuoja valstybės politiką maisto produktų ir jų žaliavų kokybės, ekologiškų žemės ūkio ir maisto produktų gamybos, Lietuvoje gaminamų produktų konkurencingumo tarptautinėje rinkoje didinimo srityse ir koordinuoja jos įgyvendinimą;
2) nustato maisto, gaminamo pagal Europos Sąjungos ir (ar) Lietuvos Respublikos pripažintas kokybės sistemas, maisto sudėties ir kokybės, maistui skirtų augalų auginimo, pateikimo į rinką bei augalų apsaugos priemonių naudojimo ir kontrolės privalomuosius reikalavimus;
3) nustato specialiuosius maisto ženklinimo reikalavimus;
4) pati ar per įgaliotas institucijas atlieka šviežių vaisių ir daržovių kokybės reikalavimų įgyvendinimo kontrolę;
5) atlieka kitas funkcijas, kurias reglamentuoja įstatymai bei kiti teisės aktai.
>>> 4. Ūkio ministerija pagal savo kompetenciją:
1) įgyvendina maisto prekybos politiką;
2) nustato Lietuvos rinkoje realizuojamų maisto prekių bendrus ženklinimo ir prekybos privalomuosius reikalavimus;
3) atlieka kitas funkcijas, kurias reglamentuoja įstatymai bei kiti teisės aktai.
5. Valstybinė maisto ir veterinarijos tarnyba pagal savo kompetenciją:
1) įgyvendina maisto saugos, kokybės ir tvarkymo priežiūros bei maistui skirtų gyvūnų sergamumo mažinimo politiką, atsako už skubaus įspėjimo apie pavojų dėl maisto teikimą;
2) nustato specialius maisto, įvežamo į Europos Sąjungą, saugos, maisto tvarkymo ir pateikimo į rinką higienos reikalavimus ir jų laikymosi kontrolės tvarką;
3) atlieka maistui auginamų gyvūnų, maisto žaliavų ir maisto užterštumo kenksmingomis medžiagomis, įskaitant pesticidus ir kitus teršalus, stebėseną (monitoringą);
4) priima sprendimus dėl konfiskuotų, kontrabandos būdu ir be kilmės, kokybės ir saugos atitikties dokumentų įvežtų maisto produktų tolesnio panaudojimo;
5) atlieka maisto saugos ir kokybės tikrinimą;
6) nustato tvarką ir ūkio subjekto prašymu išduoda leidimus maisto tvarkymo subjektų laboratorijoms, atliekančioms maisto žaliavų, produktų tyrimus, išskyrus laboratorijas, akredituotas šiems tyrimams teisės aktų nustatyta tvarka;
7) nustato tvarką ir išduoda leidimus geriamojo vandens tiekėjų laboratorijoms, atliekančioms geriamojo vandens saugos ir kokybės tyrimus, išskyrus laboratorijas, akredituotas šiems tyrimams teisės aktų nustatyta tvarka;
8) nustato tvarką ir pripažįsta į Lietuvos Respublikos rinką pateikiamą natūralų mineralinį vandenį ir išduoda natūralaus mineralinio vandens pripažinimo Lietuvos Respublikoje pažymėjimą. Už natūralaus mineralinio vandens pripažinimo Lietuvos Respublikoje pažymėjimų ir jų dublikatų išdavimą bei šių pažymėjimų tikslinimą imama valstybės rinkliava;
9) nustato tvarką ir notifikuoja maisto papildus ir specialios paskirties maisto produktus;
10) vykdo Europos Sąjungos ir nacionalinių teisės aktų nustatytų su maistu besiliečiančių gaminių ir medžiagų gamybos, perdirbimo, pateikimo į rinką ir įvežimo į Europos Sąjungą reikalavimų valstybinę kontrolę;
11) neteko galios 2019-12-14;
12) atlieka kitas funkcijas, kurias reglamentuoja įstatymai bei kiti teisės aktai.
6. Žemės ūkio agentūra prie Žemės ūkio ministerijos (toliau – Žemės ūkio agentūra) yra atsakinga už šio įstatymo 4 straipsnio 4 dalyje nurodytų maisto perdavimo paramos gavėjams sutarčių sudarymo priežiūrą.
7. Maisto kontrolės, teisėsaugos ir kitos valstybės institucijos, siekdamos užkirsti kelią maisto klastojimui, pagal kompetenciją koordinuoja savo veiksmus, bendradarbiauja ir keičiasi informacija teisės aktų nustatyta tvarka.

### bc4fc83f305f
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos ūkio ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-31
Register: „Lietuvos Respublikos ūkio ministerija“ adopted 4849 acts, the first 1997-01-21, the last 2018-12-31.
Adopted / register number of the citing law: Lietuvos Respublikos maisto įstatymas

---

## Lietuvos Respublikos specialiųjų žemės naudojimo sąlygų įstatymas
Citing article, long: the part in question whole, the rest shortened:
84 straipsnis. Specialiosios žemės naudojimo sąlygos valstybiniuose parkuose
1. Valstybiniuose parkuose esančiose konservacinio funkcinio prioriteto zonose (rezervatuose, draustiniuose), gamtos ir kultūros paveldo objektų teritorijose taikomos spe […]
2. Šio straipsnio 1 dalyje nenurodytose valstybinių parkų funkcinio prioriteto (ekologinės apsaugos, rekreacinio, ūkinio ir kito prioriteto) zonose draudžiama:
1) naikinti ir žaloti reljefo formas, hidrografinio tinklo natūralius elementus, istoriškai susiformavusio kultūrinio kraštovaizdžio pobūdžio, urbanistinių ir architektūr […]
2) įrengti naujus angliavandenilių (naftos ir (ar) dujų) išteklių tyrimo ir naudojimo gręžinius, naudingųjų iškasenų šachtas, karjerus, išskyrus atvejus, kai Žemės gelmių […]
3) sausinti naujus nemelioruotus žemės plotus, keisti pelkes ir kitas šlapynes ir smėlynus į kitas žemės naudmenas, rekultivuoti baigtus eksploatuoti durpynus į kitas neg […]
4) reguliuoti (tvenkti (patvenkti) ir kitais būdais keisti vandens lygį, gylį ir (arba) krantų liniją,) upes ir ežerus, natūralų nuotėkį, išskyrus atvejus, yra gautas už  […]
a) vykdomi gerą vandens telkinio būklę užtikrinantys darbai ir darbai, skirti saugomų rūšių ir buveinių apsaugos priemonėms įgyvendinti;
b) atkuriama erozijos nuardyta kranto linija ir (ar) taikomos kitos priešerozinės kranto apsaugos priemonės, renatūralizuojamos ištiesintų upių vagos;
c) atkuriamas natūralus hidrologinis režimas;
d) užtikrinama nepakitusi valstybės sienos padėtis;
e) vykdomi ekstremaliųjų įvykių ir (ar) avarijų padarinių likvidavimo darbai;
f) vykdomi šios dalies 11 punkto b papunktyje nurodyti darbai;
5) auginti ir dauginti genetiškai modifikuotus organizmus, augalus ir jų sėklas;
6) naudoti saugomų rūšių individus neturint teisės aktais nustatyto leidimo ar juos tyčia naikinti arba trikdyti tokiomis formomis, kurios gali sutrukdyti užtikrinti saug […]
7) statyti ir (ar) įrengti sąvartynus;
8) tiesti antžeminius tranzitinius inžinerinius tinklus, išskyrus tinklus, tiesiamus įgyvendinant ypatingos valstybinės svarbos projektus arba tiesiamus esamų kelių traso […]
9) statyti ir (ar) įrengti aerodromus, oro uostų infrastruktūros statinius ir įrenginius, vėjo elektrines, išskyrus šios dalies 11 punkto a papunktyje nurodytą atvejį;
10) statyti statinius su įrenginiais ir (ar) įrengti įrenginius, kuriems reikalingi taršos integruotos prevencijos ir kontrolės leidimai ar taršos leidimai, išskyrus mies […]
11) vykdyti šiame punkte nurodytą ūkinę ir (ar) kitokią veiklą, jeigu Vyriausybės įgaliotos institucijos nustatyta tvarka priimta išvada, kad planuojama veikla darys reik […]
a) sodyboje ar prie esamų ūkinių pastatų statyti iki 25 metrų aukščio (matuojant iki aukščiausio konstrukcijų taško) vėjo elektrinę;
b) keisti upių ir ežerų krantus, natūralų upių nuotėkį ar natūralų upių ir ežerų vandens lygį (neįrengiant užtvankų) įgyvendinant ekstremaliųjų įvykių ir (ar) avarijų pre […]
c) įveisti didesnius kaip vieno hektaro sodus ar želdinius;
d) atlikti tiesioginius žemės gelmių geologinius tyrimus;
12) neteko galios nuo 2022-07-08;
13) įrengti išorinę reklamą kaimuose ir viensėdžiuose, nesusijusią su gamtos ir kultūros vertybėmis, lankomais objektais. Šiems leidžiamiems darbams vykdyti turi būti gau […]
14) įrengti stacionarius medžioklės įrenginius, laukinių žvėrių aptvarus, išskyrus atvejus, kai statomi ar įrengiami aptvarai, reikalingi gamtotvarkos priemonėms įgyvendi […]
15) laikyti ir naudoti apgyvendinimui, nakvynei, maitinimui ar kitiems tikslams vagonėlius ar kitus šioje dalyje nurodytai paskirčiai naudojamus kilnojamuosius objektus a […]
a) kempinguose;
b) prie statomų ir (ar) rekonstruojamų statinių jų statybos metu, turint Statybos įstatymo nustatyta tvarka išduotą statybą leidžiantį dokumentą ir kai šie objektai numat […]
c) mokslo ir studijų institucijoms atliekant mokslinius tyrimus;
d) turint savivaldybės mero ar jo įgalioto savivaldybės administracijos direktoriaus išduotą leidimą – viešiesiems renginiams rengti;
Papunkčio pakeitimai:
e) kaip įregistruotų bitynų kilnojamosios bitidės;
f) teisės aktų nustatytose vietose ir laiku vykdant verslinę žvejybą;
g) nepertraukiamai, bet ne ilgiau kaip 30 darbo dienų, rangos būdu nuo spalio 1 d. iki kovo 15 d. vykdant pagrindinius miško kirtimus ir turint leidimą kirsti mišką;
h) užtikrinti Vadovybės apsaugos tarnybos saugomų asmenų ir objektų, kaip jie apibrėžiami Vadovybės apsaugos įstatyme, saugumą;
Papildyta papunkčiu:
16) statyti statinius, išskyrus statinius, kurių statyba atitinka savivaldybės ir (ar) vietovės lygmens kompleksinio teritorijų planavimo dokumentų ir saugomų teritorijų  […]
a) statomi statiniai, susiję su valstybinio parko steigimo tikslais;
b) statomi statiniai, būtini vykdant veiklą, kuriai taikomos išimtys pagal šio straipsnio nuostatas;
c) statomi sodybos statiniai buvusios sodybos vietoje;
TAR pastaba. 84 straipsnio 2 dalies 16 punkto c papunktis netenka galios 2028-01-01.
Papunkčio pakeitimai:
d) atkuriami kultūros paveldo objektai pagal Nekilnojamojo kultūros paveldo apsaugos įstatymą;
e) statomi statiniai, siekiant užtikrinti valstybės sienos apsaugą, Vadovybės apsaugos tarnybos saugomų asmenų ir objektų, kaip jie apibrėžiami Vadovybės apsaugos įstatym […]
Papunkčio pakeitimai:
f) statomi sodybos pastatai ir inžineriniai statiniai sodybose;
g) atstatomi identiški buvusių sodybų pastatai ir jų inžineriniai statiniai pirminėse jų stovėjimo vietose;
TAR pastaba. 84 straipsnio 2 dalies 16 punkto g papunktis netenka galios 2028-01-01
Papunkčio pakeitimai:
17) statesniuose kaip 15 laipsnių natūraliuose šlaituose, taip pat arčiau kaip 50 metrų nuo šių šlaitų viršutinės ir apatinės briaunos:
>>> a) statyti pastatus, išskyrus šios dalies 16 punkto d, e ir g papunkčiuose nurodytus atvejus, kai atkuriama sunykusi urbanistinė struktūra ir naujų pastatų statybos vieta yra įsiterpusi tarp sodybų, kurių pastatai mažesniais atstumais yra pastatyti iki 1993 m. lapkričio 24 d., arba kai statomi gyvenamosios paskirties pastato priklausiniai, sukuriant būdingą sodybos planinę struktūrą;
TAR pastaba. 84 straipsnio 2 dalies 17 punkto a papunkčio redakcija nuo 2028-01-01:
>>> a) statyti pastatus, išskyrus šios dalies 16 punkto d ir e papunkčiuose nurodytus atvejus, kai atkuriama sunykusi urbanistinė struktūra ir naujų pastatų statybos vieta yra įsiterpusi tarp sodybų, kurių pastatai mažesniais atstumais yra pastatyti iki 1993 m. lapkričio 24 d., arba kai statomi gyvenamosios paskirties pastato priklausiniai, sukuriant būdingą sodybos planinę struktūrą;
Papunkčio pakeitimai:
b) didinti esamų pastatų tūrius, išskyrus atvejus, kai sodybose pastatai rekonstruojami Saugomų teritorijų įstatyme nustatytomis sąlygomis arba kai valstybinio parko plan […]
18) važiuoti ne keliais ar įrengtomis trasomis savaeigėmis motorinėmis transporto priemonėmis, išskyrus atvejus, kai:
a) jas naudoja asmenys savo žemėje arba turėdami kitų žemės savininkų ir valdytojų sutikimą jų valdomoje žemėje statybos, žemės ūkio, miškų ūkio, verslinės žvejybos ar me […]
b) vykdomi žmonių paieškos ir gelbėjimo darbai, ekstremaliųjų įvykių ir (ar) avarijų padarinių likvidavimo darbai, valstybės sienos ir (ar) krašto apsauga, viešosios tvar […]
c) jos naudojamos važiuoti vandens telkinių ledu laikantis specialiųjų žemės naudojimo sąlygų, nustatytų paviršiniams vandens telkiniams;
19) įrengti kempingus, stovyklavietes ir poilsiavietes, išskyrus kempingus, stovyklavietes ir poilsiavietes, nustatytus valstybinio parko planavimo schemoje (ribų ir tvar […]
20) užtverti kelius ir takus, skirtus privažiuoti ar prieiti prie saugomų gamtos ir nekilnojamųjų kultūros vertybių, poilsiaviečių, takų, regyklų, kitų rekreacinių objekt […]
3. Visose valstybinio parko funkcinio prioriteto zonose draudžiama:
1) keisti pagrindinę konservacinę ir miškų ūkio žemės naudojimo paskirtį, paversti miško žemę kitomis naudmenomis, išskyrus Saugomų teritorijų įstatyme nurodytus atvejus;
2) privačios nuosavybės teise priklausantį žemės sklypą dalyti dalimis, jeigu po padalijimo (atidalijimo) bent viena sklypo dalis tampa mažesnė kaip 7 hektarai, o besirib […]
4. Valstybiniuose parkuose, Statybos įstatyme, Teritorijų planavimo įstatyme, Žemės įstatyme arba aplinkos ministro nustatyta tvarka negavus už valstybinio parko apsaugą  […]
1) formuoti ir pertvarkyti žemės sklypus;
2) keisti pagrindinę žemės naudojimo paskirtį (išskyrus konservacinę ir miškų ūkio žemės naudojimo paskirtį, kurios keitimas draudžiamas pagal šio straipsnio 3 dalį), žem […]
3) statyti statinius, išskyrus statinius, kurių statyba draudžiama pagal šio straipsnio 2 dalį;
4) rekonstruoti, kapitališkai remontuoti, griauti statinius, keisti pastato (patalpos, patalpų) ar inžinerinio statinio paskirtį, tiesti inžinerinius tinklus;
5) atlikti šio straipsnio 2 dalies 4, 10 ir 13 punktuose nurodytus darbus;
6) įveisti mišką ne miško žemėje.
5. Už valstybinio parko apsaugą atsakinga institucija nepritaria atitinkamam žemės valdos arba kitam projektui ar numatomai veiklai, jeigu šio straipsnio 4 dalyje nurodyt […]
DVIDEŠIMT KETVIRTASIS SKIRSNIS
VALSTYBINIŲ PARKŲ IR VALSTYBINIŲ DRAUSTINIŲ BUFERINĖS APSAUGOS ZONOSE TAIKOMOS SPECIALIOSIOS ŽEMĖS NAUDOJIMO SĄLYGOS

### x9afff1bd931
Tool says: a time limit has passed.
Details: terminas 1993-11-24 ankstesnis už priėmimo datą 2019-06-06 | limit: 1993-11-24, adopted: 2019-06-06
Adopted / register number of the citing law: Lietuvos Respublikos specialiųjų žemės naudojimo sąlygų įstatymas

### x961dd13b0e5
Tool says: a time limit has passed.
Details: terminas 1993-11-24 ankstesnis už priėmimo datą 2019-06-06 | limit: 1993-11-24, adopted: 2019-06-06
Adopted / register number of the citing law: Lietuvos Respublikos specialiųjų žemės naudojimo sąlygų įstatymas

---

## Dėl amnestijos
Citing article, whole:
9 straipsnis.
>>> ¶1 Šis įstatymas taikomas asmenims, atliekantiems bausmę Lietuvos Respublikoje ir nuteistiems už nusikaltimus, padarytus iki 1995 m. gruodžio 1 d. įskaitytinai, taip pat asmenims, kuriuos nuteisė Lietuvos Respublikos teismai už nusikaltimus, padarytus iki 1995 m. gruodžio 1 d. įskaitytinai. Asmenims, padariusiems trunkamuosius ar tęstinius nusikaltimus, amnestija taikoma tik tada, jei šie nusikaltimai buvo baigti iki 1995 m. gruodžio 1 d. įskaitytinai.

### xc4882cfe68b
Tool says: a time limit has passed.
Details: terminas 1995-12-01 ankstesnis už priėmimo datą 1995-12-21 | limit: 1995-12-01, adopted: 1995-12-21
Adopted / register number of the citing law: Dėl amnestijos

### x7ce848a52ee
Tool says: a time limit has passed.
Details: terminas 1995-12-01 ankstesnis už priėmimo datą 1995-12-21 | limit: 1995-12-01, adopted: 1995-12-21
Adopted / register number of the citing law: Dėl amnestijos

### xb2a5599e132
Tool says: a time limit has passed.
Details: terminas 1995-12-01 ankstesnis už priėmimo datą 1995-12-21 | limit: 1995-12-01, adopted: 1995-12-21
Adopted / register number of the citing law: Dėl amnestijos

---

## Lietuvos Respublikos gyventojų registro įstatymas
Citing article, whole:
17 straipsnis. Atsakomybė ir žalos atlyginimas
1. Asmenys, pažeidę šį įstatymą, atsako Lietuvos Respublikos įstatymų nustatyta tvarka.
>>> 2. Žala, patirta dėl Gyventojų registro duomenų teikėjų, Gyventojų registro tvarkytojo (tvarkytojų) ar Gyventojų registro duomenų gavėjų kaltės, atlyginama Lietuvos Respublikos įstatymų nustatyta tvarka. Žala neatlyginama, jeigu žalą patyrę asmenys patys pateikė Gyventojų registro tvarkytojui (tvarkytojams) neteisingus, netikslius ar neišsamius duomenis.
LIETUVOS RESPUBLIKOS
AUKŠČIAUSIOSIOS TARYBOS
PIRMININKO PAVADUOTOJAS BRONISLOVAS KUZMICKAS
Vilnius, 1992 m. sausio 23 d.
Nr. I-2237
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos gyventojų registro įstatymo pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos gyventojų registro įstatymo 9 straipsnio papildymo įstatymas
3.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos gyventojų registro įstatymo 4, 9, 11 straipsnių pakeitimo ir papildymo įstatymas
4.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos gyventojų registro įstatymo 4, 7, 9, 10, 11, 12 straipsnių pakeitimo ir papildymo įstatymas
5.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos gyventojų registro įstatymo 9 straipsnio pakeitimo įstatymas
6.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos gyventojų registro įstatymo 7, 9, 11 straipsnių pakeitimo ir papildymo įstatymas
7.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos gyventojų registro įstatymo Nr. I-2237 pakeitimo įstatymas
8.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos gyventojų registro įstatymo Nr. I-2237 2 ir 5 straipsnių pakeitimo įstatymas
9.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos gyventojų registro įstatymo Nr. I-2237 11 straipsnio pakeitimo įstatymas
10.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos gyventojų registro įstatymo Nr. I-2237 11 straipsnio pakeitimo įstatymas
11.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos gyventojų registro įstatymo Nr. I-2237 9, 10, 11, 13, 14 straipsnių pakeitimo ir 12 straipsnio pripažinimo netekusiu galios įstatymas
12.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos gyventojų registro įstatymo Nr. I-2237 11 straipsnio pakeitimo įstatymas
13.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos gyventojų registro įstatymo Nr. I-2237 9 ir 11 straipsnių pakeitimo įstatymas

### 8c44ebfb00a3
Tool says: an institution that no longer exists is named.
Details: Minima institucija „LIETUVOS RESPUBLIKOS AUKŠČIAUSIOJI TARYBA“, kuri paskutinį teisės aktą registre priėmė 1992-11-19
Register: „LIETUVOS RESPUBLIKOS AUKŠČIAUSIOJI TARYBA“ adopted 1091 acts, the first 1972-12-28, the last 1992-11-19.
Adopted / register number of the citing law: Lietuvos Respublikos gyventojų registro įstatymas

---

## Lietuvos Respublikos Vyriausiosios tarnybinės etikos komisijos įstatymas
Citing article, whole:
15 straipsnis. VTEK narių darbo apmokėjimas, socialinės garantijos ir garantijos atleidus iš pareigų
1. Ne visą darbo dieną VTEK dirbančiam VTEK nariui už darbą atliekant VTEK nario pareigas apmokama atsižvelgiant į jo faktiškai dirbtą darbo laiką.
>>> 2. VTEK nariui, kurio kadencija pasibaigia (jeigu jis nepaskiriamas antrai kadencijai) arba įgaliojimai nutrūksta šio įstatymo 14 straipsnio 1 dalies 3 punkte nustatytu pagrindu, išmokama trijų mėnesių jo vidutinio darbo užmokesčio dydžio išeitinė išmoka. VTEK nariui mirus jo šeimos nariams (sutuoktiniui, partneriui, sugyventiniui, jeigu jis nurodytas VTEK nario privačių interesų deklaracijoje, nepilnamečiams vaikams (įvaikiams), iki jiems sukaks 18 metų, taip pat vaikams (įvaikiams), jeigu jie mokosi pagal bendrojo ugdymo programą, pagal formaliojo profesinio mokymo programą pirmajai kvalifikacijai įgyti ar studijuoja aukštojoje mokykloje pagal nuolatinės studijų formos programą (įskaitant ir akademinių atostogų laikotarpį), iki jiems sukaks 24 metai, mirusiojo vaikams (įvaikiams), vyresniems kaip 18 metų, jeigu jie yra asmenys su negalia (iki 2023 m. gruodžio 31 d. pripažinti neįgaliaisiais ar iki 2005 m. liepos 1 d. – invalidais) iki 18 metų, mirusiojo vaikams, gimusiems po jo mirties, tėvui (įtėviui), motinai (įmotei)) išmokama lygiomis dalimis VTEK nario trijų mėnesių vidutinio darbo užmokesčio dydžio kompensacija.
3. VTEK narys turi teisę Lietuvos Respublikos valstybės tarnybos įstatymo nustatyta tvarka atkurti valstybės tarnautojo statusą, išskyrus atvejus, kai VTEK nario įgaliojimai nutrūksta šio įstatymo 14 straipsnio 1 dalies 5–8 punktuose nustatytais pagrindais.
TREČIASIS SKIRSNIS
VTEK ĮGALIOJIMAI IR VTEK POSĖDŽIAI

### xf4e1c01a53c
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2008-07-01 | limit: 2005-07-01, adopted: 2008-07-01
Adopted / register number of the citing law: Lietuvos Respublikos Vyriausiosios tarnybinės etikos komisijos įstatymas

---

## LIETUVOS RESPUBLIKOS SAVIVALDYBIŲ INFRASTRUKTŪROS PLĖTROS ĮSTATYMO NR. XIII-2895 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 13, 15 IR 16 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, long: the part in question whole, the rest shortened:
14 straipsnis. 15 straipsnio pakeitimas
Pakeisti 15 straipsnį ir jį išdėstyti taip:
„15 straipsnis. Savivaldybės infrastruktūros plėtros įmokos mokėtojai
1. Savivaldybės infrastruktūros plėtros įmoką moka teritorijoje, kurioje pagal galiojančius teritorijų planavimo dokumentus numatoma savivaldybės infrastruktūra, statomo  […]
2. Savivaldybės infrastruktūros plėtros įmoka nemokama šių statinių statybai ar rekonstravimui:
1) valstybei svarbaus projekto statinio (statinių) ir (ar) valstybei svarbiam projektui įgyvendinti skirto statinio (statinių) valstybei svarbaus projekto teritorijoje, k […]
2) geležinkelio infrastruktūros objekto (objektų), geležinkelio stočių ir joms aptarnauti skirtų statinių, susisiekimo ir inžinerinių komunikacijų aptarnavimo objekto (ob […]
3) savivaldybės infrastruktūros ir (ar) jai aptarnauti skirtų statinių;
4) statinių, skirtų krašto apsaugos sistemos institucijų funkcijoms vykdyti, krašto apsaugos tikslams skirtose teritorijose;
5) užsienio valstybių diplomatinių atstovybių ir konsulinių įstaigų, Europos Sąjungos institucijų, jų įsteigtų įstaigų, tarptautinių organizacijų ir jų atstovybių, kurios […]
3. Nuo savivaldybės infrastruktūros plėtros įmokos atleidžiami statytojai (vystytojai), kai:
1) pagal savivaldybės infrastruktūros plėtros sutartį jų lėšomis projektuojamos, statomos ir (ar) įrengiamos savivaldybės infrastruktūros išlaidos yra ne mažesnės negu ap […]
>>> 2) iki 2021 m. sausio 1 d. buvo išduotas statybą leidžiantis dokumentas ir pasikeitus esminiams statinio projekto sprendiniams reikia gauti naują statybą leidžiantį dokumentą, tačiau pastato (pastatų) bendrasis plotas (kvadratiniais metrais) ir (ar) inžinerinio statinio, kuris nepriklauso savivaldybės infrastruktūrai ir jo naudojimui reikalinga savivaldybės infrastruktūra, užstatytas plotas (kvadratiniais metrais) nedidėja. Jeigu šiame punkte nurodytu atveju pastato (pastatų) bendrasis plotas (kvadratiniais metrais) ir (ar) inžinerinio statinio, kuris nepriklauso savivaldybės infrastruktūrai ir jo naudojimui reikalinga savivaldybės infrastruktūra, užstatytas plotas (kvadratiniais metrais) didėja – savivaldybės infrastruktūros plėtros įmoka apskaičiuojama ir mokama tik už padidėjusį pastato (pastatų) bendrą plotą ir (ar) inžinerinio statinio užstatytą plotą.
4. Savivaldybės taryba savo sprendimu, vadovaudamasi savo nustatyta tvarka ir savo patvirtintais kriterijais, gali nustatyti kitus, negu nurodyta šio straipsnio 2 ir 3 da […]
5. Kai, vadovaujantis teritorijų planavimo dokumentu, savivaldybės infrastruktūros plėtrai reikalingas konkretus savivaldybės infrastruktūros plėtros įmokos mokėtojui nuo […]
6. Šio straipsnio 5^ dalyje nustatytas savivaldybės infrastruktūros plėtros įmokos (jos dalies) įskaitymo būdas taikomas neatsižvelgiant į tai, ar perleidžiamame žemės sk […]
7. Kai neišduodamas statybą leidžiantis dokumentas, savivaldybės infrastruktūros plėtros įmoka grąžinama savivaldybės infrastruktūros plėtros įmokos mokėtojui raštu patei […]

### xabfbc1bab3a
Tool says: a time limit has passed.
Details: terminas 2021-01-01 ankstesnis už priėmimo datą 2023-12-19 | limit: 2021-01-01, adopted: 2023-12-19
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SAVIVALDYBIŲ INFRASTRUKTŪROS PLĖTROS ĮSTATYMO NR. XIII-2895 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 13, 15 IR 16 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 ST
Citing article, whole:
26 straipsnis. 48^1 straipsnio pakeitimas
1. Pakeisti 48^1 straipsnio 1 dalies nuostatą iki dvitaškio ir ją išdėstyti taip:
>>> „1. Teisę gauti atvykimo išmoką iš užsienio pritrauktiems darbuotojams turi asmuo (išskyrus asmenis, kuriems nacionalinė viza išduota iki 2022 m. birželio 30 d.), kuris atitinka visas šias sąlygas:“.
2. Pakeisti 48^1 straipsnio 1 dalies 1 punktą ir jį išdėstyti taip:
„1) asmuo 2022 metais arba vėlesniais kalendoriniais metais tapo nuolatiniu Lietuvos gyventoju pagal Lietuvos Respublikos gyventojų pajamų mokesčio įstatymo 4 straipsnio nuostatas (toliau – nuolatinis Lietuvos gyventojas);“.

### x5a64317e479
Tool says: a time limit has passed.
Details: terminas 2022-06-30 ankstesnis už priėmimo datą 2024-05-16 | limit: 2022-06-30, adopted: 2024-05-16
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 STRAIPSNIŲ, IV SKYRIAUS PAKEITIMO IR ĮSTAT

---

## Lietuvos Respublikos 2013 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas
Citing article, whole:
6 straipsnis. Valstybės biudžeto asignavimų perskirstymas, asmeniui keičiant studijų programą
1. Asmeniui, kurio studijos yra valstybės finansuojamos, Lietuvos Respublikos mokslo ir studijų įstatymo (toliau – Mokslo ir studijų įstatymas) ir kitų teisės aktų nustatyta tvarka keičiant studijų programą, valstybės biudžeto asignavimų sumos perskirstomos tarp valstybės biudžeto asignavimų valdytojų aukštosioms mokykloms suderinus tarpusavyje.
2. Finansų ministerija valstybės biudžeto asignavimų sumas perskirsto tarp:
1) valstybinių universitetų, kai asmuo pereina iš vieno valstybinio universiteto į kitą;
>>> 2) valstybinių universitetų ir Švietimo ir mokslo ministerijos, kai asmuo pereina iš valstybinio universiteto į nevalstybinę aukštąją mokyklą ar atvirkščiai.
>>> 3. Švietimo ir mokslo ministerija asignavimų sumas perskirsto tarp:
1) kolegijų, kai asmuo pereina iš vienos kolegijos į kitą;
2) nevalstybinių aukštųjų mokyklų, kai asmuo pereina iš vienos nevalstybinės aukštosios mokyklos į kitą.

### 2c7ced1c9646
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2013 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

### 187e75c4b659
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2013 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

---

## Lietuvos Respublikos Konstitucinio Teismo įstatymas
Citing article, whole:
28 straipsnis. Tvarkomasis Konstitucinio Teismo posėdis
¶1 Konstitucinio Teismo tvarkomuosiuose posėdžiuose svarstomi: šio įstatymo 26 straipsnyje numatytų prašymų priėmimo klausimai; visi atsisakymo nagrinėti prašymą ar paklausimą atvejai; bylų parengimo nagrinėti ir kiti pasirengimo teisminiam posėdžiui klausimai.
¶2 Išklausęs teisėjo pranešimą ir apsvarstęs klausimą dėl bylos parengimo teisminiam nagrinėjimui, Konstitucinis Teismas priima vieną iš šių sprendimų:
1) skirti bylą nagrinėti Teismo posėdyje ir paskirti teisėją pranešėją;
2) grąžinti bylą papildomai ištirti;
3) kreiptis į Europos Žmogaus Teisių Teismą su prašymu pateikti konsultacinę išvadą dėl principinių klausimų, susijusių su Žmogaus teisių ir pagrindinių laisvių apsaugos konvencijoje ar jos protokoluose apibrėžtų teisių ir laisvių aiškinimu ar taikymu;
4) kreiptis į Europos Sąjungos Teisingumo Teismą su prašymu pateikti prejudicinį sprendimą dėl klausimų, susijusių su Europos Sąjungos teisės aktų aiškinimu ar galiojimu;
5) atsisakyti nagrinėti bylą šio įstatymo 69 ir 80 straipsniuose nustatyta tvarka.
¶3 Konstitucinio Teismo tvarkomajame posėdyje rašomas protokolas.
>>> ¶4 Konstitucinio Teismo pirmininkui pakvietus, tvarkomajame posėdyje gali dalyvauti mokslininkai, specialistai, kiti reikalingi asmenys. Posėdžio pirmininkui leidus, jie gali pasisakyti.

### ad3d53689e7b
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos Konstitucinio Teismo įstatymas

---

## Lietuvos Respublikos valstybės kontrolės įstatymas
Citing article, whole:
6 straipsnis. Finansavimo tvarka, auditas ir veiklos vertinimas
1. Valstybės kontrolei skiriamų valstybės biudžeto asignavimų dydį tvirtina Seimas Lietuvos Respublikos tam tikrų metų biudžeto patvirtinimo įstatyme (toliau – biudžeto patvirtinimo įstatymas). Valstybės kontrolė, įsivertinusi valstybės biudžeto asignavimų poreikį ateinančiais biudžetiniais metais, teikia siūlymus Lietuvos Respublikos Vyriausybei biudžetų rengimą reglamentuojančių teisės aktų nustatyta tvarka. Seimo Audito bei Biudžeto ir finansų komitetai vertina Vyriausybės Seimui pateiktame biudžeto patvirtinimo įstatymo projekte Valstybės kontrolei siūlomų valstybės biudžeto asignavimų atitiktį Valstybės kontrolės poreikiams pateikdami išvadą ir prireikus šią išvadą pristato Seimo posėdžiuose svarstant ir priimant biudžeto patvirtinimo įstatymo projektą.
>>> 2. Valstybės kontrolieriui atstovavimo Lietuvos Respublikoje ir užsienyje išlaidoms finansuoti atsiskaitytinai kas mėnesį skiriama paskutinio paskelbto šalies ūkio vidutinio mėnesinio darbo užmokesčio dydžio suma. Šių lėšų naudojimo tvarką nustato valstybės kontrolierius.
3. Valstybės kontrolės praėjusių metų finansinių ataskaitų auditą kiekvienais metais atlieka Lietuvos Respublikos viešųjų pirkimų įstatymo nustatyta tvarka Valstybės kontrolės parinkta audito įmonė. Ta pati audito įmonė Valstybės kontrolės finansinių ataskaitų auditą gali atlikti ne ilgiau kaip 5 finansinius metus iš eilės. Valstybės kontrolės finansinių ataskaitų rinkinys kartu su auditoriaus išvada, finansinių ataskaitų audito ataskaita ir institucijos veiklos ataskaita pateikiamas Seimui iki einamųjų metų gegužės 1 dienos.
4. Valstybės kontrolės vidaus auditą atlieka šioje institucijoje įsteigta vidaus audito tarnyba.
5. Valstybės kontrolės, atskirai kaip aukščiausiosios audito institucijos ir nepriklausomos fiskalinės institucijos, veiklos išorinius vertinimus ne rečiau kaip kartą per 5 metus atlieka nepriklausomi išorės vertintojai tarptautinių organizacijų nustatyta tvarka. Išorinių vertinimų rezultatai pateikiami Seimui.
III SKYRIUS
VALSTYBĖS KONTROLĖS UŽDAVINIAI IR KOMPETENCIJA

### f63241e66e0b
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos valstybės kontrolierius“, kuri paskutinį teisės aktą registre priėmė 2013-09-09
Register: „Lietuvos Respublikos valstybės kontrolierius“ adopted 10 acts, the first 2002-02-21, the last 2013-09-09.
Adopted / register number of the citing law: Lietuvos Respublikos valstybės kontrolės įstatymas

---

## Lietuvos Respublikos prokuratūros įstatymas
Citing article, whole:
37^10 straipsnis. Kandidatų į Europos deleguotuosius prokurorus atrankos tvarka ir kandidatūrų siūlymas
>>> 1. Generalinio prokuroro nustatyta tvarka vyksta kandidatų į Europos deleguotuosius prokurorus, nurodytus Reglamento (ES) 2017/1939 13 straipsnyje, atranka.
2. Kandidatams į Europos deleguotuosius prokurorus keliami reikalavimai nustatyti Reglamento (ES) 2017/1939 17 straipsnio 2 dalyje.
3. Geriausiai įvertintus kandidatus į Europos deleguotuosius prokurorus Europos vyriausiajam prokurorui pateikia generalinis prokuroras, vadovaudamasis Reglamento (ES) 2017/1939 17 straipsnio 1 dalimi ir atsižvelgdamas į Europos vyriausiojo prokuroro patvirtintą Europos deleguotųjų prokurorų skaičių Lietuvos Respublikai.

### a85375748c99
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos generalinis prokuroras“, kuri paskutinį teisės aktą registre priėmė 2013-11-13
Register: „Lietuvos Respublikos generalinis prokuroras“ adopted 82 acts, the first 1999-12-29, the last 2013-11-13.
Adopted / register number of the citing law: Lietuvos Respublikos prokuratūros įstatymas

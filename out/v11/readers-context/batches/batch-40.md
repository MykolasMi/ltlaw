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

## Lietuvos Respublikos akcinių bendrovių įstatymas
Citing article, whole:
11 straipsnis. Bendrovės likvidavimas
1. Bendrovės likvidavimo pagrindas gali būti:
1) pasibaigęs įstatuose nurodytas bendrovės veiklos terminas;
>>> 2) teismo ar kreditorių susirinkimo sprendimas likviduoti bankrutavusią bendrovę. Šiuo atveju bendrovė likviduojama Įmonių bankroto įstatymo nustatyta tvarka;
3) teismo sprendimas likviduoti bendrovę už Lietuvos Respublikos įstatymų nustatytus teisės pažeidimus;
4) visuotinio akcininkų susirinkimo nutarimas (jeigu bendrovei nekeliama bankroto byla).
2. Institucija ar valdymo organas, šio įstatymo nustatyta tvarka nutarę likviduoti bendrovę, skiria, atšaukia ar pakeičia jos likvidatorių (likviduojamos bendrovės administratorių). Jei bendrovė likviduojama šio įstatymo nustatyta tvarka, nuo likvidatoriaus paskyrimo dienos bendrovės valdymo organai, išskyrus visuotinį akcininkų susirinkimą, netenka įgaliojimų valdyti bendrovę. Visuotinį akcininkų susirinkimą turi teisę sušaukti likvidatorius, teismas ar daugiau kaip 1/2 visų balsų turintys akcininkai šio įstatymo 21 straipsnyje nustatyta tvarka.
3. Likvidatorius Įmonių rejestro įstatymo nustatyta tvarka praneša bendrovę registravusiam rejestro tvarkytojui apie bendrovės statuso pasikeitimą ir duomenis apie likvidatorių. Bendrovei įgijus likviduojamos įmonės statusą, prieš jos pavadinimą rašomas žodis „likviduojama“.
4. Likviduojama bendrovė gali sudaryti tik tuos sandorius, kurie susiję su jos likvidavimu, taip pat kitus, kurie numatyti likvidavimo nutarime.
5. Apie bendrovės likvidavimą viešai skelbiama tris kartus su ne mažesniais kaip 2 mėnesių intervalais arba kiekvienam akcininkui ir kreditoriui pranešama raštu.
6. Bendrovės turtas gali būti dalijamas akcininkams tik praėjus 2 mėnesiams nuo tos dienos, kai trečią kartą buvo viešai paskelbta apie bendrovės likvidavimą arba pranešta visiems akcininkams ir kreditoriams.
7. Jeigu kyla ginčų dėl bendrovės skolų mokėjimo, bendrovės turtas negali būti dalijamas akcininkams, kol teismas neišspręs šio ginčo ir nebus atsiskaityta su kreditoriais. Ginčai dėl bendrovės užstatyto turto nagrinėjami Lietuvos Respublikos hipotekos įstatymo nustatyta tvarka.
8. Sumokėjus mokesčius į biudžetą, įskaitant nesumokėtas į valstybinio socialinio draudimo fondo biudžetą, taip pat mokesčio administratoriaus pareigūnų ir kitų valstybės institucijų priskaičiuotas sumas, tarp jų baudas ir delspinigius, iki likviduojamos įmonės išregistravimo įstatymų nustatyta tvarka, atsiskaičius su kreditoriais ir darbuotojais, likęs likviduotos bendrovės turtas akcininkams padalijamas proporcingai jiems nuosavybės teise priklausančių akcijų nominaliai vertei. Analogiškai dalijamas ir vėliau išaiškėjęs bendrovės turtas. Jei bendrovės akcijos suteikia skirtingas teises, tai turto dalybose į tas teises turi būti atsižvelgta.
9. Priėmus sprendimą likviduoti bendrovę ir jos likvidatoriui atsiskaičius bent su vienu akcininku (paskyrus ir perdavus akcininkui likusio bendrovės turto dalį), likviduojamos bendrovės visuotinis akcininkų susirinkimas netenka teisės keisti likviduojamos įmonės statuso.

### 0433d39cd307
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2020-01-01: Lietuvos Respublikos įmonių bankroto įstatymas
Register: the cited law is not in force since 2020-01-01.

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
186^13 straipsnis. Seimo valdybos įgaliojimai, susiję su Seimo, Seimo valdybos, Seniūnų sueigos, Seimo struktūrinių padalinių posėdžių organizavimu nuotoliniu būdu
>>> 1. Seimo valdyba, įvertinusi šio statuto [[186^12 straipsnio 1 dalyje]] nurodytas aplinkybes, svarsto klausimą dėl būtinumo organizuoti Seimo posėdį, Seimo valdybos, Seniūnų sueigos posėdžius, Seimo struktūrinių padalinių posėdžius nuotoliniu būdu ir dėl to priima motyvuotą sprendimą. Seimo valdybos sprendime organizuoti Seimo posėdį, Seniūnų sueigos, Seimo struktūrinių padalinių posėdžius nuotoliniu būdu turi būti nustatytas Seimo posėdžių, Seniūnų sueigos, Seimo struktūrinių padalinių posėdžių organizavimo nuotoliniu būdu laikotarpis ir šiuo laikotarpiu vyksiančių Seimo posėdžių grafikas.
2. Apie Seimo valdybos sprendimą organizuoti Seimo posėdį nuotoliniu būdu Seimo nariams turi būti pranešta elektroninių ryšių priemonėmis ne vėliau kaip prieš 2 dienas iki nuotoliniu būdu organizuojamo Seimo posėdžio pradžios, apie sprendimą organizuoti nuotoliniu būdu Seniūnų sueigos, Seimo struktūrinių padalinių posėdžius – ne vėliau kaip prieš 2 dienas iki pirmojo tokio posėdžio pradžios. Seimo valdybos sprendimas taip pat nedelsiant, bet ne vėliau kaip per 1 dieną po jo priėmimo skelbiamas Seimo interneto svetainėje.
3. Seimo valdyba nustato Seimo narių ir šio statuto 186^12 straipsnio 4 dalyje nurodytų asmenų prisijungimo prie nuotoliniu būdu organizuojamų Seimo posėdžio, Seimo valdybos posėdžio, Seniūnų sueigos posėdžio ar Seimo struktūrinių padalinių posėdžių elektroninių ryšių priemonėmis ir naudojimosi taip organizuojamų posėdžių informacinėmis sistemomis tvarką.

Cited law (Lietuvos Respublikos Seimo statutas), 186^12 straipsnis today:
186^12 straipsnis. Seimo posėdžių organizavimas nuotoliniu būdu
1. Kai įvedama nepaprastoji padėtis, paskelbiama ekstremalioji situacija ar karantinas ir gali kilti grėsmė Seimo darbui, nes dėl objektyvių aplinkybių gali kilti pavojus Seimo narių sveikatai ir (ar) gyvybei ir Seimo nariai negali susirinkti į Seimo posėdį Seimo rūmuose, Seimo valdybos sprendimu Seimo posėdžiai gali būti organizuojami nuotoliniu būdu.
2. Seimo posėdis organizuojamas, Seimo nariai jame dalyvauja ir sprendimai svarstomais klausimais priimami nuotoliniu būdu realiuoju laiku Nacionalinio kibernetinio saugumo centro įvertintomis ir saugiomis pripažintomis telekonferencijų platformomis. Nuotoliniu būdu organizuotame Seimo posėdyje svarstomais klausimais Seimo nariai savo Seimo nario teises ir pareigas privalo įgyvendinti asmeniškai.
3. Nuotoliniu būdu organizuotame Seimo posėdyje naudojant informacines technologijas turi būti užtikrinta:
1) posėdyje dalyvaujančio Seimo nario tapatybės nustatymas 2014 m. liepos 23 d. Europos Parlamento ir Tarybos reglamente (ES) Nr. 910/2014 dėl elektroninės atpažinties ir elektroninių operacijų patikimumo užtikrinimo paslaugų vidaus rinkoje, kuriuo panaikinama Direktyva 1999/93/EB, (toliau – Reglamentas (ES) Nr. 910/2014) nustatytomis priemonėmis;
2) Seimo posėdžio eigos fiksavimas;
3) Seimo posėdžio vaizdo ir garso transliavimas Seimo interneto svetainėje, posėdžio vaizdo ir garso įrašo išsaugojimas;
4) Seimo nario, dalyvaujančio balsavime, papildomas tapatybės nustatymas registracijos ir balsavimo momento fotofiksavimo būdu, leidžiantis įsitikinti, kad Seimo narys balsavo asmeniškai ir balsavimo metu aiškiai fiksuojama išreikšta tikroji Seimo nario valia, o balsuojant dėl įstatymo ar kito Seimo akto priėmimo – ir papildomas tapatybės nustatymas Reglamente (ES) Nr. 910/2014 nustatytomis priemonėmis.
4. Respublikos Prezidentui ir jo įgaliotiems atstovams, Vyriausybės nariams, generaliniam prokurorui, valstybės kontrolieriui, Lietuvos banko valdybos pirmininkui, kitiems Seimo posėdyje svarstomais klausimais dalyvaujantiems asmenims, taip pat į posėdį pakviestiems asmenims užtikrinama galimybė elektroninių ryšių priemonėmis prisijungti prie nuotoliniu būdu saugiomis telekonferencijų platformomis organizuoto Seimo posėdžio.

OLDER EDITION (2020-12-21) of the cited article:
186^12 straipsnis. Seimo valdybos įgaliojimai, susiję su Seimo, Seimo valdybos, Seniūnų sueigos, Seimo struktūrinių padalinių posėdžių organizavimu nuotoliniu būdu
1. Seimo valdyba, įvertinusi šio statuto 186^11 straipsnio 1 dalyje nurodytas aplinkybes, svarsto klausimą dėl būtinumo organizuoti Seimo posėdį, Seimo valdybos, Seniūnų sueigos posėdžius, Seimo struktūrinių padalinių posėdžius nuotoliniu būdu ir dėl to priima motyvuotą sprendimą. Seimo valdybos sprendime organizuoti Seimo posėdį, Seniūnų sueigos, Seimo struktūrinių padalinių posėdžius nuotoliniu būdu turi būti nustatytas Seimo posėdžių, Seniūnų sueigos, Seimo struktūrinių padalinių posėdžių organizavimo nuotoliniu būdu laikotarpis ir šiuo laikotarpiu vyksiančių Seimo posėdžių grafikas.
2. Apie Seimo valdybos sprendimą organizuoti Seimo posėdį nuotoliniu būdu Seimo nariams turi būti pranešta elektroninių ryšių priemonėmis ne vėliau kaip prieš 2 dienas iki nuotoliniu būdu organizuojamo Seimo posėdžio pradžios, apie sprendimą organizuoti nuotoliniu būdu Seniūnų sueigos, Seimo struktūrinių padalinių posėdžius – ne vėliau kaip prieš 2 dienas iki pirmojo tokio posėdžio pradžios. Seimo valdybos sprendimas taip pat nedelsiant, bet ne vėliau kaip per 1 dieną po jo priėmimo, skelbiamas Seimo interneto svetainėje.
3. Seimo valdyba nustato Seimo narių ir šio statuto 186^11 straipsnio 4 dalyje nurodytų asmenų prisijungimo prie nuotoliniu būdu organizuojamų Seimo posėdžio, Seimo valdybos posėdžio, Seniūnų sueigos posėdžio ar Seimo struktūrinių padalinių posėdžių elektroninių ryšių priemonėmis ir naudojimosi taip organizuojamų posėdžių informacinėmis sistemomis tvarką.

### 498acf4bfa6f
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „186^12 straipsnio 1 dalyje“ veda į  Seimo statutas 186^12 str. 1 d., bet tekstas, kuris ten buvo 2020-12-21 redakcijoje, dabar yra 186^13 str. 1 d.
Reference: „186^12 straipsnio 1 dalyje“ at 186^13 str. 1 d.

---

## Lietuvos Respublikos aplinkos apsaugos įstatymas
Citing article, whole:
53 straipsnis. Nutarimo skirti ekonominę sankciją vykdymas
¶1 Vykdydamas nutarimą dėl ekonominės sankcijos skyrimo, juridinis asmuo jame nurodytą baudą sumoka į nutarime skirti ekonominę sankciją nurodytą sąskaitą ne vėliau kaip per 3 mėnesius nuo šio nutarimo įsigaliojimo dienos.
¶2 Jeigu yra pažeidimą padariusio juridinio asmens prašymas, nutarimą skirti ekonominę sankciją priėmęs pareigūnas gali priimti nutarimą pratęsti nutarimo skirti ekonominę sankciją įvykdymo terminą iki vienų metų arba išdėstyti paskirtos baudos mokėjimą vienų metų laikotarpiui, jeigu juridinis asmuo dėl sunkios ekonominės padėties ar kitų svarbių aplinkybių paskirtos baudos negali sumokėti per šio straipsnio 1 dalyje nustatytą terminą.
>>> ¶3 Nutarimas skirti ekonominę sankciją yra vykdomasis dokumentas. Jeigu juridinis asmuo, kuriam paskirta ekonominė sankcija, nesumoka baudos per šio straipsnio [[1 ar 2 dalyje]] nustatytus terminus, nutarimas skirti ekonominę sankciją vykdomas Lietuvos Respublikos mokesčių administravimo įstatymo ir Lietuvos Respublikos civilinio proceso kodekso nustatyta tvarka.
4. Neteko galios nuo 2026-06-30

Cited place: in the same article, shown above.

### 1792565fac9d
Tool says: the cited place does not exist in the same law.
Details: „1 ar 2 dalyje“ → Lietuvos Respublikos aplinkos apsaugos įstatymas 53 str. 1 d.
Reference: „1 ar 2 dalyje“ at 53 str. 3 d.

### 5efd95603842
Tool says: the cited place does not exist in the same law.
Details: „1 ar 2 dalyje“ → Lietuvos Respublikos aplinkos apsaugos įstatymas 53 str. 2 d.
Reference: „1 ar 2 dalyje“ at 53 str. 3 d.

---

## Lietuvos Respublikos administracinių nusižengimų kodeksas
Citing article, whole:
608 straipsnis. Administracinio nusižengimo protokolo surašymas
1. Baigęs administracinio nusižengimo tyrimą, jį atlikęs pareigūnas surašo administracinio nusižengimo protokolą. Prieš rašydamas administracinio nusižengimo protokolą, pareigūnas patikrina, ar fizinis asmuo, kuriam administraciniu nusižengimu padaryta fizinė, turtinė ar neturtinė žala, arba juridinis asmuo, kuriam administraciniu nusižengimu padaryta turtinė ar neturtinė žala, yra pripažintas nukentėjusiuoju. Nustatęs, kad šis asmuo nukentėjusiuoju nepripažintas, pareigūnas jį pripažįsta nukentėjusiuoju ir šį sprendimą įrašo į administracinio nusižengimo protokolą. Protokolas surašomas dalyvaujant administracinėn atsakomybėn traukiamam asmeniui. Administracinėn atsakomybėn traukiamo asmens sutikimu jo dalyvavimas surašant administracinio nusižengimo protokolą gali būti užtikrinamas informacinėmis ir elektroninių ryšių technologijomis (per vaizdo konferencijas, telekonferencijas ar kitaip).
2. Administracinio nusižengimo protokolas gali būti surašytas administracinėn atsakomybėn traukiamam asmeniui nedalyvaujant šiais atvejais:
1) kai administracinėn atsakomybėn traukiamas asmuo šaukiamas neatvyko ir nedalyvavo surašant protokolą;
2) dėl šio kodekso 431 straipsnio 1, 2, 3 ir 4 dalyse numatytų administracinių nusižengimų, taip pat šio kodekso 611 straipsnyje numatytais atvejais;
>>> 3) dėl šio kodekso 130 straipsnio 3 ir 9 dalyse, 185 straipsnio 1 ir 2 dalyse, 187 straipsnio 1 ir 2 dalyse, 223 straipsnio 1 ir 2 dalyse, 236 straipsnio 1 ir 5 dalyse, 236^1 straipsnio 2 dalyje, 241 straipsnio 1 dalyje, 243 straipsnio 2 dalyje, [[243^1 straipsnio 1 dalyje]], 247 straipsnio 31 dalyje, 248 straipsnio 1 dalyje, 248^1 straipsnio 2 ir 4 dalyse, 248^2 straipsnio 2 ir 4 dalyse, 248^3 straipsnio 2 ir 4 dalyse, 249 straipsnio 1 ir 11 dalyse, 250 straipsnio 1 ir 3 dalyse, 252 straipsnio 1 ir 6 dalyse, 254 straipsnio 1 ir 5 dalyse, 255 straipsnio 1 ir 4 dalyse, 293 straipsnio 2 dalyje, 435 straipsnio 1 dalyje, 545 straipsnio 2 ir 3 dalyse numatytų administracinių nusižengimų, kai asmuo traukiamas administracinėn atsakomybėn už ataskaitų, deklaracijų ar kitų dokumentų, kurių pateikimo kompetentingoms institucijoms periodiškumą nustato Lietuvos Respublikos teisės aktai, nepateikimą nustatytais terminais.
3. Dėl šio kodekso 224 straipsnio 2 dalyje numatyto administracinio nusižengimo, be šio kodekso 589 straipsnyje nurodytų pareigūnų, protokolą turi teisę surašyti administracinio nusižengimo bylą ne teismo tvarka nagrinėjantis pareigūnas arba nutarimą administracinio nusižengimo byloje vykdančios institucijos pareigūnas. Jeigu šio kodekso 224 straipsnio 2 dalyje numatytas administracinis nusižengimas paaiškėja bylą nagrinėjant teisme, teisėjas neskundžiama nutartimi apie tai praneša institucijai, kurios pareigūnas atliko administracinio nusižengimo tyrimą ir surašė administracinio nusižengimo protokolą.
4. Surašytas administracinio nusižengimo protokolas nedelsiant įteikiamas, o šio straipsnio 1 dalyje numatytu atveju, kai jis surašytas naudojantis informacinėmis ir elektroninių ryšių technologijomis (per vaizdo konferencijas, telekonferencijas ar kitaip), taip pat šio straipsnio 2 dalyje numatytais atvejais nusiunčiamas administracinėn atsakomybėn traukiamam asmeniui. Jeigu administracinio nusižengimo protokolas pasirašomas elektroniniu parašu, administracinėn atsakomybėn traukiamam asmeniui siunčiamas elektroninis administracinio nusižengimo protokolo nuorašas. Administracinio nusižengimo protokolo kopija (nuorašas), laikantis asmens duomenų teisinės apsaugos reikalavimų, taip pat įteikiama arba siunčiama nukentėjusiajam. Jeigu administracinėn atsakomybėn traukiamas asmuo ar nukentėjusysis yra nepilnametis, apie administracinio nusižengimo protokolo surašymą pranešama nepilnamečio atstovui pagal įstatymą.
5. Jeigu už padarytą administracinį nusižengimą šio kodekso specialiosios dalies straipsnyje numatytas įspėjimas ir nėra šio kodekso 610 straipsnio 2 dalyje nurodytų sąlygų, baigus administracinio nusižengimo tyrimą asmeniui skiriamas įspėjimas ir tyrimą atlikęs pareigūnas dėl to administracinio nusižengimo surašo nutarimą. Administracinio nusižengimo protokolas šiuo atveju nesurašomas.
6. Atlikus administracinio nusižengimo tyrimą, kai nustatoma šio kodekso 565^1 straipsnyje numatyta aplinkybė, institucija, kurios pareigūnas atliko tyrimą, priima nutarimą nutraukti administracinio nusižengimo teiseną.
7. Prieš priimant šio straipsnio 6 dalyje nurodytą nutarimą, turi būti įvertinta, ar yra fizinis asmuo, nurodęs, kad jam padaryta fizinė, turtinė ar neturtinė žala, arba juridinis asmuo, nurodęs, kad jam padaryta turtinė ar neturtinė žala. Sprendimas pripažinti arba atsisakyti pripažinti šioje dalyje nurodytą asmenį nukentėjusiuoju įrašomas į nutarimą. Šio straipsnio nuostatos netaikomos, jeigu administracinio nusižengimo bylos teisena nutraukiama šio kodekso 565^1 straipsnio 6 ir 8 punktuose nustatytais pagrindais.

Cited law (Lietuvos Respublikos administracinių nusižengimų kodeksas), 243^1 straipsnis today:
243^1 straipsnis. Neteko galios nuo 2026-08-01
¶1 Straipsnio naikinimas:

### 3a4635c3cc9b
Tool says: the cited place of the same law has been repealed.
Details: „243^1 straipsnio 1 dalyje“ → Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įs 243^1
Reference: „243^1 straipsnio 1 dalyje“ at 608 str. 2 d. 3 p.

---

## Lietuvos Respublikos žemės ūkio paskirties žemės įsigijimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
4 straipsnis. Valstybinės žemės ūkio paskirties žemės įsigijimas
1. Laisva valstybinė žemės ūkio paskirties žemė neparduodama, išskyrus šio straipsnio 2 dalyje nurodytus atvejus. Šio straipsnio 2 dalies 3, 5 ir 6 punktuose įvardyta val […]
2. Teisę be aukciono pirkti valstybinę žemės ūkio paskirties žemę Vyriausybės nustatyta tvarka turi:
1) asmenys, nuosavybės teise turintys žemės ūkio veiklai naudojamus statinius ir įrenginius, – šiems statiniams ir įrenginiams būtinus eksploatuoti jų naudojamus žemės ūk […]
2) asmeninio ūkio žemės naudotojai – jų naudojamus asmeninio ūkio žemės sklypus;
3) privačių žemės sklypų savininkai – tarp jų nuosavybės teise valdomų žemės sklypų įsiterpusius valstybinės žemės ūkio paskirties žemės plotus, ne didesnius kaip 3 ha, t […]
4) žemės sklypo bendraturčiai, jeigu žemės sklypas valstybei priklauso bendrosios dalinės nuosavybės teise su kitais bendraturčiais – privačiais asmenimis, kai nėra galim […]
5) valstybinės žemės ūkio paskirties žemės sklypų naudotojai, kurie šią žemę naudoja žemės ūkio veiklai vykdyti – ne didesnius kaip 3 ha savo teisėtai naudojamus valstybi […]
6) privačių žemės sklypų savininkai – ne didesnius kaip 3 ha laisvus valstybinės žemės ūkio paskirties žemės sklypus, kurie ribojasi su jų nuosavybės teise turimais žemės […]
2^1. Vienam asmeniui šio straipsnio 2 dalies 5 ir 6 punktuose nurodytais pagrindais parduodamų valstybinės žemės ūkio paskirties žemės sklypų bendras plotas negali viršyt […]
3. Žemės ūkio paskirties žemės sklypų formavimo eiliškumas asmenims, išvardytiems šio straipsnio 2 dalyje, nustatomas Žemės reformos įstatyme.
4. Žemės ūkio paskirties žemės sklypo, įsigyto iš valstybės pagal šį įstatymą, pagrindinė žemės naudojimo paskirtis gali būti keičiama ne anksčiau kaip po 5 metų nuo žemė […]
5. Jeigu pagal šį įstatymą įsigytos žemės ūkio paskirties žemės kainai taikytas žemės kainą mažinantis koeficientas, asmenys, įsigiję tokią žemę, teisę perleisti ją kitie […]
>>> 6. Šio straipsnio 2 dalies 4, 5 ir 6 punktuose nurodytų be aukciono parduodamų valstybinės žemės ūkio paskirties žemės sklypų pardavimo kaina yra rinkos vertė, nustatyta taikant Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatyme nustatytą individualųjį turto vertinimą, padidinta 25 procentais. Jeigu be aukciono parduodamo valstybinės žemės ūkio paskirties žemės sklypo rinkos vertė, nustatyta taikant individualųjį turto vertinimą, yra mažesnė už vertę, nustatytą taikant masinį turto vertinimą, parduodamo valstybinės žemės ūkio paskirties žemės sklypo pardavimo kaina yra taikant masinį turto vertinimą nustatyta vertė, padidinta 25 procentais. Individualusis valstybinės žemės ūkio paskirties žemės sklypo vertinimas atliekamas suinteresuoto asmens lėšomis.
7. Valstybės biudžeto pajamos, gautos už parduotus valstybinės žemės ūkio paskirties žemės sklypus, paskirstomos taip:
>>> 1) 10 procentų – į Nacionalinės žemės tarnybos sąskaitą valstybinės žemės ūkio paskirties žemės sklypams formuoti apleistuose valstybinės žemės plotuose ar Žemės įstatymo 22 straipsnio 2 dalies 8 punkte nurodytais atvejais žemės ūkio paskirties žemės sklypų servitutams nustatyti, ar žemės ūkio paskirties žemėje teisėtai pastatytiems statiniams ir (ar) įrenginiams išpirkti Vyriausybės nustatyta tvarka, atlyginant jų rinkos vertę, apskaičiuotą taikant Turto ir verslo vertinimo pagrindų įstatyme nustatytą individualųjį turto vertinimą, ar kitoms Nacionalinės žemės tarnybos funkcijoms vykdyti ir 10 procentų – į valstybės įmonės Žemės ūkio duomenų centro sąskaitą valstybei nuosavybės teise priklausančių melioracijos statinių ir (ar) sistemų rekonstravimo ir projektavimo darbams atlikti ir apleistų žemės plotų mažinimo priemonėms įgyvendinti, įskaitant privačios žemės įsigijimą valstybės nuosavybėn pasinaudojus šio įstatymo 5 straipsnio 2 dalyje nustatyta pirmumo teise;
2) 80 procentų – į Valstybės gynybos fondą.

### c2c7f01c36b0
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2026-05-01: Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas
Register: the cited law is not in force since 2026-05-01.

### da6fb1c9b13f
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2026-05-01: Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas
Register: the cited law is not in force since 2026-05-01.

---

## Lietuvos Respublikos vaiko minimalios ir vidutinės priežiūros įstatymas
Citing article, long: the part in question whole, the rest shortened:
12 straipsnis. Vaiko minimalios ir vidutinės priežiūros priemonių skyrimo, pratęsimo, pakeitimo ir panaikinimo tvarka
1. Prašymai dėl vaiko minimalios ir vidutinės priežiūros priemonių skyrimo, pratęsimo, pakeitimo ir panaikinimo, kiek to nereglamentuoja šis įstatymas, teikiami ir nagrin […]
2. Į vaiko nuolatinės gyvenamosios vietos savivaldybės merą su prašymu dėl:
1) vaiko minimalios priežiūros priemonių skyrimo turi teisę kreiptis:
a) tarpinstitucinio bendradarbiavimo koordinatorius;
b) vaiko atstovai pagal įstatymą;
c) teritorinė policijos įstaiga;
d) mokykla;
e) seniūnija;
f) prokuroras;
g) teismas ir administracinio nusižengimo bylą ne teismo tvarka nagrinėjanti institucija (pareigūnas) (dėl vaikų nuo 16 iki 18 metų padarytų administracinių nusižengimų);
2) vaiko vidutinės priežiūros priemonės skyrimo turi teisę kreiptis:
a) specialistas, vykdęs vaiko minimalios priežiūros priemonių koordinavimo atvejo vadybininko funkcijas (toliau – atvejo vadybininkas);
b) vaiko atstovai pagal įstatymą;
c) teritorinė policijos įstaiga;
d) seniūnija;
e) prokuroras;
f) teismas ir administracinio nusižengimo bylą ne teismo tvarka nagrinėjanti institucija (pareigūnas) (dėl vaikų nuo 16 iki 18 metų padarytų administracinių nusižengimų);
3) vaiko minimalios priežiūros priemonių pakeitimo ar panaikinimo turi teisę kreiptis tarpinstitucinio bendradarbiavimo koordinatorius, vaikas, vaiko atstovai pagal įstat […]
4) vaiko minimalios priežiūros priemonių pratęsimo turi teisę kreiptis teritorinė policijos įstaiga, mokykla, tarpinstitucinio bendradarbiavimo koordinatorius, prokuroras […]
5) vaiko vidutinės priežiūros priemonės pratęsimo turi teisę kreiptis atvejo vadybininkas, teritorinė policijos įstaiga, prokuroras ir vaikų socializacijos centras.
3. Savivaldybės meras, gavęs prašymą skirti, pakeisti, pratęsti ar panaikinti vaiko minimalios ar vidutinės priežiūros priemones (toliau – prašymas), ne vėliau kaip per 2 […]
4. Savivaldybės administracijos Vaiko gerovės komisija ne vėliau kaip per 10 darbo dienų nuo prašymo gavimo dienos, išskyrus šio straipsnio 12 dalyje nurodytus atvejus, s […]
>>> 5. Kai rengiamasi svarstyti vaiko vidutinės priežiūros priemonės skyrimo ar pratęsimo klausimą, surinkta informacija, nurodyta šio straipsnio 4 dalyje, ne vėliau kaip likus 4 darbo dienoms iki šio straipsnio [[6 dalyje]] numatyto posėdžio pateikiama švietimo, mokslo ir sporto ministro įgaliotai institucijai siekiant gauti jos išvadą. Išvada pateikiama švietimo, mokslo ir sporto ministro nustatyta tvarka.
6. Savivaldybės administracijos Vaiko gerovės komisija prašymus nagrinėja uždarame posėdyje. Jame privalo dalyvauti vaikas, išskyrus šio straipsnio 7 dalyje nurodytus atvejus, vaiko atstovai pagal įstatymą, mokyklos, kurioje ugdomas vaikas, Vaiko gerovės komisijos narys, prašymą pateikęs asmuo (išskyrus atvejus, kai prašymą pateikė teismas), atvejo vadybininkas, valstybinės vaiko teisių apsaugos institucijos atstovas ir vaikų socializacijos centro atstovas (kai vaikui buvo paskirta vidutinės priežiūros priemonė). Be to, savivaldybės administracijos Vaiko gerovės komisijos posėdyje turi teisę dalyvauti ir kiti suinteresuoti kviestiniai asmenys. Apie savivaldybės administracijos Vaiko gerovės komisijos posėdžio vietą ir laiką šios komisijos pirmininkas posėdžio dalyviams privalo pranešti ne vėliau kaip prieš 4 darbo dienas. Jeigu posėdyje nedalyvauja asmenys, kurių dalyvavimas yra privalomas, savivaldybės administracijos Vaiko gerovės komisijos pirmininkas atideda posėdį ir raštu įspėja nedalyvavusius asmenis, kad kitame posėdyje sprendimas gali būti priimtas ir jiems nedalyvaujant. Savivaldybės administracijos Vaiko gerovės komisijos posėdis yra teisėtas, jeigu jame dalyvauja ne mažiau kaip 2/3 komisijos narių. Savivaldybės administracijos Vaiko gerovės komisijos posėdyje sprendimai priimami komisijos narių balsų dauguma.
7. Savivaldybės administracijos Vaiko gerovės komisijos posėdyje turi būti išklausoma vaiko ir kitų posėdyje dalyvaujančių asmenų nuomonė dėl vaiko minimalios ar vidutinė […]
>>> 8. Savivaldybės administracijos Vaiko gerovės komisijos posėdyje rašomas posėdžio protokolas. Šiame protokole turi būti nurodytos esminės prašymo nagrinėjimo aplinkybės, taip pat posėdžio data, protokolo eilės numeris, posėdžio dalyviai, svarstomų klausimų eilės numeriai ir pavadinimai, klausimus pateikę pranešėjai, kalbėtojai, valstybinės vaiko teisių apsaugos institucijos išvada, priimtas siūlymas, balsavimo rezultatai ir šio straipsnio [[6 dalyje]] nurodytų posėdžio dalyvių atskirosios nuomonės. Savivaldybės administracijos Vaiko gerovės komisijos posėdžio protokolą pasirašo komisijos pirmininkas ir sekretorius. Protokolas turi būti pasirašytas ne vėliau kaip per 3 darbo dienas nuo savivaldybės administracijos Vaiko gerovės komisijos posėdžio.
9. Savivaldybės administracijos Vaiko gerovės komisija, įvertinusi išsakytas nuomones, valstybinės vaiko teisių apsaugos institucijos ir švietimo, mokslo ir sporto minist […]
10. Savivaldybės meras, įvertinęs prašymą, savivaldybės administracijos Vaiko gerovės komisijos siūlymą ir kitą prašymo nagrinėjimo medžiagą, priima vieną iš šių sprendim […]
1) skirti, pratęsti ar panaikinti paskirtas vaiko minimalios priežiūros priemones nepasibaigus jų vykdymo terminui, pakeisti paskirtas vaiko minimalios priežiūros priemon […]
2) kreiptis į teismą dėl leidimo skirti vaiko vidutinės priežiūros priemonę arba pratęsti vaiko vidutinės priežiūros priemonės vykdymo terminą;
3) paskirti kitą vaikų socializacijos centrą šio įstatymo 13 straipsnio 4 dalyje nurodytu atveju;
4) pakeisti paskirtą vaiko vidutinės priežiūros priemonę nepasibaigus jos vykdymo terminui vaiko minimalios priežiūros priemonėmis;
5) panaikinti paskirtą vaiko vidutinės priežiūros priemonę nepasibaigus jos vykdymo terminui;
6) atmesti savivaldybės administracijos Vaiko gerovės komisijos siūlymą ir siūlyti šiai komisijai svarstyti kitų priežiūros priemonių skyrimą;
7) atmesti prašymą.
11. Savivaldybės meras, priimdamas vieną iš šio straipsnio 10 dalies 1, 2, 4 ir 6 punktuose nurodytų sprendimų, taip pat priima sprendimą dėl šio įstatymo 7 straipsnyje n […]
12. Savivaldybės meras, įvertinęs savivaldybės administracijos Vaiko gerovės komisijos siūlymą, paskiria koordinuojančią instituciją.
13. Jeigu vaiko elgesys kelia realų pavojų jo paties ar kitų žmonių gyvybei, sveikatai ar turtui, savivaldybės meras šio straipsnio 10 dalyje nustatytą vieną iš sprendimų […]
14. Savivaldybės mero sprendime dėl vaiko minimalios priežiūros priemonių skyrimo, pratęsimo ar pakeitimo nurodoma: vaikas, vaiko atstovai pagal įstatymą, vaikui paskirto […]
15. Savivaldybės mero prašyme teismui dėl leidimo skirti vaiko vidutinės priežiūros priemonę arba pratęsti vaiko vidutinės priežiūros priemonės vykdymo terminą turi būti  […]
16. Savivaldybės meras, gavęs šio straipsnio 15 dalyje nurodytą teismo leidimą, ne vėliau kaip per 7 darbo dienas priima sprendimą skirti ar pratęsti vaiko vidutinės prie […]
17. Jeigu teismas neduoda leidimo vaikui skirti vidutinės priežiūros priemonę, savivaldybės meras šiame straipsnyje nustatyta tvarka sprendžia klausimą dėl vaiko minimali […]

Cited place: in the same article, shown above.

OLDER EDITION (2021-09-01) of the cited article:
12 straipsnis. Vaiko minimalios ir vidutinės priežiūros priemonių skyrimo, pratęsimo, pakeitimo ir panaikinimo tvarka
1. Į vaiko nuolatinės gyvenamosios vietos savivaldybės administracijos direktorių su prašymu dėl:
1) vaiko minimalios priežiūros priemonių skyrimo turi teisę kreiptis:
a) tarpinstitucinio bendradarbiavimo koordinatorius;
b) vaiko atstovai pagal įstatymą;
c) teritorinė policijos įstaiga;
d) mokykla;
e) seniūnija;
f) prokuroras;
g) teismas ir administracinio nusižengimo bylą ne teismo tvarka nagrinėjanti institucija (pareigūnas) (dėl vaikų nuo 16 iki 18 metų padarytų administracinių nusižengimų);
2) vaiko vidutinės priežiūros priemonės skyrimo turi teisę kreiptis:
a) specialistas, vykdęs vaiko minimalios priežiūros priemonių koordinavimo atvejo vadybininko funkcijas (toliau – atvejo vadybininkas);
b) vaiko atstovai pagal įstatymą;
c) teritorinė policijos įstaiga;
d) seniūnija;
e) prokuroras;
f) teismas ir administracinio nusižengimo bylą ne teismo tvarka nagrinėjanti institucija (pareigūnas) (dėl vaikų nuo 16 iki 18 metų padarytų administracinių nusižengimų);
3) vaiko minimalios priežiūros priemonių pakeitimo ar panaikinimo turi teisę kreiptis tarpinstitucinio bendradarbiavimo koordinatorius, vaikas, vaiko atstovai pagal įstat […]
4) vaiko minimalios priežiūros priemonių pratęsimo turi teisę kreiptis teritorinė policijos įstaiga, mokykla, tarpinstitucinio bendradarbiavimo koordinatorius, prokuroras […]
5) vaiko vidutinės priežiūros priemonės pratęsimo turi teisę kreiptis atvejo vadybininkas, teritorinė policijos įstaiga, prokuroras ir vaikų socializacijos centras.
2. Savivaldybės administracijos direktorius, gavęs prašymą skirti, pakeisti, pratęsti ar panaikinti vaiko minimalios ar vidutinės priežiūros priemones (toliau – prašymas) […]
3. Savivaldybės administracijos Vaiko gerovės komisija ne vėliau kaip per 10 darbo dienų nuo prašymo gavimo dienos, išskyrus šio straipsnio 11 dalyje nurodytus atvejus, s […]
4. Kai rengiamasi svarstyti vaiko vidutinės priežiūros priemonės skyrimo ar pratęsimo klausimą, surinkta informacija, nurodyta šio straipsnio 3 dalyje, ne vėliau kaip lik […]
5. Savivaldybės administracijos Vaiko gerovės komisija prašymus nagrinėja uždarame posėdyje, kuriame privalo dalyvauti vaikas, išskyrus šio straipsnio 6 dalyje nurodytus  […]
6. Savivaldybės administracijos Vaiko gerovės komisijos posėdyje turi būti išklausoma vaiko ir kitų posėdyje dalyvaujančių asmenų nuomonė dėl vaiko minimalios ar vidutinės priežiūros priemonių skyrimo, pakeitimo, pratęsimo ar panaikinimo ir koordinuotai teikiamų paslaugų teikimo, kitų pagalbos priemonių vaiko atstovams pagal įstatymą, numatytų šio įstatymo 7 ir 9 straipsniuose, skyrimo. Siekiant apsaugoti vaiką nuo galimo neigiamo poveikio, vaikas gali nedalyvauti savivaldybės administracijos Vaiko gerovės komisijos posėdyje, tačiau tokiu atveju vaiko nuomonė turi būti iš anksto išklausyta valstybinės vaiko teisių apsaugos institucijos. Asmenų, turinčių didelių ir labai didelių specialiųjų ugdymosi poreikių iki 21 metų, nuomonę išklauso ir išvadą dėl minimalios ar vidutinės priežiūros priemonių jiems skyrimo, pratęsimo ar panaikinimo teikia savivaldybės administracijos Vaiko gerovės komisijos įgaliotas asmuo. Ši nuomonė įvertinama savivaldybės administracijos Vaiko gerovės komisijos posėdyje. Valstybinė vaiko teisių apsaugos institucija taip pat išklauso vaiko nuomonę, kai vaikas vengia dalyvauti savivaldybės administracijos Vaiko gerovės komisijos rengiamame posėdyje, ir apie ją informuoja posėdžio dalyvius. Posėdžio metu pristatoma švietimo, mokslo ir sporto ministro įgaliotos institucijos išvada dėl vidutinės priežiūros priemonės vaikui skyrimo ar pratęsimo. Valstybinės vaiko teisių apsaugos institucijos atstovas raštu pateikia išvadą dėl vaiko minimalios ar vidutinės priežiūros priemonių skyrimo, pratęsimo, pakeitimo ar panaikinimo. Pateikta išvada posėdžio metu gali būti patikslinta arba papildyta.
7. Savivaldybės administracijos Vaiko gerovės komisijos posėdyje rašomas posėdžio protokolas. Šiame protokole turi būti nurodytos esminės prašymo nagrinėjimo aplinkybės,  […]
8. Savivaldybės administracijos Vaiko gerovės komisija, įvertinusi išsakytas nuomones, valstybinės vaiko teisių apsaugos institucijos ir švietimo, mokslo ir sporto minist […]
9. Savivaldybės administracijos direktorius, įvertinęs prašymą, savivaldybės administracijos Vaiko gerovės komisijos siūlymą ir kitą prašymo nagrinėjimo medžiagą, priima  […]
1) skirti, pratęsti ar panaikinti paskirtas vaiko minimalios priežiūros priemones nepasibaigus jų vykdymo terminui, pakeisti paskirtas vaiko minimalios priežiūros priemon […]
2) kreiptis į teismą dėl leidimo skirti vaiko vidutinės priežiūros priemonę arba pratęsti vaiko vidutinės priežiūros priemonės vykdymo terminą;
3) paskirti kitą vaikų socializacijos centrą šio įstatymo 13 straipsnio 4 dalyje nurodytu atveju;
4) pakeisti paskirtą vaiko vidutinės priežiūros priemonę nepasibaigus jos vykdymo terminui vaiko minimalios priežiūros priemonėmis;
5) panaikinti paskirtą vaiko vidutinės priežiūros priemonę nepasibaigus jos vykdymo terminui;
6) atmesti savivaldybės administracijos Vaiko gerovės komisijos siūlymą ir siūlyti savivaldybės administracijos Vaiko gerovės komisijai svarstyti kitų priežiūros priemoni […]
7) atmesti prašymą.
10. Savivaldybės administracijos direktorius, priimdamas vieną iš šio straipsnio 9 dalies 1, 2, 4 ir 6 punktuose nurodytų sprendimų, priima sprendimą dėl koordinuotai tei […]
11. Savivaldybės administracijos direktorius, įvertinęs savivaldybės administracijos Vaiko gerovės komisijos siūlymą, paskiria koordinuojančią instituciją.
12. Jeigu vaiko elgesys kelia realų pavojų jo paties ar kitų žmonių gyvybei, sveikatai ar turtui, savivaldybės administracijos direktorius šio straipsnio 9 dalyje nustaty […]
13. Savivaldybės administracijos direktoriaus sprendime dėl vaiko minimalios priežiūros priemonių skyrimo, pratęsimo ar pakeitimo nurodoma: vaikas, vaiko atstovai pagal į […]
14. Savivaldybės administracijos direktoriaus prašyme teismui dėl leidimo skirti vaiko vidutinės priežiūros priemonę arba pratęsti vaiko vidutinės priežiūros priemonės vy […]
15. Savivaldybės administracijos direktorius, gavęs šio straipsnio 14 dalyje nurodytą teismo leidimą, ne vėliau kaip per 7 darbo dienas priima sprendimą skirti ar pratęst […]
16. Jeigu teismas neduoda leidimo vaikui skirti vidutinės priežiūros priemonę, savivaldybės administracijos direktorius šiame straipsnyje nustatyta tvarka sprendžia klaus […]

OLDER EDITION (2021-09-01) of the citing provision (12 str. 5 d.):
4. Kai rengiamasi svarstyti vaiko vidutinės priežiūros priemonės skyrimo ar pratęsimo klausimą, surinkta informacija, nurodyta šio straipsnio 3 dalyje, ne vėliau kaip likus 4 darbo dienoms iki šio straipsnio 5 dalyje numatyto posėdžio pateikiama švietimo, mokslo ir sporto ministro įgaliotai institucijai jos išvadai gauti. Išvada pateikiama švietimo, mokslo ir sporto ministro nustatyta tvarka.

OLDER EDITION (2021-09-01) of the citing provision (12 str. 8 d.):
7. Savivaldybės administracijos Vaiko gerovės komisijos posėdyje rašomas posėdžio protokolas. Šiame protokole turi būti nurodytos esminės prašymo nagrinėjimo aplinkybės, taip pat nurodyta posėdžio data, protokolo eilės numeris, posėdžio dalyviai, svarstomų klausimų eilės numeriai ir pavadinimai, klausimus pateikę pranešėjai, kalbėtojai, valstybinės vaiko teisių apsaugos institucijos išvada, priimtas siūlymas, balsavimo rezultatai ir šio straipsnio 5 dalyje nurodytų posėdžio dalyvių atskirosios nuomonės. Savivaldybės administracijos Vaiko gerovės komisijos posėdžio protokolą pasirašo komisijos pirmininkas ir sekretorius. Protokolas turi būti pasirašytas ne vėliau kaip per 3 darbo dienas po savivaldybės administracijos Vaiko gerovės komisijos posėdžio.

### edb3bbb32839
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „6 dalyje“ veda į  vaiko minimalios ir vidutinės priežiūros įstatymas 12 str. 6 d., bet tekstas, kuris ten buvo 2021-09-01 redakcijoje, dabar yra 12 str. 7 d.
Reference: „6 dalyje“ at 12 str. 5 d.

### b5de84d9e0fa
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „6 dalyje“ veda į  vaiko minimalios ir vidutinės priežiūros įstatymas 12 str. 6 d., bet tekstas, kuris ten buvo 2021-09-01 redakcijoje, dabar yra 12 str. 7 d.
Reference: „6 dalyje“ at 12 str. 8 d.

---

## Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusi
Citing article, whole:
256 straipsnis. Reikalavimų dėl Lietuvos Respublikos specialiųjų žemės naudojimo sąlygų įstatyme nustatytų teritorijų, kuriose taikomos specialiosios žemės naudojimo sąlygos, pažeidimas
1. Prašymo įregistruoti nustatytas Lietuvos Respublikos specialiųjų žemės naudojimo sąlygų įstatyme nurodytas teritorijas, kuriose taikomos specialiosios žemės naudojimo sąlygos, Nekilnojamojo turto registre per įstatymuose nustatytą terminą nepateikimas, kai šį prašymą turi pateikti asmuo, suinteresuotas ūkinės ir (ar) kitokios veiklos, dėl kurios nustatytos šios Lietuvos Respublikos specialiųjų žemės naudojimo sąlygų įstatyme nurodytos teritorijos, vykdymu,
užtraukia baudą asmenims nuo vieno šimto penkiasdešimt iki trijų šimtų eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo trijų šimtų penkiasdešimt iki šešių šimtų penkiasdešimt eurų.
2. Šio straipsnio 1 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą asmenims nuo trijų šimtų dvidešimt iki šešių šimtų penkiasdešimt eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo šešių šimtų dvidešimt iki vieno tūkstančio eurų.
3. Ūkinės ir (ar) kitokios veiklos vykdymas, objektų naudojimas nenustačius Lietuvos Respublikos specialiųjų žemės naudojimo sąlygų įstatyme nurodytų teritorijų, kuriose taikomos specialiosios žemės naudojimo sąlygos, ir neįregistravus jų Nekilnojamojo turto registre
užtraukia baudą asmenims nuo dviejų šimtų penkiasdešimt iki keturių šimtų eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo keturių šimtų penkiasdešimt iki aštuonių šimtų penkiasdešimt eurų.
4. Šio straipsnio 3 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą asmenims nuo keturių šimtų dvidešimt iki šešių šimtų penkiasdešimt eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo aštuonių šimtų dvidešimt iki vieno tūkstančio eurų.
5. Ūkinės ir (ar) kitokios veiklos vykdymas nustatytose Lietuvos Respublikos specialiųjų žemės naudojimo sąlygų įstatyme nurodytose teritorijose pažeidžiant šiose teritorijose taikomas specialiąsias žemės naudojimo sąlygas
užtraukia baudą asmenims nuo vieno šimto penkiasdešimt iki keturių šimtų eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo dviejų šimtų penkiasdešimt iki šešių šimtų penkiasdešimt eurų.
6. Šio straipsnio 5 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą asmenims nuo keturių šimtų dvidešimt iki šešių šimtų penkiasdešimt eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo šešių šimtų septyniasdešimt iki vieno tūkstančio eurų.
7. Ūkinės ir (ar) kitokios veiklos vykdymas paviršiniuose vandens telkiniuose pažeidžiant šiuose vandens telkiniuose taikomas specialiąsias žemės naudojimo sąlygas
užtraukia baudą asmenims nuo trijų šimtų iki penkių šimtų šešiasdešimt eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo šešių šimtų iki vieno tūkstančio keturių šimtų penkiasdešimt eurų.
8. Šio straipsnio 7 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą asmenims nuo penkių šimtų penkiasdešimt iki vieno tūkstančio dviejų šimtų eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo vieno tūkstančio dviejų šimtų iki dviejų tūkstančių trijų šimtų eurų.

### a0e2907ede7e
Tool says: two units in force carry the same number.
Details: level: article; number(s) printed twice: 256

---

## Lietuvos Respublikos akcinių bendrovių "Būtingės nafta", "Mažeikių nafta" ir "Naftotiekis" reorganizavimo įstatymas
Citing article, whole:
**4 straipsnis. Reikalavimai akcijų paketų savininkams
¶1 *1. Valstybė turi pirmumo teisę įsigyti kitų akcininkų, kuriems nuosavybės teise priklauso ne mažiau kaip 1 procentas po reorganizavimo tęsiančios veiklą akcinės bendrovės „Mažeikių nafta“ akcijų, parduodamas ar kitaip perleidžiamas šios bendrovės akcijas. Vyriausybė turi teisę nustatyti tokią pat pirmumo teisę ir strateginiam investuotojui. Laikotarpis, kurio metu valstybė turi teisę pirmumo teise įsigyti akcinės bendrovės „Mažeikių nafta“ akcijų iš strateginio investuotojo, ir tokios teisės įgyvendinimo tvarka nustatoma Vyriausybės ir strateginio investuotojo sutartyje. Sutartyje su Vyriausybe nustatyta tvarka strateginis investuotojas turi teisę perleisti jam nuosavybės teise priklausančias akcinės bendrovės „Mažeikių nafta“ akcijas įmonėms, kurių visos akcijos ir (ar) kapitalas nuosavybės teise (tiesiogiai ar netiesiogiai) priklauso strateginiam investuotojui.
>>> ¶2 ***2. Vyriausybės ir strateginio investuotojo sutartyse, kurių šalimi taip pat gali būti asmuo, įsigysiantis akcinės bendrovės „Mažeikių nafta“ akcijų pagal šio įstatymo 3 straipsnio 2 dalį, gali būti nustatyta tokia tvarka, pagal kurią tokių sutarčių šalys ir (ar) jų teisių perėmėjai pagal įstatymus ir (ar) sutartis, įskaitant bet kurį ir visus paskesnius teisių perėmėjus, perleis joms nuosavybės teise priklausančias akcinės bendrovės „Mažeikių nafta“ akcijas ar jų įsigis, įsigis naujai išleidžiamų akcinės bendrovės „Mažeikių nafta“ akcijų arba įgyvendins pirmumo teisę įsigyti valstybei nuosavybės teise priklausančių akcinės bendrovės „Mažeikių nafta“ akcijų. Sudarant šias sutartis ir įgyvendinant jų nuostatas, Valstybės ir savivaldybių turto privatizavimo įstatymas bei Vertybinių popierių rinkos įstatymo [[19 straipsnio]] nuostatos netaikomos.
¶3 *Pastaba. Pripažinti, kad Lietuvos Respublikos akcinių bendrovių “Būtingės nafta”, “Mažeikių nafta” ir “Naftotiekis” reorganizavimo įstatymo **4 straipsnio 2 dalies nuostata, kad valstybė, o Lietuvos Respublikos Vyriausybės sprendimu - ir strateginis investuotojas turi pirmumo teisę įsigyti kitų akcininkų, kuriems nuosavybės teise priklauso ne mažiau kaip 1 procentas po reorganizavimo tęsiančios veiklą akcinės bendrovės “Mažeikių nafta” akcijų, parduodamas ar kitaip perleidžiamas šios bendrovės akcijas, ta apimtimi, kuria ribojama akcininkų teisė kitaip perleisti akcijas, prieštarauja Lietuvos Respublikos Konstitucijos 23 straipsniui.
¶4 Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2000.10.18, Žin., 2000, Nr. 88-2724 (2000.10.20)
¶5 **Pastaba. 2001 m. rugpjūčio 2 d. Įstatymas Nr. IX-480 4 straipsnio 1 dalį pripažino netekusia galios, buvusias 4 straipsnio 2 ir 3 dalis laiko atitinkamai 1 ir 2 dalimis.
>>> ¶6 ***Pastaba. Pripažinti, kad Lietuvos Respublikos akcinių bendrovių „Būtingės nafta“, „Mažeikių nafta“ ir „Naftotiekis“ reorganizavimo įstatymo 4 straipsnio 2 dalis (2002 m. birželio 4 d. redakcija) ta apimtimi, kuria nėra nustatyta kitų priemonių smulkiųjų akcininkų nuosavybės teisėms apsaugoti, turinčių kompensuoti praradimus, kuriuos jie gali patirti dėl to, kad sudarant ir įgyvendinant šioje dalyje nurodytas sutartis netaikomos Lietuvos Respublikos vertybinių popierių rinkos įstatymo [[19 straipsnio]] nuostatos, prieštarauja Lietuvos Respublikos Konstitucijos 23 straipsnio 2 daliai, konstituciniam teisinės valstybės principui.
¶7 Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
¶8 2005-12-12, Žin., 2005, Nr. 146-5332 (2005-12-15)
¶9 Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2000.10.18, Žin., 2000, Nr.88-2724 (2000.10.20)
¶10 Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
¶11 2005-12-12, Žin., 2005, Nr. 146-5332 (2005-12-15)

### f3643cfe4071
Tool says: a law that is no longer in force is cited.
Details: „19 straipsnio“ → Lietuvos Respublikos vertybinių popierių rinkos įstatymas vertybinių popierių rinkos įstatymo
Reference: „19 straipsnio“ at 4 str. 2 d.
Register: the cited law is not in force since 2007-02-08.

### c57d63403a6c
Tool says: a law that is no longer in force is cited.
Details: „19 straipsnio“ → Lietuvos Respublikos vertybinių popierių rinkos įstatymas vertybinių popierių rinkos įstatymo
Reference: „19 straipsnio“ at 4 str. 2 d.
Register: the cited law is not in force since 2007-02-08.

---

## Lietuvos Respublikos akcinių bendrovių įstatymas
Citing article, whole:
42 straipsnis. Paprastosios ir privilegijuotosios akcijos
1. Visų paprastųjų akcijų nominalios vertės turi būti vienodos.
2. Bendrovė gali išleisti skirtingų klasių privilegijuotąsias akcijas. Privilegijuotosios akcijos be balso teisės negali sudaryti daugiau kaip 1/2 įstatinio kapitalo dalies. Bendrovės privilegijuotųjų akcijų klasės ir jų suteikiamos teisės nustatomos bendrovės įstatuose.
2^1. Bendrovė, išskyrus akcinę bendrovę, kurios akcijomis leista prekiauti reguliuojamoje rinkoje, mažų ir vidutinių įmonių augimo rinkoje ar daugiašalėje prekybos sistemoje, kaip jos apibrėžtos Finansinių priemonių rinkų įstatyme, gali išleisti naujas akcijas arba, vadovaudamasi visuotinio akcininkų susirinkimo patvirtintu akcijų konvertavimo tvarkos aprašu, bendrovės išleistas paprastąsias akcijas konvertuoti į akcijas, suteikiančias daugiau negu vieną balsą, (toliau – daugiabalsės akcijos), keisti daugiabalsių akcijų, taip pat jų suteikiamų balsų skaičių, jeigu kvalifikuota balsų dauguma šiam sprendimui balsuodami atskirai pritaria kiekvienos klasės akcijų savininkai. Vienodas teises suteikiančios bendrovės daugiabalsės akcijos sudaro atskirą paprastųjų akcijų klasę. Daugiabalses akcijas perleidus, šios akcijos laikomos paprastosiomis akcijomis, kurios suteikia šio Įstatymo 17 straipsnio 2 dalyje nurodytą balsų skaičių ir nelaikomos daugiabalsėmis. Bendrovės įstatuose taip pat gali būti nustatomos papildomos daugiabalsių akcijų neturinčių akcininkų interesus užtikrinančios priemonės. Daugiabalses akcijas paveldėjus, šių akcijų suteikiamos teisės nesikeičia.
3. Visos paprastosios akcijos suteikia balso teisę. Paprastųjų akcijų savininkų teisė į dividendą įgyvendinama tik po to, kai yra įgyvendintos atitinkamos privilegijuotųjų akcijų savininkų turtinės teisės, jeigu bendrovės įstatuose nenustatyta kitaip.
4. Tik paprastųjų akcijų savininkai turi teisę gauti naujų akcijų, kurios išleidžiamos, kai iš bendrovės nepaskirstytojo pelno ar sudarytų iš paskirstytojo pelno rezervų šio Įstatymo nustatyta tvarka didinamas įstatinis kapitalas. Jeigu įstatinis kapitalas didinamas iš akcijų priedų ar perkainojimo rezervo, privilegijuotųjų ir paprastųjų akcijų savininkai turi lygias teises gauti naujų akcijų.
5. Bendrovės paprastosios akcijos negali būti konvertuojamos į privilegijuotąsias akcijas. Bendrovei neleidžiama įstatuose ar akcijų pasirašymo sutartyje nustatyti dividendo dydį paprastųjų akcijų savininkams.
6. Bendrovės privilegijuotosios akcijos gali būti konvertuotos į paprastąsias akcijas arba kitos klasės privilegijuotąsias akcijas visuotinio akcininkų susirinkimo sprendimu, jeigu kvalifikuota balsų dauguma šiam sprendimui balsuodami atskirai pritaria kiekvienos klasės akcijų savininkai. Bendrovės privilegijuotosios akcijos konvertuojamos vadovaujantis visuotinio akcininkų susirinkimo patvirtintu akcijų konvertavimo tvarkos aprašu. Kai konvertuojamos ne visos visuotinio akcininkų susirinkimo, priėmusio sprendimą konvertuoti privilegijuotąsias akcijas į kitos klasės akcijas, sprendime numatytos akcijos ir šiame visuotinio akcininkų susirinkimo sprendime buvo numatyta tokia galimybė, bendrovės valdyba (jeigu valdyba nesudaroma – bendrovės vadovas) bendrovės įstatuose turi atitinkamai pakeisti akcijų skaičių pagal klases ir (ar) nominalią vertę ir pateikti pakeistus įstatus juridinių asmenų registro tvarkytojui. Konvertuodama privilegijuotąsias akcijas su kaupiamuoju dividendu į paprastąsias, taip pat į kitos klasės privilegijuotąsias akcijas su nekaupiamuoju dividendu, bendrovė turi visiškai atsiskaityti su privilegijuotųjų akcijų savininkais arba įsipareigoti įsiskolinimą padengti ne vėliau kaip iki kitų finansinių metų pabaigos.
6. Bendrovės privilegijuotosios akcijos gali būti konvertuotos į paprastąsias akcijas arba kitos klasės privilegijuotąsias akcijas visuotinio akcininkų susirinkimo sprendimu, jeigu kvalifikuota balsų dauguma šiam sprendimui balsuodami atskirai pritaria kiekvienos klasės akcijų savininkai. Bendrovės privilegijuotosios akcijos konvertuojamos vadovaujantis visuotinio akcininkų susirinkimo patvirtintu akcijų konvertavimo tvarkos aprašu. Kai konvertuojamos ne visos visuotinio akcininkų susirinkimo, priėmusio sprendimą konvertuoti privilegijuotąsias akcijas į kitos klasės akcijas, sprendime numatytos akcijos ir šiame visuotinio akcininkų susirinkimo sprendime buvo numatyta tokia galimybė, bendrovės valdyba (jeigu valdyba nesudaroma – bendrovės vadovas) bendrovės įstatuose turi atitinkamai pakeisti akcijų skaičių pagal klases ir (ar) nominalią vertę ir pateikti pakeistus įstatus juridinių asmenų registro duomenų tvarkytojui. Konvertuodama privilegijuotąsias akcijas su kaupiamuoju dividendu į paprastąsias, taip pat į kitos klasės privilegijuotąsias akcijas su nekaupiamuoju dividendu, bendrovė turi visiškai atsiskaityti su privilegijuotųjų akcijų savininkais arba įsipareigoti įsiskolinimą padengti ne vėliau kaip iki kitų finansinių metų pabaigos.
7. Bendrovės, kuri išleidžia privilegijuotąsias akcijas, įstatuose turi būti nustatytas konkretus (nekintamas) privilegijuotųjų akcijų dividendo dydis procentais, skaičiuojant nuo akcijos nominalios vertės, arba jo apskaičiavimo tvarka.
8. Privilegijuotosios akcijos pagal klases gali būti su kaupiamuoju arba su nekaupiamuoju dividendu, su balso teise ar be balso teisės. Bendrovė gali išleisti ir kitokias pagal suteikiamas teises privilegijuotąsias akcijas, jeigu tokia galimybė yra numatyta bendrovės įstatuose.
9. Privilegijuotųjų akcijų su kaupiamuoju dividendu savininkui garantuojama teisė į šiose akcijose nurodyto dydžio dividendą.
10. Jeigu dividendams skirtos paskirstytinojo pelno dalies nepakanka visam nustatytam dividendui privilegijuotųjų akcijų savininkams išmokėti, jiems išmokama proporcingai sumažinta suma. Privilegijuotųjų akcijų su kaupiamuoju dividendu savininkams neišmokėta suma perkeliama į kitus finansinius metus. Privilegijuotųjų akcijų su nekaupiamuoju dividendu savininkams neišmokėta suma į kitus finansinius metus neperkeliama.
11. Jeigu bendrovėje paskirti dividendai už trumpesnį negu finansiniai metai laikotarpį, iš dividendams skirtos sumos pirmiausia turi būti išmokama privilegijuotųjų akcijų su kaupiamuoju dividendu savininkams už praėjusius finansinius metus ir už tų pačių finansinių metų trumpesnį negu finansiniai metai laikotarpį neišmokėta suma.
12. Jeigu per 2 finansinius metus iš eilės bendrovė neskiria privilegijuotųjų akcijų su kaupiamuoju dividendu be balso teisės savininkams viso nustatyto dividendo, šios akcijos įgyja balso teisę iki tų finansinių metų, kuriais visiškai atsiskaityta su šių akcijų savininkais, pabaigos.

### d4ca6aad6e9f
Tool says: two units in force carry the same number.
Details: level: part; number(s) printed twice: ['6']

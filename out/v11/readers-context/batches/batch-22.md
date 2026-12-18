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

## Lietuvos Respublikos administracinių nusižengimų kodeksas
Citing article, whole:
53 straipsnis. Reikalavimų dėl sanitarinės apsaugos, aerodromo triukšmo apsauginių zonų pažeidimas
1. Ūkinės ir (ar) kitokios veiklos vykdymas, objektų naudojimas nenustačius įstatymuose nurodytų sanitarinės apsaugos zonų
užtraukia baudą asmenims nuo dviejų šimtų penkiasdešimt iki keturių šimtų eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo keturių šimtų penkiasdešimt iki aštuonių šimtų penkiasdešimt eurų.
2. Šio straipsnio 1 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą asmenims nuo keturių šimtų iki aštuonių šimtų eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo aštuonių šimtų dvidešimt iki vieno tūkstančio penkių šimtų eurų.
3. Pranešimo dėl naujai nustatytų ir (ar) pasikeitusių (panaikintų) sanitarinės apsaugos, aerodromo triukšmo apsauginių zonų žymos padarymo ir (ar) prašymo įrašyti šias zonas į Nekilnojamojo turto kadastrą ir Nekilnojamojo turto registrą per įstatymuose nustatytą terminą nepateikimas, kai šį pranešimą ir (ar) prašymą turi pateikti asmuo, suinteresuotas ūkinės ir (ar) kitokios veiklos, dėl kurios nustatytos šios sanitarinės apsaugos, aerodromo triukšmo apsauginės zonos, vykdymu,
užtraukia baudą asmenims nuo vieno šimto penkiasdešimt iki trijų šimtų eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo trijų šimtų penkiasdešimt iki šešių šimtų penkiasdešimt eurų.
>>> 4. Šio straipsnio [[3 dalyje]] numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą asmenims nuo trijų šimtų dvidešimt iki šešių šimtų penkiasdešimt eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo šešių šimtų dvidešimt iki vieno tūkstančio eurų.
53 straipsnio redakcija nuo 2023 m. sausio 1 d. iki 2024 gruodžio 31 d.:
53^ straipsnis. Reikalavimų dėl sanitarinės apsaugos, aerodromo triukšmo apsauginių zonų pažeidimas
1. Ūkinės ir (ar) kitokios veiklos vykdymas, objektų naudojimas nenustačius įstatymuose nurodytų sanitarinės apsaugos zonų
užtraukia baudą asmenims nuo dviejų šimtų penkiasdešimt iki keturių šimtų eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo keturių šimtų penkiasdešimt iki aštuonių šimtų penkiasdešimt eurų.
2. Šio straipsnio 1 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą asmenims nuo keturių šimtų iki aštuonių šimtų eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo aštuonių šimtų dvidešimt iki vieno tūkstančio penkių šimtų eurų.
3. Prašymo įregistruoti nustatytas sanitarinės apsaugos, aerodromo triukšmo apsaugines zonas Nekilnojamojo turto registre per įstatymuose nustatytą terminą nepateikimas, kai šį prašymą turi pateikti asmuo, suinteresuotas ūkinės ir (ar) kitokios veiklos, dėl kurios nustatytos šios sanitarinės apsaugos, aerodromo triukšmo apsauginės zonos, vykdymu,
užtraukia baudą asmenims nuo vieno šimto penkiasdešimt iki trijų šimtų eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo trijų šimtų penkiasdešimt iki šešių šimtų penkiasdešimt eurų.
4. Šio straipsnio 3 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą asmenims nuo trijų šimtų dvidešimt iki šešių šimtų penkiasdešimt eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo šešių šimtų dvidešimt iki vieno tūkstančio eurų.
53 straipsnio redakcija nuo 2025 m. sausio 1 d.:
53^ straipsnis. Reikalavimų dėl sanitarinės apsaugos, aerodromo triukšmo apsauginių zonų pažeidimas
1. Ūkinės ir (ar) kitokios veiklos vykdymas, objektų naudojimas nenustačius įstatymuose nurodytų sanitarinės apsaugos, aerodromo triukšmo apsauginių zonų ir neįregistravus šių zonų Nekilnojamojo turto registre
užtraukia baudą asmenims nuo dviejų šimtų penkiasdešimt iki keturių šimtų eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo keturių šimtų penkiasdešimt iki aštuonių šimtų penkiasdešimt eurų.
2. Šio straipsnio 1 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą asmenims nuo keturių šimtų iki aštuonių šimtų eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo aštuonių šimtų dvidešimt iki vieno tūkstančio penkių šimtų eurų.
3. Prašymo įregistruoti nustatytas sanitarinės apsaugos, aerodromo triukšmo apsaugines zonas Nekilnojamojo turto registre per įstatymuose nustatytą terminą nepateikimas, kai šį prašymą turi pateikti asmuo, suinteresuotas ūkinės ir (ar) kitokios veiklos, dėl kurios nustatytos šios sanitarinės apsaugos, aerodromo triukšmo apsauginės zonos, vykdymu,
užtraukia baudą asmenims nuo vieno šimto penkiasdešimt iki keturių šimtų eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo dviejų šimtų penkiasdešimt iki šešių šimtų penkiasdešimt eurų.
4. Šio straipsnio 3 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą asmenims nuo trijų šimtų dvidešimt iki šešių šimtų penkiasdešimt eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo šešių šimtų dvidešimt iki vieno tūkstančio eurų.

Cited place: in the same article, shown above.

OLDER EDITION (2020-01-01) of the cited article:
53 straipsnis. Reikalavimų dėl sanitarinės apsaugos, aerodromo triukšmo apsauginių zonų pažeidimas
1. Ūkinės ir (ar) kitokios veiklos vykdymas, objektų naudojimas nenustačius įstatymuose nurodytų sanitarinės apsaugos zonų
užtraukia baudą asmenims nuo dviejų šimtų penkiasdešimt iki keturių šimtų eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo keturių šimtų penkiasde […]
2. Šio straipsnio 1 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą asmenims nuo keturių šimtų iki aštuonių šimtų eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo aštuonių šimtų dvidešimt iki vieno  […]
3. Pranešimo dėl naujai nustatytų ir (ar) pasikeitusių (panaikintų) sanitarinės apsaugos, aerodromo triukšmo apsauginių zonų žymos padarymo ir (ar) prašymo įrašyti šias zonas į Nekilnojamojo turto kadastrą ir Nekilnojamojo turto registrą per įstatymuose nustatytą terminą nepateikimas, kai šį pranešimą ir (ar) prašymą turi pateikti asmuo, suinteresuotas ūkinės ir (ar) kitokios veiklos, dėl kurios nustatytos šios sanitarinės apsaugos, aerodromo triukšmo apsauginės zonos, vykdymu,
užtraukia baudą asmenims nuo vieno šimto penkiasdešimt iki trijų šimtų eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo trijų šimtų penkiasdešimt iki šešių šimtų penkiasdešimt eurų.
4. Šio straipsnio 3 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą asmenims nuo trijų šimtų dvidešimt iki šešių šimtų penkiasdešimt eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo šešių šimtų dvid […]
53 straipsnio redakcija nuo 2023 m. sausio 1 d. iki 2024 gruodžio 31 d.:
53^ straipsnis. Reikalavimų dėl sanitarinės apsaugos, aerodromo triukšmo apsauginių zonų pažeidimas
1. Ūkinės ir (ar) kitokios veiklos vykdymas, objektų naudojimas nenustačius įstatymuose nurodytų sanitarinės apsaugos zonų
užtraukia baudą asmenims nuo dviejų šimtų penkiasdešimt iki keturių šimtų eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo keturių šimtų penkiasde […]
2. Šio straipsnio 1 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą asmenims nuo keturių šimtų iki aštuonių šimtų eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo aštuonių šimtų dvidešimt iki vieno  […]
3. Prašymo įregistruoti nustatytas sanitarinės apsaugos, aerodromo triukšmo apsaugines zonas Nekilnojamojo turto registre per įstatymuose nustatytą terminą nepateikimas,  […]
užtraukia baudą asmenims nuo vieno šimto penkiasdešimt iki trijų šimtų eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo trijų šimtų penkiasdešimt  […]
4. Šio straipsnio 3 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą asmenims nuo trijų šimtų dvidešimt iki šešių šimtų penkiasdešimt eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo šešių šimtų dvid […]
53 straipsnio redakcija nuo 2025 m. sausio 1 d.:
53^ straipsnis. Reikalavimų dėl sanitarinės apsaugos, aerodromo triukšmo apsauginių zonų pažeidimas
1. Ūkinės ir (ar) kitokios veiklos vykdymas, objektų naudojimas nenustačius įstatymuose nurodytų sanitarinės apsaugos, aerodromo triukšmo apsauginių zonų ir neįregistravu […]
užtraukia baudą asmenims nuo dviejų šimtų penkiasdešimt iki keturių šimtų eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo keturių šimtų penkiasde […]
2. Šio straipsnio 1 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą asmenims nuo keturių šimtų iki aštuonių šimtų eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo aštuonių šimtų dvidešimt iki vieno  […]
3. Prašymo įregistruoti nustatytas sanitarinės apsaugos, aerodromo triukšmo apsaugines zonas Nekilnojamojo turto registre per įstatymuose nustatytą terminą nepateikimas,  […]
užtraukia baudą asmenims nuo vieno šimto penkiasdešimt iki keturių šimtų eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo dviejų šimtų penkiasdeši […]
4. Šio straipsnio 3 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą asmenims nuo trijų šimtų dvidešimt iki šešių šimtų penkiasdešimt eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo šešių šimtų dvid […]

OLDER EDITION (2020-01-01) of the citing provision (53 str. 4 d.):
4. Šio straipsnio 3 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą asmenims nuo trijų šimtų dvidešimt iki šešių šimtų penkiasdešimt eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo šešių šimtų dvidešimt iki vieno tūkstančio eurų.
53 straipsnio redakcija nuo 2023 m. sausio 1 d. iki 2024 gruodžio 31 d.:
53^ straipsnis. Reikalavimų dėl sanitarinės apsaugos, aerodromo triukšmo apsauginių zonų pažeidimas

### 6c08edadbae5
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „3 dalyje“ veda į  administracinių nusižengimų kodekso patvirtinimo, įsigalioj 53 str. 3 d., bet tekstas, kuris ten buvo 2020-01-01 redakcijoje, dabar yra 53 str. 3 d.
Reference: „3 dalyje“ at 53 str. 4 d.

---

## Lietuvos Respublikos sveikatos sistemos įstatymas
Citing article, long: the part in question whole, the rest shortened:
59^1^ straipsnis. Medicinos priemonių pateikimas rinkai ir tiekimas
>>> 1. Lietuvos Respublikos rinkai gali būti pateikiamos ir tiekiamos tik Reglamento (ES) 2017/745 arba Reglamento (ES) 2017/746 reikalavimus atitinkančios medicinos priemonės (šio straipsnio 3 dalyje nurodytos medicinos priemonės taip pat turi būti įregistruotos šio straipsnio 3 dalyje nustatyta tvarka, o šio straipsnio [[10 dalyje]] nurodyti asmenys registruoti pagal tos dalies reikalavimus). Sveikatos apsaugos ministras išskirtiniais atvejais, kai nėra būtinų lygiaverčių ar alternatyvių Reglamento (ES) 2017/745 arba Reglamento (ES) 2017/746 reikalavimus atitinkančių medicinos priemonių, gali leisti pateikti Lietuvos Respublikos rinkai medicinos priemones, kurioms nebuvo pritaikytos Reglamento (ES) 2017/745 arba Reglamento (ES) 2017/746 atitikties įvertinimo procedūros, tačiau tos medicinos priemonės reikalingos sveikatos apsaugai užtikrinti.
2. Medicinos priemonių pateikimo rinkai, tiekimo reikalavimus nustato Reglamentas (ES) 2017/745 arba Reglamentas (ES) 2017/746, šis įstatymas ir sveikatos apsaugos minist […]
3. Medicinos priemonių gamintojai, turintys buveinę Lietuvos Respublikoje, prieš pateikdami rinkai savo vardu pagal užsakymą gaminamas medicinos priemones, sveikatos apsa […]
4. Jeigu medicinos priemonės gamintojas neturi buveinės Europos ekonominės erdvės valstybėje, duomenis pagal šio straipsnio 3 dalį turi pateikti medicinos priemonės gamin […]
5. Šio straipsnio 3 ir (arba) 4 dalyse nurodyti asmenys gali pateikti rinkai šio straipsnio 3 dalyje nurodytas medicinos priemones tik jas įregistravę šio straipsnio 3 da […]
6. Sveikatos apsaugos ministro įgaliota institucija neįregistruoja šio straipsnio 3 dalyje nurodytų pateikiamų medicinos priemonių, jeigu:
1) pateikti ne visi reikalaujami dokumentai ir asmuo per 30 dienų nuo pranešimo apie trūkumus gavimo dienos nepašalina nurodytų trūkumų;
2) pateikti dokumentai netinkamai įforminti ir asmuo per 30 dienų nuo pranešimo apie trūkumus gavimo dienos nepašalina nurodytų trūkumų;
3) pateikti suklastoti dokumentai;
4) medicinos priemonės neatitinka Reglamento (ES) 2017/745 reikalavimų ir asmuo per 30 dienų nuo pranešimo apie trūkumus gavimo dienos nepašalina nurodytų trūkumų.
7. Sveikatos apsaugos ministro įgaliota institucija priima sprendimą sustabdyti šio straipsnio 3 dalyje nurodytą medicinos priemonių registracijos galiojimą 90 dienų terminui nuo šio sprendimo priėmimo dienos, jeigu:
1) yra gautas šio straipsnio 3 ir (arba) 4 dalyse nurodyto asmens prašymas arba, sveikatos apsaugos ministro įgaliotai institucijai, vykdančiai medicinos priemonių valstybinę priežiūrą, pateikus užklausą, iš šio asmens per 90 dienų nuo užklausos pateikimo dienos nebuvo gautas patvirtinimas apie vykdomą medicinos priemonių rinkos subjekto veiklą;
2) nustatoma, kad įregistruotos medicinos priemonės neatitinka Reglamento (ES) 2017/745 reikalavimų ir asmuo per 30 dienų nuo pranešimo apie trūkumus gavimo dienos nepašalina nurodytų trūkumų;
3) šio straipsnio 3 ir (arba) 4 dalyse nurodyti asmenys nesilaiko šio įstatymo ir Reglamento (ES) 2017/745 reikalavimų ir asmuo per 30 dienų nuo pranešimo apie trūkumus gavimo dienos nepašalina nurodytų trūkumų.
>>> 8. Sprendimas panaikinti šio straipsnio 3 dalyje nurodytų medicinos priemonių registracijos galiojimo sustabdymą priimamas, kai šio straipsnio 3 ir (arba) 4 dalyse nurodyti asmenys per 90 dienų terminą nuo sprendimo sustabdyti registracijos galiojimą gavimo dienos kreipiasi dėl medicinos priemonių registracijos galiojimo sustabdymo panaikinimo, jeigu medicinos priemonių registracijos galiojimas buvo sustabdytas šio straipsnio [[7 dalies 1 punkte]] nurodytu pagrindu, arba kreipiasi dėl medicinos priemonių registracijos galiojimo sustabdymo panaikinimo ir pašalina trūkumus, dėl kurių buvo sustabdytas medicinos priemonių registracijos galiojimas, jeigu medicinos priemonių registracijos galiojimas buvo sustabdytas šio straipsnio 7 dalies 2 ir 3 punktuose nurodytais pagrindais.
9. Draudžiama pateikti rinkai medicinos priemones jų registracijos galiojimo sustabdymo laikotarpiu.
10. Medicinos priemonių gamintojai, medicinos priemonių gamintojų įgaliotieji atstovai, medicinos priemonių importuotojai, sistemas ar procedūrinius rinkinius surenkantys ir (arba) sterilizuojantys asmenys, turintys buveinę Lietuvos Respublikoje, prieš pateikdami rinkai medicinos priemones, išskyrus pagal užsakymą pagamintas medicinos priemones, turi registruotis Reglamente (ES) 2017/745 arba Reglamente (ES) 2017/746 nustatyta tvarka.
11. Sveikatos apsaugos ministro įgaliota institucija panaikina šio straipsnio 3 dalyje nurodytų medicinos priemonių registracijos galiojimą, jeigu:
1) yra šio straipsnio 3 ir (arba) 4 dalyse nurodyto asmens prašymas;
2) nustatoma, kad šio straipsnio 3 ir (arba) 4 dalyse nurodytas juridinis asmuo yra likviduotas, fizinis asmuo – miręs;
3) nustatoma, kad šio straipsnio 3 ir (arba) 4 dalyse nurodytas asmuo pateikė suklastotus dokumentus;
>>> 4) per šio straipsnio [[8 dalyje]] nustatytą terminą nepašalinami trūkumai, dėl kurių buvo sustabdytas medicinos priemonių registracijos galiojimas, ir subjektas nesikreipė dėl medicinos priemonių registracijos galiojimo sustabdymo panaikinimo, kai medicinos priemonių registracijos galiojimas buvo sustabdytas šio straipsnio 7 dalies 2 arba 3 punkte nurodytu pagrindu;
>>> 5) per šio straipsnio [[8 dalyje]] nustatytą terminą asmuo nesikreipė dėl medicinos priemonių registracijos galiojimo sustabdymo panaikinimo, kai medicinos priemonių registracijos galiojimas buvo sustabdytas šio straipsnio [[7 dalies 1 punkte]] nurodytu pagrindu.
12. Draudžiama ne prekybos patalpose medicinos priemones pateikti rinkai ir (arba) tiekti medicinos priemonių vartotojams. Šis draudimas netaikomas medicinos priemonių pa […]
13. Sustabdžius medicinos priemonių registracijos galiojimą šio straipsnio 7 dalies 2 ar 3 punkte nurodytais pagrindais arba panaikinus medicinos priemonių registracijos  […]
TAR pastaba. 59^1 straipsnis įsigalioja po 6 mėnesių nuo Europos Komisijos pranešimo, kad Europos medicinos priemonių duomenų bazė EUDAMED visiškai atlieka savo funkcijas […]

Cited place: in the same article, shown above.

OLDER EDITION (2022-07-01) of the cited article:
59^1 straipsnis. Medicinos priemonių pateikimas rinkai ir tiekimas
1. Lietuvos Respublikos rinkai gali būti pateikiamos ir tiekiamos tik Reglamento (ES) 2017/745 arba Reglamento (ES) 2017/746 reikalavimus atitinkančios medicinos priemonė […]
2. Medicinos priemonių pateikimo rinkai ir tiekimo reikalavimus nustato Reglamentas (ES) 2017/745 arba Reglamentas (ES) 2017/746, šis įstatymas ir sveikatos apsaugos mini […]
3. Medicinos priemonių gamintojai, procedūrinius rinkinius ir (arba) sistemas surenkantys ir (arba) sterilizuojantys asmenys, turintys buveinę Lietuvos Respublikoje, prie […]
4. Šio straipsnio 3 dalyje nurodyti medicinos priemonių rinkos subjektai sveikatos apsaugos ministro įgaliotai institucijai turi pateikti duomenis apie Reglamente (ES) 20 […]
1) pagal užsakymą gaminamas medicinos priemones;
2) gaminamas in vitro diagnostikos medicinos priemones;
3) gaminamas medicinos priemones, skirtas veikimui įvertinti;
4) gaminamas I klasės medicinos priemones;
5) sistemas ir (arba) procedūrinius rinkinius;
6) sterilizuojamas sistemas ir (arba) procedūrinius rinkinius.
5. Jeigu medicinos priemonės gamintojas neturi buveinės Europos ekonominės erdvės valstybėje, duomenis pagal šio straipsnio 3 dalį turi pateikti medicinos priemonės gamin […]
6. Šio straipsnio 3 ir (arba) 5 dalyse nurodyti asmenys gali pateikti rinkai šio straipsnio 4 dalyje nurodytas medicinos priemones tik jas įregistravę šio straipsnio 3 da […]
7. Sveikatos apsaugos ministro įgaliota institucija neįregistruoja šio straipsnio 4 dalyje nurodytų pateikiamų medicinos priemonių, jeigu:
1) pateikti ne visi reikalaujami dokumentai ir asmuo per 30 dienų nuo pranešimo apie trūkumus gavimo dienos nepašalina nurodytų trūkumų;
2) pateikti dokumentai netinkamai įforminti ir asmuo per 30 dienų nuo pranešimo apie trūkumus gavimo dienos nepašalina nurodytų trūkumų;
3) pateikti suklastoti dokumentai;
4) medicinos priemonės neatitinka Reglamento (ES) 2017/745 arba Reglamento (ES) 2017/746 reikalavimų ir asmuo per 30 dienų nuo pranešimo apie trūkumus gavimo dienos nepaš […]
8. Sveikatos apsaugos ministro įgaliota institucija priima sprendimą sustabdyti šio straipsnio 3 dalyje nurodytą medicinos priemonių registracijos galiojimą 90 dienų term […]
1) yra gautas šio straipsnio 3 ir (arba) 5 dalyse nurodyto asmens prašymas arba, sveikatos apsaugos ministro įgaliotai institucijai, vykdančiai medicinos priemonių valsty […]
2) nustatoma, kad įregistruotos medicinos priemonės neatitinka Reglamento (ES) 2017/745 arba Reglamento (ES) 2017/746 reikalavimų ir asmuo per 30 dienų nuo pranešimo apie […]
3) šio straipsnio 3 ir (arba) 5 dalyse nurodyti asmenys nesilaiko šio įstatymo ir Reglamento (ES) 2017/745 arba Reglamento (ES) 2017/746 reikalavimų ir šie asmenys per 30 […]
9. Sprendimas panaikinti šio straipsnio 3 dalyje nurodytų medicinos priemonių registracijos galiojimo sustabdymą priimamas, kai šio straipsnio 3 ir (arba) 5 dalyse nurody […]
10. Draudžiama pateikti rinkai medicinos priemones jų registracijos galiojimo sustabdymo laikotarpiu.
11. Medicinos priemonių gamintojai, medicinos priemonių gamintojų įgaliotieji atstovai, medicinos priemonių importuotojai ir medicinos priemonių platintojai, pateikiantys […]
12. Sveikatos apsaugos ministro įgaliota institucija panaikina šio straipsnio 3 dalyje nurodytų medicinos priemonių registracijos galiojimą, jeigu:
1) yra šio straipsnio 3 ir (arba) 5 dalyse nurodyto asmens prašymas;
2) nustatoma, kad šio straipsnio 3 ir (arba) 5 dalyse nurodytas juridinis asmuo yra likviduotas, fizinis asmuo – miręs;
3) nustatoma, kad šio straipsnio 3 ir (arba) 5 dalyse nurodytas asmuo pateikė suklastotus dokumentus;
4) per šio straipsnio 9 dalyje nustatytą terminą nepašalinami trūkumai, dėl kurių buvo sustabdytas medicinos priemonių registracijos galiojimas, ir subjektas nesikreipė d […]
5) per šio straipsnio 9 dalyje nustatytą terminą asmuo nesikreipė dėl medicinos priemonių registracijos galiojimo sustabdymo panaikinimo, kai medicinos priemonių registra […]
13. Draudžiama ne prekybos patalpose medicinos priemones pateikti rinkai ir (arba) tiekti medicinos priemonių naudotojams. Šis draudimas netaikomas medicinos priemonių pa […]
14. Sustabdžius medicinos priemonių registracijos galiojimą šio straipsnio 8 dalies 2 ar 3 punkte nurodytais pagrindais arba panaikinus medicinos priemonių registracijos  […]
TAR pastaba. 59^1 straipsnio žemiau išdėstyta redakcija pagal įstatymą Nr. XIV-1060.

OLDER EDITION (2022-07-01) of the citing provision (59^1 str. 1 d.):
1. Lietuvos Respublikos rinkai gali būti pateikiamos ir tiekiamos tik Reglamento (ES) 2017/745 arba Reglamento (ES) 2017/746 reikalavimus atitinkančios medicinos priemonės (šio straipsnio 3 dalyje nurodytos medicinos priemonės taip pat turi būti įregistruotos šio straipsnio 3 dalyje nustatyta tvarka, o šio straipsnio 10 dalyje nurodyti asmenys registruoti pagal tos dalies reikalavimus). Sveikatos apsaugos ministras išskirtiniais atvejais, kai nėra būtinų lygiaverčių ar alternatyvių Reglamento (ES) 2017/745 arba Reglamento (ES) 2017/746 reikalavimus atitinkančių medicinos priemonių, gali leisti pateikti Lietuvos Respublikos rinkai medicinos priemones, kurioms nebuvo pritaikytos Reglamento (ES) 2017/745 arba Reglamento (ES) 2017/746 atitikties įvertinimo procedūros, tačiau tos medicinos priemonės reikalingos sveikatos apsaugai užtikrinti.

OLDER EDITION (2022-07-01) of the cited article:
59^1 straipsnis. Medicinos priemonių pateikimas rinkai ir tiekimas
1. Lietuvos Respublikos rinkai gali būti pateikiamos ir tiekiamos tik Reglamento (ES) 2017/745 arba Reglamento (ES) 2017/746 reikalavimus atitinkančios medicinos priemonė […]
2. Medicinos priemonių pateikimo rinkai ir tiekimo reikalavimus nustato Reglamentas (ES) 2017/745 arba Reglamentas (ES) 2017/746, šis įstatymas ir sveikatos apsaugos mini […]
3. Medicinos priemonių gamintojai, procedūrinius rinkinius ir (arba) sistemas surenkantys ir (arba) sterilizuojantys asmenys, turintys buveinę Lietuvos Respublikoje, prie […]
4. Šio straipsnio 3 dalyje nurodyti medicinos priemonių rinkos subjektai sveikatos apsaugos ministro įgaliotai institucijai turi pateikti duomenis apie Reglamente (ES) 20 […]
1) pagal užsakymą gaminamas medicinos priemones;
2) gaminamas in vitro diagnostikos medicinos priemones;
3) gaminamas medicinos priemones, skirtas veikimui įvertinti;
4) gaminamas I klasės medicinos priemones;
5) sistemas ir (arba) procedūrinius rinkinius;
6) sterilizuojamas sistemas ir (arba) procedūrinius rinkinius.
5. Jeigu medicinos priemonės gamintojas neturi buveinės Europos ekonominės erdvės valstybėje, duomenis pagal šio straipsnio 3 dalį turi pateikti medicinos priemonės gamin […]
6. Šio straipsnio 3 ir (arba) 5 dalyse nurodyti asmenys gali pateikti rinkai šio straipsnio 4 dalyje nurodytas medicinos priemones tik jas įregistravę šio straipsnio 3 da […]
7. Sveikatos apsaugos ministro įgaliota institucija neįregistruoja šio straipsnio 4 dalyje nurodytų pateikiamų medicinos priemonių, jeigu:
1) pateikti ne visi reikalaujami dokumentai ir asmuo per 30 dienų nuo pranešimo apie trūkumus gavimo dienos nepašalina nurodytų trūkumų;
2) pateikti dokumentai netinkamai įforminti ir asmuo per 30 dienų nuo pranešimo apie trūkumus gavimo dienos nepašalina nurodytų trūkumų;
3) pateikti suklastoti dokumentai;
4) medicinos priemonės neatitinka Reglamento (ES) 2017/745 arba Reglamento (ES) 2017/746 reikalavimų ir asmuo per 30 dienų nuo pranešimo apie trūkumus gavimo dienos nepaš […]
8. Sveikatos apsaugos ministro įgaliota institucija priima sprendimą sustabdyti šio straipsnio 3 dalyje nurodytą medicinos priemonių registracijos galiojimą 90 dienų terminui nuo šio sprendimo priėmimo dienos, jeigu:
1) yra gautas šio straipsnio 3 ir (arba) 5 dalyse nurodyto asmens prašymas arba, sveikatos apsaugos ministro įgaliotai institucijai, vykdančiai medicinos priemonių valstybinę priežiūrą, pateikus užklausą, iš šio asmens per 90 dienų nuo užklausos pateikimo dienos nebuvo gautas patvirtinimas apie vykdomą medicinos priemonių rinkos subjekto veiklą;
2) nustatoma, kad įregistruotos medicinos priemonės neatitinka Reglamento (ES) 2017/745 arba Reglamento (ES) 2017/746 reikalavimų ir asmuo per 30 dienų nuo pranešimo apie trūkumus gavimo dienos nepašalina nurodytų trūkumų;
3) šio straipsnio 3 ir (arba) 5 dalyse nurodyti asmenys nesilaiko šio įstatymo ir Reglamento (ES) 2017/745 arba Reglamento (ES) 2017/746 reikalavimų ir šie asmenys per 30 dienų nuo pranešimo apie trūkumus gavimo dienos nepašalina nurodytų trūkumų.
9. Sprendimas panaikinti šio straipsnio 3 dalyje nurodytų medicinos priemonių registracijos galiojimo sustabdymą priimamas, kai šio straipsnio 3 ir (arba) 5 dalyse nurody […]
10. Draudžiama pateikti rinkai medicinos priemones jų registracijos galiojimo sustabdymo laikotarpiu.
11. Medicinos priemonių gamintojai, medicinos priemonių gamintojų įgaliotieji atstovai, medicinos priemonių importuotojai ir medicinos priemonių platintojai, pateikiantys […]
12. Sveikatos apsaugos ministro įgaliota institucija panaikina šio straipsnio 3 dalyje nurodytų medicinos priemonių registracijos galiojimą, jeigu:
1) yra šio straipsnio 3 ir (arba) 5 dalyse nurodyto asmens prašymas;
2) nustatoma, kad šio straipsnio 3 ir (arba) 5 dalyse nurodytas juridinis asmuo yra likviduotas, fizinis asmuo – miręs;
3) nustatoma, kad šio straipsnio 3 ir (arba) 5 dalyse nurodytas asmuo pateikė suklastotus dokumentus;
4) per šio straipsnio 9 dalyje nustatytą terminą nepašalinami trūkumai, dėl kurių buvo sustabdytas medicinos priemonių registracijos galiojimas, ir subjektas nesikreipė d […]
5) per šio straipsnio 9 dalyje nustatytą terminą asmuo nesikreipė dėl medicinos priemonių registracijos galiojimo sustabdymo panaikinimo, kai medicinos priemonių registra […]
13. Draudžiama ne prekybos patalpose medicinos priemones pateikti rinkai ir (arba) tiekti medicinos priemonių naudotojams. Šis draudimas netaikomas medicinos priemonių pa […]
14. Sustabdžius medicinos priemonių registracijos galiojimą šio straipsnio 8 dalies 2 ar 3 punkte nurodytais pagrindais arba panaikinus medicinos priemonių registracijos  […]
TAR pastaba. 59^1 straipsnio žemiau išdėstyta redakcija pagal įstatymą Nr. XIV-1060.

OLDER EDITION (2022-07-01) of the citing provision (59^1 str. 11 d. 4 p.):
11. Sveikatos apsaugos ministro įgaliota institucija panaikina šio straipsnio 3 dalyje nurodytų medicinos priemonių registracijos galiojimą, jeigu:
1) yra šio straipsnio 3 ir (arba) 4 dalyse nurodyto asmens prašymas;
2) nustatoma, kad šio straipsnio 3 ir (arba) 4 dalyse nurodytas juridinis asmuo yra likviduotas, fizinis asmuo – miręs;
3) nustatoma, kad šio straipsnio 3 ir (arba) 4 dalyse nurodytas asmuo pateikė suklastotus dokumentus;
4) per šio straipsnio 8 dalyje nustatytą terminą nepašalinami trūkumai, dėl kurių buvo sustabdytas medicinos priemonių registracijos galiojimas, ir subjektas nesikreipė dėl medicinos priemonių registracijos galiojimo sustabdymo panaikinimo, kai medicinos priemonių registracijos galiojimas buvo sustabdytas šio straipsnio 7 dalies 2 arba 3 punkte nurodytu pagrindu;
5) per šio straipsnio 8 dalyje nustatytą terminą asmuo nesikreipė dėl medicinos priemonių registracijos galiojimo sustabdymo panaikinimo, kai medicinos priemonių registracijos galiojimas buvo sustabdytas šio straipsnio 7 dalies 1 punkte nurodytu pagrindu.

OLDER EDITION (2022-07-01) of the cited article:
59^1 straipsnis. Medicinos priemonių pateikimas rinkai ir tiekimas
1. Lietuvos Respublikos rinkai gali būti pateikiamos ir tiekiamos tik Reglamento (ES) 2017/745 arba Reglamento (ES) 2017/746 reikalavimus atitinkančios medicinos priemonė […]
2. Medicinos priemonių pateikimo rinkai ir tiekimo reikalavimus nustato Reglamentas (ES) 2017/745 arba Reglamentas (ES) 2017/746, šis įstatymas ir sveikatos apsaugos mini […]
3. Medicinos priemonių gamintojai, procedūrinius rinkinius ir (arba) sistemas surenkantys ir (arba) sterilizuojantys asmenys, turintys buveinę Lietuvos Respublikoje, prie […]
4. Šio straipsnio 3 dalyje nurodyti medicinos priemonių rinkos subjektai sveikatos apsaugos ministro įgaliotai institucijai turi pateikti duomenis apie Reglamente (ES) 20 […]
1) pagal užsakymą gaminamas medicinos priemones;
2) gaminamas in vitro diagnostikos medicinos priemones;
3) gaminamas medicinos priemones, skirtas veikimui įvertinti;
4) gaminamas I klasės medicinos priemones;
5) sistemas ir (arba) procedūrinius rinkinius;
6) sterilizuojamas sistemas ir (arba) procedūrinius rinkinius.
5. Jeigu medicinos priemonės gamintojas neturi buveinės Europos ekonominės erdvės valstybėje, duomenis pagal šio straipsnio 3 dalį turi pateikti medicinos priemonės gamin […]
6. Šio straipsnio 3 ir (arba) 5 dalyse nurodyti asmenys gali pateikti rinkai šio straipsnio 4 dalyje nurodytas medicinos priemones tik jas įregistravę šio straipsnio 3 da […]
7. Sveikatos apsaugos ministro įgaliota institucija neįregistruoja šio straipsnio 4 dalyje nurodytų pateikiamų medicinos priemonių, jeigu:
1) pateikti ne visi reikalaujami dokumentai ir asmuo per 30 dienų nuo pranešimo apie trūkumus gavimo dienos nepašalina nurodytų trūkumų;
2) pateikti dokumentai netinkamai įforminti ir asmuo per 30 dienų nuo pranešimo apie trūkumus gavimo dienos nepašalina nurodytų trūkumų;
3) pateikti suklastoti dokumentai;
4) medicinos priemonės neatitinka Reglamento (ES) 2017/745 arba Reglamento (ES) 2017/746 reikalavimų ir asmuo per 30 dienų nuo pranešimo apie trūkumus gavimo dienos nepašalina nurodytų trūkumų.
8. Sveikatos apsaugos ministro įgaliota institucija priima sprendimą sustabdyti šio straipsnio 3 dalyje nurodytą medicinos priemonių registracijos galiojimą 90 dienų term […]
1) yra gautas šio straipsnio 3 ir (arba) 5 dalyse nurodyto asmens prašymas arba, sveikatos apsaugos ministro įgaliotai institucijai, vykdančiai medicinos priemonių valsty […]
2) nustatoma, kad įregistruotos medicinos priemonės neatitinka Reglamento (ES) 2017/745 arba Reglamento (ES) 2017/746 reikalavimų ir asmuo per 30 dienų nuo pranešimo apie […]
3) šio straipsnio 3 ir (arba) 5 dalyse nurodyti asmenys nesilaiko šio įstatymo ir Reglamento (ES) 2017/745 arba Reglamento (ES) 2017/746 reikalavimų ir šie asmenys per 30 […]
9. Sprendimas panaikinti šio straipsnio 3 dalyje nurodytų medicinos priemonių registracijos galiojimo sustabdymą priimamas, kai šio straipsnio 3 ir (arba) 5 dalyse nurody […]
10. Draudžiama pateikti rinkai medicinos priemones jų registracijos galiojimo sustabdymo laikotarpiu.
11. Medicinos priemonių gamintojai, medicinos priemonių gamintojų įgaliotieji atstovai, medicinos priemonių importuotojai ir medicinos priemonių platintojai, pateikiantys […]
12. Sveikatos apsaugos ministro įgaliota institucija panaikina šio straipsnio 3 dalyje nurodytų medicinos priemonių registracijos galiojimą, jeigu:
1) yra šio straipsnio 3 ir (arba) 5 dalyse nurodyto asmens prašymas;
2) nustatoma, kad šio straipsnio 3 ir (arba) 5 dalyse nurodytas juridinis asmuo yra likviduotas, fizinis asmuo – miręs;
3) nustatoma, kad šio straipsnio 3 ir (arba) 5 dalyse nurodytas asmuo pateikė suklastotus dokumentus;
4) per šio straipsnio 9 dalyje nustatytą terminą nepašalinami trūkumai, dėl kurių buvo sustabdytas medicinos priemonių registracijos galiojimas, ir subjektas nesikreipė d […]
5) per šio straipsnio 9 dalyje nustatytą terminą asmuo nesikreipė dėl medicinos priemonių registracijos galiojimo sustabdymo panaikinimo, kai medicinos priemonių registra […]
13. Draudžiama ne prekybos patalpose medicinos priemones pateikti rinkai ir (arba) tiekti medicinos priemonių naudotojams. Šis draudimas netaikomas medicinos priemonių pa […]
14. Sustabdžius medicinos priemonių registracijos galiojimą šio straipsnio 8 dalies 2 ar 3 punkte nurodytais pagrindais arba panaikinus medicinos priemonių registracijos  […]
TAR pastaba. 59^1 straipsnio žemiau išdėstyta redakcija pagal įstatymą Nr. XIV-1060.

OLDER EDITION (2022-07-01) of the citing provision (59^1 str. 11 d. 5 p.):
11. Sveikatos apsaugos ministro įgaliota institucija panaikina šio straipsnio 3 dalyje nurodytų medicinos priemonių registracijos galiojimą, jeigu:
1) yra šio straipsnio 3 ir (arba) 4 dalyse nurodyto asmens prašymas;
2) nustatoma, kad šio straipsnio 3 ir (arba) 4 dalyse nurodytas juridinis asmuo yra likviduotas, fizinis asmuo – miręs;
3) nustatoma, kad šio straipsnio 3 ir (arba) 4 dalyse nurodytas asmuo pateikė suklastotus dokumentus;
4) per šio straipsnio 8 dalyje nustatytą terminą nepašalinami trūkumai, dėl kurių buvo sustabdytas medicinos priemonių registracijos galiojimas, ir subjektas nesikreipė dėl medicinos priemonių registracijos galiojimo sustabdymo panaikinimo, kai medicinos priemonių registracijos galiojimas buvo sustabdytas šio straipsnio 7 dalies 2 arba 3 punkte nurodytu pagrindu;
5) per šio straipsnio 8 dalyje nustatytą terminą asmuo nesikreipė dėl medicinos priemonių registracijos galiojimo sustabdymo panaikinimo, kai medicinos priemonių registracijos galiojimas buvo sustabdytas šio straipsnio 7 dalies 1 punkte nurodytu pagrindu.

OLDER EDITION (2022-07-01) of the citing provision (59^1 str. 8 d.):
8. Sprendimas panaikinti šio straipsnio 3 dalyje nurodytų medicinos priemonių registracijos galiojimo sustabdymą priimamas, kai šio straipsnio 3 ir (arba) 4 dalyse nurodyti asmenys per 90 dienų terminą nuo sprendimo sustabdyti registracijos galiojimą gavimo dienos kreipiasi dėl medicinos priemonių registracijos galiojimo sustabdymo panaikinimo, jeigu medicinos priemonių registracijos galiojimas buvo sustabdytas šio straipsnio 7 dalies 1 punkte nurodytu pagrindu, arba kreipiasi dėl medicinos priemonių registracijos galiojimo sustabdymo panaikinimo ir pašalina trūkumus, dėl kurių buvo sustabdytas medicinos priemonių registracijos galiojimas, jeigu medicinos priemonių registracijos galiojimas buvo sustabdytas šio straipsnio 7 dalies 2 ir 3 punktuose nurodytais pagrindais.

### a8dfd5dd1db6
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „10 dalyje“ veda į  sveikatos sistemos įstatymas 59^1 str. 10 d., bet tekstas, kuris ten buvo 2022-07-01 redakcijoje, dabar yra 59^1 str. 9 d.
Reference: „10 dalyje“ at 59^1 str. 1 d.

### 9edcb91356cf
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „8 dalyje“ veda į  sveikatos sistemos įstatymas 59^1 str. 8 d., bet tekstas, kuris ten buvo 2022-07-01 redakcijoje, dabar yra 59^1 str. 7 d.
Reference: „8 dalyje“ at 59^1 str. 11 d. 4 p.

### 7732deb262a5
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „7 dalies 1 punkte“ veda į  sveikatos sistemos įstatymas 59^1 str. 7 d. 1 p., bet tekstas, kuris ten buvo 2022-07-01 redakcijoje, dabar yra 59^1 str. 6 d. 1 p.
Reference: „7 dalies 1 punkte“ at 59^1 str. 11 d. 5 p.

### d7e11268db3a
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „8 dalyje“ veda į  sveikatos sistemos įstatymas 59^1 str. 8 d., bet tekstas, kuris ten buvo 2022-07-01 redakcijoje, dabar yra 59^1 str. 7 d.
Reference: „8 dalyje“ at 59^1 str. 11 d. 5 p.

### fcd47a85f8ea
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „7 dalies 1 punkte“ veda į  sveikatos sistemos įstatymas 59^1 str. 7 d. 1 p., bet tekstas, kuris ten buvo 2022-07-01 redakcijoje, dabar yra 59^1 str. 6 d. 1 p.
Reference: „7 dalies 1 punkte“ at 59^1 str. 8 d.

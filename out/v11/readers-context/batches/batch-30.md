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

## Lietuvos Respublikos kredito unijų įstatymas
Citing article, whole:
78 straipsnis. Turto, teisių ir įsipareigojimų perleidimas
1. Kredito unijos turto ir teisių perleidimo šiame skirsnyje nustatyta tvarka (toliau šiame skirsnyje – turto ir teisių perleidimas) kredito įstaigos licenciją turinčiam įsigyjančiam asmeniui (toliau – įsigyjantis asmuo) taikymo galutinis tikslas – likviduoti kredito uniją taikant efektyvesnes procedūras.
2. Turto ir teisių perleidimą priežiūros institucija taiko, kai tenkinamos visos šios sąlygos:
1) visos tos pačios centrinės kredito unijos narės kredito unijos tenkina bent vieną iš šio įstatymo 74 straipsnio 1 dalyje nurodytų sąlygų ir, priežiūros institucijos nuomone, nėra pagrindo tikėtis, kad kitomis šioms kredito unijoms taikomomis privataus sektoriaus priemonėmis, įskaitant sprendimą, priimamą pagal Centrinių kredito unijų įstatymo 27 straipsnio 1 dalį, arba priežiūros veiksmais per pagrįstą laikotarpį būtų išvengta kredito unijų nemokumo, o šių kredito unijų centrinė kredito unija tenkina Finansinio tvarumo įstatymo 42 straipsnio 2 dalies 1 ir 2 punktuose nurodytas sąlygas ir pertvarkymo veiksmų centrinei kredito unijai taikymas nėra būtinas vienam ar daugiau Finansinio tvarumo įstatymo 40 straipsnyje nurodytų pertvarkymo tikslų pasiekti Finansinio tvarumo įstatymo 42 straipsnio 2 dalies 3 punkte nustatytu mastu;
2) turto ir teisių perleidimas yra būtinas siekiant išvengti didelių ekonomikos sutrikimų ar sumažinti kredito unijos turto vertės sumažėjimą, o kredito unijos likvidavimas dėl bankroto netaikant turto ir teisių perleidimo neleistų pasiekti vieno ar visų šių tikslų tokiu pačiu mastu;
3) užtikrinama, kad nuostoliai tenka kredito unijos pajininkams ir kreditoriams, kurių reikalavimai tenkinami šio įstatymo 77 straipsnio 5 dalyje nurodyta penktąja eile;
4) atrinktas įsigyjantis asmuo;
5) kai kredito unijos turto ir teisių perleidimas finansuojamas iš Indėlių draudimo fondo lėšų, toks finansavimas yra finansiškai naudingas Indėlių draudimo fondui, kaip tai nustatyta šio įstatymo 84 straipsnyje.
3. Nepažeidžiant šio straipsnio 4 dalies nuostatų, perleidžiamas gali būti visas kredito unijos turtas ar jo dalis, visos teisės (turtinės ir neturtinės) ar jų dalis, visi įsipareigojimai ar jų dalis, tačiau visais atvejais:
1) perleidžiami kredito unijos apdraustieji indėliai;
2) neperleidžiami kredito unijos įsipareigojimai kreditoriams, kurių reikalavimai tenkinami šio įstatymo 77 straipsnio 5 dalyje nurodyta penktąja eile.
4. Perleidžiant kredito unijos turtą ir teises turi būti užtikrinta, kad kredito unija turės pakankamai turto kredito unijos bankroto proceso administravimo išlaidoms apmokėti.
5. Taikant turto ir teisių perleidimą, kredito unijos pajininkai ir kreditoriai neturi patirti didesnių nuostolių negu nuostoliai, kurių būtų patirta, jeigu kredito unija būtų likviduojama dėl bankroto netaikant turto ir teisių perleidimo.
6. Jeigu priežiūros institucija siūlo perleisti ne tik apdraustuosius indėlius, bet ir kitus kredito unijos įsipareigojimus ir šiam tikslui reikalinga valstybės pagalba, priežiūros institucija gali priimti sprendimą taikyti turto ir teisių perleidimą tik gavusi Vyriausybės sprendimą suteikti valstybės pagalbą kredito unijos turto ir teisių perleidimui finansuoti.
7. Priežiūros institucijos pagrįstų išlaidų, faktiškai patirtų vykdant turto ir teisių perleidimą, susigrąžinimui, kredito unijos kontrolei, turto ir teisių perleidimo procedūrai, įsigyjančio asmens interesų apsaugai mutatis mutandis taikomos atitinkamai Finansinio tvarumo įstatymo 42 straipsnio 12 dalies 1 ir 2 punktų, 45 straipsnio, 61 straipsnio 2, 4, 5, 6 dalių ir 64 straipsnio nuostatos tiek, kiek šiame skirsnyje nenustatyta kitaip.
8. Įsigyjančio asmens atrankai mutatis mutandis taikomos Finansinio tvarumo įstatymo 63 straipsnio nuostatos. Mutatis mutandis taikant Finansinio tvarumo įstatymo 63 straipsnio 6 dalies nuostatas, vadovaujamasi turto ir teisių perleidimo tikslais, nurodytais šio straipsnio 2 dalies 2 punkte.
9. Priežiūros institucijos įsigyjančiam asmeniui taikomam reikalavimui teikti paslaugas ir leisti naudotis infrastruktūra mutatis mutandis taikomos Finansinio tvarumo įstatymo 47 straipsnio nuostatos. Priežiūros institucija taip pat turi teisę įpareigoti centrinę kredito uniją, įskaitant atvejus, kai jai yra iškelta bankroto byla, teikti visas būtinas paslaugas ar leisti naudotis visa reikiama savo infrastruktūra, kad įsigyjantis asmuo galėtų veiksmingai valdyti jam perleistų jos narių kredito unijų turtą, teises ir įsipareigojimus.
10. Taikant turto ir teisių perleidimą, priežiūros institucija turi teisę mutatis mutandis naudotis Finansinio tvarumo įstatymo 46 straipsnio 1 dalies 1, 2, 4, 12, 14, 17, 18, 19, 20 ir 21 punktuose, 3 dalyje, 51 ir 52 straipsniuose nurodytomis teisėmis ir turi šio įstatymo 53 straipsnyje nustatytas garantijas, o kredito unijos darbuotojams ir sutarties šalims mutatis mutandis taikomos Finansinio tvarumo įstatymo 46 straipsnio 4 dalies nuostatos.
11. Taikant turto ir teisių perleidimą, priežiūros institucijai netaikomi šie reikalavimai:
1) gauti kitų institucijų ar asmenų, įskaitant kredito unijos pajininkus arba kreditorius, leidimą arba sutikimą, išskyrus Bankų įstatymo 77^1 straipsnyje nurodytą sutikimą;
2) pranešti kitiems asmenims, paskelbti pranešimą ar kitai institucijai pateikti dokumentą arba jį užregistruoti prieš atliekant turto ir teisių perleidimą, išskyrus šio įstatymo 82 straipsnyje nurodytą atvejį ir valstybės pagalbą reglamentuojančiuose teisės aktuose nustatytus pranešimo reikalavimus;
3) jokie kiti teisės aktuose ar sutartyse nustatyti apribojimai arba reikalavimai gauti sutikimą, susiję su konkrečių finansinių priemonių, teisių, turto ar įsipareigojimų perleidimu.
>>> 12. Priežiūros institucijos sprendimas dėl turto ir teisių perleidimo gali būti skundžiamas Lietuvos banko įstatymo [[43^5 straipsnyje]] nustatyta tvarka. Finansinio tvarumo įstatymo 101 straipsnio 3–7 dalių nuostatos priežiūros institucijos sprendimo dėl turto ir teisių perleidimo apskundimui taikomos mutatis mutandis. Šiame skirsnyje nustatyta tvarka priimti tarpiniai sprendimai ar atlikti veiksmai (neveikimas) neskundžiami.
13. Rengiant, planuojant ir taikant turto ir teisių perleidimą, priežiūros, pertvarkymo institucijos ir už makroprudencinės politikos įgyvendinimą atsakinga institucija, Finansų ministerija, Vyriausybės paskirtas juridinis asmuo, įgyvendinantis valstybės politiką indėlių ir įsipareigojimų investuotojams draudimo srityje, laikinasis administratorius ir Finansinio tvarumo įstatymo nustatyta tvarka paskirtas specialusis valdytojas, jei jie buvo paskirti, ir kredito unija bendradarbiauja tarpusavyje, o kredito unijų vadovai teikia visą reikalingą pagalbą, kad būtų pasiekti šio straipsnio 2 dalies 2 punkte nurodyti turto ir teisių perleidimo tikslai.

Cited law (Lietuvos Respublikos Lietuvos banko įstatymas): there is no heading „43^5 straipsnis“ in the law today.
Straipsnio „43^5 straipsnis“ antraštės puslapyje NĖRA. Gretimi rasti straipsniai: 42, 42^1, 43, 43^1, 43^2, 43^3, 43^4, 43^6, 43^7, 43^8, 44 (iš viso antraščių: 78).

OLDER EDITION (2024-01-01) of the cited article:
43^5 straipsnis. Lietuvos banko sprendimų, veiksmų (neveikimo) apskundimas
1. Šiame skirsnyje nurodytus Lietuvos banko sprendimus, veiksmus (neveikimą) asmenys, kurių teisės arba pagal įstatymus saugomi interesai pažeisti, turi teisę skųsti teismui Lietuvos Respublikos administracinių bylų teisenos įstatymo nustatyta tvarka.
2. Skundo padavimas teismui iki jo išnagrinėjimo nesustabdo skundžiamo sprendimo galiojimo ir sprendimo, išskyrus sprendimą skirti įstatymuose nustatytas baudas, ar veiksmo vykdymo.

Cited law (where the old text stands now), 43^6 straipsnis today:
43^6 straipsnis. Lietuvos banko sprendimų, veiksmų (neveikimo) apskundimas
1. Šiame skirsnyje nurodytus Lietuvos banko sprendimus, veiksmus (neveikimą), išskyrus šio įstatymo 43^4 straipsnyje nurodytą Lietuvos banko sprendimą atsisakyti pradėti administracinio susitarimo sudarymo procesą ar sudaryti administracinį susitarimą, taip pat sudarytą administracinį susitarimą asmenys, kurių teisės arba pagal įstatymus saugomi interesai pažeisti, turi teisę skųsti teismui Lietuvos Respublikos administracinių bylų teisenos įstatymo nustatyta tvarka.
2. Skundo padavimas teismui iki jo išnagrinėjimo nesustabdo skundžiamo sprendimo galiojimo ir sprendimo, išskyrus sprendimą skirti įstatymuose nustatytas baudas, ar veiksmo vykdymo.

OLDER EDITION (2024-01-01) of the citing provision (78 str. 12 d.):
12. Priežiūros institucijos sprendimas dėl turto ir teisių perleidimo gali būti skundžiamas Lietuvos banko įstatymo 43^5 straipsnyje nustatyta tvarka. Finansinio tvarumo įstatymo 101 straipsnio 3–7 dalių nuostatos priežiūros institucijos sprendimo dėl turto ir teisių perleidimo apskundimui taikomos mutatis mutandis. Šiame skirsnyje nustatyta tvarka priimti tarpiniai sprendimai ar atlikti veiksmai (neveikimas) neskundžiami.

### 0c5206aa313a
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „43^5 straipsnyje“ veda į  Lietuvos banko įstatymas 43^5 str., bet tekstas, kuris ten buvo 2024-01-01 redakcijoje, dabar yra 43^6 str.
Reference: „43^5 straipsnyje“ at 78 str. 12 d.

---

## Lietuvos bankas 2016-06-20 nutarimas Nr. 03-82: Dėl Asmenų, dėl kurių yra pateikti prašymai neleisti jiems sudaryti vartojimo kredito sutarčių, sąrašo informaci
Citing article, whole:
>>> 15.1.8. į Sąrašą įrašyto arba iš jo išbraukto fizinio asmens asmens kodas (arba kita šiam asmeniui suteikta unikali simbolių se

### xe3e9c796332
Tool says: the same word twice.
Details: pasikartojantis žodis ar neįmanoma data | word: asmens

---

## Lietuvos Respublikos administracinių nusižengimų kodeksas
Citing article, whole:
134 straipsnis. Žaidimų žaidimo automatais organizavimo tvarkos, loterijų organizavimo tvarkos arba loterijos taisyklių, azartinių lošimų organizavimo tvarkos arba lošimo reglamento pažeidimas
1. Žaidimų žaidimo automatais organizavimo tvarkos pažeidimas
užtraukia baudą nuo vieno šimto iki dviejų šimtų penkiasdešimt eurų.
2. Loterijos bilietų pardavimas prekybos vietose arba laimėjimų už šiose vietose įsigytus bilietus išmokėjimas jaunesniems kaip 18 metų asmenims
užtraukia baudą nuo trisdešimt iki vieno šimto dvidešimt eurų.
3. Šio straipsnio 2 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą nuo vieno šimto dvidešimt iki keturių šimtų keturiasdešimt eurų.
4. Interneto ar telefono ryšiu platinamų loterijos bilietų pardavimas arba laimėjimų už tokiu ryšiu įsigytus bilietus išmokėjimas jaunesniems kaip 18 metų asmenims
užtraukia baudą nuo devynių šimtų iki vieno tūkstančio keturių šimtų eurų.
>>> 5. Šio straipsnio [[4 dalyje]] numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą nuo vieno tūkstančio keturių šimtų iki trijų tūkstančių eurų.
6. Loterijų organizavimo tvarkos arba loterijos taisyklių pažeidimas, išskyrus šio straipsnio 2, 3, 4, 5 dalyse nurodytus pažeidimus,
užtraukia baudą nuo devynių šimtų iki vieno tūkstančio keturių šimtų eurų.
7. Šio straipsnio 6 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą nuo vieno tūkstančio keturių šimtų iki trijų tūkstančių eurų.
8. Azartinių lošimų organizavimo tvarkos arba lošimo reglamento pažeidimas
užtraukia baudą nuo vieno tūkstančio penkių šimtų iki keturių tūkstančių trijų šimtų eurų.
9. Šio straipsnio 8 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą nuo keturių tūkstančių dviejų šimtų iki šešių tūkstančių eurų.
10. Už šio straipsnio 6, 7, 8, 9 dalyse numatytus administracinius nusižengimus privaloma skirti daikto, kuris buvo administracinio nusižengimo padarymo įrankis arba dalykas, ir administracinio nusižengimo padarymu gautų pajamų konfiskavimą.
TAR pastaba. 134 straipsnio nuostatos dėl atsakomybės už laimėjimų išmokėjimą jaunesniems negu 18 metų, bet vyresniems negu 16 metų amžiaus asmenims netaikomos, jeigu laimėjimai pagal iki šio įstatymo įsigaliojimo dienos įsigytus loterijos bilietus jaunesniems negu 18 metų, bet vyresniems negu 16 metų amžiaus asmenims išmokami iki 2023 m. sausio 31 d.

Cited place: in the same article, shown above.

OLDER EDITION (2022-11-01) of the cited article:
134 straipsnis. Žaidimų žaidimo automatais organizavimo tvarkos, loterijų organizavimo tvarkos arba loterijos taisyklių, azartinių lošimų organizavimo tvarkos arba lošimo reglamento pažeidimas
1. Žaidimų žaidimo automatais organizavimo tvarkos pažeidimas užtraukia baudą nuo vieno šimto iki dviejų šimtų penkiasdešimt eurų.
2. Loterijų organizavimo tvarkos arba loterijos taisyklių pažeidimas užtraukia baudą nuo devynių šimtų iki vieno tūkstančio keturių šimtų eurų.
3. Šio straipsnio 2 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai, užtraukia baudą nuo vieno tūkstančio keturių šimtų iki trijų tūkstančių eurų.
4. Azartinių lošimų organizavimo tvarkos arba lošimo reglamento pažeidimas užtraukia baudą nuo vieno tūkstančio penkių šimtų iki keturių tūkstančių trijų šimtų eurų.
5. Šio straipsnio 4 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai, užtraukia baudą nuo keturių tūkstančių dviejų šimtų iki šešių tūkstančių eurų.
6. Už šio straipsnio 2, 3, 4, 5 dalyse numatytus administracinius nusižengimus privaloma skirti daikto, kuris buvo administracinio nusižengimo padarymo įrankis arba dalykas, ir administracinio nusižengimo padarymu gautų pajamų konfiskavimą.

OLDER EDITION (2022-11-01) of the citing provision (134 str. 5 d.):
5. Šio straipsnio 4 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai, užtraukia baudą nuo keturių tūkstančių dviejų šimtų iki šešių tūkstančių eurų.

### 82bf277b6c08
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „4 dalyje“ veda į  administracinių nusižengimų kodekso patvirtinimo, įsigalioj 134 str. 4 d., bet tekstas, kuris ten buvo 2022-11-01 redakcijoje, dabar yra 134 str. 8 d.
Reference: „4 dalyje“ at 134 str. 5 d.

---

## Lietuvos Respublikos reklamos įstatymas
Citing article, whole:
27 straipsnis. Priežiūros institucijos nutarimų ir jos įgaliotų pareigūnų sprendimų apskundimas
>>> 1. Reklaminės veiklos subjektas, dėl kurio veiksmų (neveikimo) buvo priimtas nutarimas, pareiškėjas, nesutinkantys su priežiūros institucijos nutarimu, priimtu pagal šio įstatymo 21 straipsnio 1 dalies 4 punktą ar 25 straipsnio 17 dalį, arba pareiškėjas, nesutinkantis su priežiūros institucijos nutarimu arba jos įgalioto pareigūno sprendimu, priimtu pagal šio įstatymo [[25 straipsnio 5, 6 ir 7 dalis]], turi teisę per 30 kalendorinių dienų nuo nutarimo ar sprendimo priėmimo dienos apskųsti jį teismui Lietuvos Respublikos administracinių bylų teisenos įstatymo nustatyta tvarka.
2. Kreipimasis į teismą nesustabdo nutarimo vykdymo, jeigu teismas nenustato kitaip.

Cited law (Lietuvos Respublikos reklamos įstatymas), 25 straipsnis today:
25 straipsnis. Šiame įstatyme nustatytų reikalavimų pažeidimų nagrinėjimo tvarka
1. Šiame įstatyme nustatytų reikalavimų pažeidimai nagrinėjami šiame straipsnyje ir priežiūros institucijų patvirtintuose teisės aktuose nustatyta tvarka.
2. Teisę reikalauti, kad būtų pradėtas šiame įstatyme nustatytų reikalavimų pažeidimų nagrinėjimas, turi asmenys, kurių interesai yra pažeisti, valstybės ir savivaldybės  […]
3. Priežiūros institucija turi teisę pradėti nagrinėti šiame įstatyme nustatytų reikalavimų pažeidimus savo iniciatyva, priimdama motyvuotą nutarimą. Tokiu atveju mutatis […]
4. Pranešimas (skundas) dėl šiame įstatyme nustatytų reikalavimų pažeidimo turi būti pateiktas raštu. Pranešime (skunde) turi būti nurodyta:
1) pareiškėjo vardas, pavardė, adresas (jeigu kreipiasi fizinis asmuo) arba pavadinimas, kodas, buveinės adresas (jeigu kreipiasi juridinis asmuo) ir duomenys ryšiui pala […]
2) pareiškėjui žinomos šiame įstatyme nustatytų reikalavimų pažeidimo faktinės aplinkybės, prie pranešimo (skundo) turi būti pridėti tai patvirtinantys įrodymai.
5. Pradėti pranešimo (skundo) nagrinėjimo procedūrą atsisakoma motyvuotu priežiūros institucijos nutarimu arba motyvuotu jos įgalioto pareigūno sprendimu, jeigu:
1) pranešime (skunde) nurodyto šiame įstatyme nustatytų reikalavimų pažeidimo nagrinėjimas nepriskirtas priežiūros institucijos kompetencijai. Tuo atveju Lietuvos Respubl […]
2) pranešime (skunde) nurodyti faktai jau buvo nagrinėti ir dėl jų teismas arba priežiūros institucija jau yra priėmę sprendimą;
3) nuo šiame įstatyme nustatytų reikalavimų pažeidimo dienos, o esant trunkamam teisės pažeidimui arba kai reklamos davėjas reklamoje nurodo įsipareigojimus tam tikram la […]
4) pranešimas (skundas) neatitinka jam keliamų reikalavimų ir pareiškėjas per priežiūros institucijos nustatytą ne trumpesnį kaip 5 darbo dienų terminą pranešimo (skundo) […]
5) nėra faktinių duomenų, kurie leistų pagrįstai įtarti, kad šis įstatymas buvo pažeistas;
6) pranešime (skunde) nurodyti faktai yra mažareikšmiai.
6. Motyvuotu priežiūros institucijos nutarimu arba motyvuotu jos įgalioto pareigūno sprendimu taip pat gali būti atsisakoma pradėti pranešimo (skundo) nagrinėjimo procedū […]
7. Neteko galios 2019-05-01.
8. Motyvuotas priežiūros institucijos nutarimas pradėti pranešimo (skundo) nagrinėjimo procedūrą, motyvuotas priežiūros institucijos nutarimas arba motyvuotas priežiūros  […]
9. Priežiūros institucijai priėmus nutarimą pradėti pranešimo (skundo) nagrinėjimo procedūrą, jos įgalioti pareigūnai priežiūros institucijos nustatyta tvarka atlieka tyr […]
10. Pranešimo (skundo) nagrinėjimo procedūros metu dalyvauja reklaminės veiklos subjektas, dėl kurio veiksmų (neveikimo) ši procedūra pradėta, pareiškėjas ir priežiūros i […]
11. Pranešimo (skundo) nagrinėjimo procedūros dalyviams atstovauti gali jų atstovai pagal įstatymą arba pavedimą.
12. Priežiūros institucija, pradėjusi pranešimo (skundo) nagrinėjimo procedūrą, raštu kreipiasi į reklaminės veiklos subjektą, dėl kurio veiksmų (neveikimo) ši procedūra  […]
13. Pranešimo (skundo) nagrinėjimo procedūros dalyviai pranešimo (skundo) nagrinėjimo metu turi teisę duoti paaiškinimus žodžiu ar raštu, pateikti papildomą informaciją i […]
14. Pranešimo (skundo) nagrinėjimo procedūros dalyviams ne vėliau kaip prieš 14 darbo dienų iki pranešimo (skundo) nagrinėjimo priežiūros institucijoje dienos registruotu […]
15. Priežiūros institucija pranešimą (skundą) nagrinėja rašytine tvarka. Pranešimo (skundo) nagrinėjimo procedūros dalyviai turi teisę ne vėliau kaip prieš 14 kalendorini […]
16. Jeigu žodinio pranešimo (skundo) nagrinėjimo atveju pranešimo (skundo) procedūros dalyviai nedalyvauja nagrinėjant pranešimą (skundą), pranešimas (skundas) gali būti  […]
17. Priežiūros institucijai atlikus pranešimo (skundo) nagrinėjimo procedūrą, teisės aktų nustatyta tvarka įgaliotas kolegialus organas arba asmuo priima nutarimą skirti  […]
1) priežiūros institucijos pavadinimas;
2) nutarimo priėmimo data ir vieta;
3) nutarimą priėmusio kolegialaus organo (asmens) duomenys, posėdžio sekretorius, pranešimo (skundo) nagrinėjimo procedūros dalyviai;
4) reklaminės veiklos subjekto, dėl kurio veiksmų (neveikimo) buvo priimtas nutarimas, duomenys;
5) nustatytos šiame įstatyme nustatytų reikalavimų pažeidimo faktinės aplinkybės;
6) šiame įstatyme nustatytų reikalavimų pažeidimo faktą patvirtinantys įrodymai, kuriais grindžiamas nutarimas;
7) motyvai, pagrindžiantys baudos skyrimą ir baudos dydį;
8) šio įstatymo straipsnis, kuriame nustatyta atsakomybė už pažeidimą;
9) reklaminės veiklos subjekto, dėl kurio veiksmų (neveikimo) buvo priimtas nutarimas, paaiškinimai ir jų įvertinimas;
10) priimtas sprendimas;
11) nutarimo įvykdymo tvarka ir terminas;
12) nutarimo apskundimo terminai ir tvarka.
18. Priežiūros institucijų nutarimai per 3 darbo dienas nuo jų priėmimo dienos paskelbiami juos priėmusios priežiūros institucijos interneto svetainėje ir išsiunčiami asm […]
19. Šiame įstatyme nustatytų reikalavimų pažeidimai turi būti išnagrinėti ir šio straipsnio 17 dalyje nurodytas nutarimas turi būti priimtas ne vėliau kaip per šešis mėne […]

### e039ce41fb02
Tool says: the cited place of the same law has been repealed.
Details: „25 straipsnio 5, 6 ir 7 dalis“ → Lietuvos Respublikos reklamos įstatymas 25 str. 7 d.
Reference: „25 straipsnio 5, 6 ir 7 dalis“ at 27 str. 1 d.

---

## Lietuvos Respublikos bankų įstatymas
Citing article, long: the part in question whole, the rest shortened:
75^2 straipsnis. Privalomų nurodymų davimas ir laikinojo administratoriaus skyrimas finansinei grupei priklausančiam bankui
>>> 1. Priežiūros institucija, jeigu ji yra atsakinga už finansinės grupės jungtinę (konsoliduotą) priežiūrą, prieš taikydama bankui, kuris yra Europos Sąjungos patronuojančioji įmonė, šio Įstatymo [[67 straipsnio 3 dalyje]] arba 72 straipsnio 1 dalies 8 punkte nustatytas priemones, praneša apie tai Europos bankininkystės institucijai ir konsultuojasi su kitomis Europos Sąjungos valstybių narių priežiūros institucijomis priežiūros institucijų kolegijoje. Po pranešimo ir konsultacijų sprendimas dėl tokių priemonių taikymo priimamas atsižvelgus į tų priemonių poveikį grupės subjektams kitose Europos Sąjungos valstybėse narėse. Apie priimtą sprendimą priežiūros institucija praneša kitoms atitinkamoje priežiūros institucijų kolegijoje dalyvaujančioms kitų Europos Sąjungos valstybių narių priežiūros institucijoms ir Europos bankininkystės institucijai.
>>> 2. Priežiūros institucija prieš taikydama bankui, kuris yra Europos Sąjungos patronuojančiosios įmonės patronuojamoji įmonė, šio Įstatymo [[67 straipsnio 3 dalyje]] arba 72 straipsnio 1 dalies 8 punkte nustatytas priemones, praneša apie tai Europos bankininkystės institucijai ir konsultuojasi su už finansinės grupės jungtinę (konsoliduotą) priežiūrą atsakinga priežiūros institucija. Jeigu už finansinės grupės jungtinę (konsoliduotą) priežiūrą atsakinga priežiūros institucija per 3 dienas nuo priežiūros institucijos kreipimosi dienos pateikia priežiūros institucijai savo vertinimą, priežiūros institucija, deramai atsižvelgusi į tokį vertinimą, priima sprendimą. Apie priimtą sprendimą priežiūros institucija praneša už finansinės grupės jungtinę (konsoliduotą) priežiūrą atsakingai priežiūros institucijai, atitinkamoje priežiūros institucijų kolegijoje dalyvaujančioms kitų Europos Sąjungos valstybių narių priežiūros institucijoms ir Europos bankininkystės institucijai.
>>> 3. Jeigu priežiūros institucija yra atsakinga už finansinės grupės jungtinę (konsoliduotą) priežiūrą ir iš kitos Europos Sąjungos valstybės narės priežiūros institucijos gauna pranešimą apie ketinimą finansinei grupei priklausančiam subjektui paskirti laikinąjį administratorių ar taikyti šio Įstatymo [[67 straipsnio 3 dalyje]] nustatytoms priemonėms analogiškas tos valstybės teisės aktuose numatytas priemones, ji turi teisę įvertinti tikėtiną tokių priemonių taikymo poveikį tokiam subjektui, finansinei grupei ar grupės subjektams Lietuvoje ir kitose Europos Sąjungos valstybėse narėse ir per 3 dienas tokio įvertinimo rezultatus pateikti pranešimą pateikusiai kitos Europos Sąjungos valstybės narės priežiūros institucijai.
>>> 4. Kai priežiūros institucija bankui, kuris yra Europos Sąjungos patronuojančioji įmonė arba Europos Sąjungos patronuojančiosios įmonės patronuojamoji įmonė, ketina taikyti šio Įstatymo [[67 straipsnio 3 dalyje]] arba 72 straipsnio 1 dalies 8 punkte nustatytas priemones ir nors viena kita Europos Sąjungos valstybės narės priežiūros institucija ketina paskirti laikinąjį administratorių ar taikyti šio Įstatymo 67 straipsnio 3 dalyje nustatytoms priemonėms analogiškas tos valstybės teisės aktuose numatytas priemones dar nors vienam tai pačiai grupei priklausančiam subjektui, priežiūros institucija su kitomis atitinkamomis Europos Sąjungos valstybės narės priežiūros institucijomis įvertina, ar nebūtų tikslingiau paskirti tą patį laikinąjį administratorių visiems atitinkamiems subjektams arba koordinuoti bet kurios iš šio Įstatymo 67 straipsnio 3 dalyje nustatytoms priemonėms analogiškos priemonės taikymą daugiau negu vienam finansinei grupei priklausančiam subjektui, kad būtų galima lengviau įgyvendinti sprendimus siekiant atkurti atitinkamo subjekto finansinę būklę. Vertinimo rezultatai įforminami priimant už grupės jungtinę (konsoliduotą) priežiūrą atsakingos priežiūros institucijos ir kitų atitinkamų priežiūros institucijų motyvuotą bendrą sprendimą. Jeigu per 5 dienas nuo šio straipsnio 1 ar 2 dalyse nurodyto pranešimo pateikimo ar gavimo dienos bendras sprendimas nepriimamas, priežiūros institucija turi teisę priimti individualų sprendimą dėl šio Įstatymo 67 straipsnio 3 dalyje arba 72 straipsnio 1 dalies 8 punkte nustatytų priemonių taikymo bankui. Priežiūros institucija gali kreiptis į Europos bankininkystės instituciją, kad ji padėtų priežiūros institucijoms susitarti pagal Reglamento (ES) Nr. 1093/2010 31 straipsnio nuostatas.
>>> 5. Jeigu priežiūros institucijai pranešama apie kitos Europos Sąjungos valstybės narės priežiūros institucijos sprendimą taikyti šio Įstatymo [[67 straipsnio 3 dalyje]] nustatytoms priemonėms analogiškas tos valstybės teisės aktuose numatytas priemones Europos Sąjungos patronuojančiajai įmonei arba Europos Sąjungos patronuojančiosios įmonės patronuojamajai įmonei ir priežiūros institucija nesutinka su tokiu sprendimu, arba, jeigu, kaip numatyta šio straipsnio 4 dalyje, nepriimamas bendras sprendimas, priežiūros institucija gali kreiptis į Europos bankininkystės instituciją, kad ji padėtų priežiūros institucijoms susitarti pagal Reglamento (ES) Nr. 1093/2010 19 straipsnio 3 dalies nuostatas. Tačiau toks kreipimasis galimas tik tada, jeigu ketinama taikyti vieną ar daugiau šio Įstatymo 67 straipsnio 3 dalies 1, 3 ar 5 punktuose nustatytoms priemonėms alternatyvias priemones, nustatytas atitinkamos Europos Sąjungos valstybės narės teisės aktuose.
>>> 6. Jeigu priežiūros institucija pagal šio straipsnio 5 dalies nuostatas kreipiasi į Europos bankininkystės instituciją arba dėl priežiūros institucijos sprendimo taikyti atitinkamas šio Įstatymo [[67 straipsnio 3 dalyje]] nustatytas priemones į Europos bankininkystės instituciją kreipiasi kitos Europos Sąjungos valstybės narės priežiūros institucija ir dar nėra pasibaigęs 3 dienų priežiūros institucijų konsultavimosi laikotarpis arba nėra priimtas bendras sprendimas ir nėra pasibaigęs 5 dienų laikotarpis jam priimti, priežiūros institucija nepriima savo sprendimo iki tol, kol sprendimo pagal Reglamento (ES) Nr. 1093/2010 19 straipsnio 3 dalį nepriima Europos bankininkystės institucija. Europos bankininkystės institucijai per 3 dienas priėmus sprendimą, priežiūros institucija privalo juo vadovautis.
7. Jeigu baigėsi šio straipsnio 4 dalyje nustatytas 5 dienų terminas arba buvo priimtas bendras sprendimas, priežiūros institucija negali kreiptis į Europos bankininkystė […]
8. Šiame straipsnyje nurodyti priežiūros institucijos sprendimai turi būti motyvuoti. Juos priimant turi būti atsižvelgiama į pareikštas kitų Europos Sąjungos valstybių n […]

Cited law (Lietuvos Respublikos bankų įstatymas), 67 straipsnis today:
67 straipsnis. Priežiūros institucijos pareigos ir teisės
1. Priežiūros institucija turi teisę:
1) jeigu banko organų priimti sprendimai kelia pavojų banko veiklos stabilumui ir patikimumui, kreiptis į teismą, kad jie, kai yra įstatymuose nustatyti pagrindai, būtų p […]
2) sudaryti sutartis su audito įmonėmis arba auditoriais, turto vertintojais ar kitais tinkamą kvalifikaciją turinčiais asmenimis dėl banko patikrinimo, kad būtų nustatyt […]
3) reikalauti, kad būtų pakeista banko finansinių ataskaitų rinkinius tikrinanti audito įmonė arba auditorius, jeigu audito įmonė ar auditorius neatitinka (nevykdo) įstat […]
4) paskirti nuolatinį priežiūros institucijos atstovą banko veiklai prižiūrėti. Nuolatinis priežiūros institucijos atstovas mutatis mutandis turi teises, nustatytas priež […]
2. Priežiūros institucija Lietuvos banko įstatymo nustatyta tvarka duoda bankui šiuos privalomus nurodymus:
1) per priežiūros institucijos nustatytą terminą pašalinti teisės aktų pažeidimus ar banko veiklos trūkumus;
2) turėti kapitalą, kuris viršytų šiame Įstatyme ir Reglamente (ES) Nr. 575/2013 nustatytus kapitalo reikalavimus, ir (arba) sudaryti tinkamus kapitalo rezervus;
3) pagerinti vidaus kontrolės ir (arba) rizikos valdymo procesus;
4) tinkamai įvertinti paskolų vertės sumažėjimą ir suformuoti papildomus specialiuosius atidėjinius ar pagerinti turto valdymo tvarką;
5) nevykdyti tam tikros veiklos, be kita ko, susijusios su indėlių priėmimo ir kitomis operacijomis, nesudaryti tam tikrų sandorių arba sumažinti apimtį tokios veiklos ar […]
6) sumažinti su banko veikla, produktais ir sistemomis, įskaitant tretiesiems asmenims perduotą veiklą, susijusias rizikas;
7) sumažinti kintamąją atlygio dalį kaip procentinę grynųjų pajamų dalį, mokamą banko vadovams ir darbuotojams, jeigu tai nesuderinama su patikimos kapitalo bazės išlaiky […]
8) naudoti banko grynąjį pelną nuosavam kapitalui stiprinti;
9) apriboti arba nutraukti dividendų mokėjimą banko akcininkams arba palūkanų mokėjimą banko išleistų ne nuosavybės vertybinių popierių, kurie įtraukiami į banko kapitalą […]
10) priežiūros institucijai pateikti papildomą informaciją arba teikti dažniau, negu nustatyta teisės aktuose, informaciją, reikalingą priežiūros funkcijoms atlikti;
11) vykdyti specialius likvidumo reikalavimus;
12) viešai atskleisti papildomą informaciją;
13) per priežiūros institucijos nustatytą terminą atlikti banko tarpinių finansinių ataskaitų rinkinio auditą;
14) parengti ir įgyvendinti per priežiūros institucijos nustatytą terminą jai priimtiną banko veiklos pakeitimo ar (ir) nustatytų pažeidimų ir (arba) trūkumų pašalinimo p […]
15) sušaukti banko visuotinį akcininkų susirinkimą arba banko stebėtojų tarybos ar valdybos posėdį ir jame svarstyti priežiūros institucijos pasiūlytus klausimus. Jeigu b […]
16) banko vadovams atvykti į priežiūros instituciją ir duoti paaiškinimus. Priežiūros institucija apie nurodymą banko vadovams atvykti į priežiūros instituciją turi teisę […]
17) atkurti iki teisės aktų pažeidimo buvusią padėtį;
18) sustabdyti vienos ar kelių finansinių paslaugų teikimą;
19) sustabdyti arba nutraukti mažmeninių ir draudimo principu pagrįstų investicinių produktų paketo platinimą arba prekybą juo;
20) nutraukti Reglamente (ES) Nr. 1286/2014 nustatytų reikalavimų neatitinkančio pagrindinės informacijos investuotojams dokumento viešą skelbimą bei teikimą investuotoja […]
21) vykdyti papildomus reikalavimus dėl banko veiklos rizikos ribojimo arba atlikti kitus veiksmus ar neatlikti tam tikrų veiksmų, kad būtų pašalinti teisės aktų pažeidim […]
22) pateikti priežiūros reikalavimų laikymosi atkūrimo planą, parengtą pagal šio Įstatymo ir Reglamento (ES) Nr. 575/2013 reikalavimus, ir nustatyti galutinį šio plano įg […]
23) reikalauti, kad bankas sumažintų riziką, kylančią trumpuoju, vidutinės trukmės ir ilguoju laikotarpiais dėl aplinkosaugos, socialinės ir valdymo rizikos veiksnių, įsk […]
24) reikalauti, kad bankas atliktų testavimą nepalankiausiomis sąlygomis arba atsparumo rizikai vertinimo scenarijų analizę, kaip jie apibrėžiami 2018 m. liepos 19 d. Eur […]
25) reikalauti, kad tais atvejais, kai dėl pozicijų pagrindinės sandorio šalies atžvilgiu kyla pernelyg didelė koncentracijos rizika, bankas sumažintų pozicijas tos pagri […]
3. Šio straipsnio 2 dalyje nustatyti privalomi nurodymai gali būti duodami, kai yra bent vienas iš šių pagrindų:
1) priežiūros institucija nustato teisės aktų, kurių laikymosi priežiūra priskirta jos kompetencijai, pažeidimų arba banko veiklos trūkumų;
2) priežiūros institucija turi įrodymų, kad per ateinančius 12 mėnesių teisės aktai, kurių laikymosi priežiūra priskirta jos kompetencijai, gali būti pažeisti;
3) kyla grėsmė banko veiklos stabilumui ir patikimumui arba visuomenės ir (ar) banko klientų interesams.
4. Priežiūros institucija, nustačiusi, kad bankas pažeidžia šio Įstatymo, Reglamento (ES) Nr. 575/2013, 2014 m. gegužės 15 d. Europos Parlamento ir Tarybos reglamento (ES […]
1) įgyvendinti vieną ar daugiau gaivinimo plane, parengtame pagal Finansinio tvarumo įstatymo 4–11 straipsnių nuostatas, nustatytų procedūrų ar priemonių arba atnaujinti  […]
2) nušalinti arba pakeisti vieną ar daugiau banko stebėtojų tarybos narių, banko valdybos narių, banko administracijos vadovų ar asmenų, priklausančių banko vyresniajai v […]
3) vadovaujantis gaivinimo planu, parengti derybų dėl skolos restruktūrizavimo su kai kuriais ar visais savo kreditoriais planą;
4) pakeisti banko verslo strategiją;
5) pakeisti banko teisinę ir organizacinę ar veiklos struktūrą.
5. Šio straipsnio 2 dalyje nustatyti nurodymai gali būti duodami kartu taikant ir poveikio priemones. Šio straipsnio 4 dalyje nustatyti nurodymai gali būti duodami kartu  […]
6. Bankas privalo įvykdyti šio straipsnio 2 ir 4 dalyse nustatytus privalomus nurodymus priežiūros institucijos nustatytais terminais ir nedelsdamas, ne vėliau kaip kitą  […]
7. Pagal šio straipsnio 2 dalies 2 ir 11 punktus nustatant tinkamą individualaus kapitalo reikalavimo dydį ar tinkamus kapitalo rezervų dydžius, taip pat specialius likvi […]
8. Šio straipsnio 2 dalies 10 punkte nustatytas privalomas nurodymas gali būti duodamas, jeigu bankas tos pačios prašomos informacijos priežiūros institucijai nėra pateik […]
9. Priežiūros institucija, nustačiusi, kad bankas atitinka šio straipsnio 4 dalyje nurodytas sąlygas, nedelsdama apie tai turi pranešti finansų sektoriaus subjektų pertva […]
10. Priežiūros institucija nuomonę dėl indėlių draudžiamojo įvykio, kaip jis apibrėžtas Indėlių ir įsipareigojimų investuotojams draudimo įstatyme, patvirtinimo raštu pat […]
11. Priežiūros institucijos nustatyta tvarka jos tarnautojai turi teisę dalyvauti banko organų ir banko komitetų darbe – dalyvauti susirinkimuose ar posėdžiuose stebėtojų […]
12. Priežiūros institucija savo nustatyta tvarka ir vadovaudamasi asmens duomenų apsaugą reglamentuojančiais teisės aktais turi teisę kaupti ir kitaip tvarkyti duomenis a […]
13. Jeigu pagal šį Įstatymą pritaikomos banko veiklą ribojančios priemonės arba iškeliama banko likvidavimo byla, kaip jos suprantamos pagal Finansinio tvarumo įstatymo 1 […]
14. Šiame straipsnyje nustatytas teises priežiūros institucija turi ir dėl šio Įstatymo nustatyta tvarka išduotą licenciją turinčio užsienio banko filialo.
15. Priežiūros institucija, spręsdama dėl privalomų nurodymų davimo pagal šio straipsnio 4 dalį, taip pat turi vadovautis taikytinais Europos Sąjungos teisės aktais.
16. Priežiūros institucija pertvarkymo instituciją informuoja apie pagal šio straipsnio 2 dalies 2 punkte nustatytus papildomo kapitalo reikalavimo dydžius.

OLDER EDITION (2015-12-03) of the cited article:
67 straipsnis. Priežiūros institucijos pareigos ir teisės
1. Be kitų šiame Įstatyme ir kituose teisės aktuose nustatytų pareigų ir teisių, priežiūros institucija turi teisę:
1) duoti bankui šio straipsnio 2 ir 3 dalyse nustatytus privalomus nurodymus, o bankas privalo juos įvykdyti per priežiūros institucijos nustatytą terminą ir nedelsdamas  […]
2) jeigu banko organų priimti sprendimai kelia pavojų banko veiklos stabilumui ir patikimumui, įstatymų nustatyta tvarka kreiptis į teismą, kad jie, jeigu yra įstatymų nu […]
3) sudaryti sutartis su audito įmonėmis, turto vertintojais ar kitais tinkamą kvalifikaciją turinčiais asmenimis dėl banko patikrinimo, kad būtų nustatyta banko turto ver […]
4) reikalauti, kad būtų pakeista banko finansinių ataskaitų rinkinių auditą atliekanti audito įmonė, jeigu ji ar auditorius neatitinka (nevykdo) įstatymų nustatytų reikal […]
5) pagal šio Įstatymo 68^1 straipsnį reikalauti pateikti priežiūros funkcijai vykdyti reikalingą informaciją ir atlikti priežiūros funkcijai vykdyti reikalingus tyrimus,  […]
6) paskirti nuolatinį priežiūros institucijos atstovą banko veiklai prižiūrėti. Nuolatinis priežiūros institucijos atstovas mutatis mutandis turi teises, numatytas šio Įs […]
2. Priežiūros institucija, nustačiusi teisės aktų pažeidimus ar banko veiklos trūkumus arba turėdama duomenų, kad per ateinančius 12 mėnesių teisės aktai gali būti pažeis […]
1) per priežiūros institucijos nustatytą terminą pašalinti teisės aktų pažeidimus ar banko veiklos trūkumus;
2) turėti kapitalą, kuris viršytų šiame Įstatyme ir Reglamente (ES) Nr. 575/2013 nustatytus kapitalo reikalavimus, ir (arba) sudaryti tinkamus kapitalo rezervus;
3) pagerinti vidaus kontrolės ir (arba) rizikos valdymo procesus;
4) tinkamai įvertinti paskolų vertės sumažėjimą ir suformuoti papildomus specialiuosius atidėjinius ar pagerinti turto valdymo tvarką;
5) nevykdyti tam tikros veiklos, nesudaryti tam tikrų sandorių arba sumažinti tokios veiklos arba sandorių apimtį, įskaitant sandorius dėl banko veiklą papildančių paslau […]
6) sumažinti su banko veikla, produktais ir sistemomis susijusią riziką;
7) sumažinti kintamąją atlygio dalį, mokamą banko vadovams ir darbuotojams, jeigu tai nesuderinama su patikimos kapitalo bazės išlaikymu;
8) naudoti banko grynąjį pelną nuosavam kapitalui stiprinti;
9) apriboti arba nutraukti dividendų mokėjimą banko akcininkams arba palūkanų mokėjimą banko išleistų ne nuosavybės vertybinių popierių, kurie įtraukiami į banko kapitalą […]
10) priežiūros institucijai pateikti papildomą arba teikti dažniau informaciją, reikalingą priežiūros funkcijoms vykdyti;
11) vykdyti specialius likvidumo reikalavimus;
12) viešai atskleisti papildomą informaciją;
13) per priežiūros institucijos nustatytą terminą atlikti banko tarpinių finansinių ataskaitų rinkinio auditą;
14) parengti ir įgyvendinti per priežiūros institucijos nustatytą terminą jai priimtiną banko veiklos pakeitimo ar (ir) nustatytų pažeidimų ir (arba) trūkumų pašalinimo p […]
15) sušaukti banko visuotinį akcininkų susirinkimą arba banko stebėtojų tarybos ar valdybos posėdį ir jame svarstyti priežiūros institucijos pasiūlytus klausimus. Jeigu b […]
16) banko vadovams atvykti į priežiūros instituciją ir duoti paaiškinimus. Priežiūros institucija apie nurodymą banko vadovams atvykti į priežiūros instituciją turi teisę […]
17) vykdyti papildomus reikalavimus dėl banko veiklos rizikos ribojimo arba atlikti kitus veiksmus ar neatlikti tam tikrų veiksmų, kad būtų pašalinti teisės aktų pažeidim […]
3. Priežiūros institucija, nustačiusi, kad bankas pažeidžia šio įstatymo, Reglamento (ES) Nr. 575/2013, 2014 m. gegužės 15 d. Europos Parlamento ir Tarybos reglamento (ES) Nr. 600/2014 dėl finansinių priemonių rinkų, kuriuo iš dalies keičiamas Reglamentas (ES) Nr. 648/2012 (OL 2014, L 173, p. 84), 3, 4, 5, 6, 7, 14, 15, 16, 17, 24, 25 ir 26 straipsnių reikalavimus, arba turėdama duomenų, kad artimiausiu metu dėl sparčiai blogėjančios finansinės būklės bankas juos pažeis, turi teisę bankui duoti šio straipsnio 2 dalies 14 ir 15 punktuose nustatytus ir šiuos privalomus nurodymus:
1) įgyvendinti vieną ar daugiau gaivinimo plane, parengtame pagal Finansinio tvarumo įstatymo 4–11 straipsnių nuostatas, nustatytų procedūrų ar priemonių arba atnaujinti gaivinimo planą, kai šioje dalyje nustatytų nurodymų taikymą paskatinusios aplinkybės skiriasi nuo galiojančiame gaivinimo plane nustatytų prielaidų, ir įgyvendinti vieną ar daugiau atnaujintame gaivinimo plane nustatytų procedūrų ar priemonių per priežiūros institucijos nustatytą laikotarpį, užtikrinant, kad būtų pašalintos šioje dalyje nustatytų priemonių taikymą paskatinusios aplinkybės;
2) nušalinti arba pakeisti vieną ar daugiau banko stebėtojų tarybos narių, banko valdybos narių, banko administracijos vadovų ar asmenų, priklausančių banko vyresniajai vadovybei, jeigu nustatyta, kad tas asmuo (asmenys) neatitinka šio Įstatymo 34 straipsnyje nustatytų reikalavimų;
3) vadovaujantis gaivinimo planu, parengti derybų dėl skolos restruktūrizavimo su kai kuriais ar visais savo kreditoriais planą;
4) pakeisti banko verslo strategiją;
5) pakeisti banko teisinę ir organizacinę ar veiklos struktūrą.
4. Šio straipsnio 2 dalyje nustatyti nurodymai gali būti duodami kartu taikant ir poveikio priemones. Šio straipsnio 3 dalyje nustatyti nurodymai gali būti duodami kartu  […]
5. Pagal šio straipsnio 2 dalį nustatant tinkamą individualaus kapitalo reikalavimo dydį ar tinkamus kapitalo rezervų dydžius, taip pat specialius likvidumo reikalavimus, […]
6. Priežiūros institucija, nustačiusi, kad bankas atitinka šio straipsnio 3 dalyje nurodytas sąlygas, nedelsdama apie tai turi pranešti finansų sektoriaus subjektų pertva […]
7. Priežiūros institucijos nustatyta tvarka priežiūros institucijos darbuotojai turi teisę dalyvauti banko organų ir banko komitetų darbe – dalyvauti susirinkimuose ar po […]
8. Priežiūros institucija savo nustatyta tvarka ir vadovaudamasi asmens duomenų apsaugą reglamentuojančiais teisės aktais turi teisę kaupti ir kitaip tvarkyti duomenis ap […]
9. Jeigu pagal šį Įstatymą pritaikomos banko veiklą ribojančios priemonės arba iškeliama banko likvidavimo byla, kaip jie suprantami pagal Finansinio tvarumo įstatymo 121 […]
10. Šiame straipsnyje nustatytas teises priežiūros institucija turi ir dėl šio Įstatymo nustatyta tvarka išduotą licenciją turinčio užsienio banko filialo.
11. Šiame Įstatyme nustatytomis teisėmis priežiūros institucija naudojasi:
1) tiesiogiai;
2) bendradarbiaudama su kitomis priežiūros institucijomis;
3) pasitelkdama kitus asmenis tam tikriems veiksmams atlikti;
4) pasitelkdama teisėsaugos institucijas.
12. Priežiūros institucija, spręsdama dėl privalomų nurodymų davimo pagal šio straipsnio 3 dalį, taip pat turi vadovautis taikytinais Europos Sąjungos teisės aktais.

OLDER EDITION (2015-12-03) of the citing provision (75^2 str. 1 d.):
1. Priežiūros institucija, jeigu ji yra atsakinga už finansinės grupės jungtinę (konsoliduotą) priežiūrą, prieš taikydama bankui, kuris yra Europos Sąjungos patronuojančioji įmonė, šio Įstatymo 67 straipsnio 3 dalyje arba 72 straipsnio 1 dalies 8 punkte nustatytas priemones, praneša apie tai Europos bankininkystės institucijai ir konsultuojasi su kitomis Europos Sąjungos valstybių narių priežiūros institucijomis priežiūros institucijų kolegijoje. Po pranešimo ir konsultacijų sprendimas dėl tokių priemonių taikymo priimamas atsižvelgus į tų priemonių poveikį grupės subjektams kitose Europos Sąjungos valstybėse narėse. Apie priimtą sprendimą priežiūros institucija praneša kitoms atitinkamoje priežiūros institucijų kolegijoje dalyvaujančioms kitų Europos Sąjungos valstybių narių priežiūros institucijoms ir Europos bankininkystės institucijai.

OLDER EDITION (2015-12-03) of the citing provision (75^2 str. 2 d.):
2. Priežiūros institucija prieš taikydama bankui, kuris yra Europos Sąjungos patronuojančiosios įmonės patronuojamoji įmonė, šio Įstatymo 67 straipsnio 3 dalyje arba 72 straipsnio 1 dalies 8 punkte nustatytas priemones, praneša apie tai Europos bankininkystės institucijai ir konsultuojasi su už finansinės grupės jungtinę (konsoliduotą) priežiūrą atsakinga priežiūros institucija. Jeigu už finansinės grupės jungtinę (konsoliduotą) priežiūrą atsakinga priežiūros institucija per 3 dienas nuo priežiūros institucijos kreipimosi dienos pateikia priežiūros institucijai savo vertinimą, priežiūros institucija, deramai atsižvelgusi į tokį vertinimą, priima sprendimą. Apie priimtą sprendimą priežiūros institucija praneša už finansinės grupės jungtinę (konsoliduotą) priežiūrą atsakingai priežiūros institucijai, atitinkamoje priežiūros institucijų kolegijoje dalyvaujančioms kitų Europos Sąjungos valstybių narių priežiūros institucijoms ir Europos bankininkystės institucijai.

OLDER EDITION (2015-12-03) of the citing provision (75^2 str. 3 d.):
3. Jeigu priežiūros institucija yra atsakinga už finansinės grupės jungtinę (konsoliduotą) priežiūrą ir iš kitos Europos Sąjungos valstybės narės priežiūros institucijos gauna pranešimą apie ketinimą finansinei grupei priklausančiam subjektui paskirti laikinąjį administratorių ar taikyti šio Įstatymo 67 straipsnio 3 dalyje nustatytoms priemonėms analogiškas tos valstybės teisės aktuose numatytas priemones, ji turi teisę įvertinti tikėtiną tokių priemonių taikymo poveikį tokiam subjektui, finansinei grupei ar grupės subjektams Lietuvoje ir kitose Europos Sąjungos valstybėse narėse ir per 3 dienas tokio įvertinimo rezultatus pateikti pranešimą pateikusiai kitos Europos Sąjungos valstybės narės priežiūros institucijai.

OLDER EDITION (2015-12-03) of the citing provision (75^2 str. 4 d.):
4. Kai priežiūros institucija bankui, kuris yra Europos Sąjungos patronuojančioji įmonė arba Europos Sąjungos patronuojančiosios įmonės patronuojamoji įmonė, ketina taikyti šio Įstatymo 67 straipsnio 3 dalyje arba 72 straipsnio 1 dalies 8 punkte nustatytas priemones ir nors viena kita Europos Sąjungos valstybės narės priežiūros institucija ketina paskirti laikinąjį administratorių ar taikyti šio Įstatymo 67 straipsnio 3 dalyje nustatytoms priemonėms analogiškas tos valstybės teisės aktuose numatytas priemones dar nors vienam tai pačiai grupei priklausančiam subjektui, priežiūros institucija su kitomis atitinkamomis Europos Sąjungos valstybės narės priežiūros institucijomis įvertina, ar nebūtų tikslingiau paskirti tą patį laikinąjį administratorių visiems atitinkamiems subjektams arba koordinuoti bet kurios iš šio Įstatymo 67 straipsnio 3 dalyje nustatytoms priemonėms analogiškos priemonės taikymą daugiau negu vienam finansinei grupei priklausančiam subjektui, kad būtų galima lengviau įgyvendinti sprendimus siekiant atkurti atitinkamo subjekto finansinę būklę. Vertinimo rezultatai įforminami priimant už grupės jungtinę (konsoliduotą) priežiūrą atsakingos priežiūros institucijos ir kitų atitinkamų priežiūros institucijų motyvuotą bendrą sprendimą. Jeigu per 5 dienas nuo šio straipsnio 1 ar 2 dalyse nurodyto pranešimo pateikimo ar gavimo dienos bendras sprendimas nepriimamas, priežiūros institucija turi teisę priimti individualų sprendimą dėl šio Įstatymo 67 straipsnio 3 dalyje arba 72 straipsnio 1 dalies 8 punkte nustatytų priemonių taikymo bankui. Priežiūros institucija gali kreiptis į Europos bankininkystės instituciją, kad ji padėtų priežiūros institucijoms susitarti pagal Reglamento (ES) Nr. 1093/2010 31 straipsnio nuostatas.

OLDER EDITION (2015-12-03) of the citing provision (75^2 str. 5 d.):
5. Jeigu priežiūros institucijai pranešama apie kitos Europos Sąjungos valstybės narės priežiūros institucijos sprendimą taikyti šio Įstatymo 67 straipsnio 3 dalyje nustatytoms priemonėms analogiškas tos valstybės teisės aktuose numatytas priemones Europos Sąjungos patronuojančiajai įmonei arba Europos Sąjungos patronuojančiosios įmonės patronuojamajai įmonei ir priežiūros institucija nesutinka su tokiu sprendimu, arba, jeigu, kaip numatyta šio straipsnio 4 dalyje, nepriimamas bendras sprendimas, priežiūros institucija gali kreiptis į Europos bankininkystės instituciją, kad ji padėtų priežiūros institucijoms susitarti pagal Reglamento (ES) Nr. 1093/2010 19 straipsnio 3 dalies nuostatas. Tačiau toks kreipimasis galimas tik tada, jeigu ketinama taikyti vieną ar daugiau šio Įstatymo 67 straipsnio 3 dalies 1, 3 ar 5 punktuose nustatytoms priemonėms alternatyvias priemones, nustatytas atitinkamos Europos Sąjungos valstybės narės teisės aktuose.

OLDER EDITION (2015-12-03) of the citing provision (75^2 str. 6 d.):
6. Jeigu priežiūros institucija pagal šio straipsnio 5 dalies nuostatas kreipiasi į Europos bankininkystės instituciją arba dėl priežiūros institucijos sprendimo taikyti atitinkamas šio Įstatymo 67 straipsnio 3 dalyje nustatytas priemones į Europos bankininkystės instituciją kreipiasi kitos Europos Sąjungos valstybės narės priežiūros institucija ir dar nėra pasibaigęs 3 dienų priežiūros institucijų konsultavimosi laikotarpis arba nėra priimtas bendras sprendimas ir nėra pasibaigęs 5 dienų laikotarpis jam priimti, priežiūros institucija nepriima savo sprendimo iki tol, kol sprendimo pagal Reglamento (ES) Nr. 1093/2010 19 straipsnio 3 dalį nepriima Europos bankininkystės institucija. Europos bankininkystės institucijai per 3 dienas priėmus sprendimą, priežiūros institucija privalo juo vadovautis.

### 3cee1c7cd2c3
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „67 straipsnio 3 dalyje“ veda į  bankų įstatymas 67 str. 3 d., bet tekstas, kuris ten buvo 2015-12-03 redakcijoje, dabar yra 67 str. 4 d.
Reference: „67 straipsnio 3 dalyje“ at 75^2 str. 1 d.

### 0cc46964ddd5
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „67 straipsnio 3 dalyje“ veda į  bankų įstatymas 67 str. 3 d., bet tekstas, kuris ten buvo 2015-12-03 redakcijoje, dabar yra 67 str. 4 d.
Reference: „67 straipsnio 3 dalyje“ at 75^2 str. 2 d.

### edbb05ce3196
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „67 straipsnio 3 dalyje“ veda į  bankų įstatymas 67 str. 3 d., bet tekstas, kuris ten buvo 2015-12-03 redakcijoje, dabar yra 67 str. 4 d.
Reference: „67 straipsnio 3 dalyje“ at 75^2 str. 3 d.

### 0bb8c37d2715
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „67 straipsnio 3 dalyje“ veda į  bankų įstatymas 67 str. 3 d., bet tekstas, kuris ten buvo 2015-12-03 redakcijoje, dabar yra 67 str. 4 d.
Reference: „67 straipsnio 3 dalyje“ at 75^2 str. 4 d.

### d241459d2bab
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „67 straipsnio 3 dalyje“ veda į  bankų įstatymas 67 str. 3 d., bet tekstas, kuris ten buvo 2015-12-03 redakcijoje, dabar yra 67 str. 4 d.
Reference: „67 straipsnio 3 dalyje“ at 75^2 str. 4 d.

### 9f1e99cc3aca
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „67 straipsnio 3 dalyje“ veda į  bankų įstatymas 67 str. 3 d., bet tekstas, kuris ten buvo 2015-12-03 redakcijoje, dabar yra 67 str. 4 d.
Reference: „67 straipsnio 3 dalyje“ at 75^2 str. 5 d.

### aa24cdd89c01
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „67 straipsnio 3 dalyje“ veda į  bankų įstatymas 67 str. 3 d., bet tekstas, kuris ten buvo 2015-12-03 redakcijoje, dabar yra 67 str. 4 d.
Reference: „67 straipsnio 3 dalyje“ at 75^2 str. 6 d.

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

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
203 straipsnis. Po svarstymo Seimas nusprendžia, ar:
1) pritarti iniciatorių parengtam arba komiteto patobulintam
¶1 projektui arba vienam iš alternatyvių projektų ir paskirti
¶2 įstatymo priėmimo datą ne anksčiau kaip po 4 darbo dienų. Jei
¶3 reikia, pagrindiniam projektą nagrinėjančiam komitetui pavedama
¶4 pagal diskusijoje išsakytas pastabas padaryti būtinas pataisas ir
¶5 papildymus. Šiuo atveju įstatymo priėmimas rengiamas ne anksčiau
¶6 kaip po 7 dienų;
2) paskelbti projektą visuomenei svarstyti, jeigu šio
¶7 straipsnio 1 punkte nurodyti pasiūlymai yra priimti. Gautus šio
¶8 svarstymo rezultatus apibendrina pagrindinis įstatymo projektą
¶9 nagrinėjantis komitetas, o visa procedūra kartojama nuo svarstymo
¶10 šiame komitete. To paties įstatymo projektas du kartus visuomenei
¶11 svarstyti paprastai neskelbiamas;
3) grąžinti projektą pagrindiniam jį nagrinėjančiam
¶12 komitetui patobulinti. Šiuo atveju procedūra kartojama nuo
¶13 svarstymo pagrindiniame komitete. Toks sprendimas svarstant
¶14 projektą gali būti priimtas tik vieną kartą;
4) padaryti projekto svarstymo pertrauką, jeigu svarstyti
¶15 nebaigiama tame pačiame posėdyje arba jeigu paaiškėja, kad Seimo
¶16 nariams reikia papildomos informacijos įstatymui priimti, arba
>>> ¶17 šio statuto [[96 straipsnyje]] numatytais atvejais. Pertrauka negali
¶18 tęstis iki kitos sesijos;
5) grąžinti iniciatoriams projektą tobulinti iš esmės. Šiuo
¶19 atveju kartojama visa patobulinto įstatymo projekto svarstymo
¶20 procedūra;
6) atmesti projektą arba pavesti parengti naują.
¶21 Priėmęs 2 arba 3 punktuose nurodytą sprendimą, Seimas gali
¶22 pavesti pagrindiniam komitetui ar kitiems komitetams papildomai
¶23 nagrinėti projektą.
¶24 23a skirsnis. Įstatymo projekto priėmimas Seimo posėdyje

Cited law (Lietuvos Respublikos Seimo statutas): there is no heading „96 straipsnis“ in the law today.
Straipsnio „96 straipsnis“ antraštės puslapyje NĖRA. Gretimi rasti straipsniai: - (iš viso antraščių: 49).

### 2c71c81b5c5c
Tool says: the cited place does not exist in the same law.
Details: „96 straipsnyje“ → Lietuvos Respublikos Seimo statutas 96
Reference: „96 straipsnyje“ at 203 str. 4 p.

---

## Lietuvos Respublikos  tiesioginio valdymo savivaldybės teritorijoje įstatymas
Citing article, whole:
5 straipsnis. Savivaldybės veiklos finansavimas
>>> ¶1 Iki tiesioginio valdymo savivaldybės teritorijoje įvedimo patvirtintas savivaldybės biudžetas vykdomas nustatyta tvarka. Vyriausybės įgaliotinis prireikus gali keisti savivaldybės biudžetą. Jeigu tiesioginis valdymas įvedamas, kai savivaldybės biudžetas dar nepatvirtintas, savivaldybės veikla finansuojama Lietuvos Respublikos biudžeto sandaros įstatymo [[29 straipsnyje]] nustatyta tvarka.

Cited law (Lietuvos Respublikos biudžeto sandaros įstatymas), 29 straipsnis today:
29 straipsnis. Vyriausybės arba jos įgaliotos institucijos teisės
1. Vyriausybė arba jos įgaliota institucija turi teisę:
1) paskirstyti asignavimų valdytojams tam tikrų metų biudžeto patvirtinimo įstatyme nustatytiems tikslams, kuriems įgyvendinti reikalingų lėšų poreikis ir apimtis tam tikrų metų biudžeto patvirtinimo įstatymo projekto rengimo metu dėl objektyvių priežasčių negali būti suplanuoti atitinkamiems valstybės biudžeto asignavimų valdytojams, valstybės vardu pasiskolintas lėšas;
2) panaudoti laikinai laisvus valstybės piniginius išteklius programų asignavimų dalies, kurią sudaro Europos Sąjungos ir kitos tarptautinės finansinės paramos ir bendrojo finansavimo lėšos, laikinam lėšų stygiui panaikinti;
3) grąžintinai naudoti laisvus valstybės pinigų fondų ir kitus piniginius išteklius valstybės biudžete numatytoms programoms finansuoti, valstybės skolai valdyti, investuoti į valstybės vertybinius popierius, paskoloms savivaldybių laikinam pajamų trūkumui padengti;
4) prireikus nustatyti palūkanų normą už trumpalaikes ir ilgalaikes paskolas, numatytas šio įstatymo 17 straipsnio 2 ir 3 dalyse, teikiamas savivaldybėms iš valstybės biudžeto.
2. Vyriausybei arba jos įgaliotai institucijai tam tikrų metų biudžeto patvirtinimo įstatymu gali būti suteikiamos papildomos teisės.

OLDER EDITION (2021-01-01) of the cited article:
29 straipsnis. Nepatvirtinto biudžeto vykdymas
¶1 Jeigu biudžetas laiku nepatvirtinamas, asignavimai metų pradžioje iki biudžetų patvirtinimo kiekvieną mėnesį negali viršyti 1/12 praėjusių metų šių biudžetų asignavimų. Šiuo atveju kiekvieno asignavimų valdytojo asignavimai kiekvieną mėnesį negali viršyti 1/12 praėjusių metų atitinkamo biudžeto šiam asignavimų valdytojui skirtų lėšų ir skiriamos tik tęstinei veiklai bei įstatymuose nustatytiems įsipareigojimams finansuoti (išskyrus programų asignavimų dalį, kurią sudaro Europos Sąjungos finansinės paramos ir bendrojo finansavimo bei kitos gaunamos finansinės paramos lėšos) bei įsiskolinimams dengti.

Cited law (where the old text stands now), 24 straipsnis today:
24 straipsnis. Nepatvirtinto biudžeto vykdymas
¶1 Jeigu biudžetas laiku nepatvirtinamas, asignavimai metų pradžioje iki biudžeto patvirtinimo dienos kiekvieną mėnesį negali viršyti 1/12 praėjusių metų šio biudžeto asignavimų. Šiuo atveju kiekvieno asignavimų valdytojo asignavimai kiekvieną mėnesį negali viršyti 1/12 praėjusių metų atitinkamo biudžeto šiam asignavimų valdytojui skirtų lėšų ir skiriami tik tęstinei veiklai bei įstatymuose nustatytiems įsipareigojimams finansuoti (išskyrus programų asignavimų dalį, kurią sudaro Europos Sąjungos ir kitos tarptautinės finansinės paramos ir bendrojo finansavimo lėšos) bei įsiskolinimams dengti.

OLDER EDITION (2021-01-01) of the citing provision (5 str. 1 d.):
5. Vyriausybės įgaliotinis, išskyrus atvejį, kai tiesioginis valdymas įvedamas remiantis šio Įstatymo 2 straipsnio 3 dalies 6 punktu, priima sprendimą dėl savivaldybės administracijos direktoriaus ir direktoriaus pavaduotojo (pavaduotojų), jeigu tokia (tokios) pareigybė (pareigybės) yra įsteigta (įsteigtos), atleidimo iš pareigų ir paveda buvusiam savivaldybės administracijos direktoriui, buvusiam savivaldybės administracijos direktoriaus pavaduotojui arba kitam savivaldybės administracijos valstybės tarnautojui eiti savivaldybės administracijos direktoriaus pareigas, iki bus paskirtas savivaldybės administracijos direktorius (direktoriaus pavaduotojas) naujai kadencijai. Laikinai savivaldybės administracijos direktoriaus ir jo pavaduotojo (pavaduotojų) pareigas einantys asmenys yra pavaldūs ir atskaitingi Vyriausybės įgaliotiniui. Jeigu tiesioginis valdymas įvedamas remiantis šio Įstatymo 2 straipsnio 3 dalies 6 punktu, savivaldybės administracijos direktorius (direktoriaus pavaduotojas) toliau eina savo pareigas.

### b301eae8cc2f
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „29 straipsnyje“ veda į  biudžeto sandaros įstatymas 29 str., bet tekstas, kuris ten buvo 2021-01-01 redakcijoje, dabar yra 24 str.
Reference: „29 straipsnyje“ at 5 str. 1 d.

---

## Lietuvos Respublikos baudžiamojo proceso ir  kriminalinės žvalgybos dalyvių, teisingumo ir teisėsaugos institucijų pareigūnų apsaugos nuo nusikalstamo poveikio 
Citing article, whole:
5 straipsnis. Apsaugos nuo nusikalstamo poveikio priemonių taikymo pagrindai
>>> 1. Apsaugos nuo nusikalstamo poveikio priemonės gali būti taikomos, jei atliekant kriminalinę žvalgybą ar ikiteisminį tyrimą arba nagrinėjant baudžiamąsias bylas dėl labai sunkių ar sunkių nusikaltimų, taip pat dėl apysunkių nusikaltimų, numatytų Baudžiamojo kodekso 145 straipsnio 2 dalyje, [[146 straipsnio 2 ir 3 dalyse]], 151 straipsnio 2 dalyje, 162 straipsnyje, 178 straipsnio 2 dalyje, 180 straipsnio 1 dalyje, 181 straipsnio 1 dalyje, 187 straipsnio 2 dalyje, 189 straipsnio 2 dalyje, 198 straipsnio 2 dalyje, 213 straipsnio 1 dalyje, 214 ir 215 straipsniuose, 225 straipsnio 2 dalyje, 227 straipsnio 2 dalyje, 228 straipsnio 2 dalyje, 240 straipsnyje, 253 straipsnio 1 dalyje, 256 straipsnio 1 dalyje, 300 straipsnio 2 dalyje, 301 straipsnio 2 dalyje, 302 straipsnio 2 dalyje, 307 straipsnio 1 ir 2 dalyse, arba pasibaigus kriminalinei žvalgybai ar baudžiamajam procesui buvo gauta patikrintų duomenų iš viešų ar konfidencialių šaltinių, kad:
1) asmenų gyvybei ar sveikatai gresia realus pavojus;
2) gali būti sunaikintas ar sugadintas asmenų turtas.
2. Šio įstatymo 4 straipsnio 1 punkte nurodytiems asmenims, išskyrus ekspertus, specialistus ir gynėjus (atstovus), apsaugos nuo nusikalstamo poveikio priemonės taikomos, jeigu šie asmenys aktyviai bendradarbiauja su teisingumo ir teisėsaugos institucijų pareigūnais, padėjo atskleisti nusikalstamą veiką ar suteikė kitos vertingos informacijos teisingumo ir teisėsaugos institucijų pareigūnams.

Cited law (Baudžiamasis kodeksas), 146 straipsnis today:
146 straipsnis. Neteisėtas laisvės atėmimas
1. Tas, kas neteisėtai atėmė žmogui laisvę, jeigu nebuvo žmogaus pagrobimo kaip įkaito požymių,
baudžiamas viešaisiais darbais arba bauda, arba laisvės apribojimu, arba areštu, arba laisvės atėmimu iki trejų metų.
2. Tas, kas padarė šio straipsnio 1 dalyje numatytą veiką panaudodamas smurtą arba sukeldamas pavojų nukentėjusio asmens gyvybei ar sveikatai, arba laikydamas nukentėjusį asmenį nelaisvėje ilgiau nei 48 valandas,
baudžiamas laisvės apribojimu arba areštu, arba laisvės atėmimu iki ketverių metų.

### f34e6abc20c4
Tool says: the cited place does not exist in the other law.
Details: „146 straipsnio 2 ir 3 dalyse“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas 146 str. 3 d.
Reference: „146 straipsnio 2 ir 3 dalyse“ at 5 str. 1 d.

---

## LIETUVOS RESPUBLIKOS ŠVIETIMO ĮSTATYMO NR. I-1489 11 STRAIPSNIO PAKEITIMO ĮSTATYMO NR. XIV-655 1 IR 2 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, whole:
2 straipsnis. 2 straipsnio pakeitimas
Pakeisti 2 straipsnį ir jį išdėstyti taip:
„2 straipsnis. Įstatymo įsigaliojimas ir įgyvendinimas
1. Šio įstatymo 1 straipsnio 1 dalis įsigalioja 2022 m. sausio 1 d.
2. Šio įstatymo 1 straipsnio 2 dalis įsigalioja 2024 m. rugsėjo 1 d.
3. Šio įstatymo 1 straipsnio 3 dalis įsigalioja 2026 m. rugsėjo 1 d.
>>> 4. Švietimo, mokslo ir sporto ministras iki 2021 m. gruodžio 31 d. priima šio įstatymo 1 straipsnio 1 dalies nuostatoms įgyvendinti reikalingus teisės aktus, iki 2022 m. rugpjūčio 31 d. – šio įstatymo 1 straipsnio 2 dalies nuostatoms įgyvendinti reikalingus teisės aktus, iki 2023 m. rugpjūčio 31 d. – šio įstatymo 1 straipsnio 3 dalies nuostatoms įgyvendinti reikalingus teisės aktus.“
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
Respublikos Prezidentas Gitanas Nausėda

### xe20d54e7cc0
Tool says: a time limit had passed before the law was adopted.
Details: terminas 2021-12-31 ankstesnis už priėmimo datą 2022-06-30 | limit: 2021-12-31, adopted: 2022-06-30

---

## Baudžiamasis kodeksas
Citing article, whole:
81 straipsnis. Skyriaus nuostatų taikymas
1. Šio skyriaus nuostatos taikomos asmenims, kuriems nusikalstamos veikos padarymo metu nebuvo suėję aštuoniolika metų.
>>> 2. Šio kodekso [[90-94 straipsnių]] nuostatos, taip pat 82 straipsnio 1 dalies 1, 2, 3 ir 5 punktuose numatytos auklėjamojo poveikio priemonės gali būti taikomos asmeniui, kuriam nusikalstamos veikos padarymo metu buvo suėję aštuoniolika metų, tačiau nebuvo suėję dvidešimt vieneri metai, jeigu teismas, atsižvelgęs į padarytos nusikalstamos veikos pobūdį, motyvus bei kitas bylos aplinkybes, o prireikus – į specialisto paaiškinimus ar išvadą, nusprendžia, kad toks asmuo pagal socialinę brandą prilygsta nepilnamečiui ir baudžiamosios atsakomybės ypatumų taikymas jam atitiktų šio kodekso 80 straipsnyje numatytą paskirtį.

Cited law (Baudžiamasis kodeksas), 94 straipsnis today:
94 straipsnis. Neteko galios nuo 2012-07-01.
¶1 XII SKYRIUS
¶2 Baudžiamosios atsakomybės senatis

### 15987de52dd6
Tool says: the cited place of the same law has been repealed.
Details: „90-94 straipsnių“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas 94
Reference: „90-94 straipsnių“ at 81 str. 2 d.

---

## Lietuvos Respublikos paramos būstui įsigyti ar išsinuomoti įstatymas
Citing article, whole:
26 straipsnis. Parduodamų savivaldybės būstų ir pagalbinio ūkio paskirties pastatų vertės nustatymas
>>> 1. Parduodamo savivaldybės būsto ir pagalbinio ūkio paskirties pastatų vertę, vadovaudamosi (vadovaudamiesi) Turto ir verslo vertinimo metodika, patvirtinta Turto ir verslo vertinimo pagrindų įstatymo nustatyta tvarka, nustato viešuosius pirkimus reglamentuojančiuose teisės aktuose nurodyta tvarka parinktos turto vertinimo įmonės (turto vertintojai).
2. Savivaldybės išlaidos, susijusios su parduodamo savivaldybės būsto ir pagalbinio ūkio paskirties pastatų vertės nustatymu, įskaitomos į būsto ir pagalbinio ūkio paskirties pastatų pardavimo kainą.
3. Asmenys ir šeimos, nutraukę savivaldybės būsto ir pagalbinio ūkio paskirties pastatų įsigijimo procedūrą, ne vėliau kaip per vienus metus nuo nutraukimo dienos privalo apmokėti savivaldybės išlaidas, susijusias su parduodamo savivaldybės būsto ir pagalbinio ūkio paskirties pastatų vertės nustatymu.

### 21219a510ebb
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2026-05-01: Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas
Register: the cited law is not in force since 2026-05-01.

---

## Lietuvos Respublikos valstybinio socialinio draudimo fondo biudžeto 2009 metų rodiklių patvirtinimo įstatymas
Citing article, whole:
3 straipsnis. Valstybinio socialinio draudimo įmokų tarifai 2009 metais
1. Patvirtinti draudėjų bendrąjį valstybinio pensijų, ligos ir motinystės, nedarbo socialinio draudimo ir sveikatos draudimo įmokų 30,7 procento dydžio tarifą ir jo dydžius atskiroms socialinio draudimo rūšims:
1) pensijų socialiniam draudimui – 23,3 procento;
2) ligos ir motinystės socialiniam draudimui – 3,4 procento;
3) nedarbo socialiniam draudimui – 1 procentas;
4) sveikatos draudimui – 3 procentai.
2. Patvirtinti šalies bendrąjį nelaimingų atsitikimų darbe ir profesinių ligų socialinio draudimo įmokos 0,3 procento dydžio tarifą.
3. Patvirtinti tris nelaimingų atsitikimų darbe ir profesinių ligų socialinio draudimo įmokos tarifų grupes ir šioms grupėms priskirtų draudėjų mokamos nelaimingų atsitikimų darbe ir profesinių ligų socialinio draudimo įmokos tarifus:
I grupė – 1 procentas;
II grupė – 0,4 procento;
III grupė – 0,28 procento.
4. Patvirtinti šiuos apdraustųjų valstybinio socialinio draudimo įmokų tarifus:
1) pensijų socialiniam draudimui – 3 procentai;
2) sveikatos draudimui – 6 procentai.
5. Patvirtinti draudėjų bendrąjį valstybinio pensijų, ligos ir motinystės socialinio draudimo bei sveikatos draudimo įmokų 29,7 procento dydžio tarifą ir jo dydžius atskiroms socialinio draudimo rūšims:
1) pensijų socialiniam draudimui – 23,3 procento;
2) ligos ir motinystės socialiniam draudimui – 3,4 procento;
3) sveikatos draudimui – 3,0 procentai.
>>> 6. Nustatyti, kad nuo pajamų, gautų iš sporto veiklos ar atlikėjo veiklos arba pajamų, gautų pagal autorines sutartis, kai asmuo tuo pat metu yra susijęs su draudėju darbo santykiais arba jų esmę atitinkančiais santykiais (Lietuvos Respublikos valstybinio socialinio draudimo įstatymo [[4 straipsnio 1 dalies 1 punktas]]), apskaičiuojamos šio straipsnio 1, 3 ir 4 dalyse nustatyto dydžio valstybinio socialinio draudimo įmokos.
7. Nustatyti, kad nuo pajamų, gautų pagal autorines sutartis, kai asmuo tuo pat metu nėra susijęs su šiuo draudėju darbo santykiais arba jų esmę atitinkančiais santykiais (Lietuvos Respublikos valstybinio socialinio draudimo įstatymo 4 straipsnio 5 dalis), apskaičiuojamos šio straipsnio 4 ir 5 dalyse nustatyto dydžio valstybinio socialinio draudimo įmokos. Nuo pajamų, gautų iš sporto veiklos ar atlikėjo veiklos, kai asmuo tuo pat metu nėra susijęs su šiuo draudėju darbo santykiais arba jų esmę atitinkančiais santykiais (Lietuvos Respublikos valstybinio socialinio draudimo įstatymo 4 straipsnio 5 dalis), apskaičiuojamos šio straipsnio 4 ir 8 dalyse nustatyto dydžio valstybinio socialinio draudimo įmokos.
Pastaba. 7 dalies nuostatos taikomos nuo 2009 m. sausio 1 d.
8. Patvirtinti savarankiškai dirbantiems asmenims (išskyrus asmenis, kurie verčiasi individualia veikla turėdami verslo liudijimą), ūkininkams ir jų partneriams, kurie draudžiami pagal Lietuvos Respublikos valstybinio socialinio draudimo įstatymą, bendrąjį valstybinio pensijų bei ligos ir motinystės, kai draudžiama motinystės, tėvystės ir motinystės (tėvystės) pašalpoms, socialinio draudimo įmokų 28,5 procento dydžio tarifą ir jo dydžius atskiroms socialinio draudimo rūšims:
1) pensijų socialiniam draudimui – 26,3 procento;
2) ligos ir motinystės socialiniam draudimui, kai draudžiama motinystės, tėvystės bei motinystės (tėvystės) socialinio draudimo pašalpoms – 2,2 procento.
9. Patvirtinti 50 procentų valstybinės socialinio draudimo bazinės pensijos (toliau – bazinė pensija) dydžio valstybinio socialinio draudimo įmoką valstybinės socialinio draudimo pensijos pagrindinei daliai gauti.
10. Patvirtinti valstybinio savanoriškojo pensijų socialinio draudimo įmokų tarifus:
1) valstybinių socialinio draudimo pensijų pagrindinei daliai gauti – 50 procentų bazinės pensijos;
2) valstybinių socialinio draudimo pensijų papildomai daliai gauti – 15 procentų valstybiniam socialiniam draudimui deklaruojamų sumų, neviršijančių Lietuvos Respublikos Vyriausybės patvirtintų einamųjų metų draudžiamųjų pajamų dydžio;
3) valstybinei socialinio draudimo pensijai gauti – 26,3 procento valstybiniam socialiniam draudimui deklaruojamų sumų, neviršijančių Lietuvos Respublikos Vyriausybės patvirtintų einamųjų metų draudžiamųjų pajamų dydžio.
11. Patvirtinti apdraustųjų asmenų, dalyvaujančių pensijų kaupime, valstybinio pensijų socialinio draudimo įmokos dalies, pervedamos pensijų kaupimo bendrovėms, nuo 2009 m. sausio 1 d. iki 2009 m. birželio 30 d. – 3 procentų dydžio tarifą, nuo 2009 m. liepos 1 d. iki 2009 m. gruodžio 31 d. – 2 procentų dydžio tarifą.
12. Patvirtinti valstybinio pensijų socialinio draudimo įmokos tarifo dalį, skirtą valstybinės socialinio draudimo senatvės pensijos papildomai daliai, – 9,3 procento.
Straipsnio pakeitimas:

Cited law (Lietuvos Respublikos valstybinio socialinio draudimo įstatymas), 4 straipsnis today:
4 straipsnis. Asmenų, turinčių darbo santykius arba santykius, savo esme atitinkančius darbo santykius, socialinis draudimas
1. Asmenys, dirbantys pagal darbo sutartis Lietuvos Respublikos teritorijoje (įskaitant komandiruotus į Lietuvos Respubliką ilgesniam negu vienų metų laikotarpiui asmenis) arba ne Lietuvos Respublikos teritorijoje, bet pagal darbo sutartis, sudarytas su Lietuvos Respublikoje registruotais draudėjais, jeigu vadovaujantis Lietuvos Respublikos tarptautinėmis sutartimis arba Europos Sąjungos socialinės apsaugos sistemų koordinavimo reglamentais nenustatyta kitaip, asmenys, atlygintinai einantys pareigas, į kurias asmenį skiria ar deleguoja jo darbdavys kaip savo atstovą ir už tai moka atlygį, asmenys, susiję su draudėju darbo santykiais arba jų esmę atitinkančiais santykiais taip, kaip šie santykiai apibrėžti Gyventojų pajamų mokesčio įstatyme, tuo pačiu metu iš šio draudėjo gaunantys pajamas pagal autorines sutartis, iš sporto veiklos ar atlikėjo veiklos, draudžiami pensijų, ligos, motinystės, nedarbo, nelaimingų atsitikimų darbe ir profesinių ligų socialiniu draudimu.
1^1. Asmenys, kurie iki pereinamojo laikotarpio, nustatyto 2020 m. sausio 24 d. Briuselyje ir Londone pasirašyto Susitarimo dėl Jungtinės Didžiosios Britanijos ir Šiaurės Airijos Karalystės išstojimo iš Europos Sąjungos ir Europos atominės energijos bendrijos 126 straipsnyje, pabaigos buvo komandiruoti iš Jungtinės Didžiosios Britanijos ir Šiaurės Airijos Karalystės į Lietuvos Respubliką ir kuriems, vadovaujantis Europos Sąjungos socialinės apsaugos sistemų koordinavimo reglamentais, buvo nustatyta Jungtinės Didžiosios Britanijos ir Šiaurės Airijos Karalystės taikytina teisė, šio straipsnio 1 dalies taikymo tikslais išlaiko savo statusą iki nustatyto komandiravimo termino pabaigos.
2. Lietuvos Respublikos valstybės politikų darbo užmokesčio įstatyme, Lietuvos Respublikos valstybės pareigūnų darbo užmokesčio įstatyme, Lietuvos Respublikos Prezidento įstatyme, Lietuvos Respublikos teisėjų atlyginimų įstatyme, Lietuvos Respublikos prokuratūros įstatyme, Lietuvos Respublikos specialiųjų tyrimų tarnybos įstatyme, Lietuvos Respublikos vadovybės apsaugos įstatyme, Lietuvos Respublikos žvalgybos įstatyme, Lietuvos Respublikos diplomatinės tarnybos įstatyme ir Lietuvos Respublikos valstybės tarnybos įstatyme nurodyti valstybės politikai, teisėjai, valstybės pareigūnai, žvalgybos pareigūnai, valstybės tarnautojai, Lietuvos Respublikos asmenų delegavimo į tarptautines ir Europos Sąjungos institucijas ar užsienio valstybių institucijas įstatyme nurodyti asmenys, kuriems darbo užmokestį ir nuo jo socialinio draudimo įmokas moka asmenį delegavusi Lietuvos Respublikos deleguojančioji institucija (toliau – deleguoti asmenys), Europos deleguotieji prokurorai, kurių socialinio draudimo įmokas moka Lietuvos Respublikos generalinė prokuratūra, darbo užmokestį gaunantys Lietuvos Respublikos Seimo, Seimo Pirmininko, Respublikos Prezidento ar Ministro Pirmininko skiriami į pareigas asmenys draudžiami pensijų, ligos, motinystės, nedarbo, nelaimingų atsitikimų darbe ir profesinių ligų socialiniu draudimu.
3. Vidaus tarnybos sistemos pareigūnai draudžiami pensijų, ligos, motinystės, nedarbo, nelaimingų atsitikimų darbe ir profesinių ligų socialiniu draudimu.
4. Krašto apsaugos sistemos profesinės karo tarnybos kariai, taip pat kariai savanoriai, kiti savanoriškos nenuolatinės karo tarnybos kariai, aktyviojo kariuomenės personalo rezervo kariai, rezervo kariai, pašaukti į pratybas, mokymus ar vykdyti tarnybos užduočių, draudžiami pensijų, ligos, motinystės, nedarbo, nelaimingų atsitikimų darbe ir profesinių ligų socialiniu draudimu.
5. Kriminalinės žvalgybos slaptieji dalyviai, kuriems pagal su jais sudarytas rašytines slapto bendradarbiavimo sutartis mokamas atlygis, šiose sutartyse nustatytu slapto bendradarbiavimo laikotarpiu draudžiami pensijų socialiniu draudimu.
6. Asmenys, gaunantys tantjemas arba atlygį už jų veiklą stebėtojų taryboje ar valdyboje, paskolų komitete, mokamą vietoj tantjemų arba kartu su tantjemomis, asmenys, atlygintinai einantys renkamąsias ar skiriamąsias pareigas, išskyrus šio įstatymo 4 straipsnio 1 ir 2 dalyse nurodytas pareigas, ir mažųjų bendrijų vadovai, kurie pagal Lietuvos Respublikos mažųjų bendrijų įstatymą nėra tų mažųjų bendrijų nariai, draudžiami pensijų socialiniu draudimu.
7. Šio straipsnio 1–6 dalyse nurodytų asmenų socialinio draudimo įmokas privalo mokėti apdraustieji asmenys ir draudėjai.

### a646dcf08189
Tool says: the cited place does not exist in the other law.
Details: „4 straipsnio 1 dalies 1 punktas“ → Lietuvos Respublikos valstybinio socialinio draudimo įstatymas 4 str. 1 d. 1 p.
Reference: „4 straipsnio 1 dalies 1 punktas“ at 3 str. 6 d.

---

## Dėl Lietuvos Respublikos Aukščiausiosios Tarybos deputatų ir jos sudarytos Vyriausybės narių socialinių garantijų
Citing article, whole:
1 straipsnis.
>>> ¶1 Lietuvos Respublikos Aukščiausiosios Tarybos deputatams bei jos sudarytos Vyriausybės nariams, kurių įgaliojimai nutrūko dėl Lietuvos Respublikos Laikinojo Pagrindinio Įstatymo 79 straipsnio antrosios dalies nuostatų įgyvendinimo ir kurie nėra Lietuvos Respublikos Seimo bei pirmosios po Seimo išrinkimo Lietuvos Respublikos Vyriausybės nariai, išmokama Lietuvos Respublikos darbo sutarties įstatymo [[40 straipsnio pirmojoje dalyje]] nustatyta dviejų pareiginių atlyginimų dydžio išeitinė pašalpa.
¶2 Aukščiausiosios Tarybos deputatams kompensacija už nepanaudotas atostogas išmokama už kiekvienų deputato darbo Aukščiausiojoje Taryboje metų vieną mėnesį.

### 7a98d526d8b7
Tool says: a law that is no longer in force is cited.
Details: „40 straipsnio pirmojoje dalyje“ → Lietuvos Respublikos darbo sutarties įstatymas darbo sutarties įstatymo
Reference: „40 straipsnio pirmojoje dalyje“ at 1 str. 1 d.
Register: the cited law is not in force since 2003-01-01.

---

## Lietuvos Respublikos energijos vartojimo efektyvumo didinimo įstatymas
Citing article, whole:
25 straipsnis. Sankcijos
1. Taryba, nustačiusi, kad šio įstatymo 21 straipsnio 1 dalies 1 punkte nurodyti asmenys padarė šio įstatymo pažeidimus, šiame straipsnyje nustatyta tvarka skiria vieną iš sankcijų:
1) įspėjimą;
2) baudą.
2. Taryba turi teisę asmenims skirti šias sankcijas:
1) už šio įstatymo 9 straipsnyje nustatytos ataskaitos nepateikimą susitarime dėl energijos sutaupymo nustatyta tvarka – įspėjimą;
2) už atsisakymą sudaryti su Energetikos ministerija šio įstatymo 9 straipsnio 1 dalyje numatytą susitarimą dėl energijos sutaupymo arba už šiuo susitarimu nustatytų reikalavimų ar sąlygų nesilaikymą – baudą iki 5 procentų nuo praėjusių finansinių metų bendrųjų metinių pajamų;
3) už šio įstatymo 10 straipsnyje nustatytos ataskaitos nepateikimą susitarime dėl vartotojų švietimo ir konsultavimo nustatyta tvarka – įspėjimą;
4) už atsisakymą sudaryti su Energetikos ministerija šio įstatymo 10 straipsnyje numatytą susitarimą dėl vartotojų švietimo ir konsultavimo arba už šiuo susitarimu nustatytų reikalavimų ar sąlygų nesilaikymą – baudą iki 3 procentų nuo praėjusių finansinių metų bendrųjų metinių pajamų;
5) už šio įstatymo 13 straipsnyje nurodytų reikalavimų ar sąlygų nesilaikymą – įspėjimą;
6) už šio įstatymo 23 straipsnyje numatytos pareigos nevykdymą – įspėjimą;
7) už šios dalies 1, 3, 5 ar 6 punktuose nurodyto pažeidimo nepašalinimą per 3 mėnesius nuo įspėjimo už tokį pažeidimą skyrimo – baudą iki 0,5 procento nuo praėjusių finansinių metų bendrųjų metinių pajamų.
3. Bauda skiriama atsižvelgiant į:
1) pažeidimo trukmę;
2) šio įstatymo pažeidimą padariusio asmens atsakomybę lengvinančias ar sunkinančias aplinkybes.
4. Skiriama bauda nustatoma įvertinus šio straipsnio 3 dalies 1 punkte nurodytą aplinkybę. Nustatyta bauda mažinama, jeigu yra atsakomybę lengvinančių aplinkybių, arba didinama, jeigu yra atsakomybę sunkinančių aplinkybių. Kai yra atsakomybę lengvinančių ir sunkinančių aplinkybių, bauda skiriama atsižvelgiant į jų kiekį ir reikšmingumą. Baudos mažinimas ar didinimas motyvuojamas Tarybos sprendime.
5. Atsakomybę lengvinančiomis aplinkybėmis laikoma tai, kad pažeidėjas padėjo Tarybai šio įstatymo pažeidimo nagrinėjimo metu, Tarybai, Energetikos ministerijai ir (ar) energetikos ministro įgaliotai institucijai ar įstaigai teikė visapusišką ir objektyvią informaciją, savo valia nutraukė pažeidimą, pripažino Tarybos šio įstatymo pažeidimo nagrinėjimo metu nustatytas aplinkybes, tokio pobūdžio pažeidimą padarė pirmą kartą.
6. Atsakomybę sunkinančiomis aplinkybėmis laikoma tai, kad pažeidėjas Tarybai, Energetikos ministerijai ir (ar) energetikos ministro įgaliotai institucijai ar įstaigai neteikė visapusiškos ir objektyvios informacijos, slėpė pažeidimą, tęsė pažeidimą nepaisydamas energetikos ministro įgaliotos institucijos ar įstaigos nustatyto trūkumų pašalinimo termino, per ketverius metus nuo šio įstatymo pažeidimo, už kurį skiriama sankcija, padarė tokio paties pobūdžio šio įstatymo pažeidimą.
7. Sprendimas dėl sankcijos skyrimo turi būti priimtas per 3 mėnesius nuo pažeidimo nustatymo dienos, o kai pažeidimas yra tęstinis ar trunkamasis, – nuo paskutinių tęstinio pažeidimo veiksmų atlikimo dienos ar trunkamojo pažeidimo paaiškėjimo dienos. Už pažeidimus, nuo kurių padarymo dienos praėjo daugiau kaip 5 metai, išskyrus atvejus, kai pažeidimas yra tęstinis ar trunkamasis, sankcijos negali būti skiriamos.
8. Už tą patį pažeidimą gali būti skiriama tik viena sankcija. Sankcijos skyrimas neatleidžia nuo pareigos, už kurios nevykdymą paskirta sankcija, vykdymo.
>>> 9. Tais atvejais, kai neįmanoma nustatyti šį įstatymą pažeidusio asmens praėjusių finansinių metų bendrųjų metinių pajamų, Taryba turi teisę vietoj šio straipsnio 2 dalies 2, 4 ar 6 punktuose ar šio straipsnio [[9 dalyje]] nurodytos baudos skirti šį įstatymą pažeidusiam asmeniui baudą iki 80 000 eurų.
10. Skundai dėl Tarybos sprendimų ir veiksmų (neveikimo) teisėtumo ir pagrįstumo nagrinėjami Lietuvos Respublikos administracinių bylų teisenos įstatymo nustatyta tvarka.

Cited place: in the same article, shown above.

### 68f16dbb5586
Tool says: the provision refers to itself.
Details: 25 str. 9 d. nurodo pats save: „9 dalyje“ veda į 25 str. 9 d.
Reference: „9 dalyje“ at 25 str. 9 d.

---

## Lietuvos Respublikos individualių įmonių įstatymas
Citing article, whole:
13 straipsnis. Individualios įmonės likvidavimas
1. Individuali įmonė gali būti likviduojama Civilinio kodekso nustatytais juridinių asmenų likvidavimo pagrindais ir tvarka.
2. Nuo sprendimo likviduoti individualią įmonę priėmimo dienos individuali įmonė įgyja likviduojamos individualios įmonės statusą.
3. Individualios įmonės likvidatorius įgyja individualios įmonės vadovo teises ir pareigas nuo jo paskyrimo dienos, išskyrus Civiliniame kodekse nustatytus atvejus.
4. Be kitų šiame Įstatyme ir Civiliniame kodekse nustatytų pareigų, individualios įmonės likvidatorius privalo:
1) pranešti juridinių asmenų registrui apie sprendimą likviduoti individualią įmonę, pateikti sprendimą patvirtinantį dokumentą ir duomenis apie save (vardą, pavardę, asmens kodą, korespondencijos adresą) ne vėliau kaip pirmą viešo paskelbimo apie individualios įmonės likvidavimą dieną;
2) sudaryti likvidavimo laikotarpio pradžios individualios įmonės balansą;
3) baigti vykdyti individualios įmonės prievoles, atsiskaityti su likviduojamos individualios įmonės kreditoriais;
4) pareikšti reikalavimus individualios įmonės skolininkams;
5) perduoti individualios įmonės savininkui individualios įmonės turtą, likusį atsiskaičius su likviduojamos individualios įmonės kreditoriais, ir surašyti to turto perdavimo aktą;
>>> 6) perduoti individualios įmonės dokumentus saugoti Lietuvos Respublikos archyvų įstatymo nustatyta tvarka;
7) sudaryti individualios įmonės likvidavimo aktą. Individualios įmonės likvidavimo akte nurodomi kreditoriai ir debitoriai, pateikiama informacija apie atsiskaitymą su kreditoriais ir kitų prievolių įvykdymą, likusį turtą ir jo perdavimą savininkui ir patvirtinama, kad yra atlikti visi su individualios įmonės likvidavimu susiję veiksmai;
8) pateikti juridinių asmenų registrui individualios įmonės likvidavimo aktą ir kitus dokumentus, reikalingus individualiai įmonei išregistruoti.
5. Jeigu sprendimas likviduoti individualią įmonę atšaukiamas, dokumentas, patvirtinantis likvidavimo atšaukimą, turi būti pateiktas juridinių asmenų registrui.

### 160d4a01d8ea
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 1995-12-30: Lietuvos Respublikos archyvų įstatymas
Register: the cited law is not in force since 1995-12-30.

---

## Lietuvos Respublikos ne pelno organizacijų (įmonių) reorganizavimo įstatymas
Citing article, whole:
1 straipsnis. Įstatymo paskirtis
>>> ¶1 Ne pelno organizacijos (įmonės), įsteigtos pagal Lietuvos Respublikos Vyriausybės 1992 m. gegužės 26 d. nutarimą Nr. 393 „Dėl ne pelno organizacijų (įmonių) įstatų pagrindinių nuostatų patvirtinimo“ (Žin., 1992, Nr. 21-628; 1995, Nr. 42-1035, Nr. 58-1454) ir Vyriausybės 1993 m. gegužės 24 d. nutarimą Nr. 354 „Dėl ne pelno organizacijų (įmonių) registravimo“ (Žin., 1993, Nr. 17-446; 1994, Nr. 78-1473), taip pat ne pelno organizacijos (įmonės), nurodytos Vyriausybės nutarimo Nr. 393 2.10 punkte, turi būti reorganizuotos į ne pelno organizacijas ar įmones, kurias nustato Asociacijų įstatymas (Žin., 1996, Nr. 32-786), Labdaros ir paramos fondų įstatymas (Žin., 1996, Nr. 32-787), Viešųjų įstaigų įstatymas (1996 m. liepos 3 d. Nr. I-1428), Visuomeninių organizacijų įstatymas (Žin., 1995, Nr. 18-400) ir Įmonių įstatymo 6 straipsnis (Žin., 1990, Nr. 14-395; 1991, Nr. 13-330; 1993, Nr. 20-492, Nr. 32-729; 1995, Nr. 60-1503).

### 7b1295e1e250
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2004-02-14: Lietuvos Respublikos visuomeninių organizacijų įstatymas
Register: the cited law is not in force since 2004-02-14.

---

## Lietuvos Respublikos finansinio tvarumo įstatymas
Citing article, whole:
59 straipsnis. Kapitalo priemonių ir tinkamų įsipareigojimų nurašymo ir konvertavimo tvarka
1. Pertvarkymo institucija nurašo ir konvertuoja atitinkamas kapitalo priemones, laikydamasi atvirkštinio kreditorių reikalavimų tenkinimo eiliškumo, negu taikomas iškeliant bankroto bylą, tai yra kai pirmesnės kreditorių reikalavimų eilės įsipareigojimai nurašomi ar konvertuojami tik tuo atveju, jeigu paskesnės kreditorių reikalavimų eilės įsipareigojimų sumažinimo nepakanka šio įstatymo 40 straipsnyje nurodytiems pertvarkymo tikslams pasiekti taip, kad būtų pasiekti šie rezultatai:
1) pirmiausia proporcingai nuostoliams sumažinami bendro 1 lygio nuosavo kapitalo straipsniai, pertvarkymo institucijai imantis šio įstatymo 82 straipsnio 1 dalyje nurodyto vieno ar abiejų veiksmų, taikomų bendro 1 lygio nuosavo kapitalo priemonių savininkams;
2) papildomų 1 lygio priemonių pagrindinė suma nurašoma ir (arba) konvertuojama į bendro 1 lygio kapitalo priemones;
3) 2 lygio priemonių pagrindinė suma nurašoma ir (arba) konvertuojama į bendro 1 lygio kapitalo priemones;
4) tinkamų įsipareigojimų, nurodytų šio įstatymo 58 straipsnio 5 dalyje, pagrindinė suma nurašoma ir (arba) konvertuojama į bendro 1 lygio nuosavo kapitalo priemones arba atliekami abu veiksmai tiek, kiek reikia norint pasiekti šio įstatymo 40 straipsnyje nustatytus pertvarkymo tikslus arba atitinkamų tinkamų įsipareigojimų galimybes, atsižvelgiant į tai, kuri suma yra mažesnė.
2. Kai nurašoma atitinkamų kapitalo priemonių arba tinkamų įsipareigojimų pagal šio įstatymo 58 straipsnio 5 dalį pagrindinė suma:
1) tos sumos sumažinimas yra nuolatinis, išskyrus atvejus, kai taikomas kapitalo atkūrimo mechanizmas, kaip nustatyta šio įstatymo 80 straipsnio 4 dalyje;
2) atitinkamos kapitalo priemonės savininkas arba tinkamo įsipareigojimo turėtojas nebeturi jokių reikalavimų, kylančių iš nurašytos priemonės sumos ar susijusių su ta suma, išskyrus iki nurašymo dienos atsiradusius reikalavimus ir reikalavimus dėl žalos, atsiradusios dėl neteisėto priemonės nurašymo;
3) atitinkamų kapitalo priemonių savininkams arba tinkamų įsipareigojimų turėtojams neišmokama jokia kita kompensacija, išskyrus kompensaciją, nurodytą šio straipsnio 3 dalyje.
3. Siekdama įvykdyti atitinkamų kapitalo priemonių ir tinkamų įsipareigojimų pagal šio įstatymo 58 straipsnio 5 dalį konvertavimą pagal šio straipsnio 1 dalies 2, 3 ir 4 punktus pertvarkymo institucija gali reikalauti, kad įstaiga ar šio įstatymo 1 straipsnio 2 dalies 4 ar 5 punkte nurodytas subjektas išleistų bendro 1 lygio nuosavo kapitalo priemones atitinkamų kapitalo priemonių savininkams ir tinkamų įsipareigojimų turėtojams. Atitinkamos kapitalo priemonės ir tinkami įsipareigojimai gali būti konvertuoti tik tais atvejais, kai yra tenkinamos šios sąlygos:
1) įstaiga ar šio įstatymo 1 straipsnio 2 dalies 4 ar 5 punkte nurodytas subjektas arba šios įstaigos ar šio subjekto patronuojančioji įmonė išleidžia bendro 1 lygio nuosavo kapitalo priemones, gavę pertvarkymo institucijos arba, atitinkamais atvejais, patronuojančiosios įmonės pertvarkymo institucijos sutikimą;
2) įstaiga ar šio įstatymo 1 straipsnio 2 dalies 4 ar 5 punkte nurodytas subjektas išleidžia bendro 1 lygio nuosavo kapitalo priemones prieš išleisdami nuosavybės priemones, kad galėtų būti suteikta prevencinė viešoji finansinė parama;
3) šios bendro 1 lygio nuosavo kapitalo priemonės yra suteikiamos ir perduodamos nedelsiant po to, kai atliekamas konvertavimas;
4) konvertavimo kursas, kuriuo nustatoma, kiek bendro 1 lygio nuosavo kapitalo priemonių suteikiama vietoj kiekvienos atitinkamos kapitalo priemonės ar kiekvieno tinkamo įsipareigojimo pagal šio įstatymo 58 straipsnio 5 dalį, turi atitikti šio įstatymo 85 straipsnyje nustatytus principus ir kitus taikytinų teisės aktų reikalavimus.
>>> 4. Siekdama užtikrinti bendro 1 lygio nuosavo kapitalo priemonių pateikimą pagal šio straipsnio [[4 dalį]], pertvarkymo institucija gali reikalauti, kad įstaigos ir šio įstatymo 1 straipsnio 2 dalies 4 ir 5 punktuose nurodyti subjektai nuolat turėtų išankstinį priežiūros institucijos leidimą, būtiną atitinkamam bendro 1 lygio nuosavo kapitalo priemonių skaičiui išleisti.

Cited place: in the same article, shown above.

### dc1a496da4a3
Tool says: the provision refers to itself.
Details: 59 str. 4 d. nurodo pats save: „4 dalį“ veda į 59 str. 4 d.
Reference: „4 dalį“ at 59 str. 4 d.

---

## Lietuvos Respublikos viešųjų įstaigų įstatymas
Citing article, whole:
24 straipsnis. Viešosios įstaigos nuosavas kapitalas ir negrąžintinai gautos lėšos
1. Viešosios įstaigos nuosavą kapitalą sudaro:
1) viešosios įstaigos dalininkų kapitalas;
2) perviršis (pelnas) ar deficitas (nuostoliai);
3) turto vertės pokyčio rezervas, kai toks rezervas gali susidaryti pagal taikomus finansinės atskaitomybės standartus;
4) rezervai iš perviršio (pelno).
2. Viešosios įstaigos dalininkų kapitalas yra lygus dalininkų įnašų vertei.
>>> 3. Viešosios įstaigos dalininkų įnašai gali būti pinigai, taip pat pagal Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymą įvertintas materialusis ir nematerialusis turtas. Kiekvieno įnašo vertė yra lygi įneštai pinigų sumai ar atitinka turto vertinimo ataskaitoje, sudarytoje ne vėliau kaip prieš 6 mėnesius iki dalininko įnašo perdavimo viešajai įstaigai, nurodytą turto vertę.
4. Jeigu viešosios įstaigos dalininku tampa asmuo, įgijęs dalininko teises iš jas perleidusio viešosios įstaigos dalininko, dalininko teises įgijusio asmens įnašų vertė atitinka dalininko teises perleidusio dalininko turėtų įnašų vertę. Jeigu dalininkas įgyja dalininko teises iš jas perleidusio kito viešosios įstaigos dalininko, dalininko įnašų vertė padidėja jam dalininko teises perleidusio dalininko turėtų įnašų verte.
5. Viešosios įstaigos dalininkui išduodamas jo įnašų vertę patvirtinantis dokumentas, kuris pakeičiamas kaskart viešajai įstaigai perdavus papildomą įnašą ar įgijus dalininko teises iš jas perleidusio kito viešosios įstaigos dalininko.
6. Viešosios įstaigos dalininkų kapitalas gali būti didinamas tik dalininkų įnašais.
7. Viešojoje įstaigoje gali būti sudaromi rezervai iš perviršio (pelno), gauto iš ekonominės veiklos, atitinkančios viešosios įstaigos įstatuose nustatytus veiklos tikslus.
8. Rezervai iš perviršio (pelno) sudaromi, keičiami, naudojami ir panaikinami visuotinio dalininkų susirinkimo sprendimu.
9. Viešoji įstaiga gautą paramą (lėšas, kitą turtą, jai suteiktas paslaugas), taip pat kitas negrąžintinai gautas lėšas naudoja paramą suteikusio ar lėšas perdavusio asmens nurodytiems tikslams pagal visuotinio dalininkų susirinkimo patvirtintas paramos valdymo taisykles. Jeigu paramą suteikiantis ar lėšas perduodantis asmuo nenurodo, kuriems tikslams jos turėtų būti panaudotos, parama ir lėšos naudojamos pagal viešosios įstaigos visuotinio dalininkų susirinkimo patvirtintas paramos valdymo taisykles. Viešoji įstaiga privalo grąžinti paramą (lėšas, kitą turtą ar nepriimti siūlomų paslaugų) ir kitas negrąžintinai gautas lėšas, jeigu paramą suteikiantis ar lėšas perduodantis asmuo nurodo jas naudoti kitiems tikslams, negu nustatyta viešosios įstaigos įstatuose.
V SKYRIUS
VIEŠOSIOS ĮSTAIGOS PERTVARKYMAS IR PABAIGA

### befcd8541ac4
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2026-05-01: Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas
Register: the cited law is not in force since 2026-05-01.

---

## Lietuvos Respublikos juridinių asmenų nemokumo įstatymas
Citing article, whole:
156 straipsnis. Nemokumo administratorių rūmų steigimas
1. Nemokumo administratorių rūmai steigiami Civilinio kodekso ir Asociacijų įstatymo nustatyta tvarka.
>>> 2. Nemokumo administratorių rūmų steigėjai yra fiziniai asmenys, turintys teisę teikti įmonių bankroto administravimo paslaugas pagal Įmonių bankroto įstatymą ir (ar) įmonių restruktūrizavimo paslaugas pagal Įmonių restruktūrizavimo įstatymą.
3. Nemokumo administratorių rūmų steigimą organizuoja priežiūros institucija.
4. Priežiūros institucija per 2 mėnesius nuo šio straipsnio įsigaliojimo dienos pateikia steigėjams siūlymus dėl Nemokumo administratorių rūmų steigimo sutarties, Nemokumo administratorių rūmų įstatų projektų ir sušaukia steigiamąjį susirinkimą.
5. Nemokumo administratorių rūmų steigėjai steigiamajame susirinkime priima Nemokumo administratorių rūmų įstatus, išrenka Nemokumo administratorių rūmų prezidiumo pirmininką ir narius, taip pat 3 Nemokumo administratorių garbės teismo narius, patvirtina Nemokumo administratorių rūmų nario mokesčio ir asocijuoto nario mokesčio dydžius.
>>> 6. Juridiniai asmenys, turintys teisę teikti įmonių bankroto administravimo paslaugas pagal Įmonių bankroto įstatymą ir (ar) įmonių restruktūrizavimo paslaugas pagal Įmonių restruktūrizavimo įstatymą, nuo 2020 m. sausio 1 d. tampa Nemokumo administratorių rūmų asocijuotais nariais.

### eecb1b975e57
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2020-01-01: Lietuvos Respublikos įmonių restruktūrizavimo įstatymas
Register: the cited law is not in force since 2020-01-01.

### 90c1edb1703c
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2020-01-01: Lietuvos Respublikos įmonių restruktūrizavimo įstatymas
Register: the cited law is not in force since 2020-01-01.

---

## Lietuvos Respublikos profesinio mokymo įstatymas
Citing article, long: the part in question whole, the rest shortened:
41 straipsnis. Disponavimo valstybinių profesinio mokymo įstaigų nuosavybės teise valdomu ir naudojamu turtu ribojimai
>>> 1. Sandoriai, kuriais remiantis kitų juridinių ir fizinių asmenų nuosavybėn perleidžiamas valstybinės profesinės mokymo įstaigos nuosavybės teise valdomas nekilnojamasis turtas, sudaromi vadovaujantis rinkos kainomis, nustatytomis pagal Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymą, gavus Vyriausybės arba jos įgaliotos institucijos sutikimą Vyriausybės nustatyta tvarka.
2. Valstybinės profesinio mokymo įstaigos neturi teisės investuoti į neribotos civilinės atsakomybės juridinius asmenis ir jų steigti. Ribotos civilinės atsakomybės jurid […]
3. Valstybinėms profesinio mokymo įstaigoms draudžiama jų nuosavybės teise valdomu turtu užtikrinti trečiųjų asmenų prievoles.
4. Valstybinės profesinės mokymo įstaigos turi teisę skolintis, tai yra pasirašyti paskolos sutartis, finansinės nuomos sutartis ir kitus įsipareigojamuosius skolos dokum […]
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS ALGIRDAS BRAZAUSKAS
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS PROFESINIO MOKYMO ĮSTATYMO 40 STRAIPSNIO PAPILDYMO ĮSTATYMAS
2.
Lietuvos Respublikos Seimas, Įstatymas
PROFESINIO MOKYMO ĮSTATYMO 40 STRAIPSNIO PAKEITIMO IR 41 STRAIPSNIO PRIPAŽINIMO NETEKUSIU GALIOS ĮSTATYMAS
3.
Lietuvos Respublikos Seimas, Įstatymas
PROFESINIO MOKYMO ĮSTATYMO 40 STRAIPSNIO PAKEITIMO ĮSTATYMAS
4.
Lietuvos Respublikos Seimas, Įstatymas
PROFESINIO MOKYMO ĮSTATYMO PAKEITIMO ĮSTATYMAS
Nauja įstatymo redakcija
Šis įstatymas, išskyrus 2 straipsnį, įsigalioja nuo 2008 m. sausio 1 d.
Įstatymo įgyvendinimo pakeitimai:
Lietuvos Respublikos Seimas, Įstatymas
PROFESINIO MOKYMO ĮSTATYMO PAKEITIMO ĮSTATYMO 2 STRAIPSNIO PAKEITIMO ĮSTATYMAS
5.
Lietuvos Respublikos Seimas, Įstatymas
PROFESINIO MOKYMO ĮSTATYMO 7, 9, 10, 11, 12, 18, 19, 21, 22, 23, 25, 28 IR 31 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
6.
Lietuvos Respublikos Seimas, Įstatymas
PROFESINIO MOKYMO ĮSTATYMO 2, 6, 10, 11, 12, 13, 14, 18, 19, 21, 22, 23, 24, 27, 28, 31, 33 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO, ĮSTATYMO PAPILDYMO 12(1) STRAIPSNIU IR 26 S […]
Šis įstatymas, išskyrus 20 straipsnį, įsigalioja 2010 m. liepos 1 d.
7.
Lietuvos Respublikos Seimas, Įstatymas
PROFESINIO MOKYMO ĮSTATYMO 6, 7, 11, 14, 18, 22, 23, 28 IR 31 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šis įstatymas, išskyrus šio straipsnio 2 dalį, įsigalioja 2011 m. rugsėjo 1 d.
8.
Lietuvos Respublikos Seimas, Įstatymas
PROFESINIO MOKYMO ĮSTATYMO 19 STRAIPSNIO PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šis įstatymas, išskyrus 2 straipsnio 2 dalį, įsigalioja 2014 m. rugsėjo 1 d.
9.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS PROFESINIO MOKYMO ĮSTATYMO NR. VIII-450 22, 23, 24, 31 STRAIPSNIŲ PAKEITIMO IR ĮSTATYMO PAPILDYMO 23-1 STRAIPSNIU ĮSTATYMAS
Šis įstatymas, išskyrus 6 straipsnio 2 dalį, įsigalioja 2014 m. rugsėjo 1 d.
10.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS PROFESINIO MOKYMO ĮSTATYMO NR. VIII-450 12-1 STRAIPSNIO PAKEITIMO ĮSTATYMAS
11.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS PROFESINIO MOKYMO ĮSTATYMO NR. VIII-450 14, 22, 23-1, 31 IR 32 STRAIPSNIŲ PAKEITIMO IR ĮSTATYMO PAPILDYMO 23-2 STRAIPSNIU ĮSTATYMAS
Šis įstatymas įsigalioja 2015 m. rugsėjo 1 d.
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos profesinio mokymo įstatymo Nr. VIII-450 papildymo 34 straipsniu įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos profesinio mokymo įstatymo Nr. VIII-450 pakeitimo įstatymas
3.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos profesinio mokymo įstatymo Nr. VIII-450 pakeitimo įstatymo Nr. XIII-888 1 ir 2 straipsnių pakeitimo įstatymas
4.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos profesinio mokymo įstatymo Nr. VIII-450 pakeitimo įstatymo Nr. XIII-888 1 straipsnio pakeitimo įstatymas
5.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos profesinio mokymo įstatymo Nr. VIII-450 18, 26, 28 ir 29 straipsnių pakeitimo įstatymas
6.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos profesinio mokymo įstatymo Nr. VIII-450 2, 6, 7, 10, 12, 13, 14, 15, 17, 18, 19, 20, 22, 23, 25, 26, 27, 31, 32, 36, 40 ir 41 straipsnių pakeitimo įs […]
7.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos profesinio mokymo įstatymo Nr. VIII-450 14 straipsnio pakeitimo įstatymas
8.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos profesinio mokymo įstatymo Nr. VIII-450 36 ir 38 straipsnių pakeitimo įstatymas
9.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos profesinio mokymo įstatymo Nr. VIII-450 38 straipsnio pakeitimo įstatymas
10.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos profesinio mokymo įstatymo Nr. VIII-450 17 straipsnio pakeitimo įstatymas
11.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos profesinio mokymo įstatymo Nr. VIII-450 37 straipsnio pakeitimo įstatymas
12.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos profesinio mokymo įstatymo Nr. VIII-450 18 ir 19 straipsnių pakeitimo ir Įstatymo papildymo 23-1 straipsniu įstatymas
13.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos profesinio mokymo įstatymo Nr. VIII-450 15, 18, 21, 26, 28, 29, 36, 37 ir 38 straipsnių pakeitimo įstatymas
14.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos profesinio mokymo įstatymo Nr. VIII-450 2, 6, 7, 13, 14, 17, 18, 20, 23, 26, 28, 29, 32, 33, 35, 36, 38, 39 straipsnių pakeitimo ir 11 straipsnio pri […]
15.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos profesinio mokymo įstatymo Nr. VIII-450 33 straipsnio pakeitimo įstatymas
16.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos profesinio mokymo įstatymo Nr. VIII-450 40 straipsnio pakeitimo įstatymas
17.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos profesinio mokymo įstatymo Nr. VIII-450 17 straipsnio pakeitimo įstatymas
18.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos profesinio mokymo įstatymo Nr. VIII-450 2, 6, 7, 13, 14, 17, 18, 20, 23, 26, 28, 29, 32, 33, 35, 36, 38, 39 straipsnių pakeitimo ir 11 straipsnio pri […]
19.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos profesinio mokymo įstatymo Nr. VIII-450 15, 18, 28 ir 37 straipsnių pakeitimo ir Įstatymo papildymo 29-1 straipsniu įstatymas
20.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos profesinio mokymo įstatymo Nr. VIII-450 13, 14, 25 ir 26 straipsnių pakeitimo įstatymas
21.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos profesinio mokymo įstatymo Nr. VIII-450 2, 13, 14, 17, 36 straipsnių pakeitimo ir Įstatymo papildymo 13-1 straipsniu įstatymas

### 960c6ebff6f4
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2026-05-01: Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas
Register: the cited law is not in force since 2026-05-01.

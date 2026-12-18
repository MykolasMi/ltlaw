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
96 straipsnis. Darbo įstatymų, darbuotojų saugos ir sveikatos norminių teisės aktų pažeidimas
1. Darbuotojų saugos ir sveikatos norminių teisės aktų pažeidimas
užtraukia baudą darbuotojui ar savarankiškai dirbančiam asmeniui nuo trisdešimt iki devyniasdešimt eurų.
>>> 2. Darbo įstatymų, darbuotojų saugos ir sveikatos norminių teisės aktų pažeidimas, išskyrus šio straipsnio [[4 dalyje]] numatytą pažeidimą,
užtraukia baudą darbdaviams fiziniams asmenims, darbdavių juridinių asmenų vadovams ar kitiems atsakingiems asmenims nuo dviejų šimtų keturiasdešimt iki aštuonių šimtų aštuoniasdešimt eurų.
3. Darbuotojų saugos ir sveikatos statybvietėse norminių teisės aktų pažeidimas
užtraukia baudą asmenims, juridinių asmenų vadovams ar kitiems atsakingiems asmenims nuo dviejų šimtų keturiasdešimt iki aštuonių šimtų aštuoniasdešimt eurų.
4. Lietuvos Respublikos darbo kodekso 30 straipsnio pažeidimas, jeigu nebuvo įgyvendintos būtinos priemonės smurto ir priekabiavimo prevencijai užtikrinti ar nebuvo imtasi aktyvių veiksmų pagalbai asmenims, patyrusiems smurtą ar priekabiavimą, suteikti arba nustatomas darbdavio fizinio asmens ar darbdavio juridinio asmens vadovo smurto ar priekabiavimo draudimo pažeidimas,
užtraukia baudą darbdaviams fiziniams asmenims, darbdavių juridinių asmenų vadovams ar kitiems atsakingiems asmenims nuo penkių šimtų iki vieno tūkstančio keturių šimtų eurų.
5. Šio straipsnio 2 ar 3 dalyje numatytas administracinis nusižengimas, jeigu dėl to galėjo įvykti nelaimingas atsitikimas darbe, avarija ar atsirasti kitų sunkių padarinių,
užtraukia baudą nuo vieno tūkstančio iki dviejų tūkstančių eurų.
6. Šio straipsnio 2 ar 3 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą nuo devynių šimtų iki vieno tūkstančio keturių šimtų eurų.
7. Šio straipsnio 4 ar 5 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą nuo vieno tūkstančio keturių šimtų iki trijų tūkstančių eurų.

Cited place: in the same article, shown above.

OLDER EDITION (2024-11-01) of the cited article:
96 straipsnis. Darbo įstatymų, darbuotojų saugos ir sveikatos norminių teisės aktų pažeidimas
1. Darbuotojų saugos ir sveikatos norminių teisės aktų pažeidimas
užtraukia baudą darbuotojui ar savarankiškai dirbančiam asmeniui nuo trisdešimt iki devyniasdešimt eurų.
2. Darbo įstatymų, darbuotojų saugos ir sveikatos norminių teisės aktų pažeidimas
užtraukia baudą darbdaviams fiziniams asmenims, darbdavių juridinių asmenų vadovams ar kitiems atsakingiems asmenims nuo dviejų šimtų keturiasdešimt iki aštuonių šimtų aštuoniasdešimt eurų.
3. Darbuotojų saugos ir sveikatos statybvietėse norminių teisės aktų pažeidimas
užtraukia baudą asmenims, juridinių asmenų vadovams ar kitiems atsakingiems asmenims nuo dviejų šimtų keturiasdešimt iki aštuonių šimtų aštuoniasdešimt eurų.
4. Šio straipsnio 2 ar 3 dalyje numatytas administracinis nusižengimas, dėl kurio galėjo įvykti nelaimingas atsitikimas darbe, avarija ar atsirasti kitų sunkių padarinių,
užtraukia baudą nuo vieno tūkstančio iki dviejų tūkstančių eurų.
5. Šio straipsnio 2 ar 3 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą nuo devynių šimtų iki vieno tūkstančio keturių šimtų eurų.
6. Šio straipsnio 4 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą nuo vieno tūkstančio keturių šimtų iki trijų tūkstančių eurų.

### fd7fecbc4c3e
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „4 dalyje“ veda į  administracinių nusižengimų kodekso patvirtinimo, įsigalioj 96 str. 4 d., bet tekstas, kuris ten buvo 2024-11-01 redakcijoje, dabar yra 96 str. 5 d.
Reference: „4 dalyje“ at 96 str. 2 d.

---

## Lietuvos Respublikos kibernetinio saugumo įstatymas
Citing article, long: the part in question whole, the rest shortened:
38 straipsnis. Duomenų centrų naudojimas
1. Institucijos, įrašytos į Saugiojo tinklo naudotojų sąrašą, išskyrus žvalgybos institucijas ir institucijas, valstybės informacinius išteklius tvarkančias Valstybės inf […]
2. Visų institucijų išlaidos, patirtos dėl savo valdomų valstybės informacinių išteklių ir (ar) jų kopijų laikymo valstybiniuose duomenų centruose arba Lietuvos Respublik […]
3. Valstybinių duomenų centrų sąrašas, techniniai ir organizaciniai reikalavimai, taikomi valstybiniams duomenų centrams ir Lietuvos Respublikoje ar kitose Europos Sąjung […]
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
Respublikos Prezidentė Dalia Grybauskaitė
Lietuvos Respublikos
kibernetinio saugumo įstatymo
1 priedas
YPATINGOS SVARBOS SEKTORIAI
Sektorius
Subsektorius
Subjekto rūšis
Institucija, atsakinga už identifikavimą
1. Energetika
1.1. Elektra
1.1.1. Elektros energetikos įmonės, atliekančios elektros energijos tiekimo funkciją.
Lietuvos Respublikos energetikos ministerija
1.1.2. Elektros energijos skirstomųjų tinklų operatorius.
Energetikos ministerija
1.1.3. Elektros energijos perdavimo sistemos operatorius.
Energetikos ministerija
1.1.4. Elektros energijos gamintojas.
Energetikos ministerija
1.1.5. Paskirtieji elektros energijos rinkos operatoriai, kaip apibrėžta 2019 m. birželio 5 d. Europos Parlamento ir Tarybos reglamento (ES) 2019/943 dėl elektros energij […]
Energetikos ministerija
1.1.6. Elektros energijos rinkos dalyviai, kaip apibrėžta Reglamento (ES) 2019/943 2 straipsnio 25 punkte, teikiantys elektros energijos paklausos telkimo, energijos kaup […]
Energetikos ministerija
1.1.7. Elektromobilių įkrovimo prieigos operatoriai.
Energetikos ministerija
1.2. Centralizuotas šilumos ir vėsumos tiekimas
1.2.1. Centralizuoto šilumos ar vėsumos energijos tiekimo operatoriai.
Energetikos ministerija
1.3. Nafta
1.3.1. Naftotiekį valdanti įmonė.
Energetikos ministerija
1.3.2. Naftos gamybos įmonė.
Naftos perdirbimo įmonė.
Naftą importuojanti įmonė, naftą įvežanti įmonė, naftos atsargas kaupianti įmonė, naftos atsargas tvarkanti įmonė.
Energetikos ministerija
1.3.3. Centrinė naftos produktus ir naftos atsargas kaupianti ir tvarkanti organizacija.
Energetikos ministerija
1.4. Dujos
1.4.1. Gamtinių dujų tiekimo įmonė.
Energetikos ministerija
1.4.2. Gamtinių dujų skirstymo sistemos operatorius.
Energetikos ministerija
1.4.3. Gamtinių dujų perdavimo sistemos operatorius.
Energetikos ministerija
1.4.4. Gamtinių dujų laikymo sistemos operatorius.
Energetikos ministerija
1.4.5. Suskystintų gamtinių dujų sistemos operatorius.
Energetikos ministerija
1.4.6. Gamtinių dujų įmonė.
Energetikos ministerija
1.4.7. Gamtinių dujų perdirbimo ir apdorojimo įrenginių operatoriai.
Energetikos ministerija
1.5. Vandenilis
1.5.1. Vandenilio gamybos, laikymo ir perdavimo operatoriai.
Energetikos ministerija
2. Transportas
2.1. Oro transportas
2.1.1. Oro vežėjai, kaip apibrėžta 2008 m. kovo 11 d. Europos Parlamento ir Tarybos reglamento (EB) Nr. 300/2008 dėl civilinės aviacijos saugumo bendrųjų taisyklių ir pan […]
Lietuvos Respublikos susisiekimo ministerija
2.1.2. Oro uostas, įskaitant 2013 m. gruodžio 11 d. Europos Parlamento ir Tarybos reglamento (ES) Nr. 1315/2013 dėl Sąjungos transeuropinio transporto tinklo plėtros gair […]
Subjektai, eksploatuojantys oro uostuose esančius pagalbinius įrenginius.
Susisiekimo ministerija
2.1.3. Skrydžių valdymo operatoriai, teikiantys skrydžių valdymo paslaugas, kaip apibrėžta 2004 m. kovo 10 d. Europos Parlamento ir Tarybos reglamento (EB) Nr. 549/2004,  […]
Susisiekimo ministerija
2.2. Geležinkelių transportas
2.2.1. Geležinkelių infrastruktūros valdytojas.
Susisiekimo ministerija
2.2.2. Geležinkelių įmonė (vežėjas).
Susisiekimo ministerija
2.2.3. Geležinkelių paslaugų įrenginių operatorius.
Susisiekimo ministerija
2.3. Vandens transportas
2.3.1. Vidaus vandenų, jūrų ir priekrantės keleivinio ir krovininio vandens transporto bendrovės, kaip apibrėžta jūrų transporto atžvilgiu 2004 m. kovo 31 d. Europos Parl […]
Susisiekimo ministerija
2.3.2. Uostus, įskaitant jų uosto įrenginius, kaip apibrėžta Reglamento (EB) Nr. 725/2004 2 straipsnio 11 punkte, valdančios įmonės ir subjektai, vykdantys uostuose esanč […]
Susisiekimo ministerija
2.3.3. Laivų eismo tarnybų operatoriai.
Susisiekimo ministerija
2.4. Kelių transportas
2.4.1. Kelių direkcijos, kaip apibrėžta 2014 m. gruodžio 18 d. Komisijos deleguotojo reglamento (ES) Nr. 2015/962, kuriuo papildomos Europos Parlamento ir Tarybos direkty […]
Susisiekimo ministerija
2.4.2. Intelektinių transporto sistemų operatoriai.
Susisiekimo ministerija
3. Bankininkystė
3.1.1. Kredito įstaigos, kaip apibrėžta 2013 m. birželio 26 d. Europos Parlamento ir Tarybos reglamento (ES) Nr. 575/2013 dėl prudencinių reikalavimų kredito įstaigoms ir […]
Lietuvos Respublikos finansų ministerija
4. Finansų rinkų infrastruktūros objektai
4.1.1. Prekybos vietų operatoriai.
Finansų ministerija
>>> 4.1.2. Pagrindinės sandorio šalys, kaip apibrėžta 2013 m. birželio 26 d. Europos Parlamento ir Tarybos reglamento (ES) Nr. 648/2012 dėl ne biržos išvestinių finansinių priemonių, pagrindinių sandorio šalių ir sandorių duomenų saugyklų 2 straipsnio 1 punkte.
Finansų ministerija
5. Sveikatos priežiūra
5.1.1. Asmens sveikatos priežiūros įstaiga.
Lietuvos Respublikos sveikatos apsaugos ministerija
5.1.2. Europos Sąjungos etaloninės laboratorijos, nurodytos 2022 m. lapkričio 23 d. Europos Parlamento ir Tarybos reglamento (ES) 2022/2371 dėl didelių tarpvalstybinio po […]
Sveikatos apsaugos ministerija
5.1.3. Subjektai, vykdantys vaistų (vaistinių preparatų), mokslinių tyrimų ir kūrimo veiklą.
Sveikatos apsaugos ministerija
5.1.4. Subjektai, gaminantys pagrindinius farmacijos produktus ir farmacijos preparatus, nurodytus Ekonominės veiklos rūšių klasifikatoriaus 2 redakcijos C skirsnio 21 sk […]
Sveikatos apsaugos ministerija
5.1.5. Subjektai, gaminantys medicinos priemones, kurios laikomos ypatingos svarbos ekstremaliosios visuomenės sveikatos situacijos atveju (ypatingos svarbos medicinos pr […]
Sveikatos apsaugos ministerija
6. Geriamasis vanduo
6.1.1. Žmonėms vartoti skirto vandens tiekėjai ir skirstytojai, išskyrus skirstytojus, kuriems žmonėms vartoti skirto vandens skirstymas yra neesminė jų bendrosios kitų p […]
Lietuvos Respublikos aplinkos ministerija
7. Nuotekos
7.1.1. Nuotekas renkančios, šalinančios ar valančios įmonės, išskyrus įmones, kurioms miesto nuotekų, buitinių nuotekų ar pramoninių nuotekų rinkimas, šalinimas ar valyma […]
Aplinkos ministerija
8. Skaitmeninė infrastruktūra
8.1.1. Interneto duomenų srautų mainų taško teikėjai.
Susisiekimo ministerija
8.1.2. Domenų vardų sistemos paslaugų teikėjai.
Lietuvos Respublikos ekonomikos ir inovacijų ministerija
8.1.3. Aukščiausio lygio domenų vardų registravimo paslaugas teikiantys subjektai.
Ekonomikos ir inovacijų ministerija
8.1.4. Debesijos paslaugų teikėjai.
Ekonomikos ir inovacijų ministerija
8.1.5. Duomenų centrų paslaugų teikėjai.
Ekonomikos ir inovacijų ministerija
8.1.6. Paskirstytojo turinio teikimo tinklo teikėjai.
Ekonomikos ir inovacijų ministerija
8.1.7. Patikimumo užtikrinimo paslaugų teikėjai.
Ekonomikos ir inovacijų ministerija
8.1.8. Viešųjų elektroninių ryšių tinklų teikėjai.
Susisiekimo ministerija
8.1.9. Viešųjų elektroninių ryšių paslaugų teikėjai.
Susisiekimo ministerija
9. Informacinių ir ryšių technologijų paslaugų valdymas (paslaugos „verslas verslui“)
9.1.1. Valdomų paslaugų teikėjai.
Ministerijos
9.1.2. Valdomų kibernetinio saugumo paslaugų teikėjai.
Ministerijos
10. Viešasis administravimas
10.1.1. Valstybinio administravimo subjektai.
Lietuvos Respublikos vidaus reikalų ministerija
10.1.2. Regioninio administravimo subjektai ir savivaldybių administravimo subjektai.
Vidaus reikalų ministerija
11. Kosmosas
11.1.1. Lietuvos Respublikos įsteigtos arba privatiems subjektams priklausančios, jų valdomos ir eksploatuojamos antžeminės infrastruktūros operatoriai, kurie remia kosmi […]
Ekonomikos ir inovacijų ministerija
––––––––––––––––
Lietuvos Respublikos
kibernetinio saugumo įstatymo
2 priedas
KITI ITIN SVARBŪS SEKTORIAI
Sektorius
Subsektorius
Subjekto rūšis
Institucija, atsakinga už subjektų identifikavimą
1. Pašto paslaugos
1.1.1. Pašto paslaugos teikėjai.
Lietuvos Respublikos susisiekimo ministerija
2. Atliekų tvarkymas
2.1.1. Atliekų tvarkymo paslaugų teikėjai, išskyrus paslaugų teikėjus, kurių pagrindinė ekonominė veikla nėra atliekų tvarkymas.
Lietuvos Respublikos aplinkos ministerija
3. Cheminių medžiagų gamyba ir platinimas
3.1.1. Chemines medžiagas gaminančios ir chemines medžiagas ar mišinius platinančios įmonės, kaip nurodyta 2006 m. gruodžio 18 d. Europos Parlamento ir Tarybos reglamento […]
Aplinkos ministerija
4. Maisto gamyba, perdirbimas ir platinimas
4.1.1. Maisto verslo įmonės, kaip apibrėžta 2002 m. sausio 28 d. Europos Parlamento ir Tarybos reglamento (EB) Nr. 178/2002, nustatančio maistui skirtų teisės aktų bendru […]
Lietuvos Respublikos žemės ūkio ministerija
5. Gamyba
5.1. Medicinos priemonių ir in vitro diagnostikos medicinos priemonių gamyba
5.1.1. Medicinos priemones, kaip apibrėžta 2017 m. balandžio 5 d. Europos Parlamento ir Tarybos reglamento (ES) 2017/745 dėl medicinos priemonių, kuriuo iš dalies keičiam […]
Lietuvos Respublikos sveikatos apsaugos ministerija
5.2. Kompiuterinių, elektroninių ir optinių gaminių gamyba
5.2.1. Subjektai, vykdantys bet kurią ekonominę veiklą, nurodytą Ekonominės veiklos rūšių klasifikatoriaus 2 redakcijos C skirsnio 26 skyriuje.
Lietuvos Respublikos ekonomikos ir inovacijų ministerija
5.3. Elektros įrangos gamyba
5.3.1. Subjektai, vykdantys bet kurią ekonominę veiklą, nurodytą Ekonominės veiklos rūšių klasifikatoriaus 2 redakcijos C skirsnio 27 skyriuje.
Lietuvos Respublikos energetikos ministerija
5.4. Niekur kitur nepriskirtų mašinų ir įrangos gamyba
5.4.1. Subjektai, vykdantys bet kurią ekonominę veiklą, nurodytą Ekonominės veiklos rūšių klasifikatoriaus 2 redakcijos C skirsnio 28 skyriuje.
Ministerijos
5.5. Motorinių transporto priemonių, priekabų ir puspriekabių gamyba
5.5.1. Subjektai, vykdantys bet kurią ekonominę veiklą, nurodytą Ekonominės veiklos rūšių klasifikatoriaus 2 redakcijos C skirsnio 29 skyriuje.
Susisiekimo ministerija
5.6. Kitos transporto įrangos gamyba
5.6.1. Subjektai, vykdantys bet kurią ekonominę veiklą, nurodytą Ekonominės veiklos rūšių klasifikatoriaus 2 redakcijos C skirsnio 30 skyriuje.
Susisiekimo ministerija
6. Informacinės visuomenės paslaugos
6.1.1. Elektroninių prekyviečių paslaugų teikėjai.
Ekonomikos ir inovacijų ministerija
6.1.2. Paieškos sistemų teikėjai.
Ekonomikos ir inovacijų ministerija
6.1.3. Socialinių tinklų paslaugų platformos teikėjai.
Ekonomikos ir inovacijų ministerija
6.1.4. Elektroninės informacijos prieglobos paslaugų teikėjai.
Ekonomikos ir inovacijų ministerija
7. Moksliniai tyrimai
7.1.1. Mokslinius tyrimus vykdantys subjektai.
Lietuvos Respublikos švietimo, mokslo ir sporto ministerija
–––––––––––––––––––––––
Priedo pakeitimai:
Lietuvos Respublikos
kibernetinio saugumo įstatymo
3 priedas
ĮGYVENDINAMI EUROPOS SĄJUNGOS TEISĖS AKTAI
1. 2019 m. balandžio 17 d. Europos Parlamento ir Tarybos reglamentas (ES) 2019/881 dėl ENISA (Europos Sąjungos kibernetinio saugumo agentūros) ir informacinių ir ryšių te […]
2. 2021 m. gegužės 20 d. Europos Parlamento ir Tarybos reglamentas (ES) 2021/887, kuriuo įsteigiamas Europos kibernetinio saugumo pramonės, technologijų ir mokslinių tyri […]
3. 2022 m. gruodžio 14 d. Europos Parlamento ir Tarybos direktyva (ES) 2022/2555 dėl priemonių aukštam bendram kibernetinio saugumo lygiui visoje Sąjungoje užtikrinti, ku […]
–––––––––––––––––––
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos kibernetinio saugumo įstatymo Nr. XII-1428 19 straipsnio pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos kibernetinio saugumo įstatymo Nr. XII-1428 4, 6 straipsnių pakeitimo ir 7 straipsnio pripažinimo netekusiu galios įstatymas
3.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos kibernetinio saugumo įstatymo Nr. XII-1428 1, 2, 4, 6, 10, 15, 16, 18 straipsnių pakeitimo, 8 straipsnio pripažinimo netekusiu galios ir Įstatymo pap […]
4.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos kibernetinio saugumo įstatymo Nr. XII-1428 pakeitimo įstatymas
5.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos kibernetinio saugumo įstatymo Nr. XII-1428 2, 4, 5 ir 6 straipsnių pakeitimo įstatymas
6.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos kibernetinio saugumo įstatymo Nr. XII-1428 1, 2, 6, 8, 9, 13 straipsnių, V skyriaus pavadinimo, priedo pakeitimo ir Įstatymo papildymo 17 straipsniu  […]
7.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos kibernetinio saugumo įstatymo Nr. XII-1428 2, 8, 10, 12 straipsnių ir priedo pakeitimo įstatymas
8.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos kibernetinio saugumo įstatymo Nr. XII-1428 13 straipsnio pakeitimo ir Įstatymo papildymo 13-1 straipsniu įstatymas
9.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos kibernetinio saugumo įstatymo Nr. XII-1428 1, 2, 5, 6, 8, 12 straipsnių pakeitimo ir Įstatymo papildymo VII skyriumi įstatymas
10.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos kibernetinio saugumo įstatymo Nr. XII-1428 pakeitimo įstatymas
11.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos kibernetinio saugumo įstatymo Nr. XII-1428 31 straipsnio pakeitimo įstatymas
12.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos kibernetinio saugumo įstatymo Nr. XII-1428 2, 11, 12, 13, 19, 23, 28, 30, 31, 38 straipsnių ir 2, 3 priedų pakeitimo įstatymas

### xe0670f96c93
Tool says: the date of a cited EU act differs from other citations.
Details: cituojamo akto data ar numeris nesutampa | cited: 2013-06-26, key: ['EU', 'reglament', '648/2012'], issuer: sandorio šalys kaip apibrėžta, dates: {'2012-07-04': 15, '2013-06-26': 2}

---

## LIETUVOS RESPUBLIKOS VIEŠOJO SEKTORIAUS ATSKAITOMYBĖS ĮSTATYMO NR. X-1212 1, 2, 16, 19, 20, 22, 23, 30, 31, 32, 33 IR 35 STRAIPSNIŲ, SEPTINTOJO SKIRSNIO PAVADIN
Citing article, whole:
1 straipsnis. 1 straipsnio pakeitimas
Pakeisti 1 straipsnį ir jį išdėstyti taip:
„1 straipsnis. Įstatymo paskirtis ir taikymas
1. Šis įstatymas nustato viešojo sektoriaus subjektų finansinių ataskaitų rinkinio, biudžeto vykdymo ataskaitų rinkinio ir metinės veiklos ataskaitos parengimo reikalavimus ir atsakomybę už jų parengimą, pateikimą ir paskelbimą.
2. Šis įstatymas taikomas viešojo sektoriaus subjektams. Juridiniai asmenys, kurių akcininkai (dalininkai) yra viešojo sektoriaus subjektai, ir valstybės bei savivaldybių įmonės savo finansinių ataskaitų rinkinius ir metinius pranešimus ar veiklos ataskaitas, parengtus ir patvirtintus pagal jų finansinę atskaitomybę reglamentuojančius teisės aktus, teikia tiems viešojo sektoriaus subjektams, kurie šiuose juridiniuose asmenyse įgyvendina savininko (dalininko) teises ir pareigas.
3. Šio įstatymo šeštasis skirsnis netaikomas Valstybinio socialinio draudimo fondui, Privalomojo sveikatos draudimo fondui ir šių fondų administravimo įstaigoms.
>>> 4. Išteklių fondų tvarkytojai, Lietuvos Respublikos investicijų įstatyme nurodytų fondų fondų arba finansinių priemonių, kai fondų fondas nesteigiamas (toliau – fondų fondai), valdytojai, kurie nėra viešojo sektoriaus subjektai, tvarkydami išteklių fondo, fondų fondo apskaitą, turi tokias pačias pareigas pagal šį įstatymą kaip išteklių fondų tvarkytojai, fondų fondų valdytojai, kurie yra viešojo sektoriaus subjektai. Jeigu fondų fondų valdytojos yra tarptautinės finansų institucijos, fondų fondų valdytojų pareigas pagal šį įstatymą turi viešojo sektoriaus subjektai, iš kurių asignavimų daromi piniginiai įnašai į fondų fondą.
5. Jeigu šiame įstatyme nenustatyta kitaip, fondų fondams šio įstatymo nuostatos mutatis mutandis taikomos kaip išteklių fondams.“

### x0b8fead6e17
Tool says: the same word twice.
Details: pasikartojantis žodis ar neįmanoma data | word: fondų

### x8018cf5d50e
Tool says: the same word twice.
Details: pasikartojantis žodis ar neįmanoma data | word: fondų

### x944ae27c808
Tool says: the same word twice.
Details: pasikartojantis žodis ar neįmanoma data | word: fondų

### x68bc8fff7c6
Tool says: the same word twice.
Details: pasikartojantis žodis ar neįmanoma data | word: fondų

---

## Lietuvos Respublikos tauriųjų metalų ir brangakmenių valstybinės priežiūros įstatymas
Citing article, whole:
9 straipsnis. Ūkio subjektų, kurie verčiasi su tauriaisiais metalais ir brangakmeniais susijusia veikla, sąrašo sudarymas, jo tvarkymas ir atsakomybės ženklo pavyzdžių registravimas
1. Priežiūros institucija sudaro ir tvarko ūkio subjektų, kurie verčiasi su tauriaisiais metalais ir brangakmeniais susijusia veikla, sąrašą (toliau – Ūkio subjektų sąrašas) bei registruoja atsakomybės ženklo pavyzdžius Ūkio subjektų, kurie verčiasi su tauriaisiais metalais ir brangakmeniais susijusia veikla, sąrašo sudarymo ir tvarkymo ir atsakomybės ženklų pavyzdžių registravimo taisyklėse nustatyta tvarka.
2. Priežiūros institucija, gavusi deklaraciją ir atsakomybės ženklo, jeigu ūkio subjektas privalo jį turėti, pavyzdžius, ne vėliau kaip kitą darbo dieną įrašo ūkio subjektą į Ūkio subjektų sąrašą, išskyrus ūkio subjektą, kuris su tauriaisiais metalais ir brangakmeniais susijusią veiklą vykdo vieną kartą.
3. Priežiūros institucija Ūkio subjektų sąrašą skelbia savo interneto svetainėje. Ūkio subjektų sąraše skelbiama ši informacija:
1) ūkio subjekto juridinio asmens, užsienio juridinio asmens ar organizacijos, neturinčios juridinio asmens statuso, ar jo (jos) padalinio pavadinimas arba fizinio asmens vardas ir pavardė;
2) ūkio subjekto įrašymo į Ūkio subjektų sąrašą data;
3) data, kai ūkio subjektas įgijo (arba įgis, jeigu deklaracijoje nurodė vėlesnę su tauriaisiais metalais ir brangakmeniais susijusios veiklos pradžios datą) teisę vykdyti su tauriaisiais metalais ir brangakmeniais susijusią veiklą;
4) ūkio subjekto su tauriaisiais metalais ir brangakmeniais susijusios veiklos trukmė (ilgalaikė ar laikina). Kai ūkio subjektas veiklą vykdo (arba vykdys, jeigu deklaracijoje nurodė vėlesnę su tauriaisiais metalais ir brangakmeniais susijusios veiklos pradžios datą) laikinai, nurodoma veiklos pabaigos data.
4. Priežiūros institucija sustabdo ūkio subjekto su tauriaisiais metalais ir brangakmeniais susijusią veiklą ir nustato ūkio subjektui:
1) 20 darbo dienų terminą pašalinti šio įstatymo reikalavimų neatitinkančius asmenis iš ūkio subjekto valdymo ar priežiūros organų narių ar naudos gavėjų, kai atsiranda ir (ar) paaiškėja šio įstatymo 8 straipsnio 5 dalyje nurodytos aplinkybės;
2) 5 darbo dienų terminą pateikti patikslintą deklaraciją, kai paaiškėja, kad deklaracijoje nurodyti neteisingi veiklos duomenys, nesusiję su šio įstatymo 8 straipsnio 5 dalyje nurodytomis aplinkybėmis.
>>> 5. Priežiūros institucija priima sprendimą dėl ūkio subjekto su tauriaisiais metalais ir brangakmeniais susijusios veiklos sustabdymo per 5 darbo dienas nuo šio straipsnio [[4 dalyje]] nurodytų veiklos sustabdymo pagrindų atsiradimo dienos.
6. Priežiūros institucija išbraukia ūkio subjektą iš Ūkio subjektų sąrašo:
1) ūkio subjektui pateikus prašymą išbraukti jį iš Ūkio subjektų sąrašo;
2) ūkio subjektui (juridiniam asmeniui, užsienio juridiniam asmeniui ar organizacijai, neturinčiai juridinio asmens statuso, ar jo (jos) padaliniui) pasibaigus likvidavimo būdu arba nutraukus jo veiklą;
3) pasibaigus ūkio subjekto laikinai vykdomos su tauriaisiais metalais ir brangakmeniais susijusios veiklos laikotarpiui;
4) ūkio subjektui (fiziniam asmeniui) mirus;
5) paaiškėjus, kad deklaracijoje nurodyti neteisingi duomenys apie šio įstatymo 8 straipsnio 5 dalyje nurodytas aplinkybes;
6) atsiradus ir (ar) paaiškėjus šio įstatymo 8 straipsnio 5 dalyje nurodytoms aplinkybėms, jeigu ūkio subjektas per šio straipsnio 4 dalies 1 punkte nustatytą terminą nepašalina šio įstatymo reikalavimų neatitinkančių asmenų iš ūkio subjekto valdymo ar priežiūros organų narių ar naudos gavėjų;
7) paaiškėjus, kad deklaracijoje buvo nurodyti neteisingi veiklos duomenys, nesusiję su šio įstatymo 8 straipsnio 5 dalyje nurodytomis aplinkybėmis, jeigu ūkio subjektas per šio straipsnio 4 dalies 2 punkte nustatytą terminą nepateikia patikslintos deklaracijos.
7. Priežiūros institucija ne vėliau kaip kitą darbo dieną nuo šio straipsnio 6 dalyje nurodytų aplinkybių paaiškėjimo dienos, išskyrus atvejus, kai ūkio subjekto prašyme išbraukti jį iš Ūkio subjektų sąrašo nurodyta vėlesnė data, išbraukia ūkio subjektą iš Ūkio subjektų sąrašo ir apie tai jį informuoja. Ūkio subjektui pateikus prašymą išbraukti jį iš Ūkio subjektų sąrašo vėlesne data, priežiūros institucija prašyme nurodytą dieną išbraukia ūkio subjektą iš Ūkio subjektų sąrašo ir apie tai jį informuoja.
8. Ūkio subjektas, išbrauktas iš Ūkio subjektų sąrašo, praranda teisę vykdyti su tauriaisiais metalais ir brangakmeniais susijusią veiklą.

Cited place: in the same article, shown above.

OLDER EDITION (2021-07-01) of the cited article:
9 straipsnis. Ūkio subjektų, kurie verčiasi su tauriaisiais metalais ir brangakmeniais susijusia veikla, sąrašo sudarymas, jo tvarkymas ir atsakomybės ženklo pavyzdžių registravimas
1. Priežiūros institucija sudaro ir tvarko Ūkio subjektų, kurie verčiasi su tauriaisiais metalais ir brangakmeniais susijusia veikla, sąrašą (toliau – Ūkio subjektų sąrašas) bei registruoja atsakomybės ženklo pavyzdžius Ūkio subjektų, kurie verčiasi su tauriaisiais metalais ir brangakmeniais susijusia veikla, sąrašo sudarymo ir tvarkymo ir atsakomybės ženklų pavyzdžių registravimo taisyklėse nustatyta tvarka.
2. Priežiūros institucija, gavusi ūkio subjekto deklaraciją, ne vėliau kaip kitą darbo dieną įrašo ūkio subjektą į Ūkio subjektų sąrašą, išskyrus ūkio subjektą, kuris su tauriaisiais metalais ir brangakmeniais susijusią veiklą vykdo vieną kartą.
3. Priežiūros institucija Ūkio subjektų sąrašą skelbia savo interneto svetainėje. Ūkio subjektų sąraše skelbiama ši informacija:
1) ūkio subjekto juridinio asmens, užsienio juridinio asmens ar organizacijos, neturinčios juridinio asmens statuso, ar jo (jos) padalinio pavadinimas arba fizinio asmens vardas ir pavardė;
2) ūkio subjekto įrašymo į Ūkio subjektų sąrašą data;
3) data, kai ūkio subjektas įgijo (arba įgis, jeigu deklaracijoje nurodė vėlesnę su tauriaisiais metalais ir brangakmeniais susijusios veiklos pradžios datą) teisę vykdyti su tauriaisiais metalais ir brangakmeniais susijusią veiklą;
4) ūkio subjekto su tauriaisiais metalais ir brangakmeniais susijusios veiklos trukmė (ilgalaikė ar laikina). Kai ūkio subjektas veiklą vykdo (arba vykdys, jeigu deklaracijoje nurodė vėlesnę su tauriaisiais metalais ir brangakmeniais susijusios veiklos pradžios datą) laikinai, nurodoma veiklos pabaigos data.
4. Priežiūros institucija ūkio subjektą iš Ūkio subjektų sąrašo išbraukia:
1) ūkio subjektui pateikus prašymą išbraukti jį iš Ūkio subjektų sąrašo;
2) ūkio subjektui (juridiniam asmeniui, užsienio juridiniam asmeniui ar organizacijai, neturinčiai juridinio asmens statuso, ar jo (jos) padaliniui) pasibaigus likvidavimo būdu arba nutraukus jo veiklą;
3) pasibaigus ūkio subjekto laikinai vykdomos su tauriaisiais metalais ir brangakmeniais susijusios veiklos laikotarpiui;
4) ūkio subjektui (fiziniam asmeniui) mirus.
5. Priežiūros institucija ne vėliau kaip kitą darbo dieną nuo šio straipsnio 4 dalyje nurodytų aplinkybių paaiškėjimo dienos, išskyrus atvejus, kai ūkio subjekto prašyme išbraukti jį iš Ūkio subjektų sąrašo nurodyta vėlesnė data, išbraukia ūkio subjektą iš Ūkio subjektų sąrašo ir apie tai jį informuoja. Ūkio subjektui pateikus prašymą išbraukti jį iš Ūkio subjektų sąrašo vėlesne data, priežiūros institucija prašyme nurodytą dieną išbraukia ūkio subjektą iš Ūkio subjektų sąrašo ir apie tai jį informuoja.
6. Ūkio subjektas, išbrauktas iš Ūkio subjektų sąrašo, praranda teisę vykdyti su tauriaisiais metalais ir brangakmeniais susijusią veiklą.

OLDER EDITION (2021-07-01) of the citing provision (9 str. 5 d.):
1. Priežiūros institucija sudaro ir tvarko Ūkio subjektų, kurie verčiasi su tauriaisiais metalais ir brangakmeniais susijusia veikla, sąrašą (toliau – Ūkio subjektų sąrašas) bei registruoja atsakomybės ženklo pavyzdžius Ūkio subjektų, kurie verčiasi su tauriaisiais metalais ir brangakmeniais susijusia veikla, sąrašo sudarymo ir tvarkymo ir atsakomybės ženklų pavyzdžių registravimo taisyklėse nustatyta tvarka.

### 4355d5e68019
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „4 dalyje“ veda į  tauriųjų metalų ir brangakmenių valstybinės priežiūros įsta 9 str. 4 d., bet tekstas, kuris ten buvo 2021-07-01 redakcijoje, dabar yra 9 str. 6 d.
Reference: „4 dalyje“ at 9 str. 5 d.

---

## Lietuvos Respublikos draudimo įstatymas
Citing article, whole:
31^1 straipsnis. Pranešimas apie pažeidimus draudimo ar perdraudimo įmonėje
>>> ¶1 Draudimo ar perdraudimo įmonė turi užtikrinti, kad būtų įdiegtos priemonės, kurios leistų įmonės darbuotojams specialiu, nepriklausomu ir autonomišku kanalu draudimo ar perdraudimo įmonės viduje pranešti apie padarytą ar galimą šio įstatymo, jo įgyvendinamųjų teisės aktų, Reglamento (ES) Nr. 1286/2014 nuostatų pažeidimą. Šioms priemonėms dėl pranešimų apie padarytus ar galimus pažeidimus įdiegti draudimo ar perdraudimo įmonė gali pasitelkti trečiuosius asmenis. Šioms priemonėms taikomi Lietuvos Respublikos Lietuvos banko įstatymo [[43^7 straipsnio 1 dalies 2, 3 ir 4 punktuose]] nustatyti reikalavimai.
¶2 TREČIASIS SKIRSNIS
¶3 DRAUDIMO IR PERDRAUDIMO ĮMONĖS FINANSAI

Cited law (Lietuvos Respublikos Lietuvos banko įstatymas), 43^7 straipsnis today:
43^7 straipsnis. Piniginių baudų išieškojimas
1. Lietuvos banko paskirta piniginė bauda į valstybės biudžetą turi būti sumokėta ne vėliau kaip per 40 dienų nuo dienos, kai asmuo gauna Lietuvos banko sprendimą skirti baudą. Apskundus šį sprendimą, bauda turi būti sumokėta ne vėliau kaip per 40 dienų nuo teismo sprendimo įsiteisėjimo dienos.
2. Jeigu yra motyvuotas asmens prašymas, Lietuvos bankas turi teisę baudos ar jos dalies mokėjimą išdėstyti per laikotarpį iki 2 metų, jeigu asmuo negali laiku sumokėti baudos dėl objektyvių priežasčių.
3. Lietuvos banko sprendimas dėl baudos skyrimo yra vykdomasis dokumentas, vykdomas Lietuvos Respublikos mokesčių administravimo įstatyme ir Lietuvos Respublikos civilinio proceso kodekse nustatyta tvarka. Lietuvos banko sprendimas dėl kitų išieškotinų sumų yra vykdomasis dokumentas, vykdomas Civilinio proceso kodekse nustatyta tvarka. Lietuvos banko sprendimas dėl kitų išieškotinų sumų gali būti pateikiamas vykdyti ne vėliau kaip per 3 metus nuo jo priėmimo dienos.

### b123629b5e4d
Tool says: the cited place does not exist in the other law.
Details: „43^7 straipsnio 1 dalies 2, 3 ir 4 punktuose“ → Lietuvos Respublikos Lietuvos banko įstatymas 43^7 str. 1 d. 2 p.
Reference: „43^7 straipsnio 1 dalies 2, 3 ir 4 punktuose“ at 31^1 str. 1 d.

### 624480a04e47
Tool says: the cited place does not exist in the other law.
Details: „43^7 straipsnio 1 dalies 2, 3 ir 4 punktuose“ → Lietuvos Respublikos Lietuvos banko įstatymas 43^7 str. 1 d. 3 p.
Reference: „43^7 straipsnio 1 dalies 2, 3 ir 4 punktuose“ at 31^1 str. 1 d.

### 2568df3df696
Tool says: the cited place does not exist in the other law.
Details: „43^7 straipsnio 1 dalies 2, 3 ir 4 punktuose“ → Lietuvos Respublikos Lietuvos banko įstatymas 43^7 str. 1 d. 4 p.
Reference: „43^7 straipsnio 1 dalies 2, 3 ir 4 punktuose“ at 31^1 str. 1 d.

---

## Lietuvos Respublikos baudžiamojo kodekso, patvirtinto 2000 m. rugsėjo 26 d. įstatymu Nr. VIII-1968, Baudžiamojo proceso kodekso, patvirtinto 2002 m. kovo 14 d. 
Citing article, whole:
2 straipsnis. Pagrindinės Įstatymo sąvokos
1. Bausmių vykdymo kodeksas – Bausmių vykdymo kodeksas, patvirtintas 2002 m. birželio 27 d. įstatymu Nr. IX-994 (Žin., 2002, Nr. 73-3084).
2. Naujasis Baudžiamasis kodeksas – Baudžiamasis kodeksas, patvirtintas 2000 m. rugsėjo 26 d. įstatymu Nr. VIII-1968 (Žin., 2000, Nr. 89-2741).
3. Naujasis Baudžiamojo proceso kodeksas – Baudžiamojo proceso kodeksas, patvirtintas 2002 m. kovo 14 d. įstatymu Nr. IX-785 (Žin., 2002, Nr. 37-1341).
>>> 4. Pataisos darbų kodeksas – Pataisos darbų kodeksas, patvirtintas 1971 m. birželio 15 d. įstatymu Nr. VIII-7 (Žin., 1971, Nr. 20-142), su pakeitimais ir papildymais iki 2003 m. gegužės 1 d.
5. Senasis Baudžiamasis kodeksas – Baudžiamasis kodeksas, patvirtintas 1961 m. birželio 26 d. įstatymu (Žin., 1961, Nr. 18-147), su pakeitimais ir papildymais iki 2003 m. gegužės 1 d.
6. Senasis Baudžiamojo proceso kodeksas – Baudžiamojo proceso kodeksas, patvirtintas 1961 m. birželio 26 d. įstatymu (Žin., 1961, Nr. 18-148), su pakeitimais ir papildymais iki 2003 m. gegužės 1 d.

### xa3cc9fdeb71
Tool says: the date or number of a cited act does not agree with the register.
Details: cituojamo akto data ar numeris nesutampa | cited: 1971-06-15, register: ['1971-07-15'], number: VIII-7

---

## Lietuvos Respublikos vidaus reikalų, Specialiųjų tyrimų tarnybos, valstybės saugumo, krašto apsaugos, prokuratūros, Kalėjimų departamento, jam pavaldžių įstaigų
Citing article, whole:
6 straipsnis. Neišmokėtosios pensijos dalies išmokėjimo tvarka
>>> 1. Neišmokėtoji pensijos dalis pradedama mokėti 2008 m. liepos 1 d. ir baigiama mokėti 2009 m. birželio 31 d.
2. Neišmokėtoji pensijos dalis išmokama vienkartiniais mokėjimais, pervedant pinigus į jos gavėjo sąskaitą Lietuvos teritorijoje esančiame banke.
3. Neišmokėtoji pensijos dalis išmokama be atskiro prašymo, išskyrus šio straipsnio 4 dalyje nurodytus atvejus.
4. Šio įstatymo 3 straipsnio 1 dalyje nurodytiems asmenims, turintiems teisę gauti neišmokėtąją pensijos dalį ir negaunantiems jokios pareigūnų ir karių valstybinės pensijos, taip pat šio įstatymo 3 straipsnio 2 dalyje nurodytiems asmenims neišmokėtoji pensijos dalis Lietuvos Respublikos Vyriausybės nustatyta tvarka išmokama tik jiems pateikus prašymą išmokėti neišmokėtąją pensijos dalį.
5. Prašymai išmokėti neišmokėtąją pensijos dalį turi būti pateikti iki 2008 m. gegužės 1 d. neišmokėtąją pensijos dalį mokančiai institucijai, kuri nurodytu laikotarpiu mokėjo pensiją asmeniui, atitinkančiam šio įstatymo 3 straipsnio 1 dalyje nustatytas sąlygas. Jei pensiją nurodytu laikotarpiu tokiam asmeniui mokėjo kelios institucijos, prašymai išmokėti neišmokėtąją pensijos dalį turi būti pateikti visoms pensiją mokėjusioms institucijoms.
6. Jei kreipėsi keli asmenys, pagal šio įstatymo 3 straipsnio 2 dalį turintys teisę gauti mirusiam asmeniui priklausančią neišmokėtąją pensijos dalį, neišmokėtoji pensijos dalis jiems išmokama lygiomis dalimis.
7. Ginčai dėl neišmokėtosios pensijos dalies išmokėjimo asmenims, turintiems teisę ją gauti pagal šio įstatymo 3 straipsnio 2 dalį, sprendžiami įstatymų nustatyta tvarka.

### x77114565734
Tool says: impossible date.
Details: pasikartojantis žodis ar neįmanoma data | date_text: 2009 m. birželio 31 d.

---

## Civilinis kodeksas
Citing article, whole:
2.131 straipsnis. Teismo taikomos priemonės
1. Jeigu ekspertų ataskaitoje nurodyta, kad juridinio asmens (juridinio asmens valdymo organų ar jų narių) veikla yra netinkama, ir teismas tam pritaria, išklausęs šalių ir šio kodekso 2.130 straipsnyje nurodytų valstybės institucijų nuomones, teismas gali taikyti vieną iš šių priemonių:
1) panaikinti juridinio asmens organų sprendimus;
2) laikinai sustabdyti juridinio asmens valdymo organų narių įgaliojimus ar pašalinti asmenį iš valdymo organų narių;
3) paskirti laikinus juridinio asmens valdymo organų narius;
4) leisti nevykdyti tam tikrų steigimo dokumentų nuostatų;
5) įpareigoti pakeisti tam tikras steigimo dokumentų nuostatas;
6) laikinai perduoti juridinio asmens organo nario balsavimo teisę kitam asmeniui;
7) įpareigoti juridinį asmenį atlikti tam tikrus veiksmus ar jų neatlikti;
8) likviduoti juridinį asmenį ir paskirti likvidatorių.
2. Teismas, paskyręs valdymo organo narį, gali nustatyti jo atlyginimą.
3. Sprendimas likviduoti juridinį asmenį negali būti priimtas, jeigu tai prieštarautų kitų juridinio asmens dalyvių ar darbuotojų interesams arba viešam interesui. Sprendimas panaikinti juridinio asmens organų sprendimus negali būti priimtas, jei yra pasibaigęs šio kodekso ar kitų įstatymų nustatytas ieškinio senaties terminas.
>>> 4. Apie priimtą sprendimą ir jo įsigaliojimą teismas turi nedelsdamas pranešti juridinių asmenų registrui. Šiuo atveju netaikoma šio kodekso [[2.66 straipsnio 5 dalis]].
III dalis
ATSTOVAVIMAS
XI skyrius
BENDROSIOS NUOSTATOS

Cited law (Civilinis kodeksas), 2.66 straipsnis today:
2.66 straipsnis. Juridinių asmenų registro duomenys
1. Juridinių asmenų registre turi būti nurodyti:
1) juridinio asmens pavadinimas;
2) juridinio asmens teisinė forma;
3) juridinio asmens kodas;
4) juridinio asmens buveinė (adresas);
5) juridinio asmens elektroninio pristatymo dėžutės adresas;
6) juridinio asmens organai;
7) juridinio asmens valdymo organų nariai (vardas, pavardė, asmens kodas, korespondencijos adresas);
8) juridinio asmens valdymo organų nariai ir juridinio asmens dalyviai, turintys teisę juridinio asmens vardu sudaryti sandorius, jų teisių ribos;
9) juridinio asmens filialai ir atstovybės (pavadinimai, kodai, buveinės, filialų ir atstovybių valdymo organų nariai);
10) juridinio asmens veiklos apribojimai;
11) juridinio asmens teisinis statusas;
12) juridinio asmens pasibaigimas;
13) juridinio asmens registro duomenų ir dokumentų keitimo datos;
14) juridinio asmens finansiniai metai;
15) Teisės aktų registro objekto identifikacinis kodas, jeigu viešasis juridinis asmuo veikia pagal įstatymą ar valstybės ar savivaldybės institucijos priimtą teisės aktą dėl viešojo juridinio asmens steigimo arba pagal Teisės aktų registre skelbiamus steigimo dokumentus;
16) kiti įstatymų numatyti duomenys.
2. Registruojant juridinius asmenis, kurių dalyviai atsako pagal juridinio asmens prievoles, papildomai turi būti nurodomi juridinio asmens dalyvio fizinio asmens vardas, pavardė, asmens kodas, korespondencijos adresas arba juridinio asmens pavadinimas, teisinė forma, kodas, buveinė.
3. Kai pasikeičia šio straipsnio 1 ir 2 dalyse nurodyti duomenys, taip pat kai pakeičiami steigimo dokumentai, juridinis asmuo privalo (išskyrus šio straipsnio 5 dalyje nurodytus atvejus, kai teismo procesinius dokumentus pateikia teismas) pateikti nustatytos formos prašymą įregistruoti pakeitimus juridinių asmenų registre per trisdešimt dienų nuo pakeitimų padarymo dienos. Kartu su prašymu įregistruoti pakeitimą turi būti pateikti dokumentai, nurodyti šio kodekso 2.64 straipsnio 2 dalies 4 punkte, ir visas pakeisto dokumento tekstas, jei dokumentas keičiamas. Jei viešojo juridinio asmens pakeisti steigimo dokumentai ar jų pakeitimai paskelbti Teisės aktų registre, prašymo įregistruoti pakeitimus juridinių asmenų registre pateikti nereikia. Kai iki pakeitimo steigimo dokumentai Teisės aktų registre neturėjo būti paskelbti ar šio kodekso 2.46 straipsnio 4 dalyje nurodytas teisės aktas pripažįstamas netekusiu galios ir priimamas naujas teisės aktas, juridinių asmenų registrui turi būti pateiktas teisės akto, kuriuo keičiami ar tvirtinami viešojo juridinio asmens steigimo dokumentai, identifikacinis kodas Teisės aktų registre.
4. Įstatymų nustatytais atvejais juridinių asmenų registrui pateikiamas juridinio asmens metinių finansinių ataskaitų rinkinys (metinių konsoliduotųjų finansinių ataskaitų rinkinys) ir (arba) vadovybės ataskaita (konsoliduotoji vadovybės ataskaita) ir, kai taikytina, deklaracija, nurodyta Lietuvos Respublikos įmonių ir įmonių grupių atskaitomybės įstatyme, ar veiklos ataskaita arba metinė ataskaita kiekvienais metais per trisdešimt dienų nuo jų patvirtinimo momento, jei įstatymai nenumato kito termino. Tais atvejais, kai finansinių ataskaitų auditas privalomas pagal įstatymus, kartu su audituotu metinių finansinių ataskaitų rinkiniu (metinių konsoliduotųjų finansinių ataskaitų rinkiniu) turi būti pateikta ir auditoriaus išvada. Kai į vadovybės ataskaitą (konsoliduotąją vadovybės ataskaitą) pagal įstatymus privaloma įtraukti informaciją tvarumo klausimais (konsoliduotąją informaciją tvarumo klausimais) arba pateikti tvarumo ataskaitą (konsoliduotąją tvarumo ataskaitą), kartu su vadovybės ataskaita (konsoliduotąja vadovybės ataskaita) arba tvarumo ataskaita (konsoliduotąja tvarumo ataskaita) turi būti pateikta tvarumo atskaitomybės užtikrinimo išvada ir, kai taikytina, pareiškimas, nurodytas Įmonių ir įmonių grupių atskaitomybės įstatyme. Juridinio asmens mokėjimų valdžios institucijoms ataskaita (konsoliduotoji mokėjimų valdžios institucijoms ataskaita), pelno mokesčio informacijos ataskaita ir, kai taikytina, pareiškimas, nurodytas Įmonių ir įmonių grupių atskaitomybės įstatyme, juridinių asmenų registrui teikiami įstatymų nustatytais atvejais ir tvarka.
5. Lietuvos Respublikos juridinių asmenų nemokumo įstatyme nustatytais atvejais, kai nemokumo procesas vykdomas teismo tvarka, šio straipsnio 1 dalies 11 ir 12 punktuose nurodyti duomenys ir kiti su juridinio asmens teisinio statuso registravimu (išregistravimu) susiję duomenys juridinių asmenų registre registruojami teismo procesinių dokumentų (nutarčių, sprendimų) pagrindu.
6. Šio straipsnio 1 dalies 1–8 ir 12 punktuose išvardytų duomenų, taip pat steigimo dokumentų pakeitimai įsigalioja tik nuo jų įregistravimo juridinių asmenų registre dienos, išskyrus įstatymų numatytas išimtis.
7. Juridinių asmenų registro tvarkytojui teikiamuose dokumentuose neturi būti nurodyta asmens duomenų, kurių pateikimo juridinių asmenų registrui nenumato šis kodeksas ar kiti įstatymai.
8. Asmens duomenys juridinių asmenų registre tvarkomi asmens tapatybės nustatymo, registro objekto registravimo, registro duomenų teikimo ir registro objektų apskaitos tikslais.

OLDER EDITION (2015-01-01) of the cited article:
2.66 straipsnis. Juridinių asmenų registro duomenys
1. Juridinių asmenų registre turi būti nurodyti:
1) juridinio asmens pavadinimas;
2) juridinio asmens teisinė forma;
3) juridinio asmens kodas;
4) juridinio asmens buveinė (adresas);
5) juridinio asmens organai;
6) juridinio asmens valdymo organų nariai (vardas, pavardė, asmens kodas, gyvenamoji vieta);
7) juridinio asmens valdymo organų nariai ir juridinio asmens dalyviai, turintys teisę juridinio asmens vardu sudaryti sandorius, jų teisių ribos;
8) juridinio asmens filialai ir atstovybės (pavadinimai, kodai, buveinės, filialų ir atstovybių valdymo organų nariai);
9) juridinio asmens veiklos apribojimai;
10) juridinio asmens teisinis statusas;
11) juridinio asmens pasibaigimas;
12) juridinio asmens registro duomenų ir dokumentų keitimo datos;
13) juridinio asmens finansiniai metai;
14) kiti įstatymų numatyti duomenys.
2. Registruojant juridinius asmenis, kurių dalyviai atsako pagal juridinio asmens prievoles, papildomai turi būti nurodomi juridinio asmens dalyvio fizinio asmens vardas, pavardė, asmens kodas, gyvenamoji vieta arba juridinio asmens pavadinimas, teisinė forma, kodas, buveinė.
3. Kai pasikeičia šio straipsnio 1 ir 2 dalyse nurodyti duomenys, taip pat kai pakeičiami steigimo dokumentai ar kiti šio straipsnio 1 ir 2 dalyse nurodyti duomenys, juridinis asmuo privalo pateikti nustatytos formos prašymą įregistruoti pakeitimus juridinių asmenų registre per trisdešimt dienų nuo pakeitimų padarymo dienos. Kartu su prašymu įregistruoti pakeitimą turi būti pateikti dokumentai, nurodyti šio kodekso 2.64 straipsnio 2 dalies 4 punkte ir visas pakeisto dokumento tekstas, jei dokumentas keičiamas.
4. Įstatymų nustatytais atvejais juridinių asmenų registrui pateikiamas juridinio asmens metinių finansinių ataskaitų rinkinys (metinių konsoliduotųjų finansinių ataskaitų rinkinys) ir (arba) metinis pranešimas (konsoliduotasis metinis pranešimas) ar veiklos ataskaita kiekvienais metais per trisdešimt dienų nuo jų patvirtinimo momento, jei įstatymai nenumato kito termino.
5. Šio straipsnio 1 dalies 1–7 ir 11 punktuose išvardytų duomenų, taip pat steigimo dokumentų pakeitimai įsigalioja tik nuo jų įregistravimo juridinių asmenų registre, išskyrus įstatymų numatytas išimtis.

OLDER EDITION (2015-01-01) of the citing provision (2.131 str. 4 d.):
4. Apie priimtą sprendimą ir jo įsigaliojimą teismas turi nedelsdamas pranešti juridinių asmenų registrui. Šiuo atveju netaikoma šio kodekso 2.66 straipsnio 5 dalis.
III dalis
ATSTOVAVIMAS
XI skyrius
BENDROSIOS NUOSTATOS

### 46ac35f50de8
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „2.66 straipsnio 5 dalis“ veda į  civilinio kodekso patvirtinimo, įsigaliojimo ir įgyvendinim 2.66 str. 5 d., bet tekstas, kuris ten buvo 2015-01-01 redakcijoje, dabar yra 2.66 str. 6 d.
Reference: „2.66 straipsnio 5 dalis“ at 2.131 str. 4 d.

---

## Lietuvos Respublikos gyventojų pajamų mokesčio įstatymas
Citing article, whole:
23 straipsnis. Pajamų mokesčio iš A klasės pajamų apskaičiavimo, išskaičiavimo ir sumokėjimo tvarka
1. Nuolatinis Lietuvos gyventojas, Lietuvos vienetas, nuolatinė buveinė arba nenuolatinis Lietuvos gyventojas, vykdantis individualią veiklą per nuolatinę bazę, kaip mokestį išskaičiuojantys asmenys išmokėdami išmokas, pagal mokesčio mokėjimo tvarką priskiriamas gyventojo A klasės pajamoms, privalo apskaičiuoti, išskaičiuoti ir sumokėti į biudžetą šio Įstatymo nustatytą pajamų mokestį, jeigu šios išmokos pagal šio Įstatymo nuostatas nėra priskiriamos neapmokestinamosioms pajamoms. Jei su darbo santykiais arba jų esmę atitinkančiais santykiais susijusios išmokos už atitinkamą mokestinio laikotarpio mėnesį mokamos dalimis, tai pajamų mokestis išskaičiuojamas išmokant paskutinę šios išmokos dalį (nuo bendros už tą mėnesį išmokėtų dalių sumos), išskyrus su darbo santykiais arba jų esmę atitinkančiais santykiais susijusias išmokas, išmokamas už atitinkamo mokestinio laikotarpio gruodžio mėnesį, kai pajamų mokestis turi būti apskaičiuotas nuo per tą mėnesį išmokėtų dalių sumos, jeigu paskutinė išmokos dalis bus išmokėta vėliau negu to mėnesio paskutinę dieną. Jeigu paskutinė su darbo santykiais arba jų esmę atitinkančiais santykiais susijusi išmokos už atitinkamą mokestinio laikotarpio mėnesį dalis neišmokėta per 10 darbo dienų tam mėnesiui pasibaigus, tai pajamų mokestis turi būti apskaičiuotas nuo per tą mėnesį išmokėtų dalių sumos.
2. Kai gyventojas pateikia laisvos formos prašymą mokestį išskaičiuojančiam asmeniui dėl NPD taikymo ir pagal šio Įstatymo 20 straipsnio nuostatas tokiam gyventojui mokestiniu laikotarpiu gali būti taikomas NPD, tai jam priklausantį NPD mokestį išskaičiuojantis asmuo atima skaičiuodamas apmokestinamąsias su darbo santykiais arba jų esmę atitinkančiais santykiais susijusias pajamas šio Įstatymo 20 straipsnio nustatyta tvarka.
3. Nuolatinis Lietuvos gyventojas, Lietuvos vienetas, nuolatinė buveinė arba nenuolatinis Lietuvos gyventojas, vykdantis individualią veiklą per nuolatinę bazę, kaip mokestį išskaičiuojantys asmenys nuo išmokų, pagal mokesčio mokėjimo tvarką priskiriamų gyventojo A klasės pajamoms, išmokėtų iki atitinkamo mokestinio laikotarpio mėnesio 15 dienos, išskaičiuotą pajamų mokestį privalo sumokėti į biudžetą iki to paties mėnesio 15 dienos, o nuo išmokų, išmokėtų po atitinkamo mokestinio laikotarpio mėnesio 15 dienos, išskaičiuotas pajamų mokestis turi būti sumokėtas iki to paties mėnesio paskutinės dienos.
>>> 4. Jei mokestį išskaičiuojantis asmuo su darbo santykiais arba jų esmę atitinkančiais santykiais susijusias išmokas už atitinkamą mokestinio laikotarpio mėnesį moka dalimis ir per tą atitinkamo mokestinio laikotarpio mėnesį išmoka visą išmoką, tai šio straipsnio 1 dalyje nustatyta tvarka išskaičiuotą pajamų mokestį mokestį išskaičiuojantis asmuo privalo sumokėti į biudžetą iki to mėnesio 15 dienos (jeigu paskutinė išmokos dalis išmokėta iki to mėnesio 15 dienos) arba iki to mėnesio paskutinės dienos (jeigu paskutinė išmokos dalis išmokėta po to mėnesio 15 dienos).
>>> 5. Jei mokestį išskaičiuojantis asmuo su darbo santykiais arba jų esmę atitinkančiais santykiais susijusias išmokas už atitinkamą mokestinio laikotarpio mėnesį moka dalimis ir paskutinė išmokos dalis išmokėta per mėnesio, einančio po mėnesio, už kurį mokamos su darbo santykiais arba jų esmę atitinkančiais santykiais susijusios pajamos, 10 darbo dienų, tai šio straipsnio 1 dalyje nustatyta tvarka išskaičiuotą pajamų mokestį mokestį išskaičiuojantis asmuo privalo sumokėti į biudžetą iki mėnesio, kurį išmokėta paskutinė išmokos dalis, 15 dienos, išskyrus su darbo santykiais arba jų esmę atitinkančiais santykiais susijusias išmokas, išmokamas už atitinkamo mokestinio laikotarpio gruodžio mėnesį, kai pajamų mokestis nuo per tą mėnesį išmokėtų dalių sumos turi būti sumokėtas į biudžetą iki atitinkamo mokestinio laikotarpio gruodžio mėnesio paskutinės dienos, jeigu paskutinė išmokos dalis išmokėta vėliau negu to mėnesio paskutinę dieną.
>>> 6. Jei mokestį išskaičiuojantis asmuo su darbo santykiais arba jų esmę atitinkančiais santykiais susijusias išmokas už atitinkamą mokestinio laikotarpio mėnesį moka dalimis ir paskutinė išmokos dalis neišmokėta per mėnesio, einančio po mėnesio, už kurį mokamos su darbo santykiais arba jų esmę atitinkančiais santykiais susijusios pajamos, 10 darbo dienų, tai laikoma, kad šio straipsnio 1 dalyje nustatyta tvarka išskaičiuotą pajamų mokestį mokestį išskaičiuojantis asmuo privalėjo sumokėti į biudžetą iki mėnesio, už kurį mokamos su darbo santykiais arba jų esmę atitinkančiais santykiais susijusios pajamos, 15 dienos (jeigu paskutinė išmoka išmokėta iki to mėnesio 15 dienos) arba iki to mėnesio paskutinės dienos (jeigu paskutinė išmoka išmokėta po to mėnesio 15 dienos).
7. Apskaičiuojant pajamų mokestį nuo išmokamos išmokos, pagal pajamų mokesčio mokėjimo tvarką priskiriamos gyventojo A klasės pajamoms, šio Įstatymo 6 straipsnyje nustatyti tarifai taikomi atsižvelgiant tik į tos išmokamos išmokos dydį. Kai išmokos, pagal pajamų mokesčio mokėjimo tvarką priskiriamos gyventojo A klasės pajamoms, iš to paties mokestį išskaičiuojančio asmens gaunamos periodiškai, gyventojo prašymu mokestį išskaičiuojantis asmuo šio Įstatymo 6 straipsnyje nustatytus tarifus taiko, atsižvelgdamas į bendrą per mokestinį laikotarpį gyventojui to išskaičiuojančio asmens išmokėtą ir (ar) planuojamą išmokėti išmokų sumą.

### xc1b239841e6
Tool says: the same word twice.
Details: pasikartojantis žodis ar neįmanoma data | word: mokestį

### xf51d3f3c7e2
Tool says: the same word twice.
Details: pasikartojantis žodis ar neįmanoma data | word: mokestį

### xae0900360c7
Tool says: the same word twice.
Details: pasikartojantis žodis ar neįmanoma data | word: mokestį

---

## Lietuvos Respublikos pinigų plovimo ir teroristų finansavimo prevencijos įstatymas
Citing article, whole:
19 straipsnis. Informacijos saugojimas
1. Finansų įstaigos ir kiti įpareigotieji subjektai privalo pildyti šio įstatymo 16 straipsnio 1 dalyje nurodytų pranešimų bei įtartinų piniginių operacijų ir sandorių registracijos žurnalą.
2. Finansų įstaigos privalo pildyti šio įstatymo 9 straipsnio 1 dalies 2–5 punktuose nurodytų kliento atliktų piniginių operacijų žurnalą, išskyrus atvejus, kai finansų įstaigos klientas yra kita finansų įstaiga arba kitos Europos Sąjungos valstybės narės finansų įstaiga.
3. Asmenys, kurie verčiasi ūkine komercine veikla, apimančia prekybą brangakmeniais, tauriaisiais metalais, kilnojamosiomis kultūros vertybėmis, antikvariniais daiktais ar kitu turtu, kurio vertė lygi 10 000 eurų ar ją atitinkančiai sumai užsienio valiuta arba ją viršija, jeigu atsiskaitoma grynaisiais pinigais, privalo pildyti šio įstatymo 9 straipsnio 3 dalyje nurodytų piniginių operacijų žurnalą.
4. Azartinius lošimus organizuojančios bendrovės privalo pildyti šio įstatymo 9 straipsnio 9 dalyje nurodytų asmenų, operacijų ir sandorių registracijos žurnalą.
5. Loterijas organizuojančios bendrovės privalo pildyti šio įstatymo 9 straipsnio 10 dalyje nurodytų asmenų, operacijų ir sandorių registracijos žurnalą.
6. Lietuvos advokatūra privalo pildyti advokatų ar advokatų padėjėjų praneštų jų klientų įtartinų sandorių registracijos žurnalą.
7. Kriptoturto paslaugų teikėjai privalo pildyti šio įstatymo 9 straipsnio 1 dalies 2–6 punktuose nurodytų kliento atliktų piniginių operacijų registracijos žurnalą.
8. Finansų įstaigos ir kiti įpareigotieji subjektai, išskyrus šio straipsnio 3, 4, 5 ir 6 dalyse nurodytus subjektus, taip pat privalo pildyti šio įstatymo 20 straipsnio 1, 2 ir 3 dalyse nurodytų piniginių ir kriptoturto operacijų registracijos žurnalą.
9. Finansų įstaigos ir kiti įpareigotieji subjektai privalo pildyti klientų, su kuriais sandoriai ar dalykiniai santykiai buvo nutraukti šio įstatymo 18 straipsnyje nurodytomis aplinkybėmis ar kitomis su pinigų plovimo ir (ar) teroristų finansavimo prevencijos tvarkos pažeidimais susijusiomis aplinkybėmis, registracijos žurnalą.
10. Registracijos žurnalų duomenys popierine forma arba elektroninėje laikmenoje saugomi 8 metus nuo sandorių ar dalykinių santykių su klientu pabaigos dienos. Registracijos žurnalų pildymo taisykles nustato Finansinių nusikaltimų tyrimo tarnybos direktorius.
11. Kliento tapatybę patvirtinančių dokumentų kopijos, naudos gavėjo tapatybės duomenys, išmokos gavėjo tapatybės duomenys, tiesioginio vaizdo perdavimo (tiesioginės vaizdo transliacijos) įrašas, kiti duomenys, gauti nustatant kliento tapatybę, sąskaitų ir (ar) sutarčių dokumentai (dokumentų originalai arba elektroninės formos dokumentai, išsaugoti elektronine forma vadovaujantis Popierinių dokumentų atrankos ir jų išsaugojimo elektronine forma tvarkos aprašu) turi būti saugomi 8 metus nuo sandorių ar dalykinių santykių su klientu pabaigos dienos.
12. Dalykinių santykių su klientu korespondencija turi būti saugoma 5 metus nuo sandorių ar dalykinių santykių su klientu pabaigos dienos popierine forma arba elektroninėje laikmenoje.
13. Piniginę operaciją ar sandorį patvirtinantys dokumentai ir duomenys ar kiti juridinę galią turintys dokumentai ir duomenys, susiję su piniginių operacijų atlikimu ar sandorių sudarymu, turi būti saugomi 8 metus nuo piniginės operacijos atlikimo ar sandorio sudarymo dienos.
14. Raštai, kuriais įforminami šio įstatymo 17 straipsnyje nurodyti tyrimo rezultatai, saugomi 5 metus popierine forma arba elektroninėje laikmenoje.
>>> 15. Kriptoturto paslaugų teikėjai informaciją, pagal kurią kriptoturto adresą galima susieti su kriptoturto savininko tapatybe, privalo saugoti šio straipsnio [[10 dalyje]] nustatytą terminą.
16. Saugojimo terminai gali būti papildomai pratęsti ne ilgiau kaip 2 metams, kai yra motyvuotas kompetentingos institucijos nurodymas.

Cited place: in the same article, shown above.

OLDER EDITION (2024-05-01) of the cited article:
19 straipsnis. Informacijos saugojimas
1. Finansų įstaigos ir kiti įpareigotieji subjektai privalo tvarkyti šio įstatymo 16 straipsnio 1 dalyje nurodytų pranešimų bei įtartinų piniginių operacijų ir sandorių r […]
2. Finansų įstaigos privalo tvarkyti šio įstatymo 9 straipsnio 1 dalies 2–5 punktuose nurodytų kliento atliktų piniginių operacijų žurnalą, išskyrus atvejus, kai finansų  […]
3. Asmenys, kurie verčiasi ūkine komercine veikla, apimančia prekybą brangakmeniais, tauriaisiais metalais, kilnojamosiomis kultūros vertybėmis, antikvariniais daiktais a […]
4. Azartinius lošimus organizuojančios bendrovės privalo tvarkyti šio įstatymo 9 straipsnio 9 dalyje nurodytų asmenų, operacijų ir sandorių registracijos žurnalą.
5. Loterijas organizuojančios bendrovės privalo tvarkyti šio įstatymo 9 straipsnio 10 dalyje nurodytų asmenų, operacijų ir sandorių registracijos žurnalą.
6. Lietuvos advokatūra privalo tvarkyti advokatų ar advokatų padėjėjų praneštų jų klientų įtartinų sandorių registracijos žurnalą.
6^1. Virtualiųjų valiutų keityklų operatoriai ir depozitinių virtualiųjų valiutų piniginių operatoriai privalo tvarkyti šio įstatymo 9 straipsnio 1 dalies 2–6 punktuose n […]
7. Finansų įstaigos ir kiti įpareigotieji subjektai, išskyrus šio straipsnio 3, 4, 5 ir 6 dalyse nurodytus subjektus, taip pat privalo tvarkyti šio įstatymo 20 straipsnio […]
8. Finansų įstaigos ir kiti įpareigotieji subjektai privalo tvarkyti klientų, su kuriais sandoriai ar dalykiniai santykiai buvo nutraukti šio įstatymo 18 straipsnyje nuro […]
9. Registracijos žurnalų duomenys popierine forma arba elektroninėje laikmenoje saugomi 8 metus nuo sandorių ar dalykinių santykių su klientu pabaigos dienos. Registracij […]
10. Kliento tapatybę patvirtinančių dokumentų kopijos, naudos gavėjo tapatybės duomenys, išmokos gavėjo tapatybės duomenys, tiesioginio vaizdo perdavimo (tiesioginės vaizdo transliacijos) įrašas, kiti duomenys, gauti kliento tapatybės nustatymo metu, sąskaitų ir (ar) sutarčių dokumentai (dokumentų originalai arba elektroninės formos dokumentai, išsaugoti elektronine forma vadovaujantis Popierinių dokumentų atrankos ir jų išsaugojimo elektronine forma tvarkos aprašu) turi būti saugomi 8 metus nuo sandorių ar dalykinių santykių su klientu pabaigos dienos.
11. Dalykinių santykių su klientu korespondencija turi būti saugoma 5 metus nuo sandorių ar dalykinių santykių su klientu pabaigos dienos popierine forma arba elektroninė […]
12. Piniginę operaciją ar sandorį patvirtinantys dokumentai ir duomenys ar kiti juridinę galią turintys dokumentai ir duomenys, susiję su piniginių operacijų atlikimu ar  […]
13. Raštai, kuriais įforminami šio įstatymo 17 straipsnyje nurodyti tyrimo rezultatai, saugomi 5 metus popierine forma arba elektroninėje laikmenoje.
13^1. Virtualiųjų valiutų keityklų operatoriai ir depozitinių virtualiųjų valiutų piniginių operatoriai informaciją, pagal kurią virtualiosios valiutos adresą galima susi […]
14. Saugojimo terminai gali būti papildomai pratęsti ne ilgiau kaip 2 metams, kai yra motyvuotas kompetentingos institucijos nurodymas.

### dc02c88d351e
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „10 dalyje“ veda į  pinigų plovimo ir teroristų finansavimo prevencijos įstatym 19 str. 10 d., bet tekstas, kuris ten buvo 2024-05-01 redakcijoje, dabar yra 19 str. 11 d.
Reference: „10 dalyje“ at 19 str. 15 d.

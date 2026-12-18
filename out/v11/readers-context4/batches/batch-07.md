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

## Lietuvos Respublikos specialiųjų žemės naudojimo sąlygų įstatymas
Citing article, long: the part in question whole, the rest shortened:
69 straipsnis. Specialiosios žemės naudojimo sąlygos gamtiniuose ir kompleksiniuose draustiniuose
1. Gamtiniuose ir kompleksiniuose draustiniuose draudžiama:
1) naikinti ar žaloti reljefo formas;
2) pradėti durpių kasybą, įrengti naujus angliavandenilių (naftos ir (ar) dujų) išteklių tyrimo ir naudojimo gręžinius, karjerus, naudingųjų iškasenų šachtas, vykdyti tie […]
3) rinkti, perkelti į kitą vietą už sklypo ribų, sprogdinti, pjaustyti ar kitaip naikinti didesnius kaip 0,5 kubinio metro riedulius, riedulynuose – visus akmenis; upėse  […]
4) reguliuoti (tvenkti (patvenkti) ir kitais būdais keisti vandens lygį, gylį ir (arba) krantų liniją) upes ir ežerus, natūralų nuotėkį, išskyrus atvejus, kai gavus už ga […]
a) vykdomi gerą vandens telkinio būklę užtikrinantys darbai ir darbai, skirti saugomų rūšių ir buveinių apsaugos priemonėms įgyvendinti;
b) atkuriama erozijos nuardyta kranto linija ir (ar) taikomos kitos priešerozinės kranto apsaugos priemonės, renatūralizuojamos ištiesintų upių vagos;
c) atkuriamas natūralus hidrologinis režimas;
d) užtikrinama nepakitusi valstybės sienos padėtis;
e) vykdomi ekstremaliųjų įvykių ir (ar) avarijų padarinių likvidavimo darbai;
f) vykdomi šios dalies 13 punkto b papunktyje nurodyti darbai;
5) įrengti naujus su draustinio paskirtimi nesusijusius vandens telkinius didelės ir vidutinės tikimybės potvynių grėsmės teritorijose, o kitose gamtinio ar kompleksinio  […]
6) sausinti naujus nemelioruotus žemės plotus, keisti pelkes, kitas šlapynes, smėlynus į kitas žemės naudmenas, rekultivuoti eksploatuotus durpynus į kitas negu pelkė žem […]
7) auginti ir dauginti genetiškai modifikuotus organizmus, augalus ir jų sėklas;
8) naudoti saugomų rūšių individus neturint leidimo ar juos tyčia naikinti arba trikdyti tokiomis formomis, kurios gali sutrukdyti užtikrinti saugomų rūšių palankią apsau […]
9) statyti ir (ar) įrengti sąvartynus, atliekų surinkimo ir saugojimo aikšteles;
10) tiesti antžeminius tranzitinius inžinerinius tinklus, išskyrus tinklus, tiesiamus įgyvendinant ypatingos valstybinės svarbos projektus arba tiesiamus esamų kelių tras […]
11) statyti ir (ar) įrengti aerodromus, oro uostų infrastruktūros statinius ir įrenginius, vėjo elektrines, išskyrus šios dalies 13 punkto a papunktyje nurodytą atvejį;
12) statyti statinius su įrenginiais ir (ar) įrengti įrenginius, kuriems reikalingi taršos integruotos prevencijos ir kontrolės leidimai arba taršos leidimai, išskyrus ka […]
13) vykdyti šiame punkte nurodytą ūkinę ir (ar) kitokią veiklą, jeigu Vyriausybės įgaliotos institucijos nustatyta tvarka priimta išvada, kad planuojama veikla darys reik […]
a) sodyboje ar prie esamų ūkinių pastatų statyti iki 25 metrų aukščio (matuojant iki aukščiausio konstrukcijų taško) vėjo elektrinę;
b) keisti upių ir ežerų krantus, gylį, natūralų upių nuotėkį ar natūralų upių ir ežerų vandens lygį (neįrengiant užtvankų) įgyvendinant ekstremaliųjų įvykių ir (ar) avari […]
c) įveisti didesnius kaip vieno hektaro sodus ar želdinius;
d) atlikti tiesioginius žemės gelmių geologinius tyrimus;
14) neteko galios nuo 2022-07-08;
15) įrengti išorinę reklamą:
a) miestuose, miesteliuose ir (ar) sodybose, išskyrus atvejus, kai reklama susijusi su tuose miestuose, miesteliuose ir (ar) sodybose vykdoma veikla;
b) kaimuose ir viensėdžiuose, išskyrus atvejus, kai reklama susijusi su gamtos ir kultūros vertybėmis, lankomais objektais. Šiems darbams vykdyti turi būti gautas už gamt […]
16) įrengti laukinių žvėrių aptvarus, išskyrus atvejus, kai jie reikalingi gamtotvarkos priemonėms įgyvendinti ir yra numatyti saugomų teritorijų planavimo dokumentuose;
17) įrengti stacionarius medžioklės įrenginius;
18) laikyti ir naudoti apgyvendinimui, nakvynei, maitinimui ar kitiems tikslams vagonėlius ar kitus šiame punkte nurodytai paskirčiai naudojamus kilnojamuosius objektus a […]
a) prie statomų ir (ar) rekonstruojamų statinių jų statybos metu, turint Statybos įstatymo nustatyta tvarka išduotą statybą leidžiantį dokumentą ir kai šie objektai numat […]
b) mokslo ir studijų institucijoms atliekant mokslinius tyrimus;
c) turint savivaldybės mero ar jo įgalioto savivaldybės administracijos direktoriaus išduotą leidimą – viešiesiems renginiams rengti;
Papunkčio pakeitimai:
d) kaip įregistruotų bitynų kilnojamosios bitidės;
e) teisės aktų nustatytose vietose ir laiku vykdant verslinę žvejybą;
f) nepertraukiamai, bet ne ilgiau kaip 30 darbo dienų, rangos būdu nuo spalio 1 d. iki kovo 15 d. vykdant pagrindinius miško kirtimus ir turint leidimą kirsti mišką;
19) statyti statinius, išskyrus statinius, kurių statyba atitinka savivaldybės ir (ar) vietovės lygmens kompleksinio teritorijų planavimo dokumentų ir saugomų teritorijų  […]
a) statomi statiniai, susiję su draustinio steigimo tikslais;
b) statomi statiniai, būtini vykdant veiklą, kuriai taikomos išimtys pagal šio straipsnio nuostatas;
c) statomi sodybos statiniai buvusios sodybos vietoje;
TAR pastaba. 69 straipsnio 1 dalies 19 punkto c papunktis netenka galios 2028-01-01.
Papunkčio pakeitimai:
d) atkuriami kultūros paveldo objektai pagal Nekilnojamojo kultūros paveldo apsaugos įstatymą;
e) statomi statiniai, siekiant užtikrinti valstybės sienos apsaugą, valstybinio jūrų uosto veiklą;
f) statomi sodybos pastatai ir inžineriniai statiniai sodybose;
g) atstatomi identiški buvusių sodybų pastatai ir jų inžineriniai statiniai pirminėse jų stovėjimo vietose;
TAR pastaba. 69 straipsnio 1 dalies 19 punkto g papunktis netenka galios 2028-01-01.
Papunkčio pakeitimai:
20) statesniuose kaip 15 laipsnių natūraliuose šlaituose, taip pat arčiau kaip 50 metrų nuo šių šlaitų viršutinės ir apatinės briaunos:
>>> a) statyti pastatus, išskyrus šios dalies 19 punkto d, e ir g papunkčiuose nurodytus atvejus, kai atkuriama sunykusi urbanistinė struktūra ir naujų pastatų statybos vieta yra įsiterpusi tarp sodybų, kurių pastatai mažesniais atstumais yra pastatyti iki 1993 m. lapkričio 24 d. arba kai statomi gyvenamosios paskirties pastato priklausiniai, sukuriant būdingą sodybos planinę struktūrą;
TAR pastaba. 69 straipsnio 1 dalies 20 punkto a papunkčio redakcija nuo 2028-01-01:
>>> a) statyti pastatus, išskyrus šios dalies 19 punkto d ir e papunkčiuose nurodytus atvejus, kai atkuriama sunykusi urbanistinė struktūra ir naujų pastatų statybos vieta yra įsiterpusi tarp sodybų, kurių pastatai mažesniais atstumais yra pastatyti iki 1993 m. lapkričio 24 d. arba kai statomi gyvenamosios paskirties pastato priklausiniai, sukuriant būdingą sodybos planinę struktūrą;
Papunkčio pakeitimai:
b) didinti esamų pastatų tūrius, išskyrus atvejus, kai sodybose pastatai rekonstruojami Saugomų teritorijų įstatyme nustatytomis sąlygomis arba kai draustinio tvarkymo pl […]
21) vykdyti plynuosius ir atvejinius pagrindinius miško kirtimus sklypuose arba jų dalyse, kuriuose:
a) auga Europos Bendrijos svarbos natūralios buveinės arba saugomos augalų bendrijos, įrašytos į Vyriausybės įgaliotos institucijos patvirtintą Augalų bendrijų raudonosio […]
b) yra pagal Saugomų gyvūnų, augalų ir grybų rūšių įstatymą saugomų augalų, grybų augavietės arba gyvūnų radavietės;
22) neįšalus gruntui vykdyti miškų ūkio darbus, kurių metu pažeidžiama paklotė ir (ar) paviršinis dirvožemio sluoksnis, išskyrus miško atkūrimo ir (ar) įveisimo darbus, s […]
a) auga Europos Bendrijos svarbos natūralios buveinės arba saugomos augalų bendrijos;
b) yra pagal Saugomų gyvūnų, augalų ir grybų rūšių įstatymą griežtai saugomų gyvūnų, augalų ir grybų rūšių augavietės arba radavietės;
23) priskirti žemę mėgėjų sodo teritorijoms ir plėsti esamas mėgėjų sodų teritorijas;
24) įkurti ir plėsti specializuotus gėlininkystės, sodininkystės, šiltnaminės daržininkystės, tvenkininės žuvininkystės ir kitus tokio pobūdžio specializuotus ūkius;
25) įrengti kempingus, stovyklavietes ir poilsiavietes, išskyrus stovyklavietes ir poilsiavietes, numatytas draustinio tvarkymo plane arba prie bendruosiuose ir (ar) spec […]
26) važiuoti ne keliais savaeigėmis motorinėmis transporto priemonėmis, išskyrus atvejus, kai:
a) jas naudoja asmenys savo žemėje arba turėdami kitų žemės savininkų ir valdytojų sutikimą jų valdomoje žemėje statybos, žemės ūkio, miškų ūkio, verslinės žvejybos ar me […]
b) vykdomi žmonių paieškos ir gelbėjimo darbai, ekstremaliųjų įvykių ir (ar) avarijų padarinių likvidavimo darbai, valstybės sienos ir (ar) krašto apsauga, viešosios tvar […]
c) jos naudojamos važiuoti vandens telkinių ledu laikantis specialiųjų žemės naudojimo sąlygų, nustatytų paviršiniams vandens telkiniams;
27) kurti laužus ne tam skirtose vietose;
28) keisti pagrindinę konservacinę ir miškų ūkio žemės naudojimo paskirtį, taip pat paversti miško žemę kitomis naudmenomis, išskyrus Saugomų teritorijų įstatyme nurodytu […]
29) valstybiniuose draustiniuose ir draustiniuose, esančiuose valstybiniuose parkuose, privačios nuosavybės teise priklausantį žemės sklypą dalyti dalimis, jeigu po padal […]
2. Gamtiniuose ir kompleksiniuose draustiniuose, Statybos įstatyme, Teritorijų planavimo įstatyme, Žemės įstatyme arba aplinkos ministro nustatyta tvarka negavus už gamti […]
1) formuoti ir pertvarkyti žemės sklypus;
2) keisti pagrindinę žemės naudojimo paskirtį (išskyrus konservacinę ir miškų ūkio žemės naudojimo paskirtį, kurios keitimas draudžiamas pagal šio straipsnio 1 dalį), žem […]
3) statyti statinius, išskyrus statinius, kurių statyba draudžiama pagal šio straipsnio 1 dalį;
4) rekonstruoti, kapitališkai remontuoti, griauti statinius, keisti pastato (patalpos, patalpų) ar inžinerinio statinio paskirtį, tiesti inžinerinius tinklus;
5) atlikti šio straipsnio 1 dalies 3, 4, 5, 12 punktuose, 15 punkto b papunktyje ir 25 punkte nurodytus darbus;
6) įveisti mišką ne miško žemėje.
3. Už gamtinio ar kompleksinio draustinio apsaugą atsakinga institucija nepritaria atitinkamam žemės valdos arba kitam projektui ar numatomai veiklai, jeigu šio straipsni […]
DEVINTASIS SKIRSNIS
GEOLOGINIUOSE DRAUSTINIUOSE TAIKOMOS SPECIALIOSIOS ŽEMĖS NAUDOJIMO SĄLYGOS

### x2cd1f13a9c6
Tool says: a time limit has passed.
Details: terminas 1993-11-24 ankstesnis už priėmimo datą 2019-06-06 | limit: 1993-11-24, adopted: 2019-06-06
Adopted / register number of the citing law: Lietuvos Respublikos specialiųjų žemės naudojimo sąlygų įstatymas

### x1b6844344d8
Tool says: a time limit has passed.
Details: terminas 1993-11-24 ankstesnis už priėmimo datą 2019-06-06 | limit: 1993-11-24, adopted: 2019-06-06
Adopted / register number of the citing law: Lietuvos Respublikos specialiųjų žemės naudojimo sąlygų įstatymas

---

## Lietuvos Respublikos Konstitucinio Teismo įstatymas
Citing article, whole:
21 straipsnis. Konstitucinio Teismo posėdžių rūšys
>>> ¶1 Konstituciniame Teisme būna organizaciniai, tvarkomieji ir teisminiai posėdžiai. Posėdžius šaukia Konstitucinio Teismo pirmininkas arba jie vyksta Konstitucinio Teismo nustatytu laiku.
¶2 Organizacinių ir tvarkomųjų posėdžių forma yra laisva. Šio įstatymo nustatytais atvejais teisminiai posėdžiai gali vykti ir laisva forma.
¶3 Teisminiuose posėdžiuose nagrinėjamos konkrečios bylos. Šie posėdžiai vyksta pagal šio įstatymo nustatytas procedūras.

### 0a285ed893ff
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos Konstitucinio Teismo įstatymas

---

## Lietuvos Respublikos sveikatos draudimo įstatymas
Citing article, whole:
14 straipsnis. Privalomojo sveikatos draudimo fondo biudžetas
1. Privalomojo sveikatos draudimo fondo biudžetas sudaromas vieniems biudžetiniams metams – nuo sausio 1 dienos iki gruodžio 31 dienos įskaitytinai. Rengiant Privalomojo sveikatos draudimo fondo biudžeto projektą, atsižvelgiama į Lietuvos Respublikos biudžeto sandaros įstatymu ir Lietuvos Respublikos tam tikrų metų biudžeto patvirtinimo įstatymo projektu siūlomą patvirtinti Privalomojo sveikatos draudimo fondo biudžetui paskirstytą agreguoto asignavimų limito dalį.
>>> 2. Privalomojo sveikatos draudimo fondo biudžeto projektą pagal Sveikatos apsaugos ministerijos strateginio planavimo dokumentuose nustatytus sveikatos politikos prioritetus, kurie su Sveikatos apsaugos ministerija aptariami ir suderinami šio straipsnio 4 dalyje nurodytose taisyklėse nustatyta tvarka, rengia Valstybinė ligonių kasa. Privalomojo sveikatos draudimo fondo biudžeto projektą ir Privalomojo sveikatos draudimo fondo biudžeto ateinančių dvejų metų prognozuojamus rodiklius teikia Vyriausybei Sveikatos apsaugos ministerija kartu su Privalomojo sveikatos draudimo tarybos išvada. Vyriausybė apsvarsto atitinkamų metų Privalomojo sveikatos draudimo fondo biudžeto projektą ir Privalomojo sveikatos draudimo fondo biudžeto ateinančių dvejų metų prognozuojamus rodiklius ir ne vėliau kaip likus 75 kalendorinėms dienoms iki biudžetinių metų pabaigos teikia Seimui svarstyti kartu su Lietuvos Respublikos tam tikrų metų valstybės biudžeto patvirtinimo įstatymo projektu. Privalomojo sveikatos draudimo fondo biudžetas tvirtinamas Lietuvos Respublikos įstatymu.
3. Jeigu vykdant Privalomojo sveikatos draudimo fondo biudžetą prisiimti įsipareigojimai pagal tam tikrą jo išlaidų straipsnį viršija Privalomojo sveikatos draudimo fondo biudžeto rodiklių patvirtinimo įstatyme tam straipsniui numatytą tų metų išlaidų sumą ir dėl to negali būti laiku įvykdyti šio fondo įsipareigojimai kreditoriams, mokėjimai šio biudžeto lėšomis gali būti atliekami viršijant šiam išlaidų straipsniui Privalomojo sveikatos draudimo fondo biudžeto rodiklių patvirtinimo įstatymu numatytą šio biudžeto išlaidų sumą, tačiau bendros metinės pagal prisiimtus įsipareigojimus pervestos Privalomojo sveikatos draudimo fondo biudžeto lėšos negali viršyti bendros metinės Privalomojo sveikatos draudimo fondo biudžeto rodiklių patvirtinimo įstatyme numatytos išlaidų sumos, išskyrus šio Įstatymo 15 straipsnio 4 dalyje nurodytą atvejį.
4. Privalomojo sveikatos draudimo fondo biudžeto sudarymo ir vykdymo taisykles tvirtina Vyriausybė.

### 0c456eac3c1f
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Privalomojo sveikatos draudimo taryba“, kuri paskutinį teisės aktą registre priėmė 2002-04-23
Register: „Privalomojo sveikatos draudimo taryba“ adopted 36 acts, the first 1999-02-11, the last 2002-04-23.
Adopted / register number of the citing law: Lietuvos Respublikos sveikatos draudimo įstatymas

---

## LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 PAKEITIMO ĮSTATYMO NR. XII-2512 1 IR 3 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, whole:
29 straipsnis. 1 straipsnyje išdėstyto Lietuvos Respublikos socialinio draudimo pensijų įstatymo 62 straipsnio pakeitimas
Pakeisti 1 straipsnyje išdėstyto Lietuvos Respublikos socialinio draudimo pensijų įstatymo 62 straipsnį ir jį išdėstyti taip:
„62 straipsnis. Kompensacijos už ypatingas darbo sąlygas
>>> 1. Šio įstatymo 3 straipsnio 1 dalies 1 punkte nurodytiems asmenims, kuriems iki 1994 m. gruodžio 31 d. nebuvo paskirta senatvės ar ištarnauto laiko pensija, Lietuvos Respublikos ar personalinė pensija arba po 1995 m. sausio 1 d. – kitų teisės aktų nustatyta nuolatinė kompensacinė išmoka už ypatingas darbo sąlygas, taip pat asmenims, kuriems užsienio valstybėje nebuvo mokama pensija arba kitokia nuolatinio pobūdžio kompensacinė išmoka už darbą ypatingomis sąlygomis ir kurie dirbo šiame straipsnyje nustatytomis ypatingomis sąlygomis, suteikiama teisė gauti kas mėnesį mokamas kompensacijas. Teisė gauti socialinio draudimo pensiją šiems asmenims suteikiama bendra šiame įstatyme nustatyta tvarka.
>>> 2. Asmenims, iki 1994 m. gruodžio 31 d. dirbusiems požeminius darbus, darbus kenksmingomis darbo sąlygomis ir karštuosiuose cechuose, nurodytus Lietuvoje galiojusiame gamybos, cechų, profesijų ir pareigų sąraše Nr. 1, taip pat kitus darbus sunkiomis sąlygomis, nurodytus sąraše Nr. 2:
1) vyrams, išdirbusiems ne mažiau kaip 10 metų, o moterims – ne mažiau kaip 7,5 metų darbus, įtrauktus į sąrašą Nr. 1, kompensacija išmokama už 10 metų;
2) vyrams, išdirbusiems ne mažiau kaip 12,5 metų, o moterims – ne mažiau kaip 10 metų darbus, įtrauktus į sąrašą Nr. 2, kompensacija išmokama už 5 metus.
>>> 3. Skraidymo ir skraidymų bandymo sudėties darbuotojams: vyrams, išdirbusiems pagal galiojusį iki 1994 m. gruodžio 31 d. skraidymo ir skraidymų bandymo sudėties darbuotojų pareigų sąrašą 25 metus, moterims, išdirbusioms pagal šį sąrašą 20 metų, kompensacija išmokama už 10 metų.
>>> 4. Kompensacija išmokama už 5 metus asmenims, iki 1994 m. gruodžio 31 d. dirbusiems šiuos darbus:
>>> 1) asmenims, dirbusiems ne mažiau kaip 15 kalendorinių metų buvusios SSRS Tolimosios Šiaurės rajonuose arba ne mažiau kaip 20 metų jiems prilygintose vietovėse pagal iki 1994 m. gruodžio 31 d. galiojusį Tolimosios Šiaurės rajonų ir Tolimosios Šiaurės vietovių sąrašą;
2) moterims, dirbusioms ne mažiau kaip 20 metų tekstilės pramonės įmonėse darbus, nurodytus Lietuvoje galiojusiame tekstilės pramonės gamybos ir profesijų sąraše;
3) moterims, dirbusioms ne mažiau kaip 15 metų traktorininkėmis mašinistėmis žemės ūkyje, kitose ūkio šakose, taip pat statybos, kelių ir krovimo mašinų mašinistėmis pagal Lietuvoje galiojusį gamybos ir profesijų sąrašą;
>>> 4) artistams, turintiems tam tikrą darbo stažą, teikusį teisę gauti ištarnauto laiko pensiją pagal iki 1995 m. sausio 1 d. galiojusius Ištarnauto laiko pensijų teatrų ir kitų teatro-žiūrovinių įstaigų darbuotojams skyrimo ir mokėjimo nuostatus;
5) civilinės aviacijos darbuotojams: vyrams, valdžiusiems oro eismą ir turėjusiems dispečerio liudijimą ne mažiau kaip 15 metų, o moterims – ne mažiau kaip 10 metų;
>>> 6) civilinės aviacijos inžinerijos-technikos darbuotojams, dirbusiems darbą pagal iki 1994 m. gruodžio 31 d. galiojusį civilinės aviacijos inžinerijos-technikos darbuotojų pareigų sąrašą: vyrams – išdirbusiems ne mažiau kaip 20 metų, moterims – ne mažiau kaip 15 metų.
5. Asmenims, išdirbusiems ne mažiau kaip pusę šio straipsnio 2, 3 ir 4 dalyse nustatyto laiko kompensacijai už ypatingas darbo sąlygas gauti, išmokama kompensacijos dalis, proporcinga dirbtam laikui. Jei kompensacijai gauti reikia išdirbti šiame straipsnyje nurodytomis sąlygomis ne mažiau kaip 10 metų (moterims – 7,5 metų), kompensacijos daliai gauti ne mažiau kaip pusė šio laiko turi būti dirbta 1988–1994 metais; jei reikia išdirbti 15 metų, ne mažiau kaip pusė šio laiko turi būti dirbta 1986–1994 metais; jei reikia išdirbti 20 metų, ne mažiau kaip pusė šio laiko turi būti dirbta 1983–1994 metais; jei reikia išdirbti 25 metus, ne mažiau kaip pusė šio laiko turi būti dirbta 1980–1994 metais; jei reikia išdirbti 30 metų, ne mažiau kaip pusė šio laiko turi būti dirbta 1978–1994 metais.
6. Jei asmuo dėl šiame straipsnyje nurodytų priežasčių turi teisę į kelias kompensacijas, mokama tik didžiausioji.
7. Mėnesio kompensacijos dydis sudaro 136,4 procento bazinės pensijos. Asmenims, nurodytiems šio straipsnio 3 dalyje ir 4 dalies 4 punkte, kompensacija gali būti mokama jų pasirinkto fiksuoto dydžio, tačiau ne mažesnė kaip 45,45 procento ir ne didesnė kaip 136,4 procento bazinės pensijos dydžio per mėnesį. Iki 2017 m. gruodžio 31 d. paskirtos kompensacijos nuo 2018 m. sausio 1 d. mokamos šioje dalyje nurodytų dydžių.
8. Asmenims, išskyrus nurodytuosius šio straipsnio 3 dalyje ir 4 dalies 4 punkte, turintiems teisę gauti visą kompensaciją arba jos dalį, kol jiems sukaks šio įstatymo nustatytas senatvės pensijos amžius, kompensacija pradedama mokėti likus tiek visų kalendorinių mėnesių, už kiek mėnesių kompensaciją išmokėti priklauso. Kai kompensacijos arba jos dalies mokėjimo asmeniui terminas baigiasi, bet asmuo dar nėra sukakęs senatvės pensijos amžiaus, kompensacija jam mokama tol, kol jis sukaks senatvės pensijos amžių, nepaisant to, kad šiais atvejais viršijamas asmeniui priklausančių mėnesio kompensacijų skaičius. Asmenims, nurodytiems šio straipsnio 3 dalyje ir 4 dalies 4 punkte, turintiems teisę gauti visą kompensaciją arba jos dalį, kompensacija gali būti pradėta mokėti anksčiau, jeigu jie nebedirba pagal pareigas, suteikusias teisę gauti kompensaciją. Kompensacija pradedama mokėti nuo jų pasirinktos datos pagal jų pareiškimą, paduotą Valstybinio socialinio draudimo fondo valdybos administravimo įstaigai. Šiuo atveju bendras mokėtinų mėnesio kompensacijų skaičius neturi viršyti šiam asmeniui priklausančių mėnesio kompensacijų skaičiaus.
9. Kreiptis dėl kompensacijos paskyrimo ir mokėjimo galima bet kuriuo metu iki teisės gauti kompensaciją atsiradimo dienos, nustatytos šio straipsnio 8 dalyje, arba bet kuriuo metu po teisės gauti kompensaciją atsiradimo dienos. Jeigu turintys teisę gauti kompensaciją asmenys dėl kompensacijos skyrimo kreipiasi po šio straipsnio 8 dalyje nustatytų kompensacijos mokėjimo pradžios terminų, kompensacija jiems mokama nuo teisės gauti kompensaciją atsiradimo dienos, tačiau ne daugiau kaip už 6 mėnesius iki dokumentų kompensacijai skirti ir mokėti gavimo Valstybinio socialinio draudimo fondo valdybos administravimo įstaigoje dienos.
10. Kompensacijos asmenims, dirbusiems ypatingomis sąlygomis ne Lietuvos Respublikoje, skiriamos ir mokamos, jei ypatingomis sąlygomis šie asmenys dirbo valstybėse, su kuriomis Lietuvos Respublika yra pasirašiusi tarptautines sutartis dėl socialinės apsaugos ir (ar) pensijų mokėjimo.
11. Darbo laikas kompensacijai už ypatingas darbo sąlygas gauti apskaičiuojamas pagal faktinę darbo ypatingomis sąlygomis trukmę. Darbo laiko kompensacijoms už ypatingas darbo sąlygas gauti apskaičiavimo, šių kompensacijų skyrimo ir mokėjimo tvarką nustato Vyriausybė ar jos įgaliota institucija.“

### x13ebceba75b
Tool says: a time limit has passed.
Details: terminas 1994-12-31 ankstesnis už priėmimo datą 2017-12-12 | limit: 1994-12-31, adopted: 2017-12-12
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 PAKEITIMO ĮSTATYMO NR. XII-2512 1 IR 3 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### xc7c6034cf3d
Tool says: a time limit has passed.
Details: terminas 1994-12-31 ankstesnis už priėmimo datą 2017-12-12 | limit: 1994-12-31, adopted: 2017-12-12
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 PAKEITIMO ĮSTATYMO NR. XII-2512 1 IR 3 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### x77a504b06c7
Tool says: a time limit has passed.
Details: terminas 1994-12-31 ankstesnis už priėmimo datą 2017-12-12 | limit: 1994-12-31, adopted: 2017-12-12
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 PAKEITIMO ĮSTATYMO NR. XII-2512 1 IR 3 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### x92dddbf52a9
Tool says: a time limit has passed.
Details: terminas 1994-12-31 ankstesnis už priėmimo datą 2017-12-12 | limit: 1994-12-31, adopted: 2017-12-12
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 PAKEITIMO ĮSTATYMO NR. XII-2512 1 IR 3 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### xa648d33adf8
Tool says: a time limit has passed.
Details: terminas 1994-12-31 ankstesnis už priėmimo datą 2017-12-12 | limit: 1994-12-31, adopted: 2017-12-12
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 PAKEITIMO ĮSTATYMO NR. XII-2512 1 IR 3 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### x49da3ff10b5
Tool says: a time limit has passed.
Details: terminas 1995-01-01 ankstesnis už priėmimo datą 2017-12-12 | limit: 1995-01-01, adopted: 2017-12-12
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 PAKEITIMO ĮSTATYMO NR. XII-2512 1 IR 3 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### xdb54900cdc9
Tool says: a time limit has passed.
Details: terminas 1994-12-31 ankstesnis už priėmimo datą 2017-12-12 | limit: 1994-12-31, adopted: 2017-12-12
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VALSTYBINIŲ SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 PAKEITIMO ĮSTATYMO NR. XII-2512 1 IR 3 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos Vilniaus universiteto statuto patvirtinimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
43 straipsnis. Rektoriaus įgaliojimai
1. Rektorius:
1) skiria asmenis į prorektoriaus pareigas ir atleidžia iš jų, vieną iš prorektorių teikia Tarybai skirti į vicerektoriaus pareigas;
2) skiria ir atleidžia kanclerį;
3) nustato prorektorių ir kanclerio kompetenciją, funkcijas, įgaliojimus, reglamentuoja prorektorių ir kanclerio pavadavimą;
4) tvirtina rektorato sudėtį ir darbo reglamentą;
5) tvirtina Rektoriaus aktų aprašą;
6) teikia Senatui ir Tarybai siūlymus dėl Universiteto teritorijos ribų, valstybei priklausančių Universiteto pastatų, kultūros paveldo objektų valdytojų keitimo, Univers […]
7) teikia Senatui ir Tarybai siūlymus dėl Universiteto dalyvavimo reorganizavime prie jo prijungiant kitus juridinius asmenis;
8) teikia Senatui ir Tarybai siūlymus dėl Statuto ir jį patvirtinančio įstatymo pataisų (pakeitimų ar papildymų);
9) rengia ir teikia Senatui svarstyti ir Tarybai tvirtinti Universiteto strateginį veiklos planą;
10) organizuoja darbus, būtinus Universiteto strateginiam veiklos planui vykdyti;
11) teikia Senatui pareikšti nuomonę ir Tarybai tvirtinti Universiteto socialinės partnerystės nuostatus;
12) teikia Senatui tvirtinti mokslinių ir meno tyrimų, meno, eksperimentinės, socialinės, kultūrinės ir technologinės plėtros, studijų programas;
13) Senatui pritarus, tvirtina Universitete vykdomų mokslinių ir meno tyrimų, eksperimentinės, socialinės, kultūrinės ir technologinės plėtros užsakomųjų darbų netiesiogi […]
14) teikia Senatui ir Tarybai siūlymus dėl bendro studijų vietų skaičiaus;
15) teikia Senatui tvirtinti Reguliaminą;
16) teikia Senatui svarstyti ir, atsižvelgęs į Senato išvadą, panaikina asmeniui suteiktą kvalifikacinį, mokslo daktaro arba meno daktaro laipsnį (kartu ir atitinkamą dip […]
>>> 17) viešai skelbia Universiteto bendruomenei Universiteto einamųjų metų pajamų ir išlaidų sąmatos, Universiteto praėjusių metų pajamų ir išlaidų sąmatos įvykdymo ataskaitos ir metinės Universiteto veiklos ataskaitos projektus ir teikia šiuos dokumentus Tarybai tvirtinti; Tarybai patvirtinus metinę Universiteto veiklos ataskaitą, ją viešai skelbia ir pateikia Seimui ir Švietimo ir mokslo ministerijai; jeigu Taryba nepatvirtina Universiteto einamųjų metų pajamų ir išlaidų sąmatos, Universiteto praėjusių metų pajamų ir išlaidų sąmatos įvykdymo ataskaitos ar metinės Universiteto veiklos ataskaitos, jas parengia per Tarybos nustatytą laiką, viešai paskelbia ir iš naujo pateikia Tarybai;
18) teikia Tarybai tvirtinti Informacijos apie Universiteto veiklą teikimo nuostatus;
19) tvirtina Universiteto vidaus tvarkos taisykles, kurių tvirtinimas nėra priskirtas Senato ar Tarybos kompetencijai;
20) teikia Tarybai nustatyti bendruosius Universiteto darbuotojų - ne akademinės bendruomenės narių – atrankos, priėmimo ir veiklos vertinimo principus;
21) priima į darbą ir atleidžia iš darbo Universiteto darbuotojus, skiria jiems paskatinimus ir (arba) drausmines nuobaudas;
22) teikia Tarybai tvirtinti Darbuotojų tarnybinio atlyginimo, priedų, priemokų ir kitų atlyginimų bei paskatinimų už darbą ir nuopelnus skyrimo tvarkos aprašą ir pagal T […]
23) teikia Senatui siūlymus dėl profesoriaus emerito vardų (statuso), Universiteto afilijuotojo mokslininko, afilijuotojo profesoriaus, afilijuotojo menininko vardų (stat […]
24) įvertinęs Studentų atstovybės nuomonę, tvirtina Universiteto stipendijų nuostatus;
25) priima į Universitetą studentus ir klausytojus ir šalina juos iš Universiteto, išskyrus Statuto 21 straipsnio 5 dalyje numatytus atvejus;
26) tvirtina Universiteto studentų ir klausytojų registro nuostatus;
27) teikia Senatui svarstyti ir Tarybai tvirtinti vadovaujamų pareigų, į kurias išrinktiems ar paskirtiems asmenims taikoma Statuto 22 straipsnio 2 dalyje nustatyta garan […]
28) teikia Senatui tvirtinti Pavyzdinius kamieninių akademinių padalinių nuostatus ir tvirtina Pavyzdinius kamieninių neakademinių padalinių nuostatus;
29) įgyvendindamas Universiteto strateginį veiklos planą, teikia Senatui tvirtinti steigiamų Universiteto kamieninių akademinių padalinių ir filialų nuostatus;
30) įgyvendindamas Universiteto strateginį veiklos planą, steigia ir likviduoja Universiteto kamieninius neakademinius padalinius ir atstovybes, tvirtina jų nuostatus;
31) kamieninio akademinio padalinio tarybos teikimu skiria ir atleidžia kamieninių akademinių padalinių vadovus, skiria ir atleidžia Universiteto filialų vadovus, ne ilgi […]
32) skiria ir atleidžia Universiteto kamieninių neakademinių padalinių ir atstovybių vadovus;
33) teikia Senatui siūlymus dėl Universiteto bibliotekos struktūros pertvarkymo, teikia Senatui tvirtinti Universiteto bibliotekos nuostatus;
34) teikia Tarybai tvirtinti ribotos civilinės atsakomybės juridinių asmenų steigimo, dalyvavimo juose ir investavimo į juos sąlygų ir tvarkos aprašą;
35) užtikrina Universiteto, kaip juridinio asmens dalyvio, turtinių ir neturtinių teisių įgyvendinimą;
36) teikia Tarybai tvirtinti studijų Universitete kainas, įmokų, tiesiogiai nesusijusių su studijų programų įgyvendinimu, dydžius ir kitų Universiteto teikiamų paslaugų k […]
37) teikia Tarybai tvirtinti Universiteto lėšų (įskaitant lėšas, skirtas Universiteto dėstytojų ir mokslo (meno) darbuotojų, kitų darbuotojų – Universiteto ne akademinės  […]
38) teikia Tarybai tvirtinti metinių finansinių ataskaitų rinkinius;
39) teikia Tarybai tvirtinti Studentų atstovybės, kitų studentų organizacijų, esamų ir (arba) buvusių Universiteto darbuotojų ir studentų, taip pat akademinių, kultūros,  […]
40) nustato Universiteto disponuojamų lėšų apskaitymo tvarką;
41) Universiteto vardu sudaro sandorius su juridiniais ar fiziniais asmenimis;
42) vykdo kitus Statute ir kituose teisės aktuose tiesiogiai nenurodytus įgaliojimus, susijusius su rektoriaus, kaip vienasmenio Universiteto valdymo organo ir Universite […]
2. Rektorius gali teikti savo nuomonę ir siūlymus Senatui ir Tarybai dėl kiekvieno iš šių Universiteto valdymo organų kompetencijai priskirto klausimo.

### 8d1364ce1ccc
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos Vilniaus universiteto statuto patvirtinimo įstatymas

---

## Lietuvos Respublikos religinių bendrijų teisės į išlikusį nekilnojamąjį turtą atkūrimo tvarkos įstatymas
Citing article, whole:
2 straipsnis. Religinių bendrijų teisė susigrąžinti išlikusį nekilnojamąjį turtą
>>> ¶1 Nekilnojamąjį turtą susigrąžinti turi teisę tos religinės bendrijos, kurios veikė Lietuvos Respublikoje iki 1940 m. liepos 21 d. ir kurių turtas buvo valstybės nusavintas.
¶2 Tokią pat teisę turi religinės bendrijos, pripažintos atkuriamų religinių bendrijų teisių perėmėjomis. Šis statusas turi būti aprobuotas atitinkamos religinės bendrijos vyriausiosios vadovybės.
¶3 Ginčas dėl nustojusios veikti religinės bendrijos veiklos ir teisių perėmimo sprendžiamas teisme.

### x45e5111baf0
Tool says: a time limit has passed.
Details: terminas 1940-07-21 ankstesnis už priėmimo datą 1995-03-21 | limit: 1940-07-21, adopted: 1995-03-21
Adopted / register number of the citing law: Lietuvos Respublikos religinių bendrijų teisės į išlikusį nekilnojamąjį turtą atkūrimo tvarkos įstatymas

---

## Lietuvos Respublikos finansinių priemonių rinkų įstatymas
Citing article, whole:
10 straipsnis. Informavimo apie šaukiamą finansų maklerio įmonės neeilinį visuotinį akcininkų susirinkimą ypatumai
>>> 1. Finansų maklerio įmonės, kuriai taikomas šio įstatymo [[14 straipsnio 2 dalyje]] nurodytas reikalavimas, visuotinis akcininkų susirinkimas ne mažesne kaip 2/3 visų susirinkime dalyvaujančių akcininkų akcijų suteikiamų balsų dauguma gali nuspręsti, kad, jeigu pagal šio įstatymo 104^ straipsnį yra paskiriamas laikinasis administratorius arba, priežiūros institucijos vertinimu, yra tenkinamos šio įstatymo 102 straipsnio 7 dalyje nurodytos sąlygos ir būtina padidinti įstatinį kapitalą, siekiant išvengti Finansinio tvarumo įstatymo 42 straipsnyje nustatytų pertvarkymo sąlygų, apie šaukiamą neeilinį visuotinį akcininkų susirinkimą dėl įstatinio kapitalo didinimo būtų pranešama per trumpesnį laikotarpį, negu nustatyta Akcinių bendrovių įstatymo 26 straipsnio 4, 5 ir 6 dalyse ar 26^1 straipsnio 3, 4 ir 5 dalyse, arba priimti sprendimą dėl įstatų keitimo, numatant tokio trumpesnio pranešimo laikotarpio galimybę. Pranešimas apie šaukiamą neeilinį visuotinį akcininkų susirinkimą bet kokiu atveju turi būti paskelbtas likus ne mažiau kaip 10 dienų iki susirinkimo.
2. Šio straipsnio 1 dalyje nurodytu atveju sutrumpintais terminais šaukiant visuotinį akcininkų susirinkimą netaikoma: Akcinių bendrovių įstatymo 21 straipsnio 1 dalies nuostatos dėl visuotinio akcininkų susirinkimo apskaitos dienos; Akcinių bendrovių įstatymo 25 straipsnio 3 dalyje nustatytas terminas pateikti siūlymą papildyti visuotinio akcininkų susirinkimo darbotvarkę ir 5 dalyje nustatyta pareiga ne vėliau kaip likus 10 dienų iki visuotinio akcininkų susirinkimo pranešti akcininkams apie visuotinio akcininkų susirinkimo darbotvarkės papildymus; Akcinių bendrovių įstatymo 26 straipsnio 7 dalyje nustatytas reikalavimas gauti visų akcininkų rašytinį sutikimą norint sušaukti visuotinį akcininkų susirinkimą nesilaikant Akcinių bendrovių įstatymo 26 straipsnio 4, 5 ir 6 dalyse nustatytų terminų.

Cited law (Lietuvos Respublikos finansinių priemonių rinkų įstatymas), 14 straipsnis today:
14 straipsnis. Pradinio kapitalo reikalavimai
1. Finansų maklerio įmonės pradinis kapitalas sudaromas pagal Reglamento (ES) 2019/2033 9 straipsnio reikalavimus.
2. Finansų maklerio įmonės, kuri gali teikti vieną ar kelias šio įstatymo 3 straipsnio 26 dalies 3 ir 6 punktuose nurodytas investicines paslaugas ar vykdyti investicinę veiklą, pradinis kapitalas turi būti ne mažesnis kaip 750 tūkstančių eurų.
3. Finansų maklerio įmonės, kuri gali teikti vieną ar kelias šio įstatymo 3 straipsnio 26 dalies 1, 2, 4, 5 ir 7 punktuose nurodytas investicines paslaugas ar vykdyti investicinę veiklą, tačiau neturi teisės saugoti klientų pinigų ar jiems priklausančių finansinių priemonių, pradinis kapitalas turi būti ne mažesnis kaip 75 tūkstančiai eurų.
4. Finansų maklerio įmonės, išskyrus šio straipsnio 2, 3 ir 5 dalyse nurodytas įmones, pradinis kapitalas turi būti ne mažesnis kaip 150 tūkstančių eurų.
5. Finansų maklerio įmonės, kuri teikia investicines paslaugas ar vykdo šio įstatymo 3 straipsnio 26 dalies 9 punkte nurodytą veiklą ir turi teisę sudaryti sandorius savo sąskaita arba vykdo šią veiklą, pradinis kapitalas turi būti ne mažesnis kaip 750 tūkstančių eurų.

OLDER EDITION (2018-06-15) of the cited article:
14 straipsnis. Pradinio kapitalo reikalavimai
1. Finansų maklerio įmonės pradinį kapitalą sudaro vieno ar daugiau Reglamento (ES) Nr. 575/2013 26 straipsnio 1 dalies a–e punktuose nustatytų nuosavo kapitalo dalių suma.
2. Finansų maklerio įmonių, išskyrus nurodytas šio straipsnio 3, 4 ir 6 dalyse, pradinis kapitalas turi būti ne mažesnis kaip 730 tūkstančių eurų.
3. Finansų maklerio įmonių, kurios neturi teisės teikti šio įstatymo 3 straipsnio 26 dalies 3 arba 6 punkte nurodytų investicinių paslaugų, bet saugo klientų pinigus arba finansines priemones ir teikia vieną arba kelias šio įstatymo 3 straipsnio 26 dalies 1, 2, 4, 5 ir 7 punktuose nurodytas investicines paslaugas, pradinis kapitalas turi būti ne mažesnis kaip 125 tūkstančiai eurų.
4. Finansų maklerio įmonių, kurios gali teikti vieną ar kelias šio įstatymo 3 straipsnio 26 dalies 1, 4, 5 ir 7 punktuose nurodytas investicines paslaugas, tačiau neturi teisės teikti šio įstatymo 3 straipsnio 26 dalies 3 arba 6 punkte nurodytų investicinių paslaugų, taip pat neturi teisės saugoti klientų pinigų ar finansinių priemonių, pradinis kapitalas turi būti ne mažesnis kaip 50 tūkstančių eurų.
5. Pagal šio straipsnio 3 ir 4 dalis nustatant pradinio kapitalo dydį, finansinių priemonių pozicijų turėjimas, siekiant investuoti nuosavas lėšas, nelaikomas šio įstatymo 3 straipsnio 26 dalies 3 punkte nurodyta investicine paslauga.
6. Reglamento (ES) Nr. 575/2013 4 straipsnio 1 dalies 2 punkto c papunktyje nurodytos finansų maklerio įmonės turi tenkinti vieną iš šių reikalavimų:
1) turėti 50 tūkstančių eurų pradinį kapitalą;
2) turėti profesinės civilinės atsakomybės draudimą, galiojantį visą jų veiklos laikotarpį visoje Europos Sąjungos teritorijoje, ar kitą panašią atsakomybės už žalą apsaugą, siekiančią bent 1 milijoną eurų vienam draudžiamajam įvykiui ir 1,5 milijono eurų visiems draudžiamiesiems įvykiams per metus;
3) turėti pradinio kapitalo ir profesinės civilinės atsakomybės draudimo derinį, atitinkantį šios dalies 1 arba 2 punkte nurodytos apsaugos lygį.
7. Jeigu Reglamento (ES) Nr. 575/2013 4 straipsnio 1 dalies 2 punkto c papunktyje nurodyta įmonė taip pat vykdo draudimo ir perdraudimo tarpininkavimo veiklą Draudimo įstatymo nustatyta tvarka, ji, be šiai veiklai Draudimo įstatyme nustatytų reikalavimų, papildomai turi tenkinti vieną iš šių reikalavimų:
1) turėti 25 tūkstančių eurų pradinį kapitalą;
2) turėti profesinės civilinės atsakomybės draudimą, galiojantį visą jos veiklos laikotarpį visoje Europos Sąjungos teritorijoje, ar kitą panašią atsakomybės už žalą apsaugą, siekiančią bent 500 tūkstančių eurų vienam draudžiamajam įvykiui ir 750 tūkstančių eurų visiems draudžiamiesiems įvykiams per metus;
3) turėti pradinio kapitalo ir profesinės civilinės atsakomybės draudimo derinį, atitinkantį šios dalies 1 arba 2 punkte nurodytos apsaugos lygį.
8. Vietos įmonės turi turėti 50 tūkstančių eurų pradinį kapitalą, jeigu jos teikia investicines paslaugas kitose Europos Sąjungos valstybėse narėse per įsteigtą filialą arba jo neįsteigusios.

OLDER EDITION (2018-06-15) of the citing provision (10 str. 1 d.):
1. Finansų maklerio įmonės, kuriai taikomas šio įstatymo 14 straipsnio 2 dalyje nurodytas reikalavimas, visuotinis akcininkų susirinkimas ne mažesne kaip 2/3 visų susirinkime dalyvaujančių akcininkų akcijų suteikiamų balsų dauguma gali nuspręsti, kad, jeigu pagal šio įstatymo 104^ straipsnį yra paskiriamas laikinasis administratorius arba, priežiūros institucijos vertinimu, yra tenkinamos šio įstatymo 102 straipsnio 7 dalyje nurodytos sąlygos ir būtina padidinti įstatinį kapitalą, siekiant išvengti Finansinio tvarumo įstatymo 42 straipsnyje nustatytų pertvarkymo sąlygų, apie šaukiamą neeilinį visuotinį akcininkų susirinkimą dėl įstatinio kapitalo didinimo būtų pranešama per trumpesnį laikotarpį, negu nustatyta Akcinių bendrovių įstatymo 26 straipsnio 4, 5 ir 6 dalyse ar 26^1 straipsnio 3, 4 ir 5 dalyse, arba priimti sprendimą dėl įstatų keitimo, numatant tokio trumpesnio pranešimo laikotarpio galimybę. Pranešimas apie šaukiamą neeilinį visuotinį akcininkų susirinkimą bet kokiu atveju turi būti paskelbtas likus ne mažiau kaip 10 dienų iki susirinkimo.

### c26b47e875d9
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „14 straipsnio 2 dalyje“ veda į  finansinių priemonių rinkų įstatymas 14 str. 2 d., bet tekstas, kuris ten buvo 2018-06-15 redakcijoje, dabar yra 14 str. 4 d.
Reference: „14 straipsnio 2 dalyje“ at 10 str. 1 d.
Adopted / register number of the citing law: Lietuvos Respublikos finansinių priemonių rinkų įstatymas

---

## Lietuvos Respublikos tarptautinių sankcijų įstatymas
Citing article, whole:
11 straipsnis. Kompetentingos institucijos įgyvendinant tarptautines sankcijas, jų funkcijos bei veiklos sritys
1. Kompetentingos institucijos, nurodytos šio straipsnio 3, 4 ir 5 dalyse, pagal kompetenciją užtikrindamos tarptautinių sankcijų įgyvendinimą:
1) priima sprendimus, nurodytus tarptautines sankcijas nustatančiuose teisės aktuose;
2) sprendžia dėl išimčių ar leidimų netaikyti apribojimų ir įpareigojimų, nurodytų tarptautines sankcijas nustatančiuose teisės aktuose, suteikimo ir atlieka visas tuo tikslu reikalingas procedūras;
3) atsako į fizinių ir juridinių asmenų paklausimus, susijusius su šių kompetentingų institucijų veiklos sričiai priskiriamų tarptautinių sankcijų įgyvendinimu Lietuvos Respublikoje;
>>> 4) gauna ir teikia informaciją šio įstatymo [[12 straipsnyje]] nustatyta tvarka.
2. Tarptautinių sankcijų įgyvendinimo tvarką nustato Vyriausybė.
3. Kompetentingos institucijos, užtikrinančios tarptautinių sankcijų Lietuvos Respublikoje įgyvendinimą pagal joms priskirtas veiklos sritis, inter alia, yra šios:
1) Finansinių nusikaltimų tyrimo tarnyba prie Lietuvos Respublikos vidaus reikalų ministerijos, taip pat Finansų ministerija, Muitinės departamentas prie Lietuvos Respublikos finansų ministerijos ir kitos institucijos pagal joms priskirtas veiklos sritis, užtikrinantys apribojimų disponuoti lėšomis ir ekonominiais ištekliais, mokėjimų apribojimų, kitų finansinės veiklos apribojimų (finansinių sankcijų) įgyvendinimą;
2) Migracijos departamentas prie Lietuvos Respublikos vidaus reikalų ministerijos, užtikrinantis apribojimų atvykti į Lietuvos Respubliką ar keliauti per jos teritoriją tranzitu asmenims, kuriems taikomos tarptautinės sankcijos, įgyvendinimą;
3) Lietuvos Respublikos ekonomikos ir inovacijų ministerija, Muitinės departamentas prie Lietuvos Respublikos finansų ministerijos, Užsienio reikalų ministerija, taip pat kitos institucijos pagal joms priskirtas veiklos sritis, užtikrinantys ekonominės veiklos, kuriai taikomos tarptautinės sankcijos, apribojimų, taikomų fiziniams ir juridiniams asmenims, ir subjektų, kuriems taikomos tarptautinės sankcijos, ekonominės veiklos Lietuvos Respublikoje apribojimų, civilinių, dvejopo naudojimo prekių, karinės įrangos, paslaugų ir technologijų importo, eksporto, reeksporto ir tranzito apribojimų, prekybos apribojimų (ekonominių sankcijų) įgyvendinimą;
4) Užsienio reikalų ministerija, taip pat kitos institucijos pagal joms priskirtas veiklos sritis, užtikrinančios diplomatinių santykių apribojimų ir kitų politinio ir diplomatinio poveikio priemonių įgyvendinimą;
5) Lietuvos Respublikos susisiekimo ministerija, Lietuvos transporto saugos administracija, Lietuvos Respublikos ryšių reguliavimo tarnyba, Lietuvos radijo ir televizijos komisija, taip pat kitos institucijos pagal joms priskirtas veiklos sritis, užtikrinančios ryšių ir susisiekimo apribojimų įgyvendinimą;
6) kitos institucijos pagal joms priskirtas veiklos sritis, užtikrinančios kultūrinių, mokslo, švietimo, sporto ir kitokių visuomeninių ryšių su subjektais, kuriems taikomos tarptautinės sankcijos, apribojimų įgyvendinimą.
4. Finansinių nusikaltimų tyrimo tarnyba prie Lietuvos Respublikos vidaus reikalų ministerijos koordinuoja, prižiūri ir užtikrina finansinių sankcijų (apribojimų disponuoti lėšomis ir ekonominiais ištekliais) įgyvendinimą Lietuvos Respublikoje. Užtikrindama finansinių sankcijų įgyvendinimą, Finansinių nusikaltimų tyrimo tarnyba prie Lietuvos Respublikos vidaus reikalų ministerijos atlieka šiame straipsnyje nurodytas kompetentingos institucijos funkcijas, įskaitant informacijos, kurią pagal kompetenciją yra išsiaiškinusi analizuodama fizinių ir (ar) juridinių asmenų sąsajas su subjektais, kuriems paskirtos tarptautinės sankcijos, teikimą finansines sankcijas įgyvendinantiems subjektams.
5. Jeigu tam tikrų tarptautinių sankcijų įgyvendinimas nepatenka į nė vienos institucijos veiklos sritį, Vyriausybė paskiria kompetentingą tų tarptautinių sankcijų įgyvendinimą užtikrinančią instituciją.
6. Šio straipsnio 3, 4 ir 5 dalyse nurodytos kompetentingos institucijos patvirtina tvarkos aprašus dėl tarptautinių sankcijų įgyvendinimo užtikrinimo savo veiklos srityje.
7. Lietuvos bankas ir kitos Vyriausybės nustatytos ūkio subjektų veiklos priežiūros institucijos, atlikdamos priežiūros funkciją, pagal kompetenciją prižiūri, kaip laikomasi šio įstatymo 4 straipsnio nuostatų, ir pagal kompetenciją konsultuoja šio straipsnio 3 ir 5 dalyse nurodytas kompetentingas institucijas tarptautinių sankcijų įgyvendinimo klausimais.

### d93c8033b672
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 11 str. 1 d. 4 p. siunčia į 12 str., o 12 str. 2 d. ( tarptautinių sankcijų įstatymas) siunčia atgal į 11 str.
Reference: „12 straipsnyje“ at 11 str. 1 d. 4 p.
The other provision (12 str. 2 d.): Šio įstatymo 11 straipsnyje nurodytos kompetentingos institucijos Vyriausybės nustatyta tvarka ir terminais Užsienio reikalų ministerijai teikia informaciją apie tarptautinių sankcijų įgyvendinimą, kuri reikalinga pateikti Europos Sąjungos institucijoms, Jungtinėms Tautoms ir kitoms tarptautinėms organizacijoms, kurių nustatytos tarptautinės sankcijos yra įgyvendinamos.
Adopted / register number of the citing law: Lietuvos Respublikos tarptautinių sankcijų įstatymas

### da8d6d1bddb6
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 11 str. 1 d. 4 p. siunčia į 12 str., o 12 str. 1 d. ( tarptautinių sankcijų įstatymas) siunčia atgal į 11 str.
Reference: „12 straipsnyje“ at 11 str. 1 d. 4 p.
The other provision (12 str. 1 d.): Fiziniai ir juridiniai asmenys Vyriausybės nustatyta tvarka ir terminais privalo teikti šio įstatymo 11 straipsnyje nurodytoms kompetentingoms institucijoms tarptautinių sankcijų įgyvendinimui užtikrinti reikalingus duomenis.
Adopted / register number of the citing law: Lietuvos Respublikos tarptautinių sankcijų įstatymas

---

## Lietuvos Respublikos įstatymas dėl Europos Sąjungos Dirbtinio intelekto akto įgyvendinimo
Citing article, whole:
15 straipsnis. Rinkos priežiūros institucijos veiksmai gavus skundą
1. Rinkos priežiūros institucija, gavusi skundą ir nustačiusi, kad skundas neatitinka šio įstatymo 14 straipsnyje nustatytų reikalavimų, ne vėliau kaip per 5 darbo dienas nuo skundo gavimo dienos apie tai raštu informuoja pareiškėją ir nustato ne trumpesnį kaip 5 darbo dienų terminą trūkumams pašalinti. Pareiškėjui per nustatytą terminą pašalinus skundo trūkumus, trūkumų pašalinimo diena yra laikoma skundo gavimo diena. Pareiškėjui per rinkos priežiūros institucijos nustatytą terminą skundo trūkumų nepašalinus, rinkos priežiūros institucija ne vėliau kaip per 5 darbo dienas nuo šio termino pabaigos raštu informuoja pareiškėją apie atsisakymą priimti skundą nagrinėti.
2. Jeigu skundo ar jo dalies nagrinėjimas priskirtas kitos rinkos priežiūros institucijos kompetencijai, skundą gavusi rinkos priežiūros institucija ne vėliau kaip per 5 darbo dienas nuo skundo gavimo dienos perduoda šį skundą ar jo dalį su visais pateiktais dokumentais nagrinėti atitinkamai rinkos priežiūros institucijai ir apie tai raštu informuoja pareiškėją. Šio straipsnio 1 ir 3 dalyse nurodytus veiksmus rinkos priežiūros institucija atlieka dėl jos kompetencijai priskirto nagrinėti skundo ar jo dalies.
3. Rinkos priežiūros institucija ne vėliau kaip per 5 darbo dienas nuo šio įstatymo 14 straipsnyje nustatytus reikalavimus atitinkančio skundo gavimo dienos raštu informuoja pareiškėją, kad:
1) skundas ar jo dalis yra priimtas nagrinėti;
2) skundą ar jo dalį atsisakyta nagrinėti.
>>> 4. Rinkos priežiūros institucija ne vėliau kaip per 5 darbo dienas nuo šio straipsnio 3 dalies 1 punkte nurodyto pranešimo išsiuntimo dienos, išskyrus šio straipsnio [[5 dalyje]] nurodytą atvejį, raštu informuoja veiklos vykdytoją, dėl kurio veiksmų ar neveikimo pateiktas skundas, (toliau – skundžiamas veiklos vykdytojas) apie gautą skundą ir pareikalauja per nustatytą ne trumpesnį kaip 10 darbo dienų terminą raštu pateikti išsamius paaiškinimus, juos pagrindžiančius dokumentus ir kitą informaciją dėl skunde išdėstytų faktinių aplinkybių.
5. Jeigu, rinkos priežiūros institucijos vertinimu, yra pagrįsta grėsmė, kad skundo faktinių aplinkybių atskleidimas skundžiamam veiklos vykdytojui gali pakenkti skundo nagrinėjimo eigai, šio straipsnio 4 dalyje nustatyta tvarka skundžiamas veiklos vykdytojas raštu informuojamas tik tada, kai tokia grėsmė išnyksta.
6. Rinkos priežiūros institucija atsisako nagrinėti skundą ar jo dalį, jeigu:
1) skunde ar jo dalyje nurodytų skundžiamų veiksmų (neveikimo) nagrinėjimas nepriklauso nė vienos rinkos priežiūros institucijos kompetencijai;
2) skundas ar jo dalis dėl to paties klausimo jau buvo išnagrinėtas rinkos priežiūros institucijos ir skunde nėra pateikta naujų faktinių aplinkybių;
3) dėl skundo ar jo dalies dėl to paties klausimo yra pradėtas rinkos priežiūros institucijos tyrimas šio įstatymo IV skyriuje nustatyta tvarka;
4) skundas ar jo dalis dėl to paties klausimo buvo išnagrinėtas arba yra nagrinėjamas Lietuvos Respublikos arba kitos valstybės narės teisme;
5) skundas ar jo dalis dėl to paties klausimo buvo išnagrinėtas arba yra nagrinėjamas kitos Lietuvos Respublikos rinkos priežiūros institucijos arba kitos valstybės narės rinkos priežiūros institucijos;
6) skundas grindžiamas akivaizdžiai tikrovės neatitinkančiomis faktinėmis aplinkybėmis, jo tekstas yra neįskaitomas ar skundo turinys nesuprantamas;
7) nuo skunde ar jo dalyje nurodyto galimo pažeidimo padarymo dienos, o kai pažeidimas yra tęstinis ar trunkamasis – nuo paskutinių veiksmų atlikimo ar nutraukimo dienos, iki skundo pateikimo dienos yra praėję daugiau kaip 2 metai.
7. Rinkos priežiūros institucija, priėmusi nagrinėti skundą ar jo dalį, ne vėliau kaip per 5 darbo dienas nuo jo priėmimo dienos apie tai informuoja Ryšių reguliavimo tarnybą, išskyrus atvejus, kai skundą ar jo dalį priima nagrinėti pati Ryšių reguliavimo tarnyba.

### 433c8ad9f9e2
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 15 str. 4 d. siunčia į 15 str. 5 d., o 15 str. 5 d. ( įstatymas dėl Europos Sąjungos Dirbtinio intelekt) siunčia atgal į 15 str. 4 d.
Reference: „5 dalyje“ at 15 str. 4 d.
The other provision (15 str. 5 d.): Jeigu, rinkos priežiūros institucijos vertinimu, yra pagrįsta grėsmė, kad skundo faktinių aplinkybių atskleidimas skundžiamam veiklos vykdytojui gali pakenkti skundo nagrinėjimo eigai, šio straipsnio 4 dalyje nustatyta tvarka skundžiamas veiklos vykdytojas raštu informuojamas tik tada, kai tokia grėsmė išnyksta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl Europos Sąjungos Dirbtinio intelekto akto įgyvendinimo

---

## Lietuvos Respublikos karių materialinės atsakomybės įstatymas
Citing article, whole:
20 straipsnis. Žalos atlyginimas susitarimo būdu
1. Karys, padaręs žalą, ją atlyginti gali savo noru.
2. Vado (viršininko) sutikimu karys žalai atlyginti gali perduoti tapatų ir lygiavertį turtą arba pataisyti sužalotąjį, išskyrus atvejus, kai žala atsirado dėl ginkluotės, šaudmenų, sprogmenų, nuodingųjų ar cheminių medžiagų praradimo, sunaikinimo ar sugadinimo.
3. Susitarimas atlyginti žalą sudaromas raštu, nurodant žalos dydį, atlyginimo būdą bei terminus. Susitarimą pasirašo šio įstatymo 11 straipsnio 1 dalyje nurodytas vadas (viršininkas) ir karys.
>>> 4. Kariui pažeidus susitarimu nustatytas žalos atlyginimo sąlygas, likusi neatlyginta žalos dalis atlyginama vado (viršininko) įsakymu šio įstatymo [[21 straipsnyje]] nustatyta tvarka, neatliekant tarnybinio patikrinimo.

### 2d8dbb6f43f4
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 20 str. 4 d. siunčia į 21 str., o 21 str. 6 d. ( karių materialinės atsakomybės įstatymas) siunčia atgal į 20 str. 4 d.
Reference: „21 straipsnyje“ at 20 str. 4 d.
The other provision (21 str. 6 d.): Jeigu vado (viršininko) įsakymas dėl žalos atlyginimo neišleidžiamas per 6 mėnesius nuo žalos dydžio nustatymo dienos, o šio įstatymo 20 straipsnio 4 dalyje nurodytu atveju – nuo susitarimu nustatytų sąlygų pažeidimo, žala atlyginama įstatymų nustatyta tvarka pagal krašto apsaugos sistemos institucijų, kuriose kariai tarnauja, ieškinius.
Adopted / register number of the citing law: Lietuvos Respublikos karių materialinės atsakomybės įstatymas

### 491088aeacc1
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 20 str. 4 d. siunčia į 21 str., o 21 str. 1 d. ( karių materialinės atsakomybės įstatymas) siunčia atgal į 20 str.
Reference: „21 straipsnyje“ at 20 str. 4 d.
The other provision (21 str. 1 d.): Privalomosios pradinės karo tarnybos kario, kariūno ar profesinės karo tarnybos kario padaryta žala, esant ribotai materialinei atsakomybei, jei žalos atlyginimo klausimas neišspręstas šio įstatymo 20 straipsnyje nurodytu būdu, taip pat kariui pažeidus susitarimu nustatytas žalos atlyginimo sąlygas, atlyginama vadovaujantis vado (viršininko) įsakymu, išskaitant iš profesinės karo tarnybos kario tarnybinio atlyginimo, kariūno stipendijos ar privalomosios pradinės karo tarnybos kario išmokos buiti
Adopted / register number of the citing law: Lietuvos Respublikos karių materialinės atsakomybės įstatymas

### cb2ccf18c8fb
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 20 str. 4 d. siunčia į 21 str., o 21 str. 3 d. ( karių materialinės atsakomybės įstatymas) siunčia atgal į 20 str.
Reference: „21 straipsnyje“ at 20 str. 4 d.
The other provision (21 str. 3 d.): Visiškos materialinės atsakomybės atveju, kai žala neviršija šio įstatymo 4 straipsnyje nurodytų dydžių ir žalos atlyginimo klausimas neišspręstas šio įstatymo 20 straipsnyje nurodytu būdu, taip pat kariui pažeidus susitarimu nustatytas žalos atlyginimo sąlygas, žala atlyginama vadovaujantis vado (viršininko) įsakymu, atitinkamai išskaitant iš šio straipsnio 1 ir 2 dalyse nurodytų karių tarnybinio atlyginimo, stipendijos, kurių dydis nustatomas šio įstatymo 10 straipsnyje nustatyta tvarka, išmok
Adopted / register number of the citing law: Lietuvos Respublikos karių materialinės atsakomybės įstatymas

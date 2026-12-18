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

## Lietuvos Respublikos sveikatos draudimo įstatymas
Citing article, whole:
10 straipsnis. Vaistų, medicinos pagalbos priemonių ir specialiosios medicininės paskirties maisto produktų įsigijimo išlaidų kompensavimas apdraustiesiems
>>> 1. Apdraustiesiems yra kompensuojamos išlaidos kompensuojamiesiems vaistams, medicinos pagalbos priemonėms ir specialiosios medicininės paskirties maisto produktams, išrašytiems ambulatoriniam gydymui sveikatos apsaugos ministro nustatyta tvarka. Ligų ir kompensuojamųjų vaistų joms gydyti sąrašą ir Kompensuojamųjų medicinos pagalbos priemonių sąrašą tvirtina sveikatos apsaugos ministras, įvertinęs Valstybinės ligonių kasos nuomonę. Kompensuojamųjų vaistų ir kompensuojamųjų medicinos pagalbos priemonių įsigijimo išlaidų kompensavimo tvarką nustato sveikatos apsaugos ministras, įvertinęs Valstybinės ligonių kasos ir Privalomojo sveikatos draudimo tarybos nuomones. Išlaidos vaistams, medicinos pagalbos priemonėms ir specialiosios medicininės paskirties maisto produktams kompensuojamos pagal bazines kainas, apskaičiuotas Farmacijos įstatymo 57 straipsnyje nustatyta tvarka.
2. 100 procentų bazinės kompensuojamųjų vaistų, įrašytų į Ligų ir kompensuojamųjų vaistų joms gydyti sąrašą, ir medicinos pagalbos priemonių, įrašytų į Kompensuojamųjų medicinos pagalbos priemonių sąrašą, ambulatoriniam gydymui kainos kompensuojama šiems apdraustiesiems:
1) vaikams iki 18 metų;
2) asmenims, kuriems nustatytas 0–25 procentų dalyvumo lygis (iki 2023 m. gruodžio 31 d. nustatytas 0–25 procentų darbingumo lygis ar iki 2005 m. liepos 1 d. pripažintiems I grupės invalidais);
3) Lietuvos Respublikos socialinio draudimo pensijų įstatyme nustatytą senatvės pensijos amžių (toliau – senatvės pensijos amžius) sukakusiems asmenims, kuriems yra nustatytas 15 procentų dalyvumo lygis (iki 2023 m. gruodžio 31 d. – didelių specialiųjų poreikių lygis);
4) 75 metų ir vyresniems asmenims.
3. 100, 90, 80 arba 50 procentų bazinės ambulatoriniam gydymui skirtų kompensuojamųjų vaistų, įrašytų į Ligų ir kompensuojamųjų vaistų joms gydyti sąrašą, ir medicinos pagalbos priemonių, įrašytų į Kompensuojamųjų medicinos pagalbos priemonių sąrašą, kainos kompensuojama šio straipsnio 2 dalyje nenurodytiems apdraustiesiems, kuriems diagnozuotos ligos, sindromai ir būklės, įrašyti į Ligų ir kompensuojamųjų vaistų joms gydyti sąrašą arba Kompensuojamųjų medicinos pagalbos priemonių sąrašą pagal kompensavimo lygius. 100, 90, 80 arba 50 procentų bazinės ambulatoriniam gydymui skirtų specialiosios medicininės paskirties maisto produktų, įrašytų į Kompensuojamųjų medicinos pagalbos priemonių sąrašą, kainos kompensuojama apdraustiesiems, kuriems diagnozuotos ligos, sindromai ir būklės, įrašyti į Kompensuojamųjų medicinos pagalbos priemonių sąrašą pagal kompensavimo lygius.
4. 50 procentų bazinės ambulatoriniam gydymui skirtų medicinos pagalbos priemonių, įrašytų į Kompensuojamųjų medicinos pagalbos priemonių sąrašą, kainos kompensuojama šiems šio straipsnio 2 ir 3 dalyse nenurodytiems apdraustiesiems:
1) gaunantiems socialinio draudimo senatvės pensiją;
2) senatvės pensijos amžių sukakusiems asmenims, kurie gauna šalpos negalios pensiją, socialinę pensiją ar šalpos kompensaciją, arba asmenims, gaunantiems šalpos senatvės pensiją;
3) asmenims, kuriems nustatytas 30–40 procentų dalyvumo lygis (iki 2023 m. gruodžio 31 d. nustatytas 30–40 procentų darbingumo lygis ar iki 2005 m. liepos 1 d. pripažintiems II grupės invalidais).
5. Vaistų ir medicinos pagalbos priemonių, naudojamų hospitalizuotiems stacionarinėse asmens sveikatos priežiūros įstaigose apdraustiesiems gydyti, išlaidos apmokamos Privalomojo sveikatos draudimo fondo biudžeto lėšomis, išskyrus Lietuvos Respublikos sveikatos sistemos įstatymo 49 straipsnio 5 dalyje nurodytus atvejus.
6. Paciento priemokos už kompensuojamuosius vaistus, įrašytus į Ligų ir kompensuojamųjų vaistų joms gydyti sąrašą, ir medicinos pagalbos priemones bei specialiosios medicininės paskirties maisto produktus, įrašytus į Kompensuojamųjų medicinos pagalbos priemonių sąrašą, skiriamus senatvės pensijos amžių sukakusiems arba Lietuvos Respublikos asmens su negalia teisių apsaugos pagrindų įstatyme nurodytiems asmenims su negalia, kurių užpraeitą mėnesį gautų socialinio draudimo pensijų, išskyrus socialinio draudimo našlių pensiją (kartu su socialinio draudimo senatvės arba netekto dalyvumo (darbingumo (invalidumo) pensijų priemokomis), šalpos išmokų, valstybinių pensijų, kompensacinių išmokų profesionaliojo scenos meno įstaigų kūrybiniams darbuotojams, valstybinių signataro rentų, valstybinių signataro našlių ir našlaičių rentų, rentų buvusiems sportininkams, kompensacijų už ypatingas darbo sąlygas ir (ar) draudžiamųjų pajamų, kaip jos apibrėžtos Lietuvos Respublikos valstybinio socialinio draudimo įstatyme, suma sudaro mažiau kaip 100 procentų einamųjų metų minimalių vartojimo poreikių dydžio, apskaičiuoto Lietuvos Respublikos socialinės paramos išmokų atskaitos rodiklių ir bazinio bausmių ir nuobaudų dydžio nustatymo įstatymo nustatyta tvarka, arba 75 metų ir vyresniems asmenims, padengiamos Vyriausybės nustatyta tvarka.
7. Paciento priemokos už kompensuojamuosius vaistus, įrašytus į Ligų ir kompensuojamųjų vaistų joms gydyti sąrašą, asmenims, išskyrus šio straipsnio 6 dalyje nurodytus asmenis, padengiamos Vyriausybės nustatyta tvarka, jeigu per kalendorinius metus asmens sumokėtų paciento priemokų už vaistus suma yra didesnė negu trijų vidutinių metinių priemokų, apskaičiuotų pagal praėjusių kalendorinių metų duomenis, dydžių suma, tenkanti vienam asmeniui. Apskaičiuojant, ar asmens sumokėtų paciento priemokų už vaistus suma yra didesnė, negu nustatyta šioje dalyje, įtraukiamos ir dengiamos paciento priemokos tik už tuos vaistus, už kurių to paties bendrinio pavadinimo, stiprumo ir tos pačios farmacinės formos vaistinių preparatų dozuotę Kompensuojamųjų vaistinių preparatų kainyno grupėje bazinei kainai apskaičiuoti nustatyta paciento priemoka yra mažiausia. Vaistais, už kuriuos paciento priemoka yra mažiausia, taip pat laikomi Vyriausybės nustatytoje tvarkoje nurodyti vaistai.
8. Į Kompensuojamųjų medicinos pagalbos priemonių sąrašą įrašomi tik Valstybinės maisto ir veterinarijos tarnybos nustatyta tvarka Lietuvos Respublikos rinkoje notifikuoti specialiosios medicininės paskirties maisto produktai. Specialiosios medicininės paskirties maisto produktai apdraustiesiems kompensuojami pagal šio straipsnio 1, 3 ir 6 dalių nuostatas, taikant mutatis mutandis Farmacijos įstatyme nustatytą medicinos pagalbos priemonių kompensavimo tvarką.

### 64ad3f23aa92
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Privalomojo sveikatos draudimo taryba“, kuri paskutinį teisės aktą registre priėmė 2002-04-23
Register: „Privalomojo sveikatos draudimo taryba“ adopted 36 acts, the first 1999-02-11, the last 2002-04-23.
Adopted / register number of the citing law: Lietuvos Respublikos sveikatos draudimo įstatymas

---

## Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymas
Citing article, whole:
22 straipsnis. Savanoriškos nenuolatinės karo tarnybos kario statuso ypatumai
1. Kariai savanoriai ir kiti savanoriškos nenuolatinės karo tarnybos kariai dalyvauja pratybose ir mokymuose karinio vieneto sudėtyje, taip pat krašto apsaugos ministro pavedimu vykdo įstatymuose kariuomenei nustatytas užduotis. Išskyrus šio straipsnio 3 dalyje numatytą rengimąsi tarnybai tarptautinėse operacijose, taip pat dalyvavimą tarptautinėse pratybose bei pratybas ir mokymus mokomuosiuose kariniuose vienetuose, karių savanorių ir kitų savanoriškos nenuolatinės karo tarnybos karių rengimas vykdomas nuo 20 iki 50 dienų per vienus metus.
2. Pratybų ir mokymų trukmę, programas ir jų periodiškumą nustato kariuomenės vadas. Be išankstinio įspėjimo kariai savanoriai ir kiti savanoriškos nenuolatinės karo tarnybos kariai gali būti pašaukti į tarnybą iki 7 parų.
3. Karių savanorių ir kitų savanoriškos nenuolatinės karo tarnybos karių pratybos, mokymai ir tarnybos užduočių vykdymas laikomi valstybinių pareigų atlikimu. Darbdaviai privalo atleisti karius savanorius ir kitus savanoriškos nenuolatinės karo tarnybos karius nuo darbo ar darbo santykiams prilygintų teisinių santykių vykdymo jų pratybų, mokymų metu ar pašaukus juos vykdyti užduočių. Karius savanorius ir kitus savanoriškos nenuolatinės karo tarnybos karius, siunčiamus atlikti tarnybos tarptautinių operacijų kariniame vienete, darbdaviai privalo atleisti nuo darbo ar darbo santykiams prilygintų teisinių santykių vykdymo jų rengimosi tarnybai tarptautinėse operacijose ir tarnybos tarptautinėse operacijose metu.
4. Kariui savanoriui ar kitam savanoriškos nenuolatinės karo tarnybos kariui, pavyzdingai ištarnavusiam ne mažiau kaip 10 metų arba ypač pasižymėjusiam vykdant tarnybos užduotis, gali būti suteiktas Garbės savanorio ar Savanoriškos nenuolatinės karo tarnybos garbės kario vardas. Garbės savanorio ar Savanoriškos nenuolatinės karo tarnybos garbės kario vardo suteikimo ir Garbės ženklo nuostatus tvirtina krašto apsaugos ministras.
>>> 5. Lietuvos Respublikos piliečiui kariui savanoriui ar kitam savanoriškos nenuolatinės karo tarnybos kariui, atliekančiam krašto apsaugos savanorių karo tarnybą, ištarnavusiam Lietuvos kariuomenėje ne mažiau kaip 20 metų arba nepertraukiamai ne mažiau kaip 30 dienų dalyvavusiam tarptautinėse operacijose ar specialiosiose misijose, arba garbingai atliekant tarnybą paleistam iš karo tarnybos dėl sveikatos sutrikimo, kuris atsirado dėl priežasčių, susijusių su tarnybinių pareigų vykdymu, ar dėl priežasčių, susijusių su kario statusu, arba SSRS karinės agresijos laikotarpiu, 1991 m. sausio 11 d. – rugpjūčio 21 d., tarnaujant krašto apsaugos sistemoje gynusiam Lietuvos laisvę ir nepriklausomybę ir tarnavusiam iki 1993 m. rugpjūčio 31 d., iki Rusijos kariuomenės išvedimo iš Lietuvos Respublikos teritorijos, vadovaujantis krašto apsaugos ministro patvirtintais Lietuvos kariuomenės veterano vardo suteikimo nuostatais suteikiamas Lietuvos kariuomenės veterano vardas.

### x1121ee95911
Tool says: a time limit has passed.
Details: terminas 1993-08-31 ankstesnis už priėmimo datą 1998-05-05 | limit: 1993-08-31, adopted: 1998-05-05
Adopted / register number of the citing law: Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymas

---

## Lietuvos Respublikos įstatymas dėl Europos Sąjungos valstybių narių sprendimų baudžiamosiose bylose tarpusavio pripažinimo ir vykdymo
Citing article, whole:
6 straipsnis. Konsultacijos dėl sprendimo dėl laisvės atėmimo bausmės perdavimo vykdyti Lietuvos Respublikai
1. Jeigu kitos Europos Sąjungos valstybės narės kompetentinga institucija kreipiasi dėl konsultacijos siekdama nustatyti, ar sprendimo dėl laisvės atėmimo bausmės vykdymas Lietuvos Respublikoje sudarytų palankesnes sąlygas nuteistojo socialinei reabilitacijai, laisvės atėmimo vietų įstaiga patikrina, ar nuteistasis yra Lietuvos Respublikos pilietis, ar turi gyvenamąją vietą Lietuvos Respublikoje ir socialinių, šeimos, ekonominių ar kitų svarbių ryšių, siejančių jį su Lietuvos Respublika ir sudarančių palankesnes sąlygas nuteistojo socialinei reabilitacijai. Laisvės atėmimo vietų įstaiga turi teisę kreiptis į kitas institucijas dėl reikalingos informacijos ar nuomonės pateikimo. Įvertinusi surinktą informaciją, laisvės atėmimo vietų įstaiga kitos Europos Sąjungos valstybės narės kompetentingai institucijai gali pateikti pagrįstą nuomonę, kad sprendimą dėl laisvės atėmimo bausmės vykdant Lietuvos Respublikoje palankesnės sąlygos nuteistojo socialinei reabilitacijai nebus sudarytos.
>>> 2. Jeigu konsultacijų šio straipsnio 1 dalyje nustatyta tvarka nebuvo, laisvės atėmimo vietų įstaiga pagrįstą nuomonę kitos Europos Sąjungos valstybės narės kompetentingai institucijai gali pateikti ir savo iniciatyva ne vėliau kaip per penkias darbo dienas nuo dokumentų, nurodytų šio įstatymo [[7 straipsnio 1 dalyje]], gavimo dienos. Kai kitos Europos Sąjungos valstybės narės kompetentinga institucija, apsvarsčiusi pagrįstą nuomonę, nusprendžia, kad nėra tikslinga atšaukti Lietuvos Respublikai perduotą vykdyti sprendimą dėl laisvės atėmimo bausmės, laisvės atėmimo vietų įstaiga gautus dokumentus, nurodytus šio įstatymo 7 straipsnio 1 dalyje, teismui persiunčia per tris darbo dienas nuo kitos Europos Sąjungos valstybės narės kompetentingos institucijos atsakymo gavimo dienos.
3. Šio įstatymo 3 straipsnio 2 dalyje numatytais atvejais konsultacijos su kitos Europos Sąjungos valstybės narės kompetentinga institucija yra privalomos. Atsižvelgdama į konsultacijų rezultatus, laisvės atėmimo vietų įstaiga gali nesutikti, kad sprendimo dėl laisvės atėmimo bausmės vykdymas Lietuvos Respublikoje sudarys palankesnes sąlygas nuteistojo socialinei reabilitacijai, ir nedelsdama apie tai informuoja kitos Europos Sąjungos valstybės narės kompetentingą instituciją, ir grąžina jai šio įstatymo 7 straipsnio 1 dalyje nurodytus dokumentus, jeigu jie buvo gauti.
4. Šiame straipsnyje nurodyti laisvės atėmimo vietų įstaigos veiksmai yra neskundžiami.

### e8815f1d6560
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 6 str. 2 d. siunčia į 7 str. 1 d., o 7 str. 1 d. ( įstatymas dėl Europos Sąjungos valstybių narių sp) siunčia atgal į 6 str.
Reference: „7 straipsnio 1 dalyje“ at 6 str. 2 d.
The other provision (7 str. 1 d.): Laisvės atėmimo vietų įstaiga šio įstatymo 4 straipsnio 1 dalyje nurodytam teismui taip pat pateikia informaciją apie šio įstatymo 6 straipsnyje nustatyta tvarka vykusias konsultacijas, jeigu jų buvo, ir prideda susijusių dokumentų nuorašus.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl Europos Sąjungos valstybių narių sprendimų baudžiamosiose bylose tarpusavio pripažinimo ir vykdymo

---

## Lietuvos Respublikos Konstitucinio Teismo įstatymas
Citing article, whole:
68 straipsnis. Prašymo ištirti teisės akto atitikimą Konstitucijai atšaukimas
>>> ¶1 Konstitucinio Teismo pirmininkui sutinkant, prašymą ištirti teisės akto atitikimą Konstitucijai gali atšaukti jį padavusi institucija, Konstitucijos 106 straipsnio ketvirtojoje dalyje nurodytas asmuo tol, kol ta byla nepaskirta nagrinėti teisminiame posėdyje.

### 635d76ce5f6e
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos Konstitucinio Teismo įstatymas

---

## LIETUVOS RESPUBLIKOS MOKSLO IR STUDIJŲ ĮSTATYMO NR. XI-242 4, 5, 15, 17, 22, 42, 43, 44, 51, 53, 72^1, 75^3, 76^2, 80, 81, 82^1, 90 STRAIPSNIŲ PAKEITIMO IR ĮSTA
Citing article, whole:
17 straipsnis. 82^1 straipsnio pakeitimas
¶1 Pakeisti 82^1 straipsnio 3 dalies 2 punktą ir jį išdėstyti taip:
>>> ¶2 „2) turi 45 procentų ar mažesnį dalyvumo lygį (iki 2023 m. gruodžio 31 d. nustatytą 45 procentų ar mažesnį darbingumo lygį) arba sunkaus ar vidutinio neįgalumo lygį (iki 2023 m. gruodžio 31 d. – sunkų ar vidutinį neįgalumo lygį);“.

### x0043af5d836
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-04-25 | limit: 2023-12-31, adopted: 2024-04-25
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS MOKSLO IR STUDIJŲ ĮSTATYMO NR. XI-242 4, 5, 15, 17, 22, 42, 43, 44, 51, 53, 72^1, 75^3, 76^2, 80, 81, 82^1, 90 STRAIPSNIŲ PAKEITIMO IR ĮSTATYMO PAPILDYMO 24^2 STRAIPSNIU ĮSTATYMAS

### x018ac40b58c
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-04-25 | limit: 2023-12-31, adopted: 2024-04-25
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS MOKSLO IR STUDIJŲ ĮSTATYMO NR. XI-242 4, 5, 15, 17, 22, 42, 43, 44, 51, 53, 72^1, 75^3, 76^2, 80, 81, 82^1, 90 STRAIPSNIŲ PAKEITIMO IR ĮSTATYMO PAPILDYMO 24^2 STRAIPSNIU ĮSTATYMAS

---

## LIETUVOS RESPUBLIKOS VAIKO TEISIŲ APSAUGOS PAGRINDŲ ĮSTATYMO NR. I-1234 30 IR 36^4 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, long: the part in question whole, the rest shortened:
1 straipsnis. 30 straipsnio pakeitimas
1. Pakeisti 30 straipsnio 1 dalies nuostatą iki dvitaškio ir ją išdėstyti taip:
>>> „1. Asmenims, įsiteisėjusiu apkaltinamuoju teismo nuosprendžiu pripažintiems kaltais dėl nusikalstamų veikų žmogaus seksualinio apsisprendimo laisvei ir neliečiamumui, dėl vaiko išnaudojimo pornografijai, pelnymosi iš asmens prostitucijos, asmens įtraukimo į prostituciją ar disponavimo pornografinio turinio dalykais, kuriuose vaizduojamas vaikas arba asmuo pateikiamas kaip vaikas, vaiko pirkimo arba pardavimo (toliau kartu – seksualiniai nusikaltimai), taip pat dėl kitų tyčinių sunkių ir labai sunkių nusikaltimų: nusikaltimų žmoniškumui ir karo nusikaltimų (Baudžiamojo kodekso XV skyrius), Lietuvos valstybės nepriklausomybei, teritorijos vientisumui ir konstitucinei santvarkai (Baudžiamojo kodekso XVI skyrius), nužudymo (Baudžiamojo kodekso 129 straipsnis), prekybos žmonėmis (Baudžiamojo kodekso 147 straipsnis), vaiko pagrobimo ar naujagimių sukeitimo (Baudžiamojo kodekso 156 straipsnio 1 dalis), visuomenės saugumui (Baudžiamojo kodekso 249, 249^1, 250, 250^2, 250^4, 250^5 straipsniai, 251 straipsnio 2, 3, 4, 5 dalys, 251^1 straipsnio 1, 2, 3 dalys, 252 straipsnis), nusikaltimų, susijusių su disponavimu narkotinėmis ar psichotropinėmis, nuodingosiomis ar stipriai veikiančiomis medžiagomis (Baudžiamojo kodekso 260, 260^1 straipsnio^ 3, 4, 5 dalys, 261 straipsnis, 263 straipsnio 2, 3 dalys, 264 straipsnio 2 dalis, 266 straipsnio 3 dalis, 266^1 straipsnio 2, 3 dalis, 267 straipsnio 2 dalis, 267^1, 267^2 straipsnio 2 dalis, 267^3 straipsnis), arba dėl analogiškų veikų, nurodytų Baudžiamajame kodekse, galiojusiame iki 2003 m. gegužės 1 d., arba analogiškų veikų, nurodytų kitų valstybių baudžiamuosiuose įstatymuose, neatsižvelgiant į tai, ar teistumas yra išnykęs ar panaikintas, arba asmenims, padariusiems seksualinius nusikaltimus, bet atleistiems nuo baudžiamosios atsakomybės, taip pat asmenims, įsiteisėjusiu apkaltinamuoju teismo nuosprendžiu pripažintiems kaltais dėl kitų tyčinių nusikaltimų: sunkaus sveikatos sutrikdymo (Baudžiamojo kodekso 135 straipsnis), nesunkaus sveikatos sutrikdymo (Baudžiamojo kodekso 138 straipsnio 2 dalies 1, 4, 6 punktai), fizinio skausmo sukėlimo ar nežymaus sveikatos sutrikdymo (Baudžiamojo kodekso 140 straipsnio 3 dalis), išnaudojimo priverstiniam darbui ar paslaugoms (Baudžiamojo kodekso 147^1 straipsnio 2 dalis), vaiko įtraukimo į nusikalstamą veiką (Baudžiamojo kodekso 159 straipsnis), plėšimo (Baudžiamojo kodekso 180 straipsnio 2, 3 dalys), turto prievartavimo (Baudžiamojo kodekso 181 straipsnio 2, 3 dalys), nusikaltimų, susijusių su disponavimu ginklais, šaudmenimis, sprogmenimis, sprogstamosiomis ar radioaktyviosiomis medžiagomis arba karine įranga (Baudžiamojo kodekso 253 straipsnio 2 dalis, 253^2 straipsnio 2 dalis, 254, 256 straipsnio 2 dalis, 256^2 straipsnis), dėl neteisėto žmonių gabenimo per valstybės sieną (Baudžiamojo kodekso 292 straipsnio 2, 3, 4 dalys) arba dėl analogiškų veikų, nurodytų kitų valstybių baudžiamuosiuose įstatymuose, jeigu jų teistumas neišnykęs ar nepanaikintas, draudžiama:“.
2. Pakeisti 30 straipsnio 1 dalies 1 punktą ir jį išdėstyti taip:
„1) dirbti, užsiimti savanoriška veikla, atlikti praktiką ar stažuotis socialines, kultūros, švietimo, sporto ir sveikatos priežiūros paslaugas tik vaikams teikiančiose į […]
3. Papildyti 30 straipsnį 1^1 dalimi:
„1^1. Papildomus darbo ar bet kokios kitos veiklos, susijusios su vaikais, ribojimus asmenims gali taikyti teismas, skirdamas Baudžiamojo kodekso 68^1 straipsnyje numatyt […]
4. Pakeisti 30 straipsnio 5 dalį ir ją išdėstyti taip:
„5. Darbdavys, priimančioji organizacija, taip pat juridinis asmuo, kuris pasitelkia asmenį teikti paslaugas ar kuriame asmuo ketina atlikti praktiką ar stažuotis, gali p […]
5. Pakeisti 30 straipsnio 6 dalį ir ją išdėstyti taip:
„6. Asmenys, dirbdami, atlikdami praktiką, stažuotę ar užsiimdami savanoriška veikla šio straipsnio 1 dalies 1 ir 2 punktuose nurodytose įstaigose, įmonėse ir organizacij […]
6. Pakeisti 30 straipsnio 6 dalį ir ją išdėstyti taip:
„6. Asmenys, dirbdami, atlikdami praktiką, stažuotę ar užsiimdami savanoriška veikla šio straipsnio 1 dalies 1 ir 2 punktuose nurodytose įstaigose, įmonėse ir organizacij […]
7. Pakeisti 30 straipsnio 9 dalies nuostatą iki dvitaškio ir ją išdėstyti taip:
„9. Jeigu asmuo, kuriam taikomi šio straipsnio 1 dalyje nustatyti apribojimai, priimamas dirbti, atlieka praktiką, stažuojasi, pasitelkiamas savanoriauti, pradeda užsiimt […]
8. Pakeisti 30 straipsnio 10 dalies 2 punktą ir jį išdėstyti taip:
„2) jis įsiteisėjusiu apkaltinamuoju teismo nuosprendžiu yra pripažintas kaltu padaręs kitą, nei nurodyta šio straipsnio 1 dalyje, tyčinį nusikaltimą, jeigu teistumas už  […]

### xa461fe0021d
Tool says: a time limit has passed.
Details: terminas 2003-05-01 ankstesnis už priėmimo datą 2025-06-05 | limit: 2003-05-01, adopted: 2025-06-05
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VAIKO TEISIŲ APSAUGOS PAGRINDŲ ĮSTATYMO NR. I-1234 30 IR 36^4 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos akcinės bendrovės "Alytaus tekstilė" akcijų įsigijimo įstatymas
Citing article, whole:
4 straipsnis. Įstatymo įgyvendinimo tvarka
1. Sprendimą dėl akcinės bendrovės „Alytaus tekstilė“ akcijų pirkimo-pardavimo sutarčių, nurodytų šio Įstatymo 3 straipsnio 1 dalyje, sudarymo priima Vyriausybė. Vyriausybei pritarus šių sutarčių projektams, jas su fiziniais ir (ar) privačiais juridiniais asmenimis pasirašo valstybės įmonė Valstybės turto fondas.
>>> 2. Lėšos akcinės bendrovės „Alytaus tekstilė“ akcijoms įsigyti bei privalomam oficialiam pasiūlymui pagal Lietuvos Respublikos vertybinių popierių rinkos įstatymą įgyvendinti naudojamos iš asignavimų, skirtų Ūkio ministerijai pagal Lietuvos Respublikos 2003 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymą.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS ROLANDAS PAKSAS
______________

### f38ee6986710
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos ūkio ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-31
Register: „Lietuvos Respublikos ūkio ministerija“ adopted 4849 acts, the first 1997-01-21, the last 2018-12-31.
Adopted / register number of the citing law: Lietuvos Respublikos akcinės bendrovės "Alytaus tekstilė" akcijų įsigijimo įstatymas

---

## LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 ST
Citing article, whole:
22 straipsnis. 44 straipsnio pakeitimas
1. Pakeisti 44 straipsnio 2 dalį ir ją išdėstyti taip:
„2. Šio straipsnio 1 dalies 1 punkte nurodyta parama teikiama Lietuvos Respublikos Vyriausybės ar jos įgaliotos institucijos nustatyta tvarka Užimtumo tarnybos atrinktiems darbdaviams (toliau – subsidijos gavėjai) šio įstatymo 45 straipsnyje nurodytais atvejais, mokant subsidiją:
1) techninės pagalbos priemonėms, reikalingoms darbo vietai pritaikyti asmenims su negalia, ar darbo procese naudojamiems specialiems įrenginiams (mašinoms, aparatams, prietaisams, įrankiams, įtaisams), ar kitiems specialiems reikmenims, kurių reikia darbuotojui su negalia darbo funkcijoms atlikti, projektuoti, gaminti, pirkti ir montuoti (įrengti);
2) turto valdymo teise ne mažiau kaip 36 mėnesius nuo numatomos darbo vietos pritaikymo dienos valdomam pastatui (patalpai, patalpoms) remontuoti, siekiant užtikrinti aplinkos prieinamumą asmenims su negalia (aplinkos atitiktį asmenų su negalia poreikiams), pritaikant darbo vietos aplinką, gamybines ir poilsio patalpas, taip pat aplinką pritaikant neregiams, perkant, projektuojant, gaminant ir montuojant (įrengiant) specialius įrenginius ir kitą įrangą, be kurios darbuotojas su negalia nepajėgtų patekti į darbo vietą ar pastate esančias poilsio patalpas.“
2. Pakeisti 44 straipsnio 8 dalies 8 punktą ir jį išdėstyti taip:
„8) turi paskirtą baudą už šio įstatymo 56, 56^1,^ 57, 58 ar 59^1 straipsnyje nurodytą pažeidimą, taip pat jeigu subsidijos gavėjo vadovui ar kitam atsakingam asmeniui pagal Lietuvos Respublikos administracinių nusižengimų kodeksą paskirta administracinė nuobauda už nelegalų darbą arba pagal šį kodeksą paskirta antra per kalendorinius metus administracinė nuobauda už darbo įstatymų, darbuotojų saugos ir sveikatos norminių teisės aktų pažeidimus, nelaimingo atsitikimo darbe nuslėpimą, nustatytos pranešimo ir ištyrimo tvarkos, darbo užmokesčio apskaičiavimo ir mokėjimo tvarkos, darbo laiko apskaitos, laikinųjų darbuotojų darbo sąlygų bei komercinės ar ūkinės veiklos tvarkos pažeidimus.“
3. Pakeisti 44 straipsnio 9 dalį ir ją išdėstyti taip:
„9. Subsidijos gavėjas privalo:
>>> 1) apmokėti ne mažiau kaip 35 procentus kiekvienos darbo vietos steigimo ar pritaikymo išlaidų, išskyrus atvejus, kai įdarbinami asmenys su negalia (už kiekvieną darbuotoją su negalia, kuriam nustatytas sunkaus neįgalumo lygis (iki 2023 m. gruodžio 31 d. – sunkus neįgalumo lygis) ar 25 procentų neviršijantis dalyvumo lygis (iki 2023 m. gruodžio 31 d. – 0–25 procentų darbingumo lygis), – 20 procentų; už darbuotoją su negalia, kuriam nustatytas vidutinio neįgalumo lygis (iki 2023 m. gruodžio 31 d. – vidutinis neįgalumo lygis) ar 30–40 procentų dalyvumo lygis (iki 2023 m. gruodžio 31 d. – 30–40 procentų darbingumo lygis), – 30 procentų), ir įsteigtą ar pritaikytą darbo vietą išlaikyti ne mažiau kaip 36 mėnesius nuo Užimtumo tarnybos siųstų asmenų įdarbinimo. Darbdavys savo sprendimu gali nustatyti didesnę, negu nurodyta šiame punkte, nuosavų lėšų dalį, skiriamą darbo vietų steigimo ar pritaikymo išlaidoms apmokėti;
2) iki vienos iš paramos darbo vietoms steigti priemonių įgyvendinimo ir finansavimo sutarties pasirašymo dienos Užimtumo tarnybai pateikti šios sutarties įvykdymo užtikrinimą, kurio dydis – ne mažiau kaip 50 procentų numatytos skirti subsidijos sumos sutarties galiojimo laikotarpiu;
3) valstybės ir nuosavoms lėšoms atsidaryti specialią sąskaitą Lietuvos Respublikoje ar kitoje Europos Sąjungos valstybėje narėje veikiančioje kredito, mokėjimo ir (ar) elektroninių pinigų įstaigoje, iš kurios atsiskaitymai vykdomi atliekant mokėjimo pavedimus;
4) darbo vietą įsteigti ar pritaikyti ir Lietuvos Respublikos Vyriausybės ar jos įgaliotos institucijos nustatyta tvarka visiškai atsiskaityti su Užimtumo tarnyba už suteiktą subsidiją ne vėliau kaip per 10 mėnesių nuo vienos iš paramos darbo vietoms steigti priemonių įgyvendinimo ir finansavimo sutarties pasirašymo dienos;
5) savo lėšomis apdrausti ilgalaikį materialųjį turtą, kuriam įsigyti steigiant darbo vietą ar ją pritaikant buvo naudota subsidija, maksimaliu turto atkuriamosios vertės draudimu nuo visų galimų rizikos atvejų, nuo kurių draudžia subsidijos gavėjo pasirinkta draudimo bendrovė, ne mažiau kaip 36 mėnesiams nuo darbo vietos įsteigimo ar pritaikymo dienos, o šio straipsnio 7 dalies 4 punkte nurodytais atvejais – ne trumpiau kaip iki pratęsto įsteigtos darbo vietos išlaikymo laikotarpio pabaigos ir raštu ar elektroninių ryšių priemonėmis pateikti Užimtumo tarnybai draudimą įrodančius dokumentus (draudimo liudijimo kopiją).“
4. Pakeisti 44 straipsnio 10 dalies 3 punktą ir jį išdėstyti taip:
>>> „3) keisti įdarbinto asmens darbo vietą ar darbo funkcijas, nustatyti ne visą darbo laiką arba ne visą darbo savaitę, kaip nurodyta Lietuvos Respublikos darbo kodekse, jeigu to nebuvo numatęs paraiškoje gauti subsidiją darbo vietai (vietoms) steigti ar pritaikyti, išskyrus asmenų, kuriems nustatytas iki 25 procentų dalyvumo lygis (iki 2023 m. gruodžio 31 d. – 0–25 procentų darbingumo lygis) ar sunkaus neįgalumo lygis (iki 2023 m. gruodžio 31 d. – sunkus neįgalumo lygis) arba 30–40 procentų dalyvumo lygis (iki 2023 m. gruodžio 31 d. – 30–40 procentų darbingumo lygis) ar vidutinio neįgalumo lygis (iki 2023 m. gruodžio 31 d. – vidutinis neįgalumo lygis), arba 45–55 procentų dalyvumo lygis (iki 2023 m. gruodžio 31 d. – 45–55 procentų darbingumo lygis) ar lengvo neįgalumo lygis (iki 2023 m. gruodžio 31 d. – lengvas neįgalumo lygis) ir kurie dėl sveikatos būklės gali dirbti ne visą darbo dieną ar ne visą darbo savaitę, įdarbinimo atvejus.“
5. Pakeisti 44 straipsnio 11 dalį ir ją išdėstyti taip:
„11. Darbo vietai steigti ar pritaikyti ir asmeniui įdarbinti vienu metu gali būti taikomas tik vienas iš šio straipsnio 1 dalyje nurodytų paramos būdų. Darbdavys negali į darbo vietą, įsteigtą šio straipsnio 1 dalies 2 ir 3 punktuose nustatytos paramos lėšomis, įdarbinti asmens pagal remiamojo įdarbinimo priemones, išskyrus šio įstatymo 41 straipsnio 3 dalyje nurodytą atvejį, kai darbo vietos išlaikomos šio įstatymo 25 straipsnio 10 punkte nurodytiems užimtiems asmenims.“

### x745db634711
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-05-16 | limit: 2023-12-31, adopted: 2024-05-16
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 STRAIPSNIŲ, IV SKYRIAUS PAKEITIMO IR ĮSTAT

### xa75b3d9c7a8
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-05-16 | limit: 2023-12-31, adopted: 2024-05-16
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 STRAIPSNIŲ, IV SKYRIAUS PAKEITIMO IR ĮSTAT

### x4f7155efba9
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-05-16 | limit: 2023-12-31, adopted: 2024-05-16
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 STRAIPSNIŲ, IV SKYRIAUS PAKEITIMO IR ĮSTAT

### x24e2b427d41
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-05-16 | limit: 2023-12-31, adopted: 2024-05-16
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 STRAIPSNIŲ, IV SKYRIAUS PAKEITIMO IR ĮSTAT

### x859fcca3ad8
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-05-16 | limit: 2023-12-31, adopted: 2024-05-16
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 STRAIPSNIŲ, IV SKYRIAUS PAKEITIMO IR ĮSTAT

### x1c949b1fbcb
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-05-16 | limit: 2023-12-31, adopted: 2024-05-16
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 STRAIPSNIŲ, IV SKYRIAUS PAKEITIMO IR ĮSTAT

### x6eaa81fa84f
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-05-16 | limit: 2023-12-31, adopted: 2024-05-16
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 STRAIPSNIŲ, IV SKYRIAUS PAKEITIMO IR ĮSTAT

### x8e5f5f00925
Tool says: a time limit has passed.
Details: terminas 2023-12-31 ankstesnis už priėmimo datą 2024-05-16 | limit: 2023-12-31, adopted: 2024-05-16
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 4, 5^1, 16, 17, 20, 24, 25, 30^1, 30^2, 31, 32, 35, 38, 39^3, 40, 41, 42, 43, 44, 45, 47, 48, 48^1, 50 STRAIPSNIŲ, IV SKYRIAUS PAKEITIMO IR ĮSTAT

---

## LIETUVOS RESPUBLIKOS KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO NR. VIII-723 PAKEITIMO ĮSTATYMAS
Citing article, whole:
1 straipsnis. 2 straipsnio pakeitimas
1. Pakeisti 2 straipsnio 5 dalį ir ją išdėstyti taip:
„5. Dalinys – batalionas arba jam prilygintas (susidedantis bent iš dviejų kuopų ar joms prilygintų karinių vienetų) patvirtintos nuolatinės struktūros karinis vienetas.“
2. Pakeisti 2 straipsnio 38 dalį ir ją išdėstyti taip:
„38. Aktyvusis kariuomenės personalo rezervas, aktyviojo kariuomenės personalo rezervo karys, tarnyba aktyviajame kariuomenės personalo rezerve, parengtasis kariuomenės personalo rezervas ir privalomoji karo tarnyba suprantami taip, kaip jie apibrėžiami Karo prievolės ir alternatyviosios krašto apsaugos tarnybos įstatyme.“
3. Pakeisti 2 straipsnio 40 dalį ir ją išdėstyti taip:
>>> „40. Lietuvos kariuomenės veteranas – Lietuvos Respublikos pilietis, profesinėje karo tarnyboje ir (ar) savanoriškoje nenuolatinėje karo tarnyboje ištarnavęs ne mažiau kaip 20 metų arba nepertraukiamai ne mažiau kaip 30 dienų dalyvavęs tarptautinėse operacijose ar specialiosiose misijose, arba garbingai atlikdamas tarnybą paleistas iš karo tarnybos dėl sveikatos sutrikimo, kuris atsirado dėl priežasčių, susijusių su tarnybinių pareigų vykdymu, ar dėl priežasčių, susijusių su kario statusu, arba Sovietų Socialistinių Respublikų Sąjungos (toliau – SSRS) karinės agresijos laikotarpiu, 1991 m. sausio 11 d. – rugpjūčio 21 d., tarnaudamas krašto apsaugos sistemoje gynęs Lietuvos laisvę ir nepriklausomybę ir krašto apsaugos sistemoje tarnavęs iki 1993 m. rugpjūčio 31 d., iki Rusijos kariuomenės išvedimo iš Lietuvos Respublikos teritorijos. Lietuvos karo veterano vardas piliečiui suteikiamas krašto apsaugos ministro sprendimu.“

### xadb5590c518
Tool says: a time limit has passed.
Details: terminas 1993-08-31 ankstesnis už priėmimo datą 2023-12-14 | limit: 1993-08-31, adopted: 2023-12-14
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS KRAŠTO APSAUGOS SISTEMOS ORGANIZAVIMO IR KARO TARNYBOS ĮSTATYMO NR. VIII-723 PAKEITIMO ĮSTATYMAS

---

## LIETUVOS RESPUBLIKOS ELEKTROS ENERGETIKOS ĮSTATYMO NR. VIII-1881 2, 9, 34, 43, 44, 45, 46, 46^1, 47, 49, 51, 52 IR 60 STRAIPSNIŲ PAKEITIMO IR ĮSTATYMO PAPILDYMO
Citing article, long: the part in question whole, the rest shortened:
4 straipsnis. 43 straipsnio pakeitimas
Pakeisti 43 straipsnį ir jį išdėstyti taip:
„43 straipsnis. Visuomeninis elektros energijos tiekimas
1. Visuomeninis tiekėjas privalo sudaryti sutartis ir šioje dalyje nurodytais terminais tiekti elektros energiją visuomenine elektros energijos kaina visiems jam išduotoj […]
>>> 1) 2021 m. sausio 1 d. – visiems buitiniams vartotojams, kurių faktinis elektros energijos suvartojimas objekte laikotarpiu nuo 2019 m. birželio 1 d. iki 2020 m. gegužės 31 d. yra ne mažesnis kaip 5 000 kWh, taip pat buitiniams vartotojams, kurių objektai prijungti prie vidutinės įtampos elektros tinklų, išskyrus vartotojus, nurodytus šio įstatymo 69 straipsnio 14 ir 15 dalyse, ir pažeidžiamus vartotojus, kurie laikotarpiu nuo 2019 m. birželio 1 d. iki 2020 m. gruodžio 31 d. bent kartą buvo įgiję pažeidžiamo vartotojo statusą;
>>> 2) 2022 m. sausio 1 d. – visiems buitiniams vartotojams, kurių faktinis elektros energijos suvartojimas objekte laikotarpiu nuo 2020 m. birželio 1 d. iki 2021 m. gegužės 31 d. yra ne mažesnis kaip 1 000 kWh, išskyrus vartotojus, nurodytus šio įstatymo 69 straipsnio 14 ir 15 dalyse, ir pažeidžiamus vartotojus, kurie laikotarpiu nuo 2020 m. birželio 1 d. iki 2021 m. gruodžio 31 d. bent kartą buvo įgiję pažeidžiamo vartotojo statusą;
3) 2023 m. sausio 1 d. – visiems likusiems vartotojams, kuriems elektros energija tiekiama visuomenine elektros energijos kaina, įskaitant vartotojus, nurodytus šio įstat […]
2. Visuomeninis tiekėjas:
1) ne vėliau kaip iki 2021 m. rugpjūčio 1 d. raštu ir (ar) elektroninių ryšių priemonėmis informuoja šio straipsnio 1 dalies 2 ir 3 punktuose nurodytus vartotojus apie su […]
2) elektroninių ryšių priemonėmis pateikdamas vartotojų objektų numerius ne vėliau kaip iki 2021 m. rugpjūčio 1 d. informuoja skirstomųjų tinklų operatorių apie šio strai […]
3) ne vėliau kaip iki 2022 m. gegužės 1 d. raštu ir (ar) elektroninių ryšių priemonėmis šio straipsnio 1 dalies 3 punkte nurodytiems vartotojams pateikia šio straipsnio 2 […]
3. Skirstomųjų tinklų operatorius:
>>> 1) iš visuomeninio tiekėjo gavęs informaciją apie numatomą elektros energijos tiekimo visuomenine elektros energijos kaina nutraukimą konkretiems šio straipsnio 1 dalies 2 ir 3 punktuose nurodytiems vartotojams, duomenų teikimo sutartyje nustatyta tvarka perduoda visiems to pageidaujantiems nepriklausomiems tiekėjams šių vartotojų duomenis: objekto numerį, objekto adresą, kontaktinę informaciją: telefono ryšio numerį ir elektroninio pašto adresą, jeigu tokius duomenis skirstomųjų tinklų operatorius turi, vartotojo pasirinktą tarifą ar tarifo planą, įskaitant laiko zonų skaičių, per kalendorinį mėnesį objekte suvartotos elektros energijos kiekį per 12 kalendorinių mėnesių nuo 2020 m. birželio 1 d. iki 2021 m. gegužės 31 d. (kai nepriklausomiems tiekėjams perduodami šio straipsnio 1 dalies 2 ir 3 punktuose nurodytų vartotojų duomenys) ir nuo 2021 m. sausio 1 d. iki 2021 m. gruodžio 31 d. (kai nepriklausomiems tiekėjams perduodami šio straipsnio 1 dalies 3 punkte nurodytų vartotojų duomenys) laikotarpį;
2) nepriklausomiems tiekėjams perduoda vartotojų, kurių elektros įrenginiai pirmą kartą prie skirstomųjų tinklų prijungiami po 2022 m. gegužės 1 d. ir kuriems elektros en […]
4. Skirstomųjų tinklų operatorius neteikia vartotojų duomenų nepriklausomam tiekėjui, jeigu vartotojas nesutinka, kad jo duomenys būtų perduoti, ir apie tai jis ne vėliau […]
5. Šio straipsnio 3 dalies 1 punkte nurodytus duomenis skirstomųjų tinklų operatorius perduoda nepriklausomiems tiekėjams ne anksčiau kaip 2021 m. rugsėjo 1 d., kai apie  […]
6. Kai vartotojo duomenys šio straipsnio 5 dalyje nustatyta tvarka yra perduoti nepriklausomam tiekėjui, apie savo nesutikimą tvarkyti vartotojo duomenis vartotojas infor […]
7. Nepriklausomi tiekėjai šiame straipsnyje nustatyta tvarka gautus vartotojų duomenis turi teisę tvarkyti (įskaitant teisę ir pareigą juos saugoti) tiek, kiek to reikia  […]
8. Nepriklausomi tiekėjai, pasibaigus šio straipsnio 7 dalyje nurodytam terminui, vartotojų, kuriems užtikrinamas garantinis tiekimas, kas mėnesį skirstomųjų tinklų opera […]
9. Nepriklausomi tiekėjai turi naudotis tik aktualiais skirstomųjų tinklų operatoriaus nepriklausomiems tiekėjams perduotais vartotojų duomenimis.
10. Kol šio straipsnio 5 dalyje nustatyta tvarka ir terminais skirstomųjų tinklų operatorius vartotojų duomenų neperdavė nepriklausomiems tiekėjams, visuomeniniam tiekėju […]
11. Jeigu vienas asmuo vykdo visuomeninio teikimo veiklą ir nepriklausomo tiekimo veiklą, šis asmuo negali naudotis jo valdomais visuomeninio tiekimo veiklos vartotojų du […]
12. Buitiniams vartotojams, nepasirinkusiems nepriklausomo elektros energijos tiekėjo ar kai jų pasirinktas nepriklausomas tiekėjas nevykdo prisiimtų įsipareigojimų tiekt […]
13. Tinklų operatorius ne vėliau kaip prijungimo prie elektros tinklų dieną informuoja buitinį vartotoją, nepasirinkusį nepriklausomo tiekėjo, apie visuomeninį tiekėją, u […]
14. Visuomeninis tiekėjas neprivalo vykdyti šiame straipsnyje nurodytų reikalavimų, jeigu tai padaryti trukdo nuo visuomeninio tiekėjo nepriklausančios aplinkybės, tarp j […]

### x9bb33926ff2
Tool says: a time limit has passed.
Details: terminas 2020-05-31 ankstesnis už priėmimo datą 2021-06-30 | limit: 2020-05-31, adopted: 2021-06-30
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ELEKTROS ENERGETIKOS ĮSTATYMO NR. VIII-1881 2, 9, 34, 43, 44, 45, 46, 46^1, 47, 49, 51, 52 IR 60 STRAIPSNIŲ PAKEITIMO IR ĮSTATYMO PAPILDYMO 46^2 IR 52^1 STRAIPSNIAIS ĮSTATYMAS

### x107dd4434c3
Tool says: a time limit has passed.
Details: terminas 2020-12-31 ankstesnis už priėmimo datą 2021-06-30 | limit: 2020-12-31, adopted: 2021-06-30
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ELEKTROS ENERGETIKOS ĮSTATYMO NR. VIII-1881 2, 9, 34, 43, 44, 45, 46, 46^1, 47, 49, 51, 52 IR 60 STRAIPSNIŲ PAKEITIMO IR ĮSTATYMO PAPILDYMO 46^2 IR 52^1 STRAIPSNIAIS ĮSTATYMAS

### x14ffb69a384
Tool says: a time limit has passed.
Details: terminas 2021-05-31 ankstesnis už priėmimo datą 2021-06-30 | limit: 2021-05-31, adopted: 2021-06-30
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ELEKTROS ENERGETIKOS ĮSTATYMO NR. VIII-1881 2, 9, 34, 43, 44, 45, 46, 46^1, 47, 49, 51, 52 IR 60 STRAIPSNIŲ PAKEITIMO IR ĮSTATYMO PAPILDYMO 46^2 IR 52^1 STRAIPSNIAIS ĮSTATYMAS

### x9ca5869322f
Tool says: a time limit has passed.
Details: terminas 2021-05-31 ankstesnis už priėmimo datą 2021-06-30 | limit: 2021-05-31, adopted: 2021-06-30
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ELEKTROS ENERGETIKOS ĮSTATYMO NR. VIII-1881 2, 9, 34, 43, 44, 45, 46, 46^1, 47, 49, 51, 52 IR 60 STRAIPSNIŲ PAKEITIMO IR ĮSTATYMO PAPILDYMO 46^2 IR 52^1 STRAIPSNIAIS ĮSTATYMAS

---

## Lietuvos Respublikos laisvės gynėjo teisinio statuso įstatymas
Citing article, whole:
9 straipsnis. Laisvės gynėjo teisinio statuso pripažinimo komisija
1. Laisvės gynėjo teisinį statusą pripažįsta, pažymėjimus išduoda ir jų apskaitą tvarko Laisvės gynėjo teisinio statuso pripažinimo komisija (toliau – Komisija), sudaryta iš Lietuvos Respublikos krašto apsaugos ministerijos, Lietuvos Respublikos vidaus reikalų ministerijos, Lietuvos Respublikos valstybės saugumo departamento, Muitinės departamento prie Lietuvos Respublikos finansų ministerijos, Lietuvos Respublikos vadovybės apsaugos tarnybos, Lietuvos gyventojų genocido ir rezistencijos tyrimo centro ir Lietuvos šaulių sąjungos atstovų. Komisijos narių skaičių, jos kompetenciją, sudarymo ir pirmininko skyrimo, sprendimų priėmimo tvarką nustato Lietuvos Respublikos Vyriausybė ar jos įgaliota institucija.
2. Dėl laisvės gynėjo teisinio statuso pripažinimo į Komisiją gali kreiptis šio įstatymo 2–8 straipsniuose nustatytus laisvės gynėjo teisinio statuso pripažinimo kriterijus atitinkantys asmenys, jų artimieji giminaičiai (sutuoktiniai, tėvai, vaikai, įvaikiai, taip pat broliai ir seserys), taip pat krašto apsaugos ministras, vidaus reikalų ministras, Valstybės saugumo departamento direktorius, Muitinės departamento generalinis direktorius, Vadovybės apsaugos tarnybos direktorius, Lietuvos gyventojų genocido ir rezistencijos tyrimo centro generalinis direktorius, Lietuvos šaulių sąjungos vadas.
>>> 3. Laisvės gynėjo teisinis statusas nepripažįstamas asmenims, kurie iki 1991 m. rugpjūčio 21 d. pasišalino iš tarnybos vietos, vadovybės buvo nušalinti nuo pareigų arba dėl tarnybinio nusižengimo atleisti iš tarnybos. Laisvės gynėjo teisinis statusas gali būti nepripažįstamas asmenims, kurie nuteisti už tyčinį nusikaltimą ar kurių įvykdyta ar vykdoma veikla nedera su laisvės gynėjo statusu.
4. Laisvės gynėjo teisinis statusas nepripažįstamas asmenims, kurie neatitinka šio įstatymo 2–8 straipsniuose nustatytų laisvės gynėjo teisinio statuso pripažinimo kriterijų.
5. Komisija sprendimą dėl laisvės gynėjo teisinio statuso pripažinimo ar nepripažinimo turi priimti ne vėliau kaip per 6 mėnesius nuo prašymo ir dokumentų gavimo dienos.
6. Pareiškėjas Komisijos sprendimą nepripažinti laisvės gynėjo teisinio statuso gali apskųsti administraciniam teismui per 30 dienų nuo pranešimo gavimo dienos, vadovaudamasis Lietuvos Respublikos administracinių bylų teisenos įstatymu. Dėl Komisijos priimtų sprendimų pripažinti laisvės gynėjo statusą ar nepripažinti laisvės gynėjo statuso organizacijos ar fiziniai asmenys gali kreiptis į teismą su pareiškimu, kad būtų apgintas viešasis interesas arba apgintos asmenų teisės bei įstatymų saugomi interesai.
7. Laisvės gynėjo teisinis statusas gali būti panaikintas tik teismo sprendimu.

### x582ebf79297
Tool says: a time limit has passed.
Details: terminas 1991-08-21 ankstesnis už priėmimo datą 2021-06-10 | limit: 1991-08-21, adopted: 2021-06-10
Adopted / register number of the citing law: Lietuvos Respublikos laisvės gynėjo teisinio statuso įstatymas

---

## Lietuvos Respublikos paslaugų įstatymas
Citing article, whole:
10 straipsnis. Laisvės teikti paslaugas apribojimai išimtiniais atvejais
1. Lietuvos Respublikos kompetentinga institucija, nesilaikydama šio įstatymo 9 straipsnio 1–4 dalyse nustatytų reikalavimų, valstybės narės teikėjui, laikinai teikiančiam paslaugas Lietuvos Respublikoje, išimtiniais atvejais įstatymų nustatyta tvarka gali taikyti laisvę teikti paslaugas ribojančias priemones, susijusias su jo teikiamų paslaugų saugumo užtikrinimu. Konkrečios priemonės nustatomos tam tikrų paslaugų teikimo veiklą reglamentuojančiuose teisės aktuose.
>>> 2. Laisvę teikti paslaugas ribojančias priemones šio straipsnio 1 dalyje nurodytu atveju galima taikyti tik laikantis šio įstatymo [[27 straipsnyje]] nustatytos tvarkos ir šiomis sąlygomis:
1) dėl nuostatų, kuriomis vadovaujantis taikomos šio straipsnio 1 dalyje nurodytos priemonės, nėra priimta Europos Sąjungos teisės aktų;
2) taikomos priemonės gavėjus apsaugo labiau negu tuo atveju, jei priemonių būtų imtasi teikėjo įsteigimo valstybėje narėje;
3) teikėjo įsteigimo valstybė narė netaikė jokių priemonių arba jos, Lietuvos Respublikos kompetentingos institucijos nuomone, buvo nepakankamos;
4) taikomos priemonės yra proporcingos.

### 4781c798a93b
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 10 str. 2 d. siunčia į 27 str., o 27 str. 2 d. ( paslaugų įstatymas) siunčia atgal į 10 str.
Reference: „27 straipsnyje“ at 10 str. 2 d.
The other provision (27 str. 2 d.): Šio įstatymo 10 straipsnyje nustatytais atvejais Lietuvos Respublikos kompetentinga institucija pateikia valstybės narės teikėjo įsteigimo valstybės narės kompetentingai institucijai prašymą dėl priemonių konkrečiam teikėjui taikymo ir prideda prašymą pagrindžiančią informaciją.
Adopted / register number of the citing law: Lietuvos Respublikos paslaugų įstatymas

### ff881b3de181
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 10 str. 2 d. siunčia į 27 str., o 27 str. 1 d. ( paslaugų įstatymas) siunčia atgal į 10 str.
Reference: „27 straipsnyje“ at 10 str. 2 d.
The other provision (27 str. 1 d.): Ketindama taikyti šio įstatymo 10 straipsnio nuostatas, Lietuvos Respublikos kompetentinga institucija vadovaujasi šiame straipsnyje nustatyta tvarka.
Adopted / register number of the citing law: Lietuvos Respublikos paslaugų įstatymas

---

## LIETUVOS RESPUBLIKOS SOCIALINIŲ PASLAUGŲ ĮSTATYMO NR. X-493 1, 2, 3, 4, 6, 8, 11, 14, 15, 16, 17, 18, 19, 20, 26, 29, 34, 38 STRAIPSNIŲ PAKEITIMO, ĮSTATYMO PAPI
Citing article, long: the part in question whole, the rest shortened:
16 straipsnis. 20 straipsnio pakeitimas
1. Pakeisti 20 straipsnį ir jį išdėstyti taip:
„20 straipsnis. Socialinis darbas
1. Socialinį darbą dirba socialiniai darbuotojai. Socialinis darbas yra į praktinę veiklą orientuota profesinė veikla, įgalinanti asmenis, šeimas, asmenų (šeimų) grupes i […]
2. Socialinio darbo lygmenys:
1) mikrolygmuo – socialinis darbas orientuotas į asmenis ir (ar) šeimas. Tai yra asmenų ir (ar) šeimų psichosocialinis konsultavimas, tarpininkavimas, atvejo vadyba ir ki […]
2) mezolygmuo – socialinis darbas orientuotas į mažas asmenų (šeimų) grupes, institucijas ir (ar) organizacijas, veiklą vykdančias socialinio darbo įgyvendinimo srityse.  […]
3) makrolygmuo – socialinis darbas orientuotas į bendruomenės socialinius pokyčius, veikla vykdoma bendruomenėje įvairiose socialinio darbo įgyvendinimo srityse, socialin […]
3. Socialinio darbo įgyvendinimo sritys:
1) socialinė apsauga – socialinis darbuotojas, veikdamas socialinės apsaugos srityje, dirba socialinį darbą: teikia socialines paslaugas ir kitą reikalingą pagalbą asmeni […]
2) sveikatos priežiūra – socialinis darbuotojas, veikdamas sveikatos priežiūros specialistų komandoje, dirba socialinį darbą, siekdamas įgalinti pacientą ir jo šeimą sprę […]
3) švietimas – socialinis darbuotojas, veikdamas švietimo srityje, dirba socialinį darbą, siekdamas įgalinti sunkumų formaliojo švietimo sistemoje patiriančius asmenis ir […]
4) teisėtvarka – socialinis darbuotojas, veikdamas teisėtvarkos srityje, dirba socialinį darbą su įtariamuoju, kaltinamuoju, nuteistuoju ir (ar) nukentėjusiuoju pripažint […]
5) užimtumas – socialinis darbuotojas, veikdamas užimtumo srityje, siekia asmens užimtumo ir socialinės įtraukties didinimo;
6) krašto apsauga – socialinis darbuotojas, veikdamas krašto apsaugos srityje, organizuoja socialinių paslaugų teikimą krašto apsaugos sistemoje tarnaujantiems (dirbantie […]
4. Socialinis darbuotojas profesinėje veikloje vadovaujasi šio įstatymo 4 straipsnio 11 punkte nurodytu principu ir šiais socialinio darbo įgyvendinimo principais:
1) sąžiningumo – socialinis darbuotojas veikia sąžiningai, patikimai, empatiškai, pirmenybę teikdamas geriausiems asmens (šeimos) interesams;
2) bendradarbiavimo – socialinis darbuotojas siekia kurti, palaikyti ir stiprinti santykius tarp asmenų, šeimų, bendruomenių ir santykius visuomenėje, kurdamas ir skatind […]
3) profesionalumo užtikrinimo – socialinis darbuotojas analizuoja savo profesinėje veikloje priimamus sprendimus, atliekamus veiksmus, pasiektus rezultatus ir nuolat tobu […]
5. Socialinis darbuotojas nuolat, ne mažiau kaip 16 akademinių valandų per kalendorinius metus, tobulina profesinę kompetenciją, jo veikla vertinama socialinės apsaugos i […]
6. Dirbti socialiniu darbuotoju turi teisę:
1) asmuo, įgijęs socialinio darbo kvalifikacinį (profesinio bakalauro, bakalauro, magistro) laipsnį arba baigęs socialinio darbo studijų krypties programą ir įgijęs socia […]
>>> 2) asmuo, iki 2014 m. gruodžio 31 d. įgijęs kitą kvalifikacinį (profesinio bakalauro, bakalauro, magistro) laipsnį ir socialinio darbuotojo kvalifikaciją ar baigęs socialinio darbo studijų programą, ar socialinės apsaugos ir darbo ministro nustatyta tvarka baigęs socialinio darbuotojo praktinei veiklai pasirengti skirtus mokymus, arba
3) asmuo, įgijęs socialinės pedagogikos kvalifikacinį (profesinio bakalauro, bakalauro, magistro) laipsnį ar socialinio pedagogo kvalifikaciją, jeigu jis dirba su vaikais […]
7. Socialinių paslaugų įstaigos socialinių paslaugų teikimo tikslais turi teisę tvarkyti asmens duomenis, įskaitant specialių kategorijų asmens duomenis, susijusius su as […]
8. Socialinis darbuotojas turi teisę:
1) pasirinkti asmens (šeimos) ir (ar) bendruomenės poreikius atitinkančius socialinio darbo metodus;
2) dirbti psichologiškai ir (ar) fiziškai saugioje aplinkoje, higienos normas atitinkančioje darbo vietoje;
3) atsisakyti dirbti su agresyviai besielgiančiu asmeniu (šeima), jeigu toks asmens (šeimos) elgesys kelia grėsmę jo sveikatai ir (ar) gyvybei ir jeigu darbdavys neužtikr […]
9. Socialinis darbuotojas privalo:
1) skatinti socialinę kaitą visais socialinio darbo lygmenimis, domėtis socialinio darbo naujovėmis, jas taikyti socialiniame darbe;
2) laikytis socialinio darbo įgyvendinimo principų.
10. Socialinis darbuotojas atsako už asmens (šeimos) ir (ar) bendruomenės poreikius atitinkančių socialinio darbo metodų pasirinkimą ir taikymą visais socialinio darbo ly […]
11. Socialinis darbuotojas, nesant jo kaltės, neatsako už asmens (šeimos) ir (ar) bendruomenės elgesį, asmens (šeimos) ir (ar) bendruomenės priimtus sprendimus ir jų pada […]
12. Europos Sąjungos valstybių narių piliečių, Europos ekonominės erdvės valstybių piliečių, Šveicarijos Konfederacijos piliečių, trečiųjų valstybių piliečių socialinių d […]
13. Šio straipsnio 6 ir 7 dalių reikalavimai netaikomi iš kitos Europos Sąjungos valstybės narės, Europos ekonominės erdvės valstybės ar Šveicarijos Konfederacijos ne ilg […]
2. Pakeisti 20 straipsnio 5 dalį ir ją išdėstyti taip:
„5. Socialinių darbuotojų veikla vertinama socialinės apsaugos ir darbo ministro nustatyta tvarka.“
3. Papildyti 20 straipsnio 9 dalį 3 punktu:
„3) profesinėje veikloje vadovautis Socialinių paslaugų srities darbuotojų etikos kodeksu.“

### xcec2f872936
Tool says: a time limit has passed.
Details: terminas 2014-12-31 ankstesnis už priėmimo datą 2021-12-23 | limit: 2014-12-31, adopted: 2021-12-23
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SOCIALINIŲ PASLAUGŲ ĮSTATYMO NR. X-493 1, 2, 3, 4, 6, 8, 11, 14, 15, 16, 17, 18, 19, 20, 26, 29, 34, 38 STRAIPSNIŲ PAKEITIMO, ĮSTATYMO PAPILDYMO 6^1, 19^3, 20^1, 20^2 sTRAIPSNIAIS

---

## Lietuvos Respublikos 2008 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas
Citing article, whole:
5 straipsnis. Specialios tikslinės dotacijos mokinio krepšeliui finansuoti naudojimas
1. Nustatyti, kad, įvykdžius bendruosius ugdymo planus ir visiškai patenkinus mokinio krepšelio poreikį, likusi nepanaudota suma nuo liepos 1 dienos (mokslo metų pabaiga) ir nuo kitų mokslo metų gruodžio 1 dienos gali būti perskirstyta kitoms mokymo reikmėms finansuoti.
>>> 2. Įpareigoti savivaldybes atsiskaityti Švietimo ir mokslo ministerijai už priskirtosios (ribotai savarankiškos) funkcijos – vaikų, jaunimo ir suaugusiųjų bendrojo lavinimo organizavimas – dalies (mokinio krepšelis) atlikimą šios ministerijos nustatyta tvarka.

### 340939c80591
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2008 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

---

## Lietuvos Respublikos pilietybės įstatymas
Citing article, whole:
9 straipsnis. Lietuvos Respublikos pilietybės atkūrimas
>>> 1. Asmenys, iki 1940 m. birželio 15 d. turėję Lietuvos Respublikos pilietybę, ir jų palikuonys, kurie iki šio įstatymo įsigaliojimo nėra įgiję Lietuvos Respublikos pilietybės, turi neterminuotą teisę atkurti Lietuvos Respublikos pilietybę, neatsižvelgiant į tai, kokioje valstybėje – Lietuvos Respublikoje ar kitoje valstybėje – jie nuolat gyvena.
2. Šio straipsnio 1 dalyje nurodyti asmenys Lietuvos Respublikos pilietybę gali atkurti, jeigu jie nėra kitos valstybės piliečiai. Reikalavimas atsisakyti kitos valstybės pilietybės netaikomas asmenims, kurie pagal šio įstatymo 7 straipsnio 2, 3 ar 4 punktą gali būti kartu Lietuvos Respublikos ir kitos valstybės piliečiai.
3. Lietuvos Respublikos pilietybė neatkuriama, jeigu yra šio įstatymo 22 straipsnio 1 ar 2 punkte nurodytų aplinkybių.
4. Lietuvos Respublikos pilietybė gali būti atkurta tik vieną kartą.

### xc979fa0ddcd
Tool says: a time limit has passed.
Details: terminas 1940-06-15 ankstesnis už priėmimo datą 2010-12-02 | limit: 1940-06-15, adopted: 2010-12-02
Adopted / register number of the citing law: Lietuvos Respublikos pilietybės įstatymas

---

## Lietuvos Respublikos su nekilnojamuoju turtu susijusio kredito įstatymas
Citing article, whole:
29 straipsnis. Viešasis vieno kredito davėjo vardu veikiančių priklausomų kredito tarpininkų sąrašas
1. Asmuo turi teisę vykdyti priklausomo kredito tarpininko veiklą, veikdamas vieno kredito davėjo vardu, tik tada, kai kredito davėjas įrašo jį į viešąjį vieno kredito davėjo vardu veikiančių priklausomų kredito tarpininkų sąrašą.
>>> 2. Kiekvienas kredito davėjas privalo tvarkyti viešąjį jo vardu veikiančių priklausomų kredito tarpininkų sąrašą ir užtikrinti, kad asmenys jo vardu veiktų tik tada, kai šio straipsnio [[3 dalyje]] nustatyta tvarka buvo įrašyti į šį viešąjį sąrašą. Šiame sąraše turi būti nurodomi duomenys apie kredito tarpininko vadovus ir darbuotojus arba duomenys apie kredito tarpininką, kai kredito tarpininkas yra fizinis asmuo.
3. Kredito davėjas įrašo asmenį į šio straipsnio 2 dalyje nurodytą viešąjį sąrašą tik nustatęs, kad šis asmuo, kai jis yra fizinis asmuo, arba šio asmens vadovai ir darbuotojai atitinka šio įstatymo 31 ir 32 straipsniuose nustatytus reikalavimus.
4. Kredito davėjas šio straipsnio 2 dalyje nurodytą viešąjį sąrašą skelbia savo interneto svetainėje. Pasikeitus šio viešojo sąrašo duomenims, kredito davėjas privalo atlikti atitinkamus pakeitimus savo interneto svetainėje ne vėliau kaip per 5 darbo dienas nuo duomenų pasikeitimo dienos.
5. Viešasis vieno kredito davėjo vardu veikiančių priklausomų kredito tarpininkų sąrašas tvarkomas priežiūros institucijos nustatyta tvarka. Priežiūros institucija savo interneto svetainėje skelbia nuorodas į kredito davėjų interneto svetainėse skelbiamus viešuosius vieno kredito davėjo vardu veikiančių priklausomų kredito tarpininkų sąrašus.
6. Vieno kredito davėjo vardu veikiantis priklausomas kredito tarpininkas, ketinantis pradėti vykdyti kredito tarpininko veiklą daugiau negu vieno kredito davėjo vardu arba veikti kaip nepriklausomas kredito tarpininkas, šio įstatymo 28 straipsnyje nustatyta tvarka privalo kreiptis į priežiūros instituciją dėl jo įrašymo į šio įstatymo 28 straipsnio 1 arba 2 dalyje nurodytą viešąjį sąrašą.
7. Priežiūros institucijai priėmus sprendimą įrašyti kredito tarpininką į šio įstatymo 28 straipsnio 1 arba 2 dalyje nurodytą viešąjį sąrašą, kredito tarpininkas privalo nedelsdamas, bet ne vėliau kaip per 5 darbo dienas, apie tai informuoti kredito davėją, kurio vardu jis veikia. Kredito davėjas ne vėliau kaip per 3 darbo dienas nuo kredito tarpininko pranešimo apie priežiūros institucijos priimtą sprendimą įrašyti jį į šio įstatymo 28 straipsnio 1 arba 2 dalyje nurodytą viešąjį sąrašą gavimo dienos privalo išbraukti kredito tarpininką iš šio straipsnio 2 dalyje nurodyto viešojo sąrašo.

### 86a7a749e70e
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 29 str. 2 d. siunčia į 29 str. 3 d., o 29 str. 3 d. ( su nekilnojamuoju turtu susijusio kredito įstatym) siunčia atgal į 29 str. 2 d.
Reference: „3 dalyje“ at 29 str. 2 d.
The other provision (29 str. 3 d.): Kredito davėjas įrašo asmenį į šio straipsnio 2 dalyje nurodytą viešąjį sąrašą tik nustatęs, kad šis asmuo, kai jis yra fizinis asmuo, arba šio asmens vadovai ir darbuotojai atitinka šio įstatymo 31 ir 32 straipsniuose nustatytus reikalavimus.
Adopted / register number of the citing law: Lietuvos Respublikos su nekilnojamuoju turtu susijusio kredito įstatymas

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
291 straipsnis. Mėgėjų žvejybą reglamentuojančių teisės aktų pažeidimas
1. Mėgėjų žvejybos taisyklių pažeidimas, išskyrus šio straipsnio 4, 5 ir 6 dalyse numatytus nusižengimus,
užtraukia baudą nuo trisdešimt iki devyniasdešimt eurų.
2. Limituotos žvejybos reguliavimo priemonių ir sąlygų pažeidimas, išskyrus šio straipsnio 9 ir 10 dalyse numatytus pažeidimus,
užtraukia baudą nuo devyniasdešimt iki vieno šimto septyniasdešimt eurų.
3. Limituotos žvejybos reguliavimo priemonių ir sąlygų, nustatytų žvejybos ploto naudotojui žuvininkystės vandens telkinyje, kuriame jis turi leidimą naudoti žvejybos plotą, pažeidimas
užtraukia baudą nuo vieno šimto dvidešimt iki dviejų šimtų dvidešimt eurų.
4. Mėgėjų žvejybos taisyklių pažeidimas, padarytas panaudojant draudžiamus žvejybos įrankius ar būdus (išskyrus elektros energiją ir ultragarsą),
užtraukia baudą nuo šešių šimtų iki vieno tūkstančio penkių šimtų eurų.
5. Šio straipsnio 4 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą nuo vieno tūkstančio keturių šimtų iki dviejų tūkstančių penkių šimtų eurų.
6. Mėgėjų žvejybos būdu sužvejotų žuvų ir iš jų pagamintų produktų prekyba ar įsigijimas
užtraukia baudą nuo vieno šimto aštuoniasdešimt iki penkių šimtų aštuoniasdešimt eurų.
7. Neteisėtas žvejybos įrankių (išskyrus elektros arba ultragarso žvejybos prietaisus), kuriuos naudoti draudžiama pagal teisės aktus, gaminimas, realizavimas, įsigijimas ar laikymas
užtraukia baudą nuo trijų šimtų iki penkių šimtų aštuoniasdešimt eurų.
>>> 8. Šio straipsnio [[7 dalyje]] numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą nuo penkių šimtų iki vieno tūkstančio vieno šimto šešiasdešimt eurų.
9. Limituotos lašišų, šlakių, margųjų upėtakių ir kiršlių žvejybos reguliavimo priemonių ir sąlygų pažeidimas
užtraukia baudą nuo dviejų šimtų penkiasdešimt iki penkių šimtų penkiasdešimt eurų.
10. Šio straipsnio 9 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą nuo penkių šimtų penkiasdešimt iki vieno tūkstančio eurų.
11. Už šio straipsnio 1, 2 dalyse numatytus administracinius nusižengimus gali būti skiriamas administracinio nusižengimo padarymo įrankių ir priemonių konfiskavimas. Už šio straipsnio 4, 5, 6, 7, 8, 9 ir 10 dalyse numatytus administracinius nusižengimus privaloma skirti administracinio nusižengimo padarymo įrankių ir priemonių konfiskavimą. Už šio straipsnio 4, 5, 9, 10 dalyse numatytus administracinius nusižengimus gali būti skiriamas transporto priemonių, kurios buvo panaudotos draudžiamų žvejybos įrankių ir (ar) neteisėtai sugautų žuvų gabenimui, konfiskavimas.

Cited place: in the same article, shown above.

OLDER EDITION (2024-06-14) of the cited article:
291 straipsnis. Mėgėjų žvejybą reglamentuojančių teisės aktų pažeidimas
1. Mėgėjų žvejybos taisyklių pažeidimas, išskyrus šio straipsnio 4 ir 5 dalyse numatytus nusižengimus,
užtraukia įspėjimą arba baudą nuo dešimt iki šešiasdešimt eurų.
2. Limituotos žvejybos reguliavimo priemonių ir sąlygų pažeidimas, išskyrus šio straipsnio 7 dalyje numatytą pažeidimą,
užtraukia baudą nuo devyniasdešimt iki vieno šimto septyniasdešimt eurų.
3. Limituotos žvejybos reguliavimo priemonių ir sąlygų, nustatytų žvejybos ploto naudotojui žuvininkystės vandens telkinyje, kuriame jis turi leidimą naudoti žvejybos plotą, pažeidimas
užtraukia baudą nuo vieno šimto dvidešimt iki dviejų šimtų dvidešimt eurų.
4. Mėgėjų žvejybos taisyklių pažeidimas, padarytas panaudojant draudžiamus žvejybos įrankius ar draudžiamu būdu (išskyrus elektros energiją ir ultragarsą),
užtraukia baudą nuo vieno šimto dvidešimt iki trijų šimtų eurų.
5. Mėgėjų žvejybos būdu sužvejotų žuvų ir iš jų pagamintų produktų pardavimas ar supirkimas
užtraukia baudą nuo devyniasdešimt iki dviejų šimtų devyniasdešimt eurų.
6. Neteisėtas žvejybos įrankių (išskyrus elektros arba ultragarso žvejybos prietaisus), kuriuos naudoti draudžiama pagal teisės aktus, gaminimas, realizavimas, įsigijimas arba laikymas
užtraukia baudą nuo šešiasdešimt iki dviejų šimtų eurų.
7. Limituotos lašišų, šlakių, margųjų upėtakių ir kiršlių žvejybos reguliavimo priemonių ir sąlygų pažeidimas
užtraukia baudą nuo dviejų šimtų penkiasdešimt iki penkių šimtų penkiasdešimt eurų.
8. Už šio straipsnio 1, 2 dalyse numatytus administracinius nusižengimus gali būti skiriamas administracinio nusižengimo padarymo įrankių ir priemonių konfiskavimas. Už šio straipsnio 4, 6, 7 dalyse numatytus administracinius nusižengimus privaloma skirti administracinio nusižengimo padarymo įrankių ir priemonių konfiskavimą.

OLDER EDITION (2024-06-14) of the citing provision (291 str. 8 d.):
2. Limituotos žvejybos reguliavimo priemonių ir sąlygų pažeidimas, išskyrus šio straipsnio 7 dalyje numatytą pažeidimą,
užtraukia baudą nuo devyniasdešimt iki vieno šimto septyniasdešimt eurų.

### 1adc65334048
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „7 dalyje“ veda į  administracinių nusižengimų kodekso patvirtinimo, įsigalioj 291 str. 7 d., bet tekstas, kuris ten buvo 2024-06-14 redakcijoje, dabar yra 291 str. 9 d.
Reference: „7 dalyje“ at 291 str. 8 d.

---

## Lietuvos Respublikos pluoštinių kanapių įstatymas
Citing article, whole:
12 straipsnis. Pluoštinių kanapių produktų ir (ar) gaminių gamybos ir jų tiekimo rinkai reikalavimų laikymosi priežiūra ir atsakomybė už šių reikalavimų pažeidimus
1. Pluoštinių kanapių produktų ir (ar) gaminių gamybos ir pluoštinių kanapių produktų ir (ar) gaminių tiekimo rinkai reikalavimų pažeidimus nagrinėti ir skirti poveikio priemones juridiniams asmenims pagal savo kompetenciją turi teisę Narkotikų, tabako ir alkoholio kontrolės departamentas, Valstybinė maisto ir veterinarijos tarnyba, Nacionalinis visuomenės sveikatos centras prie Sveikatos apsaugos ministerijos ir Valstybinė vartotojų teisių apsaugos tarnyba.
2. Šio straipsnio 1 dalyje nurodytos institucijos, vykdydamos pluoštinių kanapių produktų ir (ar) gaminių gamybos ir pluoštinių kanapių produktų ir (ar) gaminių tiekimo rinkai priežiūrą, turi teisę patikrinimų metu savo nustatyta tvarka imti ėminius, atlikti tyrimus ir matavimus, fiksuoti patikrinimą garso ir (ar) vaizdo fiksavimo priemonėmis, neatlygintinai gauti pluoštinių kanapių tarpinių produktų ir rinkai tiekiamų pluoštinių kanapių produktų ir (ar) gaminių pavyzdžius tyrimams, jų sudėčiai ir savybėms tirti.
3. Šio straipsnio 1 dalyje nurodytos institucijos, nustačiusios, kad juridiniai asmenys vykdo pluoštinių kanapių produktų ir (ar) gaminių gamybą neturėdami šio įstatymo 4 straipsnio 6 dalyje nurodyto leidimo, ne vėliau kaip kitą darbo dieną po šios veikos nustatymo dienos apie tai informuoja Policijos departamentą.
4. Už šio įstatymo 4 straipsnio 6 dalyje nurodytų Pluoštinių kanapių gaminių gamybos veiklos taisyklių reikalavimų pažeidimus juridiniam asmeniui skiriama nuo 500 iki 1 000 eurų bauda. Už šių reikalavimų pažeidimą, padarytą pakartotinai per vienus metus nuo baudos paskyrimo, juridiniai asmenys baudžiami nuo 1 000 iki 2 000 eurų bauda.
>>> 5. Už šio įstatymo [[4 straipsnio 1^1, 3 ir 4 dalyse]], 5 straipsnio 6 ir 7 dalyse nustatytų pluoštinių kanapių produktų ir (ar) gaminių tiekimo rinkai ir importo reikalavimų pažeidimus juridiniam asmeniui skiriama nuo 500 iki 1 000 eurų bauda. Už šių reikalavimų pažeidimą, padarytą pakartotinai per vienus metus nuo baudos paskyrimo, juridiniam asmeniui skiriama nuo 1 000 iki 2 000 eurų bauda.
6. Konkretus skiriamos baudos dydis nustatomas atsižvelgiant į pažeidimo pobūdį, mastą ir šio straipsnio 7 ir 8 dalyse nurodytas atsakomybę lengvinančias ir sunkinančias aplinkybes. Jeigu yra atsakomybę lengvinančių aplinkybių ir nėra ją sunkinančių aplinkybių, baudos dydis mažinamas nuo jos vidurkio iki minimalaus dydžio, o jeigu yra atsakomybę sunkinančių aplinkybių ir nėra ją lengvinančių aplinkybių, baudos dydis didinamas nuo jos vidurkio iki maksimalaus dydžio. Jeigu yra atsakomybę lengvinančių ir sunkinančių aplinkybių, bauda skiriama atsižvelgiant į jų skaičių ir reikšmingumą. Baudos dydžio mažinimas ar didinimas motyvuojamas institucijos, skiriančios baudą už pluoštinių kanapių produktų ir (ar) gaminių gamybos ir (ar) jų tiekimo rinkai reikalavimų pažeidimą, nutarime.
7. Atsakomybę lengvinančiomis aplinkybėmis laikomos aplinkybės, kai padarę pažeidimą juridiniai asmenys:
1) savo noru užkirto kelią žalingoms pažeidimo pasekmėms;
2) bendradarbiavo su šio straipsnio 1 dalyje nurodytomis institucijomis pluoštinių kanapių produktų ir (ar) gaminių gamybos ir (ar) jų tiekimo rinkai reikalavimų pažeidimo tyrimo metu;
3) savo noru atlygino nuostolius ar pašalino padarytą žalą.
8. Atsakomybę sunkinančiomis aplinkybėmis laikomos aplinkybės, kai padarę pažeidimą juridiniai asmenys:
1) kliudė vykdyti pluoštinių kanapių produktų ir (ar) gaminių gamybos ir (ar) jų tiekimo rinkai reikalavimų pažeidimo tyrimą;
2) slėpė padarytą pažeidimą;
3) toliau pažeidinėjo pluoštinių kanapių produktų ir (ar) gaminių gamybos ir (ar) jų tiekimo rinkai reikalavimus, nepaisydami šio straipsnio 1 dalyje nurodytos institucijos nurodymo nutraukti neteisėtus veiksmus.

Cited law (Lietuvos Respublikos pluoštinių kanapių įstatymas), 4 straipsnis today:
4 straipsnis. Pluoštinių kanapių produktų ir (ar) gaminių gamyba, jų tiekimas rinkai bei eksporto sąlygos
1. Gaminti ir tiekti rinkai, įskaitant tiekimą į kitas Europos Sąjungos valstybes nares, Europos ekonominės erdvės valstybes (toliau – kitos Europos Sąjungos valstybės narės) bei eksportą į trečiąsias valstybes, galima tik iš šio įstatymo reglamentuojamų pluoštinių kanapių gautus ir pagamintus šio įstatymo reglamentuojamus pluoštinių kanapių produktus ir (ar) gaminius.
2. Tiekiamos rinkai pluoštinių kanapių sėklos pakuotės etiketėje, jeigu sėkla tiekiama iš kitų Europos Sąjungos valstybių narių, turi būti nurodomas veislės pavadinimas.
3. Ant tiekiamų Lietuvos Respublikos rinkai pluoštinių kanapių gaminių pakuotės turi būti aiškiai nurodyta galutinė gaminio vartojimo paskirtis ir vartojimo būdas. Tiekiant pluoštinių kanapių produktus ir (ar) gaminius į kitas Europos Sąjungos valstybės nares ir (arba) eksportuojant pluoštinių kanapių produktus ir (ar) gaminius į trečiąsias valstybes, šių produktų ir (ar) gaminių ženklinimas turi atitikti konkrečios Europos Sąjungos valstybės narės arba trečiosios valstybės nacionalinius reikalavimus.
4. Pluoštinių kanapių gaminiai, be šiame įstatyme numatytų reikalavimų, taip pat turi atitikti konkrečius gaminius reglamentuojančiuose teisės aktuose nustatytus reikalavimus. Pluoštinių kanapių gaminiai, kuriems taikomas 2015 m. lapkričio 25 d. Europos Parlamento ir Tarybos reglamentas (ES) 2015/2283 dėl naujų maisto produktų, iš dalies keičiantis Europos Parlamento ir Tarybos reglamentą (ES) Nr. 1169/2011 ir panaikinantis Europos Parlamento ir Tarybos reglamentą (EB) Nr. 258/97 ir Komisijos reglamentą (EB) Nr. 1852/2001, su visais pakeitimais turi atitikti visus šiame reglamente nustatytus reikalavimus. Iš pluoštinių kanapių produktų gaunamiems pašarams ir pašarų priedams taikomi 2003 m. rugsėjo 22 d. Europos Parlamento ir Tarybos reglamento (EB) Nr. 1831/2003 dėl priedų, skirtų naudoti gyvūnų mityboje, su visais pakeitimais, 2005 m. sausio 12 d. Europos Parlamento ir Tarybos reglamento (EB) Nr. 183/2005, nustatančio pašarų higienos reikalavimus, su visais pakeitimais, 2009 m. liepos 13 d. Europos Parlamento ir Tarybos reglamento (EB) Nr. 767/2009 dėl pašarų tiekimo rinkai ir naudojimo, iš dalies keičiančio Reglamentą (EB) Nr. 1831/2003 ir panaikinančio direktyvas 79/373/EEB, 80/511/EEB, 82/471/EEB, 83/228/EB, 93/74/EEB, 93/113/EB, 96/25/EB bei sprendimą 2004/217/EB, su visais pakeitimais ir žemės ūkio ministro patvirtintų Pašarų privalomųjų saugos reikalavimų kontrolės įgyvendinimo taisyklių reikalavimai.
5. Tiekiamuose Lietuvos Respublikos rinkai pluoštinių kanapių gaminiuose THC kiekis (delta-9-tetrahidrokanabinolio (Δ9-THC) ir delta-9-tetrahidrokanabinolio rūgšties (Δ9-THCA) suminis kiekis) neturi viršyti leidžiamos 0,2 procento ribos, o tiekiamuose Lietuvos Respublikos rinkai tolesnei pluoštinių kanapių gaminių gamybai skirtuose pluoštinių kanapių produktuose – 0,3 procento ribos.
6. Tiekiant pluoštinių kanapių produktus ir (ar) gaminius į kitas Europos Sąjungos valstybės nares ir (arba) eksportuojant pluoštinių kanapių produktus ir (ar) gaminius į trečiąsias valstybes, didžiausias leidžiamas THC kiekis (delta-9-tetrahidrokanabinolio (Δ9-THC) ir delta-9-tetrahidrokanabinolio rūgšties (Δ9-THCA) suminis kiekis) šiuose produktuose ir (ar) gaminiuose neturi viršyti tam tikroje Europos Sąjungos valstybėje narėje arba trečiojoje valstybėje nustatyto didžiausio leidžiamo THC kiekio.
7. Į sveikatos apsaugos ministro ir žemės ūkio ministro tvirtinamą sąrašą įrašytuose konkrečiuose galutiniam vartojimui skirtuose pluoštinių kanapių gaminiuose ar jų kategorijose gali būti nustatytas mažesnis didžiausias leidžiamas THC kiekis (toliau – Sąrašas). Į Sąrašą įrašytuose galutiniam vartojimui skirtuose pluoštinių kanapių gaminiuose didžiausias leidžiamas THC kiekis (delta-9-tetrahidrokanabinolio (Δ9-THC) ir delta-9-tetrahidrokanabinolio rūgšties (Δ9-THCA) suminis kiekis) nustatomas atsižvelgiant į keliamą riziką ir galimą kenksmingą poveikį žmogaus ar gyvūno sveikatai, neviršijant Europos maisto saugos tarnybos rekomenduojamo didžiausio leidžiamo THC kiekio.

### 0611b0f74fd6
Tool says: the cited place does not exist in the same law.
Details: „4 straipsnio 1^1, 3 ir 4 dalyse“ → Lietuvos Respublikos pluoštinių kanapių įstatymas 4 str. 1^1 d.
Reference: „4 straipsnio 1^1, 3 ir 4 dalyse“ at 12 str. 5 d.

---

## Lietuvos Respublikos turto ir verslo vertintojų rūmų įstatymas
Citing article, whole:
22 straipsnis. Rūmų steigimas
1. Rūmai steigiami Rūmų steigiamajame susirinkime.
>>> 2. Rūmų steigėju ir steigiamojo susirinkimo dalyviu gali būti bet kuris pagal Turto ir verslo vertinimo pagrindų įstatymą išduotą galiojantį turto arba verslo vertintojo kvalifikacijos pažymėjimą turintis vertintojas.
3. Rūmų steigėjais siekiantys tapti vertintojai per 6 mėnesius nuo šio straipsnio įsigaliojimo dienos parengia ir pasirašo Rūmų steigimo sutartį, parengia Statuto projektą ir pateikia šiuos dokumentus Tarnybai. Tarnyba ne vėliau kaip per vieną mėnesį nuo šių dokumentų gavimo dienos paskelbia apie šaukiamą Rūmų steigiamąjį susirinkimą. Jeigu iki Tarnybai paskelbiant apie šaukiamą Rūmų steigiamąjį susirinkimą pateikiama daugiau kaip viena Rūmų steigimo sutartis, Rūmų steigiamasis susirinkimas organizuojamas pagal tą Rūmų steigimo sutartį, kurią yra pasirašę daugiau steigėjų.
4. Informacija apie šaukiamą Rūmų steigiamąjį susirinkimą, nurodant Rūmų steigiamojo susirinkimo datą, laiką ir vietą, taip pat paskelbiant steigėjų pasirašytą Rūmų steigimo sutartį ir Statuto projektą, Tarnybos interneto svetainėje ir kitose visuomenės informavimo priemonėse viešai paskelbiama likus ne mažiau kaip vienam mėnesiui ir ne daugiau kaip 2 mėnesiams iki numatomos Rūmų steigiamojo susirinkimo dienos.
5. Rūmų steigiamojo susirinkimo metu kiekvienas Rūmų steigimo sutarčiai pritariantis ir steigėju siekiantis tapti to dar nepadaręs galiojantį turto arba verslo vertintojo kvalifikacijos pažymėjimą turintis vertintojas turi teisę pasirašyti Rūmų steigimo sutartį ir tapti Rūmų steigėju.
6. Iki pradedant Rūmų steigiamąjį susirinkimą Rūmų steigimo sutartį siekiantiems pasirašyti ir to dar nepadariusiems į Rūmų steigiamąjį susirinkimą atvykusiems vertintojams sudaroma galimybė tai padaryti.
7. Rūmų steigiamojo surinkimo darbas pradedamas kvorumo, kurį sudaro daugiau kaip 1/2 Rūmų steigimo sutartį pasirašiusių vertintojų, patikrinimu ir balsų skaičiavimo komisijos bei Rūmų steigiamojo susirinkimo pirmininko išrinkimu. Iki Rūmų steigiamasis surinkimas išsirenka pirmininką, Rūmų steigiamajam susirinkimui pirmininkauja Tarnybos atstovas.
8. Rūmų steigiamajame susirinkime priimamas Statutas, išrenkami šiame įstatyme ir Statute numatyti Rūmų organai. Statutui priimti reikia ne mažiau kaip 2/3 Rūmų steigiamajame susirinkime dalyvaujančių narių balsų. Kiti Rūmų steigiamojo susirinkimo sprendimai priimami paprasta balsų dauguma, tai yra kai gaunama daugiau balsavimo metu dalyvaujančių narių balsų „už“ negu „prieš“. Rūmų steigiamojo susirinkimo pirmininkas ir Rūmų organų nariai renkami slaptu balsavimu. Sprendimai kitais klausimais Rūmų steigiamajame susirinkime priimami atviru balsavimu, jeigu Rūmų steigiamasis susirinkimas nenusprendžia kitaip.
9. Jeigu nustatoma, kad nėra Rūmų steigiamojo susirinkimo kvorumo, Rūmų steigiamajame susirinkime Statutas nepatvirtinamas arba neišrenkama Rūmų taryba, per 30 dienų nuo Rūmų steigiamojo susirinkimo sušaukimo dienos turi būti sušauktas pakartotinis susirinkimas, kurio metu tvirtinamas Statutas, renkama Rūmų taryba, Rūmų revizijos komisija ir Vertintojų garbės teismo nariai.

### 8b537a964431
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2026-05-01: Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas
Register: the cited law is not in force since 2026-05-01.

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
75 straipsnis. Sesijų, išskyrus pirmąją, rengimą organizuoja
¶1 Seimo Pirmininkas. Jis kartu su Seimo kancleriu parengia sesijos
¶2 darbų programos bei pirmosios savaitės posėdžių darbotvarkės
¶3 projektus. Šiuos projektus Seimo nariai gali gauti posėdžių
¶4 sekretoriate ne vėliau kaip likus 2 darbo dienoms iki sesijos
¶5 pradžios. Sesijos darbų programos projekte nurodoma, kokie Seimo
¶6 komitetai yra atsakingi už į programą įtrauktus klausimus, kada
¶7 numatoma pateikti klausimą Seimo posėdyje. Darbų programos
¶8 projektas perduodamas Vyriausybei ir Respublikos Prezidentui.
¶9 Sesijos darbų programos projektą apsvarsto Seniūnų sueiga,
¶10 gavusi raštiškus Vyriausybės ir Respublikos Prezidento
¶11 pasiūlymus. Ji gali projekte daryti pataisas ir papildymus šio
>>> ¶12 statuto [[24 straipsnio ketvirtojoje dalyje]] nustatyta tvarka.
¶13 Projektas su Seniūnų sueigos pataisomis bei papildymais, taip pat
¶14 su patariamosiomis išvadomis ir rekomendacijomis pateikiamas
¶15 svarstyti Seimui.
¶16 Pirmojoje po rinkimų sesijoje darbų programą Seimas
¶17 paprastai svarsto ir tvirtina tuo metu, kaip nurodyta šio
¶18 statuto 68 straipsnyje. Kitos sesijos pradedamos darbų programos
¶19 aptarimu ir tvirtinimu. Darbų programą Seimas vėliau gali
¶20 tikslinti šio statuto numatyta tvarka.
¶21 Atskiri sesijos darbų programos punktai Seime aptariami
¶22 ir dėl jų balsuojama ta pačia tvarka kaip įstatymų priėmimo
¶23 metu jų straipsniai. Dėl balsavimo motyvų šiuo atveju gali
¶24 pasisakyti "už" ir "prieš" po vieną Seimo narį.

Cited law (Lietuvos Respublikos Seimo statutas): there is no heading „24 straipsnis“ in the law today.
Straipsnio „24 straipsnis“ antraštės puslapyje NĖRA. Gretimi rasti straipsniai: - (iš viso antraščių: 59).

### 10138dd12b4a
Tool says: the cited place does not exist in the same law.
Details: „24 straipsnio ketvirtojoje dalyje“ → Lietuvos Respublikos Seimo statutas 24
Reference: „24 straipsnio ketvirtojoje dalyje“ at 75 str. 2 d.

---

## Lietuvos Respublikos viešųjų pirkimų įstatymas
Citing article, whole:
10 straipsnis. Vidaus sandoriai
1. Šio įstatymo reikalavimai netaikomi vidaus sandoriams, kuriuos perkančioji organizacija sudaro su kita perkančiąja organizacija, kai yra visos šios sąlygos kartu:
1) perkančioji organizacija kitą perkančiąją organizaciją kontroliuoja kaip savo pačios tarnybą ar struktūrinį padalinį, darydama lemiamą įtaką jos strateginiams tikslams ir reikšmingiems sprendimams, įskaitant sprendimus dėl: ilgalaikio turto investavimo, perleidimo, nuomos, įkeitimo, hipotekos; kitų ūkio subjektų akcijų įsigijimo arba perleidimo; teisės valdyti ūkio subjekto (subjektų) skyrius perdavimo. Tokią kontrolę gali atlikti ir kitas juridinis asmuo, kurį patį tokiu pačiu būdu kontroliuoja perkančioji organizacija;
2) per paskutinius 3 finansinius metus daugiau kaip 80 procentų kontroliuojamos perkančiosios organizacijos gautų vidutinių pajamų iš pirkimo–pardavimo sutarčių sudaro pajamos, gautos iš sutarčių, sudarytų su kontroliuojančia perkančiąja organizacija ar su juridiniais asmenimis, kuriuos kontroliuoja ta perkančioji organizacija, ir skirtų jos (jų) poreikiams tenkinti ar funkcijoms atlikti. Jeigu kontroliuojama perkančioji organizacija vykdė veiklą trumpiau kaip 3 finansinius metus, tai atitinkami rezultatai turi būti numatyti pagal jos veiklos planus;
3) kontroliuojamoje perkančiojoje organizacijoje nėra tiesioginio privataus kapitalo dalyvavimo.
2. Vidaus sandoris gali būti sudaromas tik išimtiniu atveju, kai tenkinamos šio straipsnio 1 dalyje išdėstytos sąlygos ir kai:
1) perkant viešojo pirkimo būdu būtų neįmanoma užtikrinti paslaugos teikimo nepertraukiamumo, geros kokybės ir prieinamumo arba
>>> 2) įsigyjamos viešosios paslaugos, administruojamos vadovaujantis Lietuvos Respublikos vietos savivaldos įstatymo [[9 straipsnio 2 dalimi]] arba
2 dalies 2 punkto redakcija nuo 2023-04-01:
2) įsigyjamos viešosios paslaugos, administruojamos vadovaujantis Lietuvos Respublikos vietos savivaldos įstatymo 55 straipsnio 2 dalimi arba
3) vidaus administravimui reikalingas paslaugas įsigyja perkančiosios organizacijos, kurios yra valstybės įmonės, akcinės bendrovės ir uždarosios akcinės bendrovės, kuriose valstybei nuosavybės teise priklausančios akcijos suteikia daugiau kaip 1/2 balsų visuotiniame akcininkų susirinkime.
3. Siekdama sukurti sąlygas vidaus sandorių sudarymo priežiūrai, perkančioji organizacija:
1) tvirtindama šio įstatymo 26 straipsnio 1 dalyje nurodytus einamaisiais kalendoriniais metais planuojamų atlikti pirkimų planus, juose pateikia informaciją apie planuojamus atlikti šiame straipsnyje nurodytus pirkimus;
2) reikalauja iš tiekėjo, kad vykdant vidaus sandorius sąskaitos už įsigyjamas prekes, paslaugas ir darbus (toliau – sąskaitos faktūros) būtų teikiamos šio įstatymo 22 straipsnio 3 dalyje nustatyta tvarka;
3) per 15 dienų nuo vidaus sandorio sudarymo ar nuo kiekvieno jo pakeitimo, bet ne vėliau kaip iki pirmojo mokėjimo pagal juos pradžios, Centrinėje viešųjų pirkimų informacinėje sistemoje Viešųjų pirkimų tarnybos nustatyta tvarka paskelbia sudarytą sutartį ir visus jos pakeitimus;
4) per 30 dienų nuo ataskaitinių kalendorinių metų pabaigos Viešųjų pirkimų tarnybai jos nustatyta tvarka pateikia visų per kalendorinius metus atliktų šiame straipsnyje nurodytų pirkimų ataskaitą.
4. Šiame straipsnyje nustatyti reikalavimai taikomi visu vidaus sandorio galiojimo laikotarpiu.
5. Šio straipsnio nuostatos taikomos ir tuo atveju, kai kontroliuojamoji perkančioji organizacija sudaro sutartį su ją kontroliuojančia perkančiąja organizacija ar kita tos perkančiosios organizacijos kontroliuojamąja perkančiąja organizacija, jeigu perkančiojoje organizacijoje, su kuria sudaroma sutartis, nėra tiesioginio privataus kapitalo dalyvavimo.
6. Šio straipsnio 2 dalyje nurodytas vidaus administravimas turi būti suprantamas kaip veikla, kuria užtikrinamas perkančiosios organizacijos savarankiškas funkcionavimas (struktūros tvarkymas, teisinės paslaugos, dokumentų, personalo, turimų materialinių ir finansinių išteklių valdymas).
10^1^ straipsnis. Bendradarbiavimo sutartys
1. Šio įstatymo reikalavimai netaikomi bendradarbiavimo sutartims, kurias sudaro dvi ar daugiau perkančiųjų organizacijų, kai yra visos šios sąlygos kartu:
1) sutartimi nustatomas ar įgyvendinamas dalyvaujančių perkančiųjų organizacijų bendradarbiavimas, siekiant užtikrinti, kad, teikiant viešąsias paslaugas, būtų siekiama Vyriausybės patvirtintų bendrų jų tikslų;
2) bendradarbiavimas įgyvendinamas vadovaujantis vien su viešuoju interesu susijusiais motyvais;
3) dalyvaujančios perkančiosios organizacijos rinkoje vykdo mažiau kaip 20 procentų tos veiklos, kurią apima bendradarbiavimas. Vertinant, ar perkančioji organizacija atitinka šią sąlygą, atsižvelgiama į 3 metų iki sutarties sudarymo duomenis apie šios perkančiosios organizacijos vidutinę bendrąją apyvartą iš tos veiklos arba į kitą perkančiosios organizacijos ta veikla grindžiamą rodiklį. Jeigu bendradarbiavimo sutartį sudaranti perkančioji organizacija veiklą vykdo trumpiau kaip 3 finansinius metus ar dėl jos reorganizavimo šioje dalyje nurodyti duomenys yra nebeaktualūs, vertinant, ar ji atitinka šią sąlygą, gali būti remiamasi jos veiklos planais.
2. Šio straipsnio 1 dalies 1 punkte numatytas reikalavimas Vyriausybei patvirtinti bendrus tikslus netaikomas bendradarbiavimo sutartims, kurias sudaro dvi ar daugiau perkančiųjų organizacijų, kai toks bendradarbiavimas skirtas ypatingos svarbos infrastruktūros viešosios paslaugos nepertraukiamumo užtikrinimui avarijų, sutrikimų, gedimų ir (ar) ekstremaliųjų įvykių atveju.
KETVIRTASIS SKIRSNIS
PIRKIMŲ YPATUMAI

Cited law (Lietuvos Respublikos vietos savivaldos įstatymas), 9 straipsnis today:
9 straipsnis. Savivaldybės tarybos nario teisės
1. Savivaldybės tarybos narys turi teisę:
1) šio įstatymo nustatyta tvarka rinkti ir būti išrinktas į pareigas savivaldybės tarybos struktūriniuose padaliniuose;
2) savivaldybės tarybos reglamento (toliau – reglamentas) nustatyta tvarka siūlyti savivaldybės tarybai svarstyti klausimus, rengti savivaldybės tarybos sprendimų projektus, dalyvauti diskusijose svarstomais klausimais, raštu ir žodžiu pateikti pastabas dėl savivaldybės tarybos sprendimų projektų, dėl savivaldybės tarybos darbo tvarkos ir kitais klausimais, savivaldybės tarybos posėdžio metu užduoti klausimų pranešėjams, kalbėti dėl posėdžio vedimo tvarkos, kreiptis su paklausimais į savivaldybės institucijų, savivaldybės administracijos, kitų savivaldybės įstaigų, įmonių ir organizacijų, taip pat valstybės institucijų, kurios veikia savivaldybės teritorijoje, vadovus ir valstybės tarnautojus;
3) dalyvauti ir kalbėti komitetų ir komisijų posėdžiuose, kuriuose svarstomi jo pateikti arba su jo elgesiu susiję klausimai;
4) jungtis į savivaldybės tarybos narių frakcijas ir grupes reglamento nustatyta tvarka;
5) gauti iš savivaldybės administracijos darbo vietą posėdžiui ir pagalbą savivaldybės tarybos nario įgaliojimams vykdyti;
6) gauti iš mero, vicemero, savivaldybės administracijos direktoriaus, savivaldybės administracijos ar kitų savivaldybės įstaigų, savivaldybės valdomų įmonių informaciją, įskaitant dokumentus ir kitą medžiagą, kuri būtina tarybos nario funkcijoms atlikti. Ši informacija pateikiama susipažinti tarybos nariui laikantis įstatymų nustatytos tvarkos, taikomos susipažinimui su valstybės, tarnybos, komercinę paslaptį sudarančia, su asmens duomenimis, kurių viešinimas neatitiktų Reglamento (ES) 2016/679 reikalavimų, susijusia informacija. Ši informacija tarybos nariui gali būti suteikiama duodant prieigą prie savivaldybės elektroninės dokumentų valdymo sistemos;
7) savo įgaliojimų laikotarpiu turėti visuomeninių padėjėjų, kurie tarybos nario prašymu teikia jam konsultacijas, pasiūlymus, išvadas ir kitą informaciją. Savivaldybės tarybos nario visuomeniniu padėjėju gali būti pilnametis asmuo, kuris nėra tos savivaldybės administracijos valstybės tarnautojas ar darbuotojas, dirbantis pagal darbo sutartį. Savivaldybės tarybos nario visuomeniniu padėjėju negali būti asmuo, įstatymų nustatyta tvarka pripažintas kaltu dėl sunkaus ar labai sunkaus nusikaltimo padarymo ir turintis neišnykusį ar nepanaikintą teistumą, taip pat įstatymų nustatyta tvarka uždraustos organizacijos narys. Savivaldybės tarybos nario visuomeninių padėjėjų skaičius negali viršyti savivaldybėje įsteigtų seniūnijų skaičiaus, o kai seniūnijos neįsteigtos, – negali viršyti trijų. Siekiant užtikrinti viešumą ir skaidrumą, informacija apie asmenį, savivaldybės tarybos nario paskirtą jo visuomeniniu padėjėju (asmens vardas, pavardė, paskyrimo data), nedelsiant paskelbiama savivaldybės interneto svetainėje ir joje skelbiama tol, kol asmuo eina savivaldybės tarybos nario visuomeninio padėjėjo pareigas.
2. Savivaldybės tarybos nariui netaikomos Lietuvos Respublikos darbo kodekso nuostatos, išskyrus nuostatas, reglamentuojančias žalos atlyginimą ir darbuotojų saugą ir sveikatą.

OLDER EDITION (2022-07-12) of the cited article:
9 straipsnis. Viešųjų paslaugų teikimo administravimas
1. Savivaldybė administruoja ir užtikrina viešųjų paslaugų teikimą gyventojams, nustatydama šių paslaugų teikimo būdą, taisykles ir režimą, steigdama biudžetines ir viešąsias įstaigas, savivaldybės įmones, akcines bendroves, įstatymų ir kitų teisės aktų nustatyta tvarka parinkdama viešųjų paslaugų teikėjus ir įgyvendindama viešųjų paslaugų teikimo priežiūrą ir kontrolę.
2. Savivaldybė gali steigti naujus viešųjų paslaugų teikėjus ir (ar) Lietuvos Respublikos viešųjų pirkimų įstatymo arba Lietuvos Respublikos pirkimų, atliekamų vandentvarkos, energetikos, transporto ar pašto paslaugų srities perkančiųjų subjektų, įstatymo, arba Lietuvos Respublikos koncesijų įstatymo nustatyta tvarka pavesti viešosios paslaugos teikimą jau įsteigtam viešųjų paslaugų teikėjui, kai:
1) teikiamos vandens tiekimo, nuotekų valymo, šilumos tiekimo, atliekų tvarkymo, keleivių vežimo, teritorijų ir gatvių priežiūros ir tvarkymo, maitinimo švietimo, socialinės globos arba sveikatos priežiūros įstaigose paslaugos arba
2) teikiant viešąsias paslaugas turi būti valdomas ir naudojamas savivaldybių ar savivaldybių juridinių asmenų nekilnojamasis turtas ir kitas ūkio subjektas tokios paslaugos negalėtų teikti savo patalpose, arba
3) pagal šio įstatymo 9^1 straipsnį steigiant naują juridinį asmenį ar pavedant vykdyti šios viešosios paslaugos teikimą, kuris yra ūkinė veikla, jau veikiančiai savivaldybės valdomai įmonei buvo gautas Lietuvos Respublikos konkurencijos tarybos sutikimas.“
3. Kai viešosios paslaugos teikimas yra ūkinė veikla, kaip ji apibrėžta Lietuvos Respublikos konkurencijos įstatyme, turi būti įgyvendinti šio įstatymo 9^1 straipsnyje nustatyti reikalavimai. Šio straipsnio 2 dalies 1 ir 2 punktuose nurodytais atvejais šio įstatymo 9^1 straipsnyje nustatyti reikalavimai yra netaikomi.
4. Jeigu seniūnija, vadovaudamasi šio įstatymo 8 straipsnio 2 dalimi, pati teikia viešąsias paslaugas, šioms paslaugoms administruoti paskiriamas savivaldybės administracijos padalinys.

Cited law (where the old text stands now), 55 straipsnis today:
55 straipsnis. Viešųjų paslaugų teikimo administravimas
1. Savivaldybė administruoja ir užtikrina viešųjų paslaugų teikimą gyventojams, nustatydama šių paslaugų teikimo būdą, taisykles ir režimą, steigdama biudžetines ir viešąsias įstaigas, savivaldybės įmones, akcines bendroves, įstatymų ir kitų teisės aktų nustatyta tvarka parinkdama viešųjų paslaugų teikėjus ir įgyvendindama viešųjų paslaugų teikimo priežiūrą ir kontrolę.
2. Savivaldybė gali steigti naujus viešųjų paslaugų teikėjus ir (ar) Lietuvos Respublikos viešųjų pirkimų įstatymo arba Lietuvos Respublikos pirkimų, atliekamų vandentvarkos, energetikos, transporto ar pašto paslaugų srities perkančiųjų subjektų, įstatymo, arba Lietuvos Respublikos koncesijų įstatymo nustatyta tvarka pavesti viešųjų paslaugų teikimą jau įsteigtam viešųjų paslaugų teikėjui, kai:
1) teikiamos vandens tiekimo, nuotekų valymo, šilumos tiekimo, atliekų tvarkymo, keleivių vežimo, teritorijų ir gatvių priežiūros ir tvarkymo, maitinimo švietimo, socialinės globos arba sveikatos priežiūros įstaigose paslaugos arba
2) teikiant viešąsias paslaugas turi būti valdomas ir naudojamas savivaldybių ar savivaldybių juridinių asmenų nekilnojamasis turtas ir kitas ūkio subjektas tokios paslaugos negalėtų teikti savo patalpose, arba
3) pagal šio įstatymo 56 straipsnį steigiant naują juridinį asmenį ar pavedant vykdyti šios viešosios paslaugos teikimą, kai šios paslaugos teikimas yra ūkinė veikla, jau veikiančiai savivaldybės valdomai įmonei buvo gautas Lietuvos Respublikos konkurencijos tarybos sutikimas, arba
4) savivaldybių nekilnojamasis turtas: koncertų salės, muziejai, parodų rūmai, bibliotekos, kultūros namai, teatrai, sporto salės, maniežai, stadionai, baseinai, naudojamas viešosioms paslaugoms teikti švietimo, kultūros, sporto srityse ir su jomis susijusiai ūkinei veiklai vykdyti, jeigu toks objektas yra vienintelis savivaldybės teritorijoje ar seniūnijoje.
3. Kai viešosios paslaugos teikimas yra ūkinė veikla, kaip ji apibrėžiama Lietuvos Respublikos konkurencijos įstatyme, turi būti įgyvendinti šio įstatymo 56 straipsnyje nustatyti reikalavimai. Šio straipsnio 2 dalies 1, 2 ir 4 punktuose nurodytais atvejais šio įstatymo 56 straipsnyje nustatyti reikalavimai ir Konkurencijos įstatymo 4 straipsnyje nustatyti reikalavimai ir draudimai nėra taikomi.
TAR pastaba. Pripažinti, kad Lietuvos Respublikos vietos savivaldos įstatymo 55 straipsnio 3 dalies (2023 m. birželio 29 d. redakcija, TAR, 2023-07-05, Nr. 14000) nuostata „[Š]io straipsnio 2 dalies 1, 2 ir 4 punktuose nurodytais atvejais šio įstatymo 56 straipsnyje nustatyti reikalavimai ir Konkurencijos įstatymo 4 straipsnyje nustatyti reikalavimai ir draudimai nėra taikomi“ prieštarauja Lietuvos Respublikos Konstitucijos 46 straipsnio 1, 3, 4 dalims, 120 straipsnio 2 daliai, konstituciniam teisinės valstybės principui.
Nr. KT80-N11/2024, 2024-10-10, paskelbta TAR 2024-10-10, i. k. 2024-17806
4. Jeigu seniūnija, vadovaudamasi šio įstatymo 54 straipsnio 2 dalyje numatytu savivaldybės tarybos sprendimu, pati teikia viešąsias paslaugas, šioms paslaugoms administruoti paskiriamas savivaldybės administracijos struktūrinis padalinys.

OLDER EDITION (2022-07-12) of the citing provision (10 str. 2 d. 2 p.):
2. Vidaus sandoris gali būti sudaromas tik išimtiniu atveju, kai tenkinamos šio straipsnio 1 dalyje išdėstytos sąlygos ir kai:
1) perkant viešojo pirkimo būdu būtų neįmanoma užtikrinti paslaugos teikimo nepertraukiamumo, geros kokybės ir prieinamumo arba
2) įsigyjamos viešosios paslaugos, administruojamos vadovaujantis Lietuvos Respublikos vietos savivaldos įstatymo 9 straipsnio 2 dalimi.

### d4f62766df05
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „9 straipsnio 2 dalimi“ veda į  vietos savivaldos įstatymas 9 str. 2 d., bet tekstas, kuris ten buvo 2022-07-12 redakcijoje, dabar yra 55 str. 2 d.
Reference: „9 straipsnio 2 dalimi“ at 10 str. 2 d. 2 p.

---

## LIETUVOS RESPUBLIKOS VANDENS ĮSTATYMO NR. VIII-474 3, 8, 9, 14, 15, 18, 20, 21, 25 STRAIPSNIŲ IR PRIEDO PAKEITIMO ĮSTATYMO NR. XIV-1280 11 STRAIPSNIO PAKEITIMO 
Citing article, whole:
1 straipsnis. 11 straipsnio pakeitimas
1. Pakeisti 11 straipsnio 2 dalį ir ją išdėstyti taip:
„2. Šio įstatymo 5 straipsnio 3 dalis įsigalioja 2025 m. sausio 1 d.“
2. Pakeisti 11 straipsnio 3 dalį ir ją išdėstyti taip:
>>> „3. Aplinkos ministras iki 2023 m. birželio 30 d. priima šio įstatymo įgyvendinamuosius teisės aktus, išskyrus šio įstatymo 5 straipsnio 3 dalyje išdėstytoje Vandens įstatymo 15 straipsnio 4 dalyje nurodytą įgyvendinamąjį teisės aktą, kurį priima iki 2024 m. gruodžio 31 d.“
3. Pakeisti 11 straipsnio 6 dalį ir ją išdėstyti taip:
„6. Šio įstatymo 5 straipsnio 2 dalyje išdėstyto Vandens įstatymo 15 straipsnio 1 dalies 3 punkto nuostatos hidroelektrinių, kurių galingumas mažesnis kaip 10 MW, jeigu jos įrengtos užtvankose, atitinkančiose Vandens įstatymo 15 straipsnio 1 dalies 3 punkto a ir b papunkčių kriterijus dėl žuvų pralaidų įrengimo, savininkams, valdytojams taikomos nuo 2028 m. sausio 1 d.; hidroelektrinių, kurių galingumas didesnis kaip 10 MW arba kurios įrengtos užtvankose, atitinkančiose Vandens įstatymo 15 straipsnio 1 dalies 3 punkto c papunkčio kriterijus, savininkams, valdytojams taikomos nuo 2030 m. sausio 1 d.; užtvankų be hidroelektrinių savininkams, valdytojams – nuo 2032 m. sausio 1 d.“
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
Respublikos Prezidentas Gitanas Nausėda

### xcacf049fbbb
Tool says: a time limit had passed before the law was adopted.
Details: terminas 2023-06-30 ankstesnis už priėmimo datą 2023-12-05 | limit: 2023-06-30, adopted: 2023-12-05

---

## Lietuvos Respublikos narkotinių ir psichotropinių medžiagų pirmtakų (prekursorių) kontrolės įstatymas
Citing article, whole:
3 straipsnis. Nepriekaištingos reputacijos subjektas
¶1 Subjektas nelaikomas nepriekaištingos reputacijos, jeigu:
>>> 1) dėl fizinio ar juridinio asmens per pastaruosius penkerius metus buvo priimtas ir įsiteisėjęs apkaltinamasis teismo nuosprendis už nusikaltimą, numatytą Lietuvos Respublikos baudžiamojo kodekso [[199 straipsnio 2 dalyje]], 260 straipsnyje arba 265–268 straipsniuose, ar už analogiškas veikas, numatytas kitų valstybių baudžiamuosiuose įstatymuose;
2) dėl fizinio ar juridinio asmens per pastaruosius penkerius metus buvo priimtas ir įsiteisėjęs apkaltinamasis teismo nuosprendis už kitą šio straipsnio 1 punkte nenurodytą tyčinį nusikaltimą, numatytą Lietuvos Respublikos baudžiamajame kodekse ar kitų valstybių baudžiamuosiuose įstatymuose;
3) juridinio asmens valdymo organų nariai ar jo vadovas teisti už tyčinį nusikaltimą, numatytą Lietuvos Respublikos baudžiamajame kodekse ar kitų valstybių baudžiamuosiuose įstatymuose, – jeigu teistumas neišnykęs ar nepanaikintas;
4) fizinis asmuo ar juridinio asmens valdymo organų nariai ar jo vadovas per pastaruosius vienus metus padarė administracinį nusižengimą, numatytą Lietuvos Respublikos administracinių nusižengimų kodekso 65 straipsnyje, ir jiems buvo paskirta administracinė nuobauda ar jie buvo patraukti atsakomybėn už analogiškas veikas, numatytas kitų valstybių įstatymuose;
5) neatitinka minimalių patikimo mokesčių mokėtojo kriterijų, nustatytų Lietuvos Respublikos mokesčių administravimo įstatymo 40^1 straipsnio 1 dalyje.
¶2 II SKYRIUS
¶3 VEIKLOS, SUSIJUSIOS SU NARKOTINIŲ IR PSICHOTROPINIŲ MEDŽIAGŲ PIRMTAKAIS (PREKURSORIAIS), VYKDYMO SĄLYGOS

Cited law (Baudžiamasis kodeksas), 199 straipsnis today:
199 straipsnis. Kontrabanda
1. Tas, kas per Lietuvos Respublikos valstybės sieną gabendamas privalomus pateikti muitinei daiktus, kurių vertė viršija 150 MGL, bet neviršija 400 MGL dydžio sumos, nepateikė jų muitinės kontrolei ar kitaip šios kontrolės išvengė,
baudžiamas bauda arba laisvės atėmimu iki ketverių metų.
2. Tas, kas per Lietuvos Respublikos valstybės sieną gabendamas privalomus pateikti muitinei daiktus, kurių vertė viršija 400 MGL, bet neviršija 900 MGL dydžio sumos, nepateikė jų muitinės kontrolei ar kitaip šios kontrolės išvengė,
baudžiamas bauda arba laisvės atėmimu iki šešerių metų.
3. Tas, kas per Lietuvos Respublikos valstybės sieną gabendamas privalomus pateikti muitinei daiktus, kurių vertė viršija 900 MGL dydžio sumą, nepateikė jų muitinės kontrolei ar kitaip šios kontrolės išvengė arba neturėdamas leidimo per Lietuvos Respublikos valstybės sieną gabeno kilnojamąsias kultūros vertybes ar antikvarinius daiktus,
baudžiamas bauda arba laisvės atėmimu iki aštuonerių metų.
4. Tas, kas per Lietuvos Respublikos valstybės sieną gabendamas privalomus pateikti muitinei daiktus nepateikė jų muitinės kontrolei ar kitaip šios kontrolės išvengė, jeigu tai sukėlė realią grėsmę žmogaus gyvybei ar sveikatai, nacionaliniam saugumui užtikrinti svarbios įmonės veiklai arba sutrikdė saugų transporto eismą, arba padarė didelę turtinę žalą,
baudžiamas laisvės atėmimu nuo dvejų iki aštuonerių metų.
5. Už šiame straipsnyje numatytas veikas atsako ir juridinis asmuo.

OLDER EDITION (2021-10-23) of the cited article:
199 straipsnis. Kontrabanda
1. Tas, kas per Lietuvos Respublikos valstybės sieną gabendamas privalomus pateikti muitinei daiktus, kurių vertė viršija 150 MGL, bet neviršija 250 MGL dydžio sumos, nepateikė jų muitinės kontrolei ar kitaip šios kontrolės išvengė,
baudžiamas bauda arba laisvės atėmimu iki ketverių metų.
2. Tas, kas nepateikdamas muitinės kontrolei ar kitaip jos išvengdamas arba neturėdamas leidimo per Lietuvos Respublikos valstybės sieną gabeno Lietuvos Respublikos tam tikrų dopingo medžiagų kontrolės įstatyme nurodytas medžiagas,
baudžiamas bauda arba areštu, arba laisvės atėmimu iki šešerių metų.
3. Tas, kas per Lietuvos Respublikos valstybės sieną gabendamas privalomus pateikti muitinei daiktus, kurių vertė viršija 250 MGL dydžio sumą, nepateikė jų muitinės kontrolei ar kitaip šios kontrolės išvengė arba neturėdamas leidimo per Lietuvos Respublikos valstybės sieną gabeno kilnojamąsias kultūros vertybes ar antikvarinius daiktus,
baudžiamas bauda arba laisvės atėmimu iki aštuonerių metų.
4. Tas, kas nepateikdamas muitinės kontrolei ar kitaip jos išvengdamas arba neturėdamas leidimo per Lietuvos Respublikos valstybės sieną gabeno šaunamuosius ginklus, šaudmenis, sprogmenis, sprogstamąsias, radioaktyviąsias medžiagas ar kitas strategines prekes, nuodingąsias, stipriai veikiančias, narkotines, psichotropines medžiagas arba narkotinių ar psichotropinių medžiagų pirmtakus (prekursorius),
baudžiamas laisvės atėmimu nuo trejų iki dešimties metų.
5. Už šiame straipsnyje numatytas veikas atsako ir juridinis asmuo.

Cited law (where the old text stands now), 276^4 straipsnis today:
276^4 straipsnis. Lietuvos Respublikos tam tikrų dopingo medžiagų kontrolės įstatyme nurodytų medžiagų kontrabanda
1. Tas, kas nepateikdamas muitinės kontrolei ar kitaip jos išvengdamas arba neturėdamas leidimo per Lietuvos Respublikos valstybės sieną gabeno ar siuntė Lietuvos Respublikos tam tikrų dopingo medžiagų kontrolės įstatyme nurodytas medžiagas turėdamas tikslą jas parduoti ar kitaip platinti,
baudžiamas bauda arba areštu, arba laisvės atėmimu iki šešerių metų.
2. Tas, kas padarė šio straipsnio 1 dalyje numatytą veiką, jeigu tai sukėlė realią grėsmę žmogaus gyvybei ar sveikatai, nacionaliniam saugumui užtikrinti svarbios įmonės veiklai arba sutrikdė saugų transporto eismą, arba padarė didelę turtinę žalą,
baudžiamas laisvės atėmimu nuo dvejų iki šešerių metų.
3. Už šiame straipsnyje numatytą veiką atsako ir juridinis asmuo.

### 307dd6a7a3a1
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „199 straipsnio 2 dalyje“ veda į  baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. 199 str. 2 d., bet tekstas, kuris ten buvo 2021-10-23 redakcijoje, dabar yra 276^4 str. 1 d.
Reference: „199 straipsnio 2 dalyje“ at 3 str. 1 d. 1 p.

---

## Lietuvos Respublikos socialinio draudimo pensijų įstatymas
Citing article, whole:
51 straipsnis. Asmens, kuris teisę gauti pensiją įgyja nuo 2018 m. sausio 1 d., apskaitos vienetų skaičiaus nustatymas
1. Asmens, kuris teisę gauti pensiją įgyja nuo 2018 m. sausio 1 d. ir yra įgijęs stažo iki 1994 m. sausio 1 d. ir laikotarpiu nuo 1994 m. sausio 1 d. iki 2017 m. gruodžio 31 d., apskaitos vienetų, įgytų iki 2017 m. gruodžio 31 d., skaičius apskaičiuojamas pagal formulę AV1 + (AV1 : S1) S2, kurioje:
1) AV1 – dydis, gautas sudėjus laikotarpiu nuo 1994 m. sausio 1 d. iki 2017 m. gruodžio 31 d. Valstybinio socialinio draudimo fondo informacinėje sistemoje fiksuotas kiekvienų kalendorinių metų asmens draudžiamąsias pajamas (įskaitant ir pakaitines pajamas, apskaičiuotas pagal netekto darbingumo pensijos byloje fiksuotą asmens draudžiamųjų pajamų koeficientą), padalintas iš 12 atitinkamų metų draudžiamųjų pajamų dydžių (iki 2002 m. – 12 vidutinių tų metų mėnesinių draudžiamųjų pajamų dydžių);
2) S1 – metų skaičius, per 1994–2017 metų laikotarpį asmeniui įskaitomas į stažą;
3) S2 – metų skaičius iki 1994 m. sausio 1 d., įskaitomas asmeniui į stažą.
2. Kai visas asmens stažas yra įgytas iki 1994 m. sausio 1 d., jo įgytų apskaitos vienetų skaičiumi laikomas dydis S2, suapvalintas iki dviejų skaitmenų po kablelio. Kai, apskaičiuojant apskaitos vienetų skaičių pagal šio straipsnio 1 ir 3 dalis, sandauga (AV1 : S1) S2 yra mažesnė už dydį S2, suapvalintą dviejų skaitmenų po kablelio tikslumu, asmens įgytų apskaitos vienetų skaičius apskaičiuojamas pagal formulę AV1 + S2 (pensijų kaupimo dalyviams – pagal formulę AV2 + S2).
3. Jei duomenų apie asmens stažą iki 1994 m. sausio 1 d. nėra, jo įgytais apskaitos vienetais 2017 m. gruodžio 31 d. laikomas dydis AV1 tol, kol asmuo pateiks duomenis apie stažą iki 1994 metų patvirtinančius dokumentus, o juos pateikus, apskaitos vienetų skaičius apskaičiuojamas pagal šio straipsnio 1 dalyje nurodytą formulę.
>>> 4. Jei asmuo pagal Pensijų sistemos reformos įstatymą buvo pasirinkęs dalyvavimą pensijų kaupime, apskaitos vienetų skaičius apskaičiuojamas pagal formulę AV2 + (AV1 : S1) · S2, kurioje:
1) AV2 – dydis, gautas sudėjus laikotarpiu nuo 1994 m. sausio 1 d. iki 2017 m. gruodžio 31 d. Valstybinio socialinio draudimo fondo informacinėje sistemoje fiksuotas kiekvienų kalendorinių metų asmens draudžiamąsias pajamas, padaugintas iš atitinkamų metų kaupimo dalyvio daugiklio, nurodyto šio įstatymo 4 priede, ir padalintas iš 12 atitinkamų metų draudžiamųjų pajamų dydžių (iki 2002 m. – 12 vidutinių tų metų mėnesinių draudžiamųjų pajamų dydžių). Jei pensijų kaupimo įmoka buvo pervesta ne nuo visų draudžiamųjų pajamų, iš nurodyto daugiklio dauginama tik ta jų dalis, nuo kurios į pensijų fondą buvo pervesta kaupiamoji pensijų įmoka;
2) AV1, S1 ir S2 reikšmės apibrėžtos šio straipsnio 1 dalyje.
5. Jei dalmuo AV1 : S1 ir (arba) dalmuo AV2 : S1 yra didesnis už 5, dydis AV1 nustatomas S1 padauginus iš 5 ir (arba) dydis AV2 nustatomas S1 padauginus iš 5.
6. Asmens apskaitos vienetų, įgytų iki šio įstatymo įsigaliojimo, skaičiumi laikomas šio straipsnio nustatyta tvarka apskaičiuotas asmens apskaitos vienetų skaičius 2017 m. gruodžio 31 d., padaugintas iš koregavimo koeficiento 0,78.

### 8c429b51c53e
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2019-01-01: Lietuvos Respublikos pensijų sistemos reformos įstatymas
Register: the cited law is not in force since 2019-01-01.

---

## Lietuvos Respublikos finansinių priemonių rinkų įstatymas
Citing article, long: the part in question whole, the rest shortened:
102 straipsnis. Priežiūros institucijos teisės nagrinėjant finansinių priemonių rinką reglamentuojančių teisės aktų pažeidimus
1. Priežiūros institucija organizuoja ir atlieka patikrinimus, kad nustatytų, ar laikomasi šio įstatymo ir kitų teisės aktų, kurių laikymosi priežiūra priskirta priežiūro […]
2. Reikalavimai priežiūros institucijos rengiamiems patikrinimams nustatyti Lietuvos banko įstatymo 42^1 straipsnyje. Atlikdami patikrinimą, priežiūros institucijos tarna […]
3. Priežiūros institucija Lietuvos banko įstatymo nustatyta tvarka finansų maklerio įmonei, finansų patarėjo įmonei, trečiosios valstybės įmonės filialui, rinkos operator […]
1) laikinai sustabdyti arba nutraukti prekybą reguliuojamoje rinkoje ar kitoje prekybos vietoje arba finansinių priemonių įtraukimą į prekybą reguliuojamoje rinkoje ar ki […]
2) per jos nustatytą terminą pašalinti finansinių priemonių rinką reglamentuojančių teisės aktų pažeidimus ar veiklos trūkumus;
3) sustabdyti arba nutraukti konkrečios finansinės priemonės platinimą ar prekybą ja;
4) nutraukti ar sustabdyti profesinės veiklos, susijusios su investicinėmis ir (ar) papildomomis paslaugomis, teikimą;
5) atkurti iki finansinių priemonių rinką reglamentuojančių teisės aktų pažeidimo buvusią padėtį;
6) finansų maklerio įmonei turėti nuosavų lėšų, kurios viršytų šiame įstatyme ir Reglamente (ES) 2019/2033 nustatytus nuosavų lėšų reikalavimus;
7) pagerinti vidaus kontrolės ir (arba) rizikos valdymo procesus;
8) parengti ir įgyvendinti per jos nustatytą terminą jai priimtiną nustatytų pažeidimų ir (ar) trūkumų pašalinimo priemonių planą;
9) suformuoti papildomus specialiuosius atidėjinius arba tinkamai įvertinti turtą pagal kapitalo reikalavimus;
10) nevykdyti tam tikros veiklos, nesudaryti tam tikrų sandorių, sumažinti tokios veiklos arba sandorių apimtis arba sumažinti investicijas į veiklą, kuri kelia pernelyg  […]
11) sumažinti su finansų maklerio įmonės veikla, produktais ir sistemomis, įskaitant tretiesiems asmenims perduotą veiklą, susijusias rizikas;
12) sumažinti kintamąją atlygio dalį kaip procentinę grynųjų pajamų dalį, mokamą finansų maklerio įmonės vadovams ir darbuotojams, jeigu tai nesuderinama su patikimos kap […]
13) naudoti finansų maklerio įmonės grynąjį pelną nuosavoms lėšoms didinti;
14) apriboti arba nutraukti pelno paskirstymą finansų maklerio įmonės akcininkams arba palūkanų mokėjimą finansų maklerio įmonės išleistų ne nuosavybės vertybinių popieri […]
15) jai pateikti papildomą informaciją, reikalingą priežiūros funkcijoms atlikti, arba ją teikti dažniau;
16) vykdyti papildomus likvidumo reikalavimus;
17) viešai atskleisti papildomą informaciją;
18) vykdyti papildomus reikalavimus dėl veiklos rizikos ribojimo;
19) įpareigoti sumažinti tam tikrą poziciją arba riziką;
20) įpareigoti finansų maklerio įmonę ar rinkos operatorių pakeisti vadovą;
21) kai nustatoma, kad dėl pažeidimo buvo gautas pelnas ar išvengta nuostolių, nurodyti atlyginti nukentėjusiesiems padarytą žalą;
22) nutraukti Reglamente (ES) Nr. 1286/2014 nustatytų reikalavimų neatitinkančio pagrindinės informacijos investuotojams dokumento viešą skelbimą bei teikimą investuotoja […]
22^1) finansų maklerio įmonei naudoti didesnius multiplikatoriaus koeficientus, kaip tai nurodyta Reglamente (ES) 2019/2033;
22^2) sustiprinti tvarką, procesus, mechanizmus ir strategijas, įdiegtus pagal šio įstatymo 14^1 ir 16 straipsnius;
22^3) per vienus metus pateikti priežiūros reikalavimų pagal šį įstatymą ir Reglamentą (ES) 2019/2033 vykdymo planą, nustatyti galutinį to plano įgyvendinimo terminą ir p […]
22^4) sumažinti finansų maklerio įmonės tinklo ir informacinių sistemų saugumui kylančią riziką, kad būtų užtikrintas jų procesų, duomenų ir turto slaptumas, vientisumas  […]
22^5) sustabdyti finansų maklerio įmonių vykdomą bet kokių emitentų remiamų tyrimų, kurie buvo rengiami nesilaikant emitentų remiamiems tyrimams taikomo ES elgesio kodeks […]
22^6) sumažinti pozicijas pagrindinės sandorio šalies atžvilgiu arba jas perskirstyti savo tarpuskaitos sąskaitose pagal Reglamento (ES) Nr. 648/2012 7a straipsnį, jeigu  […]
23) pateikti priežiūros institucijai reikalavimų laikymosi atkūrimo planą, parengtą pagal šio įstatymo ir Reglamento (ES) Nr. 575/2013 reikalavimus, ir nustatyti galutinį […]
24) atlikti kitus veiksmus arba neatlikti tam tikrų veiksmų, kad būtų pašalinti teisės aktų pažeidimai ar veiklos trūkumai.
4. Šio straipsnio 3 dalyje nustatyti privalomi nurodymai gali būti duodami, kai yra bent vienas iš šių pagrindų:
1) priežiūros institucija nustato arba turi pagrindą įtarti teisės aktų, kurių laikymosi priežiūra priskirta jos kompetencijai, pažeidimus arba finansų maklerio įmonės, f […]
2) priežiūros institucija turi duomenų, kad per ateinančius 12 mėnesių teisės aktai, kurių laikymosi priežiūra priskirta jos kompetencijai, gali būti pažeisti;
3) kyla grėsmė finansų maklerio įmonės, finansų patarėjo įmonės, trečiosios valstybės įmonės filialo, rinkos operatoriaus, informacijos apie sandorius paslaugų teikėjo ar […]
5. Pagal šio straipsnio 3 dalies 6 ir 16 punktus nustatant tinkamą individualaus nuosavų lėšų reikalavimo dydį, taip pat papildomus likvidumo reikalavimus, atsižvelgiama  […]
6. Šio straipsnio 4 dalies 1 ir 3 punktuose nurodytais atvejais priežiūros institucija, mutatis mutandis vadovaudamasi Lietuvos banko įstatymo 42^1 straipsnyje teismo lei […]
7. Priežiūros institucija, nustačiusi, kad finansų maklerio įmonė, kuriai taikomas šio įstatymo 14 straipsnio 2 dalyje nurodytas reikalavimas, pažeidžia šio įstatymo, Reg […]
1) įgyvendinti vieną ar daugiau gaivinimo plane, parengtame pagal Finansinio tvarumo įstatymo 4–11 straipsnių nuostatas, nustatytų procedūrų ar priemonių arba gaivinimo p […]
2) parengti ir įgyvendinti per priežiūros institucijos nustatytą terminą jai priimtiną finansų maklerio įmonės veiklos pakeitimo priemonių planą;
3) sušaukti finansų maklerio įmonės visuotinį akcininkų susirinkimą ir jame svarstyti priežiūros institucijos pasiūlytus klausimus. Jeigu finansų maklerio įmonės organai  […]
4) nušalinti arba pakeisti vieną ar daugiau finansų maklerio įmonės vadovų ar asmenų, priklausančių finansų maklerio įmonės vyresniajai vadovybei, jeigu priežiūros instit […]
5) parengti derybų dėl skolos restruktūrizavimo su kai kuriais ar visais savo kreditoriais planą, vadovaujantis gaivinimo planu;
6) pakeisti finansų maklerio įmonės verslo strategiją;
7) pakeisti finansų maklerio įmonės teisinę ir organizacinę ar veiklos struktūrą.
8. Kai šio straipsnio 7 dalyje nustatyti privalomi nurodymai duodami finansų maklerio įmonei, kuriai taikomas šio įstatymo 14 straipsnio 2 dalyje nurodytas reikalavimas i […]
9. Finansų maklerio įmonė, finansų patarėjo įmonė, trečiosios valstybės įmonės filialas, rinkos operatorius, centrinis depozitoriumas, įgaliotas konsultantas, gyvybės dra […]
10. Priežiūros institucija, nustačiusi, kad finansų maklerio įmonė, kuriai taikomas šio įstatymo 14 straipsnio 2 dalyje nurodytas reikalavimas, atitinka šio straipsnio 7  […]
10^1. Taikydama šio straipsnio 3 dalies 15 punktą, priežiūros institucija gali nustatyti reikalavimus finansų maklerio įmonėms teikti papildomą informaciją arba ją teikti dažniau, nei nurodyta Reglamente (ES) 2019/2033, jeigu teiktina informacija nedubliuojama ir tenkinama viena iš šių sąlygų:
1) taikomas vienas iš šio straipsnio 4 dalies 1 ir 2 punktuose nurodytų pagrindų;
2) priežiūros institucijos vertinimu, būtina rinkti duomenis, kuriais būtų galima įrodyti, kad yra šio straipsnio 4 dalies 2 punkte nurodytas pagrindas;
>>> 3) papildomos informacijos reikalaujama atliekant šio įstatymo [[152 straipsnyje]] nurodytą priežiūrinį tikrinimą ir vertinimą.
10^2. Šio straipsnio 10^1 dalies tikslais informacija laikoma dubliuojama, kai priežiūros institucija jau turi tokią pat arba iš esmės tokią pat informaciją ar kai prieži […]
11. Jeigu pagal šį įstatymą pritaikomos finansų maklerio įmonės veiklą ribojančios priemonės ar iškeliama finansų maklerio įmonės likvidavimo byla, kaip jie suprantami pa […]
12. Priežiūros institucija gali prašyti, kad valstybių narių priežiūros institucijos atliktų reikalingus patikrinimus šių valstybių teritorijoje ir kad tokiuose patikrini […]
13. Priežiūros institucija gali kreiptis į Europos vertybinių popierių ir rinkų instituciją, kai kitos valstybės narės priežiūros institucija:
1) laiku neatsako į prašymą dėl informacijos pateikimo arba atsisako pateikti informaciją;
2) laiku neatsako į prašymą bendradarbiauti vykdant priežiūrą, atliekant patikrinimą, kaip nustatyta šio įstatymo 96 straipsnyje, arba šį prašymą atmeta;
3) laiku neatsako į prašymą leisti priežiūros institucijos tarnautojams dalyvauti atliekant patikrinimą šios valstybės narės teritorijoje arba jį atmeta.
14. Priežiūros institucija, spręsdama dėl privalomų nurodymų davimo pagal šio straipsnio 7 dalį, taip pat turi vadovautis taikytinais Europos Sąjungos teisės aktais.
15. Priežiūros institucija pertvarkymo instituciją informuoja apie papildomo kapitalo reikalavimo dydžius, nustatytus pagal šio straipsnio 3 dalies 6 punktą.

Cited law (Lietuvos Respublikos finansinių priemonių rinkų įstatymas): there is no heading „152 straipsnis“ in the law today.
Straipsnio „152 straipsnis“ antraštės puslapyje NĖRA. Gretimi rasti straipsniai: - (iš viso antraščių: 122).

### 463602c1a742
Tool says: the cited place does not exist in the same law.
Details: „152 straipsnyje“ → Lietuvos Respublikos finansinių priemonių rinkų įstatymas 152
Reference: „152 straipsnyje“ at 102 str. 10^1 d. 3 p.

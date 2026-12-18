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

## Lietuvos Respublikos viešųjų ir privačių interesų derinimo įstatymas
Citing article, whole:
5 straipsnis. Deklaracijos pateikimas
1. Deklaruojantys asmenys privalo pateikti deklaraciją VTEK nustatyta tvarka elektroninėmis priemonėmis, išskyrus šiame straipsnyje numatytas išimtis.
2. Deklaracijos pateikiamos nedelsiant, bet ne vėliau kaip per 30 kalendorinių dienų, po deklaruojančio asmens išrinkimo, priėmimo ar paskyrimo į pareigas dienos arba po deklaruojančio asmens statuso įgijimo dienos.
3. Asmenys, pretenduojantys dirbti valstybinėje tarnyboje (išskyrus šio straipsnio 4 ir 5 dalyse nurodytus asmenis), kartu su pretendento dokumentais pateikia deklaraciją institucijos ar įstaigos, kurioje pretenduoja dirbti, reikalavimu. Pateikti deklaraciją gali būti reikalaujama, jei pareigoms, į kurias asmuo pretenduoja, priskirtos funkcijos yra susijusios su valstybės ar savivaldybių biudžetų ir valstybės pinigų fondų lėšų valdymu, valstybės ir savivaldybių turto valdymu, naudojimu ir disponavimu juo, administracinių sprendimų rengimu bei priėmimu ar viešųjų paslaugų teikimu.
>>> 4. Kandidatai į Seimo narius, Respublikos Prezidentus, Europos Parlamento narius, savivaldybių tarybų narius deklaraciją pateikia atitinkamai Lietuvos Respublikos Seimo rinkimų įstatymo, Lietuvos Respublikos Prezidento rinkimų įstatymo, Lietuvos Respublikos rinkimų į Europos Parlamentą įstatymo, Lietuvos Respublikos savivaldybių tarybų rinkimų įstatymo nustatytais atvejais per Privačių interesų registrą.
5. Asmenys, kurių duomenys įstatymų nustatyta tvarka yra įslaptinti ir (arba) kurie vykdo žvalgybą, kontržvalgybą arba kriminalinę žvalgybą, arba asmenys, pretenduojantys į šias pareigas, deklaraciją pateikia institucijos ar įstaigos, kurioje eina pareigas ar į kurią pretenduoja, vadovui ar jo įgaliotam asmeniui šios institucijos ar įstaigos nustatyta tvarka ir terminais.
6. Perkančiųjų subjektų pirkimų komisijų nariai, asmenys, perkančiųjų subjektų vadovų paskirti atlikti supaprastintus pirkimus, ir perkančiųjų subjektų atliekamų pirkimų procedūrose dalyvaujantys ekspertai, pirkimo iniciatoriai deklaraciją pateikia arba patikslina iki dalyvavimo pirkimų procedūrose pradžios, joje nurodydami savo pareigas, atliekamas pirkimų procedūrose, ir pagal šio įstatymo 6 straipsnio 1 ir 2 dalis deklaruotinus duomenis. Perkančiųjų subjektų pirkimų komisijų nariai, asmenys, perkančiųjų subjektų vadovų paskirti atlikti supaprastintus pirkimus, perkančiųjų subjektų atliekamų pirkimų procedūrose dalyvaujantys ekspertai, pirkimo iniciatoriai, nepateikę deklaracijos, neturi teisės dalyvauti pirkimų procedūrose ir turi būti atšaukti iš atitinkamų pareigų.
7. Su deklaruojančio asmens pateiktomis VTEK saugomomis deklaracijomis ir Privačių interesų registre tvarkomais duomenimis turi teisę susipažinti Valstybinė mokesčių inspekcija prie Lietuvos Respublikos finansų ministerijos, teisėsaugos, audito, kontrolės institucijos ir kiti asmenys, kurie pagal įstatymus turi teisę susipažinti su tokia informacija.

### 4626941c2d4a
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2022-09-01: Lietuvos Respublikos savivaldybių tarybų rinkimų įstatymas
Register: the cited law is not in force since 2022-09-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos savivaldybių tarybų rinkimų įstatymas; būsena – negalioja; priimtas 1994-07-07; įsigaliojo 1994-07-13; nebegalioja nuo 2022-09-01 (https://e-tar.lt/portal/lt/legalAct/TAR.336A4B109EBC). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos viešųjų ir privačių interesų derinimo įstatymas

---

## Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusi
Citing article, whole:
53 straipsnis. Reikalavimų dėl sanitarinės apsaugos, aerodromo triukšmo apsauginių zonų pažeidimas
1. Ūkinės ir (ar) kitokios veiklos vykdymas, objektų naudojimas nenustačius įstatymuose nurodytų sanitarinės apsaugos zonų
užtraukia baudą asmenims nuo dviejų šimtų penkiasdešimt iki keturių šimtų eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo keturių šimtų penkiasdešimt iki aštuonių šimtų penkiasdešimt eurų.
2. Šio straipsnio 1 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą asmenims nuo keturių šimtų iki aštuonių šimtų eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo aštuonių šimtų dvidešimt iki vieno tūkstančio penkių šimtų eurų.
3. Pranešimo dėl naujai nustatytų ir (ar) pasikeitusių (panaikintų) sanitarinės apsaugos, aerodromo triukšmo apsauginių zonų žymos padarymo ir (ar) prašymo įrašyti šias zonas į Nekilnojamojo turto kadastrą ir Nekilnojamojo turto registrą per įstatymuose nustatytą terminą nepateikimas, kai šį pranešimą ir (ar) prašymą turi pateikti asmuo, suinteresuotas ūkinės ir (ar) kitokios veiklos, dėl kurios nustatytos šios sanitarinės apsaugos, aerodromo triukšmo apsauginės zonos, vykdymu,
užtraukia baudą asmenims nuo vieno šimto penkiasdešimt iki trijų šimtų eurų ir juridinių asmenų vadovams ar kitiems atsakingiems asmenims – nuo trijų šimtų penkiasdešimt iki šešių šimtų penkiasdešimt eurų.
4. Šio straipsnio 3 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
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

### 0a63dece04de
Tool says: two units in force carry the same number.
Details: level: article; number(s) printed twice: 53
Adopted / register number of the citing law: Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusižengimų kodeksas

---

## Lietuvos Respublikos įstatymas dėl amnestijos akto
Citing article, whole:
7 straipsnis. Nusikaltimai ir baudžiamieji nusižengimai, už kuriuos nuteistiems asmenims amnestija netaikoma
1. Amnestija netaikoma asmenims, nuteistiems už šiuos Lietuvos Respublikos baudžiamajame kodekse, įsigaliojusiame 2003 m. gegužės 1 d. (toliau – Baudžiamasis kodeksas), numatytus nusikaltimus ir baudžiamuosius nusižengimus:
1) nusikaltimus žmoniškumui ir karo nusikaltimus, nurodytus Baudžiamojo kodekso XV skyriuje;
2) nusikaltimus Lietuvos valstybės nepriklausomybei, teritorijos vientisumui ir konstitucinei santvarkai, nurodytus Baudžiamojo kodekso XVI skyriuje;
3) nusikaltimus žmogaus gyvybei, nurodytus Baudžiamojo kodekso 129 ir 131 straipsniuose;
4) nusikaltimus žmogaus sveikatai, nurodytus Baudžiamojo kodekso 135 straipsnyje ir 138 straipsnio 2 dalyje;
5) nusikaltimus, pavojingus žmogaus sveikatai ir gyvybei, nurodytus Baudžiamojo kodekso 145 straipsnio 2 dalyje;
>>> 6) nusikaltimus žmogaus laisvei, nurodytus Baudžiamojo kodekso [[146 straipsnio 2 ir 3 dalyse]], 147 ir 147^1 straipsniuose;
7) nusikaltimus ir baudžiamuosius nusižengimus žmogaus seksualinio apsisprendimo laisvei ir neliečiamumui, nurodytus Baudžiamojo kodekso 149, 150 straipsniuose, 151 straipsnio 2 dalyje, 151^1 ir 153 straipsniuose;
8) nusikaltimus ir baudžiamuosius nusižengimus vaikui ir šeimai, nurodytus Baudžiamojo kodekso 156 straipsnio 1 dalyje, 157, 159, 160, 162 ir 163 straipsniuose;
9) nusikaltimus ir baudžiamuosius nusižengimus asmens lygiateisiškumui ir sąžinės laisvei, nurodytus Baudžiamojo kodekso 170 straipsnio 3 dalyje, 170^1 ir 170^2 straipsniuose;
10) nusikaltimus ir baudžiamuosius nusižengimus nuosavybei, turtinėms teisėms ir turtiniams interesams, nurodytus Baudžiamojo kodekso 178 straipsnio 3 dalyje, 180 straipsnio 2 ir 3 dalyse, 181 straipsnyje, 182 straipsnio 2 dalyje, 183 straipsnio 2 dalyje, 184 straipsnio 2 dalyje, 187 straipsnio 2 dalyje ir 189^1 straipsnyje;
11) nusikaltimus elektroninių duomenų ir informacinių sistemų saugumui, nurodytus Baudžiamojo kodekso 196 straipsnio 2 dalyje, 197 straipsnio 2 dalyje, 198 straipsnio 2 dalyje ir 198^1 straipsnio 2 dalyje;
12) nusikaltimus ir baudžiamuosius nusižengimus ekonomikai ir verslo tvarkai, nurodytus Baudžiamojo kodekso 199, 199^1, 199^2 ir 200 straipsniuose;
13) nusikaltimus ir baudžiamuosius nusižengimus finansų sistemai, nurodytus Baudžiamojo kodekso 213 straipsnio 2 dalyje, 214, 215, 216 straipsniuose, 220 straipsnio 2 dalyje ir 221 straipsnio 2 dalyje;
14) nusikaltimus ir baudžiamuosius nusižengimus valstybės tarnybai ir viešiesiems interesams, nurodytus Baudžiamojo kodekso 225 straipsnio 1, 2 ir 3 dalyse, 226 straipsnio 1, 2, 3 ir 4 dalyse, 227 straipsnio 1, 2 ir 3 dalyse ir 228 straipsnyje;
15) nusikaltimus ir baudžiamuosius nusižengimus teisingumui, nurodytus Baudžiamojo kodekso 233 straipsnio 3 dalyje, 239, 240 straipsniuose, 241 straipsnio 2 dalyje, 242 straipsnyje ir 246 straipsnio 2 dalyje;
16) nusikaltimus visuomenės saugumui, nurodytus Baudžiamojo kodekso XXXV skyriuje;
17) nusikaltimus ir baudžiamuosius nusižengimus, susijusius su disponavimu ginklais, šaudmenimis, sprogmenimis, sprogstamosiomis ar radioaktyviosiomis medžiagomis arba karine įranga, nurodytus Baudžiamojo kodekso 253 straipsnio 2 dalyje, 253^1, 254, 256, 256^1, 257 ir 257^1 straipsniuose;
18) nusikaltimus ir baudžiamuosius nusižengimus, susijusius su disponavimu narkotinėmis ar psichotropinėmis, nuodingomis ar stipriai veikiančiomis medžiagomis, nurodytus Baudžiamojo kodekso 260, 261, 262, 263, 264, 266, 267 ir 267^1 straipsniuose;
19) nusikaltimus ir baudžiamuosius nusižengimus aplinkai ir žmonių sveikatai, nurodytus Baudžiamojo kodekso 270 straipsnyje, 271 straipsnio 1 dalyje, 271^1 straipsnyje, 275 straipsnio 2 dalyje, 276 straipsnio 2 dalyje, 276^1 ir 276^2 straipsniuose;
20) nusikaltimus ir baudžiamuosius nusižengimus transporto eismo saugumui, nurodytus Baudžiamojo kodekso 278 straipsnio 2 dalyje, 280 straipsnio 2 dalyje ir 281 straipsnio 6 dalyje;
21) nusikaltimus ir baudžiamuosius nusižengimus viešajai tvarkai, nurodytus Baudžiamojo kodekso 283 straipsnyje;
22) nusikaltimus ir baudžiamuosius nusižengimus valdymo tvarkai, nurodytus Baudžiamojo kodekso 293 straipsnyje ir 294 straipsnio 2 dalyje;
23) nusikaltimus ir baudžiamuosius nusižengimus dorovei, nurodytus Baudžiamojo kodekso 307 straipsnio 3 dalyje, 308 straipsnio 3 dalyje ir 309 straipsnio 2 ir 3 dalyse.
2. Amnestija taip pat netaikoma asmenims, nuteistiems už analogiškus nusikaltimus, nustatytus 1961 m. birželio 26 d. įstatymu patvirtintame Baudžiamajame kodekse.

Cited law (Baudžiamasis kodeksas), 146 straipsnis today:
146 straipsnis. Neteisėtas laisvės atėmimas
1. Tas, kas neteisėtai atėmė žmogui laisvę, jeigu nebuvo žmogaus pagrobimo kaip įkaito požymių,
baudžiamas viešaisiais darbais arba bauda, arba laisvės apribojimu, arba areštu, arba laisvės atėmimu iki trejų metų.
2. Tas, kas padarė šio straipsnio 1 dalyje numatytą veiką panaudodamas smurtą arba sukeldamas pavojų nukentėjusio asmens gyvybei ar sveikatai, arba laikydamas nukentėjusį asmenį nelaisvėje ilgiau nei 48 valandas,
baudžiamas laisvės apribojimu arba areštu, arba laisvės atėmimu iki ketverių metų.

### 7a859b368521
Tool says: the cited place does not exist in the other law.
Details: „146 straipsnio 2 ir 3 dalyse“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas 146 str. 3 d.
Reference: „146 straipsnio 2 ir 3 dalyse“ at 7 str. 1 d. 6 p.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

---

## Lietuvos Respublikos indėlių ir įsipareigojimų investuotojams draudimo įstatymas
Citing article, whole:
35 straipsnis. Pertvarkymo fondo administravimo finansavimas
>>> 1. Pertvarkymo fondo administravimas finansuojamas iš Pertvarkymo fondo dalyvių mokamų administravimo įmokų. Kiti Lietuvos Respublikos finansinio tvarumo įstatymo 1 straipsnio 2 dalyje nurodyti subjektai moka įmokas Bendros pertvarkymo valdybos administracinėms išlaidoms finansuoti Reglamento (ES) Nr. 806/2014 ir Reglamento (ES) Nr. 2017/2361 nustatyta tvarka. Lietuvos banko ir (arba) Bendros pertvarkymo valdybos pateiktus prašymus patikrinti Bendros pertvarkymo valdybos sprendimų dėl Lietuvos Respublikoje licencijuoto finansų sektoriaus subjekto atskirų mokėtinų sumų (toliau – Bendros pertvarkymo valdybos sprendimas) autentiškumą nagrinėja Lietuvos apeliacinis teismas mutatis mutandis taikydamas Lietuvos Respublikos civilinį procesą reglamentuojančių Europos Sąjungos ir tarptautinės teisės aktų įgyvendinimo įstatymo 4 straipsnio 4, 5 ir 6 dalių nuostatas tiek, kiek šioje dalyje nenustatyta kitaip. Lietuvos apeliacinis teismas patikrina Bendros pertvarkymo valdybos sprendimo autentiškumą ne vėliau kaip per 20 darbo dienų nuo prašymo gavimo teisme dienos. Lietuvos apeliacinio teismo nutartis, kuria išsprendžiamas Bendros pertvarkymo valdybos sprendimo autentiškumo klausimas, kasacine tvarka neskundžiama. Bendros pertvarkymo valdybos sprendimas ir įsiteisėjusi Lietuvos apeliacinio teismo nutartis, kuria išspręstas Bendros pertvarkymo valdybos sprendimo autentiškumo klausimas, yra vykdomieji dokumentai.
2. Pertvarkymo fondo dalyvio administravimo įmokos metinė norma yra ne didesnė kaip 0,1 procento nuo jo metinės įmokos sumos, mokamos į Pertvarkymo fondą pagal šio įstatymo 33 straipsnį, bet visais atvejais mokėtina įmokos suma yra ne mažesnė kaip 1 000 eurų.
3. Tam tikrų metų administravimo įmokų dydžius nustato draudimo įmonės savininko teises ir pareigas įgyvendinanti institucija. Nustatant įmokų dydį, atsižvelgiama į draudimo įmonės atliekamas funkcijas ir patiriamas išlaidas, susijusias su Pertvarkymo fondo administravimu. Draudimo įmonė, pasikonsultavusi su Pertvarkymo fondo dalyviais, pateikia draudimo įmonės savininko teises ir pareigas įgyvendinančiai institucijai pagrįstus pasiūlymus dėl tam tikrų metų administravimo įmokų dydžio. Detalią įmokų apskaičiavimo metodiką nustato draudimo įmonės savininko teises ir pareigas įgyvendinanti institucija.
4. Jeigu tam tikrais metais Pertvarkymo fondo dalyvių sumokėtų administravimo įmokų suma viršija draudimo įmonės tais metais patirtas išlaidas Pertvarkymo fondui administruoti, draudimo įmonė atitinkamai sumažina kitų metų planuojamas įmokas Pertvarkymo fondo dalyviams, o perviršį panaudoja kitų metų Pertvarkymo fondo administravimui finansuoti. Jeigu tam tikrais metais Pertvarkymo fondo dalyvių sumokėtų įmokų suma yra nepakankama Pertvarkymo fondo administravimo išlaidoms padengti, draudimo įmonė atitinkamai padidina kitų metų planuojamas įmokas ir dalį įmokų panaudoja ankstesnių metų įsiskolinimui padengti.
5. Pertvarkymo fondo dalyviai administravimo įmokas už einamuosius metus privalo pervesti į draudimo įmonės nurodytą sąskaitą ne vėliau kaip iki einamųjų metų sausio 15 dienos. Už praleistą terminą sumokėti administravimo įmokas Pertvarkymo fondo dalyviai privalo už kiekvieną pavėluotą dieną mokėti 0,02 procento delspinigius nuo nesumokėtos sumos. Pertvarkymo fondo dalyvių sumokėtos sumos pirmiausia užskaitomos delspinigiams sumokėti. Delspinigių sumokėjimas neatleidžia nuo pareigos sumokėti visą uždelstą sumą.
PENKTASIS SKIRSNIS
DRAUDIMO ĮMONĖ
Pakeistas skirsnio pavadinimas:

### b535179ba279
Tool says: the text of the article changed but the notes name no amending act for it.
Details: 35 str. tekstas redakcijoje nuo 2016-01-01 skiriasi nuo ankstesnės (2015-12-03), bet pastabose nenurodytas joks naujas keičiantis aktas
Edition from 2015-12-03: finansuojamas iš Pertvarkymo fondo dalyvių mokamų administravimo įmokų. 2. Pertvarkymo fondo dalyvio administravimo įmokos metinė norma
Edition from 2016-01-01: finansuojamas iš Pertvarkymo fondo dalyvių mokamų administravimo įmokų. Kiti Lietuvos Respublikos finansinio tvarumo įstatymo 1 straipsnio 2 dalyje išvardyti subjektai moka įmokas Bendros pertvarkymo valdybos administracinėms išlaidoms finansuoti Reglamento (ES) Nr. 806/2014 ir jo įgyvendinamųjų teisės aktų nustatyta tvarka. 2. Pertvarkymo fondo dalyvio administravimo įmokos metinė norma
Adopted / register number of the citing law: Lietuvos Respublikos indėlių ir įsipareigojimų investuotojams draudimo įstatymas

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
Adopted / register number of the citing law: Lietuvos Respublikos valstybinio socialinio draudimo fondo biudžeto 2009 metų rodiklių patvirtinimo įstatymas

---

## Lietuvos Respublikos mokesčių administravimo įstatymas
Citing article, whole:
42^2 straipsnis. Pridėtinės vertės mokesčio sąskaitų faktūrų duomenų pateikimas
>>> 1. Pridėtinės vertės mokesčio mokėtojai, kaip jie apibrėžti Pridėtinės vertės mokesčio įstatyme, mokesčių teisės aktų nustatyta tvarka privalantys tvarkyti gaunamų ir išrašomų pridėtinės vertės mokesčio sąskaitų faktūrų apskaitą, privalo pateikti Valstybinei mokesčių inspekcijai gaunamų ir išrašomų pridėtinės vertės mokesčio sąskaitų faktūrų registrų duomenis. Šių duomenų turinį nustato centrinis mokesčių administratorius.
2. Šio straipsnio 1 dalyje nurodyti duomenys pateikiami centrinio mokesčių administratoriaus nustatyta tvarka ir terminais.

### 96aa684e9421
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „Pridėtinės vertės mokesčio mokėtojai“ apibrėžiama pagal  pridėtinės vertės mokesčio įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta
Every line of the cited law that uses the term in a defining sentence: 1. Šis Įstatymas nustato apmokestinimą pridėtinės vertės mokesčiu (toliau – PVM), taip pat apmokestinamųjų asmenų, PVM mokėtojų ir kitų asmenų prievoles, susijusias su šio mokesčio mokėjimu. | 10^1. Europos Sąjungos vidaus nuotolinė prekyba prekėmis – prekių, kurias tiekėjas siunčia ar gabena arba kurios siunčiamos ar gabenamos jo vardu, tiekimas, įskaitant atvejus, kai tiekėjas netiesiogiai dalyvauja gabenant ar siunčiant prekes, kaip tai suprantama pagal 2011 m. kovo 15 d. Tarybos įgyvendinimo reglamento (ES) Nr. 282/2011, kuriuo nustatomos Direktyvos 2006/112/EB dėl pridėtinės vertės mokesčio bendros sistemos įgyvendinimo priemonės, su visais pakeitimais 5a straipsnį, iš kitos valstybės narės negu ta, kurioje baigiasi prekių siuntimas ar gabenimas pirkėjui, jeigu tenkinamos visos […] | 11. Ilgalaikis turtas – daiktai ir kiti nuosavybės teisės objektai, naudojami apmokestinamojo asmens ekonominėje veikloje ilgiau kaip vienus metus (pagal Lietuvos Respublikos pelno mokesčio įstatymo 1 priedėlyje išvardytas ilgalaikio turto grupes). | 29. PVM mokėtojas – asmuo, kuriam pagal šį Įstatymą nustatyta prievolė apskaičiuoti ir mokėti PVM ir kuris mokesčio administratoriaus įregistruotas PVM mokėtoju, įskaitant kitaip PVM tikslais registruotus asmenis, išskyrus asmenis, kurie yra registruoti kompensacinio PVM tarifo schemos tikslais. | 40. Kitos šiame Įstatyme vartojamos sąvokos suprantamos taip, kaip jos apibrėžtos Lietuvos Respublikos mokesčių administravimo įstatyme, 2013 m. spalio 9 d. Europos Parlamento ir Tarybos reglamente (ES) Nr. 952/2013, kuriuo nustatomas Sąjungos muitinės kodeksas (toliau – Sąjungos muitinės kodeksas), taip pat Lietuvos Respublikos civiliniame kodekse, – kiek tai neprieštarauja šiam Įstatymui (išskyrus Civilinio kodekso įsakmiai nurodytus atvejus), tačiau mokesčio administratoriumi šiame Įstatyme vadinama tik Valstybinė mokesčių inspekcija. | 1) prekes iš apmokestinamojo asmens, kuris vykdo savo ekonominę veiklą, t. y. veikia kaip toks, ir kuriam netaikomos teisės aktų nuostatos, numatytos 2006 m. lapkričio 28 d. Tarybos direktyvos 2006/112/EB dėl pridėtinės vertės mokesčio bendros sistemos (toliau – Direktyva 2006/112/EB) XII antraštinės dalies 1 skyriuje, įsigyja apmokestinamasis asmuo, kuris sandorį sudaro vykdydamas savo ekonominę veiklą, t. y. veikdamas kaip toks, arba juridinis asmuo, kuris nėra apmokestinamasis asmuo, jeigu šis prekių tiekimas nelaikomas įvykusiu šalies teritorijoje pagal šio Įstatymo 12 straipsnio 2 ar 3 da […]
Adopted / register number of the citing law: Lietuvos Respublikos mokesčių administravimo įstatymas

---

## Lietuvos Respublikos geriamojo vandens tiekimo ir nuotekų tvarkymo įstatymas
Citing article, whole:
37 straipsnis. Informacijos teikimas visuomenei, valstybės ir savivaldybių institucijoms
1. Informacija apie geriamojo vandens tiekėją, garantinį vandens tiekėją, paviršinių nuotekų tvarkytoją, tiekiamo geriamojo vandens ir teikiamų nuotekų tvarkymo paslaugų kokybę, geriamojo vandens saugą ir kokybę, paviršinių nuotekų tvarkymą, paslaugų teikimo sąlygas ir planuojamus sutarčių pakeitimus, geriamojo vandens tiekimo ir nuotekų tvarkymo, paviršinių nuotekų tvarkymo infrastruktūros eksploatavimą, modernizavimą, plėtrą, renovaciją, investicijas į geriamojo vandens tiekimo ir nuotekų tvarkymo, paviršinių nuotekų tvarkymo infrastruktūros plėtrą ir renovaciją, paslaugų kainas ir tarifus, jų struktūrą ir aplinkos ministro tvirtinamame geriamojo vandens tiekimo ir nuotekų tvarkymo paslaugų kokybės reikalavimų apraše nurodyta informacija yra vieša, skelbiama geriamojo vandens tiekėjų, garantinių vandens tiekėjų ir paviršinių nuotekų tvarkytojų interneto svetainėse. Geriamojo vandens tiekėjų, garantinių vandens tiekėjų ir paviršinių nuotekų tvarkytojų interneto svetainėse skelbiama informacija atnaujinama, jeigu yra pakeitimų, bet ne rečiau kaip kartą per metus. Informacija apie prieigą prie geriamojo vandens viešosiose erdvėse skelbiama savivaldybės interneto svetainėse. Informacija atnaujinama, jeigu yra pasikeitimų, bet ne rečiau kaip kartą per metus.
2. Geriamojo vandens tiekėjų, garantinių vandens tiekėjų informacija apie šiuo įstatymu reglamentuojamą licencijuojamą veiklą ar veiklą, kurios kainos reguliuojamos, yra vieša. Paviršinių nuotekų tvarkytojų informacija apie veiklą, kurios kainos reguliuojamos, yra vieša. Valstybės ir savivaldybių institucijos turi teisę gauti iš geriamojo vandens tiekėjų, garantinių vandens tiekėjų, paviršinių nuotekų tvarkytojų visus finansinės atskaitomybės, kitus dokumentus ir informaciją, reikalingą teisės aktų nustatytoms pareigoms vykdyti. Geriamojo vandens tiekėjas, garantinis vandens tiekėjas, paviršinių nuotekų tvarkytojas privalo pateikti reikiamą informaciją per 10 darbo dienų nuo reikalavimo gavimo dienos, jeigu geriamojo vandens tiekėjas, garantinis vandens tiekėjas, paviršinių nuotekų tvarkytojas nenurodo pagrįstų priežasčių, dėl kurių valstybės ir savivaldybių institucijos gali nustatyti ilgesnį terminą informacijai pateikti.
3. Keičiantis geriamojo vandens tiekimo ir (arba) nuotekų tvarkymo paslaugų teikimo kainoms, paviršinių nuotekų tvarkymo paslaugų kainoms, geriamojo vandens tiekėjai, garantiniai vandens tiekėjai, paviršinių nuotekų tvarkytojai viešai (savo interneto svetainėje ar regioninėje spaudoje) informuoja abonentus ir vartotojus apie pasikeitusias ir nustatytas kainas.
4. Abonentų ir vartotojų teises ginančios valstybės institucijos teisės aktų nustatyta tvarka turi teisę gauti iš geriamojo vandens tiekėjų, garantinių vandens tiekėjų, paviršinių nuotekų tvarkytojų informaciją, reikalingą abonentų ir vartotojų teisėms ginti.
>>> 5. Geriamojo vandens tiekėjai, garantiniai vandens tiekėjai, paviršinių nuotekų tvarkytojai, kurie pagal Lietuvos Respublikos įmonių atskaitomybės įstatymo reikalavimus privalo atlikti finansinių ataskaitų auditą, užtikrina, kad pasibaigus kiekvieniems finansiniams metams, per 4 mėnesius būtų atliktas metinių finansinių ataskaitų auditas ir auditoriaus išvada kartu su finansinėmis ataskaitomis pateikta Valstybinei energetikos reguliavimo tarybai ir paskelbta geriamojo vandens tiekėjų, garantinių vandens tiekėjų, paviršinių nuotekų tvarkytojų interneto svetainėse.
DEŠIMTASIS SKIRSNIS
GINČŲ IR SKUNDŲ NAGRINĖJIMAS. SANKCIJŲ SKYRIMO TVARKA

### 6871ee6302a2
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2024-07-01: Lietuvos Respublikos įmonių atskaitomybės įstatymas
Register: the cited law is not in force since 2024-07-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įmonių atskaitomybės įstatymas; būsena – negalioja; priimtas 2001-11-06; įsigaliojo 2003-01-01; nebegalioja nuo 2024-07-01 (https://e-tar.lt/portal/lt/legalAct/TAR.132D0D75309C). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos geriamojo vandens tiekimo ir nuotekų tvarkymo įstatymas

---

## Lietuvos Respublikos pašarų įstatymas
Citing article, whole:
3 straipsnis. Pagrindinės šio įstatymo sąvokos
1. Genetiškai modifikuotas pašaras – kaip apibrėžta Reglamento (EB) Nr. 1829/2003 2 straipsnio 7 punkte.
>>> 2. Gyvūnas – kaip apibrėžta 2016 m. kovo 29 d. Europos Parlamento ir Tarybos reglamento (ES) 2016/429 dėl užkrečiamųjų gyvūnų ligų, kuriuo iš dalies keičiami ir panaikinami tam tikri gyvūnų sveikatos srities aktai („Gyvūnų sveikatos teisės aktas“), 4 straipsnio 1 punkte.
3. Kombinuotasis pašaras – kaip apibrėžta Reglamento (EB) Nr. 767/2009 3 straipsnio 2 dalies h punkte.
4. Nepageidaujama medžiaga pašare – pašarams skirtame produkte ar ant jo esanti medžiaga, išskyrus patogenines medžiagas, kelianti potencialią grėsmę gyvūnų ir (ar) žmonių sveikatai arba aplinkai ir galinti turėti neigiamą poveikį gyvulininkystės produkcijai.
5. Nesąžininga pašarų ūkio subjekto veikla – pašarų ūkio subjekto pašarų tvarkymą, įvežimą į Lietuvos Respubliką ar eksportą reglamentuojančių teisės aktų pažeidimas, kuriuo siekiama ekonominės naudos ir apgaunamas pašarų pirkėjas.
6. Pašaras – kaip apibrėžta Reglamento (EB) Nr. 178/2002 3 straipsnio 4 punkte.
7. Pašarinės žaliavos – kaip apibrėžta Reglamento (EB) Nr. 767/2009 3 straipsnio 2 dalies g punkte.
8. Pašaro papildas – kaip apibrėžta Reglamento (EB) Nr. 767/2009 3 straipsnio 2 dalies j punkte.
9. Pašaro priedas – kaip apibrėžta Reglamento (EB) Nr. 1831/2003 2 straipsnio 2 dalies a punkte.
10. Pašarų atsekamumas – kaip apibrėžta Reglamento (EB) Nr. 178/2002 3 straipsnio 15 punkte.
11. Pašarų įvežimas į Lietuvos Respubliką – pašarų įvežimas į Lietuvos Respublikos teritoriją iš teritorijų, nenurodytų Reglamento (ES) 2017/625 I priede, siekiant juos tiekti rinkai arba vežti per Europos Sąjungos teritoriją tranzitu.
12. Pašarų tiekimas mažais kiekiais vietinei rinkai – pirmine pašarų gamyba užsiimančių pašarų ūkio subjektų, kurių žemės ūkio naudmenos neviršija 3 ha, pagamintų pašarų tiekimas iš savo ūkio tiesiogiai vietinių ūkių reikmėms.
13. Pašarų tiekimas rinkai – kaip apibrėžta Reglamento (EB) Nr. 178/2002 3 straipsnio 8 punkte.
14. Pašarų tvarkymas – veiksmai su pašaru ar atskiromis jo sudedamosiomis dalimis (įskaitant pašaro gaminimą, ruošimą, perdirbimą, pakavimą, laikymą, saugojimą, gabenimą, paskirstymą, tiekimą, pateikimą parduoti, pardavimą), galintys daryti poveikį pašaro saugai, kokybei ir mitybos vertei, taip pat pašarų naudojimas.
15. Pašarų ūkio subjektas – ši sąvoka atitinka sąvoką „pašarų verslo operatorius“ ir vartojama ta pačia reikšme, kaip apibrėžta Reglamento (EB) Nr. 178/2002 3 straipsnio 6 punkte.
16. Pašarų ūkio subjekto patvirtinimas – teisės vykdyti veiklą, nurodytą šio įstatymo 5 straipsnio 4 dalyje, suteikimas pašarų ūkio subjektui ir jo įtraukimas į Lietuvos Respublikos pašarų ūkio subjektų registrą.
17. Pašarų ūkio subjekto registravimas – teisės vykdyti kitą negu šio įstatymo 5 straipsnio 4 dalyje nurodytą pašarų tvarkymo veiklą suteikimas pašarų ūkio subjektui ir jo įtraukimas į Pašarų ūkio subjektų registrą.
18. Pirminė pašarų gamyba – kaip apibrėžta Reglamento (EB) Nr. 183/2005 3 straipsnio f punkte.
19. Premiksas – kaip apibrėžta Reglamento (EB) Nr. 1831/2003 2 straipsnio 2 dalies e punkte.
20. Saugus pašaras – pašaras, kuris naudojamas įprastomis gamintojo nustatytomis ar galimomis iš anksto pagrįstai numatyti naudojimo sąlygomis, įskaitant ir kitokį gamintojo nurodytą naudojimą, nesukelia jokios rizikos arba gali kelti gyvūnų ir žmonių, turinčių sąlytį su pašarais, gyvybei ir sveikatai ne didesnę riziką negu ta, kuri teisės aktų nustatyta kaip leidžiama ir laikoma atitinkančia tinkamą šių gyvūnų ir žmonių, turinčių sąlytį su pašarais, apsaugą, kai įvertinta:
1) pašaro sudėtis, pakuotė, ženklinimas, gamybos ir naudojimo tvarka, priežiūra naudojant;
2) poveikis kitiems pašarams, jeigu jie bus naudojami kartu;
3) pašaro pateikimas naudotojui, naudojimo instrukcija ir kita gamintojo pateikta informacija;
4) poveikis jautriems gyvūnams, kuriems tas pašaras gali būti kenksmingas;
5) pašaro tinkamumo naudoti terminas ir laikymo sąlygos.
21. Savikontrolės sistema – pašarų ūkio subjekto vykdoma kontrolės sistema, kuria jis užtikrina savo tvarkomų pašarų saugą.
22. Specialusis pašaras – kaip apibrėžta Reglamento (EB) Nr. 767/2009 3 straipsnio 2 dalies o punkte.
23. Tarpinis produktas – kaip apibrėžta Reglamento (ES) 2019/4 3 straipsnio 2 dalies b punkte.
24. Vaistinis pašaras – kaip apibrėžta Reglamento (ES) 2019/4 3 straipsnio 2 dalies a punkte.
25. Valstybinė pašarų priežiūra – Valstybinės maisto ir veterinarijos tarnybos veikla, apimanti metodinės pagalbos pašarų ūkio subjektams teikimą, prižiūrėjimą, kaip šie subjektai laikosi pašarų sritį reglamentuojančiuose teisės aktuose, įskaitant Reglamentą (ES) 2017/625, nustatytų reikalavimų, kontroliavimą, ar tinkamai tuos reikalavimus vykdo, ir kitų priemonių, kuriomis užtikrinamas tinkamas pašarų sritį reglamentuojančių teisės aktų reikalavimų laikymasis, įgyvendinimą.
26. Kitos šiame įstatyme vartojamos sąvokos atitinka sąvokas, nurodytas Reglamento (ES) 2017/625 3 straipsnyje, Lietuvos Respublikos veterinarijos įstatyme, Lietuvos Respublikos pluoštinių kanapių įstatyme, Lietuvos Respublikos reklamos įstatyme, Lietuvos Respublikos nesąžiningos komercinės veiklos vartotojams draudimo įstatyme.
II SKYRIUS
VALSTYBĖS INSTITUCIJŲ KOMPETENCIJA

### x55cedc9718c
Tool says: the date of a cited EU act differs from other citations.
Details: cituojamo akto data ar numeris nesutampa | cited: 2016-03-29, key: ['EU', 'reglament', '2016/429'], issuer: gyvūnas kaip apibrėžta, dates: {'2016-03-09': 1, '2016-03-29': 1}
Adopted / register number of the citing law: Lietuvos Respublikos pašarų įstatymas

---

## Lietuvos Respublikos pasipriešinimo 1940-1990 metų okupacijoms dalyvių teisinio statuso pripažinimo ir karių savanorių karinių laipsnių bei apdovanojimų prilygi
Citing article, whole:
3 straipsnis. Karių savanorių apdovanojimų prilyginimas valstybiniams
apdovanojimams
1. Lietuvos Laisvės Kovos Sąjūdžio pasižymėjimo ženklai prilyginami valstybiniams apdovanojimams tokia tvarka:
1) Laisvės Kovos Kryžius 1-ojo laipsnio, Laisvės Kovos Kryžius 1-ojo laipsnio su kardais, Laisvės Kovos Kryžius 1-ojo laipsnio su ąžuolo lapais, Laisvės Kovos Kryžius 1-ojo laipsnio su kardais ir ąžuolo lapais, Laisvės Kovos Kryžius 1-os rūšies 1-ojo laipsnio, Laisvės Kovos Kryžius 2-os rūšies 1-ojo laipsnio - Vyčio Kryžiaus 1-ojo laipsnio ordinui;
2) Laisvės Kovos Kryžius 2-ojo laipsnio, Laisvės Kovos Kryžius 2-ojo laipsnio su kardais, Laisvės Kovos Kryžius 2-ojo laipsnio su ąžuolo lapais, Laisvės Kovos Kryžius 2-ojo laipsnio su kardais ir ąžuolo lapais, Laisvės Kovos Kryžius 1-os rūšies 2-ojo laipsnio, Laisvės Kovos Kryžius 2-os rūšies 2-ojo laipsnio - Vyčio Kryžiaus 2-ojo laipsnio ordinui;
3) Laisvės Kovos Kryžius 3-iojo laipsnio, Laisvės Kovos Kryžius 3-iojo laipsnio su kardais, Laisvės Kovos Kryžius 3-iojo laipsnio su ąžuolo lapais, Laisvės Kovos Kryžius 3-iojo laipsnio su kardais ir ąžuolo lapais, Laisvės Kovos Kryžius 1-os rūšies 3-iojo laipsnio, Laisvės Kovos Kryžius 2-os rūšies 3-iojo laipsnio - Vyčio Kryžiaus 3-iojo laipsnio ordinui;
4) Laisvės Kovos Kryžiaus medalis 1-os rūšies, Laisvės Kovos Kryžiaus medalis 2-os rūšies - Vyčio Kryžiaus 4-ojo laipsnio ordinui.
2. Asmenims, kuriems buvo suteiktas Laisvės Kovos Karžygio garbės vardas, suteikiamas Vyčio Kryžiaus 1-ojo laipsnio ordinas.
>>> 3. Asmenys, apdovanoti Lietuvos Laisvės Kovos Sąjūdžio pasižymėjimo ženklais, prilyginami apdovanotiesiems pagal Ordinų, medalių ir kitų pasižymėjimo ženklų įstatymą.
4. Atskirų 1944-1949 m. partizanų apygardų, taip pat 1941 m. birželio sukilimo, Vietinės rinktinės ir Tėvynės apsaugos rinktinės vadovybių teiktų pasižymėjimo ženklų prilyginimo Lietuvos Respublikos medaliams ir kitiems pasižymėjimo ženklams tvarką nustato Vyriausybė.

### 583077051b83
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2003-01-16: Lietuvos Respublikos ordinų, medalių ir kitų pasižymėjimo ženklų įstatymas
Register: the cited law is not in force since 2003-01-16.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos ordinų, medalių ir kitų pasižymėjimo ženklų įstatymas; būsena – negalioja; priimtas 1991-09-12; įsigaliojo 1991-09-12; nebegalioja nuo 2003-01-16 (https://e-tar.lt/portal/lt/legalAct/TAR.8E4050F57F92). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos pasipriešinimo 1940-1990 metų okupacijoms dalyvių teisinio statuso pripažinimo ir karių savanorių karinių laipsnių bei apdovanojimų prilyginimo įstatymas

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
263 straipsnis. Kontrolės arba tyrimo laikinosios komisijos
>>> ¶1 šio statuto [[63 straipsnyje]] nustatyta tvarka sudaromos iš ne
¶2 mažiau kaip 4 narių ir pirmininko. Komisijos pirmininką skiria
¶3 Seimas.
¶4 Komisija darbui gali pasitelkti atitinkamų sričių
¶5 specialistų.
¶6 Kontrolės arba tyrimo laikinųjų komisijų darbo trukmė - iki
¶7 6 mėnesių.

Cited law (Lietuvos Respublikos Seimo statutas): there is no heading „63 straipsnis“ in the law today.
Straipsnio „63 straipsnis“ antraštės puslapyje NĖRA. Gretimi rasti straipsniai: - (iš viso antraščių: 27).

### 84187dfed327
Tool says: the cited place does not exist in the same law.
Details: „63 straipsnyje“ → Lietuvos Respublikos Seimo statutas 63
Reference: „63 straipsnyje“ at 263 str.
COMPLETE list of the article numbers printed on the official page of the cited law (27), read to the end; 63 is not among them: 242, 243, 244, 246, 247, 248, 249, 250, 251, 252, 253, 254, 255, 256, 257, 258, 259, 260, 261, 262, 263, 264, 265, 266, 267, 268, 269
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
76 straipsnis. Pagal patvirtintą sesijos darbų programą
¶1 Seimo Pirmininkas kartu su kancleriu rengia detalų savaitės
¶2 posėdžių darbotvarkės projektą ir pateikia jį svarstyti Seniūnų
¶3 sueigai. Pasiūlymus teikia valdybos nariai, Seniūnų sueigos
¶4 nariai, komitetai, kiti Seimo nariai ir Vyriausybė. Darbotvarkėje
¶5 turi būti nurodytas posėdžių laikas, svarstomi klausimai,
¶6 projekto registracijos numeris, svarstymo stadija, pranešėjai bei
¶7 papildomi pranešėjai. Kartu Seimui turi būti pranešta apie
¶8 nepriimtus pasiūlymus. Jeigu savaitės posėdžių metu nespėjama
¶9 išnagrinėti kurio nors klausimo, jis įrašomas į kitos savaitės
¶10 pirmojo posėdžio darbotvarkę.
¶11 Į savaitės darbotvarkę įrašomi tik sesijos darbų programoje
¶12 esantys klausimai, kuriems pagal šio statuto 21 skirsnyje
¶13 numatytus reikalavimus yra tinkamai parengti įstatymų, nutarimų
¶14 ar kitų aktų projektai, išskyrus šio statuto numatytus atvejus.
¶15 Seniūnų sueiga savo posėdyje sprendžia, ar pritarti
>>> ¶16 kiekvienam pateiktos darbotvarkės punktui šio statuto 24
¶17 straipsnio ketvirtojoje dalyje nustatyta tvarka. Jei kurie nors
¶18 punktai priimami tik balsų dauguma, Seimui jie pateikiami kaip
¶19 rekomendaciniai.
¶20 Jeigu numatoma dirbti vieną dieną per savaitę, Seniūnų
¶21 sueiga gali teikti iš karto kitos posėdžių dienos darbotvarkę.
¶22 Tokiu atveju jos parengimui, priėmimui ir keitimui taikomi tie
¶23 patys reikalavimai kaip ir savaitės posėdžių darbotvarkei.

Cited law (Lietuvos Respublikos Seimo statutas): there is no heading „24 straipsnis“ in the law today.
Straipsnio „24 straipsnis“ antraštės puslapyje NĖRA. Gretimi rasti straipsniai: - (iš viso antraščių: 59).

### c50a5997a25d
Tool says: the cited place does not exist in the same law.
Details: „24
straipsnio ketvirtojoje dalyje“ → Lietuvos Respublikos Seimo statutas 24
Reference: „24
straipsnio ketvirtojoje dalyje“ at 76 str. 3 d.
COMPLETE list of the article numbers printed on the official page of the cited law (59), read to the end; 24 is not among them: 66, 67, 68, 69, 70, 72, 73, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 96, 97, 99, 100, 101, 103, 104, 105, 106, 108, 109, 110, 111, 112, 113, 114, 122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 134, 136, 137, 138, 139
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

---

## Lietuvos Respublikos akcinės bendrovės "Lietuvos dujos" reorganizavimo įstatymas
Citing article, whole:
3 straipsnis. Reorganizavimo tvarka
>>> 1. Reorganizavimo metu akcinės bendrovės „Lietuvos dujos“ turtas vertinamas ir apskaičiuojamas pagal likutinę vertę, vadovaujantis Buhalterinės apskaitos pagrindų įstatymu bei kitais teisės aktais.
2. Akcinės bendrovės „Lietuvos dujos“ visuotinis akcininkų susirinkimas ne mažiau kaip 2/3 balsų dauguma gali priimti nutarimą reorganizuoti bendrovę ir patvirtinti akcinės bendrovės reorganizavimo projektą bei parengtus reorganizavimo metu steigiamų bendrovių įstatus.
3. Patvirtintas reorganizavimo projektas ir jį patvirtinusio visuotinio akcininkų susirinkimo protokolas turi būti perduoti Lietuvos Respublikos įmonių rejestro tvarkytojui ne vėliau kaip per 5 darbo dienas nuo reorganizavimo projektą patvirtinusio susirinkimo dienos.
4. Apie akcinės bendrovės „Lietuvos dujos“ reorganizavimą viešai skelbiama du kartus su ne mažesniu kaip 14 dienų intervalu.
5. Reorganizuojamos akcinės bendrovės „Lietuvos dujos“ visos teisės ir prievolės (įsipareigojimai) perduodami po reorganizavimo veiklą tęsiančiai akcinei bendrovei „Lietuvos dujos“ ir reorganizuojant steigiamoms naujoms akcinėms bendrovėms. Reorganizuojama akcinė bendrovė „Lietuvos dujos“ privalo papildomai užtikrinti prievolių įvykdymą kiekvienam to pareikalavusiam jos kreditoriui. Akcinė bendrovė „Lietuvos dujos“ gali prievolių įvykdymo papildomai neužtikrinti, jei jos įsipareigojimų kreditoriui įvykdymas yra pakankamai užtikrintas neabejotino patikimumo apsaugos priemonėmis – įkeitimu, laidavimu ar garantija.
6. Akcinės bendrovės „Lietuvos dujos“ reorganizavimo metu steigiamos bendrovės ir jų įstatai registruojami po steigiamųjų akcininkų susirinkimų, vadovaujantis Įmonių rejestro įstatymu. Reorganizavimo metu steigiamos bendrovės vietoj steigimo sutarties pateikia akcinės bendrovės „Lietuvos dujos“ visuotinio akcininkų susirinkimo, patvirtinusio reorganizavimo projektą, protokolą.
7. Valstybės garantijos bankams dėl suteiktų paskolų akcinei bendrovei „Lietuvos dujos“ galioja ir po reorganizavimo veiksiančioms bendrovėms, perėmusioms prievoles pagal šias paskolas.
8. Akcinės bendrovės „Lietuvos dujos“ reorganizavimo projekte, suderinus su Finansų ministerija, turi būti apibrėžtas akcinės bendrovės „Lietuvos dujos“ prievolių pagal valstybės vardu ar su valstybės garantija gautas paskolas perėmimas.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS VALDAS ADAMKUS
______________

### e13a91e3b197
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2002-01-01: Lietuvos Respublikos buhalterinės apskaitos pagrindų įstatymas
Register: the cited law is not in force since 2002-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos buhalterinės apskaitos pagrindų įstatymas; būsena – negalioja; priimtas 1992-06-18; įsigaliojo 1993-01-01; nebegalioja nuo 2002-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.F15B67B048EB). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos akcinės bendrovės "Lietuvos dujos" reorganizavimo įstatymas

---

## Lietuvos Respublikos ne pelno organizacijų (įmonių) reorganizavimo įstatymas
Citing article, whole:
1 straipsnis. Įstatymo paskirtis
>>> ¶1 Ne pelno organizacijos (įmonės), įsteigtos pagal Lietuvos Respublikos Vyriausybės 1992 m. gegužės 26 d. nutarimą Nr. 393 „Dėl ne pelno organizacijų (įmonių) įstatų pagrindinių nuostatų patvirtinimo“ (Žin., 1992, Nr. 21-628; 1995, Nr. 42-1035, Nr. 58-1454) ir Vyriausybės 1993 m. gegužės 24 d. nutarimą Nr. 354 „Dėl ne pelno organizacijų (įmonių) registravimo“ (Žin., 1993, Nr. 17-446; 1994, Nr. 78-1473), taip pat ne pelno organizacijos (įmonės), nurodytos Vyriausybės nutarimo Nr. 393 2.10 punkte, turi būti reorganizuotos į ne pelno organizacijas ar įmones, kurias nustato Asociacijų įstatymas (Žin., 1996, Nr. 32-786), Labdaros ir paramos fondų įstatymas (Žin., 1996, Nr. 32-787), Viešųjų įstaigų įstatymas (1996 m. liepos 3 d. Nr. I-1428), Visuomeninių organizacijų įstatymas (Žin., 1995, Nr. 18-400) ir Įmonių įstatymo [[6 straipsnis]] (Žin., 1990, Nr. 14-395; 1991, Nr. 13-330; 1993, Nr. 20-492, Nr. 32-729; 1995, Nr. 60-1503).

### 6ca7ac99fb50
Tool says: a law that is no longer in force is cited.
Details: „6 straipsnis“ → Lietuvos Respublikos įmonių įstatymas įmonių įstatymo
Reference: „6 straipsnis“ at 1 str. 1 d.
Register: the cited law is not in force since 2004-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įmonių įstatymas; būsena – negalioja; priimtas 1990-05-08; įsigaliojo 1990-07-01; nebegalioja nuo 2004-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.4FB9F4D3ED6B). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos ne pelno organizacijų (įmonių) reorganizavimo įstatymas

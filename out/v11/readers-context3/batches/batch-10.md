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

## Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą
Citing article, whole:
111 straipsnis); išžaginimą (Baudžiamojo kodekso 118 straipsnio 1
¶1 ir 2 dalys); įkaitų paėmimą (Baudžiamojo kodekso 131-1
¶2 straipsnis); atvirąją vagystę sunkinančiomis aplinkybėmis
>>> ¶3 (Baudžiamojo kodekso [[147 straipsnio 2 ir 3 dalys]]); plėšimą
>>> ¶4 (Baudžiamojo kodekso [[148 straipsnis]]); prievartavimą
>>> ¶5 sunkinančiomis aplinkybėmis (Baudžiamojo kodekso 150 straipsnio 3
¶6 dalis); pareiginių įgaliojimų perviršijimą sunkinančiomis
>>> ¶7 aplinkybėmis (Baudžiamojo kodekso [[178 straipsnio 2 dalis]]);
¶8 vertimą duoti parodymus sunkinančiomis aplinkybėmis (Baudžiamojo
¶9 kodekso 187 straipsnio 2 dalis); kėsinimąsi į policininko ar
>>> ¶10 policijos rėmėjo gyvybę (Baudžiamojo kodekso [[203-1 straipsnis]]);
¶11 piktybinį arba itin piktybinį chuliganizmą (Baudžiamojo kodekso
>>> ¶12 [[225 straipsnio 2 ir 3 dalys]]); asmens terorizavimą (Baudžiamojo
¶13 kodekso 227-2 straipsnis); narkotinių priemonių realizavimą arba
¶14 grobimą, turint tikslą realizuoti, neteisėtą jų gaminimą,
¶15 įsigijimą, laikymą, gabenimą arba siuntimą (Baudžiamojo kodekso
>>> ¶16 [[232-1 straipsnio 3 ir 4 dalys]] ir [[232-2 straipsnis]]); narkotinių
¶17 priemonių grobimą sunkinančiomis aplinkybėmis (Baudžiamojo
¶18 kodekso 232-2 straipsnio 2 ir 3 dalys); neteisėtą šaunamojo
¶19 ginklo, šaudmenų ir sprogstamųjų medžiagų nešiojimą, laikymą,
¶20 įgijimą, gaminimą, realizavimą ir perdavimą sunkinančiomis
¶21 aplinkybėmis (Baudžiamojo kodekso 234 straipsnio 2 dalis);
¶22 šaunamojo ginklo, šaudmenų ar sprogstamųjų medžiagų grobimą
¶23 (Baudžiamojo kodekso 234-1 straipsnis); nusikalstamų grupių
¶24 ginklavimą (Baudžiamojo kodekso 234-4 straipsnis); radioaktyvių
¶25 medžiagų grobimą (Baudžiamojo kodekso 234-2 straipsnis);
¶26 transporto priemonę vairuojančio asmens pažeidimas eismo saugumo
¶27 taisyklių (Baudžiamojo kodekso 246 straipsnio 4, 5 ir 6 dalys);
2) pažeidinėjantiems bausmės atlikimo režimą.
¶28 Šio straipsnio 1 ir 2 punktuose nurodytiems asmenims bausmės
¶29 sumažinimas, kuris numatytas šio įstatymo 3 straipsnyje,
¶30 taikomas, jei taip nusprendžia amnestijos komisija.

### 08a2574348eb
Tool says: the reference is older than the law that has this title today.
Details: „147 straipsnio 2 ir 3 dalys“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „147 straipsnio 2 ir 3 dalys“ at 111 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą

### ec81936e1b9b
Tool says: the reference is older than the law that has this title today.
Details: „148 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „148 straipsnis“ at 111 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą

### 51bc4e8c909c
Tool says: the reference is older than the law that has this title today.
Details: „150 straipsnio 3
dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „150 straipsnio 3
dalis“ at 111 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą

### 8bf7266c2dca
Tool says: the reference is older than the law that has this title today.
Details: „178 straipsnio 2 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „178 straipsnio 2 dalis“ at 111 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą

### 6f3488d2d4b7
Tool says: the reference is older than the law that has this title today.
Details: „203-1 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „203-1 straipsnis“ at 111 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą

### 2e150714a7f4
Tool says: the reference is older than the law that has this title today.
Details: „225 straipsnio 2 ir 3 dalys“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „225 straipsnio 2 ir 3 dalys“ at 111 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą

### f6717e05ee3b
Tool says: the reference is older than the law that has this title today.
Details: „232-1 straipsnio 3 ir 4 dalys“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „232-1 straipsnio 3 ir 4 dalys“ at 111 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą

### 187bb8be8f89
Tool says: the reference is older than the law that has this title today.
Details: „232-2 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „232-2 straipsnis“ at 111 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą

---

## Lietuvos Respublikos peticijų konstitucinis įstatymas
Citing article, whole:
22 straipsnis. Įstatymo pripažinimas netekusiu galios
>>> ¶1 Pripažinti netekusiu galios Lietuvos Respublikos peticijų įstatymą Nr. VIII-1313 su visais pakeitimais ir papildymais.
¶2 Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
¶3 Respublikos Prezidentas Gitanas Nausėda

### 8cd72f016fe6
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2023-07-01: Lietuvos Respublikos peticijų įstatymas
Register: the cited law is not in force since 2023-07-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos peticijų įstatymas; būsena – negalioja; priimtas 1999-07-07; įsigaliojo 1999-10-01; nebegalioja nuo 2023-07-01 (https://e-tar.lt/portal/lt/legalAct/TAR.AE58B14CE98F). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos peticijų konstitucinis įstatymas

---

## Lietuvos Respublikos žalos, atsiradusios dėl valdžios institucijų neteisėtų veiksmų, atlyginimo ir atstovavimo valstybei ir Lietuvos Respublikos Vyriausybei įst
Citing article, whole:
2^1 straipsnis. Žalos dėl kardomosios priemonės – suėmimo taikymo kompensavimas
1. Teisę ne teismo tvarka gauti iki 50 bazinių socialinių išmokų dydžio piniginę kompensaciją, skirtą atlyginti dėl suėmimo pritaikymo patirtą realią turtinę žalą, t. y. turto netekimą arba sugadinimą, turėtas išlaidas, negautas pajamas (negautą darbo užmokestį ar kitas darbines pajamas atskaičius mokesčius ir privalomojo valstybinio socialinio draudimo bei privalomojo sveikatos draudimo įmokas, taip pat negautas socialines ir kitas išmokas), turi asmuo, kuris įsiteisėjusiu teismo nuosprendžiu buvo išteisintas arba kuriam priimta nutartis ar nutarimas nutraukti ikiteisminį tyrimą Lietuvos Respublikos baudžiamojo proceso kodekso 212 straipsnio 1 dalies 1 ir 2 punktuose nustatytais pagrindais, išskyrus atvejus, kai ikiteisminis tyrimas buvo nutrauktas suėjus apkaltinamojo nuosprendžio priėmimo senaties terminui arba atsisakyta asmenį persekioti baudžiamąja tvarka Lietuvos Respublikos organizuoto nusikalstamumo prevencijos įstatymo nustatytais pagrindais. Asmuo turi teisę ne vėliau kaip per vienus metus nuo nutarties ar nutarimo nutraukti ikiteisminį tyrimą arba išteisinamojo nuosprendžio įsiteisėjimo dienos Teisingumo ministerijai pateikti Lietuvos Respublikos teisingumo ministro patvirtintos formos prašymą skirti šioje dalyje nurodytą piniginę kompensaciją. Kartu su prašymu turi būti pateikti dokumentai, patvirtinantys prašomos piniginės kompensacijos dydį ir asmens tapatybę, taip pat pridedama įsiteisėjusi teismo nutartis skirti suėmimą ir įsiteisėjęs nutarimas, nutartis ar išteisinamasis nuosprendis.
2. Teisingumo ministerija, nagrinėdama prašymą skirti piniginę kompensaciją, turi teisę gauti iš valstybės institucijų, įstaigų, kitų juridinių ir fizinių asmenų informaciją, reikalingą šiai kompensacijai apskaičiuoti.
>>> 3. Teisingumo ministerija ne vėliau kaip per 3 mėnesius nuo asmens prašymo skirti piniginę kompensaciją ir visų jai apskaičiuoti reikalingų dokumentų gavimo dienos turi šiam asmeniui pateikti motyvuotą rašytinį sprendimą dėl piniginės kompensacijos skyrimo ar atsisakymo ją skirti. Atsisakyti skirti piniginę kompensaciją Teisingumo ministerija gali tik tuo atveju, kai pateikti ne visi šio straipsnio 1 dalyje nurodyti dokumentai arba žala jau buvo atlyginta ne teismo tvarka pagal šio įstatymo [[3 straipsnį]], arba asmuo kreipėsi į teismą šio įstatymo ir Lietuvos Respublikos civilinio proceso kodekso nustatyta tvarka.
4. Asmuo, kuris nesutinka su Teisingumo ministerijos sprendimu dėl kompensacijos ar jos atsisako, turi teisę kreiptis dėl žalos atlyginimo šio įstatymo ir Lietuvos Respublikos civilinio proceso kodekso nustatyta tvarka. Asmuo, ne teismo tvarka gavęs piniginę kompensaciją, turi teisę dėl žalos atlyginimo kreiptis į teismą Lietuvos Respublikos civilinio proceso kodekso nustatyta tvarka. Jeigu šiuo atveju teismas priteisia žalos atlyginimą, jis mažinamas atžvelgiant į asmeniui jau išmokėtos piniginės kompensacijos dydį.

### fa575c01bcc5
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 2^1 str. 3 d. siunčia į 3 str., o 3 str. 2 d. 1 p. ( žalos, atsiradusios dėl valdžios institucijų nete) siunčia atgal į 2^1 str.
Reference: „3 straipsnį“ at 2^1 str. 3 d.
The other provision (3 str. 2 d. 1 p.): 1) kuriam šio įstatymo 2^1 straipsnyje nustatyta tvarka paskirta piniginė kompensacija;
Adopted / register number of the citing law: Lietuvos Respublikos žalos, atsiradusios dėl valdžios institucijų neteisėtų veiksmų, atlyginimo ir atstovavimo valstybei ir Lietuvos Respublikos Vyriausybei įstatymas

---

## Lietuvos Respublikos teisėkūros pagrindų įstatymas
Citing article, whole:
27 straipsnis. Netekę galios teisės aktai
¶1 Įsigaliojus šiam įstatymui, netenka galios:
1) Lietuvos Respublikos įstatymas „Dėl Lietuvos Respublikos įstatymų ir kitų teisės aktų skelbimo ir įsigaliojimo tvarkos“ (Žin., 1993, Nr. 12-296);
>>> 2) Lietuvos Respublikos įstatymų ir kitų teisės norminių aktų rengimo tvarkos įstatymas (Žin., 1995, Nr. 41-991);
3) Lietuvos Respublikos įstatymų ir kitų teisės aktų registro įstatymas (Žin., 1995, Nr. 41-992);
4) Lietuvos Respublikos įstatymo „Dėl Lietuvos Respublikos įstatymų ir kitų teisės aktų skelbimo ir įsigaliojimo tvarkos“ 3 straipsnio papildymo įstatymas (Žin., 1996, Nr. 67-1604);
5) Lietuvos Respublikos įstatymų ir kitų teisės norminių aktų rengimo tvarkos įstatymo 4, 6, 7, 8, 9 ir 11 straipsnių pakeitimo ir papildymo įstatymas (Žin., 1996, Nr. 68-1632);
6) Lietuvos Respublikos įstatymų ir kitų teisės aktų skelbimo ir įsigaliojimo tvarkos įstatymo 14 straipsnio pakeitimo įstatymas (Žin., 1996, Nr. 125-2894);
7) Lietuvos Respublikos įstatymų ir kitų teisės norminių aktų rengimo tvarkos įstatymo 11 straipsnio pakeitimo įstatymas (Žin., 1997, Nr. 111-2796);
8) Lietuvos Respublikos įstatymų ir kitų teisės norminių aktų rengimo tvarkos įstatymo 4 straipsnio papildymo įstatymas (Žin., 1998, Nr. 6-114);
9) Lietuvos Respublikos įstatymo „Dėl Lietuvos Respublikos įstatymų ir kitų teisės aktų skelbimo ir įsigaliojimo tvarkos“ 2, 3, 8, 9, 10, 15, 16, 17 straipsnių pakeitimo, papildymo 10^1 straipsniu ir 7 straipsnio pripažinimo netekusiu galios įstatymas (Žin., 1999, Nr. 48-1524);
10) Lietuvos Respublikos įstatymų ir kitų teisės norminių aktų rengimo tvarkos įstatymo 7 straipsnio pakeitimo įstatymas (Žin., 1999, Nr. 48-1527);
11) Lietuvos Respublikos įstatymo „Dėl Lietuvos Respublikos įstatymų ir kitų teisės aktų skelbimo ir įsigaliojimo tvarkos“ 2 ir 17 straipsnių pakeitimo įstatymas (Žin., 1999, Nr. 60-1949);
12) Lietuvos Respublikos įstatymo „Dėl Lietuvos Respublikos įstatymų ir kitų teisės aktų skelbimo ir įsigaliojimo tvarkos“ 4 ir 6 straipsnių papildymo įstatymas (Žin., 2000, Nr. 52-1483);
13) Lietuvos Respublikos įstatymo „Dėl Lietuvos Respublikos įstatymų ir kitų teisės aktų skelbimo ir įsigaliojimo tvarkos“ 2, 15 ir 17 straipsnių papildymo įstatymas (Žin., 2001, Nr. 82-2831);
14) Lietuvos Respublikos įstatymų ir kitų teisės norminių aktų rengimo tvarkos įstatymo 4, 5 straipsnių pakeitimo ir papildymo bei Įstatymo papildymo 12^1 straipsniu įstatymas (Žin., 2002, Nr. 66-2705);
15) Lietuvos Respublikos įstatymo „Dėl Lietuvos Respublikos įstatymų ir kitų teisės aktų skelbimo ir įsigaliojimo tvarkos“ pakeitimo įstatymas (Žin., 2002, Nr. 124-5626);
16) Lietuvos Respublikos įstatymų ir kitų teisės aktų skelbimo ir įsigaliojimo tvarkos įstatymo 1, 3, 4, 8, 10, 17, 18, 19, 23 straipsnių pakeitimo ir papildymo įstatymas (Žin., 2003, Nr. 108-4814);
17) Lietuvos Respublikos įstatymų ir kitų teisės aktų skelbimo ir įsigaliojimo tvarkos įstatymo 1, 2, 3, 9, 11, 12, 13 straipsnių pakeitimo ir papildymo įstatymas (Žin., 2005, Nr. 88-3294);
18) Lietuvos Respublikos įstatymų ir kitų teisės norminių aktų rengimo tvarkos įstatymo 4 straipsnio pakeitimo įstatymas (Žin., 2006, Nr. 127-4823);
19) Lietuvos Respublikos įstatymų ir kitų teisės norminių aktų rengimo tvarkos įstatymo 11 straipsnio pakeitimo įstatymas (Žin., 2006, Nr. 141-5400);
20) Lietuvos Respublikos įstatymų ir kitų teisės aktų skelbimo ir įsigaliojimo tvarkos įstatymo 3, 12 straipsnių pakeitimo ir Įstatymo papildymo 3^1 straipsniu įstatymas (Žin., 2007, Nr. 12-493);
21) Lietuvos Respublikos įstatymų ir kitų teisės aktų skelbimo ir įsigaliojimo tvarkos įstatymo 12 straipsnio pakeitimo įstatymas (Žin., 2010, Nr. 48-2298);
22) Lietuvos Respublikos įstatymų ir kitų teisės aktų skelbimo ir įsigaliojimo tvarkos įstatymo 7 ir 8 straipsnių pakeitimo įstatymas (Žin., 2011, Nr. 72-3471).

### b9b5e6e4dceb
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2014-01-01: Lietuvos Respublikos įstatymų ir kitų teisės norminių aktų rengimo tvarkos įstatymas
Register: the cited law is not in force since 2014-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įstatymų ir kitų teisės norminių aktų rengimo tvarkos įstatymas; būsena – negalioja; priimtas 1995-05-02; įsigaliojo 1996-01-01; nebegalioja nuo 2014-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.502CB1B9F3DB). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos teisėkūros pagrindų įstatymas

---

## Lietuvos Respublikos socialinių išmokų perskaičiavimo ir mokėjimo laikinasis įstatymas
Citing article, whole:
2 straipsnis. Pagrindinės šio įstatymo sąvokos
1. Kompensacinis priedas – išmoka, kuria kompensuojamas pagal šį įstatymą perskaičiuotos valstybinės socialinio draudimo pensijos dydžio pokytis, kai perskaičiuotos valstybinės socialinio draudimo pensijos dydis mažesnis negu ribinis valstybinės socialinio draudimo pensijos dydis.
2. Ribinis motinystės (tėvystės) socialinio draudimo pašalpos dydis – dydis, kurio neviršijančios motinystės (tėvystės) socialinio draudimo pašalpos pagal šį įstatymą neperskaičiuojamos.
3. Ribinis valstybinės pensijos dydis – dydis, kurio neviršijančios valstybinės pensijos (pareigūnų ir karių – kartu su mokamu valstybinės socialinio draudimo bazinės pensijos dydžio priedu) pagal šio įstatymo 1 priedą neperskaičiuojamos.
4. Ribinis valstybinės socialinio draudimo pensijos dydis – dydis, kurio neviršijančios pagal šį įstatymą perskaičiuotos valstybinės socialinio draudimo pensijos gavėjui skiriamas kompensacinis priedas.
>>> 5. Kitos šiame įstatyme vartojamos sąvokos suprantamos taip, kaip jos apibrėžtos šio įstatymo [[1 straipsnio 2 dalyje]] nurodytuose įstatymuose.

Cited law (Lietuvos Respublikos socialinių išmokų perskaičiavimo ir mokėjimo laikinasis įstatymas), 1 straipsnis today:
1 straipsnis. Įstatymo paskirtis ir taikymas
1. Šis įstatymas nustato socialinių išmokų: valstybinių pensijų ir kitų išmokų, išvardytų šio straipsnio 2 dalies 1–4 punktuose, valstybinių socialinio draudimo pensijų perskaičiavimo ir šių išmokų mokėjimo asmenims, turintiems draudžiamųjų pajamų, tvarką, motinystės, tėvystės, motinystės (tėvystės), nedarbo socialinio draudimo pašalpų, motinystės (tėvystės) išmokų perskaičiavimo ir kompensuojamojo uždarbio socialinio draudimo pašalpoms skaičiuoti naujo maksimalaus dydžio nustatymo tvarką, išmokos vaikui mokėjimo sąlygas ir dydžius.
2. Šis įstatymas taikomas asmenims, gaunantiems šias socialines išmokas:
1) valstybines pensijas, paskirtas ir mokamas pagal Lietuvos Respublikos valstybinių pensijų įstatymą, Lietuvos Respublikos pareigūnų ir karių valstybinių pensijų įstatymą, Lietuvos Respublikos teisėjų valstybinių pensijų įstatymą ir Lietuvos Respublikos mokslininkų valstybinių pensijų laikinąjį įstatymą;
2) kompensacines išmokas, paskirtas ir mokamas pagal Lietuvos Respublikos teatrų ir koncertinių įstaigų įstatymą;
3) rentas, paskirtas ir mokamas pagal Lietuvos Respublikos Prezidento valstybinės rentos įstatymą, Lietuvos Respublikos Lietuvos Nepriklausomybės Akto signatarų statuso įstatymą ir Lietuvos Respublikos kūno kultūros ir sporto įstatymą;
4) šalpos kompensacijas darbingiems darbingo amžiaus asmenims (toliau – šalpos kompensacijos) ir slaugos ar priežiūros (pagalbos) išlaidų tikslines kompensacijas, paskirtas ir mokamas pagal Lietuvos Respublikos valstybinių šalpos išmokų įstatymą;
5) valstybines socialinio draudimo senatvės pensijas, išskyrus šias pensijas gaunančius asmenis, kuriems nustatytas didelių specialiųjų poreikių lygis, išankstines senatvės, netekto darbingumo pensijas asmenims, netekusiems 45–70 procentų darbingumo (II ir III grupių invalidumo pensijas), ištarnauto laiko pensijas, kurios viršija ribinį valstybinės socialinio draudimo pensijos dydį, valstybines socialinio draudimo našlaičių (maitintojo netekimo) pensijas, kurios viršija pusę ribinio valstybinės socialinio draudimo pensijos dydžio, išskyrus pensijas, nurodytas šio straipsnio 3 dalyje, valstybines socialinio draudimo našlių (maitintojo netekimo) pensijas ir kompensacijas už ypatingas darbo sąlygas, paskirtas ir (arba) mokamas pagal Lietuvos Respublikos valstybinių socialinio draudimo pensijų įstatymą (toliau – Valstybinių socialinio draudimo pensijų įstatymas) ir Lietuvos Respublikos valstybinių socialinio draudimo senatvės pensijų išankstinio mokėjimo įstatymą (toliau – Valstybinių socialinio draudimo senatvės pensijų išankstinio mokėjimo įstatymas);
6) ligos, profesinės reabilitacijos, motinystės, tėvystės, motinystės (tėvystės) socialinio draudimo pašalpas, paskirtas ir mokamas pagal Lietuvos Respublikos ligos ir motinystės socialinio draudimo įstatymą (toliau – Ligos ir motinystės socialinio draudimo įstatymas);
7) ligos socialinio draudimo pašalpas, paskirtas ir mokamas pagal Lietuvos Respublikos nelaimingų atsitikimų darbe ir profesinių ligų socialinio draudimo įstatymą (toliau – Nelaimingų atsitikimų darbe ir profesinių ligų socialinio draudimo įstatymas);
8) motinystės (tėvystės) išmokas, paskirtas ir mokamas statutiniams valstybės tarnautojams (pareigūnams) ir krašto apsaugos sistemos kariams iš valstybės biudžeto lėšų pagal specialiuosius, jų profesinę veiklą reglamentuojančius, teisės aktus;
9) išmoką vaikui, skiriamą ir mokamą pagal Lietuvos Respublikos išmokų vaikams įstatymą;
10) nedarbo socialinio draudimo išmoką, skiriamą ir mokamą pagal Lietuvos Respublikos nedarbo socialinio draudimo įstatymą.
3. Asmenims, kuriems valstybinės socialinio draudimo pensijos paskirtos vadovaujantis Europos Sąjungos socialinės apsaugos sistemų koordinavimo reglamentais ir Lietuvos Respublikos sudarytų tarptautinių sutarčių dėl pensijų mokėjimo nuostatomis, taip pat asmenims, kurie kartu su valstybine socialinio draudimo pensija gauna užsienio valstybės pensiją, šis įstatymas taikomas, jeigu valstybinės socialinio draudimo senatvės pensijos, išskyrus šias pensijas gaunančius asmenis, kuriems nustatytas didelių specialiųjų poreikių lygis, netekto darbingumo pensijos asmenims, netekusiems 45–70 procentų darbingumo (II ir III grupių invalidumo pensijos), arba ištarnauto laiko pensijos ir užsienio valstybės pensijos dydžių suma viršija ribinį valstybinės socialinio draudimo pensijos dydį, o valstybinės socialinio draudimo našlaičių (maitintojo netekimo) ir užsienio valstybės pensijos dydžių suma viršija pusę ribinio valstybinės socialinio draudimo pensijos dydžio.

### b2ede3d3ed18
Tool says: the term is defined at another place than the one cited.
Details: Sąvokos „įstatyme vartojamos sąvokos suprantamos taip“ nuoroda veda į  socialinių išmokų perskaičiavimo ir mokėjimo laikinasis įst 1 str. 2 d., kur šios sąvokos nėra
Reference: „1 straipsnio 2 dalyje“ at 2 str. 5 d.
Adopted / register number of the citing law: Lietuvos Respublikos socialinių išmokų perskaičiavimo ir mokėjimo laikinasis įstatymas

---

## Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį
Citing article, whole:
7 straipsnis. Nusikaltimai, už kuriuos nuteistiems asmenims ribojamas amnestijos taikymas
>>> ¶1 Šio Įstatymo 1 straipsnio 1 dalies 2 punkte, 4 straipsnio 1 dalyje ir 5 straipsnyje nustatytais atvejais ir sąlygomis amnestija netaikoma asmenims, nuteistiems laisvės atėmimu už šiuos nusikaltimus: piktnaudžiavimą oficialiais įgaliojimais (Baudžiamojo kodekso 74^2 straipsnis); neteisėtą užsieniečių gabenimą per Lietuvos Respublikos valstybės sieną arba neteisėtai valstybės sieną perėjusių užsieniečių gabenimą Lietuvos Respublikos teritorijoje (Baudžiamojo kodekso 82^1 straipsnio 2 dalis); susisiekimo kelių ir transporto priemonių sugadinimą (Baudžiamojo kodekso 85 straipsnio 1 dalis); tyčinį sunkų kūno sužalojimą, užkrėtimą liga ar kitokį susargdinimą (Baudžiamojo kodekso 111 straipsnis); išžaginimą (Baudžiamojo kodekso 118 straipsnio 1 ir 3 dalys); tvirkinamuosius veiksmus (Baudžiamojo kodekso 121 straipsnis); įkaitų paėmimą (Baudžiamojo kodekso 131^1 straipsnio 1 dalis); chuliganizmą (Baudžiamojo kodekso 225 straipsnio 3 dalis); nusikalstamą susivienijimą (Baudžiamojo kodekso 227^1 straipsnio 1 dalis); neteisėtą psichotropinių ar narkotinių medžiagų gaminimą, įsigijimą, laikymą, gabenimą, siuntimą, pardavimą ar kitokį platinimą (Baudžiamojo kodekso 232^1 straipsnio 3 dalis); psichotropinių ar narkotinių medžiagų grobimą (Baudžiamojo kodekso 232^2 straipsnio 1 dalis); lindynių psichotropinėms ar narkotinėms medžiagoms vartoti organizavimą ar laikymą (Baudžiamojo kodekso 232^4 straipsnis); lenkimą vartoti psichotropines ar narkotines medžiagas (Baudžiamojo kodekso [[232^5 straipsnio 1 dalis]]); šaunamojo ginklo, šaudmenų, sprogmenų ar sprogstamųjų medžiagų grobimą (Baudžiamojo kodekso 234^1 straipsnis); vagystę (Baudžiamojo kodekso 271 straipsnio 4 dalis); plėšimą (Baudžiamojo kodekso 272 straipsnio 1 dalis); turto prievartavimą (Baudžiamojo kodekso 273 straipsnio 1 ir 2 dalys); sukčiavimą (Baudžiamojo kodekso 274 straipsnio 3 dalis); turto pasisavinimą arba iššvaistymą (Baudžiamojo kodekso 275 straipsnio 3 dalis); turto sunaikinimą ar sužalojimą tyčia (Baudžiamojo kodekso 278 straipsnio 2 dalis); kyšio priėmimą (Baudžiamojo kodekso 282 straipsnio 1 ir 2 dalys); kontrabandą (Baudžiamojo kodekso 312 straipsnio 2 dalis).

### 4a7cf0df8714
Tool says: the reference is older than the law that has this title today.
Details: „232^5 straipsnio 1 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas 232^5
Reference: „232^5 straipsnio 1 dalis“ at 7 str. 1 d.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį

---

## Lietuvos Respublikos finansinių nusikaltimų tyrimo tarnybos įstatymas
Citing article, whole:
23 straipsnis. Netekęs galios teisės aktas
>>> ¶1 Įsigaliojus šiam Įstatymui, netenka galios Lietuvos Respublikos policijos įstatymo 8^(1) straipsnis (Žin., 1991, Nr. 2-22; 2000, Nr. 109-3478; 2001, Nr. 60-2139, Nr. 112-4091).

Cited law (Lietuvos Respublikos policijos įstatymas): there is no heading „8^1 straipsnis“ in the law today.
Straipsnio „8^1 straipsnis“ antraštės puslapyje NĖRA. Gretimi rasti straipsniai: 7, 8, 9 (iš viso antraščių: 30).

### 32c675cf9919
Tool says: the cited place does not exist in the other law.
Details: „8^1 straipsnis“ → Lietuvos Respublikos policijos įstatymas 8^1
Reference: „8^1 straipsnis“ at 23 str. 1 d.
COMPLETE list of the article numbers printed on the official page of the cited law (30), read to the end; 8^1 is not among them: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30
Adopted / register number of the citing law: Lietuvos Respublikos finansinių nusikaltimų tyrimo tarnybos įstatymas

---

## Lietuvos Respublikos sveikatos draudimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
28 straipsnis. Privalomojo sveikatos draudimo taryba
1. Privalomojo sveikatos draudimo taryba yra trišalio atstovavimo pagrindu sudaryta kolegiali patariamoji institucija. Privalomojo sveikatos draudimo tarybą sudaro, jos s […]
2. Privalomojo sveikatos draudimo taryba atlieka šias funkcijas:
1) svarsto perspektyvinius ir einamuosius privalomojo sveikatos draudimo uždavinius;
2) teikia siūlymus sveikatos apsaugos ministrui dėl asmens sveikatos priežiūros paslaugų, apmokamų iš Privalomojo sveikatos draudimo fondo biudžeto, sąrašo;
3) teikia išvadą dėl Privalomojo sveikatos draudimo fondo biudžeto projekto, Privalomojo sveikatos draudimo fondo metinių ataskaitų rinkinio;
4) teikia siūlymus sveikatos apsaugos ministrui dėl privalomąjį sveikatos draudimą reglamentuojančių teisės aktų;
5) teikia siūlymus sveikatos apsaugos ministrui dėl Valstybinės ligonių kasos ir asmens sveikatos priežiūros įstaigų sutarčių, Valstybinės ligonių kasos ir vaistinių ar V […]
6) nagrinėja Valstybinės ligonių kasos finansinę ir ekonominę veiklą;
7) nagrinėja kitus privalomojo sveikatos draudimo klausimus.
3. Privalomojo sveikatos draudimo tarybą sudaro 15 narių. Privalomojo sveikatos draudimo taryba sudaroma taip, kad būtų vienodai ir lygiateisiškai atstovaujama valstybės institucijoms, draudėjų (darbdavių) organizacijoms ir apdraustųjų interesus ginančioms organizacijoms. Į Privalomojo sveikatos draudimo tarybą įeina:
1) penki valstybės institucijų atstovai – po vieną Sveikatos apsaugos ministerijos, Socialinės apsaugos ir darbo ministerijos, Finansų ministerijos, Vyriausybės kanceliarijos ir Valstybinės ligonių kasos atstovą – deleguojami Tarybos nuostatuose nustatyta tvarka;
2) penki draudėjų (darbdavių) atstovai, iš kurių:
a) du darbdavių organizacijų atstovai, kurie deleguojami bendru Lietuvos pramonininkų konfederacijos, Lietuvos darbdavių konfederacijos, Lietuvos verslo konfederacijos, Lietuvos Respublikos žemės ūkio rūmų, asociacijos „Investors’ Forum“, Lietuvos prekybos, pramonės ir amatų rūmų asociacijos sutarimu. Jeigu šių organizacijų bendro sutarimo nėra, kiekviena jų sveikatos apsaugos ministrui teikia po vieną kandidatą į Privalomojo sveikatos draudimo tarybos narius, iš kurių Tarybos nuostatuose nustatyta tvarka atrenkami du darbdavių organizacijų atstovai;
Papunkčio pakeitimai:
b) vienas Lietuvos savivaldybių asociacijos deleguotas atstovas;
c) vienas asmens sveikatos priežiūros įstaigų organizacijų atstovas, kuris deleguojamas bendru Lietuvos gydytojų vadovų sąjungos, Lietuvos ligoninių asociacijos, Lietuvos rajonų ligoninių asociacijos ir Lietuvos privačių sveikatos priežiūros įstaigų asociacijos sutarimu. Jeigu šių organizacijų bendro sutarimo nėra, kiekviena jų sveikatos apsaugos ministrui teikia po vieną kandidatą į Privalomojo sveikatos draudimo tarybos narius, iš kurių Tarybos nuostatuose nustatyta tvarka atrenkamas vienas asmens sveikatos priežiūros įstaigų organizacijų atstovas;
Papunkčio pakeitimai:
d) vienas asmens sveikatos priežiūros įstaigų darbuotojų atstovas, kuris deleguojamas bendru Lietuvos gydytojų sąjungos, Jaunųjų gydytojų asociacijos, Lietuvos slaugos specialistų organizacijos, Lietuvos sveikatos apsaugos darbuotojų profesinės sąjungos sutarimu. Jeigu šių organizacijų bendro sutarimo nėra, kiekviena jų sveikatos apsaugos ministrui teikia po vieną kandidatą į Privalomojo sveikatos draudimo tarybos narius, iš kurių Tarybos nuostatuose nustatyta tvarka atrenkamas vienas asmens sveikatos priežiūros įstaigų darbuotojų atstovas;
3) penki apdraustųjų atstovai, iš kurių:
>>> a) vienas pacientų interesus ginančių organizacijų atstovas, atrenkamas šio straipsnio [[4 dalyje]] nustatyta tvarka;
b) vienas sveiką gyvenseną propaguojančių organizacijų atstovas, atrenkamas šio straipsnio 4 dalyje nustatyta tvarka;
c) vienas vyresnio amžiaus žmonių ir asmenų su negalia interesus ginančių organizacijų atstovas, deleguojamas bendru Vyresnio amžiaus žmonių reikalų tarybos ir Asmens su negalia gerovės tarybos sutarimu. Jeigu šių organizacijų bendro sutarimo nėra, kiekviena jų sveikatos apsaugos ministrui teikia po vieną kandidatą į Privalomojo sveikatos draudimo tarybos narius, iš kurių Tarybos nuostatuose nustatyta tvarka atrenkamas vienas vyresnio amžiaus žmonių ir asmenų su negalia interesus ginančių organizacijų atstovas;
Papunkčio pakeitimai:
d) vienas Lietuvos jaunimo organizacijų tarybos deleguotas atstovas;
e) vienas Lietuvos profesinių sąjungų konfederacijos deleguotas atstovas.
4. Likus ne mažiau kaip 40 dienų iki Privalomojo sveikatos draudimo tarybos kadencijos pabaigos, sveikatos apsaugos ministras kreipiasi į šio straipsnio 3 dalies 1, 2 pun […]
5. Privalomojo sveikatos draudimo taryba sudaroma dvejų metų kadencijai. Privalomojo sveikatos draudimo tarybos nariu asmuo gali būti ne ilgiau kaip dvi kadencijas iš eil […]
6. Privalomojo sveikatos draudimo tarybos darbui vadovauja pirmininkas. Sveikatos apsaugos ministrui patvirtinus Privalomojo sveikatos draudimo tarybos sudėtį, ne vėliau  […]
7. Privalomojo sveikatos draudimo tarybos nariu gali būti tvirtinamas tik nepriekaištingos reputacijos, turintis aukštąjį universitetinį arba jam prilygintą išsilavinimą  […]
8. Privalomojo sveikatos draudimo tarybos nariais negali būti:
1) įstaigų, įmonių ir organizacijų, kurios verčiasi farmacine veikla, išskyrus asmens sveikatos priežiūros įstaigas, kuriose veikia ligoninės vaistinės, ortopedijos įmoni […]
2) asmenys, pagal pareigas susiję tarpusavyje tiesioginio pavaldumo santykiais.
9. Privalomojo sveikatos draudimo taryba gali turėti visuomeninių patarėjų. Jų skaičius, funkcijos, kompetencija ir skyrimo (atrankos) tvarka nustatyta Tarybos nuostatuos […]
10. Privalomojo sveikatos draudimo tarybos nariai ir visuomeniniai patarėjai privalo deklaruoti privačius interesus Lietuvos Respublikos viešųjų ir privačių interesų deri […]
11. Privalomojo sveikatos draudimo tarybos posėdžiai yra teisėti, jeigu juose dalyvauja ne mažiau kaip 1/2 Privalomojo sveikatos draudimo tarybos narių. Privalomojo sveik […]
12. Privalomojo sveikatos draudimo tarybos nario įgaliojimai nutrūksta, kai:
1) pasibaigia Privalomojo sveikatos draudimo tarybos kadencijos laikas ir sveikatos apsaugos ministras patvirtina naują Privalomojo sveikatos draudimo tarybos sudėtį;
2) jis miršta;
3) jis atsistatydina ir sveikatos apsaugos ministras Tarybos nuostatuose nustatyta tvarka išbraukia jį iš Privalomojo sveikatos draudimo tarybos;
4) jį atšaukia deleguojanti institucija ar organizacija ir sveikatos apsaugos ministras Tarybos nuostatuose nustatyta tvarka išbraukia jį iš Privalomojo sveikatos draudim […]
5) teismas pripažįsta jį neveiksniu;
6) jis neatitinka šio straipsnio 7, 8 ir 10 dalyse nustatytų reikalavimų ir sveikatos apsaugos ministras Tarybos nuostatuose nustatyta tvarka išbraukia jį iš Privalomojo  […]
13. Privalomojo sveikatos draudimo tarybos nario įgaliojimams nutrūkus šio straipsnio 12 dalies 2–6 punktuose nurodytais pagrindais, likusiam Privalomojo sveikatos draudi […]
14. Tarybos nuostatuose nustatyta tvarka Privalomojo sveikatos draudimo tarybos nario įgaliojimai stabdomi, jeigu jam įstatymų nustatyta tvarka yra pradėtas ikiteisminis  […]

### 442c053a4573
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 28 str. 3 d. 3 p. siunčia į 28 str. 4 d., o 28 str. 4 d. ( sveikatos draudimo įstatymas) siunčia atgal į 28 str. 3 d. 3 p.
Reference: „4 dalyje“ at 28 str. 3 d. 3 p.
The other provision (28 str. 4 d.): Likus ne mažiau kaip 40 dienų iki Privalomojo sveikatos draudimo tarybos kadencijos pabaigos, sveikatos apsaugos ministras kreipiasi į šio straipsnio 3 dalies 1, 2 punktuose ir 3 punkto c, d, e papunkčiuose nurodytus subjektus dėl naujų narių delegavimo ir viešai paskelbia kvietimą teikti šio straipsnio 3 dalies 3 punkto a ir b papunkčiuose nurodytų organizacijų kandidatus į Privalomojo sveikatos draudimo tarybos narius, iš kurių Tarybos nuostatuose nustatyta tvarka atrenkamas vienas pacientų in
Adopted / register number of the citing law: Lietuvos Respublikos sveikatos draudimo įstatymas

---

## Lietuvos Respublikos įstatymas dėl dalinės amnestijos akto
Citing article, whole:
4 straipsnis. Nuteistieji, kuriems netaikoma amnestija
1. Amnestija pagal šio įstatymo 1 ir 2 straipsnius netaikoma:
1) asmenims, kuriems paskirtas laisvės atėmimas iki gyvos galvos arba mirties bausmė pakeista laisvės atėmimu iki gyvos galvos;
2) asmenims, nuteistiems už genocidą pagal įstatymą „Dėl atsakomybės už Lietuvos gyventojų genocidą“;
3) nusikaltimų, padarytų grupės asmenų, grupės iš anksto susitarusių asmenų bei organizuotos grupės, organizatoriams;
4) asmenims, pripažintiems itin pavojingais recidyvistais;
>>> 5) asmenims, kuriems pagal Baudžiamojo kodekso [[47^1 straipsnį]] bausmės vykdymas yra atidėtas;
>>> 6) asmenims, nuteistiems už itin pavojingus valstybinius nusikaltimus (Baudžiamojo kodekso 62-71 straipsniai), banditizmą (Baudžiamojo kodekso 75 straipsnis), masines riaušes (Baudžiamojo kodekso 78 straipsnis), nelegalų asmenų gabenimą į Lietuvos Respublikos teritoriją, joje arba iš jos ar jų slėpimą sunkinančiomis aplinkybėmis (Baudžiamojo kodekso 82^1 straipsnio 2 dalis), tyčinį nužudymą sunkinančiomis aplinkybėmis (Baudžiamojo kodekso [[105 straipsnis]]), išžaginimą itin sunkinančiomis aplinkybėmis (Baudžiamojo kodekso [[118 straipsnio 4 dalis]]), įkaitų paėmimą (Baudžiamojo kodekso [[131^1 straipsnis]]), itin piktybinį chuliganizmą (Baudžiamojo kodekso [[225 straipsnio 3 dalis]]), nusikalstamą susivienijimą (Baudžiamojo kodekso [[227^1 straipsnis]]), asmens terorizavimą (Baudžiamojo kodekso [[227^2 straipsnis]]), teroro aktą (Baudžiamojo kodekso [[227^3 straipsnis]]), plėšimą (Baudžiamojo kodekso 272 straipsnis), turto prievartavimą (Baudžiamojo kodekso 273 straipsnis), turto pasisavinimą arba iššvaistymą stambiu mastu (Baudžiamojo kodekso 275 straipsnio 3 dalis), kontrabandą stambiu mastu (Baudžiamojo kodekso 312 straipsnio 3 dalis), karo nusikaltimus (Baudžiamojo kodekso 333-344 straipsniai).
2. Amnestija pagal šio įstatymo 3 straipsnį netaikoma asmenims, išvardytiems šio straipsnio 1 dalies 1-5 punktuose, taip pat asmenims, nuteistiems už sunkių nusikaltimų padarymą (nusikaltimų, kurie jų padarymo metu buvo įtraukti į Baudžiamojo kodekso 8^1 straipsnį).

### 281661b6846e
Tool says: the reference is older than the law that has this title today.
Details: „47^1 straipsnį“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „47^1 straipsnį“ at 4 str. 1 d. 5 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl dalinės amnestijos akto

### da5e81902648
Tool says: the reference is older than the law that has this title today.
Details: „105 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „105 straipsnis“ at 4 str. 1 d. 6 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl dalinės amnestijos akto

### e6b986ed4c16
Tool says: the reference is older than the law that has this title today.
Details: „118 straipsnio 4 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „118 straipsnio 4 dalis“ at 4 str. 1 d. 6 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl dalinės amnestijos akto

### ffbec847cc3b
Tool says: the reference is older than the law that has this title today.
Details: „131^1 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „131^1 straipsnis“ at 4 str. 1 d. 6 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl dalinės amnestijos akto

### 1720e07d136a
Tool says: the reference is older than the law that has this title today.
Details: „225 straipsnio 3 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „225 straipsnio 3 dalis“ at 4 str. 1 d. 6 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl dalinės amnestijos akto

### 068355d8a361
Tool says: the reference is older than the law that has this title today.
Details: „227^1 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „227^1 straipsnis“ at 4 str. 1 d. 6 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl dalinės amnestijos akto

### 984fe06ae2c0
Tool says: the reference is older than the law that has this title today.
Details: „227^2 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „227^2 straipsnis“ at 4 str. 1 d. 6 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl dalinės amnestijos akto

### 9b275f545ae1
Tool says: the reference is older than the law that has this title today.
Details: „227^3 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „227^3 straipsnis“ at 4 str. 1 d. 6 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl dalinės amnestijos akto

---

## Lietuvos Respublikos socialinių išmokų perskaičiavimo ir mokėjimo laikinasis įstatymas
Citing article, whole:
11 straipsnis. Nedarbo socialinio draudimo išmokų mokėjimas
1. Lietuvos Respublikos nedarbo socialinio draudimo įstatymo 8 straipsnio 4 dalies nuostatos šio įstatymo galiojimo laikotarpiu netaikomos.
>>> 2. Nedarbo socialinio draudimo išmoka pirmus 3 mėnesius mokama visa, o likusį nedarbo draudimo išmokos mokėjimo laikotarpį, nustatytą Lietuvos Respublikos nedarbo socialinio draudimo įstatymo 7 straipsnio 2 dalyje ir [[14 straipsnio 1, 2 ir 4 dalyse]], mokama pastovi nedarbo draudimo išmokos dalis ir pusė kintamos nedarbo draudimo išmokos dalies. Kiekvienu iš nurodytų laikotarpių mokama nedarbo socialinio draudimo išmoka negali būti didesnė kaip 650 litų.
3. Nedarbo socialinio draudimo išmokos, paskirtos iki šio įstatymo įsigaliojimo dienos, dydis perskaičiuojamas pagal šio įstatymo nuostatas ir toliau mokama perskaičiuoto dydžio išmoka.

Cited law (Lietuvos Respublikos nedarbo socialinio draudimo įstatymas), 14 straipsnis today:
14 straipsnis. Nedarbo draudimo išmokos išmokėjimas mirus asmeniui, turėjusiam teisę ją gauti
¶1 Nedarbo draudimo išmoka, neišmokėta iki turėjusio į ją teisę asmens mirties dienos, išmokama įpėdiniui, pateikusiam paveldėjimo dokumentus.

### 74f8ec0b2514
Tool says: the cited place does not exist in the other law.
Details: „14 straipsnio 1, 2 ir 4 dalyse“ → Lietuvos Respublikos nedarbo socialinio draudimo įstatymas 14 str. 2 d.
Reference: „14 straipsnio 1, 2 ir 4 dalyse“ at 11 str. 2 d.
Adopted / register number of the citing law: Lietuvos Respublikos socialinių išmokų perskaičiavimo ir mokėjimo laikinasis įstatymas

### 87f3344f1a9b
Tool says: the cited place does not exist in the other law.
Details: „14 straipsnio 1, 2 ir 4 dalyse“ → Lietuvos Respublikos nedarbo socialinio draudimo įstatymas 14 str. 4 d.
Reference: „14 straipsnio 1, 2 ir 4 dalyse“ at 11 str. 2 d.
Adopted / register number of the citing law: Lietuvos Respublikos socialinių išmokų perskaičiavimo ir mokėjimo laikinasis įstatymas

---

## Lietuvos Respublikos įstatymas dėl darbuotojų dalyvavimo priimant sprendimus Europos bendrovėse
Citing article, whole:
21 straipsnis. Europos bendrovės darbo tarybos sudėtis ir sudarymas
1. Europos bendrovės darbo tarybos sudėčiai mutatis mutandis taikomos šio įstatymo 10 straipsnio 2 dalies nuostatos.
2. Įsteigus Europos bendrovę, centrinė vadovybė ne vėliau kaip per 30 dienų privalo raštu informuoti darbuotojų atstovus bendrovėse ar padaliniuose, o kai jų nėra, – informuoti darbuotojus darbuotojų kolektyvo susirinkimuose ir (ar) kitomis bendrovėse ar padaliniuose įprastomis informavimo priemonėmis apie:
1) bendrą darbuotojų skaičių Europos bendrovėje, darbuotojų skaičių kiekvienoje jos kontroliuojamojoje bendrovėje ir kiekviename Europos bendrovės padalinyje, taip pat bendrą darbuotojų skaičių kiekvienoje valstybėje narėje;
2) šio įstatymo 31 straipsnio nustatyta tvarka apskaičiuotą vietų skaičių Europos bendrovės darbo taryboje, tenkantį kiekvienos bendrovės ir padalinio darbuotojų skiriamiems (renkamiems) nariams, taip pat jų paskirstymą pagal skirtingas valstybes nares.
3. Jei Europos bendrovės, jos kontroliuojamosios bendrovės buveinė yra Lietuvos Respublikoje arba Lietuvos Respublikoje veikia Europos bendrovės arba jos kontroliuojamosios bendrovės padalinys, Europos bendrovės darbo tarybos narį (narius) iš Lietuvos Respublikos skiria atitinkamai tos bendrovės ar to padalinio darbuotojų atstovai. Jei Lietuvos Respublikoje buveinę turi kelios kontroliuojamosios bendrovės ir (ar) veikia vienas ar keli padaliniai, Europos bendrovės darbo tarybos narys (nariai) skiriamas visų tų bendrovių ir (ar) padalinių darbuotojų atstovų bendru sutarimu.
4. Jei Lietuvos Respublikoje buveinę turinčios Europos bendrovės, jos kontroliuojamosios bendrovės ar Lietuvos Respublikoje veikiančio Europos bendrovės arba jos kontroliuojamosios bendrovės padalinio darbuotojų atstovai per 30 dienų nuo šio straipsnio 2 dalyje numatytos informacijos pateikimo nepaskiria Europos bendrovės darbo tarybos nario (narių), šis narys (nariai) renkamas slaptu balsavimu visuotiniame darbuotojų kolektyvo susirinkime, o jį sušaukti gali bet kuris darbuotojų atstovas. Ta pati tvarka taikoma ir tada, jei toje bendrovėje ar padalinyje nėra darbuotojų atstovų. Šiuo atveju darbuotojų kolektyvo susirinkimą privalo sušaukti bendrovės valdymo ar administravimo organas arba padalinio vadovas.
5. Jei Lietuvos Respublikoje buveinę turi kelios bendrovės, kontroliuojamosios bendrovės ir (ar) joje veikia vienas ar keli susiję padaliniai, ir šių bendrovių ir (ar) padalinių darbuotojų atstovai per 30 dienų nuo šio straipsnio 2 dalyje numatytos informacijos pateikimo nepaskyrė Europos bendrovės darbo tarybos nario (narių) iš Lietuvos Respublikos arba bent vienoje Lietuvos Respublikoje buveinę turinčioje Europos bendrovėje ar bent vienoje Lietuvos Respublikoje buveinę turinčioje kontroliuojamojoje bendrovėje, ar bent viename Lietuvos Respublikoje veikiančiame Europos bendrovės padalinyje ar jos kontroliuojamosios bendrovės padalinyje nėra darbuotojų atstovų, toks narys (nariai) renkamas slaptu balsavimu bendroje bendrovių ir (ar) padalinių darbuotojų delegatų konferencijoje. Joje kiekvienai dešimčiai bendrovės ar padalinio darbuotojų atstovauja vienas delegatas. Konferenciją turi sušaukti atitinkamai tos bendrovės ar to padalinio, kuriame dirba daugiausia darbuotojų, valdymo ar administravimo organas arba padalinio vadovas.
>>> 6. Visuotiniam darbuotojų kolektyvo susirinkimui ir bendrai bendrovių ir (ar) padalinių darbuotojų delegatų konferencijai mutatis mutandis taikomos Lietuvos Respublikos darbo kodekso [[62 straipsnio 5 dalies]] nuostatos.
7. Kito lygmens vadovybė privalo suteikti techninę pagalbą organizuojant visuotinį darbuotojų kolektyvo susirinkimą ar bendrą bendrovių ir (ar) padalinių darbuotojų delegatų konferenciją.
8. Šiame straipsnyje nustatyta tvarka taikoma ir keičiant Europos bendrovės darbo tarybos narius.
9. Kitose valstybėse narėse buveinę turinčių kontroliuojamųjų bendrovių ar jose veikiančių Europos bendrovės padalinių arba jos kontroliuojamųjų bendrovių padalinių darbuotojams atstovaujantys Europos bendrovės darbo tarybos nariai yra skiriami (renkami) pagal tų valstybių narių teisės aktus ir (ar) nusistovėjusią tvarką.
10. Kai Europos bendrovės buveinė yra kitoje valstybėje narėje, skiriant (renkant) darbuotojų atstovus į Europos bendrovės darbo tarybą mutatis mutandis taikomos šio straipsnio 3–10 dalių nuostatos.
11. Jei dėl Europos bendrovės struktūros ir darbuotojų skaičiaus valstybėse narėse ar kontroliuojamosiose bendrovėse, padaliniuose ar kontroliuojamųjų bendrovių padaliniuose pasikeitimų būtina padidinti Europos bendrovės darbo tarybos narių skaičių, Europos bendrovės darbo taryba, atsižvelgdama į centrinės vadovybės nuomonę, sprendžia dėl papildomo Europos bendrovės darbo tarybos nario skyrimo (rinkimo). Priėmusi tokį sprendimą, Europos bendrovės darbo taryba kreipiasi į centrinę vadovybę su prašymu inicijuoti naujo Europos bendrovės darbo tarybos nario (narių) skyrimo (rinkimo) procedūrą pagal šio įstatymo nuostatas.

### 22fa873108fc
Tool says: the reference is older than the law that has this title today.
Details: „62 straipsnio 5 dalies“ → Lietuvos Respublikos darbo kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas darbo kodekso
Reference: „62 straipsnio 5 dalies“ at 21 str. 6 d.
Register: the law that has this title today is in force since 2017-07-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos darbo kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas; būsena – galioja; priimtas 2016-09-14; įsigaliojo 2017-07-01; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/f6d686707e7011e6b969d7ae07280e89). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl darbuotojų dalyvavimo priimant sprendimus Europos bendrovėse

---

## Lietuvos Respublikos baudžiamojo kodekso, patvirtinto 2000 m. rugsėjo 26 d. įstatymu Nr. VIII-1968, Baudžiamojo proceso kodekso, patvirtinto 2002 m. kovo 14 d. 
Citing article, whole:
48 straipsnis. Pasiūlymai Lietuvos Respublikos Vyriausybei, generaliniam prokurorui, Teismų tarybai ir apylinkių teismų pirmininkams
1. Lietuvos Respublikos Vyriausybė ar jos įgaliota institucija iki 2003 m. gegužės 1 d. patvirtina:
1) nusikalstamų veikų, jas padariusių asmenų bei nukentėjusių asmenų centralizuotos apskaitos tvarką;
2) priemonių, sudarysiančių sąlygas teisėsaugos institucijoms ir teismams sklandžiai pradėti taikyti naujojo Baudžiamojo kodekso, naujojo Baudžiamojo proceso kodekso ir Bausmių vykdymo kodekso reikalavimus, planą bei lėšas, būtinas jam įgyvendinti.
2. Lietuvos Respublikos Vyriausybė ar jos įgaliota institucija parengia teisės akto projektą dėl Operatyvinės veiklos įstatymo ir naujojo Baudžiamojo proceso kodekso nuostatų suderinimo.
3. Generalinis prokuroras, suderinęs su Lietuvos Respublikos Vyriausybės įgaliota institucija, iki 2003 m. gegužės 1 d. patvirtina:
1) ikiteisminio tyrimo pradžios registravimo tvarką;
2) proceso dokumentų (blankų) pavyzdžius;
3) proceso dalyvių susipažinimo su bylos medžiaga ikiteisminio tyrimo metu rekomendacijas;
4) kardomosiomis priemonėmis (išskyrus suėmimą) nustatytų sąlygų laikymosi kontrolės tvarkos rekomendacijas;
5) fotografavimo, filmavimo, matavimo, rankų atspaudų, pavyzdžio genetinei daktiloskopijai paėmimo tvarkos rekomendacijas.
>>> 4. Generalinis prokuroras iki 2003 m. gegužės 1 d. patvirtina:
1) anonimiškumo suteikimo liudytojui ar nukentėjusiajam bei šio sprendimo procesinio įforminimo rekomendacijas;
2) ikiteisminio tyrimo nutraukimo pagal naujojo Baudžiamojo proceso kodekso 213 straipsnį (kai yra padarytos kelios skirtingo sunkumo nusikalstamos veikos) rekomendacijas;
3) baigus ikiteisminį tyrimą (naujojo Baudžiamojo proceso kodekso 218 straipsnis) pateikiamos ataskaitos surašymo rekomendacijas;
4) kaltinamojo akto surašymo rekomendacijas;
5) proceso baigimo baudžiamuoju įsakymu rekomendacijas;
6) proceso baigimo pagreitinto proceso tvarka rekomendacijas;
7) naujojo Baudžiamojo proceso kodekso 169 ir 171 straipsnių taikymo rekomendacijas;
8) nusikalstamų veikų tyrimo paskirstymo ikiteisminio tyrimo įstaigoms rekomendacijas;
9) ikiteisminio tyrimo terminų kontrolės tvarką.
5. Teismų taryba iki 2003 m. gegužės 1 d. patvirtina:
1) bylos kopijų ir išrašų darymo tvarkos rekomendacijas;
2) nukentėjusiųjų ir civilinių ieškovų informavimo apie procesą per spaudą tvarkos rekomendacijas;
3) kitas Teismų tarybos numatytas rekomendacijas.
6. Apylinkių teismų pirmininkai, suderinę su apygardų teismų pirmininkais, iki naujojo Baudžiamojo proceso kodekso įsigaliojimo paskiria teisėjus, kurie atliks ikiteisminio tyrimo teisėjo funkcijas (ikiteisminio tyrimo teisėjams nedraudžiama atlikti ir kitas apylinkės teismo teisėjo funkcijas), bei imasi priemonių, kad ikiteisminio tyrimo teisėjų funkcijos būtų atliekamos ir ne darbo dienomis.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS VALDAS ADAMKUS
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos baudžiamojo kodekso, patvirtinto 2000 m. rugsėjo 26 d. įstatymu Nr. VIII-1968, Baudžiamojo proceso kodekso, patvirtinto 2002 m. kovo 14 d. įstatymu Nr. IX-785, ir Bausmių vykdymo kodekso, patvirtinto 2002 m. birželio 27 d. įstatymu Nr. IX-994, įsigaliojimo ir įgyvendinimo tvarkos įstatymo 13 ir 36 straipsnių pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos baudžiamojo kodekso, patvirtinto 2000 m. rugsėjo 26 d. įstatymu Nr. VIII-1968, Baudžiamojo proceso kodekso, patvirtinto 2002 m. kovo 14 d. įstatymu Nr. IX-785, ir Bausmių vykdymo kodekso, patvirtinto 2002 m. birželio 27 d. įstatymu Nr. IX-994, įsigaliojimo ir įgyvendinimo tvarkos įstatymo 4, 5, 10 straipsnių pakeitimo, Įstatymo papildymo 10-1 straipsniu bei 14 ir 45 straipsnių pripažinimo netekusiais galios įstatymas

### 68d6cbf89114
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos generalinis prokuroras“, kuri paskutinį teisės aktą registre priėmė 2013-11-13
Register: „Lietuvos Respublikos generalinis prokuroras“ adopted 82 acts, the first 1999-12-29, the last 2013-11-13.
Adopted / register number of the citing law: Lietuvos Respublikos baudžiamojo kodekso, patvirtinto 2000 m. rugsėjo 26 d. įstatymu Nr. VIII-1968, Baudžiamojo proceso kodekso, patvirtinto 2002 m. kovo 14 d. įstatymu Nr. IX-785, ir Bausmių vykdymo 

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

## Lietuvos Respublikos įstatymas dėl amnestijos akto
Citing article, whole:
3 straipsnis. Paskirtos laisvės atėmimo bausmės sumažinimas asmenims, nuteistiems už nusikaltimų padarymą tyčia, taip pat asmenims, nuteistiems už kai kurių nusikaltimų padarymą dėl neatsargumo
1. Paskirta bausmė sumažinama vienu trečdaliu, bet ne daugiau kaip 2 metais asmenims, nuteistiems:
1) laisvės atėmimu už tyčinius nusikaltimus (išskyrus šio straipsnio 3 dalies 2 punkte numatytus nusikaltimus) iki 7 metų imtinai;
2) laisvės atėmimu daugiau nei 5 metams už nusikaltimų padarymą dėl neatsargumo.
2. Paskirta bausmė sumažinama vienu penktadaliu, bet ne daugiau kaip:
1) pusantrų metų asmenims, nuteistiems laisvės atėmimu už tyčinius nusikaltimus (išskyrus šio straipsnio 3 dalies 2 punkte nurodytus nusikaltimus) nuo 7 metų iki 15 metų imtinai;
2) vieneriais metais asmenims, nuteistiems laisvės atėmimu už nusikaltimus, nurodytus šio straipsnio 3 dalies 2 punkte;
3) vieneriais metais nepilnamečiams, nuteistiems laisvės atėmimu už nusikaltimus, nurodytus šio įstatymo 4 straipsnio 5 punkte.
3. Šio straipsnio 1 ir 2 dalyse numatytas bausmės sumažinimas gali būti netaikomas itin pavojingiems recidyvistams, taip pat, jei taip nusprendžia Amnestijos komisija, asmenims, atliekantiems laisvės atėmimo bausmę:
>>> 1) už piktnaudžiavimą oficialiais įgaliojimais (Baudžiamojo kodekso 74^2 straipsnis); susisiekimo kelių ir transporto priemonių sugadinimą (Baudžiamojo kodekso 85 straipsnis); tyčinį nužudymą (Baudžiamojo kodekso 104 straipsnis); motinos tyčinį nužudymą savo naujagimio (Baudžiamojo kodekso 106 straipsnis); tyčinį sunkų kūno sužalojimą, užkrėtimą liga ar kitokį susargdinimą (Baudžiamojo kodekso 111 straipsnis); išžaginimą (Baudžiamojo kodekso 118 straipsnio 1 ir 2 dalys); chuliganizmą (Baudžiamojo kodekso 225 straipsnio 2 ir 3 dalys); neteisėtą psichotropinių ar narkotinių medžiagų gaminimą, įsigijimą, laikymą, gabenimą, siuntimą, pardavimą ar kitokį platinimą (Baudžiamojo kodekso 232^1 straipsnio 2 dalis); neteisėtą šaunamojo ginklo, šaudmenų, sprogmenų ir sprogstamųjų medžiagų nešiojimą, laikymą, įsigijimą, gaminimą ir realizavimą (Baudžiamojo kodekso 234 straipsnio 2 dalis); transporto priemones vairuojančių asmenų pažeidimą eismo saugumo ar transporto priemonių eksploatavimo taisyklių (Baudžiamojo kodekso 246 straipsnio 4 ir 5 dalys); vagystę (Baudžiamojo kodekso [[271 straipsnio 2, 3 ir 4 dalys]]); plėšimą (Baudžiamojo kodekso [[272 straipsnio 1 dalis]]); turto prievartavimą (Baudžiamojo kodekso [[273 straipsnio 1 dalis]]); sukčiavimą (Baudžiamojo kodekso [[274 straipsnio 1 dalis]]); tarnybos įgaliojimų viršijimą (Baudžiamojo kodekso [[287 straipsnis]]); poveikį liudytojui, nukentėjusiajam, ekspertui, specialistui, revizoriui ar vertėjui (Baudžiamojo kodekso [[297 straipsnis]]); kišimąsi į kvotėjo, tardytojo, prokuroro, teisėjo ar teismo antstolio veiklą (Baudžiamojo kodekso [[298 straipsnio 3 dalis]]); kontrabandą (Baudžiamojo kodekso [[312 straipsnio 1 ir 2 dalys]]); pinigų plovimą (Baudžiamojo kodekso 326 straipsnis); netikrų pinigų ar vertybinių popierių pagaminimą, laikymą arba paleidimą apyvarton (Baudžiamojo kodekso 327 straipsnis); operacijų su pinigais ar vertybiniais popieriais norminių aktų pažeidimą (Baudžiamojo kodekso 329 straipsnis);
2) už neteisėtą užsieniečių gabenimą per Lietuvos Respublikos valstybės sieną arba neteisėtai valstybės sieną perėjusių užsieniečių gabenimą Lietuvos Respublikos teritorijoje (Baudžiamojo kodekso 82^1 straipsnio 2 dalis); išžaginimą (Baudžiamojo kodekso 118 straipsnio 3 dalis); įkaitų paėmimą (Baudžiamojo kodekso 131^1 straipsnio 1 dalis); prekybą žmonėmis (Baudžiamojo kodekso 131^3 straipsnio 1 dalis); nusikalstamą susivienijimą (Baudžiamojo kodekso 227^1 straipsnio 1 dalis); žmogaus terorizavimą (Baudžiamojo kodekso 227^2 straipsnis); teroro aktą (Baudžiamojo kodekso 227^3 straipsnio 1 ir 2 dalys); neteisėtą psichotropinių ar narkotinių medžiagų gaminimą, įsigijimą, laikymą, gabenimą, siuntimą, pardavimą ar kitokį platinimą (Baudžiamojo kodekso 232^1 straipsnio 3 dalis); psichotropinių ar narkotinių medžiagų grobimą (Baudžiamojo kodekso 232^2 straipsnio 1 ir 2 dalys); šaunamojo ginklo, šaudmenų, sprogmenų ar sprogstamųjų medžiagų grobimą (Baudžiamojo kodekso 234^1 straipsnis); orlaivio nuvarymą (Baudžiamojo kodekso 249^2 straipsnio 1 dalis); plėšimą (Baudžiamojo kodekso 272 straipsnio 2 dalis); turto prievartavimą (Baudžiamojo kodekso 273 straipsnio 2 dalis); sukčiavimą (Baudžiamojo kodekso 274 straipsnio 2 dalis); turto pasisavinimą arba iššvaistymą (Baudžiamojo kodekso 275 straipsnio 3 dalis); turto sunaikinimą ar sužalojimą tyčia (Baudžiamojo kodekso 278 straipsnio 2 dalis); kyšio priėmimą (Baudžiamojo kodekso 282 straipsnio 1 dalis).

### 342d34e31d5e
Tool says: the reference is older than the law that has this title today.
Details: „271 straipsnio 2, 3 ir 4 dalys“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „271 straipsnio 2, 3 ir 4 dalys“ at 3 str. 3 d. 1 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### c34cfa5a35ed
Tool says: the reference is older than the law that has this title today.
Details: „272 straipsnio 1 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „272 straipsnio 1 dalis“ at 3 str. 3 d. 1 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### 32b25f77cfed
Tool says: the reference is older than the law that has this title today.
Details: „273 straipsnio 1 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „273 straipsnio 1 dalis“ at 3 str. 3 d. 1 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### 5e3c9dd51c5d
Tool says: the reference is older than the law that has this title today.
Details: „274 straipsnio 1 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „274 straipsnio 1 dalis“ at 3 str. 3 d. 1 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### 947e174fb061
Tool says: the reference is older than the law that has this title today.
Details: „287 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „287 straipsnis“ at 3 str. 3 d. 1 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### 2f08971211e5
Tool says: the reference is older than the law that has this title today.
Details: „297 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „297 straipsnis“ at 3 str. 3 d. 1 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### 7dd13d1a0407
Tool says: the reference is older than the law that has this title today.
Details: „298 straipsnio 3 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „298 straipsnio 3 dalis“ at 3 str. 3 d. 1 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### 4714b3d5296c
Tool says: the reference is older than the law that has this title today.
Details: „312 straipsnio 1 ir 2 dalys“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „312 straipsnio 1 ir 2 dalys“ at 3 str. 3 d. 1 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

---

## Lietuvos Respublikos alternatyviųjų degalų įstatymas
Citing article, long: the part in question whole, the rest shortened:
15 straipsnis. Viešiesiems pirkimams keliami reikalavimai
>>> 1. Perkančiosios organizacijos, kaip jos apibrėžtos Lietuvos Respublikos viešųjų pirkimų įstatyme, ir perkantieji subjektai, kaip jie apibrėžti Lietuvos Respublikos pirkimų, atliekamų vandentvarkos, energetikos, transporto ar pašto paslaugų srities perkančiųjų subjektų, įstatyme, atlikdami viešuosius pirkimus, privalo laikytis šiame straipsnyje numatytų reikalavimų, kai:
1) įsigyja kelių transporto priemones ar sudaro lizingo, nuomos arba išperkamosios nuomos sutartis dėl kelių transporto priemonių naudojimo;
2) pagal viešųjų paslaugų sutartis įsigyja keleivių vežimo kelių transportu paslaugas, numatytas Europos Parlamento ir Tarybos reglamente (EB) Nr. 1370/2007 dėl keleivinio geležinkelių ir kelių transporto viešųjų paslaugų ir panaikinančiame Tarybos reglamentus (EEB) Nr. 1191/69 ir (EEB) Nr. 1107/70;
3) pagal paslaugų sutartis įsigyja kelių transporto priemonėmis atliekamas viešojo kelių transporto, specialiojo keleivinio kelių transporto, nereguliaraus keleivinio transporto, atliekų rinkimo, pašto siuntų vežimo keliais, siuntinių vežimo, pašto pristatymo ir siuntinių pristatymo paslaugas, kaip jos suprantamos Vyriausybės ar jos įgaliotos institucijos tvirtinamame Energijos vartojimo efektyvumo ir aplinkos apsaugos reikalavimų, taikomų įsigyjant kelių transporto priemones, nustatymo ir atvejų, kada juos privaloma taikyti, tvarkos apraše.
2. Perkančioji organizacija ar perkantysis subjektas taip pat privalo įvertinti kelių transporto priemonės eksploatacinio laikotarpio poveikį energetikai ir aplinkai ir l […]
3. Šio straipsnio 1 dalyje nustatytais atvejais laikotarpiu nuo 2021 m. rugpjūčio 2 d. iki 2025 m. gruodžio 31 d. perkančiosios organizacijos ar perkančiojo subjekto per  […]
1) netaršių M1, M2 arba N1 kategorijos transporto priemonių skaičius, palyginti su bendru perkančiosios organizacijos ar perkančiojo subjekto atliekamuose viešuosiuose pi […]
2) netaršių N2 ir N3 kategorijų kelių transporto priemonių skaičius, palyginti su bendru perkančiosios organizacijos ar perkančiojo subjekto atliekamuose viešuosiuose pir […]
3) netaršių M3 kategorijos kelių transporto priemonių skaičius, palyginti su bendru perkančiosios organizacijos ar perkančiojo subjekto atliekamuose viešuosiuose pirkimuo […]
4. Šio straipsnio 1 dalyje nustatytais atvejais laikotarpiu nuo 2026 m. sausio 1 d. iki 2030 m. gruodžio 31 d. perkančiosios organizacijos ar perkančiojo subjekto per kal […]
1) netaršių M1, M2 arba N1 kategorijos kelių transporto priemonių skaičius, palyginti su bendru perkančiosios organizacijos ar perkančiojo subjekto atliekamuose viešuosiu […]
2) netaršių N2 ir N3 kategorijų kelių transporto priemonių skaičius, palyginti su bendru perkančiosios organizacijos ar perkančiojo subjekto atliekamuose viešuosiuose pir […]
3) netaršių M3 kategorijos kelių transporto priemonių skaičius, palyginti su bendru perkančiosios organizacijos ar perkančiojo subjekto atliekamuose viešuosiuose pirkimuo […]
5. Kai atliekami netaršių M3 kategorijos kelių transporto priemonių viešieji pirkimai, perkančioji organizacija ar perkantysis subjektas turi užtikrinti, kad ne mažiau ka […]
6. Jeigu nauji kelių transporto priemonių ar jomis teikiamų paslaugų viešųjų pirkimų reikalavimai laikotarpiui po 2030 m. sausio 1 d. nenustatomi, toliau taikomi šio stra […]
7. Šiame straipsnyje nustatyti reikalavimai netaikomi:
1) žemės ir miškų ūkio transporto priemonėms, kaip jos apibrėžtos 2013 m. vasario 5 d. Europos Parlamento ir Tarybos reglamente (ES) Nr. 167/2013 dėl žemės ir miškų ūkio  […]
2) dviratėms arba triratėms transporto priemonėms ir keturratėms transporto priemonėms, kaip jos apibrėžtos 2013 m. sausio 15 d. Europos Parlamento ir Tarybos reglamente  […]
3) savaeigėms transporto priemonėms, kurios suprojektuotos ir sukonstruotos tam tikram darbui atlikti ir dėl jų gamybos charakteristikų netinkančioms keleiviams arba prek […]
4) transporto priemonėms, suprojektuotoms ir sukonstruotoms ar pritaikytoms tik ginkluotųjų tarnybų reikmėms;
5) transporto priemonėms, naudojamoms žvalgybos ir kontržvalgybos, kaip tai suprantama pagal Lietuvos Respublikos žvalgybos įstatymą, taip pat kriminalinės žvalgybos, kai […]
6) transporto priemonėms, specialiai suprojektuotoms ir pagamintoms naudoti statybos aikštelėse ar karjeruose, uostų ar oro uostų teritorijose ar patalpose;
7) transporto priemonėms, suprojektuotoms ir pagamintoms naudoti civilinei saugai, gaisrinei saugai ir viešajai tvarkai užtikrinti;
8) šarvuotoms transporto priemonėms, skirtoms vežamiems asmenims ar kroviniams apsaugoti;
9) greitosios medicinos pagalbos automobiliams, skirtiems ligoniams ar sužeistiesiems vežti, su tam pritaikyta specialia įranga;
10) transporto priemonėms, skirtoms žmonių palaikams vežti, su tam specialiai pritaikyta įranga;
11) transporto priemonėms, pritaikytoms asmenų su negalia vežimėliams vežti ir sukonstruotoms arba specialiai pertvarkytoms taip, kad jose tilptų vienas ar daugiau asmenų […]
12) vikšrinėms transporto priemonėms;
13) M3 kategorijos transporto priemonėms, išskyrus M3 kategorijų transporto priemones, kuriose be vairuotojo telpa daugiau kaip 22 keleiviai ir kuriose įrengtos keleiviam […]
14) transporto priemonėms su rankine pavarų dėže, skirtoms praktiniams transporto priemonės vairavimo įgūdžiams ir gebėjimams patikrinti;
15) transporto priemonių ar jomis teikiamų paslaugų viešųjų pirkimų atvejais, nustatytais šio straipsnio 1 dalyje, kai sudaromos žodinės pirkimo sutartys;
16) transporto priemonių ar jomis teikiamų paslaugų viešųjų pirkimų atvejais, nustatytais šio straipsnio 1 dalyje, kai atlikus planuojamo viešojo pirkimo rinkos konsultac […]
8. Viešųjų pirkimų tarnyba renka, kaupia ir tvarko duomenis, susijusius su šio straipsnio 3, 4 ir 5 dalyse nustatytais viešiesiems pirkimams keliamais reikalavimais, atsi […]
9. Šio straipsnio nuostatos taikomos ir savivaldybių institucijoms Lietuvos Respublikos vietos savivaldos įstatymo nustatyta tvarka administruojant ir užtikrinant viešųjų […]
KETVIRTASIS SKIRSNIS
ĮPAREIGOJIMAI DEGALŲ TIEKĖJAMS IR JŲ KONTROLĖ

### 29665e0e7961
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „Perkančiosios organizacijos“ apibrėžiama pagal  viešųjų pirkimų įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta
A possible definition in the cited law: ['heading', '16 str.']
Every line of the cited law that uses the term in a defining sentence: 3. Centrinė perkančioji organizacija – perkančioji organizacija, kuri vykdo centralizuotų viešųjų pirkimų veiklą ir gali vykdyti pagalbinę viešųjų pirkimų veiklą. | 5. Centrinių valstybinio administravimo subjektų sistemai nepriklausanti perkančioji organizacija (toliau – ne centrinės valdžios perkančioji organizacija) – perkančioji organizacija, neįrašyta į Lietuvos Respublikos Vyriausybės įgaliotos institucijos patvirtintą centrinių valstybinio administravimo subjektų sistemai priklausančių perkančiųjų organizacijų sąrašą. | 6. Centrinių valstybinio administravimo subjektų sistemai priklausanti perkančioji organizacija (toliau – centrinės valdžios institucija) – perkančioji organizacija, įrašyta į Lietuvos Respublikos Vyriausybės įgaliotos institucijos patvirtintą centrinių valstybinio administravimo subjektų sistemai priklausančių perkančiųjų organizacijų sąrašą. | 15. Konfidencialumo pasižadėjimas – viešojo pirkimo komisijos nario, eksperto ar kito asmens rašytinis pasižadėjimas neteikti tretiesiems asmenims informacijos, kurios atskleidimas prieštarautų šio įstatymo reikalavimams, visuomenės interesams ar pažeistų teisėtus viešuosiuose pirkimuose dalyvaujančių tiekėjų ir (arba) perkančiosios organizacijos interesus. | 20. Netinkama viešojo pirkimo paraiška – viešojo pirkimo paraiška, kurią pateikęs viešojo pirkimo kandidatas atitinka perkančiosios organizacijos viešojo pirkimo dokumentuose nustatytą tiekėjo pašalinimo pagrindą arba neatitinka minėtuose dokumentuose nustatytų kvalifikacijos reikalavimų, kokybės vadybos sistemos ir (arba) aplinkos apsaugos vadybos sistemos standartų. | 21. Netinkamas viešojo pirkimo pasiūlymas – viešojo pirkimo pasiūlymas, kuris neatitinka viešojo pirkimo objekto ir be esminių pakeitimų negalėtų patenkinti pirkimo dokumentuose nustatytų viešojo pirkimo objektui keliamų perkančiosios organizacijos poreikių ir reikalavimų.
Adopted / register number of the citing law: Lietuvos Respublikos alternatyviųjų degalų įstatymas

---

## Lietuvos Respublikos baudžiamojo kodekso, patvirtinto 2000 m. rugsėjo 26 d. įstatymu Nr. VIII-1968, Baudžiamojo proceso kodekso, patvirtinto 2002 m. kovo 14 d. 
Citing article, whole:
11 straipsnis. Bausmės vykdymo atidėjimo taikymas
>>> ¶1 Asmenims, kuriems pataisos darbų be laisvės atėmimo arba laisvės atėmimo bausmės vykdymas atidėtas pagal senojo Baudžiamojo kodekso [[47^1 straipsnį]], nustatyti įpareigojimai po naujojo Baudžiamojo kodekso įsigaliojimo vykdomi iki bausmės vykdymo atidėjimo termino pabaigos. Galutinį sprendimą pasibaigus bausmės vykdymo atidėjimo terminui teismas priima vadovaudamasis naujojo Baudžiamojo kodekso 75 straipsnio 4 dalimi.

### 9794c5902c69
Tool says: the reference is older than the law that has this title today.
Details: „47^1 straipsnį“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas 47^1
Reference: „47^1 straipsnį“ at 11 str. 1 d.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos baudžiamojo kodekso, patvirtinto 2000 m. rugsėjo 26 d. įstatymu Nr. VIII-1968, Baudžiamojo proceso kodekso, patvirtinto 2002 m. kovo 14 d. įstatymu Nr. IX-785, ir Bausmių vykdymo 

---

## Lietuvos Respublikos transporto priemonių valdytojų civilinės atsakomybės privalomojo draudimo įstatymas
Citing article, whole:
11 straipsnis. Transporto priemonių valdytojų civilinės atsakomybės privalomojo draudimo sumos ir draudimo įmokos
1. Transporto priemonių valdytojų civilinės atsakomybės privalomojo draudimo suma dėl vieno eismo įvykio Lietuvos Respublikoje, neatsižvelgiant į tai, kiek yra nukentėjusių trečiųjų asmenų, yra 6 450 000 eurų dėl žalos asmeniui (įskaitant neturtinę žalą) ir 1 300 000 eurų dėl žalos turtui.
2. Vienu eismo įvykiu laikomas įvykis, įvykęs dėl tos pačios priežasties, neatsižvelgiant į tai, kad dėl tokio eismo įvykio gali būti pareikštos kelių nukentėjusių trečiųjų asmenų pretenzijos dėl padarytos žalos.
3. Už žalą, padarytą kitoje Europos Sąjungos valstybėje narėje, draudikas moka išmoką pagal tos valstybės teisės aktuose nustatytas transporto priemonių valdytojų civilinės atsakomybės privalomojo draudimo sumas arba pagal šio straipsnio 1 dalyje nurodytas draudimo sumas, jeigu šios draudimo sumos yra didesnės.
4. Draudimo įmokų dydžius nustato draudikas. Draudikas, apskaičiuodamas draudimo įmokos dydį, neturi atsižvelgti į draudėjo pilietybę ar ankstesnę gyvenamąją vietą kitoje Europos Sąjungos valstybėje narėje. Kitoje Europos Sąjungos valstybėje narėje išduota pažyma apie su draudėjo transporto priemone susijusius žalos atlyginimo atvejus ar jų nebuvimą laikoma lygiaverte Lietuvos Respublikoje išduotai pažymai. Draudikas savo interneto svetainėje skelbia politikos, susijusios su pažymų apie su draudėjo transporto priemone susijusius žalos atlyginimo atvejus ar jų nebuvimą panaudojimu apskaičiuojant draudimo įmokų dydžius, įgyvendinimo ataskaitą. Draudimo priežiūros institucija tikrina, kaip draudikai laikosi pareigos interneto svetainėje skelbti politikos, susijusios su pažymų apie su draudėjo transporto priemone susijusius žalos atlyginimo atvejus ar jų nebuvimą panaudojimu apskaičiuojant draudimo įmokų dydžius, įgyvendinimo ataskaitą.
5. Jeigu draudėjas nustatytu laiku nesumokėjo draudimo įmokos, draudikas turi teisę reikalauti iš draudėjo mokėti už kiekvieną pavėluotą dieną 0,04 procento delspinigius nuo nesumokėtos sumos, jei draudimo sutartyje nenustatyta kitaip.
6. Draudikas negali atsisakyti mokėti išmokos, jeigu draudžiamasis įvykis įvyko per laikotarpį, už kurį draudėjas draudimo sutartyje nustatytu laiku nesumokėjo draudimo įmokos, ar per laikotarpį, kai draudėjas buvo atleistas nuo draudimo įmokos mokėjimo.
7. Jeigu draudėjas draudimo sutartyje nustatytu laiku nesumokėjo draudimo įmokos už teikiamą pagal draudimo sutartį draudimo apsaugą ir per tą laikotarpį pagal šią draudimo sutartį apdrausta transporto priemone buvo padaryta žala, draudikas, išmokėjęs išmoką, turi teisę reikalauti iš draudėjo grąžinti dėl padarytos žalos draudiko išmokėtas sumas. Tuo atveju, kai žala buvo padaryta, kai draudėjas buvo atleistas nuo draudimo įmokos mokėjimo pagal šio įstatymo 9 straipsnio 3 dalį ir per tą laikotarpį transporto priemone buvo padaryta žala, draudikas, išmokėjęs išmoką, turi teisę reikalauti iš draudėjo grąžinti dėl padarytos žalos draudiko išmokėtas sumas. Tuo atveju, kai žala buvo padaryta naujam transporto priemonės savininkui nesudarius naujos draudimo sutarties, kaip to reikalaujama pagal šio įstatymo 8 straipsnio 1 dalį, draudikas, išmokėjęs išmoką, turi teisę reikalauti iš naujo transporto priemonės savininko grąžinti dėl padarytos žalos draudiko išmokėtas sumas.
8. Draudikas neturi teisės draudimo sutartyje nustatyti sumos, kuria įvykus draudžiamajam įvykiui būtų sumažinama mokama išmoka.
III SKYRIUS
ŽALOS NUSTATYMO IR IŠMOKOS MOKĖJIMO TVARKA

### e4fa0f4e2d1b
Tool says: the text of the article changed but the notes name no amending act for it.
Details: 11 str. tekstas redakcijoje nuo 2018-11-01 skiriasi nuo ankstesnės (2017-11-29), bet pastabose nenurodytas joks naujas keičiantis aktas
Edition from 2017-11-29: ir 1 000 000 eurų dėl žalos turtui; 2. Vienu eismo įvykiu laikomas įvykis, įvykęs dėl
Edition from 2018-11-01: ir 1 000 000 eurų dėl žalos turtui; 4) nuo 2018 m. lapkričio 1 d. – 5 000 000 eurų dėl žalos asmeniui (įskaitant ir neturtinę žalą) ir 1 000 000 eurų dėl žalos turtui. 2. Vienu eismo įvykiu laikomas įvykis, įvykęs dėl
Adopted / register number of the citing law: Lietuvos Respublikos transporto priemonių valdytojų civilinės atsakomybės privalomojo draudimo įstatymas

---

## Lietuvos Respublikos mokėjimo įstaigų įstatymas
Citing article, long: the part in question whole, the rest shortened:
7 straipsnis. Mokėjimo įstaigos ribotos veiklos licencija
>>> 1. Mokėjimo įstaigos ribotos veiklos licencija galioja tik Lietuvos Respublikoje ir nesuteikia teisės šio įstatymo 11 straipsnyje nustatytomis sąlygomis kitose valstybėse narėse teikti mokėjimo paslaugų. Mokėjimo įstaiga, kuriai išduota ribotos veiklos licencija, turi teisę teikti Mokėjimų įstatymo 5 straipsnio 1–6 punktuose nurodytas mokėjimo paslaugas, kurios nustatytos priežiūros institucijos išduotoje licencijoje. Mokėjimo įstaigos, kuriai išduota mokėjimo įstaigos ribotos veiklos licencija, įskaitant tarpininkus, už kuriuos ji prisiima visą atsakomybę, per pastaruosius 12 mėnesių įvykdytų (jeigu veikla nevykdoma, – planuojamų verslo plane) mokėjimo operacijų sumos vidurkis neturi viršyti 3 000 000 eurų per mėnesį, išskyrus šio straipsnio [[4 dalyje]] nustatytą atvejį. Mokėjimo įstaigai, kuriai išduota mokėjimo įstaigos ribotos veiklos licencija, netaikomos šio įstatymo 10, 14 ir 16 straipsnių nuostatos.
2. Steigiamas ar veikiantis juridinis asmuo (toliau šiame straipsnyje – juridinis asmuo), norėdamas gauti mokėjimo įstaigos ribotos veiklos licenciją, turi priežiūros ins […]
1) įstatus (įstatų projektą);
2) verslo planą, kuriame nurodoma numatoma teikti mokėjimo paslaugų rūšis (rūšys) ir pateikiamas pirmųjų finansinių metų biudžeto projektas, kuriuo įrodoma, kad mokėjimo  […]
3) dokumentus, kuriais įrodoma, kad mokėjimo įstaigos, įskaitant tarpininkus, už kuriuos ji prisiima visą atsakomybę, per pastaruosius 12 mėnesių įvykdytų (jeigu veikla d […]
4) priemonių, kurių pagal šio įstatymo 17 straipsnyje nustatytus reikalavimus imtasi (bus imamasi) siekiant apsaugoti mokėjimo paslaugų vartotojų lėšas, aprašymą;
5) vidaus kontrolės procedūrų, kurios įdiegtos (bus įdiegtos), siekiant įvykdyti pareigas, susijusias su pinigų plovimo ir teroristų finansavimo prevencija pagal Pinigų p […]
6) organizacinės struktūros, įskaitant numatomus filialus, tarpininkus ar kitus asmenis, kuriems bus perduodamas veiklos funkcijų vykdymas, aprašymą, taip pat įsipareigoj […]
7) vadovų tapatybės duomenis (asmens vardą, pavardę, asmens kodą (jeigu asmens kodo neturi, – gimimo datą ir vietą) ir dokumentus, kuriais patvirtinama, kad jie atitinka  […]
8) filialo vadovo (vadovų) tapatybės duomenis (asmens vardą, pavardę, asmens kodą (jeigu asmens kodo neturi, – gimimo datą ir vietą);
9) buveinės adresą.
3. Mokėjimo įstaigos ribotos veiklos licencija išduodama prašymą išduoti mokėjimo įstaigos ribotos veiklos licenciją pateikusiam juridiniam asmeniui (toliau šiame straips […]
4. Paaiškėjus, kad mokėjimo įstaiga, kuriai išduota mokėjimo įstaigos ribotos veiklos licencija, nebeatitinka šio straipsnio 1 dalyje nustatytų reikalavimų, ji privalo pe […]
5. Priežiūros institucija turi teisę atlikti prašymą pateikusio juridinio asmens pasirengimo teikti mokėjimo paslaugas patikrinimą vietoje. Pasirengimo teikti mokėjimo pa […]
6. Priežiūros institucija privalo išnagrinėti pateiktus dokumentus, duomenis ir (arba) informaciją, priimti sprendimą dėl mokėjimo įstaigos ribotos veiklos licencijos išd […]
7. Priežiūros institucija motyvuotai atsisako išduoti mokėjimo įstaigos ribotos veiklos licenciją, jeigu:
1) kartu su prašymu pateikti dokumentai, duomenys ir (arba) informacija neatitinka šio įstatymo nustatytų reikalavimų ir jų taikymo tvarką reglamentuojančių priežiūros in […]
2) prašymą pateikęs juridinis asmuo neturi buveinės Lietuvos Respublikoje, jo teisinė forma, vadovai neatitinka šio įstatymo nustatytų reikalavimų ir jų taikymo tvarką re […]
3) prašymą pateikęs juridinis asmuo neatitinka šio straipsnio 1 ar 3 dalyje nustatytų reikalavimų.
8. Kai prašymą pateikęs juridinis asmuo ketina teikti Mokėjimų įstatymo 5 straipsnio 1–6 punktuose nurodytas mokėjimo paslaugas ir tuo pačiu metu ketina vykdyti ar vykdo  […]
9. Mokėjimo įstaigos ribotos veiklos licenciją turinti mokėjimo įstaiga, ketinanti teikti Mokėjimų įstatymo 5 straipsnio 1–6 punktuose nurodytas mokėjimo paslaugas, kurio […]
10. Mokėjimo įstaigos ribotos veiklos licenciją turinti mokėjimo įstaiga visą savo veiklos laikotarpį turi atitikti šiame straipsnyje nustatytus mokėjimo įstaigos ribotos […]
11. Detalią prašymo išduoti šiame straipsnyje nustatytą licenciją pateikimo, nagrinėjimo tvarką ir detalius šio straipsnio 2 dalyje nurodytų pateikiamų dokumentų turinio  […]

### 22e428728ceb
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 7 str. 1 d. siunčia į 7 str. 4 d., o 7 str. 4 d. ( mokėjimo įstaigų įstatymas) siunčia atgal į 7 str. 1 d.
Reference: „4 dalyje“ at 7 str. 1 d.
The other provision (7 str. 4 d.): Paaiškėjus, kad mokėjimo įstaiga, kuriai išduota mokėjimo įstaigos ribotos veiklos licencija, nebeatitinka šio straipsnio 1 dalyje nustatytų reikalavimų, ji privalo per 30 dienų kreiptis į priežiūros instituciją dėl mokėjimo įstaigos licencijos išdavimo šio įstatymo 5 straipsnyje nustatyta tvarka.
Adopted / register number of the citing law: Lietuvos Respublikos mokėjimo įstaigų įstatymas

---

## Lietuvos Respublikos privalomojo turto ir verslo vertinimo įstatymas
Citing article, whole:
12 straipsnis. Įstatymo įsigaliojimas, įgyvendinimas ir taikymas
1. Šis įstatymas, išskyrus šio straipsnio 2 dalį, įsigalioja 2026 m. gegužės 1 d.
2. Lietuvos Respublikos Vyriausybė ir Tarnyba iki 2026 m. sausio 31 d. priima šio įstatymo įgyvendinamuosius teisės aktus.
3. Tarnyba nuo šio įstatymo įsigaliojimo dienos per vieną mėnesį perduoda Vertintojų rūmams vertintojų asistentų, vertintojų, vertintojų ekspertų, išlaikiusių nekilnojamojo turto, kilnojamojo turto ir verslo vertintojo kvalifikacinius egzaminus, sąrašus, turtą ir verslą vertinančių įmonių sąrašus, vertintojo kvalifikacinių egzaminų dokumentaciją.
4. Įsigaliojus šiam įstatymui:
1) kituose teisės aktuose:
>>> a) nuorodos į Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymą laikomos nuorodomis į Lietuvos Respublikos privalomojo turto ir verslo vertinimo įstatymą;
>>> b) nuorodos į sąvokas „individualusis turto arba verslo vertinimas“, „turto arba verslo vertinimas“, „Turto ir verslo vertinimo pagrindų įstatyme nustatytas individualus turto vertinimo būdas“, „Turto ir verslo vertinimo pagrindų įstatyme nurodyti vertės nustatymo metodai ir nustatyta tvarka“, „Turto ir verslo vertinimo pagrindų įstatymo nustatyta tvarka“, „vertė, apskaičiuota Turto ir verslo vertinimo pagrindų įstatymo nustatyta tvarka“, „vertė, nustatoma pagal Turto ir verslo vertinimo pagrindų įstatymą“, „rinkos kaina, nustatoma pagal Turto ir verslo vertinimo pagrindų įstatymą“, „nepriklausomas turto vertinimo būdas“ laikomos nuorodomis į sąvoką „privalomasis turto arba verslo vertinimas“, nuorodos į sąvokas „išorės turto arba verslo vertintojas“, „turto vertintojas“, „nepriklausomas turto vertintojas“, „nepriklausoma turto arba verslo vertinimo įmonė“ laikomos nuorodomis į sąvoką „turto arba verslo vertintojas“;
>>> 2) nutraukiami Tarnybos ir Turto arba verslo vertintojų garbės teismo veiksmai ir procedūros, pradėti pagal Turto ir verslo vertinimo pagrindų įstatymą;
>>> 3) fiziniai asmenys, turintys nekilnojamojo, kilnojamojo turto ir (arba) verslo vertintojo kvalifikaciją ir nekilnojamojo, kilnojamojo turto ir (arba) verslo vertintojo eksperto kvalifikaciją, įgytą pagal Turto ir verslo vertinimo pagrindų įstatymą, laikomi asmenimis, turinčiais vertintojo kvalifikaciją.
5. Vertinimas, pradėtas iki šio įstatymo įsigaliojimo dienos, turi būti užbaigtas vadovaujantis iki šio įstatymo įsigaliojimo dienos galiojusiomis Turto ir verslo vertinimo pagrindų įstatymo nuostatomis.

### 0ac1154a44e3
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2026-05-01: Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas
Register: the cited law is not in force since 2026-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas; būsena – negalioja; priimtas 1999-05-25; įsigaliojo 1999-07-01; nebegalioja nuo 2026-05-01 (https://e-tar.lt/portal/lt/legalAct/TAR.278D4FD8E838). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos privalomojo turto ir verslo vertinimo įstatymas

### 5039d8fa09c9
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2026-05-01: Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas
Register: the cited law is not in force since 2026-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas; būsena – negalioja; priimtas 1999-05-25; įsigaliojo 1999-07-01; nebegalioja nuo 2026-05-01 (https://e-tar.lt/portal/lt/legalAct/TAR.278D4FD8E838). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos privalomojo turto ir verslo vertinimo įstatymas

### 8b97ac80c239
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2026-05-01: Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas
Register: the cited law is not in force since 2026-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas; būsena – negalioja; priimtas 1999-05-25; įsigaliojo 1999-07-01; nebegalioja nuo 2026-05-01 (https://e-tar.lt/portal/lt/legalAct/TAR.278D4FD8E838). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos privalomojo turto ir verslo vertinimo įstatymas

### a6b6a6201403
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2026-05-01: Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas
Register: the cited law is not in force since 2026-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas; būsena – negalioja; priimtas 1999-05-25; įsigaliojo 1999-07-01; nebegalioja nuo 2026-05-01 (https://e-tar.lt/portal/lt/legalAct/TAR.278D4FD8E838). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos privalomojo turto ir verslo vertinimo įstatymas

### c88bd5af2324
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2026-05-01: Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas
Register: the cited law is not in force since 2026-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas; būsena – negalioja; priimtas 1999-05-25; įsigaliojo 1999-07-01; nebegalioja nuo 2026-05-01 (https://e-tar.lt/portal/lt/legalAct/TAR.278D4FD8E838). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos privalomojo turto ir verslo vertinimo įstatymas

### e041383b03e0
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2026-05-01: Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas
Register: the cited law is not in force since 2026-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas; būsena – negalioja; priimtas 1999-05-25; įsigaliojo 1999-07-01; nebegalioja nuo 2026-05-01 (https://e-tar.lt/portal/lt/legalAct/TAR.278D4FD8E838). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos privalomojo turto ir verslo vertinimo įstatymas

### 45c01f3e9d7f
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2026-05-01: Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas
Register: the cited law is not in force since 2026-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas; būsena – negalioja; priimtas 1999-05-25; įsigaliojo 1999-07-01; nebegalioja nuo 2026-05-01 (https://e-tar.lt/portal/lt/legalAct/TAR.278D4FD8E838). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos privalomojo turto ir verslo vertinimo įstatymas

### 718cbf1cd480
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2026-05-01: Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas
Register: the cited law is not in force since 2026-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas; būsena – negalioja; priimtas 1999-05-25; įsigaliojo 1999-07-01; nebegalioja nuo 2026-05-01 (https://e-tar.lt/portal/lt/legalAct/TAR.278D4FD8E838). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos privalomojo turto ir verslo vertinimo įstatymas

---

## Lietuvos Respublikos nacionaliniam saugumui užtikrinti svarbių objektų apsaugos įstatymas
Citing article, long: the part in question whole, the rest shortened:
12 straipsnis. Investuotojų atitikties nacionalinio saugumo interesams patikra ir sprendimų dėl nacionaliniam saugumui užtikrinti svarbios įmonės reorganizavimo, pertvarkymo, likvidavimo ar turto, nurodyto nacionaliniam saugumui užtikrinti svarbios įmonės saugumo plane, priėmimas
1. Investuotojo patikra, išskyrus šio įstatymo 10 straipsnyje nustatytas išimtis, turi būti atlikta šiais atvejais:
1) investuotojui įstatymų nustatyta tvarka perduodant nacionaliniam saugumui užtikrinti svarbius įrenginius ar turtą arba šio investuotojo reikalavimams užtikrinti įkeiči […]
2) investuotojui įsigyjant atitinkamas nacionaliniam saugumui užtikrinti svarbių įmonių akcijų dalis ar šiam investuotojui sudarant balsavimo teisės perleidimo sutartis i […]
3) investuotojui įsigyjant atitinkamas nacionaliniam saugumui užtikrinti svarbių įmonių konvertuojamųjų obligacijų dalis, kaip nurodyta šio įstatymo 7 straipsnio 5 dalyje […]
4) investuotojui įstatymų nustatyta tvarka perduodant turtą, nurodytą nacionaliniam saugumui užtikrinti svarbios įmonės saugumo plane, kaip nurodyta šio įstatymo 15 strai […]
5) investuotojo reikalavimams užtikrinti įkeičiant turtą, nurodytą nacionaliniam saugumui užtikrinti svarbios įmonės saugumo plane, ar šiems reikalavimams užtikrinti nust […]
2. Prieš sudarydami sandorius ar atlikdami veiksmus, nurodytus šio straipsnio 1 dalyje, investuotojas arba šio straipsnio 1 dalies 2 ir 3 punktuose nurodytų akcijų ir kon […]
3. Patikra, kai investuotojas siekia įsigyti arba po 2014 m. lapkričio 1 d. įsigijo nacionaliniam saugumui užtikrinti strategiškai svarbiame ūkio sektoriuje arba apsaugos […]
4. Patikrą gali inicijuoti:
1) Vyriausybė;
2) ministras;
3) Komisija;
4) nacionalinį saugumą užtikrinančios institucijos, kaip jos apibrėžtos Nacionalinio saugumo pagrindų įstatyme;
5) Lietuvos bankas;
6) Lietuvos radijo ir televizijos komisija dėl asmenų, ketinančių įgyti ar įgijusių transliavimo ir (arba) retransliuojamo turinio licenciją, įgyvendindama jai Lietuvos R […]
7) Valstybinė energetikos reguliavimo taryba;
8) valstybės arba savivaldybės vykdomoji institucija, kuri yra valstybei ar savivaldybei nuosavybės teise priklausančių akcinės bendrovės ar uždarosios akcinės bendrovės  […]
9) savivaldybės, kurios teritorijoje esančioje apsaugos zonoje investuotojas siekia vykdyti (vykdo) veiklą ar įsigyti turto, vykdomoji institucija;
10) nacionaliniam saugumui užtikrinti svarbi įmonė.
5. Komisija patikrą, kreipdamasi į šio straipsnio 7 dalyje nurodytas institucijas, pradeda ne vėliau kaip kitą darbo dieną po to, kai iš investuotojo arba pareiškėjo gaun […]
6. Apie pradėtą patikrą Komisija ne vėliau kaip kitą darbo dieną praneša investuotojui, pareiškėjui, taip pat Vyriausybei, tais atvejais, kai atliekama tiesioginių užsien […]
7. Atliekant patikrą, taip pat įgyvendinant šio įstatymo 19 straipsnyje nustatytas funkcijas, Komisijai išvadas dėl investuotojo atitikties nacionalinio saugumo interesam […]
8. Šio straipsnio 7 dalyje nurodytos institucijos išvadas dėl investuotojo atitikties nacionalinio saugumo interesams pateikia ne vėliau kaip per 15 darbo dienų nuo prašy […]
9. Šio straipsnio 8 dalyje nurodytas 15 darbo dienų terminas šio straipsnio 7 dalyje nurodytų institucijų rašytiniu prašymu, pateikiamu Komisijai ne vėliau kaip prieš 3 d […]
10. Komisija, įvertinusi investuotojo atitiktį šio įstatymo 11 straipsnio 1 dalies 1–5, 9 ir 10 punktuose nustatytiems kriterijams ir šio straipsnio 7 dalyje nurodytų ins […]
1) atitinka nacionalinio saugumo interesus;
2) kelia riziką nacionalinio saugumo interesams – tokiu atveju nustatomos rekomendacijos, kurių laikantis jo ketinami sudaryti sandoriai ar ketinami vykdyti veiksmai neke […]
3) investuotojas neatitinka nacionalinio saugumo interesų.
11. Dėl didelės šio straipsnio 7 dalyje nurodytų institucijų pateiktų išvadų apimties arba šio straipsnio 9 dalyje nurodytais atvejais pratęsus institucijų išvadų pateiki […]
12. Patikra Komisijos sprendimu sustabdoma, jeigu:
1) paaiškėja, kad Išvadai priimti reikia gauti ar išnagrinėti papildomą informaciją iš investuotojo, pareiškėjo, valstybės ar savivaldybių institucijų ar kitų asmenų (tol […]
2) vadovaudamasi 2019 m. kovo 19 d. Europos Parlamento ir Tarybos reglamentu (ES) 2019/452, kuriuo nustatoma tiesioginių užsienio investicijų į Sąjungą tikrinimo sistema, […]
13. Apie patikros sustabdymą ne vėliau kaip kitą darbo dieną po tokio sprendimo priėmimo Komisija turi pranešti pareiškėjui, investuotojui ir investuotojo patikrą inicija […]
14. Komisija ne vėliau kaip per 10 darbo dienų nuo termino pateikti papildomą informaciją arba pastabas ar nuomonę pagal Reglamentą (ES) 2019/452 pasibaigimo pagal turimą […]
>>> 15. Jeigu per šiame straipsnyje nurodytus terminus Komisija nepriima Išvados arba priima Išvadą, kurioje konstatuojama, kad investuotojas atitinka nacionalinio saugumo interesus arba kelia riziką nacionalinio saugumo interesams, tokia Išvada (išskyrus šio straipsnio [[20 dalyje]] nurodytą atvejį) laikoma galutiniu sprendimu dėl investuotojo atitikties nacionalinio saugumo interesams, o sandoris ar kiti veiksmai, dėl kurių sudarymo ar vykdymo buvo kreiptasi prašant įvertinti investuotojo atitiktį nacionalinio saugumo interesams, gali būti sudaromi ir vykdomi laikantis nustatytų rekomendacijų (jeigu tokios rekomendacijos yra nustatytos). Išvados turinio reikalavimai nustatomi Komisijos darbo tvarkos apraše.
16. Išvadą, kad investuotojas neatitinka nacionalinio saugumo interesų, Komisija ne vėliau kaip per 2 darbo dienas po jos priėmimo pateikia Vyriausybei. Teikiant šioje da […]
17. Remdamasi išvada, kad investuotojas neatitinka nacionalinio saugumo interesų, galutinį teisiškai ir faktiškai pagrįstą sprendimą dėl investuotojo atitikties nacionali […]
18. Vyriausybės sprendimas, patvirtinantis, kad investuotojas neatitinka nacionalinio saugumo interesų, reiškia, kad šio straipsnio 1 ar 3 dalyje nurodyti investuotojo sa […]
19. Investuotojas iki galutinio sprendimo dėl atitikties nacionalinio saugumo interesams priėmimo gali pateikti Komisijai pranešimą dėl savo ketinamų sudaryti sandorių ar […]
20. Šio įstatymo 11 straipsnio 1 dalies 2 ir 3 punktuose nurodytos riziką ir grėsmę nacionalinio saugumo interesams keliančios priežastys laikomos nepašalinamomis.
21. Šio įstatymo nuostatos dėl patikros mutatis mutandis taikomos nacionaliniam saugumui užtikrinti svarbios įmonės akcininkui, jeigu jis yra juridinis asmuo, kuris nacio […]
22. Prireikus sunaikinti turtą, nurodytą nacionaliniam saugumui užtikrinti svarbios įmonės saugumo plane, nacionaliniam saugumui užtikrinti svarbi įmonė, kuri valdo, naud […]
1) nepritaria atitinkamam nacionaliniam saugumui užtikrinti svarbios įmonės saugumo plane nurodyto turto sunaikinimui, ši išvada laikoma galutiniu sprendimu dėl atitinkam […]
2) pritaria atitinkamam nacionaliniam saugumui užtikrinti svarbios įmonės saugumo plane nurodyto turto sunaikinimui, ši išvada ne vėliau kaip per 3 darbo dienas pateikiam […]
23. Prireikus reorganizuoti, pertvarkyti ar restruktūrizuoti pirmos arba antros kategorijos nacionaliniam saugumui užtikrinti svarbią įmonę, įmonės savininko teises ir pa […]
24. Komisija per 10 darbo dienų nuo šio straipsnio 23 dalyje nurodyto prašymo gavimo dienos priima sprendimą pritarti ar nepritarti pirmos arba antros kategorijos naciona […]
25. Komisijos reikalavimu pirmos arba antros kategorijos nacionaliniam saugumui užtikrinti svarbios įmonės ne vėliau kaip per 5 darbo dienas nuo Komisijos pareikalavimo t […]
12^1^ straipsnis. Asmenų, kurie siekia vykdyti (vykdo) veiklą nacionaliniam saugumui užtikrinti strategiškai svarbiame ūkio sektoriuje, kuri įstatymu yra pripažinta kelia […]
Asmenims, kurie siekia vykdyti (vykdo) veiklą nacionaliniam saugumui užtikrinti strategiškai svarbiame ūkio sektoriuje, kuri įstatymu yra pripažinta keliančia grėsmę naci […]

Cited place: in the same article, shown above.

OLDER EDITION (2020-01-01) of the cited article:
12 straipsnis. Investuotojų atitikties nacionalinio saugumo interesams patikra ir sprendimų dėl nacionaliniam saugumui užtikrinti svarbios įmonės reorganizavimo, pertvarkymo, likvidavimo ar turto, nurodyto nacionaliniam saugumui užtikrinti svarbios įmonės saugumo plane, priėmimas
1. Investuotojo patikra dėl atitikties nacionalinio saugumo interesams, išskyrus išimtis, numatytas šio įstatymo 10 straipsnyje, turi būti atlikta šiais atvejais:
1) investuotojui įstatymų nustatyta tvarka perduodant nacionaliniam saugumui užtikrinti svarbius įrenginius ar turtą ar šio investuotojo reikalavimams užtikrinti įkeičian […]
2) investuotojui įsigyjant atitinkamas nacionaliniam saugumui užtikrinti svarbių įmonių akcijų dalis ar šiam investuotojui sudarant balsavimo teisės perleidimo sutartis i […]
3) investuotojui įsigyjant atitinkamas nacionaliniam saugumui užtikrinti svarbių įmonių konvertuojamųjų obligacijų dalis, kaip numatyta šio įstatymo 7 straipsnio 5 dalyje […]
4) investuotojui įstatymų nustatyta tvarka perduodant turtą, nurodytą nacionaliniam saugumui užtikrinti svarbios įmonės saugumo plane, kaip numatyta šio įstatymo 15 strai […]
5) investuotojo reikalavimams užtikrinti įkeičiant turtą, nurodytą nacionaliniam saugumui užtikrinti svarbios įmonės saugumo plane, ar šiems reikalavimams užtikrinti nust […]
2. Prieš atliekant šio straipsnio 1 dalyje nurodytus veiksmus, investuotojas arba šio straipsnio 1 dalies 2 ir 3 punktuose nurodytų akcijų ir konvertuojamųjų obligacijų s […]
3. Investuotojo patikra dėl atitikties nacionalinio saugumo interesams, kai investuotojas siekia įsigyti arba po 2014 m. lapkričio 1 d. įsigijo nacionaliniam saugumui užt […]
4. Investuotojo ir sutartinai veikiančių asmenų turimiems balsams skaičiuoti taikoma Vertybinių popierių įstatyme nustatyta asmens turimų balsų skaičiavimo tvarka.
5. Investuotojo patikrą dėl atitikties nacionalinio saugumo interesams gali inicijuoti Vyriausybė, ministras, nacionalinį saugumą užtikrinančios institucijos, kaip jos ap […]
6. Komisija investuotojo patikrą dėl atitikties nacionalinio saugumo interesams, kreipdamasi į šio straipsnio 7 dalyje nurodytas institucijas, pradeda ne vėliau kaip kitą […]
7. Atliekant investuotojo patikrą dėl atitikties nacionalinio saugumo interesams, taip pat įgyvendinant šio įstatymo 19 straipsnyje numatytas funkcijas, Komisijai išvadas […]
8. Šio straipsnio 7 dalyje nurodytos institucijos išvadas dėl investuotojo atitikties nacionalinio saugumo interesams pateikia ne vėliau kaip per 15 dienų nuo prašymo pat […]
9. Šio straipsnio 7 dalyje nurodytų institucijų rašytiniu prašymu, kuris Komisijai turi būti pateiktas ne vėliau kaip prieš 5 dienas iki šio straipsnio 8 dalyje nustatyto […]
10. Komisija, įvertinusi investuotojo atitiktį šio įstatymo 11 straipsnyje nustatytiems kriterijams ir šiuo klausimu kompetentingų valstybės institucijų pateiktas išvadas […]
11. Dėl didelės šio straipsnio 7 dalyje nurodytų institucijų pateiktų išvadų apimties arba šio straipsnio 9 dalyje nurodytais atvejais pratęsus institucijų išvadų pateiki […]
12. Išvadą, kad investuotojas neatitinka nacionalinio saugumo interesų, Komisija ne vėliau kaip kitą darbo dieną po jos priėmimo pateikia Vyriausybei, prireikus – ir reko […]
13. Remdamasi šio straipsnio 12 dalyje nurodyta Komisijos išvada ir rekomendacijomis, galutinį teisiškai ir faktiškai pagrįstą sprendimą dėl investuotojo atitikties nacio […]
14. Vyriausybės sprendimas, patvirtinantis, kad investuotojas neatitinka nacionalinio saugumo interesų, reiškia, kad šio straipsnio 1 ar 3 dalyje nurodyti investuotojo sa […]
15. Šio įstatymo 11 straipsnio 2 ir 3 punktuose nurodytos grėsmę nacionalinio saugumo interesams keliančios priežastys laikomos nepašalinamomis.
16. Asmenų, ketinančių įgyti ar įgijusių transliavimo ir (arba) retransliuojamo turinio licenciją, patikrą dėl atitikties nacionalinio saugumo interesams gali inicijuoti  […]
17. Šio įstatymo nuostatos dėl investuotojo atitikties nacionalinio saugumo interesams patikros mutatis mutandis taikomos nacionaliniam saugumui užtikrinti svarbios įmonė […]
18. Prireikus sunaikinti turtą, nurodytą nacionaliniam saugumui užtikrinti svarbios įmonės saugumo plane, nacionaliniam saugumui užtikrinti svarbi įmonė, kuri valdo, naud […]
1) nepritaria atitinkamam nacionaliniam saugumui užtikrinti svarbios įmonės saugumo plane nurodyto turto sunaikinimui, ši išvada laikoma galutiniu sprendimu dėl atitinkam […]
2) pritaria atitinkamam nacionaliniam saugumui užtikrinti svarbios įmonės saugumo plane nurodyto turto sunaikinimui, ši išvada ne vėliau kaip kitą darbo dieną pateikiama  […]
19. Prireikus reorganizuoti, pertvarkyti ar restruktūrizuoti pirmos arba antros kategorijos nacionaliniam saugumui užtikrinti svarbią įmonę, įmonės savininko teises ir pa […]
20. Komisija per 10 dienų nuo šio straipsnio 19 dalyje nurodyto prašymo gavimo dienos priima sprendimą pritarti ar nepritarti pirmos arba antros kategorijos nacionaliniam saugumui užtikrinti svarbios įmonės reorganizavimui, pertvarkymui ar restruktūrizavimui ir ne vėliau kaip kitą darbo dieną apie šį sprendimą praneša tokiai įmonei ir įmonės savininko teises ir pareigas įgyvendinančiai institucijai ar akcijų valdytojui, kuris kreipėsi į Komisiją. Jeigu per šioje dalyje nustatytą terminą Komisija nepriima sprendimo pritarti ar nepritarti šioje dalyje nurodytam pirmos arba antros kategorijos nacionaliniam saugumui užtikrinti svarbios įmonės reorganizavimui, pertvarkymui ar restruktūrizavimui, laikoma, kad Komisija šiems veiksmams pritaria ir pirmos arba antros kategorijos nacionaliniam saugumui užtikrinti svarbios įmonės reorganizavimas, pertvarkymas ar restruktūrizavimas gali būti įgyvendintas, jeigu nėra reikalingas šio įstatymo 7 straipsnio 3 dalyje ar 8 straipsnio 2 dalyje nurodytas pritarimas.
21. Komisijai pareikalavus, pirmos arba antros kategorijos nacionaliniam saugumui užtikrinti svarbios įmonės ne vėliau kaip per 3 darbo dienas nuo Komisijos pareikalavimo […]
12^1^ straipsnis. Asmenų, kurie siekia vykdyti (vykdo) veiklą nacionaliniam saugumui užtikrinti strategiškai svarbiame ūkio sektoriuje, kuri įstatymu yra pripažinta kelia […]
Asmenims, kurie siekia vykdyti (vykdo) veiklą nacionaliniam saugumui užtikrinti strategiškai svarbiame ūkio sektoriuje, kuri įstatymu yra pripažinta keliančia grėsmę naci […]

### 6cb790747a9d
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „20 dalyje“ veda į  nacionaliniam saugumui užtikrinti svarbių objektų apsaugos  12 str. 20 d., bet tekstas, kuris ten buvo 2020-01-01 redakcijoje, dabar yra 12 str. 24 d.
Reference: „20 dalyje“ at 12 str. 15 d.
Adopted / register number of the citing law: Lietuvos Respublikos nacionaliniam saugumui užtikrinti svarbių objektų apsaugos įstatymas

---

## Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo įgyvendinimo įstatymas
Citing article, whole:
9 straipsnis. Civilinės krašto apsaugos tarnybos sąlygų taikymas
>>> 1. Krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo [[71-77 straipsniuose]] nustatytos civilinės krašto apsaugos tarnybos sąlygos taikomos Vyriausybei patvirtinus 75 straipsnyje numatytus atlyginimų priedus, bet ne vėliau kaip nuo 1998 m. spalio 31 d.
2. Krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo 76 straipsnyje numatytas civilių aprūpinimas uniformomis įgyvendinamas Vyriausybei patvirtinus aprūpinimo uniformomis sąlygas bei tvarką, bet ne vėliau kaip nuo 1999 m. sausio 1 d.

Cited law (Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymas): there is no heading „71 straipsnis“ in the law today.
Straipsnio „71 straipsnis“ antraštės puslapyje NĖRA. Gretimi rasti straipsniai: 70 (iš viso antraščių: 84).

### b8daa91c9b23
Tool says: the cited place of another law has been repealed.
Details: „71-77 straipsniuose“ → Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymas 71
Reference: „71-77 straipsniuose“ at 9 str. 1 d.
COMPLETE list of the article numbers printed on the official page of the cited law (84), read to the end; 71 is not among them: 1, 2, 3, 4, 5, 5^1, 6, 7, 8, 9, 10, 10^1, 10^2, 11, 12, 13, 14, 15, 16, 17, 18, 18^1, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 32^1, 32^2, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 46^1, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 61^1, 61^2, 62, 63, 63^1, 64, 65, 65^1, 66, 67, 68, 69, 70, 78, 78^1, 79
The official page marks 71 as repealed from 2019-01-01.
Adopted / register number of the citing law: Lietuvos Respublikos krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo įgyvendinimo įstatymas

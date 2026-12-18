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

## Civilinis kodeksas
Citing article, whole:
4.192 straipsnis. Hipotekos kreditoriaus teisė kreiptis dėl skolos išieškojimo ir vykdomojo įrašo atlikimas
1. Jeigu per hipotekos sandoryje nustatytą terminą skolininkas neįvykdo įsipareigojimų arba atsiranda kiti hipotekos sandoryje nustatyti pagrindai, hipotekos kreditorius gali kreiptis į notarą dėl notaro vykdomojo įrašo atlikimo. Notarų vykdomųjų įrašų atlikimo tvarką ir vykdomojo įrašo formą nustato teisingumo ministras.
2. Priverstine hipoteka užtikrintą reikalavimo teisę turintis kreditorius gali kreiptis į notarą dėl vykdomojo įrašo atlikimo laikydamasis teismo sprendime arba notaro nustatytų terminų. Skolos išieškojimas iš priverstine hipoteka įkeisto turto pagal įgaliotos institucijos (pareigūno) sprendimą vykdomas teisės aktų nustatyta tvarka.
3. Prašyme atlikti vykdomąjį įrašą hipotekos kreditorius nurodo hipotekos kodą viešame registre, negrąžintos skolos dydį, skolininką, įkaito davėją ir jų adresus (buveines). Už prašyme nurodytų duomenų teisingumą atsako hipotekos kreditorius.
4. Notaras, patikrinęs, ar hipotekos kreditoriaus prašyme nurodyti duomenys atitinka viešo registro duomenis, prieš atlikdamas vykdomąjį įrašą, skolininkui išsiunčia pranešimą, kuriame turi būti nurodyti hipotekos kreditoriaus pateikti duomenys ir siūlymas ne vėliau kaip per dvidešimt dienų nuo pranešimo skolininkui išsiuntimo dienos sumokėti kreditoriui skolą ir apie prievolės įvykdymą raštu pranešti notarui arba pateikti notarui duomenis dėl hipotekos kreditoriaus reikalavimo nepagrįstumo. Atsižvelgdamas į kreditoriaus ir skolininko pateiktus duomenis, notaras atlieka vykdomąjį įrašą arba motyvuotai atsisako jį atlikti. Vykdomuoju įrašu notaras siūlo išieškoti iš skolininko hipotekos kreditoriaus nurodytą per hipotekos sandoryje nustatytą terminą nesumokėtą hipoteka užtikrinto skolinio įsipareigojimo sumą arba nesumokėtos skolos dalį su priklausančiomis palūkanomis. Apie vykdomojo įrašo atlikimo faktą notaras nedelsdamas praneša viešam registrui ir vykdomojo įrašo kopiją išsiunčia skolininkui ir įkaito davėjui. Nuo vykdomojo įrašo įregistravimo viešame registre dienos skolininkas neturi teisės disponuoti įkeistu turtu be kreditoriaus sutikimo.
5. Notaro vykdomasis įrašas yra vykdytinas ir vykdomasis dokumentas, pateikiamas vykdyti antstoliui Civilinio proceso kodekso nustatyta tvarka.
6. Jeigu iki vykdomojo įrašo pateikimo antstoliui vykdyti skolininkas prievolę įvykdo sumokėdamas pinigus į notaro depozitinę sąskaitą, skolininko ar kreditoriaus prašymu notaras vykdomąjį įrašą panaikina ir apie tai praneša kreditoriui ir viešam registrui.
7. Antstoliui pradėjus priverstinio išieškojimo procedūrą, įkeistas daiktas hipotekos kreditoriaus pasirinkimu gali būti parduodamas iš viešųjų varžytynių arba perduodamas kreditoriui administruoti, išskyrus įmonės hipotekos ir svetimo turto hipotekos atvejus. Jeigu įkeistas daiktas buvo perduotas hipotekos kreditoriui administruoti ir jį administruojant paaiškėjo, kad negalima patenkinti hipoteka užtikrinto reikalavimo, hipotekos kreditorius gali kreiptis į antstolį dėl įkeisto daikto pardavimo iš varžytynių.
>>> 8. Iki varžytynių pradžios skolininko (įkaito davėjo) ir hipotekos kreditoriaus susitarimu hipotekos objektas gali būti hipotekos kreditoriaus ir skolininko (įkaito davėjo) notarine forma sudarytu sandoriu perleidžiamas hipotekos kreditoriaus nuosavybėn arba trečiajam asmeniui Civilinio proceso kodekso [[704 straipsnyje]] nustatyta tvarka. Kelis kartus įkeistas daiktas gali būti realizuojamas hipotekos kreditoriaus ir įkaito davėjo sandoryje nustatytu būdu tik visų kreditorių sutikimu.
9. Kai išieškoma pagal maksimaliąją hipoteką, notaras vykdomąjį įrašą atlieka, nesvarbu, ar skolos dydis yra užfiksuotas, ar ne. Jeigu maksimaliosios hipotekos skolos dydis nėra užfiksuotas, notaras tai pažymi vykdomajame įraše.

### 5aafb6123dbc
Tool says: the reference is older than the law that has this title today.
Details: „704 straipsnyje“ → Lietuvos Respublikos civilinio proceso kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Civilinio civilinio proceso kodekso
Reference: „704 straipsnyje“ at 4.192 str. 8 d.
Register: the law that has this title today is in force since 2003-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos civilinio proceso kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Civilinio proceso kodeksas; būsena – galioja; priimtas 2002-02-28; įsigaliojo 2002-04-06; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2E7C18F61454). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos civilinio kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Civilinis kodeksas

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
1) už piktnaudžiavimą oficialiais įgaliojimais (Baudžiamojo kodekso 74^2 straipsnis); susisiekimo kelių ir transporto priemonių sugadinimą (Baudžiamojo kodekso 85 straipsnis); tyčinį nužudymą (Baudžiamojo kodekso 104 straipsnis); motinos tyčinį nužudymą savo naujagimio (Baudžiamojo kodekso 106 straipsnis); tyčinį sunkų kūno sužalojimą, užkrėtimą liga ar kitokį susargdinimą (Baudžiamojo kodekso 111 straipsnis); išžaginimą (Baudžiamojo kodekso 118 straipsnio 1 ir 2 dalys); chuliganizmą (Baudžiamojo kodekso 225 straipsnio 2 ir 3 dalys); neteisėtą psichotropinių ar narkotinių medžiagų gaminimą, įsigijimą, laikymą, gabenimą, siuntimą, pardavimą ar kitokį platinimą (Baudžiamojo kodekso 232^1 straipsnio 2 dalis); neteisėtą šaunamojo ginklo, šaudmenų, sprogmenų ir sprogstamųjų medžiagų nešiojimą, laikymą, įsigijimą, gaminimą ir realizavimą (Baudžiamojo kodekso 234 straipsnio 2 dalis); transporto priemones vairuojančių asmenų pažeidimą eismo saugumo ar transporto priemonių eksploatavimo taisyklių (Baudžiamojo kodekso 246 straipsnio 4 ir 5 dalys); vagystę (Baudžiamojo kodekso 271 straipsnio 2, 3 ir 4 dalys); plėšimą (Baudžiamojo kodekso 272 straipsnio 1 dalis); turto prievartavimą (Baudžiamojo kodekso 273 straipsnio 1 dalis); sukčiavimą (Baudžiamojo kodekso 274 straipsnio 1 dalis); tarnybos įgaliojimų viršijimą (Baudžiamojo kodekso 287 straipsnis); poveikį liudytojui, nukentėjusiajam, ekspertui, specialistui, revizoriui ar vertėjui (Baudžiamojo kodekso 297 straipsnis); kišimąsi į kvotėjo, tardytojo, prokuroro, teisėjo ar teismo antstolio veiklą (Baudžiamojo kodekso 298 straipsnio 3 dalis); kontrabandą (Baudžiamojo kodekso 312 straipsnio 1 ir 2 dalys); pinigų plovimą (Baudžiamojo kodekso 326 straipsnis); netikrų pinigų ar vertybinių popierių pagaminimą, laikymą arba paleidimą apyvarton (Baudžiamojo kodekso 327 straipsnis); operacijų su pinigais ar vertybiniais popieriais norminių aktų pažeidimą (Baudžiamojo kodekso 329 straipsnis);
>>> 2) už neteisėtą užsieniečių gabenimą per Lietuvos Respublikos valstybės sieną arba neteisėtai valstybės sieną perėjusių užsieniečių gabenimą Lietuvos Respublikos teritorijoje (Baudžiamojo kodekso 82^1 straipsnio 2 dalis); išžaginimą (Baudžiamojo kodekso 118 straipsnio 3 dalis); įkaitų paėmimą (Baudžiamojo kodekso 131^1 straipsnio 1 dalis); prekybą žmonėmis (Baudžiamojo kodekso 131^3 straipsnio 1 dalis); nusikalstamą susivienijimą (Baudžiamojo kodekso [[227^1 straipsnio 1 dalis]]); žmogaus terorizavimą (Baudžiamojo kodekso [[227^2 straipsnis]]); teroro aktą (Baudžiamojo kodekso [[227^3 straipsnio 1 ir 2 dalys]]); neteisėtą psichotropinių ar narkotinių medžiagų gaminimą, įsigijimą, laikymą, gabenimą, siuntimą, pardavimą ar kitokį platinimą (Baudžiamojo kodekso [[232^1 straipsnio 3 dalis]]); psichotropinių ar narkotinių medžiagų grobimą (Baudžiamojo kodekso [[232^2 straipsnio 1 ir 2 dalys]]); šaunamojo ginklo, šaudmenų, sprogmenų ar sprogstamųjų medžiagų grobimą (Baudžiamojo kodekso [[234^1 straipsnis]]); orlaivio nuvarymą (Baudžiamojo kodekso [[249^2 straipsnio 1 dalis]]); plėšimą (Baudžiamojo kodekso [[272 straipsnio 2 dalis]]); turto prievartavimą (Baudžiamojo kodekso 273 straipsnio 2 dalis); sukčiavimą (Baudžiamojo kodekso 274 straipsnio 2 dalis); turto pasisavinimą arba iššvaistymą (Baudžiamojo kodekso 275 straipsnio 3 dalis); turto sunaikinimą ar sužalojimą tyčia (Baudžiamojo kodekso 278 straipsnio 2 dalis); kyšio priėmimą (Baudžiamojo kodekso 282 straipsnio 1 dalis).

### 8202edbe8d44
Tool says: the reference is older than the law that has this title today.
Details: „227^1 straipsnio 1 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „227^1 straipsnio 1 dalis“ at 3 str. 3 d. 2 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### 1fe88ef9d522
Tool says: the reference is older than the law that has this title today.
Details: „227^2 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „227^2 straipsnis“ at 3 str. 3 d. 2 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### 2b52bb383638
Tool says: the reference is older than the law that has this title today.
Details: „227^3 straipsnio 1 ir 2 dalys“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „227^3 straipsnio 1 ir 2 dalys“ at 3 str. 3 d. 2 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### a0ed8a25c81c
Tool says: the reference is older than the law that has this title today.
Details: „232^1 straipsnio 3 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „232^1 straipsnio 3 dalis“ at 3 str. 3 d. 2 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### bed41717a0a5
Tool says: the reference is older than the law that has this title today.
Details: „232^2 straipsnio 1 ir 2 dalys“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „232^2 straipsnio 1 ir 2 dalys“ at 3 str. 3 d. 2 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### 2b6aa9ebfe83
Tool says: the reference is older than the law that has this title today.
Details: „234^1 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „234^1 straipsnis“ at 3 str. 3 d. 2 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### bd835fb19b18
Tool says: the reference is older than the law that has this title today.
Details: „249^2 straipsnio 1 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „249^2 straipsnio 1 dalis“ at 3 str. 3 d. 2 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### 9d70ca62d7e4
Tool says: the reference is older than the law that has this title today.
Details: „272 straipsnio 2 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „272 straipsnio 2 dalis“ at 3 str. 3 d. 2 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

---

## Lietuvos Respublikos karo prievolės ir alternatyviosios krašto apsaugos tarnybos įstatymas
Citing article, whole:
5 straipsnis. Privalomosios pradinės karo tarnybos atlikimo sąlygos
1. Privalomoji pradinė karo tarnyba atliekama kariniuose vienetuose ir (ar) karinėje mokymo įstaigoje pagal Lietuvos kariuomenės vado patvirtintas programas.
2. Karo prievolininkai į privalomąją pradinę karo tarnybą iš neparengtojo kariuomenės personalo rezervo, įskaitant ir pagrindinio karinio parengtumo neįgijusius karo prievolininkus, atliekančius kitą tarnybą rezerve, šaukiami nuo 18 metų iki kol asmuo sukanka 22 metus, o raštu pareiškę norą – nuo 18 metų iki kol asmuo sukanka 39 metus. Karo prievolininkai, kurie raštu pareiškė norą atlikti privalomąją pradinę karo tarnybą, nurodytą šio straipsnio 3 dalies 4 punkto a papunktyje, šaukiami ir iš parengtojo kariuomenės personalo rezervo, jeigu jie atitinka šioje dalyje nurodytus reikalavimus, neturi suteikto karininko laipsnio ir nebuvo atleisti iš tikrosios karo tarnybos Krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo 38 straipsnio 1 dalies 2, 3, 4, 5, 8 ir 9 punktuose ir 2 dalies 3, 4, 6, 7, 8, 9, 10, 11 ir 12 punktuose nustatytais pagrindais, kariūno tarnybos, išskyrus kariūnus, atleistus ne dėl jų kaltės, teisėjo, prokuroro, advokato, advokato padėjėjo, notaro, kandidato į notarus (asesoriaus), notaro atstovo, antstolio, antstolio atstovo, antstolio padėjėjo pareigų, valstybės tarnybos už profesinės ar tarnybinės veiklos pažeidimus ar praradus pasitikėjimą jais. Karo prievolininkai, kuriems privalomoji pradinė karo tarnyba atidėta individualia tvarka šio įstatymo 10 straipsnio 1 dalies 1, 7, 9, 11, 13, 14 ir 15 punktuose nustatytais pagrindais, į šią tarnybą, pasibaigus šio įstatymo 10 straipsnio 1 dalies 1, 7, 9, 11, 13, 14 ir 15 punktuose numatytoms aplinkybėms, šaukiami, iki kol asmuo sukanka 23 metus. Karo prievolininkai, kurie į privalomąją pradinę karo tarnybą buvo paskirti, tačiau neatvyko jos atlikti, ir karo prievolininkai, įgiję Lietuvos kariuomenėje trūkstamas profesijas (kvalifikacijas), į privalomąją pradinę karo tarnybą šaukiami, iki kol asmuo sukanka 31 metus. Lietuvos kariuomenėje trūkstamų profesijų (kvalifikacijų) sąrašą nustato krašto apsaugos ministras.
3. Privalomosios pradinės karo tarnybos trukmė:
1) 9 mėnesiai, išskyrus šios dalies 2–4 punktuose nurodytus atvejus;
2) 3 mėnesiai įgijusiems Lietuvos kariuomenėje trūkstamas profesijas (kvalifikacijas) karo prievolininkams;
3) nustatoma Lietuvos kariuomenės vado, atsižvelgiant į karinės specialybės karinio parengtumo reikalavimus karo prievolininkams, kurie neatitinka sveikatos būklės reikalavimų būti paskirti į šios dalies 1, 2 ir 4 punktuose nustatytos trukmės privalomąją pradinę karo tarnybą, raštu pareiškė norą atlikti privalomąją pradinę karo tarnybą ir atitinka Lietuvos kariuomenės personalo komplektavimo poreikius;
4) norą atlikti privalomąją pradinę karo tarnybą pareiškusiems ir atitinkantiems Lietuvos kariuomenės personalo komplektavimo poreikius studentams, studentams į aukštąją mokyklą įstojusiems iki jų įtraukimo į metinį karo prievolininkų sąrašą, karo prievolininkams, baigusiems aukštąsias mokyklas, taip pat karo prievolininkams, nurodytiems šio įstatymo 10 straipsnio 3 dalyje:
a) nuo 160 iki 200 dienų pagal Lietuvos kariuomenės vado patvirtintą jaunesniųjų karininkų vadų mokymų programą;
b) nuo 90 iki 120 dienų pagal Lietuvos kariuomenės vado patvirtintas kitas mokymo programas, skirtas pagrindiniam kariniam parengtumui ir (ar) karinei specialybei įgyti.
>>> 4. Šio straipsnio 3 dalies 1 punkte nurodyta privalomosios pradinės karo tarnybos trukmė gali būti sutrumpinama, bet ne daugiau kaip 3 mėnesiais. Šios tarnybos sutrumpinimo tvarką, atsižvelgdamas į Lietuvos kariuomenės personalo komplektavimo poreikius, karinės specialybės, kuriai rengiamas karo prievolininkas, karinio parengimo reikalavimus nustato Lietuvos kariuomenės vadas.
5. Šio straipsnio 3 dalies 4 punkte nurodyta privalomoji pradinė karo tarnyba organizuojama dalimis. Laikotarpis, kurio metu dalimis gali būti organizuojama privalomoji pradinė karo tarnyba, gali trukti ne ilgiau kaip 3 metus. Į privalomąją pradinę karo tarnybą pašauktiems studentams sudaromos sąlygos suderinti studijas ir privalomosios pradinės karo tarnybos atlikimą.
6. Privalomąją pradinę karo tarnybą atliekantys karo prievolininkai Krašto apsaugos sistemos organizavimo ir karo tarnybos įstatymo nustatyta tvarka aprūpinami apranga, maistu ir tarnybine gyvenamąja patalpa, jiems mokamos privalomosios pradinės karo tarnybos kariams nustatytos išmokos buitinėms išlaidoms ir premijos, taikomos socialinės garantijos.

### 8fb8db3b1c83
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos kariuomenės vadas“, kuri paskutinį teisės aktą registre priėmė 2013-08-29
Register: „Lietuvos kariuomenės vadas“ adopted 19 acts, the first 2005-02-07, the last 2013-08-29.
Adopted / register number of the citing law: Lietuvos Respublikos karo prievolės ir alternatyviosios krašto apsaugos tarnybos įstatymas

---

## Lietuvos Respublikos darbo kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas
Citing article, whole:
5 straipsnis. Įstatymų pripažinimas netekusiais galios
¶1 Įsigaliojus šiam įstatymui, pripažįstami netekusiais galios:
1) Lietuvos Respublikos darbo kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas Nr. IX-926 su visais pakeitimais ir papildymais;
>>> 2) Lietuvos Respublikos darbo tarybų įstatymas Nr. IX-2500 su visais pakeitimais ir papildymais;
3) Lietuvos Respublikos įdarbinimo per laikinojo įdarbinimo įmones įstatymas Nr. XI-1379 su visais pakeitimais ir papildymais;
4) Lietuvos Respublikos garantijų komandiruotiems darbuotojams įstatymas Nr. X-199 su visais pakeitimais ir papildymais;
5) Lietuvos Respublikos delspinigių nustatymo už išmokų, susijusių su darbo santykiais, pavėluotą mokėjimą įstatymas Nr. I-1214 su visais pakeitimais ir papildymais.

### f770efd61915
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2017-07-01: Lietuvos Respublikos darbo tarybų įstatymas
Register: the cited law is not in force since 2017-07-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos darbo tarybų įstatymas; būsena – negalioja; priimtas 2004-10-26; įsigaliojo 2004-11-11; nebegalioja nuo 2017-07-01 (https://e-tar.lt/portal/lt/legalAct/TAR.F58E7E9524B4). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos darbo kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas

---

## Lietuvos Respublikos teisėjų valstybinių pensijų įstatymas
Citing article, whole:
7 straipsnis. Teisėjų valstybinių pensijų skyrimas ir mokėjimas
1. Teisėjų valstybines pensijas skiria ir moka Nacionalinė teismų administracija.
2. Nacionalinė teismų administracija, skirdama ir mokėdama teisėjų valstybines pensijas, vadovaujasi šiuo Įstatymu, Valstybinių pensijų įstatymu bei Nuostatais. Jeigu į laikotarpį darbo užmokesčio vidurkiui apskaičiuoti patenka ir laikotarpis nuo 2019 m. sausio 1 d., šio laikotarpio darbo užmokestis mažinamas dalijant jį iš 1,289.
3. Jeigu asmuo, kuriam jau buvo paskirta teisėjų valstybinė pensija, po jos paskyrimo dirbdamas Lietuvos teismuose įgyja ne mažesnį kaip 5 metų teisėjo darbo stažą, jo prašymu teisėjų valstybinė pensija jam gali būti paskirta iš naujo. Šiuo atveju pensija apskaičiuojama šio Įstatymo 6 straipsnyje nustatyta tvarka. Iš naujo paskirta teisėjų valstybinė pensija skiriama nuo mėnesio, einančio po to mėnesio, kurį asmuo kreipėsi dėl teisėjų valstybinės pensijos skyrimo iš naujo, pirmosios dienos.
>>> 4. Apie aplinkybes, turinčias įtakos teisėjų valstybinei pensijai mokėti, šių pensijų gavėjai privalo pranešti Nacionalinei teismų administracijai ne vėliau kaip per 10 dienų nuo šių aplinkybių atsiradimo dienos. Jeigu apie šias aplinkybes nepranešama ir dėl to pensija permokama, permokėtos pensijos dydis išieškomas iš pensijos gavėjo, neapribojant kokiu nors terminu, Nacionalinės teismų administracijos vadovo sprendimu šio Įstatymo [[9 straipsnio]] nustatyta tvarka.
5. Kai teisėjų valstybinės pensijos gavėjas miršta, pensija jį laidojusiems asmenims išmokama už tą mėnesį, kurį teisėjų valstybinės pensijos gavėjas mirė, jei pensija dar nebuvo išmokėta.

### 9562a64e330b
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 7 str. 4 d. siunčia į 9 str., o 9 str. 2 d. ( teisėjų valstybinių pensijų įstatymas) siunčia atgal į 7 str. 4 d.
Reference: „9 straipsnio“ at 7 str. 4 d.
The other provision (9 str. 2 d.): Išskaityti iš teisėjų valstybinės pensijos pagal vykdomuosius dokumentus galima tik įstatymų nustatyta tvarka, o šio Įstatymo 7 straipsnio 4 dalyje nustatytais atvejais – Nacionalinės teismų administracijos vadovo sprendimu.
Adopted / register number of the citing law: Lietuvos Respublikos teisėjų valstybinių pensijų įstatymas

---

## Lietuvos Respublikos moterų ir vyrų lygių galimybių įstatymas
Citing article, whole:
1 straipsnis. Įstatymo paskirtis ir taikymas
>>> 1. Šio įstatymo paskirtis – užtikrinti, kad būtų įgyvendintos Lietuvos Respublikos Konstitucijoje įtvirtintos moterų ir vyrų lygios teisės, ir uždrausti bet kokią diskriminaciją dėl asmens lyties, ypač kai tai susiję su šeimine ar santuokine padėtimi, siekti lyčių pusiausvyros didelių įmonių, kaip jos apibrėžiamos Lietuvos Respublikos įmonių ir įmonių grupių atskaitomybės įstatyme, valdymo ir priežiūros organuose. Šio įstatymo nuostatos dėl lyčių pusiausvyros didelėse įmonėse taikomos toms įmonėms, kuriose sudaromos valdybos ir (ar) stebėtojų tarybos.
2. Šis įstatymas netaikomas šeimos ir privataus gyvenimo srityse.
3. Šiuo įstatymu siekiama užtikrinti Europos Sąjungos teisės aktų, nurodytų šio įstatymo priede, taikymą.

### 853f1568383b
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „siekti lyčių pusiausvyros didelių įmonių“ apibrėžiama pagal  įmonių ir įmonių grupių atskaitomybės įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta
A possible definition in the cited law: ['sentence', '4 str. 4 d.']
Every line of the cited law that uses the term in a defining sentence: none found in the whole law
Adopted / register number of the citing law: Lietuvos Respublikos moterų ir vyrų lygių galimybių įstatymas

---

## Lietuvos Respublikos baudžiamojo kodekso, patvirtinto 2000 m. rugsėjo 26 d. įstatymu Nr. VIII-1968, Baudžiamojo proceso kodekso, patvirtinto 2002 m. kovo 14 d. 
Citing article, whole:
24 straipsnis. Lygtinio paleidimo iš laisvės atėmimo vietų taikymas
>>> 1. Asmenims, lygtinai paleistiems iš laisvės atėmimo vietų pagal senojo Baudžiamojo kodekso [[54^2 ar 54^3 straipsnį]], nustatyti įpareigojimai, pareigos ir draudimai vykdomi ir po Bausmių vykdymo kodekso įsigaliojimo, kol pasibaigs paskirtos bausmės laikas.
>>> 2. Jeigu asmuo, lygtinai paleistas iš laisvės atėmimo vietos pagal senojo Baudžiamojo kodekso [[54^3 straipsnį]], per paskirtos bausmės laiką po naujojo Baudžiamojo kodekso ir Bausmių vykdymo kodekso įsigaliojimo neatlygina likusios nusikaltimu padarytos materialinės žalos dalies, teismas šį asmenį pasiunčia atlikti likusią laisvės atėmimo bausmės dalį.
>>> 3. Jeigu asmuo, lygtinai paleistas iš laisvės atėmimo vietos pagal senojo Baudžiamojo kodekso [[54^2 ar 54^3 straipsnį]], per neatliktos bausmės dalies laiką po naujojo Baudžiamojo kodekso ir Bausmių vykdymo kodekso įsigaliojimo padaro naują nusikalstamą veiką, teismas šiam asmeniui bausmę skiria vadovaudamasis naujojo Baudžiamojo kodekso 64 straipsnio taisyklėmis.

### 933a36f77128
Tool says: the reference is older than the law that has this title today.
Details: „54^2 ar 54^3 straipsnį“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas 54^3
Reference: „54^2 ar 54^3 straipsnį“ at 24 str. 1 d.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos baudžiamojo kodekso, patvirtinto 2000 m. rugsėjo 26 d. įstatymu Nr. VIII-1968, Baudžiamojo proceso kodekso, patvirtinto 2002 m. kovo 14 d. įstatymu Nr. IX-785, ir Bausmių vykdymo 

### c36114339d99
Tool says: the reference is older than the law that has this title today.
Details: „54^3 straipsnį“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas 54^3
Reference: „54^3 straipsnį“ at 24 str. 2 d.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos baudžiamojo kodekso, patvirtinto 2000 m. rugsėjo 26 d. įstatymu Nr. VIII-1968, Baudžiamojo proceso kodekso, patvirtinto 2002 m. kovo 14 d. įstatymu Nr. IX-785, ir Bausmių vykdymo 

### 3580deac51a6
Tool says: the reference is older than the law that has this title today.
Details: „54^2 ar 54^3 straipsnį“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas 54^3
Reference: „54^2 ar 54^3 straipsnį“ at 24 str. 3 d.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos baudžiamojo kodekso, patvirtinto 2000 m. rugsėjo 26 d. įstatymu Nr. VIII-1968, Baudžiamojo proceso kodekso, patvirtinto 2002 m. kovo 14 d. įstatymu Nr. IX-785, ir Bausmių vykdymo 

---

## Dėl kaimo vietovėje nuosavybės teise turinčių namus savininkų žemėnaudos  ir bendrosios jungtinės nuosavybės teisės
Citing article, whole:
5 straipsnis.
>>> ¶1 Pripažinti netekusiais galios Lietuvos Respublikos civilinio kodekso [[118, 132-141 straipsnius]], [[254 straipsnio antrąją dalį]] ir [[601 straipsnį]] bei Lietuvos Respublikos žemės kodekso 88 straipsnį.

### ed40079e460e
Tool says: the reference is older than the law that has this title today.
Details: „118, 132-141 straipsnius“ → Lietuvos Respublikos civilinio kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Civilinis kodeksa civilinio kodekso
Reference: „118, 132-141 straipsnius“ at 5 str. 1 d.
Register: the law that has this title today is in force since 2001-07-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos civilinio kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Civilinis kodeksas; būsena – galioja; priimtas 2000-07-18; įsigaliojo 2000-09-06; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.8A39C83848CB). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl kaimo vietovėje nuosavybės teise turinčių namus savininkų žemėnaudos  ir bendrosios jungtinės nuosavybės teisės

### 798beb8ab2fe
Tool says: the reference is older than the law that has this title today.
Details: „254 straipsnio antrąją dalį“ → Lietuvos Respublikos civilinio kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Civilinis kodeksa civilinio kodekso
Reference: „254 straipsnio antrąją dalį“ at 5 str. 1 d.
Register: the law that has this title today is in force since 2001-07-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos civilinio kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Civilinis kodeksas; būsena – galioja; priimtas 2000-07-18; įsigaliojo 2000-09-06; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.8A39C83848CB). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl kaimo vietovėje nuosavybės teise turinčių namus savininkų žemėnaudos  ir bendrosios jungtinės nuosavybės teisės

### 64c26a18e789
Tool says: the reference is older than the law that has this title today.
Details: „601 straipsnį“ → Lietuvos Respublikos civilinio kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Civilinis kodeksa civilinio kodekso
Reference: „601 straipsnį“ at 5 str. 1 d.
Register: the law that has this title today is in force since 2001-07-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos civilinio kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Civilinis kodeksas; būsena – galioja; priimtas 2000-07-18; įsigaliojo 2000-09-06; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.8A39C83848CB). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl kaimo vietovėje nuosavybės teise turinčių namus savininkų žemėnaudos  ir bendrosios jungtinės nuosavybės teisės

---

## Lietuvos Respublikos farmacijos įstatymas
Citing article, whole:
76 straipsnis. Įstatymo įsigaliojimas
>>> 1. Įstatymo 12 straipsnio 4 dalies, 14 straipsnio 8 dalies, 17 straipsnio 9 dalies, 18 straipsnio 5 dalies, 20 straipsnio 8 dalies, 60 straipsnio 6 dalies ir 61 straipsnio 1 dalies nuostatos dėl valstybės rinkliavų įvedimo įsigalioja nuo 2006 m. liepos 1 d. Iki šios dalies įsigaliojimo už šio įstatymo 12 straipsnio 4 dalyje, 14 straipsnio 8 dalyje, 17 straipsnio 9 dalyje, [[18 straipsnio 5 dalyje]], 20 straipsnio 8 dalyje, 60 straipsnio 6 dalyje ir 61 straipsnio 1 dalyje nustatytas valstybės institucijų teikiamas paslaugas ir dokumentų išdavimą mokamas sveikatos apsaugos ministro patvirtintas nustatyto dydžio atlyginimas.
2. Įstatymo 42 straipsnio 1 dalis įsigalioja nuo 2007 m. sausio 1 d.
3. Įstatymo 5 straipsnio 2 dalies nuostatos netaikomos farmakotechnikams, kurie turi farmacijos praktikos licenciją. Valstybinė vaistų kontrolės tarnyba juos įrašo į Vaistininko padėjėjų (farmakotechnikų) sąrašą, vadovaudamasi informacija apie išduotas ir galiojančias farmacijos praktikos licencijas.
4. Įstatymo 5 straipsnio 5 dalies nuostatos įsigalioja po vienų metų nuo Įstatymo įsigaliojimo dienos.
5. Neteko galios nuo 2012-09-06.
6. Juridiniai asmenys, turintys vaistinės veiklos licenciją (išskyrus, jeigu jie turi gamybinės visuomenės vaistinės licenciją parduoti (išduoti) kartinius vaistinius preparatus), kurie iki šio įstatymo įsigaliojimo tiekė juridiniams asmenims, turintiems asmens sveikatos priežiūros veiklos licenciją, vaistinius preparatus, gali tiekti vaistinius preparatus ne ilgiau kaip iki 2006 m. gruodžio 31 d.
7. Iki šio įstatymo įsigaliojimo įsteigti vaistinės filialai, kurie neatitinka nustatytų reikalavimų, gali vykdyti savo veiklą ne ilgiau kaip iki 2015 m. gruodžio 31 d.
8. Santykiai, kurie atsirado iki šio įstatymo įsigaliojimo, tęsiasi toliau, ir jiems taikomos šio įstatymo nuostatos. Įstatymai ir kiti teisės aktai, kurie reglamentavo šio įstatymo reglamentavimo sritims priskirtus santykius, galioja tiek, kiek neprieštarauja šiam įstatymui, išskyrus atvejus, kai šis įstatymas pirmenybę suteikia kitų įstatymų ar kitų teisės aktų nuostatoms.
9. Kitų Lietuvos Respublikos įstatymų nuostatos šio įstatymo reglamentuojamiems teisiniams santykiams taikomos tiek, kiek jų nereglamentuoja šis įstatymas.

Cited law (Lietuvos Respublikos farmacijos įstatymas): there is no heading „18 straipsnis“ in the law today.
Straipsnio „18 straipsnis“ antraštės puslapyje NĖRA. Gretimi rasti straipsniai: 17, 19 (iš viso antraščių: 93).

### a90d1c281bd9
Tool says: the cited place of the same law has been repealed.
Details: „18 straipsnio 5 dalyje“ → Lietuvos Respublikos farmacijos įstatymas 18
Reference: „18 straipsnio 5 dalyje“ at 76 str. 1 d.
COMPLETE list of the article numbers printed on the official page of the cited law (93), read to the end; 18 is not among them: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 19, 20, 21, 22, 23, 23^1, 24, 24^1, 24^2, 25, 26, 27, 28, 29, 29^2, 29^3, 29^4, 30, 31, 32, 33, 34, 34^1, 35, 35^1, 36, 37, 38, 39, 40, 41, 41^1, 41^2, 41^3, 41^4, 41^5, 41^6, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 51^1, 52, 53, 54, 55, 55^1, 56, 56^1, 56^2, 57, 58, 59, 61, 62, 63, 64, 65, 65^1, 66, 67, 68, 68^1, 69, 74, 75, 75^1, 76, 77, 78
The official page marks 18 as repealed from 2022-01-31.
Article 12 of the same law, named earlier in the sentence:
12 straipsnis. Paraiškos registruoti vaistinį preparatą nagrinėjimas ir registracijos pažymėjimo išdavimas
1. Valstybinė vaistų kontrolės tarnyba, gavusi paraišką registruoti vaistinį preparatą:
1) atlieka paraiškos registruoti vaistinį preparatą, kartu pateiktų dokumentų ir informacijos ekspertizę, padaro išvadą, ar jie atitinka nustatytus vaistinių preparatų registravimo reikalavimus;
2) gali pateikti vaistinį preparatą, jo pradines medžiagas, prireikus tarpinius produktus ar kitas sudedamąsias medžiagas tirti Valstybinės vaistų kontrolės tarnybos Vaistų kontrolės laboratorijai, siekdama įsitikinti, kad gamintojo taikomi kontrolės metodai ir su paraiška pateikti jų aprašymai yra tinkami;
3) gali pareikalauti, kad pareiškėjas papildytų su paraiška pateiktus dokumentus ir informaciją;
4) įsitikina, kad gamintojas ir (ar) importuotojas turi sąlygas gaminti ir (ar) kontroliuoti vaistinį preparatą pagal metodus, aprašytus kartu su paraiška registruoti vaistinį preparatą pateiktuose dokumentuose; pareiškėjui pateikus motyvuotą prašymą, Valstybinė vaistų kontrolės tarnyba gali leisti, kad tam tikros stadijos gamyba ir (ar) kontrolė būtų atliekama trečiųjų asmenų, kurie atitinka šiuos reikalavimus.
2. Vaistinio preparato registracijos pažymėjimas išduodamas arba motyvuotas atsisakymas jį išduoti priimamas ne vėliau kaip per 210 dienų nuo paraiškos, pateiktos pagal nustatytus reikalavimus, priėmimo dienos. Laikas, per kurį pareiškėjas pateikia Valstybinės vaistų kontrolės tarnybos pareikalautus papildomus dokumentus, informaciją ir prireikus paaiškinimus žodžiu ir (ar) raštu, į paraiškos nagrinėjimo laiką neįskaičiuojamas.
3. Priėmusi sprendimą registruoti vaistinį preparatą, Valstybinė vaistų kontrolės tarnyba:
1) išduoda pareiškėjui vaistinio preparato registracijos pažymėjimą ir informuoja jį apie patvirtintą vaistinio preparato charakteristikų santrauką;
2) įrašo vaistinį preparatą į Lietuvos Respublikos vaistinių preparatų registrą;
3) priskiria preparatą prie nereceptinių ar receptinių vaistinių preparatų vadovaudamasi šio įstatymo nustatytais vaistinių preparatų klasifikavimo kriterijais;
4) viešai visuomenės informavimo priemonėse praneša apie vaistinio preparato įregistravimą ir paskelbia jo charakteristikų santrauką, ženklinimą ir pakuotės lapelį, papildomas registracijos pažymėjimo sąlygas (toliau – registracijos sąlygos), jeigu tokios nustatytos vadovaujantis šio straipsnio 8 dalimi ir šio įstatymo 14 straipsnio 9 dalimi, ir šių sąlygų įvykdymo terminus;
5) parengia vaistinio preparato farmacinių, ikiklinikinių ir klinikinių tyrimų dokumentų, rizikos valdymo sistemos ir farmakologinio budrumo sistemos vertinimo protokolą, kuriame pateikia minėtų dokumentų, rizikos valdymo sistemos ir farmakologinio budrumo sistemos vertinimą. Vertinimo protokolas atnaujinamas gavus naujos informacijos apie preparato kokybę, saugumą ir veiksmingumą;
6) nedelsdama suteikia galimybę visuomenei susipažinti su vertinimo protokolo turiniu ir jame pateikto vertinimo motyvais, išskyrus konfidencialaus komercinio pobūdžio informaciją. Viešinamame vertinimo protokole turi būti pagrįstas sprendimas registruoti vaistinį preparatą, atskirai aptarta kiekviena indikacija ir protokolo pabaigoje pateikta santrauka, kurioje turi būti nurodytos vaistinio preparato vartojimo sąlygos. Santraukos tekstas turi būti suprantamas vartotojui.
4. Už paraiškos registruoti vaistinį preparatą, kartu pateiktų dokumentų ir informacijos ekspertizę, taip pat už registracijos pažymėjimo išdavimą mokama nustatyto dydžio valstybės rinkliava.
5. Jeigu Valstybinė vaistų kontrolės tarnyba, gavusi paraišką registruoti vaistinį preparatą pagal nacionalinę procedūrą, nustato, kad paraiška registruoti tą patį vaistinį preparatą nagrinėjama kitoje EEE valstybėje, paraiška nesvarstoma ir pareiškėjui siūloma ją pateikti pagal decentralizuotą procedūrą.
6. Jeigu Valstybinė vaistų kontrolės tarnyba, gavusi paraišką registruoti vaistinį preparatą pagal nacionalinę procedūrą, nustato, kad tas pats vaistinis preparatas registruotas kitoje EEE valstybėje, paraiška nesvarstoma ir pareiškėjui siūloma ją pateikti pagal savitarpio pripažinimo procedūrą.
7. Informacija apie pateiktas paraiškas registruoti vaistinį preparatą arba pakeisti vaistinio preparato registracijos pažymėjimo sąlygas tol, kol nepriimtas sprendimas, yra konfidenciali ir neskelbiama, išskyrus atvejus, kai Lietuvos Respublikos įstatymai arba Europos Sąjungos teisės aktai reikalauja šią informaciją atskleisti.
8. Valstybinė vaistų kontrolės tarnyba, priimdama sprendimą registruoti vaistinį preparatą, turi teisę nustatyti registracijos sąlygas (nurodydama, jeigu reikia, jų vykdymo terminus):
1) imtis priemonių saugiam vaistinio preparato vartojimui užtikrinti, kurios turi būti įtrauktos į rizikos valdymo sistemą;
2) atlikti poregistracinius saugumo tyrimus;
3) atsižvelgdama į vaistinio preparato keliamą riziką, taikyti papildomus įtariamų nepageidaujamų reakcijų registracijos ar pranešimo apie jas reikalavimus, susijusius su trumpesniais jų pateikimo terminais ir papildomos informacijos pateikimu;
4) taikyti kitas sąlygas ar apribojimus, susijusius su saugiu ir veiksmingu vaistinio preparato vartojimu;
5) imtis priemonių, kad būtų taikoma šio įstatymo reikalavimus atitinkanti farmakologinio budrumo sistema, atsižvelgiant į konkretų vaistinį preparatą;
6) atlikti poregistracinius veiksmingumo tyrimus.
Adopted / register number of the citing law: Lietuvos Respublikos farmacijos įstatymas

---

## Lietuvos Respublikos valiutos keityklos operatorių įstatymas
Citing article, whole:
3 straipsnis. Pagrindinės šio įstatymo sąvokos
1. Patronuojamoji įmonė – įmonė, kurioje kitas asmuo turi įstatinio kapitalo ir (arba) balsavimo teisių dalį, suteikiančią teisę kontroliuoti įmonės veiklą.
2. Patronuojančioji įmonė – įmonė, kuri turi kitos įmonės įstatinio kapitalo ir (arba) balsavimo teisių dalį, suteikiančią teisę kontroliuoti įmonės veiklą.
3. Valiutos keitykla – šio įstatymo nustatytus reikalavimus atitinkanti vieta, kurioje vykdomas valiutos keitimas.
4. Valiutos keityklos operatoriaus vadovas – valiutos keityklos operatoriaus administracijos vadovas, jo pavaduotojas, valdybos narys, jeigu valdyba sudaryta, ir asmuo, atsakingas už valiutos keityklos operatoriaus veiklą (struktūrinio padalinio vadovas), jeigu valiutos keityklos operatorius, be valiutos keitimo, tuo pačiu metu vykdo kitą veiklą.
5. Valiutos keityklos operatorių priežiūros institucija (toliau – priežiūros institucija) – Lietuvos bankas, šio ir kitų įstatymų nustatyta tvarka vykdantis valiutos keityklos operatorių veiklos priežiūrą.
6. Valiutos keityklos operatorius – Lietuvos Respublikoje įsteigtas juridinis asmuo, užsienio valstybėje įsteigto juridinio asmens ar kitos organizacijos padalinys, kurie valdo valiutos keityklą (keityklas), arba Europos ekonominės erdvės valstybėje įsteigta finansų įmonė, kuri valiutos keitimo paslaugas teikia neįsteigusi padalinio Lietuvos Respublikoje, šio įstatymo nustatyta tvarka įrašyti į valiutos keityklos operatorių sąrašą.
7. Valiutos keityklos operatorių sąrašas – viešai skelbiamas priežiūros institucijos tvarkomas sąrašas, į kurį įrašomi valiutos keityklos operatoriai.
8. Valiutos keitimas – užsienio valiutos pirkimas ir (arba) pardavimas grynaisiais pinigais.
9. Valiutos keitimo veikla – veikla, kuria siekiama gauti pajamų iš valiutos keitimo paslaugų teikimo.
10. Užsienio valstybė – valstybė, išskyrus Lietuvos Respubliką.
>>> 11. Kitos šiame įstatyme vartojamos sąvokos suprantamos taip, kaip jos apibrėžtos Lietuvos Respublikos finansų įstaigų įstatyme (toliau – Finansų įstaigų įstatymas).
ANTRASIS SKIRSNIS
VALIUTOS KEITYKLOS OPERATORIAUS VALDYMAS IR VEIKLA

### 4c1509e8df51
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „Respublikos finansų įstaigų įstatyme toliau“ apibrėžiama pagal  finansų įstaigų įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta
A possible definition in the cited law: ['heading', '4 str.']
Every line of the cited law that uses the term in a defining sentence: 1. Šis Įstatymas nustato, kokios paslaugos yra laikomos finansinėmis paslaugomis, reikalavimus finansų įmonių ir kredito įstaigų, kurios verčiasi finansinių paslaugų teikimu, steigėjams, dalyviams bei vadovams, šių teises ir pareigas, finansų įstaigų steigimo, veiklos, jos pabaigos ir pertvarkymo sąlygas, tvarką bei ypatumus, taip pat finansų įstaigų, teikiančių licencines finansines paslaugas, veiklos priežiūros sąlygas, tvarką bei ypatumus. | 2. Šis Įstatymas taikomas visoms finansų įstaigoms – Lietuvos Respublikos juridiniams asmenims ir užsienio valstybių finansų įstaigų padaliniams, kurie veikia Lietuvos Respublikoje ir verčiasi finansinių paslaugų, nustatytų šio Įstatymo 3 straipsnyje, teikimu Lietuvos Respublikoje, jeigu Lietuvos Respublikos tarptautinės sutartys nenustato ko kita. | 4. Balansinis finansinis turtas – grynieji pinigai kasoje, pinigai sąskaitose bankuose ir kitose kredito įstaigose, reikalavimo teisės į finansų įstaigai mokėtinas pinigų sumas arba pagal paskolų sutartis grąžintiną kitokį turtą, įsigytus skolos vertybinius popierius, kitus finansų įstaigos kliento įsipareigojimus mokėti, grąžinti arba perleisti finansinį turtą, nuosavybės vertybiniai popieriai arba kitokios teisės. | 5. Bendrieji atidėjiniai (atidėjimai) – tam tikros sukauptos piniginės lėšos, sudaromos ir skirtos galimiems finansų įstaigos veiklos nuostoliams sumažinti (padengti). | 6. Finansinė garantija – finansų įstaigos įstatymų nustatyta tvarka suteikta garantija, kuria neatšaukiamai įsipareigojama išmokėti garantijoje nustatytą pinigų sumą, jeigu bus įvykdytos visos garantijoje nurodytos sąlygos. | 7. Finansų įmonė – Lietuvos Respublikos įmonė arba užsienio valstybės įmonės padalinys, kurie veikia Lietuvos Respublikoje įstatymų ar Europos Sąjungos teisės aktų, reglamentuojančių finansinių paslaugų teikimą ir finansų įstaigų veiklą, nustatyta tvarka ir kurių pagrindinę veiklos dalį sudaro vienos arba daugiau šio Įstatymo 3 straipsnio 1 dalyje, išskyrus 1 punktą, nurodytų finansinių paslaugų teikimas.
Adopted / register number of the citing law: Lietuvos Respublikos valiutos keityklos operatorių įstatymas

---

## Lietuvos Respublikos amnestijos už kai kurių operacijų užsienio valiuta norminių aktų pažeidimą įstatymas
Citing article, whole:
1 straipsnis. Amnestijos taikymas ir vykdymas
1. Lietuvos Respublikos Seimas, atsižvelgdamas į tai, kad 1993 metais, įvedus Lietuvos nacionalinę valiutą litą, įvairiems atsiskaitymams buvo naudojama Rusijos valiuta rublis ir padarytos veikos, numatytos iki 1995 m. sausio 1 d. galiojusiame Lietuvos Respublikos baudžiamojo kodekso 87 straipsnyje, vadovaudamasis teisingumo principais, priima šį įstatymą.
2. Atleisti nuo baudžiamosios atsakomybės asmenis, nuo 1993 m. rugpjūčio 1 d. iki 1995 m. sausio 1 d. padariusius veikas, numatytas iki 1995 m. sausio 1 d. galiojusiame Baudžiamojo kodekso 87 straipsnyje (dabar galioja Baudžiamojo kodekso 329 straipsnis) už operacijų Rusijos valiuta taisyklių pažeidimą.
3. Asmenims, padariusiems veikas, pažeidžiančias operacijų kita užsienio valiuta taisykles, ši amnestija netaikoma.
4. Asmenis, nuteistus už operacijų Rusijos valiuta taisyklių pažeidimą, atleisti nuo neatliktos bausmės, o nuteistiesiems už kelis nusikaltimus sumažinti bausmę ta bausmės dalimi, kuri buvo paskirta už operacijų Rusijos valiuta taisyklių pažeidimą. Jeigu buvo naudojama kartu ir kita užsienio valiuta, asmenys nuo bausmės neatleidžiami ir bausmė nemažinama.
5. Baudžiamosios bylos, kuriose tiriamos veikos dėl operacijų Rusijos valiuta taisyklių pažeidimų, padarytos šio įstatymo 2 dalyje nurodytu laikotarpiu, nutraukiamos ir naujos dėl nurodytų veikų – nekeliamos.
6. Šį įstatymą vykdo:
1) teismai – asmenims, kurių bylos neišnagrinėtos arba išnagrinėtos ir nuosprendžiai įsiteisėję, bausmės vykdymas atidėtas;
2) kvotos ir tardymo organai – asmenims, kurių bylos ir medžiagos tiriamos;
3) policijos komisariatai – asmenims, nuteistiems pataisos darbais be laisvės atėmimo.
7. Kvotos, tardymo ir policijos institucijų nutarimai dėl amnestijos taikymo turi būti patvirtinti apylinkės teismo teisėjo.
>>> 8. Ginčytinus klausimus dėl amnestijos taikymo sprendžia Lietuvos Respublikos teismai Baudžiamojo proceso kodekso [[414 straipsnio]] nustatyta tvarka.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS ALGIRDAS BRAZAUSKAS
______________

### db59247beae6
Tool says: the reference is older than the law that has this title today.
Details: „414 straipsnio“ → Lietuvos Respublikos baudžiamojo proceso kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Baudžia baudžiamojo proceso kodekso
Reference: „414 straipsnio“ at 1 str. 8 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo proceso kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Baudžiamojo proceso kodeksas; būsena – galioja; priimtas 2002-03-14; įsigaliojo 2002-04-09; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.EC588C321777). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos amnestijos už kai kurių operacijų užsienio valiuta norminių aktų pažeidimą įstatymas

---

## Lietuvos Respublikos darbo kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas
Citing article, whole:
5 straipsnis. Įstatymų pripažinimas netekusiais galios
¶1 Įsigaliojus šiam įstatymui, pripažįstami netekusiais galios:
1) Lietuvos Respublikos darbo kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas Nr. IX-926 su visais pakeitimais ir papildymais;
2) Lietuvos Respublikos darbo tarybų įstatymas Nr. IX-2500 su visais pakeitimais ir papildymais;
3) Lietuvos Respublikos įdarbinimo per laikinojo įdarbinimo įmones įstatymas Nr. XI-1379 su visais pakeitimais ir papildymais;
>>> 4) Lietuvos Respublikos garantijų komandiruotiems darbuotojams įstatymas Nr. X-199 su visais pakeitimais ir papildymais;
5) Lietuvos Respublikos delspinigių nustatymo už išmokų, susijusių su darbo santykiais, pavėluotą mokėjimą įstatymas Nr. I-1214 su visais pakeitimais ir papildymais.

### 5082d5bb652b
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2017-07-01: Lietuvos Respublikos garantijų komandiruotiems darbuotojams įstatymas
Register: the cited law is not in force since 2017-07-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos garantijų komandiruotiems darbuotojams įstatymas; būsena – negalioja; priimtas 2005-05-12; įsigaliojo 2005-05-28; nebegalioja nuo 2017-07-01 (https://e-tar.lt/portal/lt/legalAct/TAR.7C6FDDF4284A). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos darbo kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas

---

## Lietuvos Respublikos organizuoto nusikalstamumo prevencijos įstatymas
Citing article, whole:
23 straipsnis. Įstatymo pripažinimas netekusiu galios
>>> ¶1 Įsigaliojus šiam įstatymui netenka galios Lietuvos Respublikos organizuoto nusikalstamumo užkardymo įstatymas Nr. VIII-353 su visais pakeitimais ir papildymais.
¶2 Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
¶3 Respublikos Prezidentas Gitanas Nausėda
¶4 Pakeitimai:
1.
¶5 Lietuvos Respublikos Seimas, Įstatymas
¶6 Lietuvos Respublikos organizuoto nusikalstamumo prevencijos įstatymo Nr. XIII-3068 4 straipsnio pakeitimo įstatymas

### e073aa6578a3
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2020-07-01: Lietuvos Respublikos organizuoto nusikalstamumo užkardymo įstatymas
Register: the cited law is not in force since 2020-07-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos organizuoto nusikalstamumo užkardymo įstatymas; būsena – negalioja; priimtas 1997-07-01; įsigaliojo 1997-07-23; nebegalioja nuo 2020-07-01 (https://e-tar.lt/portal/lt/legalAct/TAR.67E8ECAA4910). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos organizuoto nusikalstamumo prevencijos įstatymas

---

## Dėl amnestijos
Citing article, whole:
6 straipsnis.
¶1 Amnestija netaikoma:
1) asmenims, nuteistiems pagal Lietuvos Respublikos įstatymą „Dėl atsakomybės už Lietuvos gyventojų genocidą“;
2) asmenims, kuriems buvo taikytas 1990 m. gegužės 8 d. Lietuvos Respublikos įstatymas „Dėl amnestijos atstačius nepriklausomą Lietuvos valstybę“ arba 1993 m. birželio 15 d. Lietuvos Respublikos įstatymas „Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą“, arba suteikta malonė;
3) asmenims, kuriems mirties bausmė pakeista laisvės atėmimu iki gyvos galvos, ir asmenims, padariusiems kelis nusikaltimus, jeigu bent dėl vieno iš tų nusikaltimų įstatymas amnestijos nenumato;
4) asmenims, kurie, neatlikę viso teismo paskirtojo bausmės laiko, buvo anksčiau atleisti lygtinai nuo bausmės prieš terminą arba lygtinai paleisti iš laisvės atėmimo vietų ir vėl padarė tyčinį nusikaltimą paskutiniosios neatliktosios bausmės dalies metu;
>>> 5) asmenims, nuteistiems už valstybės išdavimą (Baudžiamojo kodekso 62 straipsnis); šnipinėjimą (Baudžiamojo kodekso 63 straipsnis); kėsinimąsi į Lietuvos Respublikos Prezidento, Seimo nario, Ministro Pirmininko, ministro arba kito pareigūno gyvybę (Baudžiamojo kodekso 64 straipsnis); kėsinimąsi į užsienio valstybės atstovo gyvybę (Baudžiamojo kodekso 65 straipsnis); diversiją (Baudžiamojo kodekso 66 straipsnis); kenkimą (Baudžiamojo kodekso 67 straipsnis); viešus raginimus smurtu pažeisti Lietuvos Respublikos suverenitetą (Baudžiamojo kodekso 68 straipsnis); karo kurstymą (Baudžiamojo kodekso 69 straipsnis); antivalstybinių organizacijų kūrimą ir aktyvų dalyvavimą jų veikloje (Baudžiamojo kodekso 70 straipsnis); banditizmą (Baudžiamojo kodekso [[75 straipsnis]]); masines riaušes (Baudžiamojo kodekso [[78 straipsnis]]); vengimą eilinio šaukimo į tikrąją krašto apsaugos tarnybą (Baudžiamojo kodekso [[79 straipsnis]]); tyčinį nužudymą sunkinančiomis aplinkybėmis (Baudžiamojo kodekso 105 straipsnis); išžaginimą (Baudžiamojo kodekso 118 straipsnio 3 ir 4 dalys); įkaitų paėmimą (Baudžiamojo kodekso 131^1 straipsnis); kėsinimąsi į policininko ar policijos rėmėjo gyvybę (Baudžiamojo kodekso 203^1 straipsnis); nusikalstamo susivienijimo organizavimą, vadovavimą ar dalyvavimą jame (Baudžiamojo kodekso 227^1 straipsnis); asmens terorizavimą (Baudžiamojo kodekso 227^2 straipsnis); šaunamojo ginklo, šaudmenų ar sprogstamųjų medžiagų grobimą (Baudžiamojo kodekso 234^1 straipsnis); radioaktyviųjų medžiagų grobimą (Baudžiamojo kodekso 234^2 straipsnis); nusikalstamų grupių ginklavimą (Baudžiamojo kodekso 234^4 straipsnis); orlaivio nuvarymą (Baudžiamojo kodekso 249^2 straipsnis); plėšimą (Baudžiamojo kodekso 272 straipsnio 3 dalis); turto prievartavimą (Baudžiamojo kodekso 273 straipsnis); sukčiavimą (Baudžiamojo kodekso 274 straipsnio 3 dalis); turto pasisavinimą arba iššvaistymą (Baudžiamojo kodekso 275 straipsnio 3 dalis); turto sunaikinimą arba sužalojimą tyčia (Baudžiamojo kodekso 278 straipsnio 2 dalis); kyšio priėmimą (Baudžiamojo kodekso 282 straipsnis); operacijų su pinigais ir vertybiniais popieriais taisyklių pažeidimą (Baudžiamojo kodekso 329 straipsnis) bei už nusikaltimus, padarytus laisvės atėmimo vietose.

### 3f89c818d8d2
Tool says: the reference is older than the law that has this title today.
Details: „75 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „75 straipsnis“ at 6 str. 1 d. 5 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### 9e7ca2242651
Tool says: the reference is older than the law that has this title today.
Details: „78 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „78 straipsnis“ at 6 str. 1 d. 5 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### 186a1775a527
Tool says: the reference is older than the law that has this title today.
Details: „79 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „79 straipsnis“ at 6 str. 1 d. 5 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

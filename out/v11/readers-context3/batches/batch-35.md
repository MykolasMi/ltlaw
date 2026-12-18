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
1) už piktnaudžiavimą oficialiais įgaliojimais (Baudžiamojo kodekso 74^2 straipsnis); susisiekimo kelių ir transporto priemonių sugadinimą (Baudžiamojo kodekso 85 straipsnis); tyčinį nužudymą (Baudžiamojo kodekso 104 straipsnis); motinos tyčinį nužudymą savo naujagimio (Baudžiamojo kodekso 106 straipsnis); tyčinį sunkų kūno sužalojimą, užkrėtimą liga ar kitokį susargdinimą (Baudžiamojo kodekso 111 straipsnis); išžaginimą (Baudžiamojo kodekso 118 straipsnio 1 ir 2 dalys); chuliganizmą (Baudžiamojo kodekso 225 straipsnio 2 ir 3 dalys); neteisėtą psichotropinių ar narkotinių medžiagų gaminimą, įsigijimą, laikymą, gabenimą, siuntimą, pardavimą ar kitokį platinimą (Baudžiamojo kodekso 232^1 straipsnio 2 dalis); neteisėtą šaunamojo ginklo, šaudmenų, sprogmenų ir sprogstamųjų medžiagų nešiojimą, laikymą, įsigijimą, gaminimą ir realizavimą (Baudžiamojo kodekso 234 straipsnio 2 dalis); transporto priemones vairuojančių asmenų pažeidimą eismo saugumo ar transporto priemonių eksploatavimo taisyklių (Baudžiamojo kodekso 246 straipsnio 4 ir 5 dalys); vagystę (Baudžiamojo kodekso 271 straipsnio 2, 3 ir 4 dalys); plėšimą (Baudžiamojo kodekso 272 straipsnio 1 dalis); turto prievartavimą (Baudžiamojo kodekso 273 straipsnio 1 dalis); sukčiavimą (Baudžiamojo kodekso 274 straipsnio 1 dalis); tarnybos įgaliojimų viršijimą (Baudžiamojo kodekso 287 straipsnis); poveikį liudytojui, nukentėjusiajam, ekspertui, specialistui, revizoriui ar vertėjui (Baudžiamojo kodekso 297 straipsnis); kišimąsi į kvotėjo, tardytojo, prokuroro, teisėjo ar teismo antstolio veiklą (Baudžiamojo kodekso 298 straipsnio 3 dalis); kontrabandą (Baudžiamojo kodekso 312 straipsnio 1 ir 2 dalys); pinigų plovimą (Baudžiamojo kodekso 326 straipsnis); netikrų pinigų ar vertybinių popierių pagaminimą, laikymą arba paleidimą apyvarton (Baudžiamojo kodekso 327 straipsnis); operacijų su pinigais ar vertybiniais popieriais norminių aktų pažeidimą (Baudžiamojo kodekso 329 straipsnis);
>>> 2) už neteisėtą užsieniečių gabenimą per Lietuvos Respublikos valstybės sieną arba neteisėtai valstybės sieną perėjusių užsieniečių gabenimą Lietuvos Respublikos teritorijoje (Baudžiamojo kodekso [[82^1 straipsnio 2 dalis]]); išžaginimą (Baudžiamojo kodekso 118 straipsnio 3 dalis); įkaitų paėmimą (Baudžiamojo kodekso 131^1 straipsnio 1 dalis); prekybą žmonėmis (Baudžiamojo kodekso 131^3 straipsnio 1 dalis); nusikalstamą susivienijimą (Baudžiamojo kodekso 227^1 straipsnio 1 dalis); žmogaus terorizavimą (Baudžiamojo kodekso 227^2 straipsnis); teroro aktą (Baudžiamojo kodekso 227^3 straipsnio 1 ir 2 dalys); neteisėtą psichotropinių ar narkotinių medžiagų gaminimą, įsigijimą, laikymą, gabenimą, siuntimą, pardavimą ar kitokį platinimą (Baudžiamojo kodekso 232^1 straipsnio 3 dalis); psichotropinių ar narkotinių medžiagų grobimą (Baudžiamojo kodekso 232^2 straipsnio 1 ir 2 dalys); šaunamojo ginklo, šaudmenų, sprogmenų ar sprogstamųjų medžiagų grobimą (Baudžiamojo kodekso 234^1 straipsnis); orlaivio nuvarymą (Baudžiamojo kodekso 249^2 straipsnio 1 dalis); plėšimą (Baudžiamojo kodekso 272 straipsnio 2 dalis); turto prievartavimą (Baudžiamojo kodekso [[273 straipsnio 2 dalis]]); sukčiavimą (Baudžiamojo kodekso [[274 straipsnio 2 dalis]]); turto pasisavinimą arba iššvaistymą (Baudžiamojo kodekso [[275 straipsnio 3 dalis]]); turto sunaikinimą ar sužalojimą tyčia (Baudžiamojo kodekso [[278 straipsnio 2 dalis]]); kyšio priėmimą (Baudžiamojo kodekso [[282 straipsnio 1 dalis]]).

### 14a817823c60
Tool says: the reference is older than the law that has this title today.
Details: „273 straipsnio 2 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „273 straipsnio 2 dalis“ at 3 str. 3 d. 2 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### db5e941870d2
Tool says: the reference is older than the law that has this title today.
Details: „274 straipsnio 2 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „274 straipsnio 2 dalis“ at 3 str. 3 d. 2 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### 89bfc21720c3
Tool says: the reference is older than the law that has this title today.
Details: „275 straipsnio 3 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „275 straipsnio 3 dalis“ at 3 str. 3 d. 2 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### 34a5470b518b
Tool says: the reference is older than the law that has this title today.
Details: „278 straipsnio 2 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „278 straipsnio 2 dalis“ at 3 str. 3 d. 2 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### f350983c58c6
Tool says: the reference is older than the law that has this title today.
Details: „282 straipsnio 1 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „282 straipsnio 1 dalis“ at 3 str. 3 d. 2 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### 8aa3588d4c39
Tool says: the reference is older than the law that has this title today.
Details: „82^1 straipsnio 2 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „82^1 straipsnio 2 dalis“ at 3 str. 3 d. 2 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

---

## Lietuvos Respublikos baudžiamojo kodekso, patvirtinto 2000 m. rugsėjo 26 d. įstatymu Nr. VIII-1968, Baudžiamojo proceso kodekso, patvirtinto 2002 m. kovo 14 d. 
Citing article, whole:
48 straipsnis. Pasiūlymai Lietuvos Respublikos Vyriausybei, generaliniam prokurorui, Teismų tarybai ir apylinkių teismų pirmininkams
1. Lietuvos Respublikos Vyriausybė ar jos įgaliota institucija iki 2003 m. gegužės 1 d. patvirtina:
1) nusikalstamų veikų, jas padariusių asmenų bei nukentėjusių asmenų centralizuotos apskaitos tvarką;
2) priemonių, sudarysiančių sąlygas teisėsaugos institucijoms ir teismams sklandžiai pradėti taikyti naujojo Baudžiamojo kodekso, naujojo Baudžiamojo proceso kodekso ir Bausmių vykdymo kodekso reikalavimus, planą bei lėšas, būtinas jam įgyvendinti.
>>> 2. Lietuvos Respublikos Vyriausybė ar jos įgaliota institucija parengia teisės akto projektą dėl Operatyvinės veiklos įstatymo ir naujojo Baudžiamojo proceso kodekso nuostatų suderinimo.
3. Generalinis prokuroras, suderinęs su Lietuvos Respublikos Vyriausybės įgaliota institucija, iki 2003 m. gegužės 1 d. patvirtina:
1) ikiteisminio tyrimo pradžios registravimo tvarką;
2) proceso dokumentų (blankų) pavyzdžius;
3) proceso dalyvių susipažinimo su bylos medžiaga ikiteisminio tyrimo metu rekomendacijas;
4) kardomosiomis priemonėmis (išskyrus suėmimą) nustatytų sąlygų laikymosi kontrolės tvarkos rekomendacijas;
5) fotografavimo, filmavimo, matavimo, rankų atspaudų, pavyzdžio genetinei daktiloskopijai paėmimo tvarkos rekomendacijas.
4. Generalinis prokuroras iki 2003 m. gegužės 1 d. patvirtina:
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

### ee6b5fff632f
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2013-01-01: Lietuvos Respublikos operatyvinės veiklos įstatymas
Register: the cited law is not in force since 2013-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos operatyvinės veiklos įstatymas; būsena – negalioja; priimtas 2002-06-20; įsigaliojo 2002-06-28; nebegalioja nuo 2013-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.AAC3F61596EE). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos baudžiamojo kodekso, patvirtinto 2000 m. rugsėjo 26 d. įstatymu Nr. VIII-1968, Baudžiamojo proceso kodekso, patvirtinto 2002 m. kovo 14 d. įstatymu Nr. IX-785, ir Bausmių vykdymo 

---

## Lietuvos Respublikos politinių organizacijų įstatymas
Citing article, long: the part in question whole, the rest shortened:
38 straipsnis. Įstatymo įsigaliojimas ir taikymas
>>> 1. 2026 m. balandžio 1 d. netenka galios šio įstatymo [[8 straipsnio 9 dalis]].
>>> 2. 2026 m. balandžio 1 d. netenka galios šio įstatymo [[8 straipsnio 10 dalis]].
3. 2026 m. balandžio 1 d. šis įstatymas papildomas 8^1 straipsniu:
„8^1 straipsnis. Politinių organizacijų narių registras
1. Politinių organizacijų narių registras – tai Politinių organizacijų narių registro informacinėje sistemoje tvarkomas duomenų apie politinių organizacijų narius rinkiny […]
2. Politinių organizacijų narių registro informacinės sistemos objektas – politinių organizacijų nariai. Šioje informacinėje sistemoje tvarkomi šie politinės organizacijo […]
3. Politinių organizacijų narių registro informacinės sistemos paskirtis – registruoti šio straipsnio 2 dalyje nurodytus objektus, rinkti, kaupti, apdoroti, sisteminti, s […]
4. Politinių organizacijų narių registro informacinės sistemos, jos duomenų ir šioje informacinėje sistemoje tvarkomų asmens duomenų valdytoja yra Teisingumo ministerija.
5. Politinių organizacijų narių registro informacinės sistemos tvarkytojas ir registro duomenų tvarkytojas paskiriami teisingumo ministro įsakymu, kuriuo tvirtinami Polit […]
6. Politinių organizacijų narių įregistravimo Politinių organizacijų narių registro informacinėje sistemoje ir išregistravimo iš jos tvarka nustatoma šios informacinės si […]
7. Asmuo tampa politinės organizacijos nariu nuo jo duomenų įregistravimo Politinių organizacijų narių registro informacinėje sistemoje dienos. Asmens narystė politinėje  […]
8. Politinei organizacijai įstatuose nustatyta tvarka priėmus sprendimą priimti asmenį į politinę organizaciją arba gavus politinės organizacijos nario prašymą nutraukti  […]
9. Politinės organizacijos narys narystę politinėje organizacijoje gali nutraukti politinės organizacijos įstatuose nustatyta tvarka arba pateikdamas prašymą Politinių or […]
10. Politinių organizacijų narių registro duomenų tvarkytojas gali atsisakyti įregistruoti Politinių organizacijų narių registro informacinės sistemos objektą tik šiais a […]
1) politinės organizacijos vadovas arba jo įgaliotas asmuo pateikė prašymą įregistruoti šios informacinės sistemos objektą arba pakeisti šio objekto duomenis neturėdamas  […]
2) pateiktas netinkamos formos prašymas;
3) pateiktame prašyme nurodyti ne visi šio straipsnio 2 dalyje nurodyti duomenys arba jie yra netikslūs ar klaidingi;
4) pateikti asmens duomenys įtraukti į kitos politinės organizacijos narių sąrašą;
5) asmuo neatitinka šio įstatymo 5 straipsnyje nustatytų reikalavimų;
6) asmuo pripažintas neveiksniu politinės veiklos srityje arba apribotas jo veiksnumas dalyvauti politinėje veikloje;
7) inicijuojamas politinės organizacijos likvidavimas arba politinė organizacija turi reorganizuojamos ar likviduojamos organizacijos teisinį statusą.
11. Atsisakymas įregistruoti Politinių organizacijų narių registro informacinės sistemos objektą, keisti jo duomenis ar išregistruoti šį objektą gali būti skundžiamas tei […]
12. Politinių organizacijų narių registro informacinėje sistemoje tvarkomi duomenys turi prima facie galią ir tvarkomi bei saugomi vadovaujantis šiuo įstatymu, Politinių  […]
13. Politinių organizacijų narių registro informacinės sistemos objektai įregistruojami Politinių organizacijų narių registro informacinėje sistemoje ir išregistruojami i […]
14. Politinių organizacijų narių registro informacinėje sistemoje tvarkomi duomenys, informacija, šiai informacinei sistemai pateikti dokumentai ir (ar) jų kopijos teikia […]
15. Žurnalistai Lietuvos Respublikos visuomenės informavimo įstatymo nustatytomis sąlygomis iš Politinių organizacijų narių registro informacinės sistemos turi teisę gaut […]
4. 2026 m. balandžio 1 d. įsigalioja tokia šio įstatymo 9 straipsnio 5 dalies redakcija:
„5. Jeigu politinėje organizacijoje ilgiau kaip 6 mėnesius yra mažiau narių, negu jai įsteigti būtinas steigėjų skaičius, ir šios politinės organizacijos suvažiavimas (su […]
5. Šio įstatymo 21 straipsnio 1 dalyje nustatytus kriterijus atitinkanti politinė partija, kuri iki šio įstatymo įsigaliojimo dienos, vadovaujantis Lietuvos Respublikos p […]
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
Respublikos Prezidentas Gitanas Nausėda
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos politinių organizacijų įstatymo Nr. XIV-1415 38 straipsnio pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos politinių organizacijų įstatymo Nr. XIV-1415 2, 4, 5, 6, 7, 8, 9, 10, 21, 23, 24, 26, 33, 35 ir 38 straipsnių pakeitimo įstatymas

Cited law (Lietuvos Respublikos politinių organizacijų įstatymas), 8 straipsnis today:
8 straipsnis. Politinių organizacijų registravimas
1. Politinės organizacijos registruojamos Juridinių asmenų registro informacinėje sistemoje.
2. Ne pagal šį įstatymą registruoti juridiniai asmenys negali būti pertvarkomi ir Juridinių asmenų registro informacinėje sistemoje registruojami kaip politinės organizacijos.
3. Politinėms organizacijoms įregistruoti ir išregistruoti būtini pateikti dokumentai, politinių organizacijų registravimo, išregistravimo ir politinių organizacijų duomenų ir įstatų pakeitimų registravimo tvarka nustatomi Juridinių asmenų registro informacinės sistemos nuostatuose.
4. Politinių organizacijų Juridinių asmenų registro informacinei sistemai pateikiamų duomenų tikrumas, įstatų, programos ar jų pakeitimų, politinės organizacijos pavadinimo atitiktis įstatymų nustatytiems reikalavimams patvirtinami ir dokumentai, patvirtinantys, kad politinę organizaciją galima registruoti, nes šio įstatymo nustatyti reikalavimai įvykdyti ir atsirado šiame įstatyme numatytos aplinkybės, per 20 darbo dienų nuo visų Juridinių asmenų registro informacinės sistemos nuostatuose nurodytų dokumentų ir duomenų gavimo dienos surašomi teisingumo ministro nustatyta tvarka.
5. Jeigu pateikti ne visi Juridinių asmenų registro informacinės sistemos nuostatuose nurodyti dokumentai ir duomenys, Lietuvos Respublikos teisingumo ministerija ne vėliau kaip per 10 darbo dienų nuo jų gavimo dienos apie tai raštu praneša politinės organizacijos steigėjų įgaliotam atstovui, nurodydama, kokie trūkumai turi būti ištaisyti, ir nustatydama ne trumpesnį kaip 5 darbo dienų terminą trūkumams pašalinti. Jeigu per šį terminą trūkstami dokumentai ir duomenys nepateikiami, politinės organizacijos pateiktų dokumentų nagrinėjimas nutraukiamas. Kai yra pateikti visi trūkstami dokumentai ir duomenys, nuo šių dokumentų ir duomenų pateikimo dienos 20 darbo dienų terminas skaičiuojamas iš naujo.
6. Teisingumo ministerija atsisako patvirtinti politinės organizacijos pateiktų duomenų tikrumą ir įstatų, programos ar jų pakeitimų atitiktį įstatymų nustatytiems reikalavimams, jeigu yra šio įstatymo 4 straipsnio 3 dalyje nurodytos aplinkybės, politinės organizacijos įstatai, programa ar pakeitimai prieštarauja Civiliniam kodeksui, šiam ar kitiems įstatymams arba pateikti duomenys neatitinka tikrovės. Teisingumo ministerija, gavusi prašymą patvirtinti politinės organizacijos pateiktų duomenų tikrumą ir įstatų, programos ar jų pakeitimų atitiktį įstatymų nustatytiems reikalavimams, turi teisę kreiptis į Lietuvos Respublikos valstybės saugumo departamentą, Policijos departamentą prie Lietuvos Respublikos vidaus reikalų ministerijos, Lietuvos Respublikos generalinę prokuratūrą, o nusprendusi – ir į kitas institucijas su prašymu nurodyti, ar jos, atsižvelgdamos į šio įstatymo 4 straipsnio 3 dalyje nurodytus pagrindus, kuriems esant politinėms organizacijoms draudžiama steigtis ir veikti, pagal kompetenciją turi teiktinos informacijos apie šią politinę organizaciją ir jos valdymo organų narius. Šioje dalyje nurodytos institucijos informaciją Teisingumo ministerijai pateikia ne vėliau kaip per 10 darbo dienų nuo prašymo pateikti šią informaciją gavimo institucijoje dienos. Teisingumo ministerija įvertina pateiktą informaciją ir priima sprendimą dėl politinės organizacijos duomenų tikrumo, įstatų, programos, jų pakeitimų ir pavadinimo atitikties įstatymų nustatytiems reikalavimams patvirtinimo arba atsisakymo juos patvirtinti.
7. Teisingumo ministerijos atsisakymas patvirtinti politinės organizacijos pateikiamų duomenų tikrumą, įstatų, programos, jų pakeitimų ir pavadinimo atitiktį įstatymų nustatytiems reikalavimams per vieną mėnesį nuo atsisakymo gavimo dienos gali būti skundžiamas administraciniam teismui įstatymų nustatyta tvarka.
8. Politinės organizacijos laikomos įsteigtomis nuo jų įregistravimo Juridinių asmenų registro informacinėje sistemoje dienos.
9. Neteko galios nuo 2026-04-01
10. Neteko galios nuo 2026-04-01

### c239b123b72b
Tool says: the cited place of the same law has been repealed.
Details: „8 straipsnio 9 dalis“ → Lietuvos Respublikos politinių organizacijų įstatymas 8 str. 9 d.
Reference: „8 straipsnio 9 dalis“ at 38 str. 1 d.
The official page marks 8 str. 9 d. as repealed from 2026-04-01.
Adopted / register number of the citing law: Lietuvos Respublikos politinių organizacijų įstatymas

### cf8a7d73a1fa
Tool says: the cited place of the same law has been repealed.
Details: „8 straipsnio 10 dalis“ → Lietuvos Respublikos politinių organizacijų įstatymas 8 str. 10 d.
Reference: „8 straipsnio 10 dalis“ at 38 str. 2 d.
The official page marks 8 str. 10 d. as repealed from 2026-04-01.
Adopted / register number of the citing law: Lietuvos Respublikos politinių organizacijų įstatymas

---

## Lietuvos Respublikos vietos savivaldos įstatymas
Citing article, whole:
29 straipsnis. Mero teisės
1. Merui netaikomos Darbo kodekso nuostatos, išskyrus nuostatas, reglamentuojančias darbo ir poilsio laiką, atostogas, kiek tai nenustatyta šio straipsnio 2 dalyje, žalos atlyginimą ir darbuotojų saugą ir sveikatą.
>>> 2. Meras turi teisę į 22 darbo dienų trukmės kasmetines minimaliąsias atostogas. Merui už kiekvienų 5 metų tarnybos stažą, kaip jis apibrėžiamas Valstybės tarnybos įstatyme, suteikiamos 3 darbo dienos kasmetinių papildomų atostogų, tačiau bendra kasmetinių atostogų trukmė negali būti ilgesnė kaip 37 darbo dienos. Merui atostogos suteikiamos reglamento nustatyta tvarka. Atostogų metu meras neatlieka mero pareigų.
3. Vadovaujantis Darbo kodekso nuostatomis, merui gali būti suteikiamos šios tikslinės atostogos: nėštumo ir gimdymo, tėvystės, mokymosi, nemokamos.
3^1. Atostogas meras suteikia sau potvarkiu. Apie merui suteiktas atostogas reglamento nustatyta tvarka informuojama savivaldybės taryba.
4. Meras turi teisę į Darbo kodekse nustatytas lengvatas asmenims, auginantiems vaikus, ir į lengvatas asmenims su negalia.
5. Meras priima potvarkius dėl savo vykimo į komandiruotes. Apie mero komandiruotę reglamento nustatyta tvarka informuojama savivaldybės taryba.
6. Meras savo įgaliojimų laikotarpiu gali turėti visuomeninių konsultantų, kurie mero prašymu teikia jam konsultacijas, pasiūlymus, išvadas ir kitą informaciją. Mero visuomeniniu konsultantu gali būti pilnametis asmuo. Mero visuomeniniu konsultantu negali būti asmuo, kuris įstatymų nustatyta tvarka yra pripažintas kaltu dėl sunkaus ar labai sunkaus nusikaltimo padarymo ir turi neišnykusį ar nepanaikintą teistumą, taip pat jeigu jis yra įstatymų nustatyta tvarka uždraustos organizacijos narys. Siekiant užtikrinti viešumą ir skaidrumą, informacija apie asmenį, mero paskirtą jo visuomeniniu konsultantu (asmens vardas, pavardė, paskyrimo data), nedelsiant paskelbiama savivaldybės interneto svetainėje ir joje skelbiama tol, kol asmuo eina mero visuomeninio konsultanto pareigas.
7. Pasibaigus mero įgaliojimų laikui, jeigu jis neišrenkamas meru dar vienai kadencijai, arba mero įgaliojimams nutrūkus nesuėjus terminui (išskyrus atvejus, kai meras savo įgaliojimų netenka savivaldybės tarybos sprendimu pagal šio įstatymo 13 straipsnį), buvęs meras turi teisę Vyriausybės nustatyta tvarka grįžti į iki išrinkimo meru eitas valstybės tarnautojo pareigas (išskyrus politinio (asmeninio) pasitikėjimo valstybės tarnautojo pareigas), o kai tokios galimybės nėra, – į kitas lygiavertes ar žemesnes valstybės tarnautojo pareigas (išskyrus politinio (asmeninio) pasitikėjimo valstybės tarnautojo pareigas). Be to, šioje dalyje nustatytu atveju meras turi teisę grįžti į iki išrinkimo meru eitas pareigas, jeigu jis ėjo šias pareigas savivaldybės ar valstybės biudžetinėje ar viešojoje įstaigoje arba savivaldybės valdomoje įmonėje, o kai tokios galimybės nėra, – į kitas pareigas savivaldybės ar valstybės biudžetinėje ar viešojoje įstaigoje arba savivaldybės valdomoje įmonėje. Jeigu iki išrinkimo meru šis asmuo ėjo pareigas savivaldybės ar valstybės biudžetinėje ar viešojoje įstaigoje arba savivaldybės valdomoje įmonėje, kurioms buvo nustatyta kadencija, kai yra tokia galimybė, jis turi teisę grįžti į šias pareigas likusiam kadencijos laikui. Jeigu šis asmuo iki išrinkimo meru tokių pareigų nėjo arba atsisakė pasiūlytų kitų žemesnių valstybės tarnautojo pareigų arba kitų pareigų savivaldybės ar valstybės biudžetinėje ar viešojoje įstaigoje arba savivaldybės valdomoje įmonėje, jam išmokama 3 mėnesių jo vidutinio darbo užmokesčio dydžio išmoka. Ši išmoka išmokama per 3 mėnesius lygiomis dalimis kas mėnesį. Jeigu asmuo pradeda eiti pareigas valstybės tarnyboje anksčiau negu po 3 mėnesių, likusi neišmokėta išmokos dalis nemokama. Jeigu šis asmuo mero pareigas ėjo mažiau kaip vienus metus iki kadencijos pabaigos, jam išmokama vieno mėnesio jo vidutinio darbo užmokesčio dydžio išmoka.

### 55d5f9afbcfa
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „už kiekvienų metų tarnybos stažą“ apibrėžiama pagal  valstybės tarnybos įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta
A possible definition in the cited law: ['heading', '33 str.']
Every line of the cited law that uses the term in a defining sentence: 6. Piktnaudžiavimas tarnyba – valstybės tarnautojo veika (veikimas ar neveikimas), kai tarnybinė padėtis naudojama ne tarnybos interesais arba ne pagal įstatymus ar kitus teisės aktus, arba savanaudiškais tikslais (neteisėtai pasisavinamas ar kitiems perleidžiamas svetimas turtas, lėšos ir t. t.) ar dėl kitokių asmeninių paskatų, taip pat valstybės tarnautojo veiksmai, kuriais viršijami suteikti įgaliojimai ar savivaliaujama. | 11. Valstybės tarnautojas – asmuo, einantis pareigas valstybės ar savivaldybės institucijoje ar įstaigoje ir atliekantis viešojo administravimo funkcijas arba užtikrinantis diplomatinės tarnybos institucijų ar prekybos atstovybių užsienyje funkcionavimą, arba padedantis valstybės ar vietos valdžią įgyvendinantiems asmenims atlikti jiems nustatytas funkcijas, išskyrus vidaus administravimo funkcijas, kaip jos apibrėžtos Viešojo administravimo įstatyme. | 14) viešumas ir skaidrumas. Valstybės tarnautojo tarnybinė veikla turi būti vieša ir suprantama, atvira įvertinti; valstybės tarnautojas savo veikloje privalo vengti Lietuvos Respublikos viešųjų ir privačių interesų derinimo įstatyme nustatyto interesų konflikto (toliau – interesų konfliktas). Viešumo principo veikimas gali būti ribojamas siekiant apsaugoti asmens teises, valstybės, tarnybos ar komercinę paslaptį. | 3) iki vienų metų trukmės atostogos kvalifikacijai tobulinti – valstybės tarnautojui, turinčiam ne trumpesnį kaip 3 mėnesių tarnybos stažą toje valstybės ar savivaldybės institucijoje ar įstaigoje, jo ir į pareigas jį priimančio asmens susitarimu. Šiuo atveju valstybės tarnautojui paliekamos jo eitos pareigos, tačiau jam nustatytas darbo užmokestis nemokamas. Pasinaudoti šiomis atostogomis valstybės tarnautojas gali ne dažniau kaip vieną kartą per 5 metus. | 2) asmenys, kurie iš karjeros valstybės tarnautojo ar įstaigos vadovo pareigų atsistatydino savo noru dėl terminuotos diplomato tarnybos sutarties sudarymo pagal Diplomatinės tarnybos įstatymo 28 straipsnio 2 ir 4 dalis, – per 3 mėnesius nuo terminuotos diplomato tarnybos sutarties pasibaigimo dienos. Prašymas atkurti statusą pateikiamas likus ne daugiau negu 3 mėnesiams iki terminuotos diplomato tarnybos sutarties pabaigos pagal Diplomatinės tarnybos įstatymą dienos.
Adopted / register number of the citing law: Lietuvos Respublikos vietos savivaldos įstatymas

---

## Lietuvos Respublikos finansinio tvarumo įstatymas
Citing article, whole:
25^4 straipsnis. Ataskaitų teikimas ir viešas minimalaus nuosavų lėšų ir tinkamų įsipareigojimų dydžio reikalavimo atskleidimas
1. Subjektai, kuriems pagal šio įstatymo 25 straipsnio 1 dalį taikomas minimalaus nuosavų lėšų ir tinkamų įsipareigojimų dydžio reikalavimas, privalo pertvarkymo institucijai ir priežiūros institucijai, vadovaudamiesi Europos Komisijos techninių įgyvendinimo standartų nustatyta tvarka, pateikti šiuos duomenis apie:
1) nuosavų lėšų sumas, kurios, jeigu taikytina, atitinka šio įstatymo 26^2 straipsnio 5 dalies 2 punkto sąlygas, ir tinkamų įsipareigojimų sumas, tų sumų išraišką procentinėmis dalimis pagal šio įstatymo 25 straipsnio 1 dalies nuostatas pritaikius bet kokius taikytinus atskaitymus pagal Reglamento (ES) Nr. 575/2013 72e–72j straipsnius;
2) kitų įsipareigojimų, kuriems gali būti taikoma gelbėjimo privačiomis lėšomis priemonė, sumas;
3) dėl šio straipsnio 1 dalies 1 ir 2 punktuose nurodytų nuosavų lėšų ir tinkamų įsipareigojimų nurodydami:
a) jų sudėtį, įskaitant vykdymo terminų struktūrą;
>>> b) jų vykdymo eiliškumą, taikytiną, jeigu šio straipsnio [[1 dalyje]] nurodytam subjektui būtų iškeliama bankroto byla;
c) ar taikoma trečiosios valstybės teisė ir, jeigu taikoma, kurios trečiosios valstybės teisė taikoma, ir ar jie apima sutartines sąlygas, nurodytas šio įstatymo 87 straipsnio 1 dalyje ir Reglamento (ES) Nr. 575/2013 52 straipsnio 1 dalies p ir q punktuose bei 63 straipsnio n ir o punktuose.
2. Šio straipsnio 1 dalies 2 punkte nustatyta pareiga pateikti duomenis apie kitų įsipareigojimų, kuriems gali būti taikoma gelbėjimo privačiomis lėšomis priemonė, sumas netaikoma subjektams, kurių turimos nuosavų lėšų ir tinkamų įsipareigojimų sumos, apskaičiuotos pagal šio straipsnio 1 dalies 1 punktą, tų duomenų pateikimo dieną tenkina bent 150 procentų šio įstatymo 25 straipsnio 1 dalyje nurodyto reikalavimo.
3. Šio straipsnio 1 dalyje nurodyti subjektai šio straipsnio 1 dalies 1 punkte nurodytus duomenis privalo pateikti bent kartą per pusę metų, o šio straipsnio 1 dalies 2 ir 3 punktuose nurodytus duomenis – bent kartą per metus.
4. Pertvarkymo institucija ir priežiūros institucija turi teisę motyvuotai reikalauti, kad šio straipsnio 1 dalyje nurodyti subjektai šio straipsnio 1 dalyje nurodytus duomenis pateiktų dažniau.
5. Šio straipsnio 1 dalyje nurodyti subjektai, vadovaudamiesi 2021 m. balandžio 23 d. Komisijos įgyvendinimo reglamente (ES) 2021/763, kuriuo nustatomi Europos Parlamento ir Tarybos reglamento (ES) Nr. 575/2013 ir Europos Parlamento ir Tarybos direktyvos 2014/59/ES taikymo techniniai įgyvendinimo standartai, susiję su priežiūros ataskaitų teikimu ir viešu informacijos apie minimalų nuosavų lėšų ir tinkamų įsipareigojimų reikalavimą atskleidimu, nustatyta tvarka, privalo bent kartą per metus viešai paskelbti informaciją (duomenis) apie:
1) nuosavų lėšų, kurios, jeigu taikoma, atitinka šio įstatymo 26^2 straipsnio 5 dalies 2 punkto sąlygas, ir tinkamų įsipareigojimų sumas;
2) šio straipsnio 1 dalyje nurodytų nuosavų lėšų ir tinkamų įsipareigojimų sudėtį, įskaitant jų vykdymo terminų struktūrą ir eiliškumą, taikytiną, jeigu šio straipsnio 1 dalyje nurodytam subjektui būtų iškeliama bankroto byla;
3) šio įstatymo 26 straipsnyje arba 26^2 ir 28 straipsniuose nurodytą taikytiną reikalavimą, išreikštą, kaip nustatyta šio įstatymo 25 straipsnio 1 dalyje.
6. Šio straipsnio 1, 2 ir 5 dalys netaikomos likviduojamam subjektui, išskyrus atvejus, kai, vadovaudamasi šio įstatymo 25 straipsnio 4^1 dalies nuostatomis, pertvarkymo institucija šiam subjektui nustato minimalaus nuosavų lėšų ir tinkamų įsipareigojimų dydžio reikalavimą.
6^1. Jeigu pertvarkymo institucija, vadovaudamasi šio įstatymo 25 straipsnio 4^1 dalies nuostatomis, likviduojamam subjektui nustato minimalaus nuosavų lėšų ir tinkamų įsipareigojimų dydžio reikalavimą, ji pagal Reglamento (ES) 2021/763 reikalavimus nustato šio subjekto ataskaitų teikimo ir informacijos atskleidimo pareigų turinį ir dažnumą bei likviduojamą subjektą informuoja apie šias pareigas. Nustatydama šias pareigas, pertvarkymo institucija nereikalauja pateikti ataskaitų ir atskleisti informacijos daugiau, negu būtina, siekiant stebėti pagal šio įstatymo 25 straipsnio 4^1 dalį nustatyto reikalavimo tenkinimą.
7. Jeigu buvo atlikti pertvarkymo veiksmai arba kapitalo priemonių ir tinkamų įsipareigojimų nurašymas ar konvertavimas pagal šio įstatymo 58 straipsnį, šio straipsnio 5 dalyje nurodyti viešo informacijos atskleidimo reikalavimai taikomi nuo šio įstatymo 26^6 straipsnyje nurodytos datos, iki kurios turi būti užtikrintas šio įstatymo 26 straipsnyje^ ar 26^2 ir 28 straipsniuose nustatytų reikalavimų tenkinimas.

Cited place: in the same article, shown above.

### bb1a5df3c466
Tool says: the provision refers to itself.
Details: 25^4 str. 1 d. 3 p. nurodo pats save: „1 dalyje“ veda į 25^4 str. 1 d. (į dalį, kurioje pats yra)
Reference: „1 dalyje“ at 25^4 str. 1 d. 3 p.
Adopted / register number of the citing law: Lietuvos Respublikos finansinio tvarumo įstatymas

---

## Lietuvos Respublikos švietimo įstatymas
Citing article, whole:
74 straipsnis. Bendrosios informacinių sistemų duomenų tvarkymo sąlygos
>>> 1. Studijų, mokymo programų ir kvalifikacijų registro, Mokinių registro, Studentų registro, Pedagogų registro, Švietimo ir mokslo institucijų registro, Išsilavinimo pažymėjimų blankų registro, Diplomų, atestatų ir kvalifikacijos pažymėjimų registro, Neformaliojo švietimo programų registro, Licencijų registro, Sporto registro informacinių sistemų ir Švietimo valdymo informacinės sistemos duomenys, išskyrus asmens duomenis, yra vieši. Šių informacinių sistemų duomenys teikiami laikantis Lietuvos Respublikos valstybės informacinių išteklių valdymo įstatymo [[28 straipsnio 11 dalyje]] nurodytų apribojimų, 2016 m. balandžio 27 d. Europos Parlamento ir Tarybos reglamento (ES) 2016/679 dėl fizinių asmenų apsaugos tvarkant asmens duomenis ir dėl laisvo tokių duomenų judėjimo ir kuriuo panaikinama Direktyva 95/46/EB (Bendrojo duomenų apsaugos reglamento) 5 straipsnyje apibrėžtų asmens duomenų tvarkymo principų ir 6 straipsnyje nustatytų asmens duomenų teisėto tvarkymo sąlygų, atsižvelgiant į Lietuvos Respublikos asmens duomenų teisinės apsaugos įstatymo 3 straipsnyje nustatytus asmens kodo tvarkymo ypatumus.
2. Studijų, mokymo programų ir kvalifikacijų registro, Mokinių registro, Studentų registro, Pedagogų registro, Švietimo ir mokslo institucijų registro, Išsilavinimo pažymėjimų blankų registro, Diplomų, atestatų ir kvalifikacijos pažymėjimų registro, Neformaliojo švietimo programų registro, Licencijų registro, Sporto registro informacinių sistemų ir Švietimo valdymo informacinės sistemos duomenys, išskyrus asmens duomenis, įskaitant specialiųjų kategorijų asmens duomenis, duomenis, susijusius su valstybės ar tarnybos paslaptimi, galimybe identifikuoti asmenis, taip pat duomenis, sudarančius juridinio asmens konfidencialią informaciją ar galinčius atskleisti jo komercinę (verslo) paslaptį, yra atveriami pakartotinai naudoti.
3. Studijų, mokymo programų ir kvalifikacijų registro, Mokinių registro, Studentų registro, Pedagogų registro, Švietimo ir mokslo institucijų registro, Išsilavinimo pažymėjimų blankų registro, Diplomų, atestatų ir kvalifikacijos pažymėjimų registro, Neformaliojo švietimo programų registro, Licencijų registro ir Sporto registro informacinių sistemų objektai registruojami neatlygintinai.

### cceb236048e7
Tool says: the reference is older than the law that has this title today.
Details: „28 straipsnio 11 dalyje“ → Lietuvos Respublikos valstybės informacinių išteklių valdymo įstatymas valstybės informacinių išteklių valdymo įstatymo
Reference: „28 straipsnio 11 dalyje“ at 74 str. 1 d.
Register: the law that has this title today is in force since 2012-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos valstybės informacinių išteklių valdymo įstatymas; būsena – galioja; priimtas 2011-12-15; įsigaliojo 2012-01-01; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.85C510BA700A). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos švietimo įstatymas

---

## Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį
Citing article, whole:
8 straipsnis. Nusikaltimai, už kuriuos nuteistiems asmenims amnestija netaikoma
>>> ¶1 Amnestija netaikoma asmenims, nuteistiems už: genocidą pagal Įstatymą „Dėl atsakomybės už Lietuvos gyventojų genocidą“ (nuteistiems iki Baudžiamojo kodekso 71 straipsnio įsigaliojimo), itin pavojingus valstybinius nusikaltimus (Baudžiamojo kodekso 62–71 straipsniai); banditizmą (Baudžiamojo kodekso 75 straipsnis); masines riaušes (Baudžiamojo kodekso 78 straipsnis); neteisėto užsieniečių gabenimo per Lietuvos Respublikos valstybės sieną arba neteisėtai valstybės sieną perėjusių užsieniečių slėpimo ar gabenimo Lietuvos Respublikoje organizavimą (Baudžiamojo kodekso 82^1 straipsnio 3 dalis); susisiekimo kelių ir transporto priemonių sugadinimą (Baudžiamojo kodekso 85 straipsnio 2 ir 3 dalys); tyčinį nužudymą (Baudžiamojo kodekso 104 straipsnis); tyčinį nužudymą sunkinančiomis aplinkybėmis (Baudžiamojo kodekso 105 straipsnis); išžaginimą (Baudžiamojo kodekso 118 straipsnio 2 ir 4 dalys); įkaitų paėmimą (Baudžiamojo kodekso 131^1 straipsnio 2 dalis); prekybą žmonėmis (Baudžiamojo kodekso 131^3 straipsnis); kėsinimąsi į policininko ar policijos rėmėjo gyvybę (Baudžiamojo kodekso 203^1 straipsnis); nusikalstamą susivienijimą (Baudžiamojo kodekso [[227^1 straipsnio 2 dalis]]); teroro aktą (Baudžiamojo kodekso 227^3 straipsnis); neteisėtą stipriai veikiančių ar nuodingųjų medžiagų gaminimą arba realizavimą (Baudžiamojo kodekso 232 straipsnio 2 dalis); neteisėtą psichotropinių ar narkotinių medžiagų gaminimą, įsigijimą, laikymą, gabenimą, siuntimą, pardavimą ar kitokį platinimą (Baudžiamojo kodekso 232^1 straipsnio 4 ir 5 dalys); psichotropinių ar narkotinių medžiagų grobimą (Baudžiamojo kodekso 232^2 straipsnio 2 ir 3 dalys); lenkimą vartoti psichotropines ar narkotines medžiagas (Baudžiamojo kodekso 232^5 straipsnio 2 ir 3 dalys); radioaktyviųjų medžiagų grobimą (Baudžiamojo kodekso 234^2 straipsnis); nusikalstamų grupių ginklavimą (Baudžiamojo kodekso 234^4 straipsnis); orlaivio nuvarymą (Baudžiamojo kodekso 249^2 straipsnis); plėšimą (Baudžiamojo kodekso 272 straipsnio 2 ir 3 dalys); turto prievartavimą (Baudžiamojo kodekso 273 straipsnio 3 dalis); kyšio priėmimą (Baudžiamojo kodekso 282 straipsnio 3 dalis); kontrabandą (Baudžiamojo kodekso 312 straipsnio 3 dalis); karo nusikaltimus (Baudžiamojo kodekso 333–339 straipsniai).

### d3f454449a37
Tool says: the reference is older than the law that has this title today.
Details: „227^1 straipsnio 2 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas 227^1
Reference: „227^1 straipsnio 2 dalis“ at 8 str. 1 d.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį

---

## Lietuvos Respublikos elektros energetikos įstatymas
Citing article, whole:
74^1 straipsnis. Viešuosius interesus atitinkančių paslaugų kaina
1. Taryba, atsižvelgdama į šio straipsnio nuostatas, nustato viešuosius interesus atitinkančių paslaugų kainą ir ją sudarančių atskirų sudedamųjų dalių kainas pagal šio įstatymo 74 straipsnio 2 dalyje nustatytą viešuosius interesus atitinkančių paslaugų sąrašą.
2. Vartotojai, atitinkantys šio straipsnio 3 dalyje nustatytus reikalavimus, iki kiekvienų metų liepos 1 dienos už vartotojo suvartotą elektros energijos kiekį, viršijantį 1 GWh per praėjusius kalendorinius metus, turi teisę Vyriausybės nustatyta tvarka už praėjusius kalendorinius metus susigrąžinti 85 procentus sumokėtos Tarybos nustatytos viešuosius interesus atitinkančių paslaugų kainos dalies, susijusios su elektros energijos gamyba naudojant atsinaujinančius energijos išteklius.
3. Šio straipsnio 2 dalyje nustatyta viešuosius interesus atitinkančių paslaugų kainos dalies susigrąžinimo tvarka, viešuosius interesus atitinkančių paslaugų kainos dalies administravimo ir elektros energijos naudojimo intensyvumo bendrojoje pridėtinėje vertėje apskaičiavimo tvarka taikoma vartotojams, kurie atitinka šiuos reikalavimus:
1) pagrindinę veiklą vykdo Vyriausybės patvirtintuose elektros energiją intensyviai naudojančiuose sektoriuose, kaip jie apibrėžti 2014 m. birželio 28 d. Europos Komisijos komunikato „2014–2020 m. Valstybės pagalbos aplinkos apsaugai ir energetikai gairės“ (2014/C 200/01) 3 priede. Vyriausybė nustato kitus sektorius, kaip jie apibrėžti 2014 m. birželio 28 d. Europos Komisijos komunikato „2014–2020 m. Valstybės pagalbos aplinkos apsaugai ir energetikai gairės“ (2014/C 200/01) 5 priede, kuriuose pagrindinę veiklą vykdantiems vartotojams taikoma šio straipsnio 2 dalyje nustatyta tvarka, jeigu jų elektros energijos naudojimo intensyvumas yra ne mažesnis kaip 20 procentų bendrosios pridėtinės vertės;
2) per kalendorinius metus suvartoja ne mažiau kaip 1 GWh elektros energijos;
3) neturi pradelstų mokėjimų viešuosius interesus atitinkančių paslaugų lėšų administratoriui už viešuosius interesus atitinkančias paslaugas;
>>> 4) Energijos vartojimo efektyvumo didinimo įstatymo 13 straipsnyje nustatyta tvarka pateikia energijos vartojimo audito ataskaitą ir su energetikos ministro įgaliota institucija ar įstaiga sudaro šio straipsnio [[5 dalyje]] nurodytą sutartį, kuria įsipareigoja pateikti energijos vartojimo audito ataskaitą ne rečiau kaip kas 4 metai po anksčiau atlikto energijos vartojimo audito, ir numato šio straipsnio 5 dalyje nurodytų energijos vartojimo efektyvumo didinimo priemonių diegimo tvarką;
5) yra įsidiegę energijos vartojimo audito ataskaitoje nurodytas geriausias esamas energijos vartojimo efektyvumo didinimo priemones arba jas diegia šio straipsnio 5 dalyje nustatyta tvarka;
6) nėra priskiriami sunkumų patiriančios įmonės kategorijai, kaip tai apibrėžta 2004 m. spalio 1 d. Europos Komisijos komunikate „Bendrijos gairės dėl valstybės pagalbos sunkumus patiriančioms įmonėms sanuoti ir restruktūrizuoti“ (2004/C 244/02);
7) jiems nėra išduotas vykdomasis raštas sumoms išieškoti pagal Europos Komisijos sprendimą, kuriame valstybės pagalba skelbiama neteisėta ir nesuderinama su vidaus rinka. Viešuosius interesus atitinkančių paslaugų kainos dalies susigrąžinimo tvarka negali būti taikoma tol, kol nebus sugrąžinta neteisėta ir nesuderinama su vidaus rinka gauta valstybės pagalba.
4. Vartotojų atitikties šio straipsnio 3 dalyje nustatytiems reikalavimams vertinimą atlieka Energetikos ministerijos įgaliota institucija ar įstaiga Vyriausybės nustatyta tvarka.
5. Šio straipsnio 3 dalyje nustatytus reikalavimus atitinkantys vartotojai, kurie nėra įsidiegę energijos vartojimo audito ataskaitoje nurodytų geriausių esamų energijos vartojimo efektyvumo didinimo priemonių ir kuriems atliktose energijos vartojimo audito ataskaitose nustatytos rekomendacijos dėl energijos vartojimo efektyvumo didinimo priemonių, gali pasinaudoti šio straipsnio 2 dalyje nustatyta teise, jeigu su Energetikos ministerijos įgaliota institucija ar įstaiga sudaro sutartį, kuria įsipareigoja geriausioms esamoms energijos vartojimo efektyvumo didinimo priemonėms įsidiegti per 4 metų laikotarpį nuo sutarties sudarymo skirti ne mažiau kaip 75 procentus šio straipsnio 2 dalies pagrindu galimos susigrąžintos sumos ir ne mažiau kaip pusę jos investuoti per laikotarpio pirmuosius 2 metus.
6. Vartotojai, neatitinkantys nors vieno iš šio straipsnio 3 dalyje numatytų reikalavimų, ir (ar) vartotojai, kurie šio straipsnio 5 dalyje nustatyta tvarka neįsidiegia geriausių esamų energijos vartojimo efektyvumo didinimo priemonių, moka visą pagal šio straipsnio 1 dalį Tarybos nustatytą viešuosius interesus atitinkančių paslaugų kainą. Vartotojai privalo Energetikos ministerijos įgaliotai institucijai ar įstaigai per 60 kalendorinių dienų nuo jos pareikalavimo grąžinti šio straipsnio 5 dalyje nustatyta tvarka geriausioms esamoms energijos vartojimo efektyvumo didinimo priemonėms diegti skirtą, bet nepanaudotą viešuosius interesus atitinkančių paslaugų lėšų dalį.
7. Elektros energiją intensyviai naudojančių sektorių sąrašą, sektorių, kuriuose veikiantiems vartotojams taip pat taikoma šio straipsnio 2 dalyje nustatyta tvarka, sąrašą, pagal šį straipsnį nustatytos viešuosius interesus atitinkančių paslaugų kainos dalies administravimo, susigrąžinimo ir elektros energijos naudojimo intensyvumo bendrojoje pridėtinėje vertėje apskaičiavimo, kuriuos atlieka Energetikos ministerijos įgaliota institucija ar įstaiga, tvarką nustato Vyriausybė.
TAR pastaba. 74^1 straipsnio nuostatos taikomos gavus Europos Komisijos pritarimą pagal Sutarties dėl Europos Sąjungos veikimo 108 straipsnio 3 dalies nuostatas, bet ne anksčiau kaip 2019 m. sausio 1 d.

### 437daf5a3840
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 74^1 str. 3 d. 4 p. siunčia į 74^1 str. 5 d., o 74^1 str. 5 d. ( elektros energetikos įstatymas) siunčia atgal į 74^1 str. 3 d.
Reference: „5 dalyje“ at 74^1 str. 3 d. 4 p.
The other provision (74^1 str. 5 d.): Šio straipsnio 3 dalyje nustatytus reikalavimus atitinkantys vartotojai, kurie nėra įsidiegę energijos vartojimo audito ataskaitoje nurodytų geriausių esamų energijos vartojimo efektyvumo didinimo priemonių ir kuriems atliktose energijos vartojimo audito ataskaitose nustatytos rekomendacijos dėl energijos vartojimo efektyvumo didinimo priemonių, gali pasinaudoti šio straipsnio 2 dalyje nustatyta teise, jeigu su Energetikos ministerijos įgaliota institucija ar įstaiga sudaro sutartį, kuria įsipar
Adopted / register number of the citing law: Lietuvos Respublikos elektros energetikos įstatymas

---

## Lietuvos Respublikos valstybės ir savivaldybių turto privatizavimo įstatymas
Citing article, whole:
25 straipsnis. Įstatymo įsigaliojimas
1. Šis įstatymas įsigalioja nuo 1995 m. rugsėjo 15 dienos.
>>> 2. Įsigaliojus šiam įstatymui, lieka galioti Valstybinio turto pirminio privatizavimo įstatymas, pagal kurį turi būti privatizuojamas valstybės turtas, įtrauktas į privatizavimo programas, sudarytas pagal Valstybinio turto pirminio privatizavimo įstatymą.
3. Lietuvos Respublikos Vyriausybė iki 1995 m. rugsėjo 1 d. įsteigia Lietuvos valstybinę privatizavimo agentūrą prie Lietuvos Respublikos Vyriausybės ir patvirtina jos nuostatus.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS ALGIRDAS BRAZAUSKAS
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybės ir savivaldybių turto privatizavimo įstatymo 13 straipsnio pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybės ir savivaldybių turto privatizavimo įstatymo 1 ir 2 straipsnių papildymo įstatymas
3.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybės ir savivaldybių turto privatizavimo įstatymo 4 straipsnio pakeitimo įstatymas
4.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybės ir savivaldybių turto privatizavimo įstatymo 10 straipsnio papildymo įstatymas
5.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos valstybei ir savivaldybėms priklausančių akcijų privatizavimo įstatymas

### 4f90ec2a75a1
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 1997-12-01: Lietuvos Respublikos valstybinio turto pirminio privatizavimo įstatymas
Register: the cited law is not in force since 1997-12-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos valstybinio turto pirminio privatizavimo įstatymas; būsena – negalioja; priimtas 1991-02-28; įsigaliojo 1991-03-20; nebegalioja nuo 1997-12-01 (https://e-tar.lt/portal/lt/legalAct/TAR.A5A607AA8E29). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos valstybės ir savivaldybių turto privatizavimo įstatymas

---

## Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį
Citing article, whole:
9 straipsnis. Nuteistieji, kuriems netaikoma amnestija
¶1 Amnestija netaikoma:
1) asmenims, nuteistiems už genocidą pagal Įstatymą „Dėl atsakomybės už Lietuvos gyventojų genocidą“;
2) asmenims, kuriems paskirta laisvės atėmimo iki gyvos galvos bausmė arba mirties bausmė pakeista laisvės atėmimu iki gyvos galvos;
3) asmenims, už tyčinius nusikaltimus nuteistiems laisvės atėmimu daugiau kaip 15 metų;
4) asmenims, padariusiems kelis nusikaltimus, jeigu bent dėl vieno iš jų šis Įstatymas amnestijos nenumato;
5) asmenims, nuteistiems už nusikaltimus, padarytus laisvės atėmimo vietose;
6) asmenims, nuteistiems laisvės atėmimu, atidedant paskirtos bausmės vykdymą;
>>> 7) lygtinai atleistiems nuo bausmės prieš terminą, taip pat lygtinai paleistiems iš laisvės atėmimo vietų (Baudžiamojo kodekso [[54, 54^2, 55 straipsniai]]) laisvės atėmimo bausmės daliai, nuo kurios jie lygtinai atleisti ar prieš laiką paleisti;
8) asmenims, pripažintiems itin pavojingais recidyvais.

### 4fc96e9df160
Tool says: the reference is older than the law that has this title today.
Details: „54, 54^2, 55 straipsniai“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas 54^2
Reference: „54, 54^2, 55 straipsniai“ at 9 str. 1 d. 7 p.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį

---

## Lietuvos Respublikos rinkimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo konstitucinis įstatymas
Citing article, whole:
4 straipsnis. Teisės aktų pripažinimas netekusiais galios
¶1 Įsigaliojus Lietuvos Respublikos rinkimų kodeksui, pripažįstami netekusiais galios šie įstatymai:
>>> 1) Lietuvos Respublikos Seimo rinkimų įstatymas Nr. I-2721 su visais pakeitimais ir papildymais;
2) Lietuvos Respublikos Prezidento rinkimų įstatymas Nr. I-28 su visais pakeitimais ir papildymais;
3) Lietuvos Respublikos rinkimų į Europos Parlamentą įstatymas Nr. IX-1837 su visais pakeitimais ir papildymais;
4) Lietuvos Respublikos savivaldybių tarybų rinkimų įstatymas Nr. I-532 su visais pakeitimais ir papildymais;
5) Lietuvos Respublikos vyriausiosios rinkimų komisijos įstatymas Nr. IX-985 su visais pakeitimais ir papildymais;
6) Lietuvos Respublikos politinių kampanijų finansavimo ir finansavimo kontrolės įstatymas Nr. IX-2428 su visais pakeitimais ir papildymais.
¶2 Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
¶3 Respublikos Prezidentas Gitanas Nausėda
¶4 PATVIRTINTA
¶5 Lietuvos Respublikos
¶6 2022 m. liepos 19 d.
¶7 konstituciniu įstatymu Nr. XIV-1381
¶8 LIETUVOS RESPUBLIKOS
¶9 RINKIMŲ KODEKSAS
¶10 I SKYRIUS
¶11 BENDROSIOS NUOSTATOS

### 3bffbd1b57a4
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2022-09-01: Lietuvos Respublikos Seimo rinkimų įstatymas
Register: the cited law is not in force since 2022-09-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos Seimo rinkimų įstatymas; būsena – negalioja; priimtas 1992-07-09; įsigaliojo 1992-07-09; nebegalioja nuo 2022-09-01 (https://e-tar.lt/portal/lt/legalAct/TAR.06267D86738E). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos rinkimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo konstitucinis įstatymas

---

## Lietuvos Respublikos juridinių asmenų nemokumo įstatymas
Citing article, whole:
157 straipsnis. Pereinamosios nuostatos dėl teisės administruoti nemokumo procesus įgijimo fiziniams asmenims
>>> 1. Fiziniai asmenys, turintys teisę teikti įmonių bankroto administravimo paslaugas pagal Įmonių bankroto įstatymą ir įmonių restruktūrizavimo paslaugas pagal Įmonių restruktūrizavimo įstatymą ir esantys Nemokumo administratorių rūmų nariais, nuo 2020 m. sausio 1 d. laikomi asmenimis, turinčiais teisę administruoti nemokumo procesus.
>>> 2. Nemokumo administratorių rūmų nariai, turintys teisę teikti tik įmonių bankroto administravimo paslaugas pagal Įmonių bankroto įstatymą arba tik įmonių restruktūrizavimo paslaugas pagal Įmonių restruktūrizavimo įstatymą ir siekdami įgyti teisę administruoti nemokumo procesus, įsigaliojus šiam įstatymui turi išlaikyti kvalifikacinius egzaminus pagal išlyginamąją Nemokumo administratorių kvalifikacinių egzaminų programą.
3. Kvalifikacinių egzaminų pagal išlyginamąją Nemokumo administratorių kvalifikacinių egzaminų programą organizavimui mutatis mutandis taikomos šio įstatymo 122 ir 123 straipsnių nuostatos dėl kvalifikacinių egzaminų organizavimo.
4. Šio straipsnio 2 dalyje nurodyti fiziniai asmenys, per 2 metus nuo 2020 m. sausio 1 d. neišlaikę kvalifikacinių egzaminų pagal išlyginamąją Nemokumo administratorių kvalifikacinių egzaminų programą, pašalinami iš Nemokumo administratorių rūmų narių.

### 72757e73f7ac
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2020-01-01: Lietuvos Respublikos įmonių bankroto įstatymas
Register: the cited law is not in force since 2020-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įmonių bankroto įstatymas; būsena – negalioja; priimtas 2001-03-20; įsigaliojo 2001-07-01; nebegalioja nuo 2020-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.0808D5C392B2). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos juridinių asmenų nemokumo įstatymas

### 764f63626169
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2020-01-01: Lietuvos Respublikos įmonių bankroto įstatymas
Register: the cited law is not in force since 2020-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įmonių bankroto įstatymas; būsena – negalioja; priimtas 2001-03-20; įsigaliojo 2001-07-01; nebegalioja nuo 2020-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.0808D5C392B2). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos juridinių asmenų nemokumo įstatymas

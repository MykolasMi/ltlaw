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

## Lietuvos Respublikos baudžiamojo kodekso, patvirtinto 2000 m. rugsėjo 26 d. įstatymu Nr. VIII-1968, Baudžiamojo proceso kodekso, patvirtinto 2002 m. kovo 14 d. 
Citing article, whole:
48 straipsnis. Pasiūlymai Lietuvos Respublikos Vyriausybei, generaliniam prokurorui, Teismų tarybai ir apylinkių teismų pirmininkams
1. Lietuvos Respublikos Vyriausybė ar jos įgaliota institucija iki 2003 m. gegužės 1 d. patvirtina:
1) nusikalstamų veikų, jas padariusių asmenų bei nukentėjusių asmenų centralizuotos apskaitos tvarką;
2) priemonių, sudarysiančių sąlygas teisėsaugos institucijoms ir teismams sklandžiai pradėti taikyti naujojo Baudžiamojo kodekso, naujojo Baudžiamojo proceso kodekso ir Bausmių vykdymo kodekso reikalavimus, planą bei lėšas, būtinas jam įgyvendinti.
2. Lietuvos Respublikos Vyriausybė ar jos įgaliota institucija parengia teisės akto projektą dėl Operatyvinės veiklos įstatymo ir naujojo Baudžiamojo proceso kodekso nuostatų suderinimo.
>>> 3. Generalinis prokuroras, suderinęs su Lietuvos Respublikos Vyriausybės įgaliota institucija, iki 2003 m. gegužės 1 d. patvirtina:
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

### 9ef5c7da1542
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos generalinis prokuroras“, kuri paskutinį teisės aktą registre priėmė 2013-11-13
Register: „Lietuvos Respublikos generalinis prokuroras“ adopted 82 acts, the first 1999-12-29, the last 2013-11-13.
Adopted / register number of the citing law: Lietuvos Respublikos baudžiamojo kodekso, patvirtinto 2000 m. rugsėjo 26 d. įstatymu Nr. VIII-1968, Baudžiamojo proceso kodekso, patvirtinto 2002 m. kovo 14 d. įstatymu Nr. IX-785, ir Bausmių vykdymo 

---

## LIETUVOS RESPUBLIKOS ĮSTATYMO „DĖL EUROPOS SĄJUNGOS VALSTYBIŲ NARIŲ SPRENDIMŲ BAUDŽIAMOSIOSE BYLOSE TARPUSAVIO PRIPAŽINIMO IR VYKDYMO“ NR. XII-1322 3, 4, 5, 6, 
Citing article, whole:
22 straipsnis. 74 straipsnio pakeitimas
Pakeisti 74 straipsnį ir jį išdėstyti taip:
„74 straipsnis. Įstatymo įsigaliojimas ir taikymas
>>> 1. Šio įstatymo II ir III skyrių nuostatos taikomos sprendimams dėl laisvės atėmimo bausmės, kurie priimti po 2011 m. gruodžio 5 d. Tais atvejais, kai sprendimas dėl laisvės atėmimo bausmės priimtas iki 2011 m. gruodžio 5 d., taikomos Lietuvos Respublikos baudžiamojo proceso kodekso 365 straipsnio ir atitinkamos tarptautinių sutarčių nuostatos.
2. Informaciją apie Lietuvos Respublikoje gautų, pripažintų ir atsisakytų pripažinti, taip pat kitoms Europos Sąjungos valstybėms narėms perduotų vykdyti ir kitose Europos Sąjungos valstybėse narėse pripažintų ar atsisakytų pripažinti sprendimų dėl laisvės atėmimo bausmės ir sprendimų dėl bausmės, nesusijusios su laisvės atėmimu, bei sprendimų dėl probacijos skaičių renka, sistemina ir kasmet iki vasario 1 dienos Kalėjimų departamentui teikia Nacionalinė teismų administracija.
3. Informaciją apie šio įstatymo II ir III skyriuose nustatyta tvarka iš kitų Europos Sąjungos valstybių narių perimtų ir kitoms Europos Sąjungos valstybėms narėms perduotų nuteistųjų skaičių renka, sistemina ir kasmet iki vasario 1 dienos Kalėjimų departamentui teikia Viešojo saugumo tarnyba prie Lietuvos Respublikos vidaus reikalų ministerijos.
4. Informaciją apie kitoms Europos Sąjungos valstybėms narėms perduotų vykdyti ir kitose Europos Sąjungos valstybėse narėse įvykdytų turto (arba įrodymų) arešto akto liudijimų skaičių renka, sistemina ir kasmet iki vasario 1 dienos Lietuvos Respublikos teisingumo ministerijai teikia Lietuvos Respublikos generalinė prokuratūra.“

### x2fb0fef487b
Tool says: a time limit has passed.
Details: terminas 2011-12-05 ankstesnis už priėmimo datą 2020-11-05 | limit: 2011-12-05, adopted: 2020-11-05
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ĮSTATYMO „DĖL EUROPOS SĄJUNGOS VALSTYBIŲ NARIŲ SPRENDIMŲ BAUDŽIAMOSIOSE BYLOSE TARPUSAVIO PRIPAŽINIMO IR VYKDYMO“ NR. XII-1322 3, 4, 5, 6, 7, 11, 12, 14, 17, 18, 20, 21, 22, 23, 2

---

## Lietuvos Respublikos religinių bendruomenių ir bendrijų įstatymas
Citing article, whole:
9 straipsnis. Tikybos mokymas
¶1 Tikyba gali būti dėstoma maldos namuose, valstybinėse ir nevalstybinėse mokymo ir auklėjimo įstaigose, taip pat kitose patalpose bei vietose.
¶2 Valstybinėse švietimo įstaigose tėvų (globėjų, rūpintojų) pageidavimu gali būti dėstoma tradicinių ir kitų valstybės pripažintų religinių bendruomenių ir bendrijų tikyba.
>>> ¶3 Valstybė pripažįsta tradicinių ir kitų valstybės pripažintų religinių bendruomenių ir bendrijų tikybos dėstymą konfesinėse mokymo įstaigose (sekmadieninėse tų konfesijų mokyklose ar kitose mokymo grupėse) tikybos dėstymo programas užregistravus Švietimo ir mokslo ministerijoje ir jai pateikus mokytojų kvalifikaciją patvirtinančius dokumentus bei atitinkamos religinės bendruomenės ar bendrijos dvasinės vyresnybės prašymą.
¶4 Valstybės globojami moksleiviai tikėjimo dalykų mokomi pagal jų šeimoje ar giminėje išpažįstamą religiją.
¶5 Valstybinėse mokymo ir auklėjimo įstaigose tikybos dėstymo tvarką reglamentuoja švietimo įstatymai.

### 796cec823a31
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos religinių bendruomenių ir bendrijų įstatymas

---

## Lietuvos Respublikos pilietybės įstatymas
Citing article, whole:
45 straipsnis. Įstatymo įgyvendinimas
1. Asmenys, kurie pagal šio įstatymo 7 straipsnį turi teisę būti kartu Lietuvos Respublikos ir kitos valstybės piliečiais ir kurie iki šio įstatymo įsigaliojimo neteko Lietuvos Respublikos pilietybės dėl to, kad įgijo kitos valstybės pilietybę, gali paduoti prašymus dėl Lietuvos Respublikos pilietybės grąžinimo šio įstatymo 21 straipsnyje nustatytais pagrindais ir 42 straipsnyje nustatyta tvarka. Tokie prašymai gali būti paduodami per trejus metus nuo šio įstatymo įsigaliojimo.
2. Asmenų prašymai dėl Lietuvos Respublikos pilietybės suteikimo natūralizacijos tvarka, dėl Lietuvos Respublikos pilietybės grąžinimo, pateikti 2008 m. liepos 15 d. priimto Lietuvos Respublikos pilietybės įstatymo pakeitimo įstatymo (Žin., 2008, Nr. 83-3293) nustatytais pagrindais ir tvarka, baigiami nagrinėti pagal tą įstatymą.
3. Asmenų prašymai dėl Lietuvos Respublikos pilietybės suteikimo išimties tvarka, pateikti iki šio įstatymo įsigaliojimo, gali būti tenkinami tik tuo atveju, jeigu asmuo atitinka šio įstatymo 20 straipsnio reikalavimus.
4. Asmenų prašymai dėl teisės į Lietuvos Respublikos pilietybę įgyvendinimo, pateikti 2008 m. liepos 15 d. priimto Lietuvos Respublikos pilietybės įstatymo pakeitimo įstatymo (Žin., 2008, Nr. 83-3293) nustatytais pagrindais ir tvarka, baigiami nagrinėti pagal tą įstatymą.
5. Asmenų prašymai dėl teisės į Lietuvos Respublikos pilietybės išsaugojimą arba prašymai dėl teisės į Lietuvos Respublikos pilietybės išsaugojimą patvirtinančių dokumentų išdavimo, pateikti 2008 m. liepos 15 d. priimto Lietuvos Respublikos pilietybės įstatymo pakeitimo įstatymo (Žin., 2008, Nr. 83-3293) nustatytais pagrindais ir tvarka, baigiami nagrinėti pagal tą įstatymą.
6. Iki šio įstatymo 12 straipsnio įsigaliojimo asmenims, turintiems teisę atkurti Lietuvos Respublikos pilietybę, ir lietuvių kilmės asmenims jų prašymu Lietuvos Respublikos Vyriausybės nustatyta tvarka išduodami teisės į Lietuvos Respublikos pilietybę išsaugojimą patvirtinantys dokumentai.
7. Asmenys, kuriems iki šio įstatymo įsigaliojimo yra išduoti teisės į Lietuvos Respublikos pilietybės išsaugojimą patvirtinantys dokumentai, turi teisę:
1) jeigu jie atitinka šio įstatymo 9 straipsnyje nustatytas Lietuvos Respublikos pilietybės atkūrimo sąlygas, atkurti Lietuvos Respublikos pilietybę pateikę šio įstatymo 38 straipsnio 3 dalyje nurodytus prašymą ir dokumentus vidaus reikalų ministrui per šio įstatymo 37 straipsnio 2 dalyje nurodytas įstaigas. Asmeniui išduotas teisę į Lietuvos Respublikos pilietybės išsaugojimą patvirtinantis dokumentas prilyginamas šio įstatymo 38 straipsnio 3 dalies 2 punkte nurodytam teisę atkurti Lietuvos Respublikos pilietybę patvirtinančiam dokumentui;
2) jeigu jie atitinka šio įstatymo 10 straipsnyje nustatytas Lietuvos Respublikos pilietybės suteikimo supaprastinta tvarka sąlygas, įgyti Lietuvos Respublikos pilietybę supaprastinta tvarka pateikę šio įstatymo 39 straipsnio 3 dalyje nurodytus prašymą ir dokumentus Respublikos Prezidentui per šio įstatymo 37 straipsnio 2 dalyje nurodytas įstaigas. Asmeniui išduotas teisę į Lietuvos Respublikos pilietybės išsaugojimą patvirtinantis dokumentas prilyginamas šio įstatymo 39 straipsnio 3 dalies 2 punkte nurodytam lietuvių kilmę patvirtinančiam dokumentui.
8. Lietuvos Respublikos piliečiams, kuriems iki šio įstatymo įsigaliojimo Lietuvos Respublikos Vyriausybė leido eiti pareigas kitos valstybės tarnyboje, iš naujo gauti leidimą eiti pareigas kitos valstybės tarnyboje nereikia.
9. Lietuvos Respublikos piliečiams, kurie iki šio įstatymo įsigaliojimo pradėjo eiti pareigas kitos Europos Sąjungos valstybės narės valstybės tarnyboje, pagal šį įstatymą leidimo eiti pareigas tos valstybės tarnyboje nereikia.
>>> 10. Šio įstatymo 7 straipsnio 1 punktas taikomas Lietuvos Respublikos piliečių vaikams, kurie gimdami įgijo Lietuvos Respublikos pilietybę ir kitos valstybės pilietybę nuo 1990 m. kovo 11 d. iki 2008 m. liepos 22 d., jeigu jie patys arba, jeigu jie nesukakę 18 metų, jų teisėti atstovai raštu prašo laikyti juos Lietuvos Respublikos piliečiais. Toks prašymas gali būti paduodamas Lietuvos Respublikos Vyriausybės įgaliotai institucijai, Lietuvos Respublikos diplomatinėms atstovybėms ar konsulinėms įstaigoms. Prie prašymo pridedamas prašančio asmens arba asmens, kuriam atstovaujama, gimimo liudijimas ar jį atitinkantis dokumentas ir dokumentas, patvirtinantis, kad šio asmens tėvai ar vienas iš tėvų jo gimimo metu buvo Lietuvos Respublikos piliečiai, taip pat dokumentas, liudijantis, kad asmuo gimdamas įgijo kitos valstybės pilietybę. Jeigu asmuo atitinka šias sąlygas, Lietuvos Respublikos Vyriausybės įgaliota institucija konstatuoja Lietuvos Respublikos pilietybės turėjimo faktą.
TAR pastaba: 1. Asmenų ar vaikų, nesukakusių 18 metų, teisėtų atstovų prašymai laikyti juos Lietuvos Respublikos piliečiais, pateikti iki 2023-11-16 įstatymo Nr. XIV-2240 įsigaliojimo dienos (2023-12-01), baigiami nagrinėti pagal šį įstatymą.
2. Asmenys, kurie gimdami įgijo Lietuvos Respublikos pilietybę ir kitos valstybės pilietybę nuo 1990 m. kovo 11 d. iki 2008 m. liepos 22 d. ir neteko Lietuvos Respublikos pilietybės Lietuvos Respublikos pilietybės įstatymo nustatytais atvejais iki 2023-11-16 įstatymo Nr. XIV-2240 įsigaliojimo dienos (2023-12-01), gali paduoti prašymus dėl Lietuvos Respublikos pilietybės grąžinimo.
11. Nuo 2008 m. liepos 22 d. iki šio įstatymo įsigaliojimo dienos gimę vaikai, kurių tėvai ar vienas iš jų vaiko gimimo metu buvo Lietuvos Respublikos piliečiai, nesvarbu, ar vaikas gimė Lietuvos Respublikos teritorijoje ar už jos ribų ir ar gimdamas įgijo kitos valstybės pilietybę, ar ne, laikomi Lietuvos Respublikos piliečiais, įgijusiais Lietuvos Respublikos pilietybę gimstant.

### xfd990492c70
Tool says: a time limit has passed.
Details: terminas 2008-07-22 ankstesnis už priėmimo datą 2010-12-02 | limit: 2008-07-22, adopted: 2010-12-02
Adopted / register number of the citing law: Lietuvos Respublikos pilietybės įstatymas

---

## LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 1, 2, 5, 6, 10, 13, 20, 23, 35, 36, 38, 39, 40, 41, 58, 59 STRAIPSNIŲ, III SKYRIAUS IR ĮSTAT
Citing article, whole:
7 straipsnis. 20 straipsnio pakeitimas
¶1 Pakeisti 20 straipsnio 2 dalį ir ją išdėstyti taip:
>>> ¶2 „2. Motinoms, kurios pagimdė ir išaugino iki 8 metų 5 ir daugiau vaikų, taip pat tėvams (įtėviams), kurie ne mažiau kaip 15 metų slaugė namuose savo vaikus (įvaikius), kuriems nustatytas neįgalumo lygis (iki 2005 m. liepos 1 d. – invalidumas), nepaisant jų neįgalumo lygio (iki 2005 m. liepos 1 d – invalidumo grupės), arba savo vaikus (įvaikius), pripažintus netekusiais 60 procentų ir daugiau dalyvumo (iki 2023 m. gruodžio 31 d. – pripažintus netekusiais 60 procentų ir daugiau darbingumo, iki 2004 m. balandžio 1 d. – I ar II grupės invalidais nuo vaikystės arba iki 2005 m. liepos 1 d. – tapusius I ar II grupės invalidais iki 18 metų), jeigu šiems vaikams (įvaikiams) buvo nustatytas neįgalumo lygis arba šie jų vaikai (įvaikiai) buvo pripažinti asmenimis su negalia (iki 2023 m. gruodžio 31 d. – neįgaliaisiais, iki 2005 m. liepos 1 d. – invalidais) iki 18 metų, bei asmenims, kurie ne mažiau kaip 15 metų slaugė namuose asmenis, kuriems nustatytas individualios pagalbos teikimo išlaidų kompensacijos pirmo ar antro lygio poreikis (iki 2023 m. gruodžio 31 d. – specialusis nuolatinės slaugos poreikis, iki 2005 m. liepos 1 d. – pripažintus visiškos negalios invalidus), išankstinė senatvės pensija, jeigu jie atitinka šio straipsnio 1 dalies 1, 3, 4, 5 punktuose nurodytas sąlygas, gali būti paskirta ir tuo atveju, jeigu kreipimosi dėl išankstinės senatvės pensijos dieną šie asmenys turi ne mažesnį kaip pusė būtinojo stažo senatvės pensijai skirti, galiosiančio tais metais, kuriais asmuo sukaks senatvės pensijos amžių, stažą.“

### xc0a42adfbb0
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2023-12-14 | limit: 2005-07-01, adopted: 2023-12-14
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 1, 2, 5, 6, 10, 13, 20, 23, 35, 36, 38, 39, 40, 41, 58, 59 STRAIPSNIŲ, III SKYRIAUS IR ĮSTATYMO 3, 6 PRIEDŲ PAKEITIMO ĮSTATYMAS

### x45111e500ca
Tool says: a time limit has passed.
Details: terminas 2004-04-01 ankstesnis už priėmimo datą 2023-12-14 | limit: 2004-04-01, adopted: 2023-12-14
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 1, 2, 5, 6, 10, 13, 20, 23, 35, 36, 38, 39, 40, 41, 58, 59 STRAIPSNIŲ, III SKYRIAUS IR ĮSTATYMO 3, 6 PRIEDŲ PAKEITIMO ĮSTATYMAS

### x21ba34d4f10
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2023-12-14 | limit: 2005-07-01, adopted: 2023-12-14
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 1, 2, 5, 6, 10, 13, 20, 23, 35, 36, 38, 39, 40, 41, 58, 59 STRAIPSNIŲ, III SKYRIAUS IR ĮSTATYMO 3, 6 PRIEDŲ PAKEITIMO ĮSTATYMAS

### x0fb3873d47d
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2023-12-14 | limit: 2005-07-01, adopted: 2023-12-14
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 1, 2, 5, 6, 10, 13, 20, 23, 35, 36, 38, 39, 40, 41, 58, 59 STRAIPSNIŲ, III SKYRIAUS IR ĮSTATYMO 3, 6 PRIEDŲ PAKEITIMO ĮSTATYMAS

### xf0c315eb217
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2023-12-14 | limit: 2005-07-01, adopted: 2023-12-14
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SOCIALINIO DRAUDIMO PENSIJŲ ĮSTATYMO NR. I-549 1, 2, 5, 6, 10, 13, 20, 23, 35, 36, 38, 39, 40, 41, 58, 59 STRAIPSNIŲ, III SKYRIAUS IR ĮSTATYMO 3, 6 PRIEDŲ PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
151 straipsnis. Įstatymo projekto svarstymo Seimo posėdyje tvarka
>>> 1. Seimo posėdžių sekretoriate užregistruoti įstatymo projektas ir komiteto išvados paskelbiami Seimo interneto svetainėje ne vėliau kaip prieš 72 valandas iki Seimo posėdžio, kuriame svarstomas šis projektas, pradžios.
2. Svarstymo Seimo posėdyje metu aptariamas įstatymo projekto tikslingumas, koncepcija, pagrindinės projekto nuostatos ir principai, pateikiamos visos pagrindiniame komitete gautos įstatymų leidybos iniciatyvos teisę turinčių asmenų pataisos ir papildymai, taip pat pataisos, kurias dėl komiteto patvirtinto įstatymo projekto, likus ne mažiau kaip 48 valandoms iki Seimo posėdžio darbotvarkėje numatyto laiko įstatymo projektą pradėti svarstyti, pateikė Respublikos Prezidentas, Vyriausybė ar Seimo narys. Įstatymo projekto svarstymo Seimo posėdyje metu dėl šių pataisų ir papildymų priimamas Seimo sprendimas.
3. Seimo posėdyje įstatymo projektas svarstomas tokia tvarka:
1) pagrindinio įstatymo projektą nagrinėjančio komiteto pranešimas, kurio metu pristatomos komiteto išvados apie projekto svarstymo pagrindiniame komitete rezultatus;
2) balsavimas, jeigu pagrindinis komitetas siūlo projektą grąžinti iniciatoriams arba jį atmesti. Jeigu Seimas nepritaria pagrindinio komiteto siūlymui, Seimas gali paskirti kitą pagrindinį komitetą arba sudaryti specialią Seimo komisiją įstatymo projektui tobulinti. Ši komisija tokiu atveju atlieka pagrindinio komiteto funkcijas ir dirba pagal tokio komiteto darbo tvarką. Jeigu priimamas nutarimas paskirti kitą pagrindinį komitetą ar specialią komisiją projektui tobulinti, kartu turi būti priimtas Seimo protokolinis nutarimas, kuriame turi būti suformuluotos pagrindinės nuostatos, ką pagrindinis komitetas ar speciali komisija turi projekte pataisyti. Šio protokolinio nutarimo projektą turi pateikti Seimo narys, teikiantis siūlymą projektą perduoti kitam pagrindiniam komitetui patobulinti;
3) alternatyvių projektų, jeigu jų yra, iniciatorių atstovų pranešimai;
4) kitų komitetų papildomi pranešimai;
5) bendroji diskusija įstatymo projekto esminėms nuostatoms aptarti - Vyriausybės, kitų komitetų, frakcijų ir paskirų Seimo narių kalbos;
6) po bendrosios diskusijos, jeigu alternatyvaus projekto autoriai nesutinka su pagrindinio komiteto sprendimu nepritarti alternatyviam projektui, balsuojama, ar pritarti komiteto sprendimui;
7) taip pat, jeigu to reikalauja Seimo narys, po bendrosios diskusijos balsuojama, ar pritarti pagrindinio komiteto patvirtintam įstatymo projektui;
8) jeigu Seimas nepritaria pagrindinio komiteto pateiktam projektui arba jeigu Seimas nutaria pritarti alternatyviam projektui, kuriam nepritarė pagrindinis komitetas, daroma svarstymo pertrauka Seimo posėdyje ir projektas arba grąžinamas tam pačiam pagrindiniam komitetui tobulinti, arba Seimas gali paskirti kitą pagrindinį komitetą ar sudaryti specialią Seimo komisiją įstatymo projektui redaguoti. Ši komisija tokiu atveju atlieka pagrindinio komiteto funkcijas ir dirba pagal tokio komiteto darbo tvarką;
9) svarstomi ir priimami sprendimai dėl įstatymo projekto pataisų ir papildymų, kuriuos svarstymo pagrindiniame komitete metu pateikė įstatymų leidybos iniciatyvos teisę turintys asmenys ir kuriems pagrindinis komitetas nepritarė;
10) svarstomi ir priimami sprendimai dėl įstatymo projekto pataisų ir papildymų, kuriuos, likus ne mažiau kaip 48 valandoms iki projekto svarstymo Seimo posėdyje, pateikė Respublikos Prezidentas, Vyriausybė arba Seimo narys, jeigu jo teikiamą pataisą ar papildymą Seimo posėdžio metu paremia ne mažiau kaip 10 Seimo narių.
4. Seimo posėdžio darbotvarkėje bendrajai diskusijai skirtas laikas dalijamas proporcingai Seimo frakcijų atstovams. Jeigu Seimo frakcijų atstovai iki galo neišnaudoja savo diskusijų laiko, diskusija baigiama pirma numatyto laiko.
5. Kai yra norinčių kalbėti dėl balsavimo motyvų, dėl jų kalbama šio statuto 107 straipsnyje nustatyta tvarka. Šiame straipsnyje nurodyti balsavimai vyksta Seimo posėdžio darbotvarkėje numatytu balsavimo laikotarpiu.

### b5b907a168e3
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Seimo posėdžių sekretoriatas“, kuri paskutinį teisės aktą registre priėmė 2012-06-15
Register: „Lietuvos Respublikos Seimo posėdžių sekretoriatas“ adopted 131 acts, the first 2008-05-28, the last 2012-06-15.
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

---

## LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 16, 20, 24, 25, 30^2, 35, 38, 41, 42, 43, 44, 45 IR 47 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, long: the part in question whole, the rest shortened:
12 straipsnis. 44 straipsnio pakeitimas
Pakeisti 44 straipsnį ir jį išdėstyti taip:
„44 straipsnis. Parama darbo vietoms steigti ar pritaikyti
1. Darbo vietoms steigti ar pritaikyti teikiama ši parama:
1) darbo vietų pritaikymo subsidijavimas;
2) vietinių užimtumo iniciatyvų projektų įgyvendinimas;
3) parama verslui kurti.
2. Šio straipsnio 1 dalies 1 punkte nurodyta parama teikiama Lietuvos Respublikos Vyriausybės ar jos įgaliotos institucijos nustatyta tvarka Užimtumo tarnybos atrinktiems […]
1) techninės pagalbos priemonėms, reikalingoms darbo vietai pritaikyti neįgaliesiems, ar darbo procese naudojamiems specialiems įrenginiams (mašinoms, aparatams, prietais […]
2) turto valdymo teise ne mažiau kaip 36 mėnesius nuo numatomos darbo vietos pritaikymo dienos valdomam pastatui (patalpai, patalpoms) remontuoti, siekiant užtikrinti apl […]
3. Šio straipsnio 1 dalies 2 ir 3 punktuose nurodyta parama teikiama subsidijos gavėjams šio įstatymo 46 ir 47 straipsniuose nurodytais atvejais, mokant subsidiją darbo p […]
4. Paramos darbo vietoms steigti ar pritaikyti dydis:
1) šio straipsnio 2 dalies 1 punkte ir 3^ dalyje ^ nustatytais atvejais vienai darbo vietai negali viršyti 31 Lietuvos Respublikos Vyriausybės patvirtintos minimaliosios  […]
2) šio straipsnio 2 dalies 2 punkte nustatytu atveju vienai darbo vietai negali viršyti 4,7 Lietuvos Respublikos Vyriausybės patvirtintos minimaliosios mėnesinės algos dy […]
5. Šio straipsnio 2 dalies 2 punkte nustatytu atveju subsidija skiriama ne dažniau kaip kartą per 36 mėnesius.
6. Panaikinę įsteigtą ar pritaikytą darbo vietą, subsidijos gavėjai, išskyrus mirusius darbo vietas įsisteigusius subsidijos gavėjus, Užimtumo tarnybai turi grąžinti:
1) visą subsidiją, jeigu darbo vieta panaikinama per 12 mėnesių nuo jos įsteigimo ar pritaikymo dienos;
2) 80 procentų subsidijos, jeigu darbo vieta panaikinama 13–24-ą mėnesį nuo jos įsteigimo ar pritaikymo dienos;
3) 50 procentų subsidijos, jeigu darbo vieta panaikinama 25–36-ą mėnesį nuo jos įsteigimo ar pritaikymo dienos.
7. Šio straipsnio 6 dalyje nurodytu darbo vietos panaikinimu laikomi atvejai, kai, nepraėjus 36 mėnesių laikotarpiui nuo darbo vietos įsteigimo ar pritaikymo dienos, atsi […]
1) darbo sutartis su įdarbintu asmeniu nutraukiama ir per 30 darbo dienų nuo jos nutraukimo dienos, į šį terminą neįskaičiuojant laikotarpio, kurį Lietuvos Respublikos Vy […]
2) prastova įdarbinto asmens darbo vietoje ne dėl jo kaltės tęsiasi ilgiau kaip 30 kalendorinių dienų iš eilės, išskyrus atvejus, kai prastova tęsiasi dėl Lietuvos Respub […]
3) keičiama įdarbinto asmens darbo sutartyje nustatyta darbo vieta ar funkcijos be Užimtumo tarnybos sutikimo (šiuo atveju darbo vieta laikoma panaikinta nuo darbo vietos […]
4) šio įstatymo 47 straipsnio 2 dalyje nurodytais atvejais asmenys, pradėję savo verslą įsteigtoje darbo vietoje, ilgiau kaip 120 dienų iš eilės arba daugiau kaip 140 die […]
5) įsiteisėja teismo nutartis iškelti bankroto bylą subsidijos gavėjui arba kreditorių susirinkimas priima nutarimą bankroto procedūras vykdyti ne teismo tvarka ir dėl ši […]
6) priimamas sprendimas subsidijos gavėją likviduoti – darbo vieta laikoma panaikinta nuo likviduojamos įmonės statuso įregistravimo Juridinių asmenų registre dienos;
7) subsidijos gavėjas per 20 darbo dienų be pateisinamos priežasties neatsako į Užimtumo tarnybos raštu ar elektroninių ryšių priemonėmis pateiktą kreipimąsi dėl informac […]
8. Subsidijos gavėjas privalo grąžinti Užimtumo tarnybai visą jam pervestą subsidiją, jeigu jis:
1) subsidiją panaudojo ne pagal paskirtį. Jeigu nustatoma, kad ne pagal paskirtį panaudota tik subsidijos dalis, privalo būti grąžinama ne pagal paskirtį panaudota subsid […]
2) neįsteigė ar nepritaikė darbo vietos iki vienos iš paramos darbo vietoms steigti ar pritaikyti priemonių įgyvendinimo ir finansavimo sutartyje nurodyto laikotarpio;
3) raštu ar elektroninių ryšių priemonėmis praneša Užimtumo tarnybai apie atsisakymą vykdyti sutartinius įsipareigojimus (nurodomas juridinio asmens pavadinimas ir kodas  […]
4) nevykdo šio straipsnio 9 ir 10 dalyse nustatytų reikalavimų;
5) nesudaro sąlygų Užimtumo tarnybai atlikti darbo vietos steigimo ar pritaikymo patikrą vietoje arba šioje darbo vietoje 36 mėnesius nuo jos įsteigimo ar pritaikymo atli […]
6) pateikė žinomai klaidingą informaciją apie išlaidas ir tikslus, kuriems buvo prašoma konkreti subsidija;
7) nuslėpė aplinkybes, svarbias priimant sprendimą skirti konkrečią subsidiją;
8) turi paskirtą baudą už šio įstatymo 56, 57, 58 ar 59^2 straipsnyje nurodytą pažeidimą, taip pat jeigu subsidijos gavėjo vadovui ar kitam atsakingam asmeniui pagal Liet […]
9. Subsidijos gavėjas privalo:
>>> 1) apmokėti ne mažiau kaip 35 procentus kiekvienos darbo vietos steigimo ar pritaikymo išlaidų, išskyrus atvejus, kai įdarbinami neįgalieji (už kiekvieną neįgalų darbuotoją, kuriam nustatytas sunkus neįgalumo lygis ar 25 procentų neviršijantis darbingumo lygis (iki 2005 m. liepos 1 d. – I grupės invalidą), – 20 procentų; už neįgalų darbuotoją, kuriam nustatytas vidutinis neįgalumo lygis ar 30–40 procentų darbingumo lygis (iki 2005 m. liepos 1 d. – II grupės invalidą), – 30 procentų), ir įsteigtą ar pritaikytą darbo vietą išlaikyti ne mažiau kaip 36 mėnesius nuo Užimtumo tarnybos siųstų asmenų įdarbinimo. Darbdavys savo sprendimu gali nustatyti didesnę, negu nurodyta šioje dalyje, nuosavų lėšų dalį, skiriamą darbo vietų steigimo ar pritaikymo išlaidoms apmokėti;
2) iki vienos iš paramos darbo vietoms steigti priemonių įgyvendinimo ir finansavimo sutarties pasirašymo dienos Užimtumo tarnybai pateikti šios sutarties galiojimo užtik […]
3) valstybės ir nuosavoms lėšoms atsidaryti specialią sąskaitą Lietuvos Respublikoje ar kitoje Europos Sąjungos valstybėje narėje veikiančioje kredito, mokėjimo ir (ar) e […]
4) darbo vietą įsteigti ar pritaikyti ir Lietuvos Respublikos Vyriausybės ar jos įgaliotos institucijos nustatyta tvarka visiškai atsiskaityti su Užimtumo tarnyba už sute […]
5) savo lėšomis apdrausti ilgalaikį materialųjį turtą, kuriam įsigyti steigiant darbo vietą ar ją pritaikant buvo naudota subsidija, maksimaliu turto atkuriamosios vertės […]
10. Subsidijos gavėjas 36 mėnesių laikotarpį nuo darbo vietos įsteigimo ar pritaikymo dienos ir šio straipsnio 7 dalies 4 punkte nurodytais atvejais pratęstą įsteigtos da […]
1) parduoti, įkeisti, išnuomoti, dovanoti ar kitaip perleisti arba kitaip suvaržyti teises į turtą, įgytą už subsidiją darbo vietai steigti ar pritaikyti;
2) išvežti už Lietuvos Respublikos teritorijos ribų ilgalaikį materialųjį turtą, kurį įsigijo steigdamas ar pritaikydamas darbo vietas;
3) keisti įdarbinto asmens darbo vietą ar darbo funkcijas, nustatyti ne visą darbo laiką arba ne visą darbo savaitę, kaip nurodyta Lietuvos Respublikos darbo kodekse, jei […]
11. Darbo vietai steigti ar pritaikyti ir asmeniui įdarbinti vienu metu gali būti taikomas tik vienas iš šio straipsnio 1 dalyje nurodytų paramos būdų. Darbdavys negali į […]
12. Jeigu Užimtumo tarnyba nustato, kad subsidijos gavėjas pažeidė šio straipsnio 8, 9 ar 10 dalies nuostatas, jis dėl paramos gavimo iš naujo gali kreiptis ne anksčiau k […]
13. Sprendimus dėl subsidijų grąžinimo priima Užimtumo tarnyba.“

### x2c50f816061
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2022-07-19 | limit: 2005-07-01, adopted: 2022-07-19
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 16, 20, 24, 25, 30^2, 35, 38, 41, 42, 43, 44, 45 IR 47 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

### xba10bbbaa90
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2022-07-19 | limit: 2005-07-01, adopted: 2022-07-19
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMO NR. XII-2470 2, 16, 20, 24, 25, 30^2, 35, 38, 41, 42, 43, 44, 45 IR 47 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos 2007 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas
Citing article, whole:
13 straipsnis. Savivaldybių skolinimosi limitai
1. Nustatyti šiuos savivaldybių skolinimosi limitus:
1) savivaldybės skola negali viršyti 35 procentų (Vilniaus miesto savivaldybės – 50 procentų, Kauno miesto savivaldybės – 50 procentų) patvirtintų tų metų savivaldybės biudžeto pajamų (neįskaitant iš valstybės biudžeto savivaldybei skiriamų specialių tikslinių dotacijų ir valstybės biudžetui grąžinamų bendrosios dotacijos kompensacijų);
2) metinio savivaldybės grynojo skolinimosi suma negali viršyti 20 procentų, iš jų metinio trumpalaikio skolinimosi suma – 10 procentų patvirtintų tų metų savivaldybės biudžeto pajamų (neįskaitant iš valstybės biudžeto savivaldybei skiriamų specialių tikslinių dotacijų ir valstybės biudžetui grąžinamų bendrosios dotacijos kompensacijų);
3) grąžintina tais kalendoriniais metais savivaldybės paskolų ir palūkanų bei su paskolų ėmimu susijusių įmokų suma negali viršyti 20 procentų patvirtintų tų metų savivaldybės biudžeto pajamų (neįskaitant iš valstybės biudžeto savivaldybei skiriamų specialių tikslinių dotacijų ir valstybės biudžetui grąžinamų bendrosios dotacijos kompensacijų);
4) savivaldybės garantijų limitas negali viršyti 5 procentų patvirtintų tų metų savivaldybės biudžeto pajamų (neįskaitant iš valstybės biudžeto savivaldybei skiriamų specialių tikslinių dotacijų ir valstybės biudžetui grąžinamų bendrosios dotacijos kompensacijų).
2. Savivaldybėms, vykdančioms projektus, finansuojamus iš Europos Sąjungos ir kitos tarptautinės finansinės paramos lėšų, šiems projektams vykdyti nustatomas papildomas 10 procentų skolos limitas, iš jų 2 procentų limitas – avansiniam šių projektų finansavimui.
3. Savivaldybėms, kurių investicijų projektai įtraukti į Valstybės investicijų 2007–2009 metų programą, Vyriausybės sprendimu gali būti nustatyti didesni skolinimosi limitai, išskyrus tas savivaldybes, kurios nemažina kreditorių įsiskolinimo.
>>> 4. Į skolinimosi limitus neįskaitomos iš valstybės biudžeto suteiktos trumpalaikės paskolos (įskaitant ir trumpalaikes beprocentes paskolas, suteiktas iki 2004 m. balandžio 1 d.) laikinam pajamų trūkumui padengti.

### x8c9c6a4b381
Tool says: a time limit has passed.
Details: terminas 2004-04-01 ankstesnis už priėmimo datą 2006-12-07 | limit: 2004-04-01, adopted: 2006-12-07
Adopted / register number of the citing law: Lietuvos Respublikos 2007 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

---

## LIETUVOS RESPUBLIKOS BRANDUOLINĖS SAUGOS ĮSTATYMO NR. XI-1539 2, 3, 9, 11, 14, 17, 22, 25, 26, 27, 28, 30, 32, 35, 36, 38, 39, 41, 42, 50 STRAIPSNIŲ, SEPTINTOJO
Citing article, whole:
23 straipsnis. 50 straipsnio pakeitimas
¶1 Pakeisti 50 straipsnį ir jį išdėstyti taip:
¶2 „50 straipsnis. Ataskaitų Europos Komisijai teikimas
>>> ¶3 Valstybinė atominės energetikos saugos inspekcija teikia Europos Komisijai 2009 m. birželio 25 d. Tarybos direktyvos 2009/71/Euratomas, kuria nustatoma Bendrijos branduolinių įrenginių branduolinės saugos sistema, įgyvendinimo ataskaitą pirmą kartą ne vėliau kaip 2014 m. liepos 22 d., o po to – ne vėliau kaip 2020 m. liepos 22 d.“

### xd4e1387cf10
Tool says: a time limit has passed.
Details: terminas 2014-07-22 ankstesnis už priėmimo datą 2017-09-28 | limit: 2014-07-22, adopted: 2017-09-28
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS BRANDUOLINĖS SAUGOS ĮSTATYMO NR. XI-1539 2, 3, 9, 11, 14, 17, 22, 25, 26, 27, 28, 30, 32, 35, 36, 38, 39, 41, 42, 50 STRAIPSNIŲ, SEPTINTOJO SKYRIAUS PAVADINIMO IR 2 PRIEDO PAKEITI

---

## LIETUVOS RESPUBLIKOS MOKSLO IR STUDIJŲ ĮSTATYMAS 2009 m. balandžio 30 d. Nr. XI-242 Vilnius
Citing article, whole:
48 straipsnis. Išorinis studijų vertinimas ir akreditavimas
1. Išorinis studijų vertinimas apima pakopines studijas ir profesines studijas. Išorinio studijų vertinimo tikslai:
1) įvertinti studijų kokybę;
2) užtikrinti nuolatinį studijų programų tobulinimą;
3) plėtoti studijų kokybės užtikrinimo kultūrą;
4) informuoti akademinę bendruomenę ir visuomenę apie studijų kokybę.
2. Išorinis studijų vertinimas apima visų tam tikros krypties studijų programų ir jų vykdymo kokybės analizę aukštosios mokyklos atliktos savianalizės ir stebėsenos duomenų pagrindu, pasitelkiant išorinius ekspertus. Išorinį studijų vertinimą atlieka Studijų kokybės vertinimo centras arba kita aukštojo mokslo kokybės užtikrinimo agentūra, įtraukta į Europos aukštojo mokslo kokybės užtikrinimo agentūrų registrą. Išorinio studijų vertinimo rezultatai skelbiami viešai. Po išorinio studijų įvertinimo aukštoji mokykla, bendradarbiaudama su Studijų kokybės vertinimo centru, įgyvendina išorinio vertinimo metu pateiktas rekomendacijas.
3. Tam tikros krypties studijų akreditavimas – procedūra, kurios metu Studijų kokybės vertinimo centras patvirtina, kad įvertintos studijų krypties konkrečios pakopos (tarp jų trumposios pakopos studijos) arba profesinės studijos atitinka joms nustatytus rodiklius pagal vertinamąsias sritis. Sprendimas dėl akreditavimo priimamas remiantis išorinio studijų vertinimo išvadomis, kiekvienos pakopos (vientisosioms ir profesinėms studijoms atskirai) krypties studijos (tarp jų trumposios pakopos studijos) akredituojamos ne rečiau kaip kartą per 7 metus.
4. Aukštoji mokykla negali vykdyti neakredituotos studijų krypties studijų. Kai yra pagal tokią studijų kryptį studijuojančių studentų, švietimo, mokslo ir sporto ministras nustato tolesnes jų studijų galimybes.
5. Valstybinių aukštųjų mokyklų studijos turi būti vertinamos ir akredituojamos atsižvelgus į valstybės ūkinės, socialinės, kultūrinės plėtros poreikius ir ateities raidos perspektyvą. Studijų išorinio vertinimo ir akreditavimo tvarkos aprašą, vertinamąsias sritis ir rodiklius tvirtina švietimo, mokslo ir sporto ministras.
6. Aukštųjų mokyklų studijų programos registruojamos Studijų, mokymo programų ir kvalifikacijų registro informacinėje sistemoje.
>>> 7. Užsienio valstybių aukštųjų mokyklų filialai gali vykdyti tik tas studijų programas, kurios yra įvertintos aukštojo mokslo kokybės vertinimo agentūros, įtrauktos į Europos aukštojo mokslo kokybės užtikrinimo agentūrų registrą, arba agentūros, kuri yra tikroji Europos aukštojo mokslo kokybės užtikrinimo agentūrų asociacijos narė, pagal kilmės šalies studijų programų vertinimo tvarką ir (arba) akredituotos pagal tos šalies akreditavimo tvarką. Prieš pradedant įgyvendinti studijų programą užsienio valstybės aukštosios mokyklos filiale turi būti įvertintas to filialo pasirengimas įgyvendinti studijų programą Lietuvos Respublikoje. Pasirengimo įgyvendinti studijų programos išorinį vertinimą gali atlikti Studijų kokybės vertinimo centras arba kita aukštojo mokslo kokybės vertinimo agentūra, įtraukta į Europos aukštojo mokslo kokybės užtikrinimo agentūrų registrą, bendradarbiaudama su Studijų kokybės vertinimo centru. Užsienio valstybės aukštosios mokyklos filialas arba jo vykdomos studijų programos privalo būti periodiškai vertinamos aukštojo mokslo kokybės užtikrinimo agentūros pagal užsienio valstybės aukštosios mokyklos filialo kilmės šalyje nustatytą tvarką, o atlikto vertinimo rezultatai turi būti pateikti Studijų kokybės vertinimo centrui ir Švietimo, mokslo ir sporto ministerijai.

### x98aae8cd12b
Tool says: a time limit has passed.
Details: terminas 2000-01-01 ankstesnis už priėmimo datą 2009-04-30 | limit: 2000-01-01, adopted: 2009-04-30
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS MOKSLO IR STUDIJŲ ĮSTATYMAS 2009 m. balandžio 30 d. Nr. XI-242 Vilnius

---

## Lietuvos Respublikos finansinio tvarumo įstatymas
Citing article, whole:
42 straipsnis. Pertvarkymo priemonės ir jų taikymas
1. Pertvarkymo priemonės yra:
1) verslo perleidimas;
2) laikinoji įstaiga;
3) turto atskyrimas;
4) gelbėjimas privačiomis lėšomis.
2. Pertvarkymo priemones įstaigoms pertvarkymo institucija taiko, kai yra tenkinamos visos šios sąlygos:
1) priežiūros institucija, pasikonsultavusi su pertvarkymo institucija, arba pertvarkymo institucija, pasikonsultavusi su priežiūros institucija, nustatė, kad įstaiga žlunga arba galėtų žlugti;
2) atsižvelgiant į laiką ir kitas svarbias aplinkybes, pertvarkymo institucijos nuomone, nėra pagrindo tikėtis, kad kitomis alternatyviomis įstaigai taikomomis privataus sektoriaus priemonėmis arba priežiūros veiksmais, įskaitant kapitalo priemonių ir tinkamų įsipareigojimų nurašymą arba konvertavimą pagal šio įstatymo 58 straipsnį, per pagrįstą laikotarpį būtų išvengta įstaigos žlugimo;
3) pertvarkymo institucija nustato, kad pertvarkymo veiksmai yra būtini vienam ar daugiau šio įstatymo 40 straipsnyje nurodytų pertvarkymo tikslų pasiekti ir kad jie yra proporcingi tiems tikslams, o įstaigą likvidavus iškeliant bankroto bylą, tų pertvarkymo tikslų būtų pasiekta mažesniu mastu.
3. Šio straipsnio 2 dalies 1 punkto tikslais laikoma, kad įstaiga žlunga arba gali žlugti, jeigu yra bent viena iš šių aplinkybių:
1) įstaiga pažeidžia arba, remiantis objektyviais tokį vertinimą pagrindžiančiais veiksniais, artimiausiu metu pažeis licencijai išlaikyti taikomus reikalavimus taip, kad priežiūros institucija turėtų pagrindo atšaukti licenciją, įskaitant atvejus ir dėl to, kad įstaiga patyrė arba, tikėtina, patirs nuostolių, kuriems padengti reikės visų jos nuosavų lėšų arba didelės jų dalies;
2) įstaigos turtas yra arba, remiantis objektyviais veiksniais, nustatoma, kad artimoje ateityje bus mažesnis už jos įsipareigojimus;
3) įstaiga negali arba, remiantis objektyviais tokį vertinimą pagrindžiančiais veiksniais, nustatoma, kad artimoje ateityje negalės suėjus terminui apmokėti savo skolų arba įvykdyti kitų įsipareigojimų;
4) įstaigos gyvybingumui, likvidumui arba mokumui išsaugoti arba atkurti reikalinga valstybės pagalba, kuri nėra prevencinė viešoji finansinė parama, kaip ji apibrėžta šio įstatymo 39 straipsnyje.
4. Šio įstatymo 1 straipsnio 2 dalies 5 punkte nurodytoms finansų įmonėms pertvarkymo priemonės gali būti taikomos, kai šio straipsnio 2 dalyje nurodytos sąlygos tenkinamos tiek dėl finansų įmonės, tiek dėl patronuojančiosios įmonės, kuriai taikoma jungtinė (konsoliduota) priežiūra.
5. Šio įstatymo 1 straipsnio 2 dalies 4 punkte nurodytiems subjektams pertvarkymo priemonės gali būti taikomos, kai tie subjektai tenkina šio straipsnio 2 dalyje nurodytas sąlygas.
6. Nepaisant to, kad dėl šio įstatymo 1 straipsnio 2 dalies 4 punkte nurodyto subjekto nėra tenkinamos šio straipsnio 2 dalyje nurodytos sąlygos, pertvarkymo institucija gali imtis šio subjekto pertvarkymo veiksmų, kai nustato, kad yra tenkinamos visos šios sąlygos:
1) subjektas yra pertvarkytinas subjektas;
2) viena ar daugiau to subjekto patronuojamųjų įmonių, kurios yra įstaigos, bet nėra pertvarkytini subjektai, tenkina šio straipsnio 2 dalyje nustatytas sąlygas;
3) šio straipsnio 6 dalies 2 punkte nurodytų patronuojamųjų įmonių turtas ir įsipareigojimai yra tokie, kad šių įmonių žlugimas kelia grėsmę visai pertvarkytinai grupei, ir imtis subjekto pertvarkymo veiksmų yra būtina, kad būtų pertvarkytos tokios patronuojamosios įmonės, kurios yra įstaigos, arba visa pertvarkytina grupė.
7. Kai mišrios veiklos kontroliuojančiosios bendrovės patronuojamąsias įstaigas tiesiogiai arba netiesiogiai kontroliuoja tarpinė finansų kontroliuojančioji bendrovė, tarpinė finansų kontroliuojančioji bendrovė pertvarkymo plane turi būti nurodoma kaip pertvarkytinas subjektas ir finansinės grupės pertvarkymo veiksmai turi būti taikomi šiai tarpinei finansų kontroliuojančiajai bendrovei ir netaikomi mišrios veiklos kontroliuojančiajai bendrovei.
8. Pertvarkymo institucija gali taikyti pertvarkymo priemones centrinei įstaigai ir jos nuolat kontroliuojamoms kredito įstaigoms, kurios priklauso tai pačiai pertvarkytinai grupei, jeigu visa pertvarkytina grupė atitinka šio straipsnio 2 dalyje nustatytas sąlygas.
9. Pertvarkymo priemonės gali būti panaudojamos individualiai arba taikant bet kokį jų derinį, išskyrus turto atskyrimo priemonę, kuri visada taikoma kartu su bent viena iš šio straipsnio 1 dalies 1, 2 ar 4 punkte nurodyta priemone.
>>> 10. Kai pertvarkymo priemonių taikymas gali lemti tai, kad kreditoriai turės padengti nuostolius arba jų reikalavimai bus konvertuojami, pertvarkymo institucija, laikydamasi šio skyriaus ketvirtajame skirsnyje nustatytų reikalavimų, nurašo arba konvertuoja kapitalo priemones ir tinkamus įsipareigojimus pagal šio įstatymo [[58 straipsnį]], prieš pat taikydama atitinkamą pertvarkymo priemonę arba kartu taikydama tą priemonę.
11. Kai taikomos tik verslo perleidimo arba laikinosios įstaigos priemonės ir perduodama tik dalis pertvarkomo subjekto turto, teisių ar įsipareigojimų, likusi įstaiga ar subjektas, kurių turtas, teisės arba įsipareigojimai perduoti, likviduojami iškeliant bankroto bylą. Toks likvidavimas įvykdomas per pagrįstą laikotarpį, atsižvelgiant į tai, ar įstaiga ar subjektas turi teikti paslaugas arba leisti naudotis savo infrastruktūra pagal šio įstatymo 47 straipsnį tam, kad turto, teisių ar įsipareigojimų gavėjas (toliau – gavėjas) galėtų vykdyti jam perduotą veiklą ar teikti jam perduotas paslaugas, ir į kitas priežastis, dėl kurių būtina tęsti likusios įstaigos ar subjekto veiklą, kad būtų pasiekti šio įstatymo 40 straipsnyje nurodyti pertvarkymo tikslai arba būtų laikomasi šio įstatymo 41 straipsnyje nurodytų principų.
12. Pertvarkymo institucija ir Pertvarkymo fondas turi siekti susigrąžinti visas pagrįstas išlaidas, faktiškai patirtas vykdant pertvarkymo veiksmus bet kuriuo iš šių būdų arba jų deriniu:
1) kaip atskaitymą iš atlygio, gavėjo sumokėto pertvarkomam subjektui arba prireikus nuosavybės priemonių savininkams;
2) iš pertvarkomo subjekto kaip privilegijuotasis kreditorius;
3) iš pajamų, gautų nutraukus laikinosios įstaigos arba turto valdymo įmonės veiklą, kaip privilegijuotasis kreditorius.
13. Šio straipsnio 12 dalyje nurodytų susigrąžintinų išlaidų nustatymo ir susigrąžinimo tvarką nustato pertvarkymo institucija.

### db12f0f24839
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 42 str. 10 d. siunčia į 58 str., o 58 str. 2 d. 1 p. ( finansinio tvarumo įstatymas) siunčia atgal į 42 str.
Reference: „58 straipsnį“ at 42 str. 10 d.
The other provision (58 str. 2 d. 1 p.): 1) šio įstatymo 42 straipsnyje nustatyta tvarka nustatoma, kad tenkinamos pertvarkymo sąlygos, – tokiu atveju atitinkamos kapitalo priemonės ir tinkami įsipareigojimai pagal šio straipsnio 5 dalį nurašomi arba konvertuojami prieš imantis pertvarkymo veiksmų, arba;
Adopted / register number of the citing law: Lietuvos Respublikos finansinio tvarumo įstatymas

---

## Lietuvos Respublikos Lietuvos gyventojų genocido ir rezistencijos tyrimo centro įstatymas
Citing article, whole:
>>> ir tęsiasi iki 1990 m. kovo 11 d.;

### x76128445151
Tool says: a time limit has passed.
Details: terminas 1990-03-11 ankstesnis už priėmimo datą 1997-06-05 | limit: 1990-03-11, adopted: 1997-06-05
Adopted / register number of the citing law: Lietuvos Respublikos Lietuvos gyventojų genocido ir rezistencijos tyrimo centro įstatymas

---

## Lietuvos Respublikos vadovybės apsaugos įstatymas
Citing article, whole:
47 straipsnis. Tarnybos stažas
>>> 1. Pareigūno tarnybos stažas skaičiuojamas tarnybos pradžia laikant jo priėmimo į tarnybą Vadovybės apsaugos tarnyboje datą ir į tarnybos stažą papildomai įskaitant (tarp jų ir laikotarpius, buvusius iki 1990 m. kovo 11 d.):
1) faktinį tarnybos vidaus reikalų, vidaus tarnybos, krašto apsaugos, valstybės saugumo, prokuratūros sistemose, Lietuvos Respublikos specialiųjų tyrimų tarnyboje, Kalėjimų departamente prie Lietuvos Respublikos teisingumo ministerijos (toliau – Kalėjimų departamentas), jam pavaldžiose įstaigose ir valstybės įmonėse, Lietuvos Respublikos muitinėje laiką nuo paskyrimo į pareigūno pareigas ar kario statuso įgijimo dienos;
2) darbo įstaigose ir organizacijose laiką, jeigu pareigūnas buvo nusiųstas dirbti į jas būdamas įtrauktas į Vidaus reikalų ministerijos, Lietuvos Respublikos valstybės saugumo departamento ar Lietuvos Respublikos krašto apsaugos ministerijos kadrų rezervą ar Specialiųjų tyrimų tarnybos personalo rezervą;
3) nuteisto pareigūno ar kario bausmės atlikimo laiką, jeigu vėliau jis išteisintas;
4) faktinį tarnybos kitų valstybių ginkluotosiose pajėgose, pasienio tarnyboje, vidaus reikalų ir kitose tarnybose (išskyrus tarnybą naikintojų būriuose ir batalionuose) laiką – Vyriausybės nustatyta tvarka;
5) darbo policijoje (milicijoje), Valstybės sienos apsaugos tarnyboje prie Lietuvos Respublikos vidaus reikalų ministerijos, vidaus tarnybos, valstybės saugumo, krašto apsaugos ir prokuratūros sistemose, Kalėjimų departamente ir jam pavaldžiose įstaigose ir valstybės įmonėse laiką Lietuvos Respublikos darbo sutarties įstatymo pagrindais, jeigu vėliau tos pareigos priskirtos pareigūno pareigoms;
6) darbo laiką, dirbtą profesionaliosios priešgaisrinės apsaugos padalinio vadovu, operatyviniu budėtoju, profilaktikos instruktoriumi, sargybos viršininku, skyrininku, ugniagesiu (gaisrininku), vairuotoju, dispečeriu, dujų ir dūmų apsaugos tarnybos meistru (priešdūminės ir priešdujinės tarnybos meistru) Darbo sutarties įstatymo pagrindais, jeigu vėliau šis darbuotojas buvo paskirtas statutiniu priešgaisrinės apsaugos pareigūnu;
>>> 7) vieną tarnybos ar darbo dieną Lietuvos Respublikos krašto apsaugos departamento struktūriniuose padaliniuose nuo 1990 m. balandžio 25 d. iki 1991 m. rugpjūčio 23 d., Valstybės saugumo departamento prie Lietuvos Respublikos Vyriausybės sistemoje nuo 1990 m. kovo 26 d. iki 1991 m. rugpjūčio 23 d. ir Lietuvos Respublikos vadovybės apsaugos tarnyboje bei Lietuvos Respublikos Aukščiausiosios Tarybos Apsaugos skyriuje nuo 1990 m. balandžio 11 d. iki 1991 m. rugpjūčio 23 d. – kaip tris tarnybos dienas;
>>> 8) pareigūnui, pradėjusiam tarnauti ar dirbti Lietuvos Respublikos krašto apsaugos sistemoje, ir asmeniui, pradėjusiam tarnauti ar dirbti Lietuvos Respublikos Aukščiausiosios Tarybos Apsaugos skyriuje iki 1991 m. gruodžio 31 d., taip pat Valstybės saugumo departamente prie Lietuvos Respublikos Vyriausybės nuo 1990 m. kovo 26 d. iki 1991 m. gruodžio 2 d. ir Lietuvos Respublikos nacionalinio saugumo tarnyboje nuo 1991 m. gruodžio 2 d. iki 1991 m. gruodžio 31 d., – 80 procentų iki šio laiko turėto darbo stažo;
9) mokymosi statutinėse profesinio mokymo įstaigose, aukštosiose, specialiosiose vidurinėse, aukštesniosiose Lietuvos Respublikos policijos (vidaus reikalų), saugumo ir karo mokyklose laiką. Mokymosi tokiose pat kitų valstybių mokyklose laikas gali būti įskaitytas į tarnybos Vadovybės apsaugos tarnyboje stažą Vyriausybės nustatyta tvarka. Į tarnybos Vadovybės apsaugos tarnyboje stažą taip pat įskaitoma pusė mokymosi kitose aukštosiose mokyklose laiko, jeigu jas baigę asmenys per 3 mėnesius raštu pareiškė valią būti priimti į Vadovybės apsaugos tarnybą, pailginant šį 3 mėnesių laikotarpį ligos, nėštumo ir gimdymo bei tėvystės atostogų, taip pat būtinosios tarnybos kariuomenėje ar dalyvavimo kariniuose mokymuose trukme;
10) pareigūno laikinojo nedarbingumo laiką, kasmetinių, papildomų, nėštumo ir gimdymo, tėvystės, vaiko priežiūros, mokymosi, persikėlimo ir nemokamų atostogų laiką, priverstinės pravaikštos dėl neteisėto atleidimo iš pareigų laiką, taip pat buvimo Vidaus reikalų ministerijos personalo žinioje laiką;
11) vieną tarnybos dieną tarptautinių organizacijų misijose Vyriausybės siuntimu taikos įvedimo misijose – kaip 3 dienas, taikos palaikymo misijose ir patarėjų bei stebėtojų misijose – kaip 2 dienas.
2. Priedo už tarnybos Lietuvos valstybei metus dydis yra 1 procentas pareiginės algos už kiekvienus metus, įskaičiuojamus į pagal šio straipsnio 1 dalyje nustatytą tarnybos stažą, į jį papildomai įskaitant Valstybės tarnybos įstatyme nustatytą valstybės tarnautojo tarnybos stažą. Priedas už tarnybos Lietuvos valstybei metus negali viršyti 20 procentų pareiginės algos.

### xbdf0045dfe6
Tool says: a time limit has passed.
Details: terminas 1990-03-11 ankstesnis už priėmimo datą 2002-11-07 | limit: 1990-03-11, adopted: 2002-11-07
Adopted / register number of the citing law: Lietuvos Respublikos vadovybės apsaugos įstatymas

### xe830dc642cd
Tool says: a time limit has passed.
Details: terminas 1991-08-23 ankstesnis už priėmimo datą 2002-11-07 | limit: 1991-08-23, adopted: 2002-11-07
Adopted / register number of the citing law: Lietuvos Respublikos vadovybės apsaugos įstatymas

### xf34dfa48e6c
Tool says: a time limit has passed.
Details: terminas 1991-08-23 ankstesnis už priėmimo datą 2002-11-07 | limit: 1991-08-23, adopted: 2002-11-07
Adopted / register number of the citing law: Lietuvos Respublikos vadovybės apsaugos įstatymas

### xc38096e91c8
Tool says: a time limit has passed.
Details: terminas 1991-08-23 ankstesnis už priėmimo datą 2002-11-07 | limit: 1991-08-23, adopted: 2002-11-07
Adopted / register number of the citing law: Lietuvos Respublikos vadovybės apsaugos įstatymas

### xbc5fa835289
Tool says: a time limit has passed.
Details: terminas 1991-12-31 ankstesnis už priėmimo datą 2002-11-07 | limit: 1991-12-31, adopted: 2002-11-07
Adopted / register number of the citing law: Lietuvos Respublikos vadovybės apsaugos įstatymas

### xddff0a1edcd
Tool says: a time limit has passed.
Details: terminas 1991-12-02 ankstesnis už priėmimo datą 2002-11-07 | limit: 1991-12-02, adopted: 2002-11-07
Adopted / register number of the citing law: Lietuvos Respublikos vadovybės apsaugos įstatymas

### xad196984bac
Tool says: a time limit has passed.
Details: terminas 1991-12-31 ankstesnis už priėmimo datą 2002-11-07 | limit: 1991-12-31, adopted: 2002-11-07
Adopted / register number of the citing law: Lietuvos Respublikos vadovybės apsaugos įstatymas

---

## LIETUVOS RESPUBLIKOS ADMINISTRACINIŲ NUSIŽENGIMŲ KODEKSO 12, 29, 243^1, 251, 304^2, 308^1, 310, 589 STRAIPSNIŲ IR PRIEDO PAKEITIMO, KODEKSO PAPILDYMO 243^2, 270
Citing article, whole:
16 straipsnis. Įstatymo įsigaliojimas, įgyvendinimas ir taikymas
1. Šis įstatymas, išskyrus šio įstatymo 4, 6, 12, 13, 14 straipsnius ir 15 straipsnio 1, 11 ir 12 dalis, įsigalioja 2026 m. sausio 13 d.
2. Šio įstatymo 6, 12 straipsniai, 15 straipsnio 1, 11 ir 12 dalys įsigalioja 2026 m. gegužės 21 d.
3. Šio įstatymo 4 ir 13 straipsniai įsigalioja 2026 m. rugpjūčio 1 d.
4. Šio įstatymo 14 straipsnis įsigalioja 2026 m. lapkričio 1 d.
>>> 5. Šio įstatymo 2, 7 ir 11 straipsniai veiklos vykdytojams, kurie ne vėliau kaip 2020 m. gruodžio 31 d. pagal atitinkamai 2013 m. birželio 26 d. Europos Parlamento ir Tarybos direktyvos 2013/34/ES dėl tam tikrų rūšių įmonių metinių finansinių ataskaitų, konsoliduotųjų finansinių ataskaitų ir susijusių pranešimų, kuria iš dalies keičiama Europos Parlamento ir Tarybos direktyva 2006/43/EB ir panaikinamos Tarybos direktyvos 78/660/EEB ir 83/349/EEB, 3 straipsnio 1 ar 2 dalį buvo įsisteigę kaip labai mažos ir mažosios įmonės ir atitiko 2013 m. birželio 26 d. Europos Parlamento ir Tarybos direktyvos 2013/34/ES 3 straipsnio 1 ir 2 dalyse nurodytus kriterijus, taikomi nuo 2026 m. birželio 30 d., išskyrus, kiek tai susiję su produktais, kuriems taikomas 2010 m. spalio 20 d. Europos Parlamento ir Tarybos reglamento (ES) Nr. 995/2010, kuriuo nustatomos veiklos vykdytojų, pateikiančių rinkai medieną ir medienos produktus, priedas.
6. Iki 2026 m. spalio 31 d. pradėtos atsakomybės už Lietuvos Respublikos administracinių nusižengimų kodekso 308^1 straipsnio 1 dalyje nustatytus pažeidimus taikymo procedūros, pažeidimų nagrinėjimo ir nuobaudų skyrimo procedūros baigiamos vadovaujantis iki 2026 m. spalio 31 d. galiojusiomis Administracinių nusižengimų kodekso teisinio reguliavimo nuostatomis.
7. Aplinkos apsaugos departamento prie Aplinkos ministerijos vadovas iki 2026 m. sausio 12 d. priima šį įstatymą įgyvendinančius teisės aktus.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
Respublikos Prezidentas Gitanas Nausėda

### xf3c7e71d607
Tool says: a time limit has passed.
Details: terminas 2020-12-31 ankstesnis už priėmimo datą 2025-12-23 | limit: 2020-12-31, adopted: 2025-12-23
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ADMINISTRACINIŲ NUSIŽENGIMŲ KODEKSO 12, 29, 243^1, 251, 304^2, 308^1, 310, 589 STRAIPSNIŲ IR PRIEDO PAKEITIMO, KODEKSO PAPILDYMO 243^2, 270^2 STRAIPSNIAIS IR 243^1 STRAIPSNIO PRIP

---

## Lietuvos Respublikos 2014 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo ĮSTATYMAS
Citing article, whole:
11 straipsnis. Valstybinių aukštųjų mokyklų ir valstybinių profesinio mokymo įstaigų skolinimosi limitai
>>> ¶1 2014 metais valstybinės aukštosios mokyklos ir valstybinės profesinio mokymo įstaigos gali pasirašyti paskolų sutartis ir kitus įsipareigojamuosius skolos dokumentus, suteikiančius teisę skolintis ne daugiau kaip 70 000 tūkst. litų, kurie būtų skirti valstybinių aukštųjų mokyklų ir valstybinių profesinio mokymo įstaigų bendrabučių atnaujinimui pagal patvirtintas programas ir kitoms reikmėms finansuoti. 2014 metais valstybinių aukštųjų mokyklų ir valstybinių profesinio mokymo įstaigų pasiskolintų (išimtų) lėšų pagal 2014 ir ankstesniais metais pasirašytas paskolų sutartis ir kitus įsipareigojamuosius skolos dokumentus limitas – 50 000 tūkst. litų. Švietimo ir mokslo ministerija paskirsto šiame straipsnyje nurodytus skolinimosi limitus valstybinėms aukštosioms mokykloms ir valstybinėms profesinio mokymo įstaigoms jos nustatyta tvarka. Valstybinės aukštosios mokyklos ir valstybinės profesinio mokymo įstaigos už prisiimtus skolinius įsipareigojimus atsiskaito Švietimo ir mokslo ministerijai jos nustatyta tvarka.

### 38224a8b0393
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos 2014 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo ĮSTATYMAS

---

## Lietuvos Respublikos etninės kultūros valstybinės globos pagrindų įstatymas
Citing article, whole:
6 straipsnis. Etninės kultūros vertybių kaupimas, apsauga, tyrimas ir šios veiklos koordinavimas
1. Etninės kultūros valstybinę globą laiduojančios institucijos pagal kompetenciją plėtoja etninės kultūros vertybes kaupiančių, saugančių bei tyrinėjančių institucijų sistemą, pagrįstą tarpusavio veiklos koordinavimu ir bendra informacine sistema.
>>> 2. Kultūros, Švietimo ir mokslo ministerijos užtikrina, kad etninės kultūros archyvinės medžiagos saugojimo institucijose būtų sudarytos archyvinės apsaugos reikalavimus atitinkančios sąlygos ir įdiegtos kompiuterių sistemos.
3. Etninės kultūros vertybes kaupia, saugo ir tiria:
1) archyvai, saugyklos, muziejai ir bibliotekos;
2) mokslo ir studijų institucijos;
3) visuomeninės organizacijos.
4. Neteko galios nuo 2004-11-25
5. Mokslo ir studijų institucijos rengia specialistus darbui etninės kultūros kaupimo, apsaugos ir tyrimo institucijose, atlieka etninės kultūros paveldo ir gyvosios tradicijos procesų tyrimus.

### 1a90f786ed5d
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos etninės kultūros valstybinės globos pagrindų įstatymas

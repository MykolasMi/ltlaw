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

## Lietuvos Respublikos akcinių bendrovių "Būtingės nafta", "Mažeikių nafta" ir "Naftotiekis" reorganizavimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
3 straipsnis. Investavimo tvarka ir būdai
1. Vyriausybės teikimu Seimo sprendimu pripažintam strateginiam investuotojui bei jo teisių ir pareigų pagal atitinkamas sutartis perėmėjui – Seimo patvirtintam investuot […]
1) didinant po reorganizavimo tęsiančios veiklą akcinės bendrovės „Mažeikių nafta“ įstatinį kapitalą įsigyti naujai išleidžiamų akcijų, kurių bendra nominali vertė nevirš […]
2) kai jis pareikalauja bet kuriuo metu per 5 metus po to, kai jis įsigis šio straipsnio 1 dalies 1 punkte nurodytų akcijų, didinant akcinės bendrovės „Mažeikių nafta“ įs […]
3) kai strateginis investuotojas įsigis šio straipsnio 1 dalies 2 punkte nurodytų akcijų, pirkti iš valstybės jai nuosavybės teise priklausančių akcijų, kurių bendra nomi […]
2. Jeigu bet kuriuo metu iki tol, kol strateginis investuotojas įsigis akcijas pagal šio straipsnio 1 dalies 2 punktą, akcinės bendrovės „Mažeikių nafta“ įstatinis kapita […]
3. Strateginiam investuotojui įsigyjant akcijų pagal šio straipsnio 1 dalies 1 ir 2 punktus, akcinės bendrovės „Mažeikių nafta“ įstatinis kapitalas didinamas netaikant Va […]
*4. Po to, kai strateginis investuotojas įsigis akcijų pagal šio straipsnio 1 dalies 1 punktą, valstybės ir savivaldybių institucijos akcinei bendrovei „Mažeikių nafta“ i […]
5. Pranešimas apie pirmąjį akcinės bendrovės „Mažeikių nafta“ akcininkų susirinkimą, vyksiantį po to, kai strateginis investuotojas įsigis šio straipsnio 1 dalies 1 punkt […]
6. Strateginiam investuotojui įsigyjant akcijas pagal šio straipsnio nuostatas, taip pat akcinei bendrovei „Mažeikių nafta“ sudarant sutartis dėl kontrolės teisės įgijimo […]
7. Lietuvos Respublikos Vyriausybei suteikiama teisė sutartyse su strateginiu investuotoju ir akcine bendrove „Mažeikių nafta“ savarankiškai nustatyti metodą ir tvarką, p […]
8. Pranešimas apie pirmąjį akcinės bendrovės „Mažeikių nafta“ akcininkų susirinkimą, vyksiantį po to, kai Lietuvos Respublikos Vyriausybės ir strateginio investuotojo sudarytoje sutartyje nurodyta finansų institucija ir (ar) bet kuris kitas akcinės bendrovės „Mažeikių nafta“ finansinio patarėjo nurodytas asmuo, įskaitant žaliavinės naftos tiekėją pagal ilgalaikę žaliavinės naftos tiekimo sutartį (ir (ar) jo kontroliuojamas asmuo ar kitas žaliavinės naftos tiekėjo pasiūlytas asmuo, kurį nurodo akcinės bendrovės „Mažeikių nafta“ finansinis patarėjas), įsigis naujų išleidžiamų akcinės bendrovės „Mažeikių nafta“ akcijų, nurodytų šio straipsnio 2 dalyje, viešai skelbiamas ne vėliau kaip prieš 10 dienų iki susirinkimo dienos, o paskelbtas susirinkimo darbotvarkės projektas netikslinamas. Šiuo atveju netaikomos Akcinių bendrovių įstatymo 27 straipsnio 2 ir 3 dalių, 28 straipsnio 1 bei 4 dalių ir 30 straipsnio 2 ir 3 dalių nuostatos.
>>> *Pastaba. Pripažinti, kad Lietuvos Respublikos akcinių bendrovių “Būtingės nafta”, “Mažeikių nafta” ir “Naftotiekis” reorganizavimo įstatymo [[3 straipsnio 4 dalies]] nuostata, kad Lietuvos Respublikos Vyriausybė sutartyse su strateginiu investuotoju ir akcine bendrove “Mažeikių nafta” turi teisę valstybės vardu prisiimti esminius turtinius įsipareigojimus strateginiam investuotojui ir (ar) akcinei bendrovei “Mažeikių nafta”, prieštarauja Lietuvos Respublikos Konstitucijos 5 straipsnio 1 daliai ir 128 straipsnio 1 daliai.
Pripažinti, kad Lietuvos Respublikos akcinių bendrovių “Būtingės nafta”, “Mažeikių nafta” ir “Naftotiekis” reorganizavimo įstatymo 3 straipsnio 4 dalies nuostata, kad Lietuvos Respublikos Vyriausybė sutartyse su strateginiu investuotoju ir akcine bendrove “Mažeikių nafta” turi teisę valstybės vardu prisiimti esminius turtinius įsipareigojimus strateginiam investuotojui ir (ar) akcinei bendrovei “Mažeikių nafta”, tarp jų ir įsipareigojimus atlyginti nuostolius, ta apimtimi, kuria nustatyta Lietuvos Respublikos Vyriausybės teisė prisiimti įsipareigojimus atlyginti ir tuos nuostolius, kurie susidaro dėl strateginio investuotojo ir (ar) akcinės bendrovės “Mažeikių nafta” kaltės, prieštarauja Lietuvos Respublikos Konstitucijos 46 straipsnio 3 daliai ir Lietuvos Respublikos Konstitucijoje įtvirtintam teisinės valstybės principui.
Pripažinti, kad Lietuvos Respublikos akcinių bendrovių “Būtingės nafta”, “Mažeikių nafta” ir “Naftotiekis” reorganizavimo įstatymo 3 straipsnio 4 dalies nuostata, kad Lietuvos Respublikos Vyriausybė sutartyse su strateginiu investuotoju ir akcine bendrove “Mažeikių nafta” turi teisę valstybės vardu prisiimti esminius turtinius įsipareigojimus strateginiam investuotojui ir (ar) akcinei bendrovei “Mažeikių nafta”, tarp jų ir įsipareigojimus atlyginti nuostolius, ta apimtimi, kuria nustatyta Lietuvos Respublikos Vyriausybės teisė valstybės vardu prisiimti įsipareigojimus atlyginti nuostolius ir tuo atveju, kai jie susidaro priėmus įstatymus, kuriais įgyvendinamos Lietuvos Respublikos Konstitucijos normos ir (ar) saugomos Konstitucijoje įtvirtintos vertybės, prieštarauja Lietuvos Respublikos Konstitucijos 4 straipsniui ir Lietuvos Respublikos Konstitucijoje įtvirtintam teisinės valstybės principui.
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2000.10.18, Žin., 2000, Nr.88-2724 (2000.10.20)
*Pastaba. Pripažinti, kad Lietuvos Respublikos akcinių bendrovių „Būtingės nafta“, „Mažeikių nafta“ ir „Naftotiekis“ reorganizavimo įstatymo 3 straipsnio 4 dalies nuostat […]
Pripažinti, kad Lietuvos Respublikos akcinių bendrovių „Būtingės nafta“, „Mažeikių nafta“ ir „Naftotiekis“ reorganizavimo įstatymo 3 straipsnio 4 dalies nuostata „po to,  […]
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2003-03-17, Žin., 2003, Nr. 27-1098 (2003-03-19)
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2000.10.18, Žin., 2000, Nr.88-2724 (2000.10.20)
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2003-03-17, Žin., 2003, Nr. 27-1098 (2003-03-19)
**4 straipsnis. Reikalavimai akcijų paketų savininkams
*1. Valstybė turi pirmumo teisę įsigyti kitų akcininkų, kuriems nuosavybės teise priklauso ne mažiau kaip 1 procentas po reorganizavimo tęsiančios veiklą akcinės bendrovė […]
***2. Vyriausybės ir strateginio investuotojo sutartyse, kurių šalimi taip pat gali būti asmuo, įsigysiantis akcinės bendrovės „Mažeikių nafta“ akcijų pagal šio įstatymo  […]
*Pastaba. Pripažinti, kad Lietuvos Respublikos akcinių bendrovių “Būtingės nafta”, “Mažeikių nafta” ir “Naftotiekis” reorganizavimo įstatymo **4 straipsnio 2 dalies nuost […]
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2000.10.18, Žin., 2000, Nr. 88-2724 (2000.10.20)
**Pastaba. 2001 m. rugpjūčio 2 d. Įstatymas Nr. IX-480 4 straipsnio 1 dalį pripažino netekusia galios, buvusias 4 straipsnio 2 ir 3 dalis laiko atitinkamai 1 ir 2 dalimis […]
***Pastaba. Pripažinti, kad Lietuvos Respublikos akcinių bendrovių „Būtingės nafta“, „Mažeikių nafta“ ir „Naftotiekis“ reorganizavimo įstatymo 4 straipsnio 2 dalis (2002  […]
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2005-12-12, Žin., 2005, Nr. 146-5332 (2005-12-15)
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2000.10.18, Žin., 2000, Nr.88-2724 (2000.10.20)
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2005-12-12, Žin., 2005, Nr. 146-5332 (2005-12-15)

Cited place: in the same article, shown above.

### a6140494fb85
Tool says: the cited place does not exist in the same law.
Details: „3 straipsnio 4 dalies“ → Lietuvos Respublikos akcinių bendrovių "Būtingės nafta", "Mažeikių nafta" ir "Naftotiekis" reorganizavimo įsta 3 str. 4 d.
Reference: „3 straipsnio 4 dalies“ at 3 str. 8 d.
Adopted / register number of the citing law: Lietuvos Respublikos akcinių bendrovių "Būtingės nafta", "Mažeikių nafta" ir "Naftotiekis" reorganizavimo įstatymas

---

## Lietuvos Respublikos įstatymas dėl Europos Sąjungos duomenų akto įgyvendinimo
Citing article, whole:
27 straipsnis. Įstatymo įsigaliojimas ir įgyvendinimas
1. Šis įstatymas, išskyrus šio straipsnio 4 dalį, įsigalioja 2026 m. rugpjūčio 1 d.
2. 2027 m. sausio 1 d. netenka galios šio įstatymo 21 straipsnio 7 dalis.
3. 2027 m. lapkričio 1 d. įsigalioja tokia šio įstatymo 24 straipsnio redakcija:
„24 straipsnis. Sprendimo sertifikuoti subjektą galiojimo panaikinimas
1. Sprendimo sertifikuoti subjektą galiojimas panaikinamas šiais atvejais:
1) jeigu sprendimo sertifikuoti subjektą galiojimas yra sustabdytas ir ginčų sprendimo įstaiga iki šio įstatymo 22 straipsnio 4 dalyje nustatyto termino nepateikia kompetentingai institucijai atitikties Reglamento (ES) 2023/2854 10 straipsnio 5 dalyje nustatytoms sąlygoms patvirtinančių dokumentų ir (arba) kitos informacijos;
2) ginčų sprendimo įstaigos prašymu.
>>> 2. Kompetentinga institucija sprendimą panaikinti sprendimo sertifikuoti subjektą galiojimą priima šio straipsnio [[1 dalies 1 punkte]] nurodytu atveju ne vėliau kaip per 5 darbo dienas nuo sprendimo sertifikuoti subjektą galiojimo sustabdymo termino pabaigos ir ne vėliau kaip per 5 darbo dienas nuo šio straipsnio 1 dalies 2 punkte nurodyto prašymo gavimo dienos.
3. Ginčų sprendimo įstaiga, kurios atžvilgiu sprendimo sertifikuoti subjektą galiojimas panaikintas, privalo ne vėliau kaip per 10 darbo dienų nuo šio straipsnio 2 dalyje nurodyto sprendimo priėmimo dienos raštu informuoti pradėtų ir nebaigtų nagrinėti ginčų šalis apie sprendimo sertifikuoti subjektą galiojimo panaikinimą ir apie galimas kitas ginčo šalių teisių gynimo priemones.
4. Kompetentinga institucija apie šio straipsnio 2 dalyje nurodytą sprendimą ne vėliau kaip per 3 darbo dienas nuo jo priėmimo dienos raštu informuoja:
1) ginčų sprendimo įstaigą, kurios atžvilgiu sprendimo sertifikuoti subjektą galiojimas panaikintas;
2) Ekonomikos ir inovacijų ministeriją, kuri šią informaciją perduoda Europos Komisijai.“
4. Kompetentinga institucija iki 2026 m. liepos 31 d. priima šio įstatymo įgyvendinamuosius teisės aktus.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
Respublikos Prezidentas Gitanas Nausėda
Lietuvos Respublikos įstatymo „Dėl Europos Sąjungos Duomenų akto įgyvendinimo“
priedas
ĮGYVENDINAMI EUROPOS SĄJUNGOS TEISĖS AKTAI
2023 m. gruodžio 13 d. Europos Parlamento ir Tarybos reglamentas (ES) 2023/2854 dėl suderintų sąžiningos prieigos prie duomenų ir jų naudojimo taisyklių, kuriuo iš dalies keičiamas Reglamentas (ES) 2017/2394 ir Direktyva (ES) 2020/1828 (Duomenų aktas).
___________________

Cited place: in the same article, shown above.

### da681cd9700a
Tool says: the cited place does not exist in the same law.
Details: „1 dalies 1 punkte“ → Lietuvos Respublikos įstatymas dėl Europos Sąjungos duomenų akto įgyvendinimo 27 str. 1 d. 1 p.
Reference: „1 dalies 1 punkte“ at 27 str. 3 d.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl Europos Sąjungos duomenų akto įgyvendinimo

---

## Lietuvos Respublikos ne pelno organizacijų (įmonių) reorganizavimo įstatymas
Citing article, whole:
3 straipsnis. Baigiamosios nuostatos
1. Ne pelno organizacijos (įmonės), įsteigtos šio įstatymo 1 straipsnyje nurodytų Vyriausybės nutarimų nustatyta tvarka, privalo reorganizuotis ir įsiregistruoti per vienerius metus nuo šio įstatymo įsigaliojimo dienos. Per šį laiką nepersiregistravusios ne pelno organizacijos (įmonės) likviduojamos teismo sprendimu šia tvarka:
1) teismas, nusprendęs likviduoti ne pelno organizaciją (įmonę), skiria likvidatorių, nustato likvidavimo terminus, inventorizacijos ir turto perėmimo tvarką. Nuo likvidatoriaus paskyrimo dienos ne pelno organizacijos (įmonės) valdymo organai netenka įgaliojimų, jų funkcijas atlieka likvidatorius;
2) turtas, sumokėjus organizacijos (įmonės) skolas, grąžinamas steigėjams, nariams ar dalininkams (akcininkams) neviršijant jų įnašų (turimų akcijų). Likus nepaskirstyto turto ar lėšų, jis perduodamas kitai (kitoms) ne pelno organizacijai, įregistruotai Lietuvos Respublikoje, kurią nustato institucija, nutarusi likviduoti viešąją įstaigą;
>>> 3) likviduotos ne pelno organizacijos (įmonės) dokumentai saugomi Lietuvos Respublikos archyvų įstatymo nustatyta tvarka;
4) likviduojant ne pelno organizaciją (įmonę), jos darbuotojai atleidžiami Lietuvos Respublikos darbo sutarties įstatymo nustatyta tvarka;
5) apie ne pelno organizacijos (įmonės) likvidavimą viešai skelbiama du kartus ne mažesniu kaip vieno mėnesio intervalu arba kiekvienam kreditoriui pranešama raštu.
2. Pasiūlyti Vyriausybei panaikinti, pasibaigus šio įstatymo nustatytam ne pelno organizacijų (įmonių) reorganizavimo terminui, Vyriausybės 1992 m. gegužės 26 d. nutarimą Nr. 393 „Dėl ne pelno organizacijų (įmonių) įstatų pagrindinių nuostatų patvirtinimo“ (Žin., 1992, Nr. 21-628; 1995, Nr. 42-1035, Nr. 58-1454) ir Vyriausybės 1993 m. gegužės 24 d. nutarimą Nr. 354 „Dėl ne pelno organizacijų (įmonių) registravimo“ (Žin., 1993, Nr. 17-446; 1994, Nr. 78-1473).
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS ALGIRDAS BRAZAUSKAS
______________

### 7f1f8a12644f
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 1995-12-30: Lietuvos Respublikos archyvų įstatymas
Register: the cited law is not in force since 1995-12-30.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos archyvų įstatymas; būsena – negalioja; priimtas 1990-02-13; įsigaliojo 1990-09-01; nebegalioja nuo 1995-12-30 (https://e-tar.lt/portal/lt/legalAct/TAR.F079527298F9). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos ne pelno organizacijų (įmonių) reorganizavimo įstatymas

---

## Lietuvos Respublikos rinkimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo konstitucinis įstatymas
Citing article, whole:
4 straipsnis. Teisės aktų pripažinimas netekusiais galios
¶1 Įsigaliojus Lietuvos Respublikos rinkimų kodeksui, pripažįstami netekusiais galios šie įstatymai:
1) Lietuvos Respublikos Seimo rinkimų įstatymas Nr. I-2721 su visais pakeitimais ir papildymais;
2) Lietuvos Respublikos Prezidento rinkimų įstatymas Nr. I-28 su visais pakeitimais ir papildymais;
>>> 3) Lietuvos Respublikos rinkimų į Europos Parlamentą įstatymas Nr. IX-1837 su visais pakeitimais ir papildymais;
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

### b98b4ddaf669
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2022-09-01: Lietuvos Respublikos rinkimų į Europos Parlamentą įstatymas
Register: the cited law is not in force since 2022-09-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos rinkimų į Europos Parlamentą įstatymas; būsena – negalioja; priimtas 2003-11-20; įsigaliojo 2003-12-10; nebegalioja nuo 2022-09-01 (https://e-tar.lt/portal/lt/legalAct/TAR.FE3C428580B8). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos rinkimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo konstitucinis įstatymas

---

## Lietuvos Respublikos pareigūnų ir karių valstybinių pensijų įstatymas
Citing article, long: the part in question whole, the rest shortened:
16 straipsnis. Įstatymo įsigaliojimas ir taikymas
1. Asmenims, nestojusiems tarnauti arba nepriimtiems į Lietuvos Respublikos vidaus reikalų, vidaus tarnybos, valstybės saugumo, krašto apsaugos, prokuratūros sistemų, Spe […]
2. Pareigūnų ir karių valstybinės našlių ir našlaičių pensijos pagal šį įstatymą skiriamos tik už asmenis, mirusius po 1995 m. sausio 1 d.
3. Asmenims, priimtiems tarnauti Lietuvos Respublikos vidaus reikalų, vidaus tarnybos, valstybės saugumo, krašto apsaugos, prokuratūros sistemose, Specialiųjų tyrimų tarn […]
1) faktinis tarnybos kitų valstybių ginkluotosiose pajėgose, pasienio tarnyboje, vidaus reikalų ir kitose tarnybose (išskyrus tarnybą naikintojų būriuose ir batalionuose) […]
2) darbo policijoje (milicijoje), Valstybės sienos apsaugos tarnyboje, vidaus tarnybos, valstybės saugumo, krašto apsaugos ir prokuratūros sistemose laikas Darbo sutartie […]
3) darbo laikas, išdirbtas profesionaliosios priešgaisrinės apsaugos padalinių vadovais, gaisrininkais, gaisrininkais vairuotojais Darbo sutarties įstatymo pagrindais, je […]
4) tarnybos Lietuvos Respublikos vadovybės apsaugos tarnyboje ir Lietuvos Respublikos Aukščiausiosios Tarybos Apsaugos skyriuje laikas;
5) tarnybos Lietuvos Respublikos valstybės institucijose ar įstaigose, kuriose tarnyba organizuota statutiniais pagrindais, laikas, nenurodytas šios dalies 2 ir 3 punktuo […]
6) viena tarnybos ar darbo diena Lietuvos Respublikos krašto apsaugos departamento struktūriniuose padaliniuose nuo 1990 m. balandžio 25 d. iki 1991 m. rugpjūčio 23 d., V […]
7) asmenims, pradėjusiems tarnauti ar dirbti Lietuvos Respublikos krašto apsaugos sistemoje, ir asmenims, pradėjusiems tarnauti ar dirbti Lietuvos Respublikos Aukščiausio […]
8) mokymosi aukštosiose, specialiosiose vidurinėse, aukštesniosiose Lietuvos Respublikos policijos (vidaus reikalų), saugumo ir karo bei analogiškose kitų užsienio valsty […]
TAR pastaba. 3 dalies nuostatos taikomos pareigūnų ir karių valstybinės pensijos gavėjams, kuriems paskirtos pareigūnų ir karių valstybinės pensijos, tačiau tarnybos Liet […]
>>> 4. Į Valstybės saugumo departamento sistemos pareigūnų, paskirtų į pareigas iki 2012 m. gruodžio 31 d., tarnybos laiką pensijai skirti įskaitomi laikotarpiai, iki Lietuvos Respublikos žvalgybos įstatymo pakeitimo įstatymo įsigaliojimo įskaityti į Valstybės saugumo departamento sistemos pareigūnų tarnybos stažą pagal galiojusio Lietuvos Respublikos valstybės saugumo departamento įstatymo [[28 straipsnį]].
5. Apskaičiuojant pareigūnų ir karių valstybines pensijas už iki 1995 m. sausio 1 d. buvusius tarnybos metus, įskaitytus į tarnybos laiką pensijai skirti, šio įstatymo 7  […]
6. Neteko galios nuo 2015-01-01.
7. Pareigūnams ir kariams, kuriems iki 1995 m. sausio 1 d. buvo paskirta kurios nors rūšies pensija, išskyrus maitintojo netekimo, taikoma tokia paskirtosios pensijos per […]
1) apskaičiuojama socialinio draudimo pensija pagal Socialinio draudimo pensijų įstatymo nustatytą tvarką naujai skiriamoms pensijoms. Ši pensija apskaičiuojama perskaiči […]
2) apskaičiuojama pareigūnų ir karių valstybinė pensija pagal šį įstatymą (su šio įstatymo 15 straipsnyje nurodytu priedu);
3) jeigu šio straipsnio 7 dalies 1 ir 2 punktuose nurodytų pensijų suma didesnė už pareigūno ar kario valstybinę pensiją, gautą 1994 metų gruodžio mėnesį, arba didesnė ka […]
8. Maitintojo netekimo pensijos, paskirtos už asmenis, mirusius iki 1995 m. sausio 1 d., mokamos toliau ir indeksuojamos kartu ir tiek pat kaip valstybinė socialinio drau […]
9. Pareigūnų ir karių invalidumo pensijų gavėjai prilyginami asmenims, pripažintiems nedarbingais ar iš dalies darbingais. Jiems nuo 2005 m. liepos 1 d. iki nustatyto inv […]
1) I grupės invalidams – kaip netekusiems 75–100 procentų darbingumo;
2) II grupės invalidams – kaip netekusiems 60–70 procentų darbingumo;
3) III grupės invalidams – kaip netekusiems 45–55 procentų darbingumo.
10. Iki 2007 m. sausio 1 d. paskirtos mažesnės kaip 124,54 euro pareigūnų ir karių valstybinės pensijos už tarnybą (ištarnautus metus) arba netekto darbingumo (invalidumo […]
1) atleistiems iki 1991 m. liepos 1 d. – nuo 2007 m. sausio 1 d. 9 procentais;
2) atleistiems iki 1995 m. sausio 1 d. – nuo 2007 m. liepos 1 d. 10 procentų;
3) atleistiems iki 2007 m. sausio 1 d. – nuo 2008 m. sausio 1 d. 10 procentų.
11. Nuo 2007 m. sausio 1 d. skiriamos mažesnės kaip 124,54 euro pareigūnų ir karių valstybinės pensijos už tarnybą arba netekto darbingumo pensijos, išskyrus privalomosio […]
12. Muitinės pareigūnams, muitinės sistemoje dirbusiems muitinės mobiliosiose grupėse ar muitinės postuose arba atlikusiems kriminalinę žvalgybą ir (arba) ikiteisminį tyr […]
13. Į tarnybos laiką, nurodytą šio įstatymo 6 straipsnyje, taip pat įskaitomi šie laikotarpiai, buvę nuo 1995 m. sausio 1 d. iki 2003 m. gegužės 1 d.:
1) Lietuvos policijos akademijos ir aukštųjų mokyklų policijos fakultetų studentų bei Vidaus reikalų ministerijos aukštesniųjų policijos mokyklų klausytojų faktinis tarny […]
2) tarnybos laikas policijos rezerve, kai asmenys saugojo viešąją tvarką arba vykdė kitas pareigas, susijusias su viešosios tvarkos užtikrinimu ir palaikymu.
14. Vyriausybinių ryšių centro prie Krašto apsaugos ministerijos civiliams statutiniams valstybės tarnautojams, teisę į pareigūnų ir karių valstybinę pensiją įgijusiems i […]
15. Vidaus tarnybos pareigūnams, tarnaujantiems muitinės sistemoje, išskyrus nurodytus šio įstatymo 1 straipsnio 1 dalies 7 punkte, pareigūnų ir karių valstybinės pensijo […]
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2013-02-22, Žin., 2013, Nr. 22-1068 (2013-02-28)

### f87e2717a56b
Tool says: a law that is no longer in force is cited.
Details: „28 straipsnį“ → Lietuvos Respublikos valstybės saugumo departamento įstatymas valstybės saugumo departamento įstatymo
Reference: „28 straipsnį“ at 16 str. 4 d.
Register: the cited law is not in force since 2013-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos valstybės saugumo departamento įstatymas; būsena – negalioja; priimtas 1994-01-20; įsigaliojo 1994-02-09; nebegalioja nuo 2013-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.48CA7D6FA983). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos pareigūnų ir karių valstybinių pensijų įstatymas

---

## Dėl amnestijos
Citing article, whole:
4 straipsnis.
¶1 Sumažinti neatliktąją bausmės dalį 1/3, bet ne daugiau kaip 2 metais, asmenims, nuteistiems laisvės atėmimu iki septynerių metų įskaitytinai, ir ne daugiau kaip 1,5 metų asmenims, nuteistiems laisvės atėmimu nuo septynerių metų iki penkiolikos metų įskaitytinai.
¶2 Asmenims, atliekantiems laisvės atėmimo bausmę:
>>> 1) už piktnaudžiavimą oficialiais įgaliojimais (Baudžiamojo kodekso 74^2 straipsnis); susisiekimo kelių ir transporto priemonių sugadinimą (Baudžiamojo kodekso 85 straipsnis); tyčinį nužudymą (Baudžiamojo kodekso 104 straipsnis); motinos tyčinį nužudymą savo naujagimio (Baudžiamojo kodekso 106 straipsnis); tyčinį sunkų kūno sužalojimą (Baudžiamojo kodekso 111 straipsnis); išžaginimą (Baudžiamojo kodekso 118 straipsnio 1 ir 2 dalys); chuliganizmą (Baudžiamojo kodekso 225 straipsnio 2 ir 3 dalys); neteisėtą narkotinių priemonių gaminimą, įsigijimą, gabenimą, siuntimą arba realizavimą (Baudžiamojo kodekso 232^1 straipsnio 2, 3 ir 4 dalys); narkotinių priemonių grobimą (Baudžiamojo kodekso 232^2 straipsnis); neteisėtą šaunamojo ginklo, šaudmenų ir sprogstamųjų medžiagų nešiojimą, laikymą, įsigijimą, gaminimą ir realizavimą (Baudžiamojo kodekso 234 straipsnio 2 dalis); transporto priemones vairuojančių asmenų pažeidimą eismo saugumo ar transporto priemonių eksploatavimo taisyklių (Baudžiamojo kodekso [[246 straipsnio 4 ir 5 dalys]]); vagystę (Baudžiamojo kodekso [[271 straipsnio 2, 3 ir 4 dalys]]); plėšimą (Baudžiamojo kodekso [[272 straipsnio 1 ir 2 dalys]]); tarnybos įgaliojimų viršijimą (Baudžiamojo kodekso [[287 straipsnis]]); poveikį liudytojui, nukentėjusiajam, ekspertui, specialistui, revizoriui ar vertėjui (Baudžiamojo kodekso [[297 straipsnis]]); kišimąsi į kvotėjo, tardytojo, prokuroro, teisėjo ar teismo antstolio veiklą (Baudžiamojo kodekso [[298 straipsnio 3 dalis]]); kontrabandą (Baudžiamojo kodekso [[312 straipsnis]]); neteisėtas finansines operacijas (Baudžiamojo kodekso [[326 straipsnis]]); netikrų pinigų ar vertybinių popierių pagaminimą, laikymą arba paleidimą apyvarton (Baudžiamojo kodekso 327 straipsnis);
2) pažeidinėjantiems laisvės atėmimo režimą, –
¶3 šio straipsnio pirmojoje dalyje numatytas bausmės sumažinimas taikomas, jei taip nusprendžia amnestijos komisija.

### ad7cfd75488b
Tool says: the reference is older than the law that has this title today.
Details: „246 straipsnio 4 ir 5 dalys“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „246 straipsnio 4 ir 5 dalys“ at 4 str. 2 d. 1 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### f3d76c85c05d
Tool says: the reference is older than the law that has this title today.
Details: „271 straipsnio 2, 3 ir 4 dalys“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „271 straipsnio 2, 3 ir 4 dalys“ at 4 str. 2 d. 1 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### 2a41f3c6bc69
Tool says: the reference is older than the law that has this title today.
Details: „272 straipsnio 1 ir 2 dalys“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „272 straipsnio 1 ir 2 dalys“ at 4 str. 2 d. 1 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### 4593ba488f27
Tool says: the reference is older than the law that has this title today.
Details: „287 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „287 straipsnis“ at 4 str. 2 d. 1 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### 885b7a1b78b3
Tool says: the reference is older than the law that has this title today.
Details: „297 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „297 straipsnis“ at 4 str. 2 d. 1 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### 24f77f95a098
Tool says: the reference is older than the law that has this title today.
Details: „298 straipsnio 3 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „298 straipsnio 3 dalis“ at 4 str. 2 d. 1 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### cf7847b7fd1b
Tool says: the reference is older than the law that has this title today.
Details: „312 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „312 straipsnis“ at 4 str. 2 d. 1 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### 7952bb214bc0
Tool says: the reference is older than the law that has this title today.
Details: „326 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „326 straipsnis“ at 4 str. 2 d. 1 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

---

## Lietuvos Respublikos augalų veislių apsaugos įstatymas
Citing article, whole:
43 straipsnis. Įstatymų pripažinimas netekusiais galios
¶1 Nuo 2002 m. balandžio 1 d. pripažįstami netekusiais galios:
>>> 1) Lietuvos Respublikos augalų veislių apsaugos ir sėklininkystės įstatymas (Žin., 1996, Nr. 101-2301);
2) Lietuvos Respublikos augalų veislių apsaugos ir sėklininkystės įstatymo 3, 6, 17, 18, 19, 20, 24, 25 ir 27 straipsnių pakeitimo įstatymas (Žin., 1997, Nr. 59-1364);
3) Lietuvos Respublikos augalų veislių apsaugos ir sėklininkystės įstatymo 23 straipsnio pakeitimo įstatymas (Žin., 2001, Nr. 39-1349).
¶2 Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
¶3 RESPUBLIKOS PREZIDENTAS VALDAS ADAMKUS
¶4 Lietuvos Respublikos augalų veislių
¶5 apsaugos įstatymo priedas
¶6 ĮGYVENDINAMI EUROPOS SĄJUNGOS TEISĖS AKTAI
¶7 2004 m. balandžio 29 d. Europos Parlamento ir Tarybos direktyva 2004/48/EB dėl intelektinės nuosavybės teisių gynimo (OL 2004 m. specialusis leidimas, 17 skyrius, 2 tomas, p. 32).
¶8 Papildyta priedu:
¶9 Pakeitimai:
1.
¶10 Lietuvos Respublikos Seimas, Įstatymas
¶11 Lietuvos Respublikos augalų veislių apsaugos įstatymo 1, 2, 4, 5, 18, 19, 24, 26, 29, 37 straipsnių, dešimtojo skirsnio pakeitimo ir papildymo ir Įstatymo papildymo priedu įstatymas
2.
¶12 Lietuvos Respublikos Seimas, Įstatymas
¶13 Lietuvos Respublikos augalų veislių apsaugos įstatymo 2 ir 9 straipsnių pakeitimo įstatymas
3.
¶14 Lietuvos Respublikos Seimas, Įstatymas
¶15 Lietuvos Respublikos augalų veislių apsaugos įstatymo 1 ir 2 straipsnių pakeitimo įstatymas
4.
¶16 Lietuvos Respublikos Seimas, Įstatymas
¶17 Lietuvos Respublikos augalų veislių apsaugos įstatymo Nr. IX-618 2, 9, 10, 11, 12, 13, 14, 16, 17, 19, 22, 23, 24, 26, 28, 32, 38, 41 straipsnių pakeitimo ir 25, 35, 41-7 straipsnių pripažinimo netekusiais galios įstatymas

### 2316714e8a1f
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2002-04-01: Lietuvos Respublikos augalų veislių apsaugos ir sėklininkystės įstatymas
Register: the cited law is not in force since 2002-04-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos augalų veislių apsaugos ir sėklininkystės įstatymas; būsena – negalioja; priimtas 1996-09-17; įsigaliojo 1997-01-01; nebegalioja nuo 2002-04-01 (https://e-tar.lt/portal/lt/legalAct/TAR.B37E7E16ECAA). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos augalų veislių apsaugos įstatymas

---

## Lietuvos Respublikos privalomojo turto ir verslo vertinimo įstatymas
Citing article, whole:
2 straipsnis. Pagrindinės šio įstatymo sąvokos
1. Europos vertinimo standartai – Europos vertintojų asociacijos grupės parengti ir patvirtinti dokumentai, kuriuose nustatomi turto arba verslo vertinimo metodiniai reikalavimai.
2. Lietuvos Respublikos turto ir verslo vertintojų rūmai (toliau – Vertintojų rūmai) – pagal Lietuvos Respublikos turto ir verslo vertintojų rūmų įstatymą įsteigtas viešasis juridinis asmuo, vienijantis vertintojo kvalifikaciją turinčius turto ir verslo vertintojus ir įgyvendinantis jų profesinę savivaldą.
3. Privalomasis turto arba verslo vertinimas (toliau – vertinimas) – turto arba verslo vertės nustatymas, atsižvelgiant į individualias turto arba verslo savybes, atliekamas teisės aktų, kuriuose reikalaujama atlikti tokį vertės nustatymą, nurodytais atvejais, siekiant užtikrinti viešuosius ir (arba) privačius interesus.
4. Privalomojo turto arba verslo vertinimo ataskaitos naudotojas (toliau – naudotojas) – subjektas, priimantis sprendimą privalomojo turto arba verslo vertinimo ataskaitos pagrindu.
5. Privalomojo turto arba verslo vertinimo užsakovas (toliau – vertinimo užsakovas) – subjektas, sudaręs privalomojo turto arba verslo vertinimo sutartį su turto arba verslo vertintoju.
6. Tarptautiniai vertinimo standartai – Tarptautinės vertinimo standartų tarybos parengti ir patvirtinti dokumentai, kuriuose nustatomi turto arba verslo vertinimo metodiniai reikalavimai.
7. Turtas – materialiosios, nematerialiosios ir finansinės vertybės.
8. Turto arba verslo vertė (toliau – vertė) – pinigų suma išreiškiamas privalomojo turto arba verslo vertinimo rezultatas, nustatytas atsižvelgiant į privalomojo turto arba verslo vertinimo tikslą atitinkantį turto arba verslo vertės pagrindą ir turto arba verslo vertinimo požiūrį ir metodą, kaip jie suprantami Tarptautiniuose vertinimo standartuose arba Europos vertinimo standartuose.
9. Turto arba verslo vertintojas (toliau – vertintojas) – fizinis asmuo, turintis kvalifikaciją atlikti privalomąjį turto arba verslo vertinimą, arba juridinis asmuo, kuris atlieka turto arba verslo vertinimą ir kurio darbuotojas arba, kai pagal atitinkamos teisinės formos juridinius asmenis reglamentuojančius teisės aktus juridinis asmuo neprivalo turėti darbuotojų, dalyvis yra turintis kvalifikaciją atlikti turto arba verslo vertinimą fizinis asmuo.
10. Verslas – fizinio asmens, juridinio asmens ar kitos organizacijos arba jų filialo (-ų) veikla, kuria siekiama gauti pajamų ir pelno naudojant ekonominius išteklius.
>>> 11. Viešojo sektoriaus turtas – turtas arba verslas, kurio privalomojo turto arba verslo vertinimo užsakovė ir (arba) turto nuosavybės (patikėjimo) teisių valdytoja ir (arba) privalomojo turto arba verslo vertinimo ataskaitos naudotoja yra valstybės ar savivaldybės įmonė, valstybės valdoma įmonė, savivaldybės valdoma įmonė, įstaiga ar organizacija ir (arba) viešojo sektoriaus subjektas, kaip jis apibrėžiamas Lietuvos Respublikos viešojo sektoriaus atskaitomybės įstatyme.
12. Kai šio įstatymo nuostatos taikomos vertinamam turtui arba verslui, vartojama sąvoka „vertinamas objektas“.
13. Kitos šiame įstatyme vartojamos sąvokos suprantamos taip, kaip jos apibrėžiamos Lietuvos Respublikos civiliniame kodekse, Lietuvos Respublikos viešojo administravimo įstatyme, Lietuvos Respublikos valstybės informacinių išteklių valdymo įstatyme, Lietuvos Respublikos nacionaliniam saugumui užtikrinti svarbių objektų apsaugos įstatyme, Lietuvos Respublikos nekilnojamojo turto kadastro įstatyme, Tarptautiniuose vertinimo standartuose, Europos vertinimo standartuose.
II SKYRIUS
VERTINIMO REGLAMENTAVIMAS

### 879c2f6a3dd5
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „organizacija ir viešojo sektoriaus subjektas“ apibrėžiama pagal  viešojo sektoriaus atskaitomybės įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta
A possible definition in the cited law: ['heading', '4 str.']
Every line of the cited law that uses the term in a defining sentence: 5. Išteklių fondų tvarkytojai, Lietuvos Respublikos investicijų įstatyme nurodytų fondų fondų arba finansinių priemonių, kai fondų fondas nesteigiamas, (toliau – fondų fondai) valdytojai, kurie nėra viešojo sektoriaus subjektai, tvarkydami išteklių fondo, fondų fondo apskaitą, turi tokias pačias pareigas pagal šį įstatymą kaip išteklių fondų tvarkytojai, fondų fondų valdytojai, kurie yra viešojo sektoriaus subjektai. Jeigu fondų fondų valdytojos yra tarptautinės finansų institucijos, fondų fondų valdytojų pareigas pagal šį įstatymą turi viešojo sektoriaus subjektai, iš kurių asignavimų perveda […] | 1^1. Atskaitingas viešojo sektoriaus subjektas – viešojo sektoriaus subjektas, kuris dalyvauja formuojant ministrui pavestos valdymo srities politiką ir (arba) ją įgyvendina arba kurio savininko teises ir pareigas įgyvendina kitas viešojo sektoriaus subjektas ir kuriam taikomi šiame įstatyme nustatyti atskaitomybės reikalavimai. | 3. Centralizuotos apskaitos įstaiga – viešojo sektoriaus subjektas, kuriam pavesta centralizuotai tvarkyti viešojo sektoriaus subjektų apskaitą ir rengti šiame įstatyme nustatytus ataskaitų rinkinius. | 4. Finansiniai metai – metinis ataskaitinis laikotarpis, kuriam sudaromas metinių ataskaitų rinkinys. Viešojo sektoriaus subjekto finansiniai metai sutampa su kalendoriniais metais. Viešojo sektoriaus subjekto, kuris pradeda veiklą, yra reorganizuojamas arba likviduojamas, finansiniai metai gali būti trumpesni už kalendorinius metus. | 5. Išlaidų sąmata – dokumentas, kuriame pagal ekonominę ir funkcinę klasifikacijas nurodomos tam tikrai viešojo sektoriaus subjekto funkcijai atlikti planuojamos išlaidos. | 7. Kontroliuojantysis viešojo sektoriaus subjektas – viešojo sektoriaus subjektas, kuriam pavaldūs ar atskaitingi kiti viešojo sektoriaus subjektai arba kuris daro kitiems viešojo arba privataus sektoriaus subjektams lemiamą poveikį. Savivaldybėse savivaldybės įstaigų kontroliuojančiuoju viešojo sektoriaus subjektu šio įstatymo taikymo tikslu laikoma savivaldybės administracija.
Adopted / register number of the citing law: Lietuvos Respublikos privalomojo turto ir verslo vertinimo įstatymas

---

## Lietuvos Respublikos įstatymas dėl amnestijos akto
Citing article, whole:
4 straipsnis. Nuteistieji, kuriems netaikoma amnestija
¶1 Šio įstatymo 1 straipsnyje, 3 straipsnio 1 dalyje ir 2 dalies 1, 2 punktuose numatytais atvejais amnestija netaikoma:
1) asmenims, nuteistiems už genocidą pagal Įstatymą „Dėl atsakomybės už Lietuvos gyventojų genocidą“;
2) asmenims, kuriems paskirta laisvės atėmimo iki gyvos galvos bausmė arba mirties bausmė pakeista laisvės atėmimu iki gyvos galvos;
3) asmenims, už tyčinius nusikaltimus nuteistiems laisvės atėmimu daugiau nei 15 metų;
4) asmenims, padariusiems kelis nusikaltimus, jeigu bent dėl vieno iš tų nusikaltimų šis įstatymas amnestijos nenumato;
>>> 5) asmenims, nuteistiems už itin pavojingus valstybinius nusikaltimus (Baudžiamojo kodekso 62–71 straipsniai); banditizmą (Baudžiamojo kodekso 75 straipsnis); masines riaušes (Baudžiamojo kodekso 78 straipsnis); neteisėto užsieniečių gabenimo per Lietuvos Respublikos valstybės sieną arba neteisėtai valstybės sieną perėjusių užsieniečių slėpimo ar gabenimo Lietuvos Respublikoje organizavimą (Baudžiamojo kodekso 82^1 straipsnio 3 dalis); tyčinį nužudymą sunkinančiomis aplinkybėmis (Baudžiamojo kodekso 105 straipsnis); išžaginimą (Baudžiamojo kodekso 118 straipsnio 4 dalis); įkaitų paėmimą (Baudžiamojo kodekso 131^1 straipsnio 2 dalis); prekybą žmonėmis (Baudžiamojo kodekso 131^3 straipsnio 2 dalis); kėsinimąsi į policininko ar policijos rėmėjo gyvybę (Baudžiamojo kodekso 203^1 straipsnis); nusikalstamą susivienijimą (Baudžiamojo kodekso 227^1 straipsnio 2 dalis); teroro aktą (Baudžiamojo kodekso 227^3 straipsnio 3 dalis); neteisėtą psichotropinių ar narkotinių medžiagų gaminimą, įsigijimą, laikymą, gabenimą, siuntimą, pardavimą ar kitokį platinimą (Baudžiamojo kodekso 232^1 straipsnio 4 ir 5 dalys); psichotropinių ar narkotinių medžiagų grobimą (Baudžiamojo kodekso [[232^2 straipsnio 3 dalis]]); radioaktyviųjų medžiagų grobimą (Baudžiamojo kodekso [[234^2 straipsnis]]); nusikalstamų grupių ginklavimą (Baudžiamojo kodekso [[234^4 straipsnis]]); orlaivio nuvarymą (Baudžiamojo kodekso [[249^2 straipsnio 2 ir 3 dalys]]); plėšimą (Baudžiamojo kodekso [[272 straipsnio 3 dalis]]); turto prievartavimą (Baudžiamojo kodekso [[273 straipsnio 3 dalis]]); sukčiavimą (Baudžiamojo kodekso [[274 straipsnio 3 dalis]]); kyšio priėmimą (Baudžiamojo kodekso [[282 straipsnio 2 dalis]]); kontrabandą (Baudžiamojo kodekso 312 straipsnio 3 dalis); karo nusikaltimus (Baudžiamojo kodekso 333–339 straipsniai);
6) asmenims, nuteistiems už nusikaltimus, padarytus laisvės atėmimo vietose.

### 3c015e6420f1
Tool says: the reference is older than the law that has this title today.
Details: „232^2 straipsnio 3 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „232^2 straipsnio 3 dalis“ at 4 str. 1 d. 5 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### 7e3c5a35f3df
Tool says: the reference is older than the law that has this title today.
Details: „234^2 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „234^2 straipsnis“ at 4 str. 1 d. 5 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### 3816f40420aa
Tool says: the reference is older than the law that has this title today.
Details: „234^4 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „234^4 straipsnis“ at 4 str. 1 d. 5 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### bad50b295764
Tool says: the reference is older than the law that has this title today.
Details: „249^2 straipsnio 2 ir 3 dalys“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „249^2 straipsnio 2 ir 3 dalys“ at 4 str. 1 d. 5 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### b23d8b0865ba
Tool says: the reference is older than the law that has this title today.
Details: „272 straipsnio 3 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „272 straipsnio 3 dalis“ at 4 str. 1 d. 5 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### 860889d45ff6
Tool says: the reference is older than the law that has this title today.
Details: „273 straipsnio 3 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „273 straipsnio 3 dalis“ at 4 str. 1 d. 5 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### a429c9c11b87
Tool says: the reference is older than the law that has this title today.
Details: „274 straipsnio 3 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „274 straipsnio 3 dalis“ at 4 str. 1 d. 5 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### 803c322c36e3
Tool says: the reference is older than the law that has this title today.
Details: „282 straipsnio 2 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „282 straipsnio 2 dalis“ at 4 str. 1 d. 5 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

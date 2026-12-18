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

## Lietuvos Respublikos dizaino įstatymas
Citing article, whole:
52 straipsnis. Įstatymo įsigaliojimas
1. Šis Įstatymas, išskyrus 51 straipsnį, įsigalioja nuo 2003 m. sausio 1 d.
2. Šio Įstatymo 3 straipsnio 2 dalies nuostatos įsigalios nuo to momento, kai įsigalios 3 straipsnio 2 dalyje nurodyta tarptautinė sutartis.
3. Įsigaliojus šiam Įstatymui, netenka galios:
>>> 1) Lietuvos Respublikos pramoninio dizaino įstatymas (Žin., 1995, Nr. 61-1531);
2) Lietuvos Respublikos pramoninio dizaino įstatymo 5 straipsnio pakeitimo įstatymas (Žin., 2000, Nr. 42-1196);
>>> 3) Lietuvos Respublikos pramoninio dizaino įstatymo papildymo 26^1 straipsniu įstatymas (Žin., 2000, Nr. 113-3613).
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS VALDAS ADAMKUS
Lietuvos Respublikos
dizaino įstatymo
priedas
ĮGYVENDINAMI EUROPOS SĄJUNGOS TEISĖS AKTAI
1. 1998 m. spalio 13 d. Europos Parlamento ir Tarybos direktyva dėl teisinės dizaino apsaugos 98/71/EB (OL 2004 m. specialusis leidimas, 13 skyrius, 21 tomas, p. 120).
2. 2001 m. gruodžio 12 d. Tarybos reglamentas dėl Bendrijos dizaino (EB) Nr. 6/2002 (OL 2004 m. specialusis leidimas, 13 skyrius, 27 tomas, p. 142).
3. 2004 m. balandžio 29 d. Europos Parlamento ir Tarybos direktyva 2004/48/EB dėl intelektinės nuosavybės teisių gynimo (OL 2004 m. specialusis leidimas, 17 skyrius, 2 tomas, p. 32).
Priedo pakeitimai:
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos dizaino įstatymo 1, 2, 5, 8, 9, 10, 16, 17, 21, 36, 37, 38, 39, 42, 46, 47 straipsnių ir įstatymo priedo pakeitimo bei papildymo ir įstatymo papildymo 51(1) straipsniu įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos dizaino įstatymo aštuntojo skirsnio pakeitimo bei papildymo ir Įstatymo priedo papildymo įstatymas
3.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos dizaino įstatymo 2, 3, 10, 16, 21, 31, 35, 44 straipsnių pakeitimo ir papildymo bei Įstatymo papildymo trečiuoju-1 skirsniu įstatymas
4.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos dizaino įstatymo 16, 17, 18, 20, 21, 24, 29, 31, 32, 33-4, 35, 40, 41 straipsnių pakeitimo ir papildymo įstatymas
5.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos dizaino įstatymo Nr. IX-1181 26 straipsnio pakeitimo ir 27 straipsnio pripažinimo netekusiu galios įstatymas
6.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos dizaino įstatymo Nr. IX-1181 2, 16, 51-1 straipsnių ir priedo pakeitimo įstatymas
7.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos dizaino įstatymo Nr. IX-1181 32 straipsnio pakeitimo įstatymas
8.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos dizaino įstatymo Nr. IX-1181 42 straipsnio pakeitimo įstatymas

### 96d47c4983e2
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2003-01-01: Lietuvos Respublikos pramoninio dizaino įstatymas
Register: the cited law is not in force since 2003-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos pramoninio dizaino įstatymas; būsena – negalioja; priimtas 1995-07-04; įsigaliojo 1995-09-01; nebegalioja nuo 2003-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.0BF57F35FC82). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos dizaino įstatymas

### 2fc32011fb4b
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2003-01-01: Lietuvos Respublikos pramoninio dizaino įstatymas
Register: the cited law is not in force since 2003-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos pramoninio dizaino įstatymas; būsena – negalioja; priimtas 1995-07-04; įsigaliojo 1995-09-01; nebegalioja nuo 2003-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.0BF57F35FC82). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos dizaino įstatymas

---

## Dėl amnestijos
Citing article, whole:
1 straipsnis.
¶1 Atleisti nuo neatliktosios bausmės dalies asmenis, nuteistus iki 1990 m. kovo 10 d. imtinai, išskyrus nuteistus už šiuos nusikaltimus:
>>> ¶2 banditizmą (Baudžiamojo kodekso [[75 straipsnis]]); masines riaušes (Baudžiamojo kodekso 78 straipsnis); susisiekimo kelių ir transporto priemonių sugadinimą (Baudžiamojo kodekso 85 straipsnis); tyčinį nužudymą (Baudžiamojo kodekso 104 straipsnis); tyčinį nužudymą sunkinančiomis aplinkybėmis (Baudžiamojo kodekso 105 straipsnis); tyčinį sunkų kūno sužalojimą (Baudžiamojo kodekso 111 straipsnio 2 dalis); išžaginimą (Baudžiamojo kodekso 118 straipsnio 3 ir 4 dalys); įkaitų paėmimą (Baudžiamojo kodekso 131^1 straipsnis); kėsinimąsi į policininko ar policijos rėmėjo gyvybę (Baudžiamojo kodekso 203^1 straipsnis); chuliganizmą (Baudžiamojo kodekso 225 straipsnio 3 dalis); neteisėtą narkotinių priemonių gaminimą, įsigijimą, laikymą, gabenimą, siuntimą arba realizavimą (Baudžiamojo kodekso 232^1 straipsnio 3 ir 4 dalys); narkotinių priemonių grobimą (Baudžiamojo kodekso [[232^2 straipsnio 2 ir 3 dalys]]); neteisėtą šaunamojo ginklo, šaudmenų ir sprogstamųjų medžiagų nešiojimą, laikymą, įsigijimą, gaminimą ir realizavimą (Baudžiamojo kodekso [[234 straipsnio 2 dalis]]); šaunamojo ginklo, šaudmenų ar sprogstamųjų medžiagų grobimą, plėšimą (Baudžiamojo kodekso [[234^1 straipsnis]]); orlaivio nuvarymą (Baudžiamojo kodekso [[249^2 straipsnis]]); plėšimą (Baudžiamojo kodekso [[272 straipsnis]]); turto prievartavimą (Baudžiamojo kodekso [[273 straipsnis]]); laisvės atėmimo įstaigų darbo dezorganizavimą (Baudžiamojo kodekso [[303 straipsnis]]).

### f859a6defe21
Tool says: the reference is older than the law that has this title today.
Details: „232^2 straipsnio 2 ir 3 dalys“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „232^2 straipsnio 2 ir 3 dalys“ at 1 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### 114390fe794c
Tool says: the reference is older than the law that has this title today.
Details: „234 straipsnio 2 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „234 straipsnio 2 dalis“ at 1 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### 1e8914c5764c
Tool says: the reference is older than the law that has this title today.
Details: „234^1 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „234^1 straipsnis“ at 1 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### 4260a3458501
Tool says: the reference is older than the law that has this title today.
Details: „249^2 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „249^2 straipsnis“ at 1 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### 346380e1db0c
Tool says: the reference is older than the law that has this title today.
Details: „272 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „272 straipsnis“ at 1 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### 155c73cffc7e
Tool says: the reference is older than the law that has this title today.
Details: „273 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „273 straipsnis“ at 1 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### 0db7e4bf4988
Tool says: the reference is older than the law that has this title today.
Details: „303 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „303 straipsnis“ at 1 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### 76b0f4d0a043
Tool says: the reference is older than the law that has this title today.
Details: „75 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „75 straipsnis“ at 1 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

---

## Lietuvos Respublikos pasipriešinimo 1940-1990 metų okupacijoms dalyvių teisinio statuso įstatymo įgyvendinimo įstatymas
Citing article, whole:
1 straipsnis. Pasiūlymai Vyriausybei
¶1 Lietuvos Respublikos Vyriausybė, atsižvelgdama į Lietuvos gyventojų genocido ir rezistencijos tyrimo centro rekomendacijas:
1) iki 1997 m. balandžio 1 d. parengia ir pateikia Seimui Karių savanorių ir laisvės kovų dalyvių teisinio statuso, Partizanų karinių laipsnių ir apdovanojimų pripažinimo tvarkos, Socialinės rūpybos ir valstybės paramos bei kompensacijų už žuvusiuosius skyrimo įstatymų projektus;
>>> 2) iki 1997 m. balandžio 1 d. parengia ir pateikia Seimui Ordinų, medalių ir kitų pasižymėjimo ženklų įstatymo pakeitimo bei Krašto apsaugos tarnybos įstatymo pakeitimo projektus;
3) iki 1997 m. liepos 1 d. parengia bei patvirtina Pasipriešinimo 1940–1990 metų okupacijoms dalyvių teisinio statuso įstatymo įgyvendinimo programą ir numato atitinkamas biudžeto lėšas.
¶2 Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
¶3 RESPUBLIKOS PREZIDENTAS ALGIRDAS BRAZAUSKAS
¶4 ______________

### c1f4c687fb65
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 1998-05-27: Lietuvos Respublikos krašto apsaugos tarnybos įstatymas
Register: the cited law is not in force since 1998-05-27.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos krašto apsaugos tarnybos įstatymas; būsena – negalioja; priimtas 1996-09-25; įsigaliojo 1996-10-18; nebegalioja nuo 1998-05-27 (https://e-tar.lt/portal/lt/legalAct/TAR.E5AEF6420B16). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos pasipriešinimo 1940-1990 metų okupacijoms dalyvių teisinio statuso įstatymo įgyvendinimo įstatymas

---

## Lietuvos Respublikos mokėjimo įstaigų įstatymas
Citing article, whole:
4 straipsnis. Mokėjimo įstaigos teikiamos mokėjimo paslaugos ir kita veikla
1. Mokėjimo įstaiga gali teikti tik priežiūros institucijos jai išduotoje licencijoje nurodytas mokėjimo paslaugas.
2. Be mokėjimo paslaugų teikimo, mokėjimo įstaiga turi teisę:
1) teikti glaudžiai su mokėjimo paslaugomis susijusias papildomas paslaugas, tokias kaip valiutos keitimas, lėšų saugojimo veikla, duomenų kaupimas ir tvarkymas;
2) valdyti mokėjimo sistemas, laikydamasi Mokėjimų įstatymo 9 straipsnyje nustatytų reikalavimų;
>>> 3) vykdyti kitą veiklą, kuri nėra mokėjimo paslaugų teikimo veikla, išskyrus šio įstatymo [[5 straipsnio 8 dalyje]] ir 7 straipsnio 8 dalyje nustatytus atvejus;
4) keisti valiutą (grynaisiais pinigais).
3. Mokėjimo įstaiga, teikdama vieną ar daugiau mokėjimo paslaugų, gali turėti mokėjimo sąskaitas, skirtas tik mokėjimo paslaugoms teikti. Visos lėšos, kurias mokėjimo įstaiga gauna iš mokėjimo paslaugų vartotojų mokėjimo paslaugoms teikti, nelaikomos indėliu ar kitomis grąžintinomis lėšomis ir elektroniniais pinigais.
4. Mokėjimo įstaiga gali suteikti su mokėjimo paslaugomis, nurodytomis Mokėjimų įstatymo 5 straipsnio 4 arba 5 punkte, susijusią paskolą tik jeigu laikomasi šių sąlygų:
1) lėšos skolinamos tik kaip papildoma priemonė mokėjimo operacijai įvykdyti;
2) mokėjimo operacijai įvykdyti paskolintos lėšos, teikiant mokėjimo paslaugas pagal šio įstatymo 11 straipsnį, turi būti grąžintos per ne ilgesnį kaip 12 mėnesių laikotarpį;
3) mokėjimo įstaiga negali skolinti mokėjimo operacijai vykdyti gautų ir laikomų lėšų;
4) mokėjimo įstaigos nuosavas kapitalas bet kuriuo metu atitinka šio įstatymo 16 straipsnyje nustatytus reikalavimus ir priežiūros institucijos teisės aktų nustatyta tvarka yra pakankamas.
5. Mokėjimo įstaiga negali priimti indėlių ar kitų grąžintinų lėšų iš neprofesionalių rinkos dalyvių ir leisti elektroninių pinigų.
6. Lietuvos Respublikos teismas, kitos įstatymų nustatytos institucijos ar pareigūnai, prieš priimdami sprendimus, kuriais apribojama mokėjimo įstaigos galimybė disponuoti jos sąskaitose esančiomis lėšomis ar kuriais kitaip apribojama mokėjimo įstaigos teisė teikti mokėjimo paslaugas mokėjimo paslaugų vartotojams, privalo gauti priežiūros institucijos išvadą dėl šių sprendimų įtakos mokėjimo įstaigos ir visos mokėjimo įstaigų sistemos stabilumui ir patikimumui. Šią išvadą priežiūros institucija pateikia per 5 darbo dienas nuo prašymo pateikti išvadą gavimo dienos.
II SKYRIUS
MOKĖJIMO ĮSTAIGŲ LICENCIJAVIMAS

### c04b15d6d993
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 4 str. 2 d. 3 p. siunčia į 5 str. 8 d., o 5 str. 8 d. ( mokėjimo įstaigų įstatymas) siunčia atgal į 4 str. 2 d. 3 p.
Reference: „5 straipsnio 8 dalyje“ at 4 str. 2 d. 3 p.
The other provision (5 str. 8 d.): Kai prašymą pateikęs juridinis asmuo ketina teikti Mokėjimų įstatymo 5 straipsnio 1–7 punktuose nurodytas mokėjimo paslaugas ir tuo pačiu metu ketina vykdyti ar vykdo kitą šio įstatymo 4 straipsnio 2 dalies 3 punkte nurodytą veiklą, priežiūros institucija turi teisę atsisakyti išduoti mokėjimo įstaigos licenciją, iki bus įsteigtas atskiras juridinis asmuo mokėjimo paslaugų teikimo veiklai vykdyti, jeigu prašymą pateikusio juridinio asmens ketinama vykdyti ar vykdoma kita negu mokėjimo paslaugų t
Adopted / register number of the citing law: Lietuvos Respublikos mokėjimo įstaigų įstatymas

---

## Lietuvos Respublikos pelno mokesčio lengvatų žemės ūkio įmonėms įstatymas
Citing article, whole:
1 straipsnis. Pelno mokesčio lengvatos
>>> ¶1 Atleisti nuo pelno mokesčio žemės ūkio produkciją gaminančių ir paslaugas žemės ūkiui teikiančių juridinių asmenų 1996 metais gautą pelną, apmokestintiną pagal Juridinių asmenų pelno mokesčio įstatymo [[8 straipsnyje]] nustatytą lengvatinį 10 procentų pelno mokesčio tarifą.
¶2 Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
¶3 RESPUBLIKOS PREZIDENTAS ALGIRDAS BRAZAUSKAS
¶4 ______________

### 5bc9ae8dd695
Tool says: a law that is no longer in force is cited.
Details: „8 straipsnyje“ → Lietuvos Respublikos juridinių asmenų pelno mokesčio įstatymas juridinių asmenų pelno mokesčio įstatymo
Reference: „8 straipsnyje“ at 1 str. 1 d.
Register: the cited law is not in force since 2003-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos juridinių asmenų pelno mokesčio įstatymas; būsena – negalioja; priimtas 1990-07-31; įsigaliojo 1991-01-01; nebegalioja nuo 2003-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.84CB75BE0C44). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos pelno mokesčio lengvatų žemės ūkio įmonėms įstatymas

---

## Lietuvos Respublikos atliekų tvarkymo įstatymas
Citing article, long: the part in question whole, the rest shortened:
2 straipsnis. Pagrindinės šio Įstatymo sąvokos
1. Aerobiškai skaidus plastikas – plastikas, turintis savo sudėtyje priedų, kuriems oksiduojantis jis skaidosi į mikrodaleles arba vyksta jo cheminis skilimas.
1^1. Alyva – mineralinė, pusiau sintetinė ar sintetinė tepimo arba pramoninė alyva, pavyzdžiui, vidaus degimo variklių ir pavarų dėžių alyva, tepimo alyva, turbinų, hidra […]
2. Alyvos atliekos – mineralinė, pusiau sintetinė ar sintetinė tepimo arba pramoninė alyva, nebetinkama naudoti pagal pirminę paskirtį, pavyzdžiui, naudota vidaus degimo  […]
3. Alyvos atliekų regeneravimas – perdirbimo būdas, kai valant alyvos atliekas gali būti gaminama bazinė alyva, visų pirma šalinant teršalus, oksidacijos produktus ir kit […]
4. Antrinės žaliavos – tiesiogiai perdirbti tinkamos atliekos ir perdirbti tinkamos iš atliekų gautos medžiagos.
5. Apmokestinamieji gaminiai – pagal Lietuvos Respublikos mokesčio už aplinkos teršimą įstatymą apmokestinami Mokesčio už aplinkos teršimą įstatymo 3 priede išvardyti gam […]
6. Atliekos – medžiaga ar daiktas, kurių turėtojas atsikrato, ketina ar privalo atsikratyti.
7. Atliekų apdorojimas – atliekų naudojimo ar šalinimo veikla, įskaitant jų paruošimą naudoti arba šalinti.
8. Atliekų darytojas – asmuo, dėl kurio veiklos susidaro atliekų (pirminis atliekų darytojas), arba asmuo, kuris atlieka pradinį atliekų apdirbimą, maišymą ar kitus veiks […]
8^1. Atliekų deginimo įrenginys – stacionarus arba mobilus techninis vienetas, įskaitant visą įrangą, kuris skirtas atliekoms termiškai apdoroti ir kurio pagaminta šiluma […]
9. Atliekų eksportuotojas – įmonė, kuri priima atliekas iš jų turėtojo, jas veža ir perduoda atliekų naudotojui į Europos Sąjungos valstybes nares ar Europos ekonominės e […]
10. Atliekų laikymas – naudoti skirtų nepavojingųjų atliekų laikymas iki apdorojimo ne ilgiau kaip trejus metus, naudoti skirtų pavojingųjų atliekų laikymas iki apdorojim […]
11. Atliekų naudojimas – veikla, kurios pagrindinis rezultatas yra atliekas sudarančių medžiagų naudojimas konkrečiai paskirčiai vietoj kitų medžiagų, arba veikla, kurios […]
11^1. Atliekų naudojimas medžiagoms gauti – atliekų naudojimo veikla, apimanti atliekų paruošimą pakartotinai naudoti, jų perdirbimą ir užpildymą atliekomis, išskyrus atl […]
11^2. Atliekų naudojimo įrenginys – stacionarus arba mobilus įrenginys ar įrenginių kompleksas, kuriame vykdomos atliekų naudojimo veiklos.
12. Atliekų perdirbimas – atliekų naudojimo veikla, kai atliekas sudarančios medžiagos perdirbamos į tos pačios ar kitos paskirties produktus ar medžiagas. Ši veikla apim […]
13. Atliekų rūšiavimas jų susidarymo vietoje – atliekų atskyrimas jų susidarymo vietoje atsižvelgiant į jų rūšį ir pobūdį, siekiant jas atskirai surinkti.
14. Atliekų surinkimas – atliekų paėmimas iš atliekų turėtojų, įskaitant rūšiuojamąjį atliekų surinkimą ir (ar) parengiamąjį laikymą iki atliekų surinkimo įrenginiuose, k […]
15. Atliekų susidarymo vieta – įrenginys ar teritorija, kurioje dėl ūkinės ar kitos veiklos susidaro atliekų.
16. Atliekų šalinimas – veikla, nepriskiriama prie atliekų naudojimo, net jei antrinis tokios veiklos rezultatas yra medžiagų ar energijos gavimas. Nebaigtinį atliekų šal […]
17. Atliekų turėtojas – atliekų darytojas arba asmuo, turintis atliekų.
18. Atliekų tvarkymas – atliekų surinkimas, vežimas, paruošimas naudoti, įskaitant pradinį apdorojimą, naudojimas ir šalinimas, šių veiklų organizavimas ir stebėsena, šal […]
19. Neteko galios nuo 2022-07-01.
20. Atliekų tvarkytojas – įmonė, kuri surenka ir (ar) veža, ir (ar) paruošia naudoti, įskaitant pradinį apdorojimą, ir (ar) naudoja, ir (ar) šalina atliekas, atlieka šių  […]
21. Atliekų vežėjas – įmonė, kuri priima atliekas iš jų turėtojo, jas veža ir perduoda atliekų naudotojui ar šalintojui.
22. Atliekų vežimas – atliekų paėmimas iš jų turėtojo, vežimas ir perdavimas atliekų naudotojui ar šalintojui.
22^1. Atskirai surenkamos atliekos – pagal rūšį ir pobūdį atskiriamos ir atskirai renkamos atliekos, įskaitant rūšiuojamuoju būdu renkamas atliekas.
23. Neteko galios nuo 2026-10-01
24. Neteko galios nuo 2026-10-01
24^1. Bendro atliekų deginimo įrenginio ir (ar) atliekų deginimo įrenginio valdytojas – juridinis asmuo, eksploatuojantis bendro atliekų deginimo įrenginį (ir) ar atliekų […]
24^2. Bendro atliekų deginimo įrenginys – stacionarus arba mobilus techninis vienetas, kurio pagrindinis tikslas yra energijos arba materialių produktų gamyba ir kuriam k […]
24^3. Biologinės atliekos – biologiškai skaidžios sodų ir parkų atliekos (pavyzdžiui, šakos, lapai, žolė), maisto ir virtuvės atliekos iš namų ūkių, biurų, restoranų, did […]
24^4. Biologiškai skaidus plastikas – plastikas, galintis fiziškai ir biologiškai suirti ir galiausiai suskilti į anglies dioksidą (CO2), biomasę ir vandenį ir atitinkant […]
25. Biologiškai skaidžios atliekos – bet kokios atliekos, kurios gali skaidytis ar būti suskaidytos aerobiniu ar anaerobiniu būdu.
26. Buitinės elektros ir elektroninės įrangos atliekos – buityje susidarančios, taip pat komerciniuose ir pramonės ūkio objektuose, institucijose ir kituose šaltiniuose s […]
26^1. Darnusis standartas – darnusis standartas, kaip apibrėžta 2012 m. spalio 25 d. Europos Parlamento ir Tarybos reglamento (ES) Nr. 1025/2012 dėl Europos standartizaci […]
26^2. Didelę rinkos galią turinti mažmeninės prekybos įmonė (toliau – mažmeninės prekybos įmonė) – kaip apibrėžta Lietuvos Respublikos mažmeninės prekybos įmonių nesąžini […]
27. Elektros ir elektroninė įranga – įranga, kuriai tinkamai funkcionuoti reikalingos elektros srovės arba elektromagnetiniai laukai, ir įranga, skirta kurti, perduoti ar […]
28. Elektros ir elektroninės įrangos atliekos – elektros arba elektroninė įranga pagal šio straipsnio 6 dalį laikoma atliekomis, įskaitant visas jos sudedamąsias dalis ir […]
28^1. Europos standartas – kaip apibrėžta 2012 m. spalio 25 d. Europos Parlamento ir Tarybos reglamento (ES) Nr. 1025/2012 dėl Europos standartizacijos, kuriuo iš dalies  […]
29. Gaminių atliekos – atliekos, kurios susidaro pasibaigus alyvos, elektros ir elektroninės įrangos, apmokestinamųjų gaminių, vienkartinių plastikinių gaminių (drėgnųjų  […]
30. Gaminių ir (ar) pakuočių atliekų sutvarkymą įrodantys dokumentai – Vyriausybės ar jos įgaliotos institucijos nustatyti dokumentai, patvirtinantys gaminių ir (ar) paku […]
31. Gaminių ir (ar) pakuočių atliekų sutvarkymas – gaminių ir (ar) pakuočių atliekų surinkimas ir perdirbimas arba gaminių ir (ar) pakuočių atliekų surinkimas ir naudojim […]
32. Gaminių ir (ar) pakuočių atliekų tvarkymo organizavimas – rašytinėmis sutartimis pagrįstas gaminių ir (ar) pakuočių atliekų surinkimo, vežimo, paruošimo naudoti ir pe […]
33. Gaminių atliekų tvarkymo organizavimo finansavimo sutartis – daugiašalė sutartis tarp savivaldybės (arba savivaldybės pavedimu – komunalinių atliekų tvarkymo sistemos […]
34. Gaminių platintojas – asmuo, įskaitant gamintoją ir (ar) importuotoją, tiekiantis Lietuvos Respublikos vidaus rinkai verslo tikslais alyvą, transporto priemones, elek […]
35. Gaminių naudojimas savo reikmėms – į Lietuvos Respublikos teritoriją įvežtų ar Lietuvos Respublikos teritorijoje pagamintų gaminių (elektros ir elektroninės įrangos,  […]
36. Gamintojas – teisės aktų nustatyta tvarka savo veiklą privalantis įregistruoti asmuo, kuris:
1) Lietuvos Respublikos teritorijoje gamina apmokestinamuosius gaminius ir (ar) pakuoja, net jeigu pakavimo operacijas sutartiniais pagrindais atlieka kitas asmuo, bet ko […]
2) Lietuvos Respublikos teritorijoje gamina ir tiekia Lietuvos Respublikos vidaus rinkai verslo tikslais alyvą, arba
3) Neteko galios nuo 2026-10-01
4) gamina arba užsako projektuoti ar pagaminti elektros ir elektroninę įrangą ir savo vardu ar paženklintą savo ženklu atlygintinai perleidžia kitam asmeniui, naudodamas  […]
5) Lietuvos Respublikos teritorijoje gamina ir tiekia Lietuvos Respublikos vidaus rinkai verslo tikslais transporto priemones, arba
6) yra įsisteigęs Lietuvos Respublikoje ir, nepaisant naudojamo pardavimo būdo, be kita ko, pagal nuotolines sutartis, kaip apibrėžta Lietuvos Respublikos civiliniame kod […]
36^1. Gamintojo ir importuotojo atsakomybės principas (toliau – gamintojo atsakomybės principas) – gamintojams ir importuotojams taikomas principas, pagal kurį gamintojai […]
36^2. Neteko galios nuo 2022-07-01.
37. Įmonė šiame Įstatyme apibrėžiama kaip fizinis asmuo, vykdantis individualią veiklą, juridinis asmuo, kita organizacija ar jų padaliniai.
38. Importuotojas – teisės aktų nustatyta tvarka savo veiklą privalantis įregistruoti asmuo, kuris:
1) iš kitos valstybės narės ar trečiosios šalies įveža apmokestinamuosius gaminius ir (ar) bet kokių gaminių ar produktų pripildytas pakuotes į Lietuvos Respublikos terit […]
2) iš kitos valstybės narės ar trečiosios šalies įveža ir tiekia Lietuvos Respublikos vidaus rinkai verslo tikslais alyvą, arba
3) Neteko galios nuo 2026-10-01
4) iš kitos valstybės narės ar trečiosios šalies įveža ir pirmą kartą tiekia Lietuvos Respublikos vidaus rinkai verslo tikslais elektros ir elektroninę įrangą, naudodamas […]
5) yra įsisteigęs valstybėje narėje ar trečiojoje šalyje ir kuris, naudodamas nuotolinio ryšio priemones, Lietuvos Respublikos buitinės ar ne buitinės elektros ir elektro […]
6) iš kitos valstybės narės ar trečiosios šalies įveža ir tiekia Lietuvos Respublikos vidaus rinkai verslo tikslais transporto priemones, arba
7) yra įsisteigęs Lietuvos Respublikoje ir, nepaisant naudojamo pardavimo būdo, be kita ko, pagal nuotolines sutartis, kaip apibrėžta Civiliniame kodekse, vykdydamas prof […]
8) yra įsisteigęs valstybėje narėje ar trečiojoje šalyje ir nuotolinio ryšio priemonėmis, be kita ko, pagal nuotolines sutartis, kaip apibrėžta Civiliniame kodekse, vykdy […]
9) iš lizingo (finansinės nuomos) paslaugas teikiančios finansų įstaigos lizingo (finansinės nuomos) būdu įsigyja į Lietuvos Respublikos teritoriją importuotus ir (ar) įv […]
38^1. Išankstinis sutikimas dėl atliekų naudojimo įrenginio (toliau – išankstinis sutikimas) – pagal Reglamento (ES) 2024/1157 14 straipsnį atliekų tvarkytojui iš anksto  […]
38^2. Komunalinėms atliekoms nepriskiriamos buityje susidarančios atliekos – fizinių asmenų kasdienėje buities veikloje (išskyrus jų vykdomą ūkinę komercinę veiklą, versl […]
39. Komunalinės atliekos – mišrios ir atskirai surinktos buitinės (buityje susidarančios) atliekos, įskaitant popieriaus ir kartono, stiklo, metalų, plastiko, biologines, […]
39^1. Komunalinių atliekų tvarkymo lėšų administravimas – Lietuvos Respublikos vietos savivaldos įstatyme nustatyta tvarka savivaldybės ar savivaldybės pavedimu Lietuvos  […]
40. Komunalinių atliekų tvarkymo paslauga – viešoji paslauga, apimanti komunalinių atliekų ir komunalinėms atliekoms nepriskiriamų buityje susidarančių atliekų surinkimą, […]
41. Komunalinių atliekų tvarkymo paslaugos teikimo administravimas – savivaldybės veikla nustatant komunalinių atliekų tvarkymo paslaugos teikimo taisykles, priimant kitu […]
42. Komunalinių atliekų tvarkymo regionas – teritorija, apimanti daugiau negu vienos savivaldybės teritoriją, kurioje savivaldybės bendradarbiauja siekdamos užtikrinti ef […]
43. Komunalinių atliekų tvarkymo sistema – organizacinių, techninių ir teisinių priemonių visuma, susijusi su savivaldybių funkcijų įgyvendinimu atliekų tvarkymo srityje.
43^1. Komunalinių atliekų tvarkymo sistemą papildanti atliekų surinkimo sistema (toliau − papildanti atliekų surinkimo sistema) − atliekoms, kurios susidarė naudojant gam […]
44. Komunalinių atliekų tvarkymo sistemos administratorius – vienos, kelių ar visų į komunalinių atliekų tvarkymo regioną įeinančių savivaldybių įsteigtas juridinis asmuo […]
45. Laikinasis atliekų laikymas – pavojingųjų atliekų laikymas ne ilgiau kaip šešis mėnesius, o nepavojingųjų atliekų – ne ilgiau kaip vienus metus šių atliekų susidarymo […]
46. Leidimas – taršos integruotos prevencijos ir kontrolės leidimas arba taršos leidimas, rengiami ir išduodami teisės aktų nustatyta tvarka.
46^1. Maisto atliekos – atliekomis virtęs maistas, apibrėžtas 2002 m. sausio 28 d. Europos Parlamento ir Tarybos reglamento (EB) Nr. 178/2002, nustatančio maistui skirtų  […]
47. Medicininės atliekos – žmonių sveikatos priežiūros, gyvūnų sveikatos priežiūros ir su jomis susijusių mokslinių tyrimų atliekos.
47^1. Mišriosios komunalinės atliekos – buityje susidarančios įvairios, sumaišytos atliekos, likusios po pirminio atliekų rūšiavimo, neatskirtos pagal rūšį ir pobūdį atli […]
47^2. Namų ūkis – atskirai gyvenantis vienas fizinis asmuo arba grupė viename būste gyvenančių fizinių asmenų, kurie dalijasi išlaidas ir bendrai apsirūpina gyventi būtin […]
47^3. Neigiamą rinkos vertę turinčios atliekos – atliekos, kurių tvarkymo sąnaudos didesnės už pajamas, gaunamas pardavus šias atliekas ir (ar) iš jų gautas medžiagas.
49. Neteko galios nuo 2018-12-22
48. Ne keliais judantys mechanizmai – energijos šaltinį turintys mechanizmai, kurie veikdami yra mobilūs arba tarp stacionarių gretimų darbo vietų juda tolydžiai ar pusia […]
49. Nepavojingosios atliekos – visokios atliekos, nepriskiriamos pavojingosioms atliekoms.
50. Pakartotinis naudojimas – veikla, kai prie atliekų nepriskiriami produktai ar jų sudedamosios dalys vėl naudojami tam pačiam tikslui, kuriam buvo sukurti.
51. Pakuočių atliekos – pakuotės ir pakuočių medžiagos, pagal atliekų apibrėžimą priskiriamos atliekoms, išskyrus pakuočių gamybos atliekas.
52. Neteko galios nuo 2025-10-07
53. Paruošimas naudoti pakartotinai – atliekų naudojimo veikla, kai atliekomis tapę produktai ar jų sudedamosios dalys tikrinami, valomi ar taisomi, siekiant, kad būtų ti […]
53^1. Pateikimas rinkai – vienkartinio plastikinio gaminio, žvejybos įrankio, kurio sudėtyje yra plastiko, ir (ar) iš aerobiškai skaidaus plastiko pagaminto gaminio kiekv […]
54. Pavojingosios atliekos – atliekos, kurios pasižymi viena ar keliomis pavojingomis savybėmis, nurodytomis 2014 m. gruodžio 18 d. Komisijos reglamento (ES) Nr. 1357/201 […]
54^1. Plastikas – medžiaga, kurią sudaro polimeras, kaip jis apibrėžtas 2006 m. gruodžio 18 d. Europos Parlamento ir Tarybos reglamento (EB) Nr. 1907/2006 dėl cheminių me […]
55. Pradinis apdorojimas – fizikiniai, terminiai, cheminiai ar biologiniai procesai, įskaitant rūšiavimą, kurių metu pakeičiamos atliekų savybės tam, kad sumažėtų jų tūri […]
56. Prekiautojas atliekomis – už atliekų pirkimą ir pardavimą atsakinga įmonė, įskaitant įmones, kurios atliekų neįsigyja fiziškai.
57. Prevencija – priemonės, kurių imamasi prieš produktui ar medžiagai tampant atliekomis ir kurios sumažina:
1) atliekų kiekį, įskaitant, kai produktas naudojamas pakartotinai ar pailginamas jo gyvavimo ciklas;
2) susidariusių atliekų neigiamą poveikį aplinkai ir žmonių sveikatai;
3) pavojingųjų medžiagų kiekį produktuose ir medžiagose.
58. Neigiamas poveikis – numatomas aplinkos ir visuomenės sveikatos pokytis, kurio poveikiui išvengti, sumažinti, kompensuoti ar jo padariniams likviduoti būtina numatyti […]
58^1. Regioninė kaina – trejų metų reguliavimo laikotarpiui savivaldybėms Valstybinės energetikos reguliavimo tarybos nustatoma komunalinių atliekų tvarkymo paslaugos kai […]
58^2. Regioninis atliekų tvarkymo centras – visų į komunalinių atliekų tvarkymo regioną įeinančių savivaldybių įsteigtas juridinis asmuo, valdantis regioninius komunalini […]
58^3. Regioniniai komunalinių atliekų tvarkymo įrenginiai – komunalinių atliekų tvarkymo regione naudojami komunalinių atliekų ir komunalinėms atliekoms nepriskiriamų bui […]
58^4. Reguliuojamoji kaina – valstybės reguliuojama regioninių atliekų tvarkymo centrų, bendro atliekų deginimo įrenginių, atliekų deginimo įrenginių valdytojų komunalini […]
58^5. Reguliuojamoji veikla – regioninių atliekų tvarkymo centrų vykdomas komunalinių atliekų ir komunalinėms atliekoms nepriskiriamų buityje susidarančių atliekų tvarkym […]
58^6. Reguliuojamosios veiklos apskaitos sistema – reguliavimo veiklos tikslais naudojama regioninio atliekų tvarkymo centro, bendro atliekų deginimo įrenginių, atliekų d […]
58^7. Reguliuojamosios veiklos apskaitos sistemos patikra – regioniniams atliekų tvarkymo centrams, bendro atliekų deginimo įrenginių, atliekų deginimo įrenginių valdytoj […]
58^8. Reguliuojamosios veiklos ataskaita – regioninių atliekų tvarkymo centrų, bendro atliekų deginimo įrenginių, atliekų deginimo įrenginių valdytojų Valstybinei energet […]
58^9. Reguliuojamosios veiklos ataskaitų patikra – regioniniams atliekų tvarkymo centrams, bendro atliekų deginimo įrenginių, atliekų deginimo įrenginių valdytojams audit […]
58^10. Rinkos vertės neturinčios atliekos – atliekos, kurių tvarkymo sąnaudos lygios pajamoms, gaunamoms pardavus šias atliekas ir (ar) iš jų gautas medžiagas.
59. Rūšiuojamasis atliekų surinkimas – atliekų surinkimas, kai jos atskiriamos pagal rūšį ir pobūdį siekiant palengvinti specialų tos rūšies ir pobūdžio atliekų apdorojim […]
60. Sąvartynas – atliekų šalinimo įrenginys, kur atliekos šalinamos ant žemės ar žemėje (po žeme). Prie sąvartynų taip pat priskiriami atliekų šalinimo įrenginiai, kuriuo […]
1) atliekos iškraunamos, kad būtų paruoštos pervežti į naudojimo, pradinio apdorojimo ar šalinimo vietas;
2) atliekos laikomos iki naudojimo ar pradinio apdorojimo trumpiau kaip trejus metus;
3) atliekos laikomos iki šalinimo trumpiau kaip vienus metus.
61. Stambi stacionarioji pramoninė įranga – tam tikram darbui atlikti naudojamas didelės apimties mašinų, įrangos ir (arba) komponentų komplektas, kurį tam tikroje pramon […]
62. Stambus stacionarusis įrenginys – keleto tipų aparatų ir tam tikrais atvejais kitų prietaisų didelės apimties komplektas:
1) kurį surenka, sumontuoja ir išmontuoja specialistai;
2) kurį numatyta nuolat naudoti kaip pastato arba konstrukcijos dalį iš anksto nustatytoje ir tam skirtoje vietoje;
3) kuris gali būti pakeistas tik tokiu pačiu specialiai suprojektuotu įrenginiu.
62^1. Šiukšlės – atliekos, išmestos viešose vietose (viešuose paplūdimiuose, vandens telkiniuose ir jų pakrantėse, miškuose, parkuose, skveruose, aikštelėse, stotelėse, p […]
62^2. Šiukšlių išrinkimas – šiukšlių pakėlimas, išgriebimas ar kitoks paėmimas iš viešų vietų (viešų paplūdimių, vandens telkinių ir jų pakrančių, miškų, parkų, skverų, a […]
63. Tarpininkas – atliekų naudojimą ar šalinimą kito vardu organizuojanti įmonė, įskaitant įmones, kurios atliekų neįsigyja fiziškai.
63^1. Techninė užduotis – Valstybinės energetikos reguliavimo tarybos kasmet iki kovo 31 dienos tvirtinamas ar pratęsiamas galioti dokumentas, o atliekant reguliuojamosio […]
63^2. Teigiamą rinkos vertę turinčios atliekos – atliekos, kurių tvarkymo sąnaudos mažesnės už pajamas, gaunamas pardavus šias atliekas ir (ar) iš jų gautas medžiagas.
64. Tiekimas Lietuvos Respublikos vidaus rinkai verslo tikslais – teisės aktų nustatyta tvarka savo veiklą privalančio įregistruoti asmens atliekamas į Lietuvos Respublik […]
64^1. Tiekimas rinkai – vienkartinio plastikinio gaminio, žvejybos įrankio, kurio sudėtyje yra plastiko, ir (ar) iš aerobiškai skaidaus plastiko pagaminto gaminio, skirto […]
65. Transporto priemonė – bet kokia transporto priemonė, priskiriama M1 klasei (ne mažiau kaip keturis ratus turinti transporto priemonė, skirta keleiviams vežti, kurioje […]
65^1. Užpildymas atliekomis – atliekų naudojimo veikla, kai nepavojingosios atliekos naudojamos iškastoms vietoms užpildyti arba inžineriniais tikslais kraštovaizdžiui fo […]
66. Transporto priemonės ardymas – atskirų transporto priemonės dalių, mazgų, mechanizmų, agregatų, sistemų išmontavimas, transporto priemonės sukarpymas, smulkinimas ar  […]
66^1. Transporto priemonių techninės priežiūros ir remonto paslaugas teikianti įmonė – įmonė, kuri:
1) atlieka procedūras ir technologinius procesus transporto priemonių (šioje dalyje transporto priemonė suprantama taip, kaip apibrėžta Lietuvos Respublikos saugaus eismo […]
2) pagal transporto priemonės valdytojo iškvietimą šios transporto priemonės buvimo vietoje atlieka šios transporto priemonės diagnostiką, padangų remontą ir (ar) keitimą […]
3) atlieka transporto priemonės sudedamųjų dalių, konstrukcijos, rėmo, kėbulo, paskirties, techninių savybių keitimą, kėbulo, rėmo ar laikančiųjų transporto priemonės kon […]
66^2. Vienkartinis plastikinis gaminys – vien arba iš dalies iš plastiko pagamintas gaminys, kuris nėra sukurtas, suprojektuotas ar pateiktas rinkai taip, kad per jo gyva […]
66^3. Žvejybos įrankis – žvejyboje arba akvakultūroje naudojamas daiktas ar įrenginys, skirtas jūrų biologiniams ištekliams žvejoti, sugauti ar auginti, arba jūros pavirš […]
66^4. Žvejybos įrankių atliekos – žvejybos įrankiai, kurių turėtojas atsikrato, ketina ar privalo atsikratyti, įskaitant bet kurias atskiras jų dalis ar medžiagas, kurios […]
67. Valstybė narė – Europos Sąjungos valstybė narė arba Europos ekonominės erdvės valstybė.
68. Neteko galios nuo 2025-10-07
68^1. Sąvokos „baterija“, „baterijų atliekos“, „gamintojo atsakomybę perimanti organizacija“, „nešiojamoji baterija“, „mažųjų transporto priemonių baterija“, „automobilių […]
68^2. Sąvoka „baterijų gamintojas“ suprantama kaip sąvoka „gamintojas“, kuri apibrėžiama Reglamento (ES) 2023/1542 3 straipsnio 1 dalies 47 punkte, o sąvoka „baterijų tie […]
69. Sąvoka „medicinos prietaisas“ suprantama kaip „medicinos prietaisas“ arba „priedas“, kuris atitinkamai apibrėžtas 1993 m. birželio 14 d. Tarybos direktyvos 93/42/EEB  […]
70. Sąvoka „maisto tvarkymo subjektas“ suprantama taip, kaip ji apibrėžta Lietuvos Respublikos maisto įstatyme.
71. Neteko galios nuo 2025-10-07
72. Sąvoka „strateginės prekės“ suprantama taip, kaip ji apibrėžta Lietuvos Respublikos strateginių prekių kontrolės įstatyme.
73. Sąvoka „tabako gaminys“ suprantama taip, kaip ji apibrėžta Lietuvos Respublikos tabako, tabako gaminių ir su jais susijusių gaminių kontrolės įstatyme.
74. Sąvoka „uosto priėmimo įrenginys“ suprantama taip, kaip ji apibrėžta Lietuvos Respublikos jūros aplinkos apsaugos įstatyme.
75. Kitos šiame Įstatyme vartojamos sąvokos suprantamos taip, kaip apibrėžiamos Civiliniame kodekse, Lietuvos Respublikos pakuočių ir pakuočių atliekų tvarkymo įstatyme,  […]
ANTRASIS SKIRSNIS
ATLIEKŲ PREVENCIJOS IR TVARKYMO PRIORITETŲ EILIŠKUMAS

### fb2229ebe432
Tool says: two units in force carry the same number.
Details: level: part; number(s) printed twice: ['49']
Adopted / register number of the citing law: Lietuvos Respublikos atliekų tvarkymo įstatymas

---

## Lietuvos Respublikos medžioklės įstatymas
Citing article, long: the part in question whole, the rest shortened:
8 straipsnis. Medžioklės plotų vienetų sudarymas ir jų ribų keitimas
1. Medžioklės plotų vienetai sudaromi ir jų ribos keičiamos vadovaujantis medžioklėtvarkos principais, užtikrinant racionalų medžiojamųjų gyvūnų populiacijų valdymą, tink […]
1) medžioklės plotų vienetų ribos turi eiti aiškiomis gamtinėmis arba dirbtinėmis ribomis, gerai matomomis vietovėje, tačiau negali būti nustatomos pamiške;
2) keliai, geležinkelių ruožai, elektros perdavimo linijos, natūralūs bei dirbtiniai vandens srautai ir kiti panašūs objektai, jeigu jų forma, dydis bei statiniai ar įren […]
2. Medžioklės plotų vienetai sudaromi ir jų ribos keičiamos šiais atvejais:
1) kai jie sudaromi medžioklės plotuose, kuriuose pagal šio Įstatymo reikalavimus nėra sudarytų medžioklės plotų vienetų arba kuriuos egzistuojančių medžioklės plotų naudotojai atsisakė naudoti;
2) egzistuojančius medžioklės plotų vienetus padalijant arba juos sujungiant, kai toks sudarymas atliekamas medžioklės plotų naudotojų susitarimu, šio straipsnio 1 dalyje nustatytais tikslais;
3) kai medžioklės plotų vieneto ribas arba teritorijas, kuriose leidžiama medžioti, būtina patikslinti, įsteigus pagal Saugomų teritorijų įstatymą naujas saugomas teritorijas arba pakeitus esamų saugomų teritorijų, kuriose medžioti draudžiama, ribas;
4) kai gaunamas atitinkamas medžioklėtvarkos projekto rengėjų siūlymas;
>>> 5) kai šio įstatymo [[13 straipsnio 3 dalyje]] nurodytu atveju pateikiamas šio straipsnio 3 dalyje nurodytai komisijai prašymas sudaryti naują medžioklės plotų vienetą;
6) atlikus žemės paėmimo visuomenės poreikiams procedūras, įgyvendinant ypatingos valstybinės svarbos krašto apsaugos srities projektus.
3. Medžioklės plotų vienetų sudarymo ir jų ribų pakeitimo projektus kiekvienoje savivaldybėje rengia šios savivaldybės administracijos direktoriaus sudaryta komisija medž […]
4. Medžioklės plotų vieneto sudarymo ar jo ribų pakeitimo etapai:
1) pasiūlymo medžioklės plotų vienetui sudaryti ar jo riboms pakeisti pateikimas;
2) teisinės informacijos surinkimas ir grafinių bei ekologinių duomenų apie siūlomą sudaryti arba pakeisti medžioklės plotų vienetą parengimas;
3) informacijos apie parengtą preliminarų medžioklės plotų vieneto sudarymo ar jo ribų pakeitimo projektą paskelbimas šalies bei vietinėje spaudoje;
4) medžioklės plotų vieneto sudarymo ar jo ribų pakeitimo projekto tvirtinimas.
5. Pasiūlymus medžioklės plotų vienetams sudaryti ar jų riboms pakeisti šio straipsnio 3 dalyje nurodytai komisijai teikia:
1) Aplinkos ministerija arba jos įgaliotos institucijos – dėl mokslo ir mokymo medžioklės plotų vienetų ir profesionalios medžioklės plotų vienetų bei dėl bendrojo naudoj […]
2) Žemės ūkio ministerija arba jos įgaliotos institucijos – dėl medžioklės plotų vienetų žuvininkystės tvenkinių teritorijoje;
3) fiziniai ir juridiniai asmenys – dėl bendrojo naudojimo medžioklės plotų vienetų.
6. Medžioklės plotų vienetų ribos keičiamos šio straipsnio 3 dalyje nurodytos komisijos iniciatyva, kai medžioklės plotų vienetų ribos neatitinka šio straipsnio 1 dalies  […]
7. Profesionalios medžioklės plotų vienetai bei mokslo ir mokymo medžioklės plotų vienetai sudaromi teritorijose, kuriose valstybinė žemė sudaro daugiau kaip 50 procentų, […]
8. Žuvininkystės tvenkiniams, kuriuose medžioklė plėtojama ribotai, priskiriami pramoniniai žuvininkystės tvenkiniai, kurių teritorijų sąrašą bei plotus tvirtina Lietuvos […]
9. Komisija medžioklės plotų vienetams sudaryti bei jų riboms pakeisti ne vėliau kaip per 2 mėnesius nuo pasiūlymo sudaryti medžioklės plotų vienetą ar pakeisti jo ribas  […]
2005-05-13, Žin., 2005, Nr. 63-2235 (2005-05-19), i. k. 1051000NUTARG053456
10. Pasibaigus šio straipsnio 9 dalyje nustatytam 3 mėnesių terminui, komisija medžioklės plotų vienetams sudaryti bei jų riboms pakeisti ne vėliau kaip per 1 mėnesį išna […]
2005-05-13, Žin., 2005, Nr. 63-2235 (2005-05-19), i. k. 1051000NUTARG053456
11. Medžioklės plotų vienetų, siūlomų sudaryti daugiau kaip vienos savivaldybės teritorijoje, sudarymo projektai rengiami kartu su kitų savivaldybių atitinkamomis komisij […]
12. Medžioklės plotų vieneto sudarymo arba jo ribų pakeitimo projekto rengimo metu ir vėliau gautus žemės sklypų savininkų sprendimus, nurodytus šio Įstatymo 13 straipsni […]

### 0f151b64cc03
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 8 str. 2 d. 5 p. siunčia į 13 str. 3 d., o 13 str. 3 d. ( medžioklės įstatymas) siunčia atgal į 8 str.
Reference: „13 straipsnio 3 dalyje“ at 8 str. 2 d. 5 p.
The other provision (13 str. 3 d.): Pavienis medžiotojas arba juridinį asmenį įsteigusi grupė medžiotojų, kurie nuosavybės teise valdo daugiau kaip 1 000 ha bendro ploto susisiekiančius žemės sklypus, kuriuose medžioklė neuždrausta, gali pateikti šio Įstatymo 8 straipsnyje nurodytai komisijai prašymą jų nuosavybės teise valdomos žemės pagrindu sudaryti naują medžioklės plotų vienetą, atitinkantį šio Įstatymo 8 straipsnio 1 dalyje nustatytus reikalavimus.
Adopted / register number of the citing law: Lietuvos Respublikos medžioklės įstatymas

---

## Lietuvos Respublikos piliečių nuosavybės teisių į išlikusį nekilnojamąjį turtą atkūrimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
22 straipsnis. Netekę galios teisės aktai
¶1 Įsigaliojus šiam įstatymui, netenka galios:
1) Lietuvos Respublikos įstatymas “Dėl piliečių nuosavybės teisių į išlikusį nekilnojamąjį turtą atstatymo tvarkos ir sąlygų” (Žin.1991, Nr.21-545; 1992, Nr.3-40, Nr.7-155, Nr.11-278, Nr.15-405; 1993, Nr.5-83, Nr.32-725; 1994, Nr.7-100, Nr.14-229, Nr.43-778; 1995, Nr.39-965, Nr.50-1226, Nr.59-1465, Nr.85-1916, Nr.103-2299; 1996, Nr.37-929);
2) Lietuvos Respublikos Aukščiausiosios Tarybos nutarimas “Dėl Lietuvos Respublikos įstatymo “Dėl piliečių nuosavybės teisių į išlikusį nekilnojamąjį turtą atstatymo tvarkos ir sąlygų” įsigaliojimo ir taikymo tvarkos” (Žin.1991, Nr.21-549);
>>> 3) Lietuvos Respublikos įstatymo “Dėl piliečių nuosavybės teisių į išlikusį nekilnojamąjį turtą atstatymo tvarkos ir sąlygų” galiojimo sustabdymo laikinasis įstatymas (Žin., 1997, Nr.6-89).
¶2 Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
¶3 RESPUBLIKOS PREZIDENTAS ALGIRDAS BRAZAUSKAS
¶4 Pakeitimai:
1.
¶5 Lietuvos Respublikos Seimas, Įstatymas
¶6 LIETUVOS RESPUBLIKOS PILIEČIŲ NUOSAVYBĖS TEISIŲ Į IŠLIKUSĮ NEKILNOJAMĄJĮ TURTĄ ATKŪRIMO ĮSTATYMO 2, 4, 5, 10, 12, 13, 15, 16, 18, 20, 21 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO […]
2.
¶7 Lietuvos Respublikos Seimas, Įstatymas
¶8 LIETUVOS RESPUBLIKOS PILIEČIŲ NUOSAVYBĖS TEISIŲ Į IŠLIKUSĮ NEKILNOJAMĄJĮ TURTĄ ATKŪRIMO ĮSTATYMO 4 STRAIPSNIO PAPILDYMO ĮSTATYMAS
3.
¶9 Lietuvos Respublikos Seimas, Įstatymas
¶10 PILIEČIŲ NUOSAVYBĖS TEISIŲ Į IŠLIKUSĮ NEKILNOJAMĄJĮ TURTĄ ATKŪRIMO ĮSTATYMO 4 STRAIPSNIO PAKEITIMO ĮSTATYMAS
4.
¶11 Lietuvos Respublikos Seimas, Įstatymas
¶12 PILIEČIŲ NUOSAVYBĖS TEISIŲ Į IŠLIKUSĮ NEKILNOJAMĄJĮ TURTĄ ATKŪRIMO ĮSTATYMO 2 STRAIPSNIO PAPILDYMO ĮSTATYMAS
5.
¶13 Lietuvos Respublikos Seimas, Įstatymas
¶14 PILIEČIŲ NUOSAVYBĖS TEISIŲ Į IŠLIKUSĮ NEKILNOJAMĄJĮ TURTĄ ATKŪRIMO ĮSTATYMO 13 STRAIPSNIO PAKEITIMO IR PAPILDYMO ĮSTATYMAS
¶15 Šis įstatymas įsigalioja nuo 2001 m. liepos 1 d.
6.
¶16 Lietuvos Respublikos Seimas, Įstatymas
¶17 PILIEČIŲ NUOSAVYBĖS TEISIŲ Į IŠLIKUSĮ NEKILNOJAMĄJĮ TURTĄ ATKŪRIMO ĮSTATYMO 2, 4, 6, 10, 12, 16, 21 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
7.
¶18 Lietuvos Respublikos Seimas, Įstatymas
¶19 PILIEČIŲ NUOSAVYBĖS TEISIŲ Į IŠLIKUSĮ NEKILNOJAMĄJĮ TURTĄ ATKŪRIMO ĮSTATYMO 12, 13, 16 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
8.
¶20 Lietuvos Respublikos Seimas, Įstatymas
¶21 PILIEČIŲ NUOSAVYBĖS TEISIŲ Į IŠLIKUSĮ NEKILNOJAMĄJĮ TURTĄ ATKŪRIMO ĮSTATYMO 2, 8, 12, 15, 16, 18, 20, 21 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
9.
¶22 Lietuvos Respublikos Seimas, Įstatymas
¶23 PILIEČIŲ NUOSAVYBĖS TEISIŲ Į IŠLIKUSĮ NEKILNOJAMĄJĮ TURTĄ ATKŪRIMO ĮSTATYMO 4 IR 12 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
10.
¶24 Lietuvos Respublikos Seimas, Įstatymas
¶25 PILIEČIŲ NUOSAVYBĖS TEISIŲ Į IŠLIKUSĮ NEKILNOJAMĄJĮ TURTĄ ATKŪRIMO ĮSTATYMO 5, 12, 21 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
11.
¶26 Lietuvos Respublikos Seimas, Įstatymas
¶27 PILIEČIŲ NUOSAVYBĖS TEISIŲ Į IŠLIKUSĮ NEKILNOJAMĄJĮ TURTĄ ATKŪRIMO ĮSTATYMO 10 IR 21 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
12.
¶28 Lietuvos Respublikos Seimas, Įstatymas
¶29 PILIEČIŲ NUOSAVYBĖS TEISIŲ Į IŠLIKUSĮ NEKILNOJAMĄJĮ TURTĄ ATKŪRIMO ĮSTATYMO PREAMBULĖS, 2, 12, 13, 15, 16, 20 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
13.
¶30 Lietuvos Respublikos Seimas, Įstatymas
¶31 PILIEČIŲ NUOSAVYBĖS TEISIŲ Į IŠLIKUSĮ NEKILNOJAMĄJĮ TURTĄ ATKŪRIMO ĮSTATYMO 10 STRAIPSNIO PAKEITIMO ĮSTATYMAS
14.
¶32 Lietuvos Respublikos Seimas, Įstatymas
¶33 PILIEČIŲ NUOSAVYBĖS TEISIŲ Į IŠLIKUSĮ NEKILNOJAMĄJĮ TURTĄ ATKŪRIMO ĮSTATYMO 2, 10, 12, 15, 17, 20, 21 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
15.
¶34 Lietuvos Respublikos Seimas, Įstatymas
¶35 PILIEČIŲ NUOSAVYBĖS TEISIŲ Į IŠLIKUSĮ NEKILNOJAMĄJĮ TURTĄ ATKŪRIMO ĮSTATYMO 5 STRAIPSNIO PAKEITIMO ĮSTATYMAS
16.
¶36 Lietuvos Respublikos Seimas, Įstatymas
¶37 PILIEČIŲ NUOSAVYBĖS TEISIŲ Į IŠLIKUSĮ NEKILNOJAMĄJĮ TURTĄ ATKŪRIMO ĮSTATYMO 10 STRAIPSNIO PAKEITIMO ĮSTATYMAS
17.
¶38 Lietuvos Respublikos Seimas, Įstatymas
¶39 PILIEČIŲ NUOSAVYBĖS TEISIŲ Į IŠLIKUSĮ NEKILNOJAMĄJĮ TURTĄ ATKŪRIMO ĮSTATYMO 21 STRAIPSNIO PAKEITIMO ĮSTATYMAS
18.
¶40 Lietuvos Respublikos Seimas, Įstatymas
¶41 PILIEČIŲ NUOSAVYBĖS TEISIŲ Į IŠLIKUSĮ NEKILNOJAMĄJĮ TURTĄ ATKŪRIMO ĮSTATYMO 4, 5, 12 IR 13 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
19.
¶42 Lietuvos Respublikos Seimas, Įstatymas
¶43 PILIEČIŲ NUOSAVYBĖS TEISIŲ Į IŠLIKUSĮ NEKILNOJAMĄJĮ TURTĄ ATKŪRIMO ĮSTATYMO 16, 21 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
20.
¶44 Lietuvos Respublikos Seimas, Įstatymas
¶45 PILIEČIŲ NUOSAVYBĖS TEISIŲ Į IŠLIKUSĮ NEKILNOJAMĄJĮ TURTĄ ATKŪRIMO ĮSTATYMO 4 IR 21 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
21.
¶46 Lietuvos Respublikos Seimas, Įstatymas
¶47 PILIEČIŲ NUOSAVYBĖS TEISIŲ Į IŠLIKUSĮ NEKILNOJAMĄJĮ TURTĄ ATKŪRIMO ĮSTATYMO 1, 4, 12, 16, 17 IR 20 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
¶48 Pastaba: Iki šio įstatymo įsigaliojimo pradėtas, bet nebaigtas piliečių prašymų atkurti nuosavybės teises į žemę, mišką ir vandens telkinius nagrinėjimo procedūras tęsia  […]
¶49 Iki šio įstatymo įsigaliojimo teismų pradėtose nagrinėti, bet neišnagrinėtose bylose, taip pat po šio įstatymo įsigaliojimo pradėtose nagrinėti bylose, susijusiose su aps […]
22.
¶50 Lietuvos Respublikos Seimas, Įstatymas
¶51 PILIEČIŲ NUOSAVYBĖS TEISIŲ Į IŠLIKUSĮ NEKILNOJAMĄJĮ TURTĄ ATKŪRIMO ĮSTATYMO 10, 16 IR 21 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
¶52 Šis įstatymas, išskyrus šio straipsnio 2 dalį, įsigalioja 2012 m. vasario 1 d.
23.
¶53 Lietuvos Respublikos Seimas, Įstatymas
¶54 PILIEČIŲ NUOSAVYBĖS TEISIŲ Į IŠLIKUSĮ NEKILNOJAMĄJĮ TURTĄ ATKŪRIMO ĮSTATYMO 10, 16, 21 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
24.
¶55 Lietuvos Respublikos Seimas, Įstatymas
¶56 PILIEČIŲ NUOSAVYBĖS TEISIŲ Į IŠLIKUSĮ NEKILNOJAMĄJĮ TURTĄ ATKŪRIMO ĮSTATYMO 5 IR 12 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
¶57 Šis įstatymas, išskyrus šio straipsnio 2 dalį, įsigalioja 2014 m. sausio 1 d.
25.
¶58 Lietuvos Respublikos Seimas, Įstatymas
¶59 LIETUVOS RESPUBLIKOS PILIEČIŲ NUOSAVYBĖS TEISIŲ Į IŠLIKUSĮ NEKILNOJAMĄJĮ TURTĄ ATKŪRIMO ĮSTATYMO NR. VIII-359 4 STRAIPSNIO PAKEITIMO ĮSTATYMAS
¶60 Šis įstatymas įsigalioja 2014 m. gegužės 1 d.
¶61 Konstitucinio Teismo nutarimai:
1.
¶62 Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
¶63 1998 10 27, Žin., 1998, Nr. 95-2642 (1998 10 30)
¶64 DĖL LIETUVOS RESPUBLIKOS PILIEČIŲ NUOSAVYBĖS TEISIŲ Į IŠLIKUSĮ NEKILNOJAMĄJĮ TURTĄ ATKŪRIMO ĮSTATYMO 4 STRAIPSNIO 1, 4, 9 IR 11 DALIŲ, 8 STRAIPSNIO 1 DALIES, 15 STRAIPSNI […]
2.
¶65 Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
¶66 2001 04 02, Žin., 2001, Nr. 29-938 (2001 04 04)
¶67 DĖL LIETUVOS RESPUBLIKOS PILIEČIŲ NUOSAVYBĖS TEISIŲ Į IŠLIKUSĮ NEKILNOJAMĄJĮ TURTĄ ATKŪRIMO ĮSTATYMO 5 STRAIPSNIO 2, 3, 4 IR 5 DALIŲ, 12 STRAIPSNIO 3 PUNKTO, 16 STRAIPSNI […]
3.
¶68 Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
¶69 2003-03-04, Žin., 2003, Nr. 24-1004 (2003-03-07)
¶70 DĖL LIETUVOS RESPUBLIKOS ĮSTATYMO „DĖL PILIEČIŲ NUOSAVYBĖS TEISIŲ Į IŠLIKUSĮ NEKILNOJAMĄJĮ TURTĄ ATSTATYMO TVARKOS IR SĄLYGŲ" 14 STRAIPSNIO (1993 M. SAUSIO 12 D. REDAKCIJ […]
4.
¶71 Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
¶72 2007-07-05, Žin., 2007, Nr. 76-3018 (2007-07-10)
¶73 DĖL LIETUVOS RESPUBLIKOS PILIEČIŲ NUOSAVYBĖS TEISIŲ Į IŠLIKUSĮ NEKILNOJAMĄJĮ TURTĄ ATKŪRIMO ĮSTATYMO 5 STRAIPSNIO 2 DALIES 1 PUNKTO (2002 M. BALANDŽIO 2 D. REDAKCIJA), 16 […]
¶74 Šio nutarimo atitaisymas skelbtas: Žin., 2011, Nr. 33 (2011-03-19)
¶75 Pakeitimai:
1.
¶76 Lietuvos Respublikos Seimas, Įstatymas
¶77 Lietuvos Respublikos piliečių nuosavybės teisių į išlikusį nekilnojamąjį turtą atkūrimo įstatymo Nr. VIII-359 10, 16 ir 21 straipsnių pakeitimo įstatymas
2.
¶78 Lietuvos Respublikos Seimas, Įstatymas
¶79 Lietuvos Respublikos piliečių nuosavybės teisių į išlikusį nekilnojamąjį turtą atkūrimo įstatymo Nr. VIII-359 12 straipsnio pakeitimo įstatymas
3.
¶80 Lietuvos Respublikos Seimas, Įstatymas
¶81 Lietuvos Respublikos piliečių nuosavybės teisių į išlikusį nekilnojamąjį turtą atkūrimo įstatymo Nr. VIII-359 4 straipsnio pakeitimo įstatymas
4.
¶82 Lietuvos Respublikos Seimas, Įstatymas
¶83 Lietuvos Respublikos piliečių nuosavybės teisių į išlikusį nekilnojamąjį turtą atkūrimo įstatymo Nr. VIII-359 10 ir 21 straipsnių pakeitimo įstatymas
5.
¶84 Lietuvos Respublikos Seimas, Įstatymas
¶85 Lietuvos Respublikos piliečių nuosavybės teisių į išlikusį nekilnojamąjį turtą atkūrimo įstatymo Nr. VIII-359 21 straipsnio pakeitimo įstatymas
6.
¶86 Lietuvos Respublikos Seimas, Įstatymas
¶87 Lietuvos Respublikos piliečių nuosavybės teisių į išlikusį nekilnojamąjį turtą atkūrimo įstatymo Nr.VIII-359 21 straipsnio pakeitimo įstatymas
7.
¶88 Lietuvos Respublikos Seimas, Įstatymas
¶89 Lietuvos Respublikos piliečių nuosavybės teisių į išlikusį nekilnojamąjį turtą atkūrimo įstatymo Nr. VIII-359 4 ir 17 straipsnių pakeitimo įstatymas
8.
¶90 Lietuvos Respublikos Seimas, Įstatymas
¶91 Lietuvos Respublikos piliečių nuosavybės teisių į išlikusį nekilnojamąjį turtą atkūrimo įstatymo Nr. VIII-359 21 straipsnio pakeitimo įstatymas
9.
¶92 Lietuvos Respublikos Seimas, Įstatymas
¶93 Lietuvos Respublikos piliečių nuosavybės teisių į išlikusį nekilnojamąjį turtą atkūrimo įstatymo Nr. VIII-359 12 straipsnio pakeitimo įstatymas
10.
¶94 Lietuvos Respublikos Seimas, Įstatymas
¶95 Lietuvos Respublikos piliečių nuosavybės teisių į išlikusį nekilnojamąjį turtą atkūrimo įstatymo Nr. VIII-359 4 ir 21 straipsnių pakeitimo įstatymas
11.
¶96 Lietuvos Respublikos Seimas, Įstatymas
¶97 Lietuvos Respublikos piliečių nuosavybės teisių į išlikusį nekilnojamąjį turtą atkūrimo įstatymo Nr. VIII-359 4 ir 21 straipsnių pakeitimo įstatymo Nr. XIV-2126 1, 2 stra […]
12.
¶98 Lietuvos Respublikos Seimas, Įstatymas
¶99 Lietuvos Respublikos piliečių nuosavybės teisių į išlikusį nekilnojamąjį turtą atkūrimo įstatymo Nr. VIII-359 12 straipsnio pakeitimo įstatymas

### 608f8eed5bca
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 1997-07-09: Lietuvos Respublikos įstatymo "Dėl piliečių nuosavybės teisių į išlikusį nekilnojamąjį turtą atstatymo tvarkos
Register: the cited law is not in force since 1997-07-09.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įstatymo "Dėl piliečių nuosavybės teisių į išlikusį nekilnojamąjį turtą atstatymo tvarkos ir sąlygų" galiojimo sustabdymo laikinasis įstatymas; būsena – negalioja; priimtas 1997-01-16; įsigaliojo 1997-01-22; nebegalioja nuo 1997-07-09 (https://e-tar.lt/portal/lt/legalAct/TAR.19146AFD105E). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos piliečių nuosavybės teisių į išlikusį nekilnojamąjį turtą atkūrimo įstatymas

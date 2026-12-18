# Reader instructions

You are checking the output of a tool that looks for broken references in Lithuanian sub-statutory acts
(Government resolutions, ministers' orders, municipal decisions) to provisions of laws. Below are cards, each about
one place in one act. The cards are in Lithuanian. Judge ONLY from what the card shows. Do not use the web or any other source.

What a card holds:
- "Įrankio teiginys" - the tool's claim about this place.
- "Aktas" - the act that cites (issuer, date, number, title; whether it has later consolidated editions).
- "Cituojama" - the law and the provision the tool thinks is cited, and what the tool says about it.
- "Akte parašyta" - the sentence from the act; the reference is marked [[like this]].
- Law text at that address: "Įstatyme akto priėmimo dieną" (on the day the act was adopted), "Paskutinė redakcija ... kurioje nuostata buvo"
  (the last edition that still had the provision), "Įstatyme dabar" (today). A line such as "3 dalyje punktų - 0; 3 punkto nėra"
  or "straipsnio šioje redakcijoje nėra" means the provision is absent from that edition.

Answer two questions for every card, each with exactly one of: yes, no, unclear.

fact - is the tool's claim about the texts true?
  yes: the marked reference really points to that provision of that law, and the law text on the card supports the claim
       (the provision is absent from the edition named / the law is no longer in force / the article has points but no parts).
  For cards whose claim begins with "atidėta:" (set aside by the tool), fact asks whether the stated reason is true
  (for example: the place is the title of an amending law; the act itself names an earlier edition).
  no: the sentence cites something else, or the law text on the card does not show what the tool claims.
  unclear: the card does not show enough.

defect - is this a reference that ought to be corrected?
  yes: the sentence, read today (for cards K-V2-...: read on the day the act was adopted), sends the reader to a provision that is
       not there, or to a law that is no longer in force as if it were in force; for K-V3-...: the unit is called by the wrong name
       (a part is cited where the article has only points); for K-P-...: in the law that has this title today, something else or
       nothing stands at that address.
  no:  the sentence speaks about the past or a transitional period; it deliberately names an earlier edition; it is not a reference
       at all (a title of another act, a quotation); or the act is a one-off individual act that has already been carried out
       (an appointment, a dismissal, an allocation for one year).
  unclear: the card does not show enough to decide.

Do not be generous to the tool: if the card does not actually show what is claimed, answer no or unclear.

Output: one JSON object per line, in the order of the cards, nothing else in the file:
{"card": "K-V1-003", "fact": "yes", "defect": "no", "note": "at most 15 words in English saying why"}

Additional rule for these cards: "Registro įrašas" is the official register's own record of the cited law (status and dates).
Take it as proof of whether the law is in force. If another law of the same title is in force today, it is listed; then ask whether
the sentence can be read as meaning that newer law, and say so in the note.

---

## K-L-m-001

**Įrankio teiginys:** prižiūrimo akto tekste – įstatymas, kuris nebegalioja.
**Aktas:** Biržų rajono savivaldybės taryba, 2014-11-04 sprendimas Nr. T-218 – Dėl Biržų rajono savivaldybės gyvenamųjų ir bendrojo naudojimo patalpų ir inžinerinių įrengimų naudojimo taisyklių patvirtinimo (dabartinė redakcija nuo 2015-11-06, redakcijų 2). https://www.e-tar.lt/portal/lt/legalAct/d32d6dc0641811e4ab32a37dfc9a0878/asr
**Cituojama:** Lietuvos Respublikos administracinių teisės pažeidimų kodeksas, administracinių teisės pažeidimų kodekso; įstatymas nebegalioja nuo 2017-01-01.

**Akte parašyta:**

> Šių taisyklių reikalavimus pažeidę asmenys atsako pagal Lietuvos Respublikos administracinių teisės pažeidimų kodekso (toliau – ATPK) [[158 straipsnį]].

**Registro įrašas apie cituojamą įstatymą** (https://e-tar.lt/portal/lt/legalAct/TAR.FC2B71C84492): Lietuvos Respublikos administracinių teisės pažeidimų kodeksas; būsena – negalioja; priimtas 1984-12-13; įsigaliojo 1985-04-01; nebegalioja nuo 2017-01-01.

**Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien:** registre nerasta.

`fact`:   `defect`:   pastaba:

## K-L-m-002

**Įrankio teiginys:** prižiūrimo akto tekste – įstatymas, kuris nebegalioja.
**Aktas:** Panevėžio miesto savivaldybės taryba, 2001-01-26 potvarkis Nr. 22 – Dėl Naftos produktų licencijavimo komisijos ir jos reglamento patvirtinimo (dabartinė redakcija nuo 2002-01-17, redakcijų 2). https://www.e-tar.lt/portal/lt/legalAct/SAV.494800/asr
**Cituojama:** Lietuvos Respublikos įmonių įstatymas, įmonių įstatymo; įstatymas nebegalioja nuo 2004-01-01.

**Akte parašyta:**

> Komisija savo veikloje vadovaujasi Lietuvos Respublikos Konstitucija, Įmonių įstatymo [[13 straipsniu]], Energetikos įstatymo 17 straipsniu, Lietuvos Respublikos Vyriausybės 2000 12 27 nutarimu Nr.1492 „Dėl nefasuotų naftos produktų, importo, eksporto, didmeninės ir mažmeninės prekybos jais licencijavimo“ ir šiuo reglamen …

**Registro įrašas apie cituojamą įstatymą** (https://e-tar.lt/portal/lt/legalAct/TAR.4FB9F4D3ED6B): Lietuvos Respublikos įmonių įstatymas; būsena – negalioja; priimtas 1990-05-08; įsigaliojo 1990-07-01; nebegalioja nuo 2004-01-01.

**Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien:** registre nerasta.

`fact`:   `defect`:   pastaba:

## K-L-m-003

**Įrankio teiginys:** prižiūrimo akto tekste – įstatymas, kuris nebegalioja.
**Aktas:** Kazlų Rūdos savivaldybės taryba, 2016-03-16 sprendimas Nr. TS V(11)-2539 – Dėl Kazlų Rūdos savivaldybės tarybos veiklos reglamento patvirtinimo (dabartinė redakcija nuo 2022-07-01, redakcijų 11). https://www.e-tar.lt/portal/lt/legalAct/8f7752b0ecd111e58deaaf0783ebf65b/asr
**Cituojama:** Lietuvos Respublikos savivaldybių tarybų rinkimų įstatymas, savivaldybių tarybų rinkimų įstatymo; įstatymas nebegalioja nuo 2022-09-01.

**Akte parašyta:**

> … jos Tarybos įgaliojimų paskutinės dienos, kuri nustatoma vadovaujantis Lietuvos Respublikos Konstitucijos 119 straipsniu, o jeigu rinkimai vyko Savivaldybėje, kurioje buvo įvestas tiesioginis valdymas ar buvo surengti pakartotiniai rinkimai, Lietuvos Respublikos savivaldybių tarybų rinkimų įstatymo [[86 straipsnyje]] numatytu atveju, – ne vėliau kaip per dvi savaites po rinkimų rezultatų paskelbimo.

**Registro įrašas apie cituojamą įstatymą** (https://e-tar.lt/portal/lt/legalAct/TAR.336A4B109EBC): Lietuvos Respublikos savivaldybių tarybų rinkimų įstatymas; būsena – negalioja; priimtas 1994-07-07; įsigaliojo 1994-07-13; nebegalioja nuo 2022-09-01.

**Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien:** registre nerasta.

`fact`:   `defect`:   pastaba:

## K-L-m-004

**Įrankio teiginys:** prižiūrimo akto tekste – įstatymas, kuris nebegalioja.
**Aktas:** Pakruojo rajono savivaldybės taryba, 2019-06-27 sprendimas Nr. T-185 – Dėl Pakruojo rajono savivaldybės peticijų komisijos sudarymo ir nuostatų patvirtinimo (dabartinė redakcija nuo 2024-12-04, redakcijų 4). https://www.e-tar.lt/portal/lt/legalAct/3e21f9509c8811e9aa7dc78f3d1f2643/asr
**Cituojama:** Lietuvos Respublikos peticijų įstatymas, peticijų įstatymo; įstatymas nebegalioja nuo 2023-07-01.

**Akte parašyta:**

> nustačiusi, kad kreipimesi iškeltų reikalavimų ir pasiūlymų nagrinėjimas nepriklauso Savivaldybės tarybos kompetencijai, privalo atsakyti ar persiųsti kreipimąsi Lietuvos Respublikos peticijų įstatymo [[9 straipsnio 1 dalyje]] nurodyta tvarka;

**Registro įrašas apie cituojamą įstatymą** (https://e-tar.lt/portal/lt/legalAct/TAR.AE58B14CE98F): Lietuvos Respublikos peticijų įstatymas; būsena – negalioja; priimtas 1999-07-07; įsigaliojo 1999-10-01; nebegalioja nuo 2023-07-01.

**Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien:** registre nerasta.

`fact`:   `defect`:   pastaba:

## K-L-m-005

**Įrankio teiginys:** prižiūrimo akto tekste – įstatymas, kuris nebegalioja.
**Aktas:** Lietuvos Respublikos vyriausioji rinkimų komisija, 2020-07-23 sprendimas Nr. Sp-107 – Dėl Kazlų Rūdos ir Ukmergės rajono savivaldybių tarybų narių įgaliojimų nutrūkimo nesuėjus terminui ir šių savivaldybių tarybų narių mandatų naujiems savivaldybių tarybų nariams pripažinimo (dabartinė redakcija nuo 2020-08-12, redakcijų 2). https://www.e-tar.lt/portal/lt/legalAct/db1f09d0ccdb11ea997c9ee767e856b4/asr
**Cituojama:** Lietuvos Respublikos savivaldybių tarybų rinkimų įstatymas, savivaldybių tarybų rinkimų įstatymo; įstatymas nebegalioja nuo 2022-09-01.

**Akte parašyta:**

> Kazlų Rūdos savivaldybės tarybos narės Vidos Mildos Klimienės, išrinktos pagal Lietuvos Respublikos liberalų sąjūdžio iškeltų kandidatų sąrašą, įgaliojimus nutrūkusiais nesuėjus terminui pagal Savivaldybių tarybų rinkimų įstatymo [[88 straipsnio 1 dalies 10 punktą]];

**Registro įrašas apie cituojamą įstatymą** (https://e-tar.lt/portal/lt/legalAct/TAR.336A4B109EBC): Lietuvos Respublikos savivaldybių tarybų rinkimų įstatymas; būsena – negalioja; priimtas 1994-07-07; įsigaliojo 1994-07-13; nebegalioja nuo 2022-09-01.

**Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien:** registre nerasta.

`fact`:   `defect`:   pastaba:

## K-L-m-006

**Įrankio teiginys:** prižiūrimo akto tekste – įstatymas, kuris nebegalioja.
**Aktas:** Lazdijų rajono savivaldybės administracija, 2008-03-15 įsakymas Nr. 10V-201 – Dėl Administracinio teisės pažeidimo protokolo formos, administracinio teisės pažeidimo protokolo formos pildymo taisyklių ir įgaliojimų surašyti administracinių teisės pažeidimų protokolus (dabartinė redakcija nuo 2010-03-19, redakcijų 4). https://www.e-tar.lt/portal/lt/legalAct/SAV.510519/asr
**Cituojama:** Lietuvos Respublikos administracinių teisės pažeidimų kodeksas, administracinių teisės pažeidimų kodekso; įstatymas nebegalioja nuo 2017-01-01.

**Akte parašyta:**

> Su protokolo turiniu esu supažindintas, teisės ir pareigos, nustatytos Lietuvos Respublikos administracinių teisės pažeidimų kodekso [[272 straipsnyje]], man išaiškintos:

**Registro įrašas apie cituojamą įstatymą** (https://e-tar.lt/portal/lt/legalAct/TAR.FC2B71C84492): Lietuvos Respublikos administracinių teisės pažeidimų kodeksas; būsena – negalioja; priimtas 1984-12-13; įsigaliojo 1985-04-01; nebegalioja nuo 2017-01-01.

**Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien:** registre nerasta.

`fact`:   `defect`:   pastaba:

## K-L-m-007

**Įrankio teiginys:** prižiūrimo akto tekste – įstatymas, kuris nebegalioja.
**Aktas:** Lietuvos Respublikos švietimo ir mokslo ministerija, 2003-10-14 įsakymas Nr. ISAK-1421 – Dėl Universiteto mokslo instituto direktoriaus konkurso organizavimo ir komisijos sudarymo tvarkos (dabartinė redakcija nuo 2007-07-01, redakcijų 3). https://www.e-tar.lt/portal/lt/legalAct/TAR.25922CC982AB/asr
**Cituojama:** Lietuvos Respublikos aukštojo mokslo įstatymas, aukštojo mokslo įstatymo; įstatymas nebegalioja nuo 2009-05-12.

**Akte parašyta:**

> 47-2058) [[37 straipsnio 6 dalies]] bei Mokslo ir studijų įstatymo (Žin., 1991, Nr.

**Registro įrašas apie cituojamą įstatymą** (https://e-tar.lt/portal/lt/legalAct/TAR.E064628D5A4F): Lietuvos Respublikos aukštojo mokslo įstatymas; būsena – negalioja; priimtas 2000-03-21; įsigaliojo 2000-09-01; nebegalioja nuo 2009-05-12.

**Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien:** registre nerasta.

`fact`:   `defect`:   pastaba:

## K-L-m-008

**Įrankio teiginys:** prižiūrimo akto tekste – įstatymas, kuris nebegalioja.
**Aktas:** Lietuvos Respublikos ryšių reguliavimo tarnyba, 2006-07-17 įsakymas Nr. 1V-818 – Dėl ūkio subjekto TEO LT, AB, turinčio didelę įtaką Didmeninės atsietos prieigos (įskaitant iš dalies atsietą prieigą) prie vietinės metalinės vytos poros linijos ir dalinės vietinės metalinės vytos p (dabartinė redakcija nuo 2010-12-11, redakcijų 4). https://www.e-tar.lt/portal/lt/legalAct/TAR.83B71458F386/asr
**Cituojama:** Lietuvos Respublikos telekomunikacijų įstatymas, telekomunikacijų įstatymo; įstatymas nebegalioja nuo 2004-05-01.

**Akte parašyta:**

> 1-11) nustatytus Telekomunikacijų įstatymo [[11, 12, 13, 14, 15, 16, 21, 22, 24 straipsniuose]] nurodytus įpareigojimus, Ryšių reguliavimo tarnybos prie Lietuvos Respublikos Vyriausybės direktoriaus 2002 m.

**Registro įrašas apie cituojamą įstatymą** (https://e-tar.lt/portal/lt/legalAct/TAR.027489452776): Lietuvos Respublikos telekomunikacijų įstatymas; būsena – negalioja; priimtas 1998-06-09; įsigaliojo 1998-08-01; nebegalioja nuo 2004-05-01.

**Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien:** registre nerasta.

`fact`:   `defect`:   pastaba:

## K-L-m-009

**Įrankio teiginys:** prižiūrimo akto tekste – įstatymas, kuris nebegalioja.
**Aktas:** Lietuvos Respublikos ekonomikos ir inovacijų ministerija, 2022-09-22 įsakymas Nr. 4-1004 – Dėl Skatinamosios finansinės priemonės „Tiesioginės paskolos nuo karo nukentėjusiems verslo subjektams“ schemos patvirtinimo (dabartinė redakcija nuo 2023-04-06, redakcijų 3). https://www.e-tar.lt/portal/lt/legalAct/61b126a03a3911edbc04912defe897d1/asr
**Cituojama:** Lietuvos Respublikos įmonių grupių konsoliduotosios atskaitomybės įstatymas, įmonių grupių konsoliduotosios atskaitomybės įstatymo; įstatymas nebegalioja nuo 2024-07-01.

**Akte parašyta:**

> Jei paskolos gavėjas priklauso įmonių grupei, kaip tai apibrėžta Lietuvos Respublikos įmonių grupių konsoliduotosios atskaitomybės įstatymo [[3 straipsnio 1 dalyje]], valstybės įmonei Registrų centrui turi būti pateiktas įmonių grupės konsoliduotųjų finansinių ataskaitų už paskutiniuosius trejus finansinius metus ar trumpesnį terminą (jei paskolos gavėjas veikia trumpiau nei trejus  …

**Registro įrašas apie cituojamą įstatymą** (https://e-tar.lt/portal/lt/legalAct/TAR.AB44F084071E): Lietuvos Respublikos įmonių grupių konsoliduotosios atskaitomybės įstatymas; būsena – negalioja; priimtas 2001-11-06; įsigaliojo 2004-01-01; nebegalioja nuo 2024-07-01.

**Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien:** registre nerasta.

`fact`:   `defect`:   pastaba:

## K-L-m-010

**Įrankio teiginys:** prižiūrimo akto tekste – įstatymas, kuris nebegalioja.
**Aktas:** Šilalės rajono savivaldybės taryba, 2013-01-31 sprendimas Nr. T1-10 – Dėl Įpareigojimo išklausyti bendravimo su vaikais tobulinimo kursus tėvams (globėjams, rūpintojams) Šilalės rajono savivaldybėje vykdymo tvarkos aprašo patvirtinimo (dabartinė redakcija nuo 2015-01-01, redakcijų 2). https://www.e-tar.lt/portal/lt/legalAct/SAV.507309/asr
**Cituojama:** Lietuvos Respublikos administracinių teisės pažeidimų kodeksas, administracinių teisės pažeidimų kodekso; įstatymas nebegalioja nuo 2017-01-01.

**Akte parašyta:**

> 1-1) [[181 ir 1811 straipsniuose]] numatytus administracinius teisės pažeidimus įpareigojo išklausyti kursus, rengimo užtikrinimą, vykdymą ir apmokėjimą Šilalės rajono savivaldybėje.

**Registro įrašas apie cituojamą įstatymą** (https://e-tar.lt/portal/lt/legalAct/TAR.FC2B71C84492): Lietuvos Respublikos administracinių teisės pažeidimų kodeksas; būsena – negalioja; priimtas 1984-12-13; įsigaliojo 1985-04-01; nebegalioja nuo 2017-01-01.

**Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien:** registre nerasta.

`fact`:   `defect`:   pastaba:

## K-L-m-011

**Įrankio teiginys:** prižiūrimo akto tekste – įstatymas, kuris nebegalioja.
**Aktas:** Radviliškio rajono savivaldybės taryba, 2003-06-05 sprendimas Nr. T-23 – Dėl Radviliškio rajono savivaldybės tarybos veiklos reglamento (dabartinė redakcija nuo 2004-01-30, redakcijų 3). https://www.e-tar.lt/portal/lt/legalAct/SAV.500055/asr
**Cituojama:** Lietuvos Respublikos savivaldybių tarybų rinkimų įstatymas, savivaldybių tarybų rinkimų įstatymo; įstatymas nebegalioja nuo 2022-09-01.

**Akte parašyta:**

> … liojimų paskutinės dienos, kuri nustatoma vadovaujantis Lietuvos Respublikos Konstitucijos 119 straipsniu, o jeigu rinkimai vyko naujai įsteigtoje savivaldybėje arba savivaldybėje, kurioje buvo įvestas tiesioginis valdymas ar buvo surengti pakartotiniai rinkimai Savivaldybių tarybų rinkimų įstatymo [[85 straipsnyje]] numatytu atveju, – ne vėliau kaip per dvi savaites po rinkimų rezultatų paskelbimo.

**Registro įrašas apie cituojamą įstatymą** (https://e-tar.lt/portal/lt/legalAct/TAR.336A4B109EBC): Lietuvos Respublikos savivaldybių tarybų rinkimų įstatymas; būsena – negalioja; priimtas 1994-07-07; įsigaliojo 1994-07-13; nebegalioja nuo 2022-09-01.

**Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien:** registre nerasta.

`fact`:   `defect`:   pastaba:

## K-L-m-012

**Įrankio teiginys:** prižiūrimo akto tekste – įstatymas, kuris nebegalioja.
**Aktas:** Valstybės įmonė Registrų centras, 2024-03-28 įsakymas Nr. VE-176 (1.3 E) – Dėl Nekilnojamojo turto ir žemės mokesčių mokėtojų prašymų nagrinėjimo komisijos darbo reglamento patvirtinimo (dabartinė redakcija nuo 2026-01-01, redakcijų 2). https://www.e-tar.lt/portal/lt/legalAct/630d2170ecfd11ee9f5b8ffa077f9188/asr
**Cituojama:** Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas, turto ir verslo vertinimo pagrindų įstatymo; įstatymas nebegalioja nuo 2026-05-01.

**Akte parašyta:**

> Priežiūros tarnyba pateikia išvadą, kad ataskaita atitinka Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymo [[22 straipsnyje]] ir Turto ir verslo vertinimo metodikoje nustatytus reikalavimus.

**Registro įrašas apie cituojamą įstatymą** (https://e-tar.lt/portal/lt/legalAct/TAR.278D4FD8E838): Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas; būsena – negalioja; priimtas 1999-05-25; įsigaliojo 1999-07-01; nebegalioja nuo 2026-05-01.

**Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien:** registre nerasta.

`fact`:   `defect`:   pastaba:

## K-L-m-013

**Įrankio teiginys:** prižiūrimo akto tekste – įstatymas, kuris nebegalioja.
**Aktas:** Pagėgių savivaldybės taryba, 2019-06-25 sprendimas Nr. T-101 – Dėl Pagėgių savivaldybės peticijų komisijos nuostatų patvirtinimo (dabartinė redakcija nuo 2025-04-04, redakcijų 2). https://www.e-tar.lt/portal/lt/legalAct/7612377097de11e9ae2e9d61b1f977b3/asr
**Cituojama:** Lietuvos Respublikos peticijų įstatymas, peticijų įstatymo; įstatymas nebegalioja nuo 2023-07-01.

**Akte parašyta:**

> Sprendimo nepripažinti kreipimosi peticija ar atsisakymo priimti peticiją nagrinėti apskundimo tvarka ir terminai nustatyti Lietuvos Respublikos peticijų įstatymo [[10 straipsnyje]].

**Registro įrašas apie cituojamą įstatymą** (https://e-tar.lt/portal/lt/legalAct/TAR.AE58B14CE98F): Lietuvos Respublikos peticijų įstatymas; būsena – negalioja; priimtas 1999-07-07; įsigaliojo 1999-10-01; nebegalioja nuo 2023-07-01.

**Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien:** registre nerasta.

`fact`:   `defect`:   pastaba:

## K-L-m-014

**Įrankio teiginys:** prižiūrimo akto tekste – įstatymas, kuris nebegalioja.
**Aktas:** Teisėjų taryba, 2015-12-18 nutarimas Nr. 13P-157-(7.1.2) – Dėl Administravimo teismuose nuostatų patvirtinimo (dabartinė redakcija nuo 2026-06-01, redakcijų 8). https://www.e-tar.lt/portal/lt/legalAct/50eb0d40a8a511e5be7fbe3f919a1ebe/asr
**Cituojama:** Lietuvos Respublikos administracinių teisės pažeidimų kodeksas, administracinių teisės pažeidimų kodekso; įstatymas nebegalioja nuo 2017-01-01.

**Akte parašyta:**

> Naudojimasis Lietuvos Respublikos administracinių teisės pažeidimų kodekso (toliau – ATPK) [[282 straipsnio 3 dalyje]] ar Lietuvos Respublikos administracinių nusižengimų kodekso (toliau – ANK) 631 straipsnio 2 dalyje numatyta galimybe pratęsti bylų nagrinėjimo terminus;

**Registro įrašas apie cituojamą įstatymą** (https://e-tar.lt/portal/lt/legalAct/TAR.FC2B71C84492): Lietuvos Respublikos administracinių teisės pažeidimų kodeksas; būsena – negalioja; priimtas 1984-12-13; įsigaliojo 1985-04-01; nebegalioja nuo 2017-01-01.

**Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien:** registre nerasta.

`fact`:   `defect`:   pastaba:

## K-L-m-015

**Įrankio teiginys:** prižiūrimo akto tekste – įstatymas, kuris nebegalioja.
**Aktas:** Lietuvos Respublikos Vyriausybė, 2006-10-17 nutarimas Nr. 1020 – Dėl Lietuvos Respublikos Vyriausybės 2006–2008 metų programos įgyvendinimo priemonių patvirtinimo (dabartinė redakcija nuo 2008-11-14, redakcijų 9). https://www.e-tar.lt/portal/lt/legalAct/TAR.B177F284D0AB/asr
**Cituojama:** Lietuvos Respublikos gyventojų santaupų atkūrimo įstatymas, gyventojų santaupų atkūrimo įstatymo; įstatymas nebegalioja nuo 2011-08-01.

**Akte parašyta:**

> Už AB „Mažeikių nafta“ akcijų pardavimą gautas lėšas panaudoti gyventojų santaupoms atkurti ir su tuo susijusioms išlaidoms padengti: su visomis Lietuvos Respublikos gyventojų santaupų atkūrimo įstatymo [[6 straipsnyje]] nustatytomis indėlininkų grupėmis atsiskaityti

**Registro įrašas apie cituojamą įstatymą** (https://e-tar.lt/portal/lt/legalAct/TAR.4977D85DEA99): Lietuvos Respublikos gyventojų santaupų atkūrimo įstatymas; būsena – negalioja; priimtas 1997-06-05; įsigaliojo 1997-06-20; nebegalioja nuo 2011-08-01.

**Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien:** registre nerasta.

`fact`:   `defect`:   pastaba:

## K-L-m-016

**Įrankio teiginys:** prižiūrimo akto tekste – įstatymas, kuris nebegalioja.
**Aktas:** Lietuvos Respublikos Vyriausybė, 1998-04-30 nutarimas Nr. 521 – Dėl akcinės bendrovės Lietuvos valstybinio komercinio banko likvidavimo (dabartinė redakcija nuo 1999-01-16, redakcijų 2). https://www.e-tar.lt/portal/lt/legalAct/TAR.03A84D7D7DDF/asr
**Cituojama:** Lietuvos Respublikos komercinių bankų įstatymas, komercinių bankų įstatymo; įstatymas nebegalioja nuo 2004-05-01.

**Akte parašyta:**

> derinti Valstybinio komercinio banko visuotinio akcininkų susirinkimo sprendimus pagal Lietuvos Respublikos komercinių bankų įstatymo [[39 straipsnio 4 dalies 3 punkto]] reikalavimus.

**Registro įrašas apie cituojamą įstatymą** (https://e-tar.lt/portal/lt/legalAct/TAR.A52415BA2085): Lietuvos Respublikos komercinių bankų įstatymas; būsena – negalioja; priimtas 1994-12-21; įsigaliojo 1995-01-05; nebegalioja nuo 2004-05-01.

**Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien:** registre nerasta.

`fact`:   `defect`:   pastaba:

## K-L-m-017

**Įrankio teiginys:** prižiūrimo akto tekste – įstatymas, kuris nebegalioja.
**Aktas:** Lietuvos Respublikos kultūros ministerija, 2008-02-11 įsakymas Nr. ĮV-82 – Dėl įgaliojimų surašyti administracinių teisės pažeidimų protokolus, Administracinio teisės pažeidimo protokolo formos ir Administracinio teisės pažeidimo protokolo surašymo taisyklių patvirtinimo (dabartinė redakcija nuo 2012-04-25, redakcijų 2). https://www.e-tar.lt/portal/lt/legalAct/TAR.683910B32E9E/asr
**Cituojama:** Lietuvos Respublikos administracinių teisės pažeidimų kodeksas, administracinių teisės pažeidimų kodekso; įstatymas nebegalioja nuo 2017-01-01.

**Akte parašyta:**

> Su administracinio teisės pažeidimo protokolu susipažinau ir jo 1 egzempliorių gavau, man išaiškintos teisės ir pareigos, numatytos Lietuvos Respublikos administracinių teisės pažeidimų kodekso [[272 straipsnyje]].

**Registro įrašas apie cituojamą įstatymą** (https://e-tar.lt/portal/lt/legalAct/TAR.FC2B71C84492): Lietuvos Respublikos administracinių teisės pažeidimų kodeksas; būsena – negalioja; priimtas 1984-12-13; įsigaliojo 1985-04-01; nebegalioja nuo 2017-01-01.

**Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien:** registre nerasta.

`fact`:   `defect`:   pastaba:

## K-L-m-018

**Įrankio teiginys:** prižiūrimo akto tekste – įstatymas, kuris nebegalioja.
**Aktas:** LIETUVOS RESPUBLIKOS AUKŠČIAUSIOJI TARYBA, 1992-07-23 nutarimas Nr. I-2786 – Dėl Šalčininkų ir Vilniaus rajonų savivaldybių tarybų rinkimų paskyrimo (dabartinė redakcija nuo 1992-12-01, redakcijų 3). https://www.e-tar.lt/portal/lt/legalAct/TAR.6105667F54BC/asr
**Cituojama:** Lietuvos Respublikos vietos savivaldos pagrindų įstatymas, vietos savivaldos pagrindų įstatymo; įstatymas nebegalioja nuo 1995-03-26.

**Akte parašyta:**

> Pagal Lietuvos Respublikos vietinių liaudies deputatų tarybų deputatų rinkimų įstatymo 14 straipsnį ir Lietuvos Respublikos vietos savivaldos pagrindų įstatymo [[28 straipsnį]], pasibaigus tiesioginio valdymo terminui, paskirti rinkimus į Vilniaus ir Šalčininkų rajonų savivaldybių tarybas 1992 m.

**Registro įrašas apie cituojamą įstatymą** (https://e-tar.lt/portal/lt/legalAct/TAR.55DFA8DB5C3E): Lietuvos Respublikos vietos savivaldos pagrindų įstatymas; būsena – negalioja; priimtas 1990-02-12; įsigaliojo 1990-03-24; nebegalioja nuo 1995-03-26.

**Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien:** registre nerasta.

`fact`:   `defect`:   pastaba:

## K-L-m-019

**Įrankio teiginys:** prižiūrimo akto tekste – įstatymas, kuris nebegalioja.
**Aktas:** Ryšių reguliavimo tarnyba prie Lietuvos Respublikos Vyriausybės, 2002-12-05 įsakymas Nr. 170 – Dėl didelę įtaką viešojo fiksuoto telefono ryšio paslaugų ir tinklų rinkoje turinčių ūkio subjektų (dabartinė redakcija nuo 2006-01-26, redakcijų 3). https://www.e-tar.lt/portal/lt/legalAct/TAR.9175CB83D6ED/asr
**Cituojama:** Lietuvos Respublikos telekomunikacijų įstatymas, telekomunikacijų įstatymo; įstatymas nebegalioja nuo 2004-05-01.

**Akte parašyta:**

> Pakeičia nustatytą Telekomunikacijų įstatymo [[12 straipsnyje]] nurodytą įpareigojimą tokia apimtimi, kiek jie yra susiję didmeninės plačiajuosčio ryšio prieigos teikimu (likusia apimtimi Telekomunikacijų įstatymo pagrindu nustatyti įpareigojimai lieka galioti pagal Elektroninių ryš …

**Registro įrašas apie cituojamą įstatymą** (https://e-tar.lt/portal/lt/legalAct/TAR.027489452776): Lietuvos Respublikos telekomunikacijų įstatymas; būsena – negalioja; priimtas 1998-06-09; įsigaliojo 1998-08-01; nebegalioja nuo 2004-05-01.

**Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien:** registre nerasta.

`fact`:   `defect`:   pastaba:

## K-L-m-020

**Įrankio teiginys:** prižiūrimo akto tekste – įstatymas, kuris nebegalioja.
**Aktas:** Lietuvos Respublikos vidaus reikalų ministerija, 2000-02-17 įsakymas Nr. 88 – Dėl Policijos komisariatų areštinių veiklos nuostatų (dabartinė redakcija nuo 2015-01-08, redakcijų 3). https://www.e-tar.lt/portal/lt/legalAct/TAR.DA14BA090407/asr
**Cituojama:** Lietuvos Respublikos administracinių teisės pažeidimų kodeksas, administracinių teisės pažeidimų kodekso; įstatymas nebegalioja nuo 2017-01-01.

**Akte parašyta:**

> asmens, pažeidusio Administracinių teisės pažeidimų kodekso [[174, 1887 straipsnių]] reikalavimus, sulaikymo protokolas, patvirtintas vyriausiojo policijos komisariato (policijos komisariato) vadovo ar rašytiniu įsakymu įgalioto policijos pareigūno;

**Registro įrašas apie cituojamą įstatymą** (https://e-tar.lt/portal/lt/legalAct/TAR.FC2B71C84492): Lietuvos Respublikos administracinių teisės pažeidimų kodeksas; būsena – negalioja; priimtas 1984-12-13; įsigaliojo 1985-04-01; nebegalioja nuo 2017-01-01.

**Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien:** registre nerasta.

`fact`:   `defect`:   pastaba:

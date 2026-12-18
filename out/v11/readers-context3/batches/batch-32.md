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

## Lietuvos Respublikos bankų įstatymas
Citing article, long: the part in question whole, the rest shortened:
97 straipsnis. Netekę galios įstatymai
Įsigaliojus šiam Įstatymui, netenka galios:
>>> 1) Lietuvos Respublikos komercinių bankų įstatymas (Žin., 1995, Nr. 2-33);
>>> 2) Lietuvos Respublikos įstatymas „Dėl Lietuvos Respublikos komercinių bankų įstatymo papildymo“ (Žin., 1995, Nr. 107-2411);
3) Lietuvos Respublikos komercinių bankų įstatymo 34 straipsnio pakeitimo ir papildymo įstatymas (Žin., 1996, Nr. 19-495);
4) Lietuvos Respublikos komercinių bankų įstatymo 40 ir 47 straipsnių pakeitimo įstatymas (Žin., 1996, Nr. 41-989);
5) Lietuvos Respublikos komercinių bankų įstatymo 2, 6, 7, 10, 11, 14 straipsnių pakeitimo ir papildymo įstatymas (Žin., 1996, Nr. 57-1337);
6) Lietuvos Respublikos komercinių bankų įstatymo 34 ir 40 straipsnių pakeitimo ir papildymo įstatymas (Žin., 1996, Nr. 65-1535);
7) Lietuvos Respublikos komercinių bankų įstatymo 37 straipsnio papildymo įstatymas (Žin., 1996, Nr. 105-2397);
8) Lietuvos Respublikos komercinių bankų įstatymo 30 straipsnio papildymo įstatymas (Žin., 1997, Nr. 33-811);
9) Lietuvos Respublikos komercinių bankų įstatymo 31 straipsnio pakeitimo įstatymas (Žin., 1997, Nr. 64-1504);
>>> 10) Lietuvos Respublikos komercinių bankų įstatymo papildymo 53^(1) straipsniu ir 17, 37, 39, 40, 53, 54 straipsnių pakeitimo įstatymas (Žin., 1997, Nr. 66-1595);
11) Lietuvos Respublikos komercinių bankų įstatymo 6 straipsnio pakeitimo įstatymas (Žin., 1997, Nr. 84-2092);
12) Lietuvos Respublikos komercinių bankų įstatymo 28 straipsnio pakeitimo įstatymas (Žin., 1997, Nr. 117-3004);
13) Lietuvos Respublikos komercinių bankų įstatymo 6, 53, 54 straipsnių pakeitimo ir papildymo įstatymas (Žin., 1999, Nr. 66-2119);
14) Lietuvos Respublikos komercinių bankų įstatymo 6 straipsnio pakeitimo įstatymas (Žin., 2000, Nr. 28-768);
15) Lietuvos Respublikos komercinių bankų įstatymo 6, 26 straipsnių papildymo įstatymas (Žin., 2000, Nr. 29-804);
16) Lietuvos Respublikos komercinių bankų įstatymo 6, 7, 8 ir 34 straipsnių pakeitimo įstatymas (Žin., 2000, Nr. 61-1836);
17) Lietuvos Respublikos komercinių bankų įstatymo 2, 6, 7, 14, 18, 24, 27, 33, 34 straipsnių pakeitimo įstatymas (Žin., 2001, Nr. 16-492);
18) Lietuvos Respublikos komercinių bankų įstatymo 40 ir 47 straipsnių pakeitimo įstatymas (Žin., 2001, Nr. 21-695);
19) Lietuvos Respublikos komercinių bankų įstatymo 53 straipsnio pakeitimo įstatymas (Žin., 2001, Nr. 23-761);
20) Lietuvos Respublikos komercinių bankų įstatymo 6 ir 8 straipsnių pakeitimo įstatymas (Žin., 2001, Nr. 28-896);
21) Lietuvos Respublikos komercinių bankų įstatymo 10 ir 11 straipsnių pakeitimo įstatymas (Žin., 2001, Nr. 39-1354);
22) Lietuvos Respublikos komercinių bankų įstatymo 44, 46, 47, 53, 53^(1) straipsnių pakeitimo ir 50, 51, 52 straipsnių pripažinimo netekusiais galios įstatymas (Žin., 20 […]
23) Lietuvos Respublikos komercinių bankų įstatymo 54 straipsnio pakeitimo įstatymas (Žin., 2002, Nr. 13-476);
24) Lietuvos Respublikos komercinių bankų įstatymo 31 straipsnio pakeitimo įstatymas (Žin., 2002, Nr. 33-1253);
25) Lietuvos Respublikos komercinių bankų įstatymo 54 straipsnio pakeitimo įstatymo 1 straipsnio pakeitimo įstatymas (Žin., 2002, Nr. 65-2637);
26) Lietuvos Respublikos komercinių bankų įstatymo 53 straipsnio pakeitimo įstatymas (Žin., 2002, Nr. 65-2638);
27) Lietuvos Respublikos komercinių bankų įstatymo 14 straipsnio pakeitimo įstatymas (Žin., 2003, Nr. 38-1691);
28) Lietuvos Respublikos komercinių bankų įstatymo 46 straipsnio papildymo įstatymas (Žin., 2003, Nr. 61-2756);
29) Lietuvos Respublikos komercinių bankų įstatymo 34 straipsnio pakeitimo įstatymas (Žin., 2004, Nr. 4-50).
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
LAIKINAI EINANTIS
RESPUBLIKOS PREZIDENTO PAREIGAS ARTŪRAS PAULAUSKAS
Lietuvos Respublikos
bankų įstatymo
priedas
ĮGYVENDINAMI EUROPOS SĄJUNGOS TEISĖS AKTAI
1. 1986 m. gruodžio 8 d. Tarybos Direktyva 86/635/EEB dėl bankų ir kitų finansų įstaigų metinės finansinės atskaitomybės ir konsoliduotos finansinės atskaitomybės su paskutiniais pakeitimais, padarytais 2006 m. birželio 14 d. Europos Parlamento ir Tarybos direktyva 2006/46/EB.
2. 1989 m. vasario 13 d. Tarybos Direktyva 89/117/EEB dėl valstybėje narėje įsteigtų kredito ir finansų įstaigų, kurių pagrindinės buveinės yra kitoje valstybėje narėje,  […]
3. 2001 m. balandžio 4 d. Europos Parlamento ir Tarybos direktyva 2001/24/EB dėl kredito įstaigų reorganizavimo ir likvidavimo su paskutiniais pakeitimais, padarytais 201 […]
4. 2009 m. rugsėjo 16 d. Europos Parlamento ir Tarybos reglamentas (EB) Nr. 1060/2009 dėl kredito reitingų agentūrų su paskutiniais pakeitimais, padarytais 2013 m. gegužė […]
5. 2013 m. birželio 26 d. Europos Parlamento ir Tarybos direktyva 2013/36/ES dėl galimybės verstis kredito įstaigų veikla ir dėl riziką ribojančios kredito įstaigų prieži […]
6. 2014 m. balandžio 16 d. Europos Parlamento ir Tarybos direktyva 2014/49/ES dėl indėlių garantijų sistemų.
7. 2014 m. gegužės 15 d. Europos Parlamento ir Tarybos direktyva 2014/59/ES, kuria nustatoma kredito įstaigų ir investicinių įmonių gaivinimo ir pertvarkymo sistema ir […]
8. 2014 m. lapkričio 26 d. Europos Parlamento ir Tarybos reglamentas (ES) Nr. 1286/2014 dėl mažmeninių investicinių produktų paketų ir draudimo principu pagrįstų investic […]
9. 2022 m. gruodžio 14 d. Europos Parlamento ir Tarybos direktyva (ES) 2022/2556, kuria iš dalies keičiamos direktyvos 2009/65/EB, 2009/138/EB, 2011/61/ES, 2013/36/ES, 20 […]
10. 2022 m. gruodžio 14 d. Europos Parlamento ir Tarybos reglamentas (ES) 2022/2554 dėl skaitmeninės veiklos atsparumo finansų sektoriuje, kuriuo iš dalies keičiami regla […]
11. 2024 m. lapkričio 27 d. Europos Parlamento ir Tarybos reglamentas (ES) 2024/3005 dėl reitingavimo pagal aplinkos, socialinius ir valdymo (ASV) kriterijus veiklos skai […]
Priedo pakeitimai:
Priedo pakeitimai:
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
ANTSTOLIŲ ĮSTATYMO, NOTARIATO ĮSTATYMO, BANKŲ ĮSTATYMO, CENTRINĖS KREDITO UNIJOS ĮSTATYMO PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja nuo 2005 m. sausio 1 d.
2.
Lietuvos Respublikos Seimas, Įstatymas
BANKŲ ĮSTATYMO 2, 14, 20, 46, 53, 55, 65, 69, 72, 90, 91, 92 STRAIPSNIŲ IR PRIEDO PAKEITIMO ĮSTATYMAS
3.
Lietuvos Respublikos Seimas, Įstatymas
BANKŲ ĮSTATYMO 2, 9, 21, 40, 55, 57, 58, 59, 64 STRAIPSNIŲ IR PRIEDO PAKEITIMO IR PAPILDYMO ĮSTATYMAS
4.
Lietuvos Respublikos Seimas, Įstatymas
BANKŲ ĮSTATYMO 62 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2008 m. rugsėjo 1 d.
5.
Lietuvos Respublikos Seimas, Įstatymas
BANKŲ ĮSTATYMO 2, 5, 8, 17, 23, 24, 25, 26, 34, 66 STRAIPSNIŲ BEI PRIEDO PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Iki šio Įstatymo įsigaliojimo priežiūros institucijai paduoti prašymai dėl sutikimo įsigyti banko kvalifikuotąją įstatinio kapitalo ir (arba) balsavimo teisių dalį nagrin […]
6.
Lietuvos Respublikos Seimas, Įstatymas
FINANSINIO TVARUMO ĮSTATYMAS
Bankų įstatymo taikymo nusakymas
Kai valstybė įsigyja banko akcijas ar jas paima visuomenės poreikiams, Bankų įstatymo 5 straipsnio 2–8 dalių, 23 straipsnio 1 dalies, 24, 25 straipsnių ir 41 straipsnio 4 […]
7.
Lietuvos Respublikos Seimas, Įstatymas
BANKŲ ĮSTATYMO 73 STRAIPSNIO IR PRIEDO PAPILDYMO ĮSTATYMAS
Šis įstatymas įsigalioja 2010 m. gruodžio 31 d.
8.
Lietuvos Respublikos Seimas, Įstatymas
BANKŲ ĮSTATYMO 2 IR 4 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
9.
Lietuvos Respublikos Seimas, Įstatymas
BANKŲ ĮSTATYMO 5 IR 9 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
10.
Lietuvos Respublikos Seimas, Įstatymas
BANKŲ ĮSTATYMO 38, 39, 40, 41, 44, 48, 54, 56, 58, 59, 60, 61, 64, 65, 67, 87 STRAIPSNIŲ, DEVINTOJO SKIRSNIO PAVADINIMO, ĮSTATYMO PRIEDO PAKEITIMO IR PAPILDYMO BEI ĮSTATY […]
11.
Lietuvos Respublikos Seimas, Įstatymas
BANKŲ ĮSTATYMO 56 STRAIPSNIO PAPILDYMO ĮSTATYMAS
12.
Lietuvos Respublikos Seimas, Įstatymas
BANKŲ ĮSTATYMO 10, 23, 72, 76, 85 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO, ĮSTATYMO PAPILDYMO 76(1) STRAIPSNIU IR 28, 29 STRAIPSNIŲ PRIPAŽINIMO NETEKUSIAIS GALIOS ĮSTATYMAS
13.
Lietuvos Respublikos Seimas, Įstatymas
BANKŲ ĮSTATYMO 8, 25, 59, 65 IR 72 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2012 m. sausio 1 d.
14.
Lietuvos Respublikos Seimas, Įstatymas
BANKŲ ĮSTATYMO 1, 2, 4, 14, 40, 48, 49, 85 STRAIPSNIŲ IR PRIEDO PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2012 m. sausio 1 d.
15.
Lietuvos Respublikos Seimas, Įstatymas
BANKŲ ĮSTATYMO 2, 9, 59, 64, 65, 70(1), 71 STRAIPSNIŲ IR PRIEDO PAKEITIMO IR PAPILDYMO ĮSTATYMAS
Šis įstatymas įsigalioja 2012 m. sausio 1 d.
16.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS BANKŲ ĮSTATYMO NR. IX-2085 85 STRAIPSNIO PAKEITIMO ĮSTATYMAS
17.
Lietuvos Respublikos Seimas, Įstatymas
LIETUVOS RESPUBLIKOS BANKŲ ĮSTATYMO NR. IX-2085 3 STRAIPSNIO PAKEITIMO ĮSTATYMAS
Šis įstatymas įsigalioja 2014 m. lapkričio 1 d.
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos bankų įstatymo Nr. IX-2085 85 straipsnio pakeitimo įstatymas
2.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos bankų įstatymo Nr. IX-2085 74 straipsnio ir priedo pakeitimo įstatymas
3.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos bankų įstatymo Nr. IX-2085 2, 3, 4, 5, 9, 10, 11, 12, 13, 14, 15, 16, 17, 19, 20, 21, 22, 23, 24, 34, 35, 36, 40, 44, 48, 52, 53, 57, 59, 61, 64, 65, […]
4.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos bankų įstatymo Nr. IX-2085 1, 9, 23, 34, 64, 66 ir 71 straipsnių pakeitimo įstatymas
5.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos bankų įstatymo Nr. IX-2085 55 straipsnio pakeitimo įstatymas
6.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos bankų įstatymo Nr. IX-2085 2, 10, 61, 62, 67, 71, 72, 73, 75, 76, 77, 83, 84, 85, 87 straipsnių, priedo pakeitimo, Įstatymo papildymo 36-1, 75-1, 75- […]
7.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos bankų įstatymo Nr. IX-2085 24 straipsnio pakeitimo įstatymas
8.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos bankų įstatymo Nr. IX-2085 55, 64 straipsnių pakeitimo ir Įstatymo papildymo 56-1 straipsniu įstatymas
9.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos bankų įstatymo Nr. IX-2085 15 straipsnio pakeitimo įstatymas
10.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos bankų įstatymo Nr. IX-2085 2, 4, 9 ir 40 straipsnių pakeitimo įstatymas
11.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos bankų įstatymo Nr. IX-2085 36, 62 ir 63 straipsnių pakeitimo įstatymas
12.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos bankų įstatymo Nr. IX-2085 73 straipsnio pakeitimo įstatymas
13.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos bankų įstatymo Nr. IX-2085 16 ir 34 straipsnių pakeitimo įstatymas
14.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos bankų įstatymo Nr. IX-2085 56, 72 ir 77 straipsnių pakeitimo įstatymas
15.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos bankų įstatymo Nr. IX-2085 2, 9, 15, 34, 35, 59, 62, 64, 65, 67, 69, 70-1, 72, 73, 74, 75-1 straipsnių, priedo pakeitimo ir 65-1, 66, 68, 68-1 straip […]
16.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos bankų įstatymo Nr. IX-2085 56, 72 ir 77 straipsnių pakeitimo įstatymo Nr. XIII-1098 1 ir 2 straipsnių pakeitimo įstatymas
17.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos bankų įstatymo Nr. IX-2085 55 straipsnio pakeitimo ir 56-1 straipsnio pripažinimo netekusiu galios įstatymas
18.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos bankų įstatymo Nr. IX-2085 2, 87 straipsnių ir priedo pakeitimo įstatymas
19.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos bankų įstatymo Nr. IX-2085 83, 85, 86, 87 straipsnių pakeitimo ir Įstatymo papildymo 85-1 straipsniu įstatymas
20.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos bankų įstatymo Nr. IX-2085 9, 10, 19 ir 22 straipsnių pakeitimo įstatymas
21.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos bankų įstatymo Nr. IX-2085 67 ir 73 straipsnių pakeitimo įstatymas
22.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos bankų įstatymo Nr. IX-2085 papildymo dešimtuoju-1 skirsniu ir 79, 81 straipsnių pakeitimo, 80 straipsnio pripažinimo netekusiu galios įstatymas
23.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos bankų įstatymo Nr. IX-2085 2, 9, 16, 48, 52, 57, 59, 67, 70-1, 72, 87 straipsnių, priedo pakeitimo ir Įstatymo papildymo 70-3 straipsniu įstatymas
24.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos bankų įstatymo Nr. IX-2085 9, 10 ir 73 straipsnių pakeitimo įstatymas
25.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos bankų įstatymo Nr. IX-2085 78 ir 83 straipsnių pakeitimo įstatymas
26.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos bankų įstatymo Nr. IX-2085 10, 34, 77-1, 84, 85 ir 87 straipsnių pakeitimo įstatymas
27.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos bankų įstatymo Nr. IX-2085 16, 52, 58 ir 67 straipsnių pakeitimo įstatymas
28.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos bankų įstatymo Nr. IX-2085 4 straipsnio ir priedo pakeitimo įstatymas
29.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos bankų įstatymo Nr. IX-2085 2, 60, 63, 69, 73 straipsnių ir priedo pakeitimo įstatymas
30.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos bankų įstatymo Nr. IX-2085 2, 9, 10, 16, 19, 25, 34, 48, 52, 53, 57, 58, 59, 61, 62, 67, 69, 72, 73, 74, 81 straipsnių, priedo pakeitimo ir Įstatymo  […]
31.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos bankų įstatymo Nr. IX-2085 73, 75-1 straipsnių ir priedo pakeitimo įstatymas
32.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos bankų įstatymo Nr. IX-2085 67 straipsnio ir priedo pakeitimo įstatymas

### 7370a37914e3
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2004-05-01: Lietuvos Respublikos komercinių bankų įstatymas
Register: the cited law is not in force since 2004-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos komercinių bankų įstatymas; būsena – negalioja; priimtas 1994-12-21; įsigaliojo 1995-01-05; nebegalioja nuo 2004-05-01 (https://e-tar.lt/portal/lt/legalAct/TAR.A52415BA2085). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos bankų įstatymas

### 0d5ac66bc0fe
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2004-05-01: Lietuvos Respublikos komercinių bankų įstatymas
Register: the cited law is not in force since 2004-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos komercinių bankų įstatymas; būsena – negalioja; priimtas 1994-12-21; įsigaliojo 1995-01-05; nebegalioja nuo 2004-05-01 (https://e-tar.lt/portal/lt/legalAct/TAR.A52415BA2085). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos bankų įstatymas

### 180424c2bf7b
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2004-05-01: Lietuvos Respublikos komercinių bankų įstatymas
Register: the cited law is not in force since 2004-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos komercinių bankų įstatymas; būsena – negalioja; priimtas 1994-12-21; įsigaliojo 1995-01-05; nebegalioja nuo 2004-05-01 (https://e-tar.lt/portal/lt/legalAct/TAR.A52415BA2085). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos bankų įstatymas

---

## Lietuvos Respublikos vartotojų teisių apsaugos  įstatymas
Citing article, whole:
39^3 straipsnis. Europos taisymo informacijos forma
1. Taisytojas gali pateikti vartotojui Europos taisymo informacijos formą (toliau – Forma). Jei, prieš sudarant taisymo paslaugų sutartį, vartotojas pateikia prašymą išduoti Formą, taisytojas turi ją pateikti per pagrįstą laikotarpį nuo prašymo gavimo dienos. Forma turi būti pateikiama patvariojoje laikmenoje. Formą tvirtina teisingumo ministras.
2. Forma vartotojui turi būti pateikiama nemokamai. Jei prekės trūkumo pobūdžiui, taisymo rūšiai nustatyti ir taisymo kainai apskaičiuoti reikalinga diagnostikos paslauga, įskaitant prekės apžiūrą jos buvimo vietoje ar nuotolinę jos apžiūrą, taisytojas gali prašyti vartotojo apmokėti būtinas šios paslaugos išlaidas. Taisytojas apie diagnostikos paslaugos išlaidas vartotoją privalo informuoti iš anksto.
3. Formoje aiškiai ir suprantamai turi būti nurodytos šios taisymo sąlygos:
1) taisytojo tapatybė (vardas, pavardė ar pavadinimas);
2) taisytojo buveinės adresas, telefono ryšio numeris, elektroninio pašto adresas ir, jei yra, kitos internetinės komunikacijos priemonės, kuriomis vartotojas gali greitai, prieinamu būdu susisiekti ir efektyviai bendrauti su taisytoju;
3) prekė, kurią reikia pataisyti;
4) prekės trūkumo pobūdis ir siūlomo taisymo rūšis;
5) prekės taisymo kaina arba, jei jos pagrįstai negalima apskaičiuoti iš anksto, kainos apskaičiavimo būdas ir didžiausia taisymo kaina;
6) laikas, reikalingas prekei taisyti;
7) galimybė, kol prekė taisoma, laikinai gauti pakaitinę prekę ir laikino pakeitimo išlaidos (jei tokių yra), tenkančios vartotojui;
8) vieta, kurioje prekės perduodamos taisyti;
9) kai taikoma, galimybė naudotis taisytojo siūlomomis papildomomis paslaugomis, pavyzdžiui, išvežimo, įrengimo ir transportavimo, ir išsamios tų paslaugų išlaidos (jei tokių yra), tenkančios vartotojui;
10) Formos galiojimo laikotarpis;
11) kai taikoma, papildoma informacija.
4. Formoje nurodytų taisymo sąlygų taisytojas negali keisti 30 dienų nuo jos pateikimo vartotojui dienos. Taisytojas ir vartotojas gali susitarti dėl ilgesnio Formos galiojimo laiko. Jei vartotojas per Formos galiojimo laiką sutinka su joje nurodytomis sąlygomis, taisytojas privalo pagal tas sąlygas suteikti taisymo paslaugą.
5. Jei taisytojas vartotojui pateikia išsamią ir tikslią Formą, laikoma, kad jis įvykdė šiuos reikalavimus:
>>> 1) su pagrindinėmis taisymo paslaugos savybėmis susijusius informacijos pateikimo reikalavimus, nustatytus Civilinio kodekso 6.228^6 straipsnio 1 dalies 1 punkte ir 6.228^7 straipsnio 1 dalies 1 punkte, Lietuvos Respublikos paslaugų įstatymo [[13 straipsnio 1 dalies 10 punkte]];
>>> 2) su taisytojo tapatybe ir kontaktine informacija susijusius informacijos pateikimo reikalavimus, nustatytus Civilinio kodekso 6.228^6 straipsnio 1 dalies 2 punkte ir 6.228^7 straipsnio 1 dalies 2 ir 3 punktuose, Paslaugų įstatymo [[13 straipsnio 1 dalies 1 punkte]], Lietuvos Respublikos informacinės visuomenės paslaugų įstatymo 6 straipsnio 1 dalies 1, 2 ir 3 punktuose;
>>> 3) su kaina susijusius informacijos pateikimo reikalavimus, nustatytus Civilinio kodekso 6.228^6 straipsnio 1 dalies 3 punkte ir 6.228^7 straipsnio 1 dalies 4 punkte, Paslaugų įstatymo [[13 straipsnio 1 dalies 9 punkte]] ir [[3 dalies 1 punkte]];
4) su taisymo paslaugos atlikimo tvarka ir laiku susijusius informacijos pateikimo reikalavimus, nustatytus Civilinio kodekso 6.228^6 straipsnio 1 dalies 4 punkte ir 6.228^7 straipsnio 1 dalies 6 punkte.

### c1b79226282d
Tool says: the reference is older than the law that has this title today.
Details: „13 straipsnio 1 dalies 10 punkte“ → Lietuvos Respublikos paslaugų įstatymas paslaugų įstatymo
Reference: „13 straipsnio 1 dalies 10 punkte“ at 39^3 str. 5 d. 1 p.
Register: the law that has this title today is in force since 2009-12-28.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos paslaugų įstatymas; būsena – galioja; priimtas 2009-12-15; įsigaliojo 2009-12-28; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.28F4561D519F). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos vartotojų teisių apsaugos  įstatymas

### 2e0404931359
Tool says: the reference is older than the law that has this title today.
Details: „13 straipsnio 1 dalies 1 punkte“ → Lietuvos Respublikos paslaugų įstatymas paslaugų įstatymo
Reference: „13 straipsnio 1 dalies 1 punkte“ at 39^3 str. 5 d. 2 p.
Register: the law that has this title today is in force since 2009-12-28.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos paslaugų įstatymas; būsena – galioja; priimtas 2009-12-15; įsigaliojo 2009-12-28; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.28F4561D519F). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos vartotojų teisių apsaugos  įstatymas

### 53eb2dd579c5
Tool says: the reference is older than the law that has this title today.
Details: „13 straipsnio 1 dalies 9 punkte“ → Lietuvos Respublikos paslaugų įstatymas paslaugų įstatymo
Reference: „13 straipsnio 1 dalies 9 punkte“ at 39^3 str. 5 d. 3 p.
Register: the law that has this title today is in force since 2009-12-28.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos paslaugų įstatymas; būsena – galioja; priimtas 2009-12-15; įsigaliojo 2009-12-28; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.28F4561D519F). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos vartotojų teisių apsaugos  įstatymas

### b10358e240a0
Tool says: the reference is older than the law that has this title today.
Details: „3 dalies 1 punkte“ → Lietuvos Respublikos paslaugų įstatymas paslaugų įstatymo
Reference: „3 dalies 1 punkte“ at 39^3 str. 5 d. 3 p.
Register: the law that has this title today is in force since 2009-12-28.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos paslaugų įstatymas; būsena – galioja; priimtas 2009-12-15; įsigaliojo 2009-12-28; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.28F4561D519F). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos vartotojų teisių apsaugos  įstatymas

---

## Lietuvos Respublikos finansinio tvarumo įstatymas
Citing article, long: the part in question whole, the rest shortened:
26^2 straipsnis. Minimalaus nuosavų lėšų ir tinkamų įsipareigojimų dydžio reikalavimo taikymas subjektams, kurie patys nėra pertvarkytini subjektai
1. Įstaigos, kurios yra pertvarkytino subjekto arba trečiosiose valstybėse įsteigto subjekto partronuojamosios įmonės, bet pačios nėra pertvarkytini subjektai, šio įstaty […]
2. Lietuvos Respublikoje licencijuota ES patronuojančioji įmonė, kuri nėra pertvarkytinas subjektas, bet yra trečiųjų valstybių subjektų patronuojamoji įmonė, šio įstatym […]
2^1. Neatsižvelgdama į šio straipsnio 1 dalies nuostatas, pertvarkymo institucija turi teisę nuspręsti, kad įstaigos, kurios yra pertvarkytino subjekto arba trečiosiose v […]
1) patronuojamoji įmonė atitinka vieną iš šių sąlygų:
a) patronuojamąją įmonę tiesiogiai valdo pertvarkytinas subjektas ir:
i) pertvarkytinas subjektas yra ES patronuojančioji finansų kontroliuojančioji bendrovė arba ES patronuojančioji mišrią veiklą vykdanti finansų kontroliuojančioji bendrov […]
ii) tiek patronuojamoji įmonė, tiek pertvarkytinas subjektas yra įsteigti toje pačioje valstybėje narėje ir priklauso tai pačiai pertvarkytinai grupei;
iii) pertvarkytinas subjektas tiesiogiai nevaldo jokios kitos patronuojamosios įmonės, kuri yra įstaiga ar šio įstatymo 1 straipsnio 2 dalies 4 ar 5 punkte nurodytas subj […]
iv) patronuojamajai įmonei atskaitymai, kuriuos reikalaujama atlikti pagal Reglamento (ES) Nr. 575/2013 72e straipsnio 5 dalį, turėtų neproporcingai didelį poveikį;
b) patronuojamajai įmonei papildomo kapitalo reikalavimas taikomas tik konsoliduotai, o šio įstatymo 25, 25^2, 25^3 straipsniuose nurodytus reikalavimus nustačius konsoli […]
2) šio įstatymo 25, 25^2, 25^3 straipsniuose nurodytų reikalavimų tenkinimas konsoliduotai užuot tenkinus individualiai nedaro reikšmingo neigiamo poveikio:
a) grupės pertvarkymo strategijos patikimumui ir įgyvendinamumui arba
b) patronuojamosios įmonės gebėjimui laikytis savo nuosavų lėšų reikalavimo, kai pertvarkymo institucija jos atžvilgiu pasinaudojo teisėmis pagal šio įstatymo 46 straipsn […]
c) atitinkamos patronuojamosios įmonės ar kitų pertvarkytinos grupės subjektų vidinio nuostolių perkėlimo ir rekapitalizavimo mechanizmo pakankamumui, įskaitant kapitalo  […]
3. Kai pertvarkytini subjektai yra šio įstatymo 2 straipsnio 16^2 dalies 2 punkte nurodytos įstaigos, tos kredito įstaigos, kurias nuolat kontroliuoja centrinė įstaiga, b […]
>>> 4. Šio straipsnio 1, 2 ir 3 dalyse nurodytiems subjektams taikomas minimalaus nuosavų lėšų ir tinkamų įsipareigojimų dydžio reikalavimas nustatomas pagal šio įstatymo [[26^3 straipsnyje]] ir, kai taikytina, 108 straipsnyje nustatytą tvarką ir remiantis šio įstatymo 25 straipsnyje nustatytais reikalavimais.
5. Šio straipsnio 1 dalyje nurodytiems subjektams taikomas šio įstatymo 25 straipsnio 1 dalyje nurodytas reikalavimas turi būti tenkinimas taikant vieną ar abi šias priem […]
1) įsipareigojimus, kurie atitinka šias sąlygas:
a) jie išleidžiami pertvarkytinam subjektui ir yra jo įsigyti tiesiogiai arba netiesiogiai per kitus subjektus, priklausančius pertvarkytinai grupei, kurie įsipareigojimu […]
b) jie tenkina tinkamumo kriterijus, nustatytus Reglamento (ES) Nr. 575/2013 72a straipsnyje, išskyrus šio reglamento 72b straipsnio 2 dalies b, c, k, l ir m punktus ir 7 […]
c) subjektui iškėlus bankroto bylą, jie būtų įvykdyti tik patenkinus reikalavimus, kylančius iš kitų įsipareigojimų, neatitinkančių šios dalies a punkto sąlygos, ir jie n […]
d) jiems taikomi nurašymo ar konvertavimo įgaliojimai pagal šio įstatymo 58, 59 ir 60 straipsnius tokiu būdu, kuris atitinka pertvarkytinos grupės pertvarkymo strategiją, […]
e) jų nuosavybės teisių įsigijimo nei tiesiogiai, nei netiesiogiai nefinansuoja subjektas, kuriam taikomas šis straipsnis;
f) juos reglamentuojančiose nuostatose nei tiesiogiai, nei netiesiogiai nenurodoma, kad subjektas, kuriam taikomas šis straipsnis, atitinkamai pareikalautų, išpirktų, atp […]
g) jų turėtojui nesuteikiama teisė paspartinti palūkanų ar pagrindinės sumos būsimų suplanuotų mokėjimų, išskyrus atvejus, kai subjektas, kuriam taikomas šis straipsnis,  […]
h) jų mokėtinų palūkanų arba dividendų sumų dydis nėra keičiamas, remiantis subjekto, kuriam taikomas šis straipsnis, arba jo patronuojančiosios įmonės kreditingumu;
2) nuosavas lėšas:
a) bendro 1 lygio nuosavą kapitalą;
b) kitas nuosavas lėšas, kurios išleidžiamos subjektams, priklausantiems tai pačiai pertvarkytinai grupei, ir yra jų įsigytos arba kurios išleidžiamos subjektams, neprikl […]
6. Kai šio straipsnio 1 dalyje nurodytas subjektas minimalaus nuosavų lėšų ir tinkamų įsipareigojimų reikalavimą tenkina konsoliduotai, į šio subjekto nuosavų lėšų ir tin […]
1) įsipareigojimai, išleisti pertvarkytinam subjektui ir jo įsigyti tiesiogiai ar netiesiogiai per kitus subjektus, kurie priklauso tai pačiai pertvarkytinai grupei ir nė […]
2) įsipareigojimai, išleisti esamam akcininkui (juridiniam arba fiziniam asmeniui), kuris nepriklauso tai pačiai pertvarkytinai grupei.
7. Šio straipsnio 6 dalies 1 ir 2 punktuose nurodyti įsipareigojimai negali viršyti sumos, nustatytos iš minimalaus nuosavų lėšų ir tinkamų įsipareigojimų reikalavimo, ta […]
1) įsipareigojimų, išleistų subjektui, konsoliduotai tenkinančiam minimalaus nuosavų lėšų ir tinkamų įsipareigojimų reikalavimą, ir jo įsigytų tiesiogiai ar netiesiogiai  […]
2) nuosavų lėšų, išleistų pagal šio straipsnio 5 dalies 2 punktą, sumą.

### 1360c052a0f4
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 26^2 str. 4 d. siunčia į 26^3 str., o 26^3 str. 10 d. ( finansinio tvarumo įstatymas) siunčia atgal į 26^2 str.
Reference: „26^3 straipsnyje“ at 26^2 str. 4 d.
The other provision (26^3 str. 10 d.): 575/2013 92 straipsnio 3 dalį, o finansų maklerio įmonėms Reglamento (ES) 2019/2033 11 straipsnio 1 dalyje nustatytą dydį padauginus iš 12,5 ir laikantis šio įstatymo 26^2 straipsnyje nustatytų reikalavimų, ir tenkina šio įstatymo 25^3 straipsnyje nustatytus reikalavimus.
Adopted / register number of the citing law: Lietuvos Respublikos finansinio tvarumo įstatymas

---

## Lietuvos Respublikos elektroninių pinigų ir elektroninių pinigų įstaigų įstatymas
Citing article, long: the part in question whole, the rest shortened:
14 straipsnis. Elektroninių pinigų įstaigos ribotos veiklos licencija
>>> 1. Elektroninių pinigų įstaigos ribotos veiklos licencija suteikia teisę leisti elektroninius pinigus ir teikti Mokėjimų įstatymo 5 straipsnio 1–6 punktuose nurodytas mokėjimo paslaugas, nustatytas priežiūros institucijos jai išduotoje licencijoje. Elektroninių pinigų įstaigos ribotos veiklos licencija galioja tik Lietuvos Respublikoje ir nesuteikia teisės kitose valstybėse narėse leisti elektroninių pinigų ir teikti mokėjimo paslaugų. Elektroninių pinigų įstaigos, kuriai išduota elektroninių pinigų įstaigos ribotos veiklos licencija, neapmokėtų elektroninių pinigų vidurkis (jeigu veikla nevykdoma, – verslo plane planuojamas vidurkis) neturi viršyti 900 000 eurų, išskyrus šio straipsnio [[6 dalyje]] nustatytą atvejį. Elektroninių pinigų įstaigai, kuriai išduota elektroninių pinigų įstaigos ribotos veiklos licencija, netaikomos šio įstatymo 17, 22 ir 24 straipsnių nuostatos.
2. Elektroninių pinigų įstaiga, kuriai išduota elektroninių pinigų įstaigos ribotos veiklos licencija ir kuri ketina teikti mokėjimo paslaugas, nesusijusias su elektronin […]
3. Steigiamas ar veikiantis juridinis asmuo (toliau šiame straipsnyje – juridinis asmuo), norėdamas gauti elektroninių pinigų įstaigos ribotos veiklos licenciją, turi pri […]
1) įstatus (įstatų projektą);
2) verslo planą, kuriame nurodomos šio straipsnio 1 dalyje nustatytos numatomos teikti paslaugos ir pateikiamas pirmųjų finansinių metų biudžeto projektas, kuriuo įrodoma […]
3) dokumentus, kuriais įrodoma, kad elektroninių pinigų įstaigos neapmokėtų elektroninių pinigų vidurkis (jeigu veikla nevykdoma, – verslo plane planuojamas vidurkis) nev […]
4) priemonių, kurių pagal šio įstatymo 25 straipsnio reikalavimus imtasi (bus imamasi) siekiant apsaugoti elektroninių pinigų turėtojų lėšas, aprašymą, o jeigu elektronin […]
5) vidaus kontrolės procedūrų, kurios įdiegtos (bus įdiegtos) siekiant atlikti pareigas, susijusias su pinigų plovimo ir teroristų finansavimo prevencija pagal Pinigų plo […]
6) organizacinės struktūros, įskaitant numatomus filialus, tarpininkus, fizinius ar juridinius asmenis, per kuriuos elektroninių pinigų įstaiga platins ir išpirks elektro […]
7) vadovų tapatybės duomenis (asmens vardą, pavardę, asmens kodą (jeigu asmens kodo neturi, – gimimo datą ir vietą) ir dokumentus, kuriais patvirtinama, kad jie atitinka  […]
8) filialo vadovo (vadovų) tapatybės duomenis (asmens vardą, pavardę, asmens kodą (jeigu asmens kodo neturi, – gimimo datą ir vietą);
9) buveinės adresą.
4. Elektroninių pinigų įstaigos ribotos veiklos licencija išduodama prašymą pateikusiam juridiniam asmeniui tik jeigu jis, atsižvelgdamas į poreikį užtikrinti patikimą ir […]
5. Elektroninių pinigų įstaiga, kuriai išduota elektroninių pinigų įstaigos ribotos veiklos licencija, privalo priežiūros institucijai jos nustatyta tvarka teikti informa […]
6. Paaiškėjus, kad elektroninių pinigų įstaiga, kuriai išduota elektroninių pinigų įstaigos ribotos veiklos licencija, nebeatitinka šio straipsnio 1 dalyje ir (arba) Mokė […]
7. Priežiūros institucija turi teisę atlikti prašymą pateikusio juridinio asmens pasirengimo leisti elektroninius pinigus patikrinimą vietoje. Pasirengimo leisti elektron […]
8. Priežiūros institucija privalo išnagrinėti pateiktus dokumentus, duomenis ir (arba) informaciją, priimti sprendimą dėl elektroninių pinigų įstaigos ribotos veiklos lic […]
9. Priežiūros institucija motyvuotai atsisako išduoti elektroninių pinigų įstaigos ribotos veiklos licenciją, jeigu:
1) kartu su prašymu pateikti dokumentai, duomenys ir (arba) informacija neatitinka šio įstatymo nustatytų reikalavimų ir jų taikymo tvarką reglamentuojančių priežiūros in […]
2) prašymą pateikęs juridinis asmuo neturi buveinės Lietuvos Respublikoje, jo teisinė forma, vadovai neatitinka šio įstatymo nustatytų reikalavimų ir jų taikymo tvarką re […]
3) prašymą pateikęs juridinis asmuo neatitinka šio straipsnio 1 ar 4 dalyje nustatytų reikalavimų.
10. Kai prašymą pateikęs juridinis asmuo ketina leisti elektroninius pinigus ir tuo pačiu metu ketina vykdyti ar vykdo kitą šio įstatymo 12 straipsnio 1 dalies 4 punkte n […]
11. Elektroninių pinigų įstaigos ribotos veiklos licenciją turinti elektroninių pinigų įstaiga visą savo veiklos laikotarpį turi atitikti šiame straipsnyje nustatytus ele […]
12. Detalią prašymo išduoti šiame straipsnyje nustatytą licenciją pateikimo, nagrinėjimo tvarką ir detalius šio straipsnio 3 dalyje nurodytų pateikiamų dokumentų turinio  […]

### ba8aa7408c1c
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 14 str. 1 d. siunčia į 14 str. 6 d., o 14 str. 6 d. ( elektroninių pinigų ir elektroninių pinigų įstaig) siunčia atgal į 14 str. 1 d.
Reference: „6 dalyje“ at 14 str. 1 d.
The other provision (14 str. 6 d.): Paaiškėjus, kad elektroninių pinigų įstaiga, kuriai išduota elektroninių pinigų įstaigos ribotos veiklos licencija, nebeatitinka šio straipsnio 1 dalyje ir (arba) Mokėjimo įstaigų įstatymo 7 straipsnio 1 dalyje nustatytų reikalavimų, ji privalo per 30 dienų kreiptis į priežiūros instituciją dėl elektroninių pinigų įstaigos licencijos išdavimo šio įstatymo 13 straipsnyje nustatyta tvarka.
Adopted / register number of the citing law: Lietuvos Respublikos elektroninių pinigų ir elektroninių pinigų įstaigų įstatymas

---

## Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį
Citing article, whole:
7 straipsnis. Nusikaltimai, už kuriuos nuteistiems asmenims ribojamas amnestijos taikymas
>>> ¶1 Šio Įstatymo 1 straipsnio 1 dalies 2 punkte, 4 straipsnio 1 dalyje ir 5 straipsnyje nustatytais atvejais ir sąlygomis amnestija netaikoma asmenims, nuteistiems laisvės atėmimu už šiuos nusikaltimus: piktnaudžiavimą oficialiais įgaliojimais (Baudžiamojo kodekso [[74^2 straipsnis]]); neteisėtą užsieniečių gabenimą per Lietuvos Respublikos valstybės sieną arba neteisėtai valstybės sieną perėjusių užsieniečių gabenimą Lietuvos Respublikos teritorijoje (Baudžiamojo kodekso 82^1 straipsnio 2 dalis); susisiekimo kelių ir transporto priemonių sugadinimą (Baudžiamojo kodekso 85 straipsnio 1 dalis); tyčinį sunkų kūno sužalojimą, užkrėtimą liga ar kitokį susargdinimą (Baudžiamojo kodekso 111 straipsnis); išžaginimą (Baudžiamojo kodekso 118 straipsnio 1 ir 3 dalys); tvirkinamuosius veiksmus (Baudžiamojo kodekso 121 straipsnis); įkaitų paėmimą (Baudžiamojo kodekso 131^1 straipsnio 1 dalis); chuliganizmą (Baudžiamojo kodekso 225 straipsnio 3 dalis); nusikalstamą susivienijimą (Baudžiamojo kodekso 227^1 straipsnio 1 dalis); neteisėtą psichotropinių ar narkotinių medžiagų gaminimą, įsigijimą, laikymą, gabenimą, siuntimą, pardavimą ar kitokį platinimą (Baudžiamojo kodekso 232^1 straipsnio 3 dalis); psichotropinių ar narkotinių medžiagų grobimą (Baudžiamojo kodekso 232^2 straipsnio 1 dalis); lindynių psichotropinėms ar narkotinėms medžiagoms vartoti organizavimą ar laikymą (Baudžiamojo kodekso 232^4 straipsnis); lenkimą vartoti psichotropines ar narkotines medžiagas (Baudžiamojo kodekso 232^5 straipsnio 1 dalis); šaunamojo ginklo, šaudmenų, sprogmenų ar sprogstamųjų medžiagų grobimą (Baudžiamojo kodekso 234^1 straipsnis); vagystę (Baudžiamojo kodekso 271 straipsnio 4 dalis); plėšimą (Baudžiamojo kodekso 272 straipsnio 1 dalis); turto prievartavimą (Baudžiamojo kodekso 273 straipsnio 1 ir 2 dalys); sukčiavimą (Baudžiamojo kodekso 274 straipsnio 3 dalis); turto pasisavinimą arba iššvaistymą (Baudžiamojo kodekso 275 straipsnio 3 dalis); turto sunaikinimą ar sužalojimą tyčia (Baudžiamojo kodekso 278 straipsnio 2 dalis); kyšio priėmimą (Baudžiamojo kodekso 282 straipsnio 1 ir 2 dalys); kontrabandą (Baudžiamojo kodekso 312 straipsnio 2 dalis).

### 7415b04b010a
Tool says: the reference is older than the law that has this title today.
Details: „74^2 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas 74^2
Reference: „74^2 straipsnis“ at 7 str. 1 d.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį

---

## Lietuvos Respublikos pelno mokesčio įstatymas
Citing article, long: the part in question whole, the rest shortened:
58 straipsnis. Perėjimo nuo vieneto pelno arba pajamų apskaičiavimo ir
apmokestinimo pagal Juridinių asmenų pelno mokesčio įstatymą bei
Fizinių asmenų pajamų mokesčio laikinojo įstatymo IV skyrių tvarka
1. Jokioms Lietuvos Respublikos juridinių asmenų pelno mokesčio įstatyme bei Lietuvos Respublikos fizinių asmenų pajamų mokesčio laikinajame įstatyme nustatytoms lengvato […]
>>> 2. Mokesčio mokėtojams, kuriems iki šio Įstatymo įsigaliojimo dienos buvo taikomos Lietuvos Respublikos juridinių asmenų pelno mokesčio įstatymo [[8 straipsnyje]] ir Lietuvos Respublikos fizinių asmenų pajamų mokesčio laikinojo įstatymo 24 straipsnyje nustatytos su užsienio kapitalo investicijomis susijusios lengvatos, šios lengvatos taikomos minėtuose įstatymuose nustatytais terminais ir tvarka iki 2003 metais prasidėsiančio mokestinio laikotarpio pabaigos.
>>> 3. Jeigu po šio Įstatymo įsigaliojimo dienos ilgalaikis materialusis turtas arba kompiuterių programos, kuriems buvo taikoma investicijos lengvata, nustatyta Lietuvos Respublikos juridinių asmenų pelno mokesčio įstatymo [[21 straipsnyje]], perduodami panaudos būdu, investuojami į kitą vienetą, vieneto pajamos didinamos šio turto įsigijimo kaina tuo mokestiniu laikotarpiu, kuriuo turtas, perduodamas panaudos būdu, investuojamas į kitą vienetą. Jeigu po šio Įstatymo įsigaliojimo dienos ilgalaikis materialusis turtas arba kompiuterių programos, kuriems buvo taikoma investicijos lengvata, nustatyta Lietuvos Respublikos fizinių asmenų pajamų mokesčio laikinojo įstatymo 24 straipsnyje, perduodami panaudos būdu, investuojami į kitą vienetą arba pakeičiama jų naudojimo paskirtis, įskaitant atvejus, kai ūkinių bendrijų nariai ir individualių (personalinių) įmonių savininkai išsimoka ūkinių bendrijų ir individualių (personalinių) įmonių pajamų dalį, panaudotą toms investicijoms, ūkinės bendrijos ir individualios (personalinės) įmonės pajamos didinamos suma, atitinkančia apmokestinamųjų pajamų dalį, panaudotą investicijoms, tuo mokestiniu laikotarpiu, kuriuo turtas, perduodamas panaudos būdu, investuojamas į kitą vienetą arba pakeičiama jo naudojimo paskirtis.
>>> 4. Ilgalaikio materialiojo turto arba kompiuterių programų, kuriems buvo taikoma investicijos lengvata, nustatyta Lietuvos Respublikos juridinių asmenų pelno mokesčio įstatymo [[21 straipsnio 1 dalies 2 punkte]] ir Lietuvos Respublikos fizinių asmenų pajamų mokesčio laikinojo įstatymo 24 straipsnyje, nusidėvėjimas arba amortizacija neskaičiuojami. Jeigu ši investicijos lengvata buvo taikoma ilgalaikio materialiojo turto arba kompiuterių programų vertės daliai, nusidėvėjimas arba amortizacija pradedami skaičiuoti nuo to momento, kai nusidėvėjimo arba amortizacijos suma, kuri pagal šio Įstatymo nuostatas būtų skaičiuojama, jeigu įsigyjant turtą nebūtų taikyta investicijų lengvata, pasiekia vertės dalį, kuriai taikyta investicijų lengvata.
5. Nuo 2002 metų prasidėjusiu mokestiniu laikotarpiu gauti dividendai apmokestinami taikant šiuos pelno mokesčio tarifus:
1) Lietuvos vienetų gaunami dividendai iš kitų Lietuvos ir užsienio vienetų apmokestinami taikant 29 procentų pelno mokesčio tarifą ir šiems dividendams netaikomos šio Įs […]
2) užsienio vienetų iš Lietuvos vienetų gaunami dividendai apmokestinami taikant 29 procentų pelno mokesčio tarifą ir šiems dividendams netaikomos šio Įstatymo 33 straips […]
6. Jei beviltiškomis laikomų skolų suma susidarė iki šio Įstatymo įsigaliojimo dienos, šio Įstatymo 25 straipsnio 1 dalies nuostatos taikomos tik toms skoloms, kurios buv […]
7. Iš draudimo įmonių (draudikų) gautos draudimo išmokos neapmokestinamos pagal draudimo sutartis, sudarytas iki 2002 m. sausio 1 d.
8. 2002 metais prasidėjusiu mokestiniu laikotarpiu avansinis pelno mokestis, kurį mokesčio mokėtojas privalo sumokėti pagal pateiktą avansinio pelno mokesčio deklaraciją, […]
1) avansinis pelno mokestis už pirmuosius 4 mokestinio laikotarpio mėnesius apskaičiuojamas pagal faktiškai apskaičiuotą pelno (pajamų) mokesčio sumą už mokestinį laikota […]
2) vienetas, kuris įrodo, kad mokestiniu laikotarpiu, prasidėjusiu 2002 metais, jo pajamos yra 25 procentais ir daugiau mažesnės už 2001 metais prasidėjusio mokestinio la […]
3) vienetas gali pasirinkti pelno avansinį mokestį mokėti pagal apskaičiuotą 2002 metais prasidėjusio mokestinio laikotarpio kiekvieno mėnesio pelno mokesčio sumą;
4) mokesčio mokėtojas turi teisę atsižvelgti į pasikeitusį pelno mokesčio tarifą.
9. Avansinio pelno mokesčio deklaracija už pirmuosius keturis 2002 metais prasidėjusio mokestinio laikotarpio mėnesius pateikiama iki mokestinio laikotarpio pirmojo mėnes […]
10. Už 2001 metais prasidėjusį mokestinį laikotarpį pajamų deklaracija arba pelno mokesčio apyskaita kartu su Lietuvos Respublikos buhalterinės apskaitos įstatyme nustaty […]
11. Šio Įstatymo 1 priedėlyje nustatyti nusidėvėjimo arba amortizacijos normatyvai taikomi po šio Įstatymo įsigaliojimo dienos įsigytam ilgalaikiam materialiajam ir nemat […]
12. Vienetai, kurie iki 2002 m. sausio 1 d. pajamas pripažindavo faktišku įplaukų gavimo momentu, tačiau pagal šio Įstatymo nuostatas nebeatitinka pinigų apskaitos princi […]
13. Pagal šio Įstatymo 4 straipsnio nuostatas apmokestinamos palūkanos už Lietuvos vieneto obligacijas, jei jos išleistos po šio Įstatymo įsigaliojimo dienos. Pagal šio Į […]
14. Pagal šio Įstatymo 4 straipsnio nuostatas apmokestinamos palūkanos už Lietuvos Respublikos Vyriausybės ir savivaldybių bei tarptautinių finansų organizacijų, kurių na […]
15. Iki 2003 m. sausio 1 d. neapmokestinamos:
1) palūkanos už Lietuvos Respublikos Vyriausybės ir savivaldybių bei tarptautinių finansų organizacijų, kurių narė yra Lietuvos Respublika ir kurių steigimo sutartys yra  […]
2) pajamos iš Lietuvos Respublikos Vyriausybės ir savivaldybių bei tarptautinių finansinių organizacijų, kurių narė yra Lietuvos Respublika ir kurių steigimo sutartys yra […]
16. Iki atskiro Lietuvos Respublikos Seimo sprendimo laisvųjų ekonominių zonų įmonių, juridinių asmenų, kuriuose dirba riboto darbingumo asmenys, apmokestinamasis pelnas  […]
1) laisvosios ekonominės zonos įmonė, kurioje kapitalo investicijos pasiekė ne mažesnę kaip 1 milijono eurų sumą, 10 mokestinių laikotarpių, pradedant tuo mokestiniu laik […]
2) laisvosios ekonominės zonos įmonė, kurios vidutinis darbuotojų skaičius mokestiniais metais ne mažesnis kaip 20 ir kurioje kapitalo investicijos pasiekė ne mažesnę kai […]
3) juridiniai asmenys, kurių pajamos už pačių pagamintą produkciją sudaro daugiau kaip 50 procentų visų gautų pajamų ir kuriuose dirba riboto darbingumo asmenys, mažina a […]
Riboto darbingumo asmenų dalis tarp visų dirbančių asmenų
Apskaičiuoto pelno mokesčio sumažinimas
Daugiau kaip 50 %
100 %
40–50 %
75 %
30–40 %
50 %
20–30 %
25 %
Asmenų, kuriems taikomas riboto darbingumo asmenų statusas, kategorijas, šių asmenų dalies tarp visų dirbančių asmenų apskaičiavimo metodiką ir šios lengvatos taikymo tva […]
TAR pastaba. 16 dalies nuostatos taikomos po 2017 m. gruodžio 31 d. įregistruotoms laisvosios ekonominės zonos įmonėms. Iki 2018 m. sausio 1 d. įregistruotoms laisvosios  […]
16^1. Šio straipsnio 16 dalies 1 ir 2 punktuose nustatytos mokesčių lengvatos taikomos tokia pačia tvarka ir sąlygomis ir investuotojams, kurie atitinka šio straipsnio 16 […]
TAR pastaba. 16^1 dalies nuostatos taikomos apskaičiuojant 2018 metų ir vėlesnių metų mokestinių laikotarpių pelno mokestį
16^2. Juridinis asmuo, kuris įgyvendina stambų projektą pagal galiojančią iki 2035 m. gruodžio 31 d. sudarytą stambaus projekto investicijų sutartį ir kuris mokestiniais  […]
TAR pastaba. 16^2 dalis taikoma apskaičiuojant ir deklaruojant 2026 metų ir vėlesnių mokestinių laikotarpių pelno mokestį.
16^3. Juridinis asmuo, kuris įgyvendina stambų projektą pagal galiojančią iki 2035 m. gruodžio 31 d. sudarytą stambaus projekto investicijų sutartį ir kuris mokestiniais  […]
TAR pastaba. 16^3 dalis taikoma apskaičiuojant ir deklaruojant 2026 metų ir vėlesnių mokestinių laikotarpių pelno mokestį
17. Vieneto turto arba turtinio komplekso perdavimas pagal nuomos sandorį šio Įstatymo 38 straipsnio numatytais atvejais apskaičiuojant pelno mokestį apmokestinamas kaip  […]
18. Individualių (personalinių) įmonių ir ūkinių bendrijų 2002 metais sumokėtas avansinis pelno mokestis bei išskaičiuotas (ir sumokėtas) prie šaltinio pelno mokestis įsk […]
19. Bankai, kurių nuo 1997 metais prasidėjusio mokestinio laikotarpio pradžios iki 2002 metais prasidėjusio mokestinio laikotarpio pradžios sudaryti specialieji atidėjima […]

### 4ee9e8c355ff
Tool says: a law that is no longer in force is cited.
Details: „8 straipsnyje“ → Lietuvos Respublikos juridinių asmenų pelno mokesčio įstatymas juridinių asmenų pelno mokesčio įstatymo
Reference: „8 straipsnyje“ at 58 str. 2 d.
Register: the cited law is not in force since 2003-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos juridinių asmenų pelno mokesčio įstatymas; būsena – negalioja; priimtas 1990-07-31; įsigaliojo 1991-01-01; nebegalioja nuo 2003-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.84CB75BE0C44). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos pelno mokesčio įstatymas

### 165072b34e6f
Tool says: a law that is no longer in force is cited.
Details: „21 straipsnyje“ → Lietuvos Respublikos juridinių asmenų pelno mokesčio įstatymas juridinių asmenų pelno mokesčio įstatymo
Reference: „21 straipsnyje“ at 58 str. 3 d.
Register: the cited law is not in force since 2003-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos juridinių asmenų pelno mokesčio įstatymas; būsena – negalioja; priimtas 1990-07-31; įsigaliojo 1991-01-01; nebegalioja nuo 2003-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.84CB75BE0C44). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos pelno mokesčio įstatymas

### 2eac3b92da07
Tool says: a law that is no longer in force is cited.
Details: „21 straipsnio 1 dalies 2 punkte“ → Lietuvos Respublikos juridinių asmenų pelno mokesčio įstatymas juridinių asmenų pelno mokesčio įstatymo
Reference: „21 straipsnio 1 dalies 2 punkte“ at 58 str. 4 d.
Register: the cited law is not in force since 2003-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos juridinių asmenų pelno mokesčio įstatymas; būsena – negalioja; priimtas 1990-07-31; įsigaliojo 1991-01-01; nebegalioja nuo 2003-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.84CB75BE0C44). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos pelno mokesčio įstatymas

---

## Lietuvos Respublikos indėlių ir įsipareigojimų investuotojams draudimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
2 straipsnis. Pagrindinės šio įstatymo sąvokos
1. Apdraustasis indėlis – tinkamo drausti indėlio dalis, kuri neviršija šio įstatymo 4 straipsnyje nustatytos indėlių draudimo sumos.
2. Bendra investicija – dviejų arba daugiau asmenų vardu įsipareigojimų investuotojams draudimo sistemos dalyviui perduoti pinigai ar finansinės priemonės arba įsipareigo […]
3. Bendra sąskaita – sąskaita, kredito įstaigoje atidaryta dviejų arba daugiau asmenų vardu, arba sąskaita, kai du ar daugiau asmenų turi reikalavimo teises į sąskaitoje  […]
4. Buveinės valstybė narė – kaip tai apibrėžta 2013 m. birželio 26 d. Europos Parlamento ir Tarybos reglamento (ES) Nr. 575/2013 dėl prudencinių reikalavimų kredito įstai […]
5. Depozitinė sąskaita – įstatymuose nustatytais atvejais fizinio ar juridinio asmens arba kitos organizacijos vardu kredito įstaigoje atidaryta sąskaita, kurioje laikomo […]
5^1. Draudimo įmonė – Lietuvos Respublikos Vyriausybės paskirtas juridinis asmuo, įgyvendinantis valstybės politiką indėlių ir įsipareigojimų investuotojams draudimo srit […]
6. Finansinės priemonės – finansinės priemonės, nurodytos Lietuvos Respublikos finansinių priemonių rinkų įstatyme.
7. Finansų įstaiga – kaip tai apibrėžta Reglamento (ES) Nr. 575/2013 4 straipsnio 1 dalies 26 punkte.
8. Finansų maklerio įmonė – kaip tai apibrėžta Lietuvos Respublikos finansinių priemonių rinkų įstatyme.
9. Indėlininkas – indėlio savininkas fizinis ar juridinis asmuo arba kita organizacija, arba, jeigu sąskaita bendra, kiekvienas bendroje sąskaitoje laikomo indėlio bendra […]
10. Indėlis – dėl sąskaitoje, atidarytoje kredito įstaigoje pagal banko indėlio ar banko sąskaitos sutartį, laikomų lėšų arba dėl laikinų situacijų, kai kredito įstaiga t […]
1) jo egzistavimas gali būti įrodytas tik finansine priemone;
2) jo pagrindinė suma nėra grąžinama nominaliąja verte;
3) jo pagrindinė suma grąžinama nominaliąja verte tik pagal kredito įstaigos ar trečiojo asmens suteiktą specialią garantiją ar susitarimą.
11. Indėlių draudimo fondas – fondas, kuriame kaupiamas turtas indėlių draudimo išmokoms išmokėti pagal šį įstatymą ir finansų sektoriaus subjektų pertvarkymo priemonėms  […]
12. Indėlių draudimo fondo finansiniai ištekliai – Indėlių draudimo fondo grynieji pinigai, indėliai, mažos rizikos turtas ir indėlių draudimo sistemos dalyvių mokėjimo į […]
13. Indėlių draudimo fondo finansinių išteklių mažiausiasis tikslinis lygis (toliau – mažiausiasis tikslinis lygis) – finansinių išteklių suma, ne mažesnė kaip 0,8 procen […]
14. Indėlių draudimo fondo finansinių išteklių nacionalinis tikslinis lygis (toliau – nacionalinis tikslinis lygis) – finansinių išteklių suma, ne mažesnė kaip 2 procenta […]
15. Indėlių draudimo išmoka – pinigų suma, į kurią indėlininkas šio įstatymo nustatyta tvarka ir sąlygomis įgyja teisę įvykus indėlių draudžiamajam įvykiui.
16. Indėlių draudimo sistema – šiame įstatyme nustatytų teisinio reguliavimo priemonių, skirtų indėlininkų interesams apsaugoti ir jų pasitikėjimui kredito įstaigomis išl […]
17. Indėlių draudimo sistemos dalyvio mokėjimo įsipareigojimai – indėlių draudimo sistemos dalyvio mokėjimo įsipareigojimai Indėlių draudimo fondui, visiškai užtikrinti u […]
18. Indėlių draudžiamasis įvykis – indėlių draudimo sistemos dalyviui iškelta bankroto byla arba priežiūros institucijos raštu pareikšta nuomonė, kad indėlių draudimo sis […]
19. Investavimo rizika – tikimybė patirti nuostolių dėl to, kad investicija neduos pelno arba praras vertę.
20. Investicinės paslaugos – investicinės paslaugos, investicinė veikla ir papildomos paslaugos, kaip tai apibrėžta Lietuvos Respublikos finansinių priemonių rinkų įstaty […]
21. Investuotojas – fizinis ar juridinis asmuo arba kita organizacija, naudodamiesi įsipareigojimų investuotojams draudimo sistemos dalyvio teikiamomis investicinėmis pas […]
22. Įsipareigojimai investuotojui – įsipareigojimų investuotojams draudimo sistemos dalyvio įsipareigojimai grąžinti investuotojui priklausančius pinigus ir (arba) finans […]
23. Įsipareigojimų investuotojams draudimo fondas – fondas, kuriame kaupiamas turtas įsipareigojimų investuotojams draudimo išmokoms išmokėti pagal šį įstatymą.
24. Įsipareigojimų investuotojams draudimo išmoka – pinigų suma, į kurią investuotojas šio įstatymo nustatyta tvarka ir sąlygomis įgyja teisę įvykus įsipareigojimų invest […]
25. Įsipareigojimų investuotojams draudimo sistema – šiame įstatyme nustatytų teisinio reguliavimo priemonių, skirtų investuotojų interesams apsaugoti ir jų pasitikėjimui […]
26. Įsipareigojimų investuotojams draudžiamasis įvykis – bankroto bylos iškėlimas įsipareigojimų investuotojams draudimo sistemos dalyviui arba priežiūros institucijos sp […]
27. Kolektyvinio investavimo subjektas – kolektyvinio investavimo subjektas, kaip tai apibrėžta Lietuvos Respublikos kolektyvinio investavimo subjektų įstatyme; alternaty […]
28. Kredito įstaiga – kaip tai apibrėžta Reglamento (ES) Nr. 575/2013 4 straipsnio 1 dalies 1 punkte.
29. Kredito įstaigos, finansų maklerio įmonės ar valdymo įmonės filialas (toliau – filialas) – juridinio asmens statuso neturintis struktūrinis kredito įstaigos, finansų  […]
29^1. Kredito įstaigos nuosavos lėšos – kaip tai apibrėžta Reglamento (ES) Nr. 575/2013 4 straipsnio 1 dalies 118 punkte.
30. Mažos rizikos turtas – Reglamento (ES) Nr. 575/2013 336 straipsnio 1 lentelėje nurodytas pirmos ir antros kategorijų turtas ar kitas turtas, kurį draudimo įmonė laiko […]
31. Neteko galios nuo 2024-06-21
32. Pagrindinis apdraustasis indėlis – apdraustojo indėlio dalis, kuri neviršija 100 000 eurų.
33. Pensijų fondas – kaip tai apibrėžta Lietuvos Respublikos papildomo savanoriško pensijų kaupimo įstatyme, Lietuvos Respublikos pensijų kaupimo įstatyme, taip pat profe […]
>>> 34. Pinigų plovimas – kaip tai apibrėžta Lietuvos Respublikos pinigų plovimo ir teroristų finansavimo prevencijos įstatyme.
35. Priežiūros institucija – Lietuvos bankas, Europos Centrinis Bankas, atsižvelgiant į 2013 m. spalio 15 d. Tarybos reglamente (ES) Nr. 1024/2013, kuriuo Europos Centrin […]
36. Priimančioji valstybė narė – kaip tai apibrėžta Reglamento (ES) Nr. 575/2013 4 straipsnio 1 dalies 44 punkte.
37. Tinkamas drausti indėlis – indėlis, kuriam netaikomos šio įstatymo 3 straipsnio 2 dalyje nustatytos indėlių draudimo išimtys.
38. Trečioji valstybė – valstybė, kuri nėra Europos Sąjungos narė, taip pat nėra Europos ekonominės erdvės valstybė.
39. Trečiosios valstybės indėlių draudimo sistemos administratorius – trečiosios valstybės indėlių draudimo sistemą administruojanti įstaiga arba tuo atveju, kai indėlių  […]
40. Valdymo įmonė – kolektyvinio investavimo subjekto valdymo įmonė, kaip tai apibrėžta Lietuvos Respublikos kolektyvinio investavimo subjektų įstatyme; pensijų fondo val […]
41. Valstybė narė – valstybė Europos Sąjungos narė, taip pat Europos ekonominės erdvės valstybė.
42. Valstybės narės indėlių draudimo sistemos administratorius – kitos valstybės narės indėlių draudimo sistemą administruojanti įstaiga arba tuo atveju, kai indėlių drau […]
43. Kitos šiame įstatyme vartojamos sąvokos suprantamos taip, kaip jos apibrėžtos Lietuvos Respublikos bankų įstatyme, Lietuvos Respublikos centrinių kredito unijų įstaty […]
ANTRASIS SKIRSNIS
IndĖlių draudimas

### ed5468447fdf
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „Pinigų plovimas“ apibrėžiama pagal  pinigų plovimo ir teroristų finansavimo prevencijos įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta
A possible definition in the cited law: ['heading', '3 str.']
Every line of the cited law that uses the term in a defining sentence: 1. Šio įstatymo paskirtis – nustatyti pinigų plovimo ir (ar) teroristų finansavimo prevencijos priemones bei institucijas, atsakingas už pinigų plovimo ir (ar) teroristų finansavimo prevencijos priemonių įgyvendinimą. | 4. Europos priežiūros institucijos – Europos bankininkystės institucija, įsteigta 2010 m. lapkričio 24 d. Europos Parlamento ir Tarybos reglamentu (ES) Nr. 1093/2010, kuriuo įsteigiama Europos priežiūros institucija (Europos bankininkystės institucija), iš dalies keičiamas Sprendimas Nr. 716/2009/EB ir panaikinamas Komisijos sprendimas 2009/78/EB, su visais pakeitimais, Europos draudimo ir profesinių pensijų institucija, įsteigta 2010 m. lapkričio 24 d. Europos Parlamento ir Tarybos reglamentu (ES) Nr. 1094/2010, kuriuo įsteigiama Europos priežiūros institucija (Europos draudimo ir profesinių  […] | 6^1. Finansinė informacija – Finansinių nusikaltimų tyrimo tarnybos prie Lietuvos Respublikos vidaus reikalų ministerijos (toliau – Finansinių nusikaltimų tyrimo tarnyba) jau turima įgyvendinant pinigų plovimo ir (ar) teroristų finansavimo prevencijos priemones gauta bet kokios rūšies informacija arba duomenys apie pinigines operacijas ar sandorius, turtą, dalykinius santykius, ūkinę komercinę veiklą. | 13. Nacionalinis pinigų plovimo ir teroristų finansavimo rizikos vertinimas – šiame įstatyme nustatytų institucijų, atsakingų už pinigų plovimo ir (ar) teroristų finansavimo prevencijos priemonių įgyvendinimą, koordinuotai ir periodiškai atliekamas valstybėje esančios pinigų plovimo ir teroristų finansavimo rizikos ir jos lygio nustatymas ir vertinimas. | 23. Vyresnysis vadovas – pakankamai aukštas pareigas einantis pareigūnas arba darbuotojas, turintis pakankamai žinių apie įstaigai ar įmonei kylančią pinigų plovimo ir (ar) teroristų finansavimo riziką ir atsakingas už sprendimų, galinčių paveikti kylančią riziką, priėmimą. | Lietuvos Respublikos Vyriausybė, Finansinių nusikaltimų tyrimo tarnyba prie Vidaus reikalų ministerijos (toliau – Finansinių nusikaltimų tyrimo tarnyba), Lietuvos Respublikos valstybės saugumo departamentas, Lietuvos bankas, Muitinės departamentas prie Lietuvos Respublikos finansų ministerijos, Kultūros paveldo departamentas prie Kultūros ministerijos (toliau – Kultūros paveldo departamentas), Lošimų priežiūros tarnyba prie Lietuvos Respublikos finansų ministerijos (toliau – Lošimų priežiūros tarnyba), Lietuvos notarų rūmai, Lietuvos auditorių rūmai, Lietuvos antstolių rūmai, viešoji įstaiga L […]
Adopted / register number of the citing law: Lietuvos Respublikos indėlių ir įsipareigojimų investuotojams draudimo įstatymas

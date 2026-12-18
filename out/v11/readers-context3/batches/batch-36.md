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

## Lietuvos Respublikos valstybės ir tarnybos paslapčių įstatymo įgyvendinimo įstatymas
Citing article, whole:
3 straipsnis. Leidimų dirbti ar susipažinti su įslaptinta informacija galiojimas
>>> 1. Leidimai dirbti su valstybės paslaptį sudarančiomis žiniomis (informacija), išduoti asmenims, vadovaujantis Valstybės paslapčių ir jų apsaugos įstatymu, įsigaliojus Valstybės ir tarnybos paslapčių įstatymui, lieka galioti, kol bus išduoti leidimai Valstybės ir tarnybos paslapčių įstatymo nustatyta tvarka.
>>> 2. Teisė susipažinti su valstybės paslaptį sudarančiomis žiniomis (informacija), suteikta asmenims pagal Valstybės paslapčių ir jų apsaugos įstatyme numatytas tarnybos pareigas, išlieka tol, kol šiems asmenims Valstybės ir tarnybos paslapčių įstatymo nustatyta tvarka bus išduoti leidimai dirbti ar susipažinti su valstybės paslaptį sudarančia informacija, bet ne ilgiau kaip iki 2000 m. lapkričio 25 d.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS VALDAS ADAMKUS
________________
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBĖS IR TARNYBOS PASLAPČIŲ ĮSTATYMO ĮGYVENDINIMO ĮSTATYMO 1 STRAIPSNIO PAPILDYMO ĮSTATYMAS
2.
Lietuvos Respublikos Seimas, Įstatymas
VALSTYBĖS IR TARNYBOS PASLAPČIŲ ĮSTATYMO ĮGYVENDINIMO ĮSTATYMO 1 IR 3 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
*** Pabaiga ***
Redagavo: Aušrinė Trapinskienė (2000.07.24)

### 182f9d4aa93c
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2000-03-01: Lietuvos Respublikos valstybės paslapčių ir jų apsaugos įstatymas
Register: the cited law is not in force since 2000-03-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos valstybės paslapčių ir jų apsaugos įstatymas; būsena – negalioja; priimtas 1995-10-25; įsigaliojo 1996-03-01; nebegalioja nuo 2000-03-01 (https://e-tar.lt/portal/lt/legalAct/TAR.A91A47D46C52). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos valstybės ir tarnybos paslapčių įstatymo įgyvendinimo įstatymas

### eb92a99e7893
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2000-03-01: Lietuvos Respublikos valstybės paslapčių ir jų apsaugos įstatymas
Register: the cited law is not in force since 2000-03-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos valstybės paslapčių ir jų apsaugos įstatymas; būsena – negalioja; priimtas 1995-10-25; įsigaliojo 1996-03-01; nebegalioja nuo 2000-03-01 (https://e-tar.lt/portal/lt/legalAct/TAR.A91A47D46C52). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos valstybės ir tarnybos paslapčių įstatymo įgyvendinimo įstatymas

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
235 straipsnis. Liudytojų ir ekspertų apklausa
>>> 1. Liudytojai ir ekspertai prieš apklausą įspėjami dėl atsakomybės pagal Baudžiamojo kodekso [[235 straipsnį]], ir apie įspėjimą patvirtinama jų parašais.
2. Apklausus liudytoją surašomas liudytojo apklausos protokolas. Liudytojui perskaičius, jis gali būti papildomas ar pataisomas ir po to turi būti liudytojo pasirašytas.
3. Ekspertai savo išvadas pateikia raštu ir pasirašo.

### 587ec0154161
Tool says: the reference is older than the law that has this title today.
Details: „235 straipsnį“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „235 straipsnį“ at 235 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

---

## Lietuvos Respublikos investicijų įstatymas
Citing article, whole:
16 straipsnis. Įstatymo, reglamentuojančio užsienio kapitalo investicijas, pripažinimas netekusiu galios
>>> ¶1 Pripažinti netekusiu galios Lietuvos Respublikos užsienio kapitalo investicijų Lietuvos Respublikoje įstatymą (Žin., 1995, Nr. 55-1351; 1996, Nr. 35-872, Nr. 71-1714; 1998, Nr. 90-2484, Nr. 99-2738).
¶2 Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
¶3 RESPUBLIKOS PREZIDENTAS VALDAS ADAMKUS
¶4 Pakeitimai:
1.
¶5 Lietuvos Respublikos Seimas, Įstatymas
¶6 Lietuvos Respublikos investicijų įstatymo 8 straipsnio pakeitimo įstatymas
2.
¶7 Lietuvos Respublikos Seimas, Įstatymas
¶8 Lietuvos Respublikos investicijų įstatymo 14 straipsnio pakeitimo įstatymas
3.
¶9 Lietuvos Respublikos Seimas, Įstatymas
¶10 Lietuvos Respublikos investicijų įstatymo 2, 3 ir 10 straipsnių pakeitimo įstatymas
4.
¶11 Lietuvos Respublikos Seimas, Įstatymas
¶12 Lietuvos Respublikos investicijų įstatymo 2, 12, 13 straipsnių pakeitimo ir papildymo įstatymas
5.
¶13 Lietuvos Respublikos Seimas, Įstatymas
¶14 Lietuvos Respublikos investicijų įstatymo 8 straipsnio pakeitimo įstatymas
6.
¶15 Lietuvos Respublikos Seimas, Įstatymas
¶16 Lietuvos Respublikos investicijų įstatymo 13 straipsnio pakeitimo įstatymas
7.
¶17 Lietuvos Respublikos Seimas, Įstatymas
¶18 Lietuvos Respublikos investicijų įstatymo 8 ir 13 straipsnių pakeitimo įstatymas
8.
¶19 Lietuvos Respublikos Seimas, Įstatymas
¶20 Lietuvos Respublikos investicijų įstatymo 2, 4 straipsnių papildymo ir pakeitimo ir Įstatymo papildymo ketvirtuoju-1 skirsniu įstatymas
9.
¶21 Lietuvos Respublikos Seimas, Įstatymas
¶22 Lietuvos Respublikos investicijų įstatymo 13 straipsnio pakeitimo įstatymas
10.
¶23 Lietuvos Respublikos Seimas, Įstatymas
¶24 Lietuvos Respublikos investicijų įstatymo 12, 13 straipsnių pakeitimo ir papildymo įstatymas
11.
¶25 Lietuvos Respublikos Seimas, Įstatymas
¶26 Lietuvos Respublikos investicijų įstatymo 2 ir 13 straipsnių papildymo įstatymas
12.
¶27 Lietuvos Respublikos Seimas, Įstatymas
¶28 Lietuvos Respublikos investicijų įstatymo Nr. VIII-1312 12 ir 13 straipsnių pakeitimo įstatymas
13.
¶29 Lietuvos Respublikos Seimas, Įstatymas
¶30 Lietuvos Respublikos investicijų įstatymo Nr. VIII-1312 8 straipsnio pakeitimo įstatymas
14.
¶31 Lietuvos Respublikos Seimas, Įstatymas
¶32 Lietuvos Respublikos investicijų įstatymo Nr. VIII-1312 15-2 straipsnio pakeitimo įstatymas
15.
¶33 Lietuvos Respublikos Seimas, Įstatymas
¶34 Lietuvos Respublikos investicijų įstatymo Nr. VIII-1312 7, 13 ir 15-2 straipsnių pakeitimo įstatymas
16.
¶35 Lietuvos Respublikos Seimas, Įstatymas
¶36 Lietuvos Respublikos investicijų įstatymo Nr. VIII-1312 13 straipsnio pakeitimo įstatymas
17.
¶37 Lietuvos Respublikos Seimas, Įstatymas
¶38 Lietuvos Respublikos investicijų įstatymo Nr. VIII-1312 12 straipsnio pakeitimo įstatymas
18.
¶39 Lietuvos Respublikos Seimas, Įstatymas
¶40 Lietuvos Respublikos investicijų įstatymo Nr. VIII-1312 2, 12, 13 straipsnių pakeitimo ir Įstatymo papildymo 9-1 straipsniu įstatymas
19.
¶41 Lietuvos Respublikos Seimas, Įstatymas
¶42 Lietuvos Respublikos investicijų įstatymo Nr. VIII-1312 12 straipsnio pakeitimo įstatymas
20.
¶43 Lietuvos Respublikos Seimas, Įstatymas
¶44 Lietuvos Respublikos investicijų įstatymo Nr. VIII-1312 15-1 ir 15-2 straipsnių pakeitimo įstatymas
21.
¶45 Lietuvos Respublikos Seimas, Įstatymas
¶46 Lietuvos Respublikos investicijų įstatymo Nr. VIII-1312 15-2 straipsnio pakeitimo įstatymas
22.
¶47 Lietuvos Respublikos Seimas, Įstatymas
¶48 Lietuvos Respublikos investicijų įstatymo Nr. VIII-1312 8 straipsnio pakeitimo įstatymas
23.
¶49 Lietuvos Respublikos Seimas, Įstatymas
¶50 Lietuvos Respublikos investicijų įstatymo Nr. VIII-1312 1, 2, 9-1, 12, 13 straipsnių pakeitimo ir Įstatymo papildymo ketvirtuoju-2 skirsniu įstatymas
24.
¶51 Lietuvos Respublikos Seimas, Įstatymas
¶52 Lietuvos Respublikos investicijų įstatymo Nr. VIII-1312 2 ir 14 straipsnių pakeitimo įstatymas
25.
¶53 Lietuvos Respublikos Seimas, Įstatymas
¶54 Lietuvos Respublikos investicijų įstatymo Nr. VIII-1312 13 straipsnio pakeitimo ir Įstatymo papildymo 13-1 straipsniu įstatymas
26.
¶55 Lietuvos Respublikos Seimas, Įstatymas
¶56 Lietuvos Respublikos investicijų įstatymo Nr. VIII-1312 1, 2, 3, 9-1, 12 ir 13 straipsnių pakeitimo įstatymas
27.
¶57 Lietuvos Respublikos Seimas, Įstatymas
¶58 Lietuvos Respublikos investicijų įstatymo Nr. VIII-1312 13-1 ir 15-5 straipsnių pakeitimo įstatymas
28.
¶59 Lietuvos Respublikos Seimas, Įstatymas
¶60 Lietuvos Respublikos investicijų įstatymo Nr. VIII-1312 12, 13 ir 15-5 straipsnių pakeitimo įstatymas
29.
¶61 Lietuvos Respublikos Seimas, Įstatymas
¶62 Lietuvos Respublikos investicijų įstatymo Nr. VIII-1312 2, 12, 13-1 ir 15-4 straipsnių pakeitimo įstatymas
30.
¶63 Lietuvos Respublikos Seimas, Įstatymas
¶64 Lietuvos Respublikos investicijų įstatymo Nr. VIII-1312 15-5 straipsnio pakeitimo įstatymas
31.
¶65 Lietuvos Respublikos Seimas, Įstatymas
¶66 Lietuvos Respublikos investicijų įstatymo Nr. VIII-1312 2, 4, 13, 15-6, 15-8 straipsnių ir ketvirtojo-1 skirsnio pakeitimo įstatymas
32.
¶67 Lietuvos Respublikos Seimas, Įstatymas
¶68 Lietuvos Respublikos investicijų įstatymo Nr. VIII-1312 1, 2, 10, 15-6, 15-7 ir 15-8 straipsnių pakeitimo įstatymas
33.
¶69 Lietuvos Respublikos Seimas, Įstatymas
¶70 Lietuvos Respublikos investicijų įstatymo Nr. VIII-1312 2, 12, 13, 13-1 straipsnių, ketvirtojo-2 skirsnio pakeitimo ir Įstatymo papildymo 13-2 straipsniu įstatymas
34.
¶71 Lietuvos Respublikos Seimas, Įstatymas
¶72 Lietuvos Respublikos investicijų įstatymo Nr. VIII-1312 2 ir 13 straipsnių pakeitimo įstatymas

### f6ec8e451e85
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 1999-07-30: Lietuvos Respublikos užsienio kapitalo investicijų Lietuvos Respublikoje įstatymas
Register: the cited law is not in force since 1999-07-30.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos užsienio kapitalo investicijų Lietuvos Respublikoje įstatymas; būsena – negalioja; priimtas 1995-06-13; įsigaliojo 1995-08-01; nebegalioja nuo 1999-07-30 (https://e-tar.lt/portal/lt/legalAct/TAR.62AC77FBC51D). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos investicijų įstatymas

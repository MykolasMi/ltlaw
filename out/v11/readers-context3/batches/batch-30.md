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

## Lietuvos Respublikos baudžiamojo kodekso, patvirtinto 2000 m. rugsėjo 26 d. įstatymu Nr. VIII-1968, Baudžiamojo proceso kodekso, patvirtinto 2002 m. kovo 14 d. 
Citing article, whole:
12 straipsnis. Atleidimo nuo baudžiamosios atsakomybės, kai kaltininkas ir nukentėjęs asmuo susitaiko, taikymas
>>> ¶1 Asmenims, pagal senojo Baudžiamojo kodekso [[53^1 straipsnį]] atleistiems nuo baudžiamosios atsakomybės, kai kaltininkas ir nukentėjusysis susitaiko, ir per vienerius metus po susitaikymo padariusiems nusikalstamą veiką, įsigaliojus naujajam Baudžiamajam kodeksui, taikomos naujojo Baudžiamojo kodekso 38 straipsnio 3 ar 4 dalies nuostatos.

### df7d4ebc6bc1
Tool says: the reference is older than the law that has this title today.
Details: „53^1 straipsnį“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas 53^1
Reference: „53^1 straipsnį“ at 12 str. 1 d.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos baudžiamojo kodekso, patvirtinto 2000 m. rugsėjo 26 d. įstatymu Nr. VIII-1968, Baudžiamojo proceso kodekso, patvirtinto 2002 m. kovo 14 d. įstatymu Nr. IX-785, ir Bausmių vykdymo 

---

## Lietuvos Respublikos teisėkūros pagrindų įstatymas
Citing article, whole:
27 straipsnis. Netekę galios teisės aktai
¶1 Įsigaliojus šiam įstatymui, netenka galios:
1) Lietuvos Respublikos įstatymas „Dėl Lietuvos Respublikos įstatymų ir kitų teisės aktų skelbimo ir įsigaliojimo tvarkos“ (Žin., 1993, Nr. 12-296);
2) Lietuvos Respublikos įstatymų ir kitų teisės norminių aktų rengimo tvarkos įstatymas (Žin., 1995, Nr. 41-991);
>>> 3) Lietuvos Respublikos įstatymų ir kitų teisės aktų registro įstatymas (Žin., 1995, Nr. 41-992);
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

### b5d4bab67961
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2014-01-01: Lietuvos Respublikos įstatymų ir kitų teisės aktų registro įstatymas
Register: the cited law is not in force since 2014-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įstatymų ir kitų teisės aktų registro įstatymas; būsena – negalioja; priimtas 1995-05-02; įsigaliojo 1996-01-01; nebegalioja nuo 2014-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.957FAD7D6510). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos teisėkūros pagrindų įstatymas

---

## Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį
Citing article, whole:
8 straipsnis. Nusikaltimai, už kuriuos nuteistiems asmenims amnestija netaikoma
>>> ¶1 Amnestija netaikoma asmenims, nuteistiems už: genocidą pagal Įstatymą „Dėl atsakomybės už Lietuvos gyventojų genocidą“ (nuteistiems iki Baudžiamojo kodekso 71 straipsnio įsigaliojimo), itin pavojingus valstybinius nusikaltimus (Baudžiamojo kodekso 62–71 straipsniai); banditizmą (Baudžiamojo kodekso 75 straipsnis); masines riaušes (Baudžiamojo kodekso 78 straipsnis); neteisėto užsieniečių gabenimo per Lietuvos Respublikos valstybės sieną arba neteisėtai valstybės sieną perėjusių užsieniečių slėpimo ar gabenimo Lietuvos Respublikoje organizavimą (Baudžiamojo kodekso 82^1 straipsnio 3 dalis); susisiekimo kelių ir transporto priemonių sugadinimą (Baudžiamojo kodekso 85 straipsnio 2 ir 3 dalys); tyčinį nužudymą (Baudžiamojo kodekso 104 straipsnis); tyčinį nužudymą sunkinančiomis aplinkybėmis (Baudžiamojo kodekso 105 straipsnis); išžaginimą (Baudžiamojo kodekso 118 straipsnio 2 ir 4 dalys); įkaitų paėmimą (Baudžiamojo kodekso 131^1 straipsnio 2 dalis); prekybą žmonėmis (Baudžiamojo kodekso 131^3 straipsnis); kėsinimąsi į policininko ar policijos rėmėjo gyvybę (Baudžiamojo kodekso 203^1 straipsnis); nusikalstamą susivienijimą (Baudžiamojo kodekso 227^1 straipsnio 2 dalis); teroro aktą (Baudžiamojo kodekso 227^3 straipsnis); neteisėtą stipriai veikiančių ar nuodingųjų medžiagų gaminimą arba realizavimą (Baudžiamojo kodekso 232 straipsnio 2 dalis); neteisėtą psichotropinių ar narkotinių medžiagų gaminimą, įsigijimą, laikymą, gabenimą, siuntimą, pardavimą ar kitokį platinimą (Baudžiamojo kodekso [[232^1 straipsnio 4 ir 5 dalys]]); psichotropinių ar narkotinių medžiagų grobimą (Baudžiamojo kodekso 232^2 straipsnio 2 ir 3 dalys); lenkimą vartoti psichotropines ar narkotines medžiagas (Baudžiamojo kodekso 232^5 straipsnio 2 ir 3 dalys); radioaktyviųjų medžiagų grobimą (Baudžiamojo kodekso 234^2 straipsnis); nusikalstamų grupių ginklavimą (Baudžiamojo kodekso 234^4 straipsnis); orlaivio nuvarymą (Baudžiamojo kodekso 249^2 straipsnis); plėšimą (Baudžiamojo kodekso 272 straipsnio 2 ir 3 dalys); turto prievartavimą (Baudžiamojo kodekso 273 straipsnio 3 dalis); kyšio priėmimą (Baudžiamojo kodekso 282 straipsnio 3 dalis); kontrabandą (Baudžiamojo kodekso 312 straipsnio 3 dalis); karo nusikaltimus (Baudžiamojo kodekso 333–339 straipsniai).

### bafad34fd694
Tool says: the reference is older than the law that has this title today.
Details: „232^1 straipsnio 4 ir 5 dalys“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas 232^1
Reference: „232^1 straipsnio 4 ir 5 dalys“ at 8 str. 1 d.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį

---

## Lietuvos Respublikos rinkliavų įstatymas
Citing article, whole:
18 straipsnis. Įstatymo įsigaliojimas
1. Šis įstatymas įsigalioja nuo 2001 m. sausio 1 d., išskyrus 17 straipsnį.
2. Įsigaliojus šiam įstatymui, netenka galios:
>>> 1) Lietuvos Respublikos žyminio mokesčio įstatymas (Žin., 1994, Nr.51-950, Nr.89-1712; 1995, Nr.47-1135; 1996, Nr.18-462, Nr.46-1112, Nr.116-2691; 1997, Nr.33-810, Nr.97-2443; 1998, Nr.98-2714);
2) Lietuvos Respublikos vietinių rinkliavų įstatymas (Žin., 1996, Nr.57-1339; 1997, Nr.58-1329; 1998, Nr.38-998).

### a66b6f3bb965
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2001-01-01: Žyminio mokesčio įstatymas
Register: the cited law is not in force since 2001-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Žyminio mokesčio įstatymas; būsena – negalioja; priimtas 1994-06-23; įsigaliojo 1994-07-08; nebegalioja nuo 2001-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.6DF39F2BB769). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos rinkliavų įstatymas

---

## Dėl amnestijos
Citing article, whole:
1 straipsnis.
¶1 Atleisti nuo neatliktosios bausmės dalies asmenis, nuteistus iki 1990 m. kovo 10 d. imtinai, išskyrus nuteistus už šiuos nusikaltimus:
>>> ¶2 banditizmą (Baudžiamojo kodekso 75 straipsnis); masines riaušes (Baudžiamojo kodekso 78 straipsnis); susisiekimo kelių ir transporto priemonių sugadinimą (Baudžiamojo kodekso 85 straipsnis); tyčinį nužudymą (Baudžiamojo kodekso [[104 straipsnis]]); tyčinį nužudymą sunkinančiomis aplinkybėmis (Baudžiamojo kodekso [[105 straipsnis]]); tyčinį sunkų kūno sužalojimą (Baudžiamojo kodekso [[111 straipsnio 2 dalis]]); išžaginimą (Baudžiamojo kodekso [[118 straipsnio 3 ir 4 dalys]]); įkaitų paėmimą (Baudžiamojo kodekso [[131^1 straipsnis]]); kėsinimąsi į policininko ar policijos rėmėjo gyvybę (Baudžiamojo kodekso [[203^1 straipsnis]]); chuliganizmą (Baudžiamojo kodekso [[225 straipsnio 3 dalis]]); neteisėtą narkotinių priemonių gaminimą, įsigijimą, laikymą, gabenimą, siuntimą arba realizavimą (Baudžiamojo kodekso [[232^1 straipsnio 3 ir 4 dalys]]); narkotinių priemonių grobimą (Baudžiamojo kodekso 232^2 straipsnio 2 ir 3 dalys); neteisėtą šaunamojo ginklo, šaudmenų ir sprogstamųjų medžiagų nešiojimą, laikymą, įsigijimą, gaminimą ir realizavimą (Baudžiamojo kodekso 234 straipsnio 2 dalis); šaunamojo ginklo, šaudmenų ar sprogstamųjų medžiagų grobimą, plėšimą (Baudžiamojo kodekso 234^1 straipsnis); orlaivio nuvarymą (Baudžiamojo kodekso 249^2 straipsnis); plėšimą (Baudžiamojo kodekso 272 straipsnis); turto prievartavimą (Baudžiamojo kodekso 273 straipsnis); laisvės atėmimo įstaigų darbo dezorganizavimą (Baudžiamojo kodekso 303 straipsnis).

### ec67574662bd
Tool says: the reference is older than the law that has this title today.
Details: „104 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „104 straipsnis“ at 1 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### b1ede0e78b1b
Tool says: the reference is older than the law that has this title today.
Details: „105 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „105 straipsnis“ at 1 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### 49b0c045027f
Tool says: the reference is older than the law that has this title today.
Details: „111 straipsnio 2 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „111 straipsnio 2 dalis“ at 1 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### 3b75a92a0c4a
Tool says: the reference is older than the law that has this title today.
Details: „118 straipsnio 3 ir 4 dalys“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „118 straipsnio 3 ir 4 dalys“ at 1 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### e39d722232e6
Tool says: the reference is older than the law that has this title today.
Details: „131^1 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „131^1 straipsnis“ at 1 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### 1c98f67820c4
Tool says: the reference is older than the law that has this title today.
Details: „203^1 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „203^1 straipsnis“ at 1 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### 88b77dc95c43
Tool says: the reference is older than the law that has this title today.
Details: „225 straipsnio 3 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „225 straipsnio 3 dalis“ at 1 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### ef42211aa065
Tool says: the reference is older than the law that has this title today.
Details: „232^1 straipsnio 3 ir 4 dalys“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „232^1 straipsnio 3 ir 4 dalys“ at 1 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

---

## Lietuvos Respublikos pelno mokesčio įstatymas
Citing article, whole:
59 straipsnis. Įstatymo įsigaliojimas ir taikymas
1. Įstatymas, išskyrus 2 straipsnio 18 dalies 5 punktą, 40 straipsnį, 42 straipsnio 4 dalies 3 punktą, įsigalioja nuo 2002 m. sausio 1 d.
2. Įstatymo 2 straipsnio 18 dalies 5 punkto nuostatos įsigalioja nuo 2003 m. sausio 1 d.
3. Įstatymo 42 straipsnio 4 dalies 3 punkto nuostatos įsigalioja nuo 2004 m. sausio 1 d.
4. Įstatymo 40 straipsnio nuostatos taikomos nuo 2004 metais prasidėjusio mokestinio laikotarpio pradžios.
5. Įstatymo 58 straipsnio 3 dalies nuostatos galioja iki 2003 metais prasidėjusio mokestinio laikotarpio pradžios.
6. Šis Įstatymas taikomas vienetams, kurių mokestinis laikotarpis prasideda 2002 metais.
>>> 7. Lietuvos Respublikos juridinių asmenų pelno mokesčio įstatymas taikomas vienetams, kurių mokestinis laikotarpis nesutampa su kalendoriniais metais, iki 2002 metais pasibaigsiančio mokestinio laikotarpio pabaigos, išskyrus atvejus, kai vienetai mokestį apskaičiuoja ir sumoka į biudžetą kaip mokestį išskaičiuojantys asmenys.
8. Pasiūlyti Lietuvos Respublikos Vyriausybei parengti šiam Įstatymui įgyvendinti reikalingus teisės aktus.
9. Individualių (personalinių) įmonių ir ūkinių bendrijų nuo 2002 m. liepos 1 d. sumokėta (išieškota) fizinių asmenų pajamų mokesčio, avansinio fizinių asmenų pajamų mokesčio ir išskaičiuoto prie šaltinio fizinių asmenų pajamų mokesčio (išskyrus fizinių asmenų pajamų mokesčio, išskaičiuoto nuo fiziniams asmenims išmokamų sumų) mokestinė nepriemoka įskaitoma ta pačia tvarka kaip ir pelno mokestis, avansinis pelno mokestis ir išskaičiuotas prie šaltinio pelno mokestis.
10. Šio įstatymo 40 straipsnis santykiams, susijusiems su naujos branduolinės (atominės) elektrinės projektu ir su juo susijusiais klausimais, taikomas tiek, kiek jų nereglamentuoja Branduolinės (atominės) elektrinės įstatymas.

### 4ebcf5e5fe7c
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2003-01-01: Lietuvos Respublikos juridinių asmenų pelno mokesčio įstatymas
Register: the cited law is not in force since 2003-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos juridinių asmenų pelno mokesčio įstatymas; būsena – negalioja; priimtas 1990-07-31; įsigaliojo 1991-01-01; nebegalioja nuo 2003-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.84CB75BE0C44). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos pelno mokesčio įstatymas

---

## Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį
Citing article, whole:
8 straipsnis. Nusikaltimai, už kuriuos nuteistiems asmenims amnestija netaikoma
>>> ¶1 Amnestija netaikoma asmenims, nuteistiems už: genocidą pagal Įstatymą „Dėl atsakomybės už Lietuvos gyventojų genocidą“ (nuteistiems iki Baudžiamojo kodekso 71 straipsnio įsigaliojimo), itin pavojingus valstybinius nusikaltimus (Baudžiamojo kodekso 62–71 straipsniai); banditizmą (Baudžiamojo kodekso 75 straipsnis); masines riaušes (Baudžiamojo kodekso 78 straipsnis); neteisėto užsieniečių gabenimo per Lietuvos Respublikos valstybės sieną arba neteisėtai valstybės sieną perėjusių užsieniečių slėpimo ar gabenimo Lietuvos Respublikoje organizavimą (Baudžiamojo kodekso 82^1 straipsnio 3 dalis); susisiekimo kelių ir transporto priemonių sugadinimą (Baudžiamojo kodekso 85 straipsnio 2 ir 3 dalys); tyčinį nužudymą (Baudžiamojo kodekso 104 straipsnis); tyčinį nužudymą sunkinančiomis aplinkybėmis (Baudžiamojo kodekso 105 straipsnis); išžaginimą (Baudžiamojo kodekso 118 straipsnio 2 ir 4 dalys); įkaitų paėmimą (Baudžiamojo kodekso 131^1 straipsnio 2 dalis); prekybą žmonėmis (Baudžiamojo kodekso 131^3 straipsnis); kėsinimąsi į policininko ar policijos rėmėjo gyvybę (Baudžiamojo kodekso 203^1 straipsnis); nusikalstamą susivienijimą (Baudžiamojo kodekso 227^1 straipsnio 2 dalis); teroro aktą (Baudžiamojo kodekso 227^3 straipsnis); neteisėtą stipriai veikiančių ar nuodingųjų medžiagų gaminimą arba realizavimą (Baudžiamojo kodekso 232 straipsnio 2 dalis); neteisėtą psichotropinių ar narkotinių medžiagų gaminimą, įsigijimą, laikymą, gabenimą, siuntimą, pardavimą ar kitokį platinimą (Baudžiamojo kodekso 232^1 straipsnio 4 ir 5 dalys); psichotropinių ar narkotinių medžiagų grobimą (Baudžiamojo kodekso 232^2 straipsnio 2 ir 3 dalys); lenkimą vartoti psichotropines ar narkotines medžiagas (Baudžiamojo kodekso 232^5 straipsnio 2 ir 3 dalys); radioaktyviųjų medžiagų grobimą (Baudžiamojo kodekso 234^2 straipsnis); nusikalstamų grupių ginklavimą (Baudžiamojo kodekso 234^4 straipsnis); orlaivio nuvarymą (Baudžiamojo kodekso 249^2 straipsnis); plėšimą (Baudžiamojo kodekso 272 straipsnio 2 ir 3 dalys); turto prievartavimą (Baudžiamojo kodekso [[273 straipsnio 3 dalis]]); kyšio priėmimą (Baudžiamojo kodekso 282 straipsnio 3 dalis); kontrabandą (Baudžiamojo kodekso 312 straipsnio 3 dalis); karo nusikaltimus (Baudžiamojo kodekso 333–339 straipsniai).

### ec7e6d0fd831
Tool says: the reference is older than the law that has this title today.
Details: „273 straipsnio 3 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas 273 str. 3 d.
Reference: „273 straipsnio 3 dalis“ at 8 str. 1 d.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos dešimties metų sukaktį

---

## Dėl Lietuvos Respublikos valstybinės kalbos įstatymo įgyvendinimo
Citing article, whole:
3 straipsnis
¶1 Veiklos branduolinės energetikos srityje ir kitos veiklos, susijusios su branduolinių ir (arba) branduolinio kuro ciklo medžiagų naudojimu, dokumentuose, išskyrus viešojo administravimo subjektų priimtus administracinius sprendimus, leidžiama vartoti Tarptautinės atominės energijos agentūros (TATENA) oficialiąsias kalbas. Kai tokie dokumentai teikiami valstybinį reglamentavimą ir priežiūrą atliekančioms institucijoms, susirašinėjama valstybine kalba – lietuvių kalba, o pridedami dokumentai gali būti pateikti viena iš TATENA oficialiųjų kalbų. Valstybinį reglamentavimą ir priežiūrą vykdančios institucijos reikalavimu privaloma pateikti pridedamų dokumentų vertimus į valstybinę kalbą – lietuvių kalbą.
¶2 Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
¶3 RESPUBLIKOS PREZIDENTAS ALGIRDAS BRAZAUSKAS
¶4 ______________
¶5 Pakeitimai:
1.
¶6 Lietuvos Respublikos Seimas, Įstatymas
¶7 ĮSTATYMO "DĖL LIETUVOS RESPUBLIKOS VALSTYBINĖS KALBOS ĮSTATYMO ĮGYVENDINIMO" 3 STRAIPSNIO PAKEITIMO ĮSTATYMAS
¶8 Šis įstatymas įsigalioja 2011 m. spalio 1 d.
¶9 *** Pabaiga ***
¶10 Redagavo Aušrinė Trapinskienė (2011-07-29)
¶11 [email protected]

### edc53d46a288
Tool says: two units in force carry the same number.
Details: level: article; number(s) printed twice: 3
Adopted / register number of the citing law: Dėl Lietuvos Respublikos valstybinės kalbos įstatymo įgyvendinimo

---

## Lietuvos Respublikos akcinių bendrovių "Būtingės nafta", "Mažeikių nafta" ir "Naftotiekis" reorganizavimo įstatymas
Citing article, whole:
5 straipsnis. Baigiamosios nuostatos
>>> ¶1 Įsigaliojus šiam įstatymui, netenka galios Investicijų į akcines bendroves “Būtingės nafta”, “Mažeikių nafta” bei “Naftotiekis” ir reikalavimų akcijų paketų savininkams įstatymas (Žin., 1998, Nr.44-1200).
¶2 Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
¶3 RESPUBLIKOS PREZIDENTAS VALDAS ADAMKUS
¶4 __________________
¶5 Pakeitimai:
1.
¶6 Lietuvos Respublikos Seimas, Įstatymas
¶7 LIETUVOS RESPUBLIKOS AKCINIŲ BENDROVIŲ „BŪTINGĖS NAFTA“, „MAŽEIKIŲ NAFTA“ IR „NAFTOTIEKIS“ REORGANIZAVIMO ĮSTATYMO 3 STRAIPSNIO PAKEITIMO IR PAPILDYMO ĮSTATYMAS
2.
¶8 Lietuvos Respublikos Seimas, Įstatymas
¶9 LIETUVOS RESPUBLIKOS AKCINIŲ BENDROVIŲ „BŪTINGĖS NAFTA“, „MAŽEIKIŲ NAFTA“ IR „NAFTOTIEKIS“ REORGANIZAVIMO ĮSTATYMO 3, 4 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
3.
¶10 Lietuvos Respublikos Seimas, Įstatymas
¶11 LIETUVOS RESPUBLIKOS AKCINIŲ BENDROVIŲ "BŪTINGĖS NAFTA", "MAŽEIKIŲ NAFTA" IR "NAFTOTIEKIS" REORGANIZAVIMO ĮSTATYMO 3 IR 4 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
4.
¶12 Lietuvos Respublikos Seimas, Įstatymas
¶13 AKCINIŲ BENDROVIŲ „BŪTINGĖS NAFTA“, „MAŽEIKIŲ NAFTA“ IR „NAFTOTIEKIS“ REORGANIZAVIMO ĮSTATYMO 3 STRAIPSNIO PAKEITIMO ĮSTATYMAS
¶14 Įstatymas įsigalioja nuo 2002 m. balandžio 1 d.
5.
¶15 Lietuvos Respublikos Seimas, Įstatymas
¶16 AKCINIŲ BENDROVIŲ „BŪTINGĖS NAFTA“, „MAŽEIKIŲ NAFTA“ IR „NAFTOTIEKIS“ REORGANIZAVIMO ĮSTATYMO 3 IR 4 STRAIPSNIŲ PAKEITIMO IR PAPILDYMO ĮSTATYMAS
6.
¶17 Lietuvos Respublikos Seimas, Įstatymas
¶18 AKCINIŲ BENDROVIŲ „BŪTINGĖS NAFTA“, „MAŽEIKIŲ NAFTA“ IR „NAFTOTIEKIS“ REORGANIZAVIMO ĮSTATYMO 3 STRAIPSNIO PAKEITIMO ĮSTATYMAS
7.
¶19 Lietuvos Respublikos Seimas, Įstatymas
¶20 AKCINIŲ BENDROVIŲ „BŪTINGĖS NAFTA“, „MAŽEIKIŲ NAFTA“ IR „NAFTOTIEKIS“ REORGANIZAVIMO ĮSTATYMO 1 IR 3 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
¶21 *** Pabaiga ***
¶22 Konstitucinio Teismo nutarimai:
1.
¶23 Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2000.10.18, Žin., 2000, Nr. 88-2724 (2000.10.20)
¶24 DĖL LIETUVOS RESPUBLIKOS AKCINIŲ BENDROVIŲ "BŪTINGĖS NAFTA", "MAŽEIKIŲ NAFTA" IR "NAFTOTIEKIS" REORGANIZAVIMO ĮSTATYMO, LIETUVOS RESPUBLIKOS MOKESČIŲ ADMINISTRAVIMO ĮSTATYMO 5 STRAIPSNIO 3 DALIES ATITIKIMO LIETUVOS RESPUBLIKOS KONSTITUCIJAI IR DĖL LIETUVOS RESPUBLIKOS SEIMO NUTARIMO "DĖL STRATEGINIO INVESTUOTOJO PRIPAŽINIMO" ATITIKIMO LIETUVOS RESPUBLIKOS KONSTITUCIJAI IR LIETUVOS RESPUBLIKOS NACIONALINIO SAUGUMO PAGRINDŲ ĮSTATYMUI
2.
¶25 Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
¶26 2003-03-17, Žin., 2003, Nr. 27-1098 (2003-03-19)
¶27 DĖL LIETUVOS RESPUBLIKOS AKCINIŲ BENDROVIŲ „BŪTINGĖS NAFTA", „MAŽEIKIŲ NAFTA" IR „NAFTOTIEKIS" REORGANIZAVIMO ĮSTATYMO 3 STRAIPSNIO 4 DALIES ATITIKTIES LIETUVOS RESPUBLIKOS KONSTITUCIJAI
3.
¶28 Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
¶29 2005-12-12, Žin., 2005, Nr. 146-5332 (2005-12-15)
¶30 DĖL LIETUVOS RESPUBLIKOS AKCINIŲ BENDROVIŲ "BŪTINGĖS NAFTA", "MAŽEIKIŲ NAFTA" IR "NAFTOTIEKIS" REORGANIZAVIMO ĮSTATYMO 4 STRAIPSNIO 2 DALIES (2002 M. BIRŽELIO 4 D. REDAKCIJA) ATITIKTIES LIETUVOS RESPUBLIKOS KONSTITUCIJAI IR DĖL PAREIŠKĖJO - MAŽEIKIŲ RAJONO APYLINKĖS TEISMO PRAŠYMO IŠTIRTI, AR LIETUVOS RESPUBLIKOS AKCINIŲ BENDROVIŲ "BŪTINGĖS NAFTA", "MAŽEIKIŲ NAFTA" IR "NAFTOTIEKIS" REORGANIZAVIMO ĮSTATYMO 3 STRAIPSNIO 8 DALIS (2002 M. BIRŽELIO 4 D. REDAKCIJA) NEPRIEŠTARAUJA LIETUVOS RESPUBLIKOS KONSTITUCIJAI
¶31 *** Pabaiga ***
¶32 Redagavo Aušrinė Trapinskienė (2011-04-06)
¶33 [email protected]

### fe166d655c9b
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 1998-10-14: Lietuvos Respublikos investicijų į akcines bendroves "Būtingės nafta", "Mažeikių nafta" bei "Naftotiekis" ir r
Register: the cited law is not in force since 1998-10-14.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos investicijų į akcines bendroves "Būtingės nafta", "Mažeikių nafta" bei "Naftotiekis" ir reikalavimų akcijų paketų savininkams įstatymas; būsena – negalioja; priimtas 1998-04-28; įsigaliojo 1998-05-13; nebegalioja nuo 1998-10-14 (https://e-tar.lt/portal/lt/legalAct/TAR.9C10786A65CA). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos akcinių bendrovių "Būtingės nafta", "Mažeikių nafta" ir "Naftotiekis" reorganizavimo įstatymas

---

## Lietuvos Respublikos gyventojų pajamų mokesčio įstatymas
Citing article, whole:
19 straipsnis. Parduoto ar kitaip perleisto nuosavybėn ne individualios veiklos turto ir individualios veiklos turtui priskirto nekilnojamojo pagal prigimtį daikto, realizuotų išvestinių finansinių priemonių įsigijimo kaina ir su to turto ar daikto pardavimu ar kitokiu perleidimu, išvestinių finansinių priemonių realizavimu susijusios išlaidos
1. Pardavus ar kitaip perleidus nuosavybėn ne individualios veiklos turtą, išskyrus atliekas, ir (ar) individualios veiklos turtui priskirtą (visą ar jo dalį) nekilnojamąjį pagal prigimtį daiktą, taip pat realizavus išvestines finansines priemones, iš gautų pajamų šiame straipsnyje nustatyta tvarka gali būti atimta:
1) turto įsigijimo kaina;
2) su šio turto pardavimu arba kitokiu perleidimu nuosavybėn ar išvestinės finansinės priemonės realizavimu susiję teisės aktuose nustatyti privalomi mokėjimai.
>>> 2. Turto įsigijimo kainai priskiriamos išlaidos, patirtos įsigyjant turtą, įskaitant su šio turto įsigijimu susijusius teisės aktuose nustatytus privalomus mokėjimus, taip pat savo ar sutuoktinio lėšomis (įskaitant tam tikslui panaudotas pasiskolintas lėšas) atlikto turto rekonstravimo ir (arba) kapitalinio remonto, kaip jie apibrėžiami Lietuvos Respublikos statybos įstatyme, išlaidos. Tuo atveju, kai turtas yra pasigamintas paties gyventojo, turto įsigijimo kaina laikomos visos to turto pagaminimo, rekonstravimo ir (arba) kapitalinio remonto išlaidos (įskaitant tam tikslui panaudotas pasiskolintas lėšas). Jeigu parduodamas ar kitaip perleidžiamas nuosavybėn turtas (ar jo dalis) yra ar kuriuo nors metu buvo priskirtas individualios veiklos turtui, jo įsigijimo kaina mažinama iš individualios veiklos pajamų atskaityta šio turto įsigijimo kainos dalimi. Jeigu gyventojas negali objektyviai pagrįsti, kuri konkreti (kada įsigyta) keliais sandoriais įgyto vienarūšio, individualiais požymiais neapibūdinto turto dalis perleidžiama, iš pajamų pirmiausia atskaitoma anksčiausiai už tokį turtą (jo dalį) sumokėta įsigijimo kaina (jos dalis).
3. Leidžiama atimti tik tas sumas, kurios pagrindžiamos dokumentais, turinčiais visą Lietuvos Respublikos finansinės apskaitos įstatyme ir kituose teisės aktuose, reglamentuojančiuose apskaitos dokumentų privalomą informaciją, numatytą apskaitos dokumentų privalomą informaciją, ir (arba) galiojančiais sandoriais, ir (arba) užsienio vienetų bei gyventojų surašytais dokumentais, jei iš šių dokumentų galima nustatyti ūkinės operacijos turinį.
4. Šio Įstatymo 11 straipsnyje nurodytu atveju parduotų akcijų (dalių, pajų) įsigijimo kaina yra lygi:
1) visų gyventojo į vieneto kapitalą įneštų už šio Įstatymo 11 straipsnio nustatytu atveju parduodamas akcijas (dalis, pajus) įnašų vertei. Įnašų vertė yra lygi jų vertei įnešimo metu, įskaitant turto (jei įnašas buvo įneštas turtu) vertės padidėjimą dėl turto indeksavimo arba perkainojimo, jeigu jį atlikti vienetą įpareigojo Lietuvos Respublikos teisės aktai, ir (arba)
2) akcijų (dalių, pajų) įsigijimo antrinėje rinkoje kainai, kai akcijos (dalys, pajai) buvo įsigytos antrinėje rinkoje.
5. Kai gyventojas parduoda ar kitaip perleidžia nuosavybėn akcijas (dalis, pajus), šio Įstatymo 2 straipsnio 14 dalies 7 ir 8 punktuose nurodytais atvejais gautas mainais į įsigyjamojo vieneto akcijas (dalis, pajus), parduodamų ar kitaip perleidžiamų nuosavybėn akcijų (dalių, pajų) įsigijimo kaina yra lygi turėtų įsigyjamojo vieneto akcijų (dalių, pajų) įsigijimo kainai.
6. Lietuvos Respublikos Vyriausybė turi teisę nustatyti turto įsigijimo kainos nustatymo tam tikrais atvejais taisykles.

### 9688d7a618f0
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „turto rekonstravimo ir kapitalinio remonto“ apibrėžiama pagal  statybos įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta
A possible definition in the cited law: ['sentence', '2 str. 53 d.']
Every line of the cited law that uses the term in a defining sentence: 51. Statinio griovimas – statybos rūšis, kurios tikslas – suardyti (išmontuoti) visas statinio konstrukcijas (išskyrus statinio rekonstravimui ar kapitaliniam remontui priskirtinus statybos darbus). | 53. Statinio kapitalinis remontas – statyba, kurios tikslas – pertvarkyti statinį: pakeisti statinio laikančiąsias konstrukcijas, nekeičiant statinio išorės matmenų (ilgio, pločio, aukščio ir pan.). | 73. Statinio remontas – statinio kapitalinis ar paprastasis remontas. | 4) kapitalinio remonto projektas – ypatingojo ar neypatingojo statinio kapitaliniam remontui; kultūros paveldo statinio kapitaliniam remontui; | 8) kapitalinio remonto aprašas – nesudėtingojo statinio kapitaliniam remontui; | 6) kai žemės sklype (teritorijoje), kurio nuosavybės teise ar kita valdymo ir naudojimo teise nevaldo statytojas (užsakovas), numatoma vykdyti statybos darbus ir šio įstatymo 3 straipsnio 2 dalies 1 punkte nustatytais atvejais neprivaloma žemės sklypo (teritorijos), kuriame statomas statinys, valdyti nuosavybės teise arba valdyti ir naudoti kitais Lietuvos Respublikos įstatymų nustatytais pagrindais; kai statomi inžineriniai tinklai, kuriems statyti teritorijų planavimo dokumentu buvo įformintas suformuotas inžinerinių tinklų koridorius, arba statinius statyti ar rekonstruoti mažesniais negu n […]
Adopted / register number of the citing law: Lietuvos Respublikos gyventojų pajamų mokesčio įstatymas

---

## Lietuvos Respublikos juridinių asmenų nemokumo įstatymas
Citing article, whole:
154 straipsnis. Įstatymo taikymas
¶1 Įsigaliojus šiam įstatymui, kituose teisės aktuose:
1) vartojamos sąvokos „bankroto administratorius“ ir „restruktūrizavimo administratorius“ atitinka šiame įstatyme vartojamą sąvoką „nemokumo administratorius“;
2) nurodytas juridinio asmens teisinis statusas „bankrutavęs“ atitinka šiame įstatyme nurodytą juridinio asmens teisinį statusą „likviduojamas dėl bankroto“;
>>> 3) nuorodos į Įmonių restruktūrizavimo įstatymą ar Įmonių bankroto įstatymą laikomos nuorodomis į Lietuvos Respublikos juridinių asmenų nemokumo įstatymą.

### 6e8cb83972a5
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2020-01-01: Lietuvos Respublikos įmonių restruktūrizavimo įstatymas
Register: the cited law is not in force since 2020-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įmonių restruktūrizavimo įstatymas; būsena – negalioja; priimtas 2001-03-20; įsigaliojo 2001-07-01; nebegalioja nuo 2020-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.C69847B389DF). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos juridinių asmenų nemokumo įstatymas

---

## Lietuvos Respublikos įstatymas dėl amnestijos akto
Citing article, whole:
5 straipsnis. Amnestija ir žalos atlyginimas
>>> 1. Asmenims (išskyrus nepilnamečius), kurie atlieka laisvės atėmimo bausmę už piktnaudžiavimą oficialiais įgaliojimais (Baudžiamojo kodekso [[74^2 straipsnis]]); neteisėtą šaunamojo ginklo, šaudmenų, sprogmenų ir sprogstamųjų medžiagų nešiojimą, laikymą, įgijimą, gaminimą ir realizavimą (Baudžiamojo kodekso 234 straipsnio 2 dalis); vagystę (Baudžiamojo kodekso 271 straipsnio 4 dalis); turto pasisavinimą arba iššvaistymą (Baudžiamojo kodekso 275 straipsnio 3 dalis); turto sunaikinimą arba sužalojimą tyčia (Baudžiamojo kodekso 278 straipsnio 2 dalis); piktnaudžiavimą tarnyba (Baudžiamojo kodekso 285 straipsnio 2 dalis); tarnybos įgaliojimų viršijimą (Baudžiamojo kodekso 287 straipsnio 2 dalis); paskolos panaudojimą ne pagal paskirtį (Baudžiamojo kodekso 314 straipsnio 2 dalis); mokesčių ir įmokų vengimą (Baudžiamojo kodekso 325 straipsnio 2 ir 4 dalys); neteisėtą banko paskolos išdavimą (Baudžiamojo kodekso [[326^1 straipsnio 2 dalis]]); nepateisinamai rizikingą banko operaciją (Baudžiamojo kodekso [[326^2 straipsnis]]); netikrų pinigų ar vertybinių popierių pagaminimą, laikymą arba paleidimą apyvarton (Baudžiamojo kodekso [[327 straipsnio 2 dalis]]); netikrų pašto ženklų, važiavimo bilietų pagaminimą (Baudžiamojo kodekso [[328 straipsnio 2 dalis]]); netikrų banderolių prekėms ar kitų specialių ženklų gaminimą, realizavimą, laikymą ar naudojimą (Baudžiamojo kodekso [[328^1 straipsnis]]); banko paskolos gavimą apgaule (Baudžiamojo kodekso [[329^1 straipsnis]]); piktybinį vengimą sugrąžinti paskolą (Baudžiamojo kodekso [[329^2 straipsnis]]), amnestija taikoma tik tuo atveju, jei jie yra atlyginę ne mažiau kaip trečdalį nusikaltimu padarytos materialinės žalos (jei nusikaltimu buvo padaryta materialinė žala), privalomos atlyginti pagal teismo nuosprendį ar sprendimą.
2. Asmenims, atlyginusiems šio straipsnio 1 dalies nustatytą materialinės žalos dydį po amnestijos įvykdymo termino, amnestija taikoma šio įstatymo nustatyta tvarka per 7 dienas nuo materialinės žalos atlyginimo patvirtinimo momento.

### c347d7907c64
Tool says: the reference is older than the law that has this title today.
Details: „326^1 straipsnio 2 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „326^1 straipsnio 2 dalis“ at 5 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### 0ef2dca2e3ce
Tool says: the reference is older than the law that has this title today.
Details: „326^2 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „326^2 straipsnis“ at 5 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### fa59bf819162
Tool says: the reference is older than the law that has this title today.
Details: „327 straipsnio 2 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „327 straipsnio 2 dalis“ at 5 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### 00b1587839d7
Tool says: the reference is older than the law that has this title today.
Details: „328 straipsnio 2 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „328 straipsnio 2 dalis“ at 5 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### b0dbd244c3b4
Tool says: the reference is older than the law that has this title today.
Details: „328^1 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „328^1 straipsnis“ at 5 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### c1c5f90cdc50
Tool says: the reference is older than the law that has this title today.
Details: „329^1 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „329^1 straipsnis“ at 5 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### 94c3f9256673
Tool says: the reference is older than the law that has this title today.
Details: „329^2 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „329^2 straipsnis“ at 5 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### f2fc77498311
Tool says: the reference is older than the law that has this title today.
Details: „74^2 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „74^2 straipsnis“ at 5 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

---

## Lietuvos Respublikos įstatymas dėl užsieniečių teisinės padėties
Citing article, whole:
62^1 straipsnis. Leidimo dirbti sezoninį darbą išdavimas
1. Užsieniečiui, kuris ketina dirbti Lietuvos Respublikoje sezoninį darbą, leidimas dirbti gali būti išduodamas, jeigu:
>>> 1) Lietuvos Respublikoje nėra tinkamo darbuotojo dirbti sezoninį darbą. Sąvoka „tinkamas darbuotojas“ suprantama taip, kaip ji apibrėžta Užimtumo įstatyme;
2) užsieniečio pagrindinė gyvenamoji vieta yra užsienio valstybėje;
3) užsienietis ketina dirbti pagal darbo sutartį, kuri gali būti sudaryta tik tiesiogiai su darbdaviu (Lietuvos Respublikoje įsteigtu juridiniu asmeniu arba fiziniu asmeniu, kuris yra nuolatinis Lietuvos Respublikos gyventojas);
4) užsienietis Lietuvos Respublikoje nuosavybės teise turi tinkamą gyvenamąją patalpą, kurios gyvenamasis plotas, tenkantis kiekvienam pilnamečiam asmeniui, deklaravusiam joje gyvenamąją vietą, būtų ne mažesnis kaip 7 kvadratiniai metrai, ar tokia patalpa naudojasi nuomos ar panaudos pagrindais (jei atitinkama sutartis sudaryta ne trumpesniam kaip leidimo dirbti galiojimo laikotarpiui ir yra įregistruota Lietuvos Respublikos nekilnojamojo turto registre) arba pateikia patvirtintą fizinio ar juridinio asmens įsipareigojimą leidimo dirbti galiojimo laikotarpiu suteikti jam tinkamą gyvenamąją patalpą, atitinkančią šiame punkte nurodytą vienam asmeniui tenkančio gyvenamojo ploto reikalavimą. Kai užsieniečiui tinkamą gyvenamąją patalpą parūpina darbdavys arba jis tarpininkauja surandant tinkamą gyvenamąją patalpą užsieniečiui, turi būti nurodomos nuomos sąlygos leidimo dirbti galiojimo laikotarpiu, o nuomos mokestis leidimo dirbti galiojimo laikotarpiu turi būti ne didesnis negu 30 procentų užsieniečio darbo užmokesčio, atskaičius mokesčius ir valstybinio socialinio draudimo įmokas, ir negali būti automatiškai atskaitomas iš užsieniečio darbo užmokesčio;
5) sezoninis darbas yra įtrauktas į socialinės apsaugos ir darbo ministro patvirtintą sezoninių darbų sąrašą.
2. Užsienietis, turintis leidimą dirbti sezoninį darbą, arba šio straipsnio 1 dalies 4 punkte nurodytas darbdavys ne vėliau kaip per 7 dienas privalo pranešti Užimtumo tarnybai apie užsieniečio pakeistą tinkamą gyvenamąją patalpą.
3. Užsieniečiui, kuris dirba Lietuvos Respublikoje sezoninį darbą, leidimo dirbti galiojimas gali būti pratęstas, jeigu jis pratęsia darbo sutartį su tuo pačiu darbdaviu, arba gali būti išduotas naujas leidimas dirbti, jeigu užsienietis pageidauja pakeisti darbdavį, kai nėra viršijamas šio Įstatymo 61 straipsnio 2 dalyje nurodytas ilgiausias leidimo dirbti galiojimo terminas. Užsienietis gali tik po vieną kartą pratęsti darbo sutartį su tuo pačiu darbdaviu arba pakeisti darbdavį.
4. Valstybinė darbo inspekcija prižiūri, ar užsieniečiui leidimo dirbti sezoninį darbą galiojimo laikotarpiu suteikta gyvenamoji patalpa atitinka šio straipsnio 1 dalies 4 punkte nustatytus reikalavimus.
5. Neteko galios nuo 2026-05-22

### 03a7beebe13c
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „Sąvoka tinkamas darbuotojas suprantama taip“ apibrėžiama pagal  užimtumo įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta
A possible definition in the cited law: ['sentence', '30 str. 3 d.']
Every line of the cited law that uses the term in a defining sentence: none found in the whole law
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl užsieniečių teisinės padėties

---

## Lietuvos Respublikos vietos savivaldos įstatymas
Citing article, whole:
11 straipsnis. Savivaldybės tarybos nario nepriekaištinga reputacija
1. Savivaldybės tarybos narys, pretenduojantis tapti savivaldybės tarybos sudaromų komitetų ar komisijų pirmininku, nelaikomas nepriekaištingos reputacijos, jeigu jis per pastaruosius 3 metus buvo pripažintas šiurkščiai pažeidusiu Lietuvos Respublikos viešųjų ir privačių interesų derinimo įstatymą, taip pat jeigu jis:
1) įstatymų nustatyta tvarka pripažintas kaltu dėl tyčinio nusikaltimo padarymo ir turi neišnykusį ar nepanaikintą teistumą arba nepasibaigusį laidavimo terminą;
2) įstatymų nustatyta tvarka pripažintas kaltu dėl nusikaltimo valstybės tarnybai ir viešiesiems interesams ar dėl korupcinio pobūdžio nusikaltimo, kaip jis apibrėžiamas Lietuvos Respublikos korupcijos prevencijos įstatyme, padarymo ir turi neišnykusį ar nepanaikintą teistumą arba nepasibaigusį laidavimo terminą;
3) įstatymų nustatyta tvarka pripažintas kaltu dėl nusikaltimo, kuriuo padaryta turtinė žala valstybei, ir turi neišnykusį ar nepanaikintą teistumą arba nepasibaigusį laidavimo terminą;
4) įstatymų nustatyta tvarka pripažintas kaltu dėl baudžiamojo nusižengimo valstybės tarnybai ir viešiesiems interesams ar korupcinio pobūdžio baudžiamojo nusižengimo, kaip jis apibrėžiamas Korupcijos prevencijos įstatyme, padarymo ir nuo apkaltinamojo nuosprendžio įsiteisėjimo dienos nepraėjo 3 metai arba yra nepasibaigęs laidavimo terminas;
5) atleistas iš valstybės tarnautojo pareigų už Lietuvos Respublikos valstybės tarnybos įstatyme nurodytus šiurkščius pažeidimus arba Valstybės tarnybos įstatymo numatytu atveju pripažintas padaręs šiurkštų tarnybinį nusižengimą, už kurį turėtų būti skirta tarnybinė nuobauda – atleidimas iš pareigų, ir nuo atleidimo iš pareigų dienos arba nuo pripažinimo padarius šiurkštų tarnybinį nusižengimą dienos nepraėjo 3 metai;
6) atleistas iš darbo, pareigų ar praradęs teisę verstis atitinkama veikla už kituose įstatymuose keliamo nepriekaištingos reputacijos reikalavimo neatitiktį ar elgesio (etikos) normų pažeidimą ir nuo atleidimo iš darbo, pareigų ar teisės verstis atitinkama veikla praradimo dienos nepraėjo 3 metai;
7) atleistas arba pašalintas iš skiriamų arba renkamų pareigų dėl priesaikos ar pasižadėjimo sulaužymo, pareigūno vardo pažeminimo ir nuo atleidimo arba pašalinimo iš pareigų dienos nepraėjo 3 metai;
8) yra ar buvo įstatymų nustatyta tvarka uždraustos organizacijos narys, jeigu nuo narystės pabaigos nepraėjo 3 metai.
>>> 2. Siekiant užtikrinti viešumą ir skaidrumą ir kad savivaldybės tarybos komitetų ir komisijų pirmininkais būtų skiriami tik nepriekaištingos reputacijos, kaip ji apibrėžiama šiame įstatyme, savivaldybės tarybos nariai, tarybos narys, pretenduojantis tapti savivaldybės tarybos sudaromo komiteto ar komisijos pirmininku, privalo užpildyti vidaus reikalų ministro patvirtintos formos deklaraciją, joje pateikdamas duomenis dėl jo atitikties nepriekaištingos reputacijos reikalavimams. Ši deklaracija pateikiama merui ir reglamento nustatyta tvarka skelbiama viešai savivaldybės interneto svetainėje tol, kol savivaldybės tarybos narys eina pareigas, kurioms keliami nepriekaištingos reputacijos reikalavimai.

### c9788e8e8be7
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „būtų skiriami tik nepriekaištingos reputacijos“ apibrėžiama pagal  vietos savivaldos įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta
A possible definition in the cited law: ['heading', '11 str.']
Every line of the cited law that uses the term in a defining sentence: 1. Savivaldybės tarybos narys, pretenduojantis tapti savivaldybės tarybos sudaromų komitetų ar komisijų pirmininku, nelaikomas nepriekaištingos reputacijos, jeigu jis per pastaruosius 3 metus buvo pripažintas šiurkščiai pažeidusiu Lietuvos Respublikos viešųjų ir privačių interesų derinimo įstatymą, taip pat jeigu jis:
Adopted / register number of the citing law: Lietuvos Respublikos vietos savivaldos įstatymas

---

## Lietuvos Respublikos įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymas
Citing article, whole:
5 straipsnis. Papildomos priežiūros objektas
1. Papildoma priežiūra taikoma šio straipsnio 2–5 dalyse nurodytoms prižiūrimoms įmonėms šiose dalyse nustatyta tvarka, nepažeidžiant sektoriaus teisės aktų.
2. Papildoma priežiūra, nurodyta šio įstatymo 7–18 straipsniuose, finansų konglomerato lygiu taikoma prižiūrimoms įmonėms:
1) kurios vadovauja finansų konglomeratui;
2) kurių patronuojančioji įmonė yra mišrios veiklos finansų kontroliuojančioji įmonė, turinti buveinę valstybėje narėje;
3) kurios, nors ir nesusijusios šio įstatymo 2 straipsnio 21 ir 22 dalyse nustatytais ryšiais su kita (kitomis) finansų sektoriaus įmone (įmonėmis), tačiau valdomos bendrai remiantis su šia (šiomis) įmone (įmonėmis) sudaryta (sudarytomis) sutartimi (sutartimis) ar steigimo dokumento (dokumentų) nuostatomis, arba jų ir kitos (kitų) finansų sektoriaus įmonės (įmonių) dauguma administravimo, valdymo ar priežiūros organų narių per finansinius metus iki konsoliduotųjų finansinių ataskaitų rinkinio sudarymo yra tie patys asmenys.
3. Jeigu dalyvaujant Lietuvos Respublikos priežiūros institucijai nustatytas finansų konglomeratas, kuriam priklausančioms prižiūrimoms įmonėms taikoma papildoma priežiūra, kaip numatyta šio straipsnio 2 dalyje, yra pogrupis kito finansų konglomerato, šio įstatymo 6–18 straipsnių nuostatos gali būti taikomos tik pastarajai grupei priklausančioms prižiūrimoms įmonėms ir bet kokia šio įstatymo nuoroda į grupės ir finansų konglomerato sąvokas suprantama kaip nuoroda į pastarąją grupę.
>>> 4. Kiekvienai prižiūrimai įmonei, kuriai netaikoma papildoma priežiūra pagal šio straipsnio 2 ir 3 dalis ir kurios patronuojančioji įmonė yra prižiūrima įmonė arba mišrios veiklos finansų kontroliuojančioji įmonė, kurios turi buveinę užsienio valstybėje, taikoma papildoma priežiūra finansų konglomerato lygiu šio įstatymo [[19 straipsnyje]] nustatyta tvarka.
5. Kitais negu šio straipsnio 2, 3, 4 dalyse nurodytais atvejais, jeigu asmenys dalyvauja vienoje ar keliose prižiūrimose įmonėse arba turi jų kapitalo, arba daro minėtoms įmonėms didelę įtaką, nedalyvaudami jose ar neturėdami jų kapitalo, Lietuvos Respublikos priežiūros institucija turi teisę, atsižvelgdama į papildomos priežiūros tikslus, su kitomis kompetentingomis institucijomis susitarti ir nuspręsti, ar prižiūrimoms įmonėms reikia taikyti papildomą priežiūrą, taikomą finansų konglomerato įmonėms, ir koks privalo būti priežiūros mastas. Norint taikyti papildomą priežiūrą, bent viena iš įmonių privalo būti prižiūrima ir tenkinti šio įstatymo 2 straipsnio 7 dalies 4 ir 5 punktų reikalavimus.
6. Taikant šio straipsnio 5 dalį, asmenų daromą įtaką prižiūrimoms įmonėms nustato Lietuvos Respublikos priežiūros institucija, atsižvelgdama į grupių, kurioms priklauso šios prižiūrimos įmonės, finansinius įsipareigojimus kitoms finansų įmonėms.
7. Papildoma priežiūra finansų konglomerato lygiu nereiškia, kad Lietuvos Respublikos priežiūros institucija atlieka ir individualią mišrios veiklos kontroliuojančiųjų įmonių priežiūrą, ir užsienio valstybių prižiūrimų įmonių, priklausančių finansų konglomeratui, individualią priežiūrą arba neprižiūrimų įmonių, priklausančių finansų konglomeratui, individualią priežiūrą.

### 5aa65b1f443e
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 5 str. 4 d. siunčia į 19 str., o 19 str. 1 d. ( įmonių, priklausančių finansų konglomeratui, papi) siunčia atgal į 5 str. 4 d.
Reference: „19 straipsnyje“ at 5 str. 4 d.
The other provision (19 str. 1 d.): Šio įstatymo 5 straipsnio 4 dalyje nurodytu atveju priežiūros institucijos įvertina, ar prižiūrimoms įmonėms, kurių patronuojančiosios įmonės buveinė yra užsienio valstybėje, taikoma užsienio valstybės priežiūros institucijų priežiūra yra lygiavertė šiame įstatyme nustatytai prižiūrimų įmonių papildomai priežiūrai dėl šio įstatymo 5 straipsnio 2 ir 3 dalyse nurodytų įmonių.
Adopted / register number of the citing law: Lietuvos Respublikos įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymas

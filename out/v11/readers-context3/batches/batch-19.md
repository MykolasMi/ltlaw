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

## Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą
Citing article, whole:
6 straipsnis. Amnestija netaikoma:
1) už nusikaltimus, padarytus laisvės atėmimo vietose;
>>> 2) už valstybės išdavimą (Baudžiamojo kodekso 62
>>> ¶1 straipsnis); šnipinėjimą (Baudžiamojo kodekso [[63 straipsnis]]);
>>> ¶2 diversiją (Baudžiamojo kodekso [[66 straipsnis]]); kenkimą
>>> ¶3 (Baudžiamojo kodekso [[67 straipsnis]]); banditizmą (Baudžiamojo
¶4 kodekso 75 straipsnis); tyčinį nužudymą sunkinančiomis
>>> ¶5 aplinkybėmis (Baudžiamojo kodekso [[105 straipsnis]]); išžaginimą
>>> ¶6 sunkinančiomis aplinkybėmis (Baudžiamojo kodekso 118 straipsnio 3
¶7 ir 4 dalys); nusikalstamo susivienijimo (gaujos) organizavimą,
>>> ¶8 vadovavimą ar dalyvavimą jame (joje) (Baudžiamojo kodekso 227-1
¶9 straipsnis);
3) asmenims, kuriems mirties bausmė pakeista laisvės atėmimu
¶10 arba įkalinimu iki gyvos galvos ir asmenims, padariusiems kelis
¶11 nusikaltimus, jeigu bent dėl vieno iš tų nusikaltimų įstatymas
¶12 amnestijos nenumato, ir asmenims, kuriems jau anksčiau buvo
¶13 taikyta amnestija arba suteikta malonė;
4) už viešus raginimus smurtu pažeisti Lietuvos Respublikos
>>> ¶14 suverenitetą (Baudžiamojo kodekso [[68 straipsnis]]), antivalstybinių
¶15 organizacijų kūrimą ir aktyvų dalyvavimą jų veikloje (Baudžiamojo
¶16 kodekso 70 straipsnis).
¶17 {#19951221AA1153 ;} Nr. 1-1153, 95.12.21, Žin., 1996, Nr. 4-89 (96.01.12)

### 15648be92f51
Tool says: the reference is older than the law that has this title today.
Details: „105 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „105 straipsnis“ at 6 str. 2 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą

### 086deedd27a6
Tool says: the reference is older than the law that has this title today.
Details: „118 straipsnio 3
ir 4 dalys“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „118 straipsnio 3
ir 4 dalys“ at 6 str. 2 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą

### fa2af3a44937
Tool says: the reference is older than the law that has this title today.
Details: „227-1
straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „227-1
straipsnis“ at 6 str. 2 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą

### 170b2b32be8d
Tool says: the reference is older than the law that has this title today.
Details: „62
straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „62
straipsnis“ at 6 str. 2 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą

### 48efddbebc46
Tool says: the reference is older than the law that has this title today.
Details: „63 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „63 straipsnis“ at 6 str. 2 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą

### d2ece5ef1527
Tool says: the reference is older than the law that has this title today.
Details: „66 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „66 straipsnis“ at 6 str. 2 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą

### 925e87570da1
Tool says: the reference is older than the law that has this title today.
Details: „67 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „67 straipsnis“ at 6 str. 2 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą

### f04d234d82ef
Tool says: the reference is older than the law that has this title today.
Details: „68 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „68 straipsnis“ at 6 str. 4 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą

---

## Lietuvos Respublikos įstatymas dėl amnestijos akto
Citing article, whole:
4 straipsnis. Nuteistieji, kuriems netaikoma amnestija
¶1 Šio įstatymo 1 straipsnyje, 3 straipsnio 1 dalyje ir 2 dalies 1, 2 punktuose numatytais atvejais amnestija netaikoma:
1) asmenims, nuteistiems už genocidą pagal Įstatymą „Dėl atsakomybės už Lietuvos gyventojų genocidą“;
2) asmenims, kuriems paskirta laisvės atėmimo iki gyvos galvos bausmė arba mirties bausmė pakeista laisvės atėmimu iki gyvos galvos;
3) asmenims, už tyčinius nusikaltimus nuteistiems laisvės atėmimu daugiau nei 15 metų;
4) asmenims, padariusiems kelis nusikaltimus, jeigu bent dėl vieno iš tų nusikaltimų šis įstatymas amnestijos nenumato;
>>> 5) asmenims, nuteistiems už itin pavojingus valstybinius nusikaltimus (Baudžiamojo kodekso [[62–71 straipsniai]]); banditizmą (Baudžiamojo kodekso [[75 straipsnis]]); masines riaušes (Baudžiamojo kodekso [[78 straipsnis]]); neteisėto užsieniečių gabenimo per Lietuvos Respublikos valstybės sieną arba neteisėtai valstybės sieną perėjusių užsieniečių slėpimo ar gabenimo Lietuvos Respublikoje organizavimą (Baudžiamojo kodekso [[82^1 straipsnio 3 dalis]]); tyčinį nužudymą sunkinančiomis aplinkybėmis (Baudžiamojo kodekso 105 straipsnis); išžaginimą (Baudžiamojo kodekso 118 straipsnio 4 dalis); įkaitų paėmimą (Baudžiamojo kodekso 131^1 straipsnio 2 dalis); prekybą žmonėmis (Baudžiamojo kodekso 131^3 straipsnio 2 dalis); kėsinimąsi į policininko ar policijos rėmėjo gyvybę (Baudžiamojo kodekso 203^1 straipsnis); nusikalstamą susivienijimą (Baudžiamojo kodekso 227^1 straipsnio 2 dalis); teroro aktą (Baudžiamojo kodekso 227^3 straipsnio 3 dalis); neteisėtą psichotropinių ar narkotinių medžiagų gaminimą, įsigijimą, laikymą, gabenimą, siuntimą, pardavimą ar kitokį platinimą (Baudžiamojo kodekso 232^1 straipsnio 4 ir 5 dalys); psichotropinių ar narkotinių medžiagų grobimą (Baudžiamojo kodekso 232^2 straipsnio 3 dalis); radioaktyviųjų medžiagų grobimą (Baudžiamojo kodekso 234^2 straipsnis); nusikalstamų grupių ginklavimą (Baudžiamojo kodekso 234^4 straipsnis); orlaivio nuvarymą (Baudžiamojo kodekso 249^2 straipsnio 2 ir 3 dalys); plėšimą (Baudžiamojo kodekso 272 straipsnio 3 dalis); turto prievartavimą (Baudžiamojo kodekso 273 straipsnio 3 dalis); sukčiavimą (Baudžiamojo kodekso 274 straipsnio 3 dalis); kyšio priėmimą (Baudžiamojo kodekso 282 straipsnio 2 dalis); kontrabandą (Baudžiamojo kodekso [[312 straipsnio 3 dalis]]); karo nusikaltimus (Baudžiamojo kodekso [[333–339 straipsniai]]);
6) asmenims, nuteistiems už nusikaltimus, padarytus laisvės atėmimo vietose.

### 2a72466f6dc3
Tool says: the reference is older than the law that has this title today.
Details: „312 straipsnio 3 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „312 straipsnio 3 dalis“ at 4 str. 1 d. 5 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### 934a544e17d7
Tool says: the reference is older than the law that has this title today.
Details: „333–339 straipsniai“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „333–339 straipsniai“ at 4 str. 1 d. 5 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### bf2ef6aebefb
Tool says: the reference is older than the law that has this title today.
Details: „62–71 straipsniai“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „62–71 straipsniai“ at 4 str. 1 d. 5 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### 2d05d2b6099a
Tool says: the reference is older than the law that has this title today.
Details: „75 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „75 straipsnis“ at 4 str. 1 d. 5 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### 7dbf1656181e
Tool says: the reference is older than the law that has this title today.
Details: „78 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „78 straipsnis“ at 4 str. 1 d. 5 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### 863ba06cb157
Tool says: the reference is older than the law that has this title today.
Details: „82^1 straipsnio 3 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „82^1 straipsnio 3 dalis“ at 4 str. 1 d. 5 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

---

## Lietuvos Respublikos socialinių išmokų perskaičiavimo ir mokėjimo laikinasis įstatymas
Citing article, whole:
1 straipsnis. Įstatymo paskirtis ir taikymas
1. Šis įstatymas nustato socialinių išmokų: valstybinių pensijų ir kitų išmokų, išvardytų šio straipsnio 2 dalies 1–4 punktuose, valstybinių socialinio draudimo pensijų perskaičiavimo ir šių išmokų mokėjimo asmenims, turintiems draudžiamųjų pajamų, tvarką, motinystės, tėvystės, motinystės (tėvystės), nedarbo socialinio draudimo pašalpų, motinystės (tėvystės) išmokų perskaičiavimo ir kompensuojamojo uždarbio socialinio draudimo pašalpoms skaičiuoti naujo maksimalaus dydžio nustatymo tvarką, išmokos vaikui mokėjimo sąlygas ir dydžius.
2. Šis įstatymas taikomas asmenims, gaunantiems šias socialines išmokas:
1) valstybines pensijas, paskirtas ir mokamas pagal Lietuvos Respublikos valstybinių pensijų įstatymą, Lietuvos Respublikos pareigūnų ir karių valstybinių pensijų įstatymą, Lietuvos Respublikos teisėjų valstybinių pensijų įstatymą ir Lietuvos Respublikos mokslininkų valstybinių pensijų laikinąjį įstatymą;
2) kompensacines išmokas, paskirtas ir mokamas pagal Lietuvos Respublikos teatrų ir koncertinių įstaigų įstatymą;
3) rentas, paskirtas ir mokamas pagal Lietuvos Respublikos Prezidento valstybinės rentos įstatymą, Lietuvos Respublikos Lietuvos Nepriklausomybės Akto signatarų statuso įstatymą ir Lietuvos Respublikos kūno kultūros ir sporto įstatymą;
4) šalpos kompensacijas darbingiems darbingo amžiaus asmenims (toliau – šalpos kompensacijos) ir slaugos ar priežiūros (pagalbos) išlaidų tikslines kompensacijas, paskirtas ir mokamas pagal Lietuvos Respublikos valstybinių šalpos išmokų įstatymą;
>>> 5) valstybines socialinio draudimo senatvės pensijas, išskyrus šias pensijas gaunančius asmenis, kuriems nustatytas didelių specialiųjų poreikių lygis, išankstines senatvės, netekto darbingumo pensijas asmenims, netekusiems 45–70 procentų darbingumo (II ir III grupių invalidumo pensijas), ištarnauto laiko pensijas, kurios viršija ribinį valstybinės socialinio draudimo pensijos dydį, valstybines socialinio draudimo našlaičių (maitintojo netekimo) pensijas, kurios viršija pusę ribinio valstybinės socialinio draudimo pensijos dydžio, išskyrus pensijas, nurodytas šio straipsnio 3 dalyje, valstybines socialinio draudimo našlių (maitintojo netekimo) pensijas ir kompensacijas už ypatingas darbo sąlygas, paskirtas ir (arba) mokamas pagal Lietuvos Respublikos valstybinių socialinio draudimo pensijų įstatymą (toliau – Valstybinių socialinio draudimo pensijų įstatymas) ir Lietuvos Respublikos valstybinių socialinio draudimo senatvės pensijų išankstinio mokėjimo įstatymą (toliau – Valstybinių socialinio draudimo senatvės pensijų išankstinio mokėjimo įstatymas);
6) ligos, profesinės reabilitacijos, motinystės, tėvystės, motinystės (tėvystės) socialinio draudimo pašalpas, paskirtas ir mokamas pagal Lietuvos Respublikos ligos ir motinystės socialinio draudimo įstatymą (toliau – Ligos ir motinystės socialinio draudimo įstatymas);
7) ligos socialinio draudimo pašalpas, paskirtas ir mokamas pagal Lietuvos Respublikos nelaimingų atsitikimų darbe ir profesinių ligų socialinio draudimo įstatymą (toliau – Nelaimingų atsitikimų darbe ir profesinių ligų socialinio draudimo įstatymas);
8) motinystės (tėvystės) išmokas, paskirtas ir mokamas statutiniams valstybės tarnautojams (pareigūnams) ir krašto apsaugos sistemos kariams iš valstybės biudžeto lėšų pagal specialiuosius, jų profesinę veiklą reglamentuojančius, teisės aktus;
9) išmoką vaikui, skiriamą ir mokamą pagal Lietuvos Respublikos išmokų vaikams įstatymą;
10) nedarbo socialinio draudimo išmoką, skiriamą ir mokamą pagal Lietuvos Respublikos nedarbo socialinio draudimo įstatymą.
3. Asmenims, kuriems valstybinės socialinio draudimo pensijos paskirtos vadovaujantis Europos Sąjungos socialinės apsaugos sistemų koordinavimo reglamentais ir Lietuvos Respublikos sudarytų tarptautinių sutarčių dėl pensijų mokėjimo nuostatomis, taip pat asmenims, kurie kartu su valstybine socialinio draudimo pensija gauna užsienio valstybės pensiją, šis įstatymas taikomas, jeigu valstybinės socialinio draudimo senatvės pensijos, išskyrus šias pensijas gaunančius asmenis, kuriems nustatytas didelių specialiųjų poreikių lygis, netekto darbingumo pensijos asmenims, netekusiems 45–70 procentų darbingumo (II ir III grupių invalidumo pensijos), arba ištarnauto laiko pensijos ir užsienio valstybės pensijos dydžių suma viršija ribinį valstybinės socialinio draudimo pensijos dydį, o valstybinės socialinio draudimo našlaičių (maitintojo netekimo) ir užsienio valstybės pensijos dydžių suma viršija pusę ribinio valstybinės socialinio draudimo pensijos dydžio.

### 58728f5d4770
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2018-01-01: Lietuvos Respublikos valstybinių socialinio draudimo senatvės pensijų išankstinio mokėjimo įstatymas
Register: the cited law is not in force since 2018-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos valstybinių socialinio draudimo senatvės pensijų išankstinio mokėjimo įstatymas; būsena – negalioja; priimtas 2003-11-18; įsigaliojo 2004-07-01; nebegalioja nuo 2018-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.E68316F1B900). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos socialinių išmokų perskaičiavimo ir mokėjimo laikinasis įstatymas

### dd88d6a30fc1
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2018-01-01: Lietuvos Respublikos valstybinių socialinio draudimo senatvės pensijų išankstinio mokėjimo įstatymas
Register: the cited law is not in force since 2018-01-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos valstybinių socialinio draudimo senatvės pensijų išankstinio mokėjimo įstatymas; būsena – negalioja; priimtas 2003-11-18; įsigaliojo 2004-07-01; nebegalioja nuo 2018-01-01 (https://e-tar.lt/portal/lt/legalAct/TAR.E68316F1B900). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos socialinių išmokų perskaičiavimo ir mokėjimo laikinasis įstatymas

---

## Lietuvos Respublikos amnestijos už kai kurių operacijų užsienio valiuta norminių aktų pažeidimą įstatymas
Citing article, whole:
1 straipsnis. Amnestijos taikymas ir vykdymas
>>> 1. Lietuvos Respublikos Seimas, atsižvelgdamas į tai, kad 1993 metais, įvedus Lietuvos nacionalinę valiutą litą, įvairiems atsiskaitymams buvo naudojama Rusijos valiuta rublis ir padarytos veikos, numatytos iki 1995 m. sausio 1 d. galiojusiame Lietuvos Respublikos baudžiamojo kodekso [[87 straipsnyje]], vadovaudamasis teisingumo principais, priima šį įstatymą.
>>> 2. Atleisti nuo baudžiamosios atsakomybės asmenis, nuo 1993 m. rugpjūčio 1 d. iki 1995 m. sausio 1 d. padariusius veikas, numatytas iki 1995 m. sausio 1 d. galiojusiame Baudžiamojo kodekso [[87 straipsnyje]] (dabar galioja Baudžiamojo kodekso [[329 straipsnis]]) už operacijų Rusijos valiuta taisyklių pažeidimą.
3. Asmenims, padariusiems veikas, pažeidžiančias operacijų kita užsienio valiuta taisykles, ši amnestija netaikoma.
4. Asmenis, nuteistus už operacijų Rusijos valiuta taisyklių pažeidimą, atleisti nuo neatliktos bausmės, o nuteistiesiems už kelis nusikaltimus sumažinti bausmę ta bausmės dalimi, kuri buvo paskirta už operacijų Rusijos valiuta taisyklių pažeidimą. Jeigu buvo naudojama kartu ir kita užsienio valiuta, asmenys nuo bausmės neatleidžiami ir bausmė nemažinama.
5. Baudžiamosios bylos, kuriose tiriamos veikos dėl operacijų Rusijos valiuta taisyklių pažeidimų, padarytos šio įstatymo 2 dalyje nurodytu laikotarpiu, nutraukiamos ir naujos dėl nurodytų veikų – nekeliamos.
6. Šį įstatymą vykdo:
1) teismai – asmenims, kurių bylos neišnagrinėtos arba išnagrinėtos ir nuosprendžiai įsiteisėję, bausmės vykdymas atidėtas;
2) kvotos ir tardymo organai – asmenims, kurių bylos ir medžiagos tiriamos;
3) policijos komisariatai – asmenims, nuteistiems pataisos darbais be laisvės atėmimo.
7. Kvotos, tardymo ir policijos institucijų nutarimai dėl amnestijos taikymo turi būti patvirtinti apylinkės teismo teisėjo.
8. Ginčytinus klausimus dėl amnestijos taikymo sprendžia Lietuvos Respublikos teismai Baudžiamojo proceso kodekso 414 straipsnio nustatyta tvarka.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS ALGIRDAS BRAZAUSKAS
______________

### 0fba6b8c4e10
Tool says: the reference is older than the law that has this title today.
Details: „87 straipsnyje“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „87 straipsnyje“ at 1 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos amnestijos už kai kurių operacijų užsienio valiuta norminių aktų pažeidimą įstatymas

### 61897c8b0b10
Tool says: the reference is older than the law that has this title today.
Details: „329 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „329 straipsnis“ at 1 str. 2 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos amnestijos už kai kurių operacijų užsienio valiuta norminių aktų pažeidimą įstatymas

### 89be708dfcbf
Tool says: the reference is older than the law that has this title today.
Details: „87 straipsnyje“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „87 straipsnyje“ at 1 str. 2 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos amnestijos už kai kurių operacijų užsienio valiuta norminių aktų pažeidimą įstatymas

---

## Lietuvos Respublikos profesinio mokymo įstatymas
Citing article, long: the part in question whole, the rest shortened:
17 straipsnis. Profesinio mokymo įstaigų valdymas
1. Profesinio mokymo įstaigos savininkas (dalininkų susirinkimas) be funkcijų, nustatytų Viešųjų įstaigų įstatyme, atlieka šias funkcijas:
1) įvertinęs tarybos siūlymus, tvirtina profesinio mokymo įstaigos direktoriaus pateiktą profesinio mokymo įstaigos metinės veiklos ataskaitą;
2) tvirtina tarybos metinę veiklos ataskaitą;
3) nustato profesinio mokymo įstaigos veiklos rodiklius;
4) atlieka kitas funkcijas, nustatytas kituose teisės aktuose ir profesinio mokymo įstaigos įstatuose.
2. Taryba atlieka Švietimo įstatyme nustatytas ir šias funkcijas:
1) koordinuoja vidinės profesinio mokymo kokybės užtikrinimo sistemos įgyvendinamą;
2) svarsto profesinio mokymo įstaigos direktoriaus teikiamus profesinio mokymo įstaigos struktūros pertvarkos planus ir teikia siūlymus profesinio mokymo įstaigos savinin […]
3) nustato profesinio mokymo įstaigos darbuotojų (išskyrus direktorių) atrankos ir metinės veiklos vertinimo principus;
4) kiekvienais metais iki spalio 30 dienos, vadovaudamasi švietimo, mokslo ir sporto ministro tvirtinamais valstybės finansuojamų ir nefinansuojamų profesinio mokymo viet […]
5) nustato bendrą mokymosi vietų skaičių, atsižvelgdama į galimybes užtikrinti profesinio mokymo kokybę, ir apie tai informuoja Švietimo, mokslo ir sporto ministeriją;
6) svarsto profesinio mokymo įstaigos direktoriaus pateiktą profesinio mokymo įstaigos metinę pajamų ir išlaidų sąmatą ir tvirtina šios sąmatos įvykdymo ataskaitą;
7) iki kiekvienų metų kovo 1 dienos įvertina ir teikia siūlymus profesinio mokymo įstaigos savininkui (dalininkų susirinkimui) dėl profesinio mokymo įstaigos direktoriaus […]
8) savo sprendimus skelbia viešai profesinio mokymo įstaigos interneto svetainėje ir apie savo sprendimus informuoja savininką (dalininkų susirinkimą);
9) atlieka kitas funkcijas, nustatytas kituose teisės aktuose ir profesinio mokymo įstaigos įstatuose.
3. Kai profesinio mokymo įstaigos savininkas arba vienas iš dalininkų yra valstybė arba savivaldybė, profesinio mokymo įstaigos direktoriaus parengtą profesinio mokymo įs […]
4. Profesinio mokymo įstaigos savininkas (dalininkų susirinkimas) tvirtina tarybos sudėtį iš 9 deleguotų narių. Tarybą sudaro vienas mokinių atstovas, vienas profesinio m […]
>>> 5. Tarybos nariu gali būti tik nepriekaištingos reputacijos, kaip ji apibrėžta Švietimo įstatyme, asmuo. Tarybos nariu negali būti valstybės politikai ir politinio (asmeninio) pasitikėjimo valstybės tarnautojai. Specialiuosius reikalavimus tarybos nariams nustato profesinio mokymo įstaigos savininkas (dalininkų susirinkimas).
6. Vieną tarybos narį deleguoja visuotinis mokinių susirinkimas (konferencija), vieną – profesinio mokymo įstaigos mokytojai, vieną – kiti profesinės mokymo įstaigos darb […]
7. Apie tarybos narių ar nario atranką, išskyrus mokinių atstovą, profesinio mokymo įstaigos mokytojų atstovą, profesinio mokymo įstaigos kitų darbuotojų atstovą, Švietim […]
8. Siūlymai dėl kandidatų į tarybos narius skyrimo teikiami savininkui (dalininkų susirinkimui) per 20 darbo dienų nuo šio straipsnio 6 dalyje nurodyto viešo paskelbimo d […]
9. Už veiklą taryboje jos nariams atlyginama profesinės mokymo įstaigos lėšomis profesinio mokymo įstaigos įstatuose nustatyta tvarka.
10. Taryba visų narių balsų dauguma iš savo narių renka ir atšaukia tarybos pirmininką. Tarybos pirmininku negali būti įstaigos personalui priklausantis asmuo ar mokinys.
11. Tarybos kadencija – 5 metai. Tarybos kadencija pradedama skaičiuoti nuo savininko (dalininkų susirinkimo) sprendimo dėl tarybos sudėties patvirtinimo įsigaliojimo die […]
12. Pradėdamas eiti pareigas tarybos narys tarybos posėdyje profesinio mokymo įstaigos įstatuose nustatyta tvarka pasirašo įsipareigojimą vadovautis profesinio mokymo įst […]
13. Taryba tvirtina savo darbo reglamentą. Taryba sprendimus priima paprasta posėdyje dalyvaujančių tarybos narių balsų dauguma. Jeigu posėdyje dalyvaujančių tarybos nari […]
14. Profesinio mokymo įstaigos direktorius skiriamas, vertinamas ir atleidžiamas Švietimo įstatymo nustatyta tvarka.
15. Profesinio mokymo įstaigos direktorius gali dalyvauti tarybos posėdžiuose.
16. Jeigu tarybos narys netinkamai vykdo profesinio mokymo įstaigos įstatuose, tarybos darbo reglamente ar šio straipsnio 12 dalyje nurodytame įsipareigojime nustatytas p […]
17. Jeigu tarybos nario įgaliojimai nutrūksta iki kadencijos pabaigos, naują tarybos narį šio straipsnio 6 dalyje nustatyta tvarka deleguoja asmuo (asmenys), delegavęs (d […]
18. Profesinio mokymo įstaigos direktorius užtikrina tarybos veiklai reikiamas organizacines sąlygas.
19. Profesinio mokymo įstaigos dalininkas gali būti fizinis arba juridinis asmuo ar juridinio asmens statuso neturinti valstybės narės organizacija.
20. Tas pats fizinis arba juridinis asmuo, taip pat juridinio asmens statuso neturinti valstybės narės organizacija, išskyrus savininko teises ir pareigas įgyvendinančias […]
21. Visuotiniame dalininkų susirinkime priimant sprendimus, numatytus Viešųjų įstaigų įstatymo 12 straipsnio 1 dalies 7–10 punktuose, valstybė arba savivaldybė, arba jos  […]

### d12452846abe
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „gali būti tik nepriekaištingos reputacijos“ apibrėžiama pagal  švietimo įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta
A possible definition in the cited law: ['heading', '5^1 str.']
Every line of the cited law that uses the term in a defining sentence: Asmuo negali būti laikomas nepriekaištingos reputacijos, jeigu yra bent viena iš šių sąlygų: | 1. Specialiosios pedagoginės pagalbos paskirtis – didinti asmens, turinčio specialiųjų ugdymosi poreikių, ugdymosi veiksmingumą. Ją teikia specialieji pedagogai, logopedai, tiflopedagogai, surdopedagogai, kurie yra įgiję aukštąjį universitetinį ar jam lygiavertį išsilavinimą pagal specialiosios pedagogikos studijų programą, atitinka švietimo, mokslo ir sporto ministro nustatytus kvalifikacinius reikalavimus ir pagal šio įstatymo 5^1 straipsnį yra nepriekaištingos reputacijos. Specialiosios pedagoginės pagalbos teikimo asmenims iki 21 metų, o suėjus 21 metams nepabaigus ugdymo programos – iki u […] | 2) kuris pagal šio įstatymo 5^1 straipsnį negali būti laikomas nepriekaištingos reputacijos; | 10. Jeigu su valstybinės ar savivaldybės švietimo įstaigos (išskyrus aukštąją mokyklą) vadovu darbo sutartis nutraukiama, ne vėliau kaip per 10 darbo dienų nuo darbo sutarties nutraukimo dienos skelbiamas viešas konkursas švietimo įstaigos vadovo pareigoms eiti. Valstybinių švietimo įstaigų savininko teises ir pareigas įgyvendinanti institucija (dalyvių susirinkimas) ar jos (jo) įgaliotas asmuo, savivaldybių biudžetinių švietimo įstaigų atveju – savivaldybės meras, savivaldybių viešųjų švietimo įstaigų atveju – dalyvių susirinkimas ar jo įgaliotas asmuo, priėmusi (priėmęs) sprendimą dėl darbo  […] | 11. Valstybinių švietimo įstaigų savininko teises ir pareigas įgyvendinanti institucija (dalyvių susirinkimas) ar jos (jo) įgaliotas asmuo, savivaldybių biudžetinių švietimo įstaigų atveju – savivaldybės meras, savivaldybių viešųjų švietimo įstaigų atveju – dalyvių susirinkimas ar jo įgaliotas asmuo viešam konkursui švietimo įstaigos vadovo pareigoms eiti sudaro komisiją. Į viešo konkurso mokyklų vadovo pareigoms eiti komisiją 2 narius siūlo skirti valstybinių mokyklų savininko teises ir pareigas įgyvendinanti institucija (dalyvių susirinkimas) ar jos (jo) įgaliotas asmuo, savivaldybių biudžet […]
Adopted / register number of the citing law: Lietuvos Respublikos profesinio mokymo įstatymas

---

## Lietuvos Respublikos įmonių ir įmonių grupių atskaitomybės įstatymas
Citing article, long: the part in question whole, the rest shortened:
41 straipsnis. Įstatymo įsigaliojimas, įgyvendinimas ir taikymas
1. Šis įstatymas, išskyrus šio straipsnio 2 dalį, įsigalioja 2024 m. liepos 1 d.
2. Vyriausybė ir finansų ministras iki 2024 m. birželio 30 d. priima šio įstatymo įgyvendinamuosius teisės aktus, išskyrus šio straipsnio 5 dalyje nurodytus įgyvendinamuo […]
3. 2025 m. liepos 1 d. įsigalioja tokia šio įstatymo 13 straipsnio 2 dalies redakcija:
„2. Metines (konsoliduotąsias) finansines ataskaitas įmonės (įmonių grupės) parengia pasibaigus jų finansiniams metams pagal finansinių metų ir jų paskutinės dienos duome […]
4. 2025 m. liepos 1 d. įsigalioja tokia šio įstatymo 15 straipsnio redakcija:
„15 straipsnis. Reorganizuojamų arba likviduojamų įmonių papildomi atskaitomybės reikalavimai
1. Likviduojamos įmonės nerengia vadovybės ataskaitos.
2. Jeigu įmonė yra reorganizuojama, ji turi parengti reorganizavimo pabaigos finansinę ataskaitą pagal paskutinės įmonės veiklos dienos iki reorganizavimo pabaigos dienos […]
3. Jeigu nuo finansinių metų pabaigos iki paskutinės įmonės veiklos dienos iki likvidavimo pabaigos dienos praėjo ne daugiau negu 3 mėnesiai, paskutinių iki likvidavimo p […]
4. Reorganizavimo pabaigos finansinės ataskaitos ir likvidavimo pabaigos finansinės ataskaitos turinys detalizuojamas Lietuvos finansinės atskaitomybės standartuose.
5. Šio straipsnio nuostatos dėl reorganizavimo pabaigos finansinės ataskaitos ir likvidavimo pabaigos finansinės ataskaitos rengimo netaikomos įmonėms, tvarkančioms finan […]
5. Vyriausybė ir finansų ministras iki 2025 m. kovo 31 d. priima šio straipsnio 4 dalyje išdėstyto Įmonių ir įmonių grupių atskaitomybės įstatymo 15 straipsnio įgyvendina […]
6. 2026 m. sausio 1 d. šio įstatymo 36 straipsnis papildomas 9 dalimi:
„9. Juridinių asmenų registro duomenų tvarkytojas nepriima įmonės (įmonių grupės) pateikto metinių (konsoliduotųjų) finansinių ataskaitų rinkinio be auditoriaus išvados,  […]
7. 2023 m. gruodžio 31 d. pasibaigusių finansinių metų ataskaitų kokybės stebėsenai taikomas iki šio įstatymo įsigaliojimo dienos galiojęs teisinis reguliavimas.
8. Jeigu sprendimas dėl įmonės reorganizavimo ar likvidavimo priimamas iki 2025 m. birželio 30 d., rengiant įmonės reorganizavimo ataskaitą ar likvidavimo ataskaitą ir te […]
9. Šio įstatymo 4 ir 5 straipsniuose nurodyti įmonių ir įmonių grupių piniginių dydžių kriterijai, pagal kuriuos nustatoma įmonės kategorija, taikomi rengiant ataskaitas  […]
10. Šio įstatymo nuostatos taikomos rengiant 2024 m. birželio 22 d. ar vėliau prasidedančių ataskaitinių laikotarpių pelno mokesčio informacijos ataskaitas.
11. Finansinių ataskaitų audito ir kitų užtikrinimo paslaugų įstatymo 2 straipsnio 39 dalies 1–3 punktuose nurodytos didelės viešojo intereso įmonės, kurių vidutinis meti […]
11^1. Šio straipsnio 11 dalyje nurodytos didelės viešojo intereso įmonės ir didelės įmonių grupės patronuojančiosios įmonės, kurių per ataskaitinius finansinius metus pas […]
11^2. Šio straipsnio 11^1 dalyje numatyta galimybė šio straipsnio 11^1 dalyje nurodytoms įmonėms neteikti informacijos tvarumo klausimais (konsoliduotosiose) vadovybės at […]
12. Kitos didelės įmonės, negu nurodyta šio straipsnio 11 dalyje, ir kitos didelės įmonių grupės, negu nurodyta šio straipsnio 11 dalyje, patronuojančiosios įmonės (konso […]
13. Mažos ir vidutinės įmonės, kurių vertybiniais popieriais leista prekiauti reguliuojamoje rinkoje, informaciją tvarumo klausimais (konsoliduotojoje) vadovybės ataskait […]
14. Kai (konsoliduotąją) informaciją tvarumo klausimais (konsoliduotojoje) vadovybės ataskaitoje pradėjusi teikti (patronuojančioji) įmonė pirmuosius 3 metus neturi visos […]
15. Mažos ir vidutinės įmonės, kurių vertybiniais popieriais leista prekiauti reguliuojamoje rinkoje, mažos ir nesudėtingos įstaigos, apibrėžtos Reglamento (ES) Nr. 575/2 […]
16. Jeigu patronuojančioji įmonė, kuri yra trečiosios valstybės įmonė, ataskaitiniais laikotarpiais, prasidėjusiais iki 2030 metų, nerengia trečiosios valstybės įmonės ko […]
17. Šio straipsnio 16 dalyje nurodytu atveju patronuojamoji įmonė konsoliduotojoje tvarumo ataskaitoje pateikia Taksonomijos reglamento 8 straipsnyje nurodytą atskleistin […]
18. Šio straipsnio 16 dalyje nurodytą konsoliduotąją tvarumo ataskaitą rengia Lietuvos Respublikoje įsteigta patronuojamoji įmonė, kai ji yra viena iš įmonių grupės Europ […]
19. Lietuvos Respublikoje įsteigta patronuojamoji įmonė, pagal šio straipsnio 16 dalyje nustatytus reikalavimus parengusi konsoliduotąją tvarumo ataskaitą, ją skelbia šio […]
20. Šio straipsnio 16 dalyje nurodyta konsoliduotoji tvarumo ataskaita laikoma atitinkančia patronuojančiosios trečiosios valstybės įmonės konsoliduotąją tvarumo ataskait […]
21. Šio įstatymo 26 straipsnyje nustatyti reikalavimai dėl trečiųjų valstybių įmonių tvarumo ataskaitų prieinamumo visuomenei užtikrinimo taikomi 2028 m. sausio 1 d. ar v […]
22. Įsigaliojus šiam įstatymui:
>>> 1) kituose teisės aktuose nuorodos į Lietuvos Respublikos įmonių atskaitomybės įstatymą ir Lietuvos Respublikos įmonių grupių konsoliduotosios atskaitomybės įstatymą laikomos nuorodomis į Lietuvos Respublikos įmonių ir įmonių grupių atskaitomybės įstatymą;
2) kituose teisės aktuose, reglamentuojančiuose juridinių asmenų, kuriems taikomas šis įstatymas, veiklą, sąvokos „metinis pranešimas“, „veiklos ataskaita“ atitinka sąvoką „vadovybės ataskaita“.

### 061edbf340ad
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2024-07-01: Lietuvos Respublikos įmonių atskaitomybės įstatymas
Register: the cited law is not in force since 2024-07-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įmonių atskaitomybės įstatymas; būsena – negalioja; priimtas 2001-11-06; įsigaliojo 2003-01-01; nebegalioja nuo 2024-07-01 (https://e-tar.lt/portal/lt/legalAct/TAR.132D0D75309C). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įmonių ir įmonių grupių atskaitomybės įstatymas

---

## Lietuvos Respublikos farmacijos įstatymas
Citing article, whole:
76 straipsnis. Įstatymo įsigaliojimas
>>> 1. Įstatymo 12 straipsnio 4 dalies, 14 straipsnio 8 dalies, 17 straipsnio 9 dalies, 18 straipsnio 5 dalies, 20 straipsnio 8 dalies, 60 straipsnio 6 dalies ir 61 straipsnio 1 dalies nuostatos dėl valstybės rinkliavų įvedimo įsigalioja nuo 2006 m. liepos 1 d. Iki šios dalies įsigaliojimo už šio įstatymo 12 straipsnio 4 dalyje, 14 straipsnio 8 dalyje, 17 straipsnio 9 dalyje, 18 straipsnio 5 dalyje, 20 straipsnio 8 dalyje, [[60 straipsnio 6 dalyje]] ir 61 straipsnio 1 dalyje nustatytas valstybės institucijų teikiamas paslaugas ir dokumentų išdavimą mokamas sveikatos apsaugos ministro patvirtintas nustatyto dydžio atlyginimas.
2. Įstatymo 42 straipsnio 1 dalis įsigalioja nuo 2007 m. sausio 1 d.
3. Įstatymo 5 straipsnio 2 dalies nuostatos netaikomos farmakotechnikams, kurie turi farmacijos praktikos licenciją. Valstybinė vaistų kontrolės tarnyba juos įrašo į Vaistininko padėjėjų (farmakotechnikų) sąrašą, vadovaudamasi informacija apie išduotas ir galiojančias farmacijos praktikos licencijas.
4. Įstatymo 5 straipsnio 5 dalies nuostatos įsigalioja po vienų metų nuo Įstatymo įsigaliojimo dienos.
5. Neteko galios nuo 2012-09-06.
6. Juridiniai asmenys, turintys vaistinės veiklos licenciją (išskyrus, jeigu jie turi gamybinės visuomenės vaistinės licenciją parduoti (išduoti) kartinius vaistinius preparatus), kurie iki šio įstatymo įsigaliojimo tiekė juridiniams asmenims, turintiems asmens sveikatos priežiūros veiklos licenciją, vaistinius preparatus, gali tiekti vaistinius preparatus ne ilgiau kaip iki 2006 m. gruodžio 31 d.
7. Iki šio įstatymo įsigaliojimo įsteigti vaistinės filialai, kurie neatitinka nustatytų reikalavimų, gali vykdyti savo veiklą ne ilgiau kaip iki 2015 m. gruodžio 31 d.
8. Santykiai, kurie atsirado iki šio įstatymo įsigaliojimo, tęsiasi toliau, ir jiems taikomos šio įstatymo nuostatos. Įstatymai ir kiti teisės aktai, kurie reglamentavo šio įstatymo reglamentavimo sritims priskirtus santykius, galioja tiek, kiek neprieštarauja šiam įstatymui, išskyrus atvejus, kai šis įstatymas pirmenybę suteikia kitų įstatymų ar kitų teisės aktų nuostatoms.
9. Kitų Lietuvos Respublikos įstatymų nuostatos šio įstatymo reglamentuojamiems teisiniams santykiams taikomos tiek, kiek jų nereglamentuoja šis įstatymas.

Cited law (Lietuvos Respublikos farmacijos įstatymas): there is no heading „60 straipsnis“ in the law today.
Straipsnio „60 straipsnis“ antraštės puslapyje NĖRA. Gretimi rasti straipsniai: 59, 61 (iš viso antraščių: 93).

### 4f1d1a24cb1b
Tool says: the cited place of the same law has been repealed.
Details: „60 straipsnio 6 dalyje“ → Lietuvos Respublikos farmacijos įstatymas 60
Reference: „60 straipsnio 6 dalyje“ at 76 str. 1 d.
COMPLETE list of the article numbers printed on the official page of the cited law (93), read to the end; 60 is not among them: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 19, 20, 21, 22, 23, 23^1, 24, 24^1, 24^2, 25, 26, 27, 28, 29, 29^2, 29^3, 29^4, 30, 31, 32, 33, 34, 34^1, 35, 35^1, 36, 37, 38, 39, 40, 41, 41^1, 41^2, 41^3, 41^4, 41^5, 41^6, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 51^1, 52, 53, 54, 55, 55^1, 56, 56^1, 56^2, 57, 58, 59, 61, 62, 63, 64, 65, 65^1, 66, 67, 68, 68^1, 69, 74, 75, 75^1, 76, 77, 78
The official page marks 60 as repealed from 2009-07-01.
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

## Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą
Citing article, whole:
1 straipsnis. Atleisti nuo neatliktosios bausmės dalies
¶1 nuteistus laisvės atėmimu iki trejų metų arba pataisos darbais be
>>> ¶2 laisvės atėmimo (Baudžiamojo kodekso [[29 straipsnis]]), arba
>>> ¶3 nuteistus lygtinai (Baudžiamojo kodekso [[46 straipsnis]]), arba
>>> ¶4 kuriems atidėtas nuosprendžio vykdymas (Baudžiamojo kodekso 47
¶5 straipsnis):
1) moteris;
2) nepilnamečius;
3) 1 ir 2 grupės invalidus;
4) vyresnius kaip 60 metų vyrus.
¶6 Nepilnamečiais pagal šį įstatymą laikomi asmenys, gimę po
¶7 1975 metų kovo 10 dienos.

### 8fb265bcbd5d
Tool says: the reference is older than the law that has this title today.
Details: „29 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „29 straipsnis“ at 1 str.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą

### b4b0c3eaacc2
Tool says: the reference is older than the law that has this title today.
Details: „46 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „46 straipsnis“ at 1 str.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą

### 649cd77570ab
Tool says: the reference is older than the law that has this title today.
Details: „47
straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „47
straipsnis“ at 1 str.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą

---

## Lietuvos Respublikos įstatymas dėl užsieniečių teisinės padėties
Citing article, whole:
85 straipsnis. Prašymo suteikti prieglobstį nagrinėjimo nutraukimas ir atnaujinimas
1. Prieglobsčio prašytojo prašymo suteikti prieglobstį nagrinėjimas nutraukiamas, jeigu:
2) prieglobsčio prašytojas be leidimo išvyko iš laikino apgyvendinimo vietos ar kitos jam paskirtos apgyvendinimo vietos arba negrįžo į šias apgyvendinimo vietas ilgiau kaip 72 valandas;
2) prieglobsčio prašytojas be leidimo išvyko iš Valstybės sienos apsaugos tarnybos, Pabėgėlių priėmimo centro ar kitos pagal Vyriausybės ar jos įgaliotos institucijos nustatyta tvarka paskirtos apgyvendinimo vietos arba negrįžo į šias apgyvendinimo vietas ilgiau kaip 72 valandas;
3) su prieglobsčio prašytoju, kuriam leista apsigyventi jo pasirinktoje vietoje, nėra galimybės susisiekti ilgiau kaip 72 valandas arba, turimais duomenimis, prieglobsčio prašytojas yra išvykęs iš Lietuvos Respublikos be Migracijos departamento leidimo;
4) prieglobsčio prašytojas mirė, išskyrus atvejus, kai jis pateikė prašymą suteikti prieglobstį kitų šeimos narių vardu.
2. Jeigu prašymo suteikti prieglobstį nagrinėjimas buvo nutrauktas šio straipsnio 1 dalies 2 ir 3 punktuose nustatytais pagrindais ir nuo šio sprendimo priėmimo dienos nepraėjo 9 mėnesiai, prašymo suteikti prieglobstį nagrinėjimas gali būti atnaujinamas prieglobsčio prašytojo prašymu. Nutraukus prašymo suteikti prieglobstį nagrinėjimą šio straipsnio 1 dalies 2 ir 3 punktuose nustatytais pagrindais, prašymo suteikti prieglobstį nagrinėjimo terminas sustabdomas, o atnaujinto prašymo suteikti prieglobstį nagrinėjimo terminas tęsiamas toliau. Prašymo suteikti prieglobstį nagrinėjimas gali būti atnaujinamas tik vieną kartą.
3. Sprendimą nutraukti arba atnaujinti prieglobsčio prašytojo prašymo suteikti prieglobstį nagrinėjimą priima Migracijos departamentas.
4. Jeigu prašymo suteikti prieglobstį nagrinėjimas nutraukiamas, nutraukiamas ir paslaugų bei paramos, įgyvendinant šio Įstatymo 71 straipsnio 1 ir 2 dalyse nurodytas teises, teikimas ir šio Įstatymo 71 straipsnio 3 dalyje nurodytos piniginės pašalpos mokėjimas. Paslaugų ir paramos teikimas atnaujinamas atnaujinus prašymo suteikti prieglobstį nagrinėjimą.

### fdc2fb69c5c1
Tool says: two units in force carry the same number.
Details: level: point; number(s) printed twice: ['2']
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl užsieniečių teisinės padėties

---

## Dėl amnestijos
Citing article, whole:
12 straipsnis.
¶1 Papildyti Lietuvos Respublikos įstatymo „Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą“ (Žin., 1993, Nr. 25-580) 6 straipsnį 4 punktu:
>>> ¶2 „4) už viešus raginimus smurtu pažeisti Lietuvos Respublikos suverenitetą (Baudžiamojo kodekso [[68 straipsnis]]), antivalstybinių organizacijų kūrimą ir aktyvų dalyvavimą jų veikloje (Baudžiamojo kodekso [[70 straipsnis]]).“
¶3 Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
¶4 RESPUBLIKOS PREZIDENTAS ALGIRDAS BRAZAUSKAS
¶5 ______________

### f36f61780bf5
Tool says: the reference is older than the law that has this title today.
Details: „68 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „68 straipsnis“ at 12 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### f564efc5bc62
Tool says: the reference is older than the law that has this title today.
Details: „70 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „70 straipsnis“ at 12 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

---

## Lietuvos Respublikos mokesčių administravimo įstatymo 29 straipsnio 7 dalies 4 punkto įgyvendinimo įstatymas
Citing article, whole:
2 straipsnis. Mokestinių pajamų išlyginimas tarp valstybės biudžeto ir valstybės pinigų fondų
>>> ¶1 Valstybės biudžeto mokestinių pajamų dalį, negautą dėl mokestinės nepriemokos pripažinimo beviltiška pagal Mokesčių administravimo įstatymo [[29 straipsnio 7 dalies 4 punktą]] ir priklausiusią pervesti į valstybės iždo sąskaitą, teritorinė valstybinė mokesčių inspekcija perveda į šią sąskaitą iš valstybės pinigų fondui, kurio asignavimų valdytojo finansinių prievolių suma ar jos dalis buvo padengtos pripažinus šią mokestinę nepriemoką beviltiška, priklausančios pajamų dalies. Ši mokestinių pajamų dalis pervedama į valstybės iždo sąskaitą proporcingai kiekvieną mėnesį lygiomis dalimis per trejus metus.

### 286b8e3ea248
Tool says: the reference is older than the law that has this title today.
Details: „29 straipsnio 7 dalies 4 punktą“ → Lietuvos Respublikos mokesčių administravimo įstatymas mokesčių administravimo įstatymo
Reference: „29 straipsnio 7 dalies 4 punktą“ at 2 str. 1 d.
Register: the law that has this title today is in force since 2004-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos mokesčių administravimo įstatymas; būsena – galioja; priimtas 2004-04-13; įsigaliojo 2004-05-01; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.3EB34933E485). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos mokesčių administravimo įstatymo 29 straipsnio 7 dalies 4 punkto įgyvendinimo įstatymas

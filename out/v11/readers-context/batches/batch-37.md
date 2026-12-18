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

## Dėl Lietuvos Respublikos teismų įstatymo ir Lietuvos Respublikos įstatymo "Dėl Lietuvos Aukščiausiojo Teismo, Lietuvos apeliacinio teismo, apygardų teismų įstei
Citing article, long: the part in question whole, the rest shortened:
16 straipsnis
>>> Lietuvos Respublikos teismų įstatymo 51 straipsnio
trečiosios dalies nuostata gali būti taikoma nuo 1994 m.
lapkričio 15 dienos.
Pakeitimai:
Lietuvos Respublikos 1994 11 08
įstatymas Nr.1-635;
Žin., 1994, Nr.89-1711
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS ALGIRDAS BRAZAUSKAS
Lietuvos Respublikos
1994 m. birželio 15 d.
įstatymo Nr.I-498
priedėlis
Lietuvos Respublikos teisiniai aktai, kurie,
įsigaliojus Lietuvos Respublikos teismų įstatymui,
netenka galios
1. Lietuvos Respublikos Aukščiausiosios Tarybos Prezidiumo
1976 m. vasario 25 d. įsakas "Dėl Lietuvos Respublikos liaudies
teismų ir renkamų liaudies teisėjų skaičiaus" (Žin., 1976, Nr.6-
53).
2. Lietuvos Respublikos Aukščiausiosios Tarybos Prezidiumo
1976 m. spalio 21 d. įsakas "Dėl Lietuvos Respublikos rajonų
(miestų) liaudies teismų išrinktinų liaudies tarėjų skaičiaus"
(Žin., 1976, Nr.29-263).
3. Lietuvos Respublikos Aukščiausiosios Tarybos Prezidiumo
1978 m. vasario 22 d. įsakas "Dalinai pakeisti Lietuvos
Respublikos Aukščiausiosios Tarybos Prezidiumo 1976 metų vasario
25 dienos įsaką "Dėl Lietuvos Respublikos liaudies teismų ir
renkamų liaudies teisėjų skaičiaus" (Žin., 1978, Nr.6-74).
4. Lietuvos Respublikos Aukščiausiosios Tarybos Prezidiumo
1979 m. balandžio 25 d. įsakas "Dėl Lietuvos Respublikos rajonų
(miestų) liaudies teismų išrinktinų liaudies tarėjų skaičiaus"
(Žin., 1979, Nr.13-162).
5. Lietuvos Respublikos Aukščiausiosios Tarybos Prezidiumo
1979 m. gegužės 18 d. įsakas "Lietuvos Respublikos rajonų
(miestų) liaudies teismų liaudies tarėjų rinkimai" (Žin., 1979,
Nr.14-185).
6. Lietuvos Respublikos Aukščiausiosios Tarybos Prezidiumo
1979 m. rugpjūčio 29 d. įsakas "Dalinai pakeisti Lietuvos
Respublikos Aukščiausiosios Tarybos Prezidiumo 1976 metų vasario
25 dienos įsaką "Dėl Lietuvos Respublikos liaudies teismų ir
renkamų liaudies teisėjų skaičiaus" (Žin., 1979, Nr.24-301).
7. Lietuvos Respublikos Aukščiausiosios Tarybos Prezidiumo
1980 m. sausio 30 d. įsakas "Dalinai pakeisti Lietuvos
Respublikos Aukščiausiosios Tarybos Prezidiumo 1976 metų vasario
25 dienos įsaką "Dėl Lietuvos Respublikos liaudies teismų ir
renkamų liaudies teisėjų skaičiaus" (Žin., 1980, Nr.3-35).
8. Lietuvos Respublikos Aukščiausiosios Tarybos Prezidiumo
1980 m. birželio 25 d. įsakas "Dalinai pakeisti Lietuvos
Respublikos Aukščiausiosios Tarybos Prezidiumo 1976 metų vasario
25 dienos įsaką "Dėl Lietuvos Respublikos liaudies teismų ir
renkamų liaudies teisėjų skaičiaus" (Žin., 1980, Nr.18-266).
9. Lietuvos Respublikos Aukščiausiosios Tarybos Prezidiumo
1982 m. vasario 24 d. įsakas "Dėl Lietuvos Respublikos rajonų
(miestų) liaudies teismų sudarymo, renkamų į rajonų (miestų)
liaudies teismus liaudies teisėjų ir liaudies tarėjų skaičiaus"
(Žin., 1982, Nr.6-40).
10. Lietuvos Respublikos Aukščiausiosios Tarybos Prezidiumo
1983 m. birželio 22 d. įsakas "Dalinai pakeisti Lietuvos
Respublikos Aukščiausiosios Tarybos Prezidiumo 1982 metų vasario
24 dienos įsaką "Dėl Lietuvos Respublikos rajonų (miestų)
liaudies teismų sudarymo, renkamų į rajonų (miestų) liaudies
teismus liaudies teisėjų ir liaudies tarėjų skaičiaus" (Žin.,
1983, Nr.18-197).
11. Lietuvos Respublikos Aukščiausiosios Tarybos Prezidiumo
1983 m. birželio 29 d. įsakas "Dėl atlyginimo liaudies tarėjams,
visuomeninių organizacijų ir darbo kolektyvų atstovams išlaidų,
susijusių su jų pareigų ėjimu teisme, tvarkos ir dydžių" (Žin.,
1983, Nr.18-199).
12. Lietuvos Respublikos Aukščiausiosios Tarybos Prezidiumo
1984 m. rugsėjo 26 d. įsakas "Dėl Lietuvos Respublikos rajonų
(miestų) liaudies teismų liaudies tarėjų skaičiaus" (Žin., 1984,
Nr.27-308).
13. Lietuvos Respublikos Aukščiausiosios Tarybos Prezidiumo
1985 m. sausio 23 d. įsakas "Padaryti pakeitimą Lietuvos
Respublikos Aukščiausiosios Tarybos Prezidiumo 1982 m. vasario 24
d. įsake "Dėl Lietuvos Respublikos rajonų (miestų) liaudies
teismų sudarymo, renkamų į rajonų (miestų) liaudies teismus
liaudies teisėjų ir liaudies tarėjų skaičiaus" (Žin., 1985, Nr.3-
23).
14. Lietuvos Respublikos Aukščiausiosios Tarybos Prezidiumo
1985 m. balandžio 8 d. nutarimas "Dėl Lietuvos Respublikos
Aukščiausiojo teismo aparato struktūros ir etatų patvirtinimo"
(Žin., 1985, Nr.11-140).
15. Lietuvos Respublikos Aukščiausiosios Tarybos Prezidiumo
1986 m. vasario 19 d. įsakas "Dalinai pakeisti Lietuvos
Respublikos Aukščiausiosios Tarybos Prezidiumo 1982 metų vasario
24 dienos įsaką "Dėl Lietuvos Respublikos rajonų (miestų)
liaudies teismų sudarymo, renkamų į rajonų (miestų) liaudies
teismus liaudies teisėjų ir liaudies tarėjų skaičiaus" (Žin.,
1986, Nr.5-41).
16. Lietuvos Respublikos Aukščiausiosios Tarybos Prezidiumo
1987 m. kovo 26 d. įsakas "Dėl Lietuvos Respublikos rajonų
(miestų) liaudies teismų sudarymo, renkamų į rajonų (miestų)
liaudies teismus liaudies teisėjų ir liaudies tarėjų skaičiaus"
(Žin., 1987, Nr.9-86).
17. Lietuvos Respublikos Aukščiausiosios Tarybos Prezidiumo
1989 m. gruodžio 4 d. įsakas "Padaryti pakeitimus Lietuvos
Respublikos Aukščiausiosios Tarybos Prezidiumo 1987 metų kovo 26
dienos įsake "Dėl Lietuvos Respublikos rajonų (miestų) liaudies
teismų sudarymo, renkamų į rajonų (miestų) liaudies teismus
liaudies teisėjų ir liaudies tarėjų skaičiaus" (Žin., 1989,
Nr.35-500).
18. Lietuvos Respublikos Aukščiausiosios Tarybos Prezidiumo
1990 m. vasario 9 d. įsakas "Dėl Lietuvos Respublikos teismų
kvalifikacinio teisėjų atestavimo ir teisėjų kvalifikacinių
kolegijų nuostatų patvirtinimo" (Žin., 1990, Nr.7-150).
19. Lietuvos Respublikos Aukščiausiosios Tarybos Prezidiumo
1990 m. vasario 9 d. įsakas "Dėl Lietuvos Respublikos teismų
teisėjų kvalifikacinių klasių nuostatų patvirtinimo" (Žin., 1990,
Nr.7-151).
20. Lietuvos Respublikos Aukščiausiosios Tarybos Prezidiumo
1990 m. vasario 9 d. įsaku patvirtinti Lietuvos Respublikos
teismų teisėjų drausminės atsakomybės, teisėjų ir teismo tarėjų
atšaukimo ir atleidimo prieš terminą nuostatai (Žin., 1990, Nr.7-
152).
21. Lietuvos Respublikos Aukščiausiosios Tarybos Prezidiumo
1990 m. vasario 9 d. įsakas "Dėl Lietuvos Respublikos teismų
teisėjų ir tarėjų priesaikos" (Žin., 1990, Nr.7-153).
22. Lietuvos Respublikos teismų santvarkos ir teisėjų
statuso įstatymas (Žin., 1990, Nr.8-185).
23. Lietuvos Respublikos Aukščiausiosios Tarybos
1990 m. vasario 13 d. nutarimas "Dėl Lietuvos Respublikos teismų
santvarkos ir teisėjų statuso įstatymo įsigaliojimo tvarkos"
(Žin., 1990, Nr.8-186).
24. Lietuvos Respublikos 1990 m. rugsėjo 27 d. įstatymas
"Dėl Lietuvos Respublikos teismų santvarkos ir teisėjų statuso
25. Lietuvos Respublikos 1990 m. rugsėjo 27 d. įstatymas
"Dėl rajonų (miestų) teismų teisėjų ir tarėjų skaičiaus" (Žin.,
1990, Nr.29-696).
26. Lietuvos Respublikos 1990 m. spalio 31 d. įstatymas "Dėl
Lietuvos Respublikos teismų santvarkos ir teisėjų statuso
27. Lietuvos Respublikos Aukščiausiosios Tarybos 1990 m.
spalio 31 d. nutarimas "Dėl Lietuvos Aukščiausiojo Teismo tarėjų
laikinos rinkimų tvarkos" (Žin., 1990, Nr.32-773).
28. Lietuvos Respublikos Aukščiausiosios Tarybos 1991 m.
lapkričio 7 d. nutarimas "Dėl rajonų (miestų) teismų teisėjų ir
tarėjų skaičiaus" (Žin., 1991, Nr.32-875).
29. Lietuvos Respublikos teismų įstatymas (Žin., 1992, Nr.8-
208).
30. Lietuvos Respublikos Aukščiausiosios Tarybos 1992 m.
vasario 6 d. nutarimas "Dėl Lietuvos Respublikos teismų įstatymo
įsigaliojimo" (Žin., 1992, Nr.8-209).
31. Lietuvos Respublikos 1992 m. spalio 29 d. įstatymas "Dėl
apygardų teismų, Lietuvos apeliacinio teismo ir Lietuvos
Aukščiausiojo Teismo įsteigimo ir Lietuvos Respublikos teismų
32. Lietuvos Respublikos 1993 m. gegužės 4 d. įstatymas "Dėl
Lietuvos Aukščiausiojo Teismo sudėties" (Žin., 1993, Nr.15-378).
________________
_

Cited law (Lietuvos Respublikos teismų įstatymas), 51 straipsnis today:
51 straipsnis. Reikalavimai pretendentams į apylinkės teismo teisėjus
1. Apylinkės teismo teisėju gali būti skiriamas nepriekaištingos reputacijos Lietuvos Respublikos pilietis, turintis aukštąjį universitetinį teisinį išsilavinimą – teisės bakalauro ir teisės magistro kvalifikacinius laipsnius arba teisininko profesinį kvalifikacinį laipsnį (vienpakopį teisinį universitetinį išsilavinimą), atitinkantis įstatymų nustatytus reikalavimus, būtinus išduodant leidimą dirbti ar susipažinti su įslaptinta informacija, pateikęs sveikatos pažymėjimą, turintis ne mažesnį kaip penkerių metų teisinio darbo stažą ir išlaikęs pretendentų į teisėjus egzaminą. Nuo pretendentų į teisėjus egzamino atleidžiamas teisės krypties socialinių mokslų daktaras ir habilituotas daktaras, asmuo, turintis ne mažesnį kaip penkerių metų teisėjo darbo stažą, jeigu nuo darbo teisėju pabaigos praėjo ne daugiau kaip penkeri metai.
2. Užsienyje įgytas teisinis išsilavinimas pripažįstamas Vyriausybės nustatyta tvarka.

### e4c77259e726
Tool says: the cited place does not exist in the other law.
Details: „51 straipsnio
trečiosios dalies“ → Lietuvos Respublikos teismų įstatymas 51 str. 3 d.
Reference: „51 straipsnio
trečiosios dalies“ at 16 str. 1 d.

---

## Lietuvos Respublikos piliečių nuosavybės teisių į išlikusį nekilnojamąjį turtą atkūrimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
16 straipsnis. Atlyginimas piliečiams už valstybės išperkamą nekilnojamąjį turtą
1. Už valstybės išperkamą išlikusį nekilnojamąjį turtą, taip pat už nekilnojamąjį turtą, kuris iki 1991 m. rugpjūčio 1 d. buvo išlikęs, tačiau po to jo neliko dėl valstyb […]
2. Kai valstybė atlygina piliečiams už nekilnojamąjį turtą, kuris pagal šį įstatymą negrąžinamas natūra, laikomasi negrąžinamo turto ir vietoj jo perduodamo kito turto, k […]
3. Kai atlyginama už valstybės išperkamą nekilnojamąjį turtą ir už nekilnojamąjį turtą, kurio šio įstatymo nustatytais atvejais piliečiai nepageidauja susigrąžinti natūra […]
4. Kai atlyginama už pagal šį įstatymą negrąžinamą žemę, mišką, vandens telkinį, vietoj jų perduodamos nuosavybėn žemės, miško, vandens telkinio lygiavertiškumas nustatom […]
5. Už žemę, taip pat vandens telkinius saugomose teritorijose, kurių susigrąžinti natūra turėtoje vietoje piliečiai nepageidauja, jiems gali būti atlyginama perduodant nu […]
6. Miškas, kurio susigrąžinti natūra turėtoje vietoje piliečiai nepageidauja, jiems gali būti grąžinamas perduodant nuosavybėn lygiavertį miško plotą iš laisvo miško fond […]
7. Valstybiniuose parkuose ir valstybiniuose draustiniuose žemė, miškas ar vandens telkiniai perduodami nuosavybėn neatlygintinai lygiaverčiu žemės, miško ar vandens telk […]
8. Atlyginimas už pagal šį įstatymą negrąžinamus ūkinės-komercinės paskirties pastatus, gyvenamuosius namus, jų dalis, butus nustatomas pagal Vyriausybės patvirtintą meto […]
9. Už valstybės išperkamą žemę, miškus ir vandens telkinius valstybė piliečiams atlygina šiais būdais:
1) perduodama lygiavertį žemės, miško ar vandens telkinio plotą;
2) įskaitymu panaikindama piliečio pinigines prievoles valstybei, atsiradusias po nekilnojamojo turto nusavinimo iki sprendimo dėl nuosavybės teisių atkūrimo dienos;
3) (neteko galios);
4) perduodama neatlygintinai nuosavybėn lygiavertį turėtajam naują žemės sklypą individualiai statybai miestuose ir kaimo vietovėse, kur buvo turėtoji žemė, lygiavertį tu […]
5) pinigais - išpirkdami kaimo vietovėje žemę, mišką, išskyrus 4 straipsnio 7, 10 dalyse ir 6 straipsnio 3, 7 dalyse nurodytus atvejus, taip pat išskyrus atvejį, kai priv […]
6) pinigais – išpirkdama žemę, kuri nustatyta tvarka buvo priskirta miestų teritorijoms iki 1995 m. birželio 1 d.;
7) pinigais - Lietuvos Respublikos piliečiams politiniams kaliniams ir tremtiniams, sugrįžusiems iš tremties po šio įstatymo įsigaliojimo ir nepageidaujantiems susigrąžin […]
8) pinigais - piliečiams, atsisakiusiems jiems perduodamo neatlygintinai nuosavybėn naujo žemės sklypo individualiai statybai miestuose, kompensuojant Vyriausybės nustaty […]
9) perduodama neatlygintinai nuosavybėn lygiavertį turėtajam vandens telkinį - už išperkamą arba neišlikusį vandens telkinį.
>>> 10. Už valstybės išperkamus gyvenamuosius namus, jų dalis, butus valstybė atlygina piliečiams, teisingai kompensuodama pagal rinkos vertę remdamasi Turto ir verslo vertinimo pagrindų įstatymu, šiais būdais:
1) perduodama neatlygintinai nuosavybėn jų nuomojamus valstybės ar savivaldybės butų fondo butus, kurių vertės skirtumas padengiamas Vyriausybės nustatyta tvarka;
2) perduodama neatlygintinai nuosavybėn lygiaverčius turėtiesiems namams, jų dalims, butams butus Vyriausybės nustatyta tvarka;
3) perduodama neatlygintinai nuosavybėn lygiavertį turėtiesiems namams, jų dalims, butams naują žemės sklypą individualiai statybai toje vietovėje, kurioje jie buvo. Vyriausybės nustatyta tvarka piliečio pageidavimu lygiavertis naujas žemės sklypas individualiai statybai gali būti perduotas neatlygintinai nuosavybėn kituose, negu buvo gyvenamieji namai, jų dalys, butai, miestuose ir kaimo vietovėse, išskyrus Vilniaus, Kauno, Klaipėdos, Šiaulių, Panevėžio, Alytaus, Marijampolės, Druskininkų, Palangos, Birštono ir Neringos miestus;
4) perduodama neatlygintinai nuosavybėn lygiaverčius turėtiesiems namams, jų dalims, butams tuščius nenuomojamus pastatus, statinius arba jų dalis. Šių pastatų, statinių arba jų dalių perdavimo tvarką nustato Vyriausybė;
5) įskaitymu panaikindama piliečio pinigines prievoles valstybei, atsiradusias po nekilnojamojo turto nusavinimo iki sprendimo dėl nuosavybės teisių atkūrimo priėmimo dienos, Vyriausybės nustatyta tvarka;
6) perduodama neatlygintinai nuosavybėn kitą turtą Vyriausybės nustatyta tvarka;
7) pinigais.
11. Už valstybės išperkamus ūkinės-komercinės paskirties pastatus ir jų priklausinius valstybė atlygina pinigais.
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2007-07-05, Žin., 2007, Nr. 76-3018 (2007-07-10), atitaisymas skelbtas: Žin., 2011, Nr. 33

### ad28d5ef453c
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2026-05-01: Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas
Register: the cited law is not in force since 2026-05-01.

---

## Lietuvos Respublikos alkoholio kontrolės įstatymas
Citing article, long: the part in question whole, the rest shortened:
34 straipsnis. Ekonominių sankcijų už šio Įstatymo pažeidimus taikymas
1. Ekonominės sankcijos yra ekonominė piniginė sankcija (toliau – bauda) ir ekonominė nepiniginė sankcija (licencijos ar leidimo sustabdymas arba panaikinimas). Už šio Įs […]
>>> 2. Už alkoholio produktų, neatitinkančių Lietuvos Respublikoje galiojančių saugos ar kokybės reikalavimų, gaminimą ir pardavimą, žemės ūkio kilmės etilo alkoholio importą, alkoholio produktų gaminimą, laikymą, gabenimą ir pardavimą neturint šiai veiklai atitinkamos licencijos, šio Įstatymo 17 straipsnio 1 dalies 2, 3, 7, 10 punktuose (jeigu tai neužtraukia baudžiamosios atsakomybės), šios dalies [[4, 5, 6, 8, 9, 11 punktuose]], 2 dalies 2, 3, 6, 8 punktuose (jeigu tai neužtraukia baudžiamosios atsakomybės), šios dalies 4, 5, 7, 9 punktuose, 5–11, 13 ir 15 dalyse nustatytų reikalavimų nesilaikymą, taip pat už savivaldybių tarybų nustatytų prekybos alkoholiniais gėrimais švenčių ir masinių renginių dienomis ribojimų ar draudimų pažeidimą įmonės, Europos juridiniai asmenys ir jų filialai, užsienio juridinių asmenų atstovybės Lietuvos Respublikoje baudžiami nuo dviejų šimtų aštuoniasdešimt devynių eurų iki keturiolikos tūkstančių keturių šimtų aštuoniasdešimt vieno euro bauda.
3. Už šio Įstatymo 17 straipsnio 1 dalies 1 ir 12 punktuose, 2 dalies 1, 10 ir 11 punktuose, 18 straipsnio 1, 3 dalyse, 4 dalies 1, 2 punktuose, 9 dalyje, 18^6 straipsnio […]
4. Už šio Įstatymo 18 straipsnio 4 dalies 2, 3, 4, 5 punktuose nustatytų reikalavimų nesilaikymą įmonės, Europos juridiniai asmenys ir jų filialai baudžiami nuo dviejų ši […]
TAR pastaba. 4 dalis taikoma Lietuvos Respublikos alkoholio kontrolės įstatymo 18 straipsnio 4 dalies 2, 3, 4, 5 punktų pažeidimams, padarytiems įsigaliojus įstatymui Nr. […]
5. Už šio Įstatymo 28 straipsnio reikalavimų nesilaikymą įmonės, Europos juridiniai asmenys ir jų filialai baudžiami nuo dviejų šimtų aštuoniasdešimt devynių eurų iki dvi […]
6. Už šio Įstatymo 29 straipsnio reikalavimų nesilaikymą įmonės, Europos juridiniai asmenys ir jų filialai, užsienio juridinių asmenų atstovybės Lietuvos Respublikoje bau […]
7. Konkretus skiriamos baudos dydis nustatomas atsižvelgiant į Lietuvos Respublikos viešojo administravimo įstatymo 37 straipsnio 1 dalyje nurodytas aplinkybes ir šio str […]
8. Atsakomybę lengvinančiomis aplinkybėmis laikoma tai, kad įmonės, Europos juridiniai asmenys ir jų filialai, užsienio juridinių asmenų atstovybės, padarę pažeidimą, Lie […]
9. Atsakomybę sunkinančiomis aplinkybėmis laikoma tai, kad padarę pažeidimą įmonės, Europos juridiniai asmenys ir jų filialai, užsienio juridinių asmenų atstovybės Lietuv […]
9^1. Laikoma, kad pažeidimas padarytas pakartotinai, jeigu asmuo, kuriam buvo paskirta ekonominė sankcija, per dvejus metus nuo nutarimo byloje dėl ekonominės sankcijos s […]
9^2. Kai vienas juridinis asmuo padaro du arba daugiau pažeidimų, ekonominė sankcija skiriama už kiekvieną teisės pažeidimą atskirai. Jeigu asmens vienu metu padaryta vei […]
10. Baudas už alkoholio produktų, neatitinkančių saugos ir kokybės reikalavimų, gamybą ir realizavimą, šio Įstatymo 17 straipsnio 1 dalies 1–6, 9, 11, 12 punktuose, 2 dal […]
11. Baudas už šio Įstatymo 17 straipsnio 1 dalies 2, 3, 7–12 punktuose, 2 dalies 2, 3, 6–11 punktuose, 5–11, 13 ir 15 dalyse, 18 straipsnio 1, 3, 4 ir 9 dalyse, 18^6 stra […]
12. Baudas už šio Įstatymo 17 straipsnio 1 dalies 2, 3, 7, 9–12 punktuose, 2 dalies 2, 3, 6, 8, 9, 10 punktuose, 5–11 ir 13 dalyse, 18 straipsnio 1 dalyje, 3 dalies 6, 7, […]
13. Baudas už alkoholio produktų gamybą neturint šiai veiklai reikalingos licencijos, už šio Įstatymo 17 straipsnio 1 dalies 6 punkte, 2 dalies 5 punkte ir 28 straipsnyje […]
14. Baudas už šio Įstatymo 29 straipsnyje nustatytų reikalavimų pažeidimus skiria Narkotikų, tabako ir alkoholio kontrolės departamentas ir savivaldybių administracijos ( […]
15. Baudas už žemės ūkio kilmės etilo alkoholio importą neturint šiai veiklai reikalingos licencijos skiria Lietuvos Respublikos Vyriausybės įgaliota institucija.
16. Įmonėms, turinčioms licencijas verstis alkoholio produktų gamyba ar licencijas verstis didmenine prekyba alkoholio produktais ir pažeidusioms šio Įstatymo 17 straipsn […]
17. Įmonėms, Europos juridiniams asmenims ir jų filialams licencijų galiojimas panaikinamas, jeigu nustatoma, kad:
1) įmonei, Europos juridiniam asmeniui ar jo filialui per pastaruosius vienus metus pagal šį Įstatymą buvo paskirta ekonominė sankcija už alkoholio produktų kontrabandą,  […]
2) įmonei, Europos juridiniam asmeniui ar jo filialui per pastaruosius trejus metus yra priimtas ir įsiteisėjęs apkaltinamasis teismo nuosprendis pagal Baudžiamajame kode […]
3) įmonės, Europos juridinio asmens ar jo filialo vadovui ar šio Įstatymo 34 straipsnio 17 dalyje nurodytiems darbuotojams per pastaruosius vienus metus buvo paskirta adm […]
4) įmonės, Europos juridinio asmens ar jo filialo vadovui ar šio Įstatymo 34 straipsnio 17 dalyje nurodytiems darbuotojams yra priimtas ir įsiteisėjęs apkaltinamasis teis […]
18. Licencijas verstis mažmenine prekyba alkoholiniais gėrimais turinčioms įmonėms, Europos juridiniams asmenims ir jų filialams (išskyrus turinčius vienkartines licencij […]
19. Licencijos gaminti alkoholio produktus, verstis didmenine prekyba jais ar verstis mažmenine prekyba alkoholiniais gėrimais galiojimas panaikinamas ir šiais atvejais:
1) paaiškėja, kad licencijai gauti įmonė, Europos juridinis asmuo ar jo filialas pateikė neteisingus duomenis;
2) įmonė, Europos juridinis asmuo ar jo filialas, kuriems buvo sustabdytas licencijos verstis didmenine prekyba alkoholio produktais ar mažmenine prekyba alkoholiniais gė […]
3) įmonė, Europos juridinis asmuo ar jo filialas nesilaiko šio Įstatymo 17 straipsnio 5–11 ir 15 dalyse nustatytų reikalavimų;
4) pasikeitus įmonės, Europos juridinio asmens ar jo filialo vadovui paaiškėja, kad naujam vadovui yra nustatytos šio straipsnio 17 dalies 3 ir (ar) 4 punktuose nurodytos […]
5) įmonė, Europos juridinis asmuo ar jo filialas verčiasi licencijoje nurodyta veikla arba laiko licencijoje nurodytus alkoholio produktus ne toje vietoje, kuri nurodyta  […]
6) yra gautas Valstybinės maisto ir veterinarijos tarnybos departamento pranešimas apie įmonės, Europos juridinio asmens ar jo filialo kaip maisto tvarkymo subjekto regis […]
7) įmonė, Europos juridinis asmuo ar jo filialas pateikia paraišką panaikinti licencijos galiojimą;
8) įmonė, Europos juridinis asmuo yra likviduojami ar išregistruoti iš Juridinių asmenų registro arba Europos juridinio asmens filialas baigia veiklą;
9) įmonė, Europos juridinis asmuo ar jo filialas, kurie buvo įspėti apie galimą licencijos galiojimo panaikinimą, per nustatytą terminą nepašalina nurodytų pažeidimų.
20. Leidimai pirkti ir naudoti nedenatūruotą etilo alkoholį, leidimai pirkti ir naudoti denatūruotą etilo alkoholį ir leidimai naudoti denatūruotą etilo alkoholį panaikin […]
1) nesilaiko šio Įstatymo 17 straipsnio 13 dalyje nustatyto reikalavimo;
2) neturi juridinę galią turinčių privalomų nedenatūruoto etilo alkoholio ir (ar) denatūruoto etilo alkoholio įsigijimo arba gabenimo dokumentų egzemplioriaus.
21. Licencijų ir leidimų panaikinimas neatleidžia įmonių, Europos juridinių asmenų ir jų filialų nuo šio straipsnio 2, 3, 4, 5 ir 6 dalyse nustatytų ir jiems skirtų pinig […]
22. Licencijos ir leidimo galiojimą panaikina juos išdavusi institucija.

Cited place: in the same article, shown above.

### a6d9c404a2b1
Tool says: the cited place does not exist in the same law.
Details: „4, 5, 6, 8, 9, 11 punktuose“ → Lietuvos Respublikos alkoholio kontrolės įstatymas 34 str. 2 d. 9 p.
Reference: „4, 5, 6, 8, 9, 11 punktuose“ at 34 str. 2 d.

### cff7620ea479
Tool says: the cited place does not exist in the same law.
Details: „4, 5, 6, 8, 9, 11 punktuose“ → Lietuvos Respublikos alkoholio kontrolės įstatymas 34 str. 2 d. 11 p.
Reference: „4, 5, 6, 8, 9, 11 punktuose“ at 34 str. 2 d.

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
33 straipsnis. Seimo valdybos posėdžiai
1. Seimo valdybos posėdžius šaukia ir jiems vadovauja Seimo Pirmininkas arba jo įgaliotas Seimo Pirmininko pavaduotojas.
2. Stebėtojais Seimo valdybos posėdžiuose gali dalyvauti kiti Seimo nariai, Respublikos Prezidento ir Vyriausybės nuolatiniai atstovai. Į Seimo valdybos posėdžius gali būti kviečiami ir kiti asmenys.
3. Klausimus svarstyti Seimo valdybai gali teikti valdybos nariai, komitetai, komisijos, frakcijos ir Seimo kancleris.
4. Svarstyti teikiami Seimo valdybos dokumentų projektai, pasirašyti iniciatorių, perduodami Seimo Pirmininkui ar jo įgaliotam Seimo Pirmininko pavaduotojui, kurie, jais remdamiesi, parengia posėdžio darbotvarkę. Seimo valdybos posėdžių darbotvarkės skelbiamos Seimo interneto svetainėje.
5. Seimo Pirmininkas arba jo įgaliotas Seimo Pirmininko pavaduotojas, prireikus savo iniciatyva arba gavęs Seimo valdybos nario prašymą dalyvauti Seimo valdybos posėdyje nuotoliniu būdu, priima sprendimą Seimo valdybos posėdį organizuoti nuotoliniu būdu. Apie priimtą sprendimą Seimo valdybos posėdį organizuoti nuotoliniu būdu nedelsiant elektroninių ryšių priemonėmis turi būti pranešta Seimo valdybos nariams ir kitiems posėdžio dalyviams. Šiame nuotoliniu būdu organizuojamame Seimo valdybos posėdyje kiti Seimo valdybos nariai ir kiti posėdžio dalyviai savo pasirinkimu gali dalyvauti nuotoliniu būdu arba atvykę į Seimo valdybos posėdžių salę. Seimo valdybos posėdis nuotoliniu būdu organizuojamas mutatis mutandis laikantis šio statuto 186^13 straipsnio 3 dalyje ir 186^14 straipsnyje nustatytų reikalavimų. Šiuo atveju taikomos 186^15 straipsnio nuostatos dėl ginčų nagrinėjimo ypatumų.
>>> 6. Šio straipsnio [[5 dalyje]] nurodytas prašymas Seimo Pirmininkui arba jo įgaliotam Seimo Pirmininko pavaduotojui gali būti pateiktas ne vėliau kaip prieš 24 valandas iki Seimo valdybos posėdžio pradžios. Apie prašymo pateikimą Seimo valdybos narys taip pat turi pranešti Seimo Pirmininko sekretoriatui.
7. Šio straipsnio 5 dalies nuostatos netaikomos, kai rengiamas uždaras Seimo valdybos posėdis ir jame pateikiama Lietuvos Respublikos valstybės ir tarnybos paslapčių įstatyme nustatyta įslaptinta informacija.
8. Neatidėliotinais atvejais Seimo valdybos posėdis dėl Seimo nario užsienio komandiruotės ar kelionės gali būti organizuojamas ir apklausos būdu.
9. Seimo valdybos posėdžiai, išskyrus uždarus posėdžius ir šio straipsnio 8 dalyje nurodytus posėdžius, yra transliuojami Seimo interneto svetainėje, o šių Seimo valdybos posėdžių vaizdo įrašai skelbiami viešai Seimo valdybos nustatyta tvarka. Seimo valdybos posėdžio metu, išskyrus atvejus, kai posėdis vyksta šio straipsnio 8 dalyje nurodytu būdu, daromas garso įrašas. Seimo valdybos posėdžių garso įrašai įrašomi į kompiuterines laikmenas ir teisės aktų nustatyta tvarka perduodami į Seimo archyvą.

Cited place: in the same article, shown above.

OLDER EDITION (2021-10-15) of the cited article:
33 straipsnis. Seimo valdybos posėdžiai
1. Seimo valdybos posėdžius šaukia ir jiems vadovauja Seimo Pirmininkas arba jo įgaliotas Seimo Pirmininko pavaduotojas.
2. Stebėtojais Seimo valdybos posėdžiuose gali dalyvauti kiti Seimo nariai, Respublikos Prezidento ir Vyriausybės nuolatiniai atstovai. Į Seimo valdybos posėdžius gali būti kviečiami ir kiti asmenys.
3. Klausimus svarstyti valdybai gali teikti valdybos nariai, komitetai, komisijos, frakcijos ir Seimo kancleris.
4. Svarstyti teikiami Seimo valdybos dokumentų projektai, pasirašyti iniciatorių, perduodami Seimo Pirmininkui ar jo įgaliotam Seimo Pirmininko pavaduotojui, kurie, jais remdamiesi, parengia posėdžio darbotvarkę. Seimo valdybos posėdžių darbotvarkės skelbiamos Seimo interneto svetainėje.
5. Neatidėliotinais atvejais Seimo valdybos posėdis dėl Seimo nario užsienio komandiruotės ar kelionės gali būti organizuojamas ir apklausos būdu.
6. Neteko galios nuo 2020-12-21
7. Seimo valdybos posėdžiai, išskyrus uždarus posėdžius ir šio straipsnio 5 dalyje nurodytus posėdžius, yra transliuojami Seimo interneto svetainėje, o šių Seimo valdybos posėdžių vaizdo įrašai skelbiami viešai Seimo valdybos nustatyta tvarka. Seimo valdybos posėdžio metu, išskyrus atvejus, kai posėdis vyksta šio straipsnio 5 dalyje nurodytu būdu, daromas garso įrašas. Seimo valdybos posėdžių garso įrašai įrašomi į kompiuterines laikmenas ir teisės aktų nustatyta tvarka perduodami į Seimo archyvą.

OLDER EDITION (2021-10-15) of the citing provision (33 str. 6 d.):
7. Seimo valdybos posėdžiai, išskyrus uždarus posėdžius ir šio straipsnio 5 dalyje nurodytus posėdžius, yra transliuojami Seimo interneto svetainėje, o šių Seimo valdybos posėdžių vaizdo įrašai skelbiami viešai Seimo valdybos nustatyta tvarka. Seimo valdybos posėdžio metu, išskyrus atvejus, kai posėdis vyksta šio straipsnio 5 dalyje nurodytu būdu, daromas garso įrašas. Seimo valdybos posėdžių garso įrašai įrašomi į kompiuterines laikmenas ir teisės aktų nustatyta tvarka perduodami į Seimo archyvą.

### d05659463670
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „5 dalyje“ veda į  Seimo statutas 33 str. 5 d., bet tekstas, kuris ten buvo 2021-10-15 redakcijoje, dabar yra 33 str. 8 d.
Reference: „5 dalyje“ at 33 str. 6 d.

---

## Lietuvos Respublikos akcinės bendrovės "Alytaus tekstilė" akcijų įsigijimo įstatymas
Citing article, whole:
1 straipsnis. Įstatymo paskirtis
1. Šio Įstatymo paskirtis – suteikti Vyriausybei teisę organizuoti ir atlikti valstybės turto investavimą akcinės bendrovės „Alytaus tekstilė“ paprastosioms vardinėms akcijoms įsigyti iš fizinių ir (ar) privačių juridinių asmenų bei nustatyti šio investavimo sąlygas, kad valstybei nuosavybės teise priklausytų akcinės bendrovės „Alytaus tekstilė“ akcijų paketas, suteikiantis daugiau kaip 1/2 balsų šios bendrovės visuotiniame akcininkų susirinkime.
>>> 2. Šiame Įstatyme reglamentuojamiems teisiniams santykiams netaikomas Valstybės turto fondo įstatymo [[5 straipsnio 1 dalies 5 punktas]].

### f439bd4d476f
Tool says: a law that is no longer in force is cited.
Details: „5 straipsnio 1 dalies 5 punktas“ → Lietuvos Respublikos valstybės turto fondo įstatymas valstybės turto fondo įstatymo
Reference: „5 straipsnio 1 dalies 5 punktas“ at 1 str. 2 d.
Register: the cited law is not in force since 2014-10-01.

---

## Lietuvos Respublikos branduolinės (atominės) elektrinės įstatymas
Citing article, whole:
2 straipsnis. Pagrindinės šio įstatymo sąvokos
1. Branduolinė (atominė) elektrinė – visuma įrenginių ir statinių, skirtų elektros arba elektros ir šilumos energijai gaminti, naudojant branduolinį kurą.
2. Branduolinės (atominės) elektrinės projektas (toliau – projektas) – naujos branduolinės (atominės) elektrinės projektas, vykdomas branduolinės (atominės) elektrinės sklype, apimantis projektavimą, plėtrą, gamybą, tiekimą, statybą, eksploatavimą ir eksploatavimo nutraukimą.
3. Branduolinės (atominės) elektrinės projekto įgyvendinimo bendrovė (toliau – projekto įgyvendinimo bendrovė) – pagal šį ir kitus Lietuvos Respublikos įstatymus įsteigtas juridinis asmuo, kurio pagrindinis tikslas – įgyvendinti projektą.
4. Branduolinės (atominės) elektrinės sklypas – Lietuvos Respublikos įstatymo dėl koncesijos suteikimo ir Lietuvos Respublikos esminių turtinių įsipareigojimų prisiėmimo Visagino branduolinės (atominės) elektrinės projekte 3 straipsnio 1 dalies 2 punkte nurodytas žemės sklypas, skirtas branduolinės (atominės) elektrinės statybai.
5. Branduolinio įrenginio galia (toliau – galia) – branduolinio įrenginio gamintojo nustatyta didžiausia branduolinio įrenginio galia, kurią įrenginys gali pasiekti ir išlaikyti ilgalaikio nenutrūkstamo eksploatavimo metu.
6. Nacionalinis investuotojas – šio įstatymo 6 straipsnyje apibrėžtas juridinis asmuo.
7. Rezervinė galia – elektros galios ir energijos gamybos potencialas, reikalingas dažniui ir galios srautams reguliuoti ir elektros energijai gaminti nenumatytais gamybos sumažėjimo ar vartojimo padidėjimo atvejais.
8. Strateginis investuotojas – šio įstatymo 7 straipsnyje apibrėžtas juridinis asmuo.
9. Strateginis partneris – šio įstatymo 8 straipsnyje apibrėžtas juridinis asmuo.
10. Susijęs asmuo – asmuo, kuris tiesiogiai ar netiesiogiai tam tikro asmens yra kontroliuojamas, kontroliuoja tam tikrą asmenį arba yra bendrai kontroliuojamas su tam tikru asmeniu.
11. Susisiekimo komunikacijų, reikalingų sunkiasvoriams ir didžiagabaričiams kroviniams vežti naujos branduolinės (atominės) elektrinės statybai, parengimo valstybinės ir vietinės reikšmės keliuose projektas – pagal patvirtintą specialųjį planą įgyvendinamas kelio ir kelio infrastruktūros bei kitų susisiekimo komunikacijų nuo Klaipėdos valstybinio jūrų uosto krantinės iki branduolinės (atominės) elektrinės sklypo ribos nutiesimo ir (arba) pagerinimo projektas, skirtas šioje atkarpoje esančių Lietuvos Respublikos teritorijos susisiekimo infrastruktūros (kelių, viadukų, tiltų ir kitų) atitinkamų dalių statybai ir kitiems darbams, siekiant sudaryti galimybę vežti sunkiasvorius ir didžiagabaričius krovinius į branduolinės (atominės) elektrinės sklypą.
12. Valstybės įsipareigojimas už nacionalinį investuotoją – valstybės turtinis įsipareigojimas įvykdyti nacionalinio investuotojo ir (arba) nacionalinio investuotojo kontroliuojamo asmens, dalyvaujančio projekto įgyvendinimo bendrovėje, įsipareigojimus, išskyrus skolinantis prisiimtus įsipareigojimus, reikalingus projektui arba atskiram jo etapui įgyvendinti, jeigu šis neįvykdo projekto įgyvendinimo sutartyse nustatytų įsipareigojimų arba įvykdo ne visus tokius įsipareigojimus.
>>> 13. Šiame įstatyme vartojamos sąvokos „valstybės kontroliuojamas juridinis asmuo“, „kontrolė“ atitinka Lietuvos Respublikos koncesijų įstatymo (toliau – Koncesijų įstatymas) [[2 straipsnio 10 ir 11 dalyse]] nustatytas reikšmes.

Cited law (Lietuvos Respublikos koncesijų įstatymas), 2 straipsnis today:
2 straipsnis. Įstatymo tikslas
1. Šio įstatymo tikslas – užtikrinti efektyvų ir skaidrų koncesijų suteikimą, siekiant tenkinti visuomenės interesus ir poreikius.
2. Šis įstatymas reguliuoja koncesijų dalyką, suteikimą, valdymo, vykdymo ir ginčų sprendimo tvarką, nustato koncesijose dalyvaujančių asmenų teises, pareigas ir atsakomybę. Specialūs įstatymai gali nustatyti kitokį reguliavimą tik tiek, kiek tai neprieštarauja šio įstatymo nuostatoms, kuriomis įgyvendinama 2014 m. vasario 26 d. Europos Parlamento ir Tarybos direktyva 2014/23/ES dėl koncesijos sutarčių suteikimo (toliau – Direktyva 2014/23/ES).
3. Šis įstatymas taikomas darbų arba paslaugų koncesijų suteikimui, kurį atlieka suteikiančioji institucija ar suteikiančiosios institucijos (toliau kartu – suteikiančioji institucija), atitinkančios šio įstatymo 15 straipsnyje nurodytus reikalavimus, ir ekonominės veiklos vykdytojams.
4. Suteikiant šio įstatymo reguliuojamas koncesijas, laikomasi Sutarties dėl Europos Sąjungos veikimo 346 straipsnio nuostatų.

### 3f17612839b7
Tool says: the cited place does not exist in the other law.
Details: „2 straipsnio 10 ir 11 dalyse“ → Lietuvos Respublikos koncesijų įstatymas 2 str. 10 d.
Reference: „2 straipsnio 10 ir 11 dalyse“ at 2 str. 13 d.

### 4eb7aa39d44a
Tool says: the cited place does not exist in the other law.
Details: „2 straipsnio 10 ir 11 dalyse“ → Lietuvos Respublikos koncesijų įstatymas 2 str. 11 d.
Reference: „2 straipsnio 10 ir 11 dalyse“ at 2 str. 13 d.

---

## Lietuvos Respublikos sveikatos sistemos įstatymas
Citing article, long: the part in question whole, the rest shortened:
59^1^ straipsnis. Medicinos priemonių pateikimas rinkai ir tiekimas
1. Lietuvos Respublikos rinkai gali būti pateikiamos ir tiekiamos tik Reglamento (ES) 2017/745 arba Reglamento (ES) 2017/746 reikalavimus atitinkančios medicinos priemonė […]
2. Medicinos priemonių pateikimo rinkai, tiekimo reikalavimus nustato Reglamentas (ES) 2017/745 arba Reglamentas (ES) 2017/746, šis įstatymas ir sveikatos apsaugos minist […]
>>> 3. Medicinos priemonių gamintojai, turintys buveinę Lietuvos Respublikoje, prieš pateikdami rinkai savo vardu pagal užsakymą gaminamas medicinos priemones, sveikatos apsaugos ministro įgaliotai institucijai per atstumą, elektroninėmis priemonėmis per Lietuvos Respublikos paslaugų įstatyme nurodytą kontaktinį centrą (toliau – kontaktinis centras) arba kreipdamiesi tiesiogiai turi pateikti dokumentus su duomenimis apie savo buveinės adresą, medicinos priemonių techniniais duomenimis ir norimų įregistruoti medicinos priemonių atitiktį Reglamentui (ES) 2017/745 įrodančius dokumentus. Sveikatos apsaugos ministro įgaliota institucija ne vėliau kaip per 20 darbo dienų nuo reikalaujamų dokumentų gavimo dienos raštu informuoja asmenį apie priimtą sprendimą dėl pateikiamų rinkai medicinos priemonių įregistravimo ir registracijos numerio suteikimo arba atsisakymo jas įregistruoti. Į šį terminą neįskaitomas (neįskaitomi) laikotarpis (laikotarpiai), kai per šio straipsnio [[7 dalyje]] nurodytą terminą šalinami nustatyti trūkumai. Šioje dalyje nurodyti dokumentai teikiami sveikatos apsaugos ministro ar jo įgaliotos institucijos nustatyta tvarka.
4. Jeigu medicinos priemonės gamintojas neturi buveinės Europos ekonominės erdvės valstybėje, duomenis pagal šio straipsnio 3 dalį turi pateikti medicinos priemonės gamin […]
5. Šio straipsnio 3 ir (arba) 4 dalyse nurodyti asmenys gali pateikti rinkai šio straipsnio 3 dalyje nurodytas medicinos priemones tik jas įregistravę šio straipsnio 3 da […]
6. Sveikatos apsaugos ministro įgaliota institucija neįregistruoja šio straipsnio 3 dalyje nurodytų pateikiamų medicinos priemonių, jeigu:
1) pateikti ne visi reikalaujami dokumentai ir asmuo per 30 dienų nuo pranešimo apie trūkumus gavimo dienos nepašalina nurodytų trūkumų;
2) pateikti dokumentai netinkamai įforminti ir asmuo per 30 dienų nuo pranešimo apie trūkumus gavimo dienos nepašalina nurodytų trūkumų;
3) pateikti suklastoti dokumentai;
4) medicinos priemonės neatitinka Reglamento (ES) 2017/745 reikalavimų ir asmuo per 30 dienų nuo pranešimo apie trūkumus gavimo dienos nepašalina nurodytų trūkumų.
7. Sveikatos apsaugos ministro įgaliota institucija priima sprendimą sustabdyti šio straipsnio 3 dalyje nurodytą medicinos priemonių registracijos galiojimą 90 dienų terminui nuo šio sprendimo priėmimo dienos, jeigu:
1) yra gautas šio straipsnio 3 ir (arba) 4 dalyse nurodyto asmens prašymas arba, sveikatos apsaugos ministro įgaliotai institucijai, vykdančiai medicinos priemonių valstybinę priežiūrą, pateikus užklausą, iš šio asmens per 90 dienų nuo užklausos pateikimo dienos nebuvo gautas patvirtinimas apie vykdomą medicinos priemonių rinkos subjekto veiklą;
2) nustatoma, kad įregistruotos medicinos priemonės neatitinka Reglamento (ES) 2017/745 reikalavimų ir asmuo per 30 dienų nuo pranešimo apie trūkumus gavimo dienos nepašalina nurodytų trūkumų;
3) šio straipsnio 3 ir (arba) 4 dalyse nurodyti asmenys nesilaiko šio įstatymo ir Reglamento (ES) 2017/745 reikalavimų ir asmuo per 30 dienų nuo pranešimo apie trūkumus gavimo dienos nepašalina nurodytų trūkumų.
8. Sprendimas panaikinti šio straipsnio 3 dalyje nurodytų medicinos priemonių registracijos galiojimo sustabdymą priimamas, kai šio straipsnio 3 ir (arba) 4 dalyse nurody […]
9. Draudžiama pateikti rinkai medicinos priemones jų registracijos galiojimo sustabdymo laikotarpiu.
10. Medicinos priemonių gamintojai, medicinos priemonių gamintojų įgaliotieji atstovai, medicinos priemonių importuotojai, sistemas ar procedūrinius rinkinius surenkantys […]
11. Sveikatos apsaugos ministro įgaliota institucija panaikina šio straipsnio 3 dalyje nurodytų medicinos priemonių registracijos galiojimą, jeigu:
1) yra šio straipsnio 3 ir (arba) 4 dalyse nurodyto asmens prašymas;
2) nustatoma, kad šio straipsnio 3 ir (arba) 4 dalyse nurodytas juridinis asmuo yra likviduotas, fizinis asmuo – miręs;
3) nustatoma, kad šio straipsnio 3 ir (arba) 4 dalyse nurodytas asmuo pateikė suklastotus dokumentus;
4) per šio straipsnio 8 dalyje nustatytą terminą nepašalinami trūkumai, dėl kurių buvo sustabdytas medicinos priemonių registracijos galiojimas, ir subjektas nesikreipė d […]
5) per šio straipsnio 8 dalyje nustatytą terminą asmuo nesikreipė dėl medicinos priemonių registracijos galiojimo sustabdymo panaikinimo, kai medicinos priemonių registra […]
12. Draudžiama ne prekybos patalpose medicinos priemones pateikti rinkai ir (arba) tiekti medicinos priemonių vartotojams. Šis draudimas netaikomas medicinos priemonių pa […]
13. Sustabdžius medicinos priemonių registracijos galiojimą šio straipsnio 7 dalies 2 ar 3 punkte nurodytais pagrindais arba panaikinus medicinos priemonių registracijos  […]
TAR pastaba. 59^1 straipsnis įsigalioja po 6 mėnesių nuo Europos Komisijos pranešimo, kad Europos medicinos priemonių duomenų bazė EUDAMED visiškai atlieka savo funkcijas […]

Cited place: in the same article, shown above.

OLDER EDITION (2016-05-01) of the cited article:
59^1 straipsnis. Medicinos priemonių pateikimas rinkai ir platinimas
1. Lietuvos Respublikos rinkai gali būti teikiamos ir platinamos tik medicinos priemonių saugos techninių reglamentų, kuriuos tvirtina sveikatos apsaugos ministras, reika […]
2. Medicinos priemonių pateikimo rinkai, platinimo reikalavimus nustato šis įstatymas ir sveikatos apsaugos ministro ar jo įgaliotos institucijos patvirtinti teisės aktai […]
3. Medicinos priemonių gamintojai, procedūrinius rinkinius ir (arba) sistemas surenkantys ir (arba) sterilizuojantys asmenys, turintys buveinę Lietuvos Respublikoje, prie […]
4. Šio straipsnio 3 dalyje nurodyti medicinos priemonių rinkos subjektai sveikatos apsaugos ministro įgaliotai institucijai turi pateikti duomenis apie medicinos priemoni […]
1) gaminamas I klasės medicinos priemones;
2) gaminamas pagal užsakymą medicinos priemones;
3) surenkamas medicinos priemones, paženklintas „CE“ ženklu, pagal jų paskirtį ir pagal medicinos priemonės gamintojo pateiktus nurodymus, kad jas būtų galima pateikti ri […]
4) sterilizuojamas medicinos priemones, paženklintas „CE“ ženklu, pagal medicinos priemonės gamintojo pateiktus nurodymus, kad jas būtų galima pateikti rinkai kaip proced […]
5) gaminamas in vitro diagnostikos medicinos priemones;
6) gaminamas medicinos priemones veikimui įvertinti;
7) pagal užsakymą gaminamas aktyviąsias implantuojamąsias medicinos priemones.
5. Jeigu medicinos priemonės gamintojas neturi buveinės Europos ekonominės erdvės valstybėje narėje, duomenis pagal šio straipsnio 3 dalį turi pateikti medicinos priemonė […]
6. Šio straipsnio 3 ir (ar) 5 dalyse nurodyti asmenys gali teikti rinkai šio straipsnio 4 dalyje nurodytas medicinos priemones tik jas įregistravę šio straipsnio 3 dalyje […]
7. Sveikatos apsaugos ministro įgaliota institucija neįregistruoja šio straipsnio 4 dalyje nurodytų teikiamų medicinos priemonių, jeigu:
1) pateikti ne visi reikalaujami dokumentai ir asmuo per 30 dienų nuo pranešimo apie trūkumus gavimo dienos nepašalina nurodytų trūkumų;
2) pateikti dokumentai netinkamai įforminti ir asmuo per 30 dienų nuo pranešimo apie trūkumus gavimo dienos nepašalina nurodytų trūkumų;
3) pateikti suklastoti dokumentai;
4) medicinos priemonės neatitinka medicinos priemonių saugos techninių reglamentų reikalavimų ir asmuo per 30 dienų nuo pranešimo apie trūkumus gavimo dienos nepašalina nurodytų trūkumų.
8. Sveikatos apsaugos ministro įgaliota institucija priima sprendimą sustabdyti šio straipsnio 3 dalyje nurodytą medicinos priemonių registracijos galiojimą 90 dienų term […]
1) yra gautas šio straipsnio 3 ir (ar) 5 dalyse nurodyto asmens prašymas arba, sveikatos apsaugos ministro įgaliotai institucijai, vykdančiai medicinos priemonių valstybi […]
2) nustatoma, kad įregistruotos medicinos priemonės neatitinka medicinos priemonių saugos techninių reglamentų reikalavimų;
3) šio straipsnio 3 ir (ar) 5 dalyse nurodyti asmenys nesilaiko šio įstatymo ir medicinos priemonių saugos techninių reglamentų reikalavimų.
9. Sprendimas panaikinti šio straipsnio 3 dalyje nurodytos medicinos priemonių registracijos galiojimo sustabdymą priimamas, kai šio straipsnio 3 ir (ar) 5 dalyje nurodyt […]
10. Draudžiama pateikti į rinką medicinos priemones jų registracijos galiojimo sustabdymo laikotarpiu.
11. Medicinos priemonių gamintojai, medicinos priemonių gamintojų įgaliotieji atstovai, medicinos priemonių importuotojai ir medicinos priemonių platintojai, teikiantys L […]
12. Sveikatos apsaugos ministro įgaliota institucija panaikina šio straipsnio 3 dalyje nurodytos medicinos priemonių registracijos galiojimą, jeigu:
1) yra šio straipsnio 3 ir (ar) 5 dalyse nurodyto asmens prašymas;
2) nustatoma, kad šio straipsnio 3 ir (ar) 5 dalyse nurodytas juridinis asmuo yra likviduotas, fizinis asmuo – miręs;
3) nustatoma, kad šio straipsnio 3 ir (ar) 5 dalyse nurodytas asmuo pateikė suklastotus dokumentus;
4) per šio straipsnio 9 dalyje nustatytą terminą nepašalinami trūkumai, dėl kurių buvo sustabdytas medicinos priemonių registracijos galiojimas, ir subjektas nesikreipė d […]
5) per šio straipsnio 9 dalyje nustatytą terminą asmuo nesikreipė dėl medicinos priemonių registracijos galiojimo sustabdymo panaikinimo, kai medicinos priemonių registra […]
13. Draudžiama ne prekybos patalpose medicinos priemones teikti rinkai ir (arba) platinti medicinos priemonių vartotojams. Šis draudimas netaikomas medicinos priemonių pa […]
14. Galima demonstruoti parodose ir mugėse medicinos priemones, kurios neatitinka šio straipsnio 1 dalyje nurodytų reikalavimų, jeigu aiškiai ir matomoje vietoje yra pate […]
15. Sustabdžius medicinos priemonių registracijos galiojimą šio straipsnio 8 dalies 2 ar 3 punkte nurodytais pagrindais arba panaikinus medicinos priemonių registracijos  […]

OLDER EDITION (2016-05-01) of the citing provision (59^1 str. 3 d.):
3. Medicinos priemonių gamintojai, procedūrinius rinkinius ir (arba) sistemas surenkantys ir (arba) sterilizuojantys asmenys, turintys buveinę Lietuvos Respublikoje, prieš teikdami rinkai savo vardu šio straipsnio 4 dalyje nurodytas medicinos priemones, sveikatos apsaugos ministro įgaliotai institucijai per atstumą, elektroninėmis priemonėmis per Lietuvos Respublikos paslaugų įstatyme nurodytą kontaktinį centrą (toliau – kontaktinis centras) arba kreipdamiesi tiesiogiai turi pateikti dokumentus su duomenimis apie savo buveinės adresą, medicinos prietaisų techniniais duomenimis ir norimų įregistruoti medicinos priemonių atitiktį medicinos priemonių saugos techniniams reglamentams įrodančius dokumentus. Sveikatos apsaugos ministro įgaliota institucija ne vėliau kaip per 14 darbo dienų nuo reikalaujamų dokumentų gavimo dienos raštu informuoja asmenį apie priimtą sprendimą dėl teikiamų rinkai medicinos priemonių įregistravimo ir registracijos numerio suteikimo arba atsisakymo jas įregistruoti. Į šį terminą neįskaitomas (neįskaitomi) laikotarpis (laikotarpiai), kai per šio straipsnio 7 dalyje nurodytą terminą šalinami nustatyti trūkumai. Šioje dalyje nurodyti dokumentai teikiami sveikatos apsaugos ministro ar jo įgaliotos institucijos nustatyta tvarka.

### 9a8491059bdf
Tool says: the text that was cited has moved to another number, and something else stands at the cited number.
Details: Nuoroda „7 dalyje“ veda į  sveikatos sistemos įstatymas 59^1 str. 7 d., bet tekstas, kuris ten buvo 2016-05-01 redakcijoje, dabar yra 59^1 str. 6 d.
Reference: „7 dalyje“ at 59^1 str. 3 d.

---

## Lietuvos Respublikos elektros energetikos įstatymas
Citing article, long: the part in question whole, the rest shortened:
58 straipsnis. Prekybos elektros energija organizavimo principai
1. Elektros energija prekiaujama pagal Elektros energijos rinkos taisykles, kuriose nustatyti reikalavimai atitinka šio įstatymo 3 straipsnyje nustatytus tikslus.
2. Vartotojo objektas, esantis vienoje geografinėje vietoje ir savarankiškai prijungtas prie skirstomųjų ar perdavimo tinklų, gali gauti elektros energiją iš kelių vartot […]
3. Visi elektros energijos rinkos dalyviai turi reguliuojamojo trečiųjų asmenų dalyvavimo teisę persiųsti elektros energiją. Ši teisė įgyvendinama pagal Vyriausybės ar jo […]
4. Visas persiunčiamas elektros energijos kiekis turi būti suderintas su perdavimo sistemos ir skirstomųjų tinklų operatoriais ir, jeigu trūksta perdavimo ir (ar) skirsty […]
5. Centralizuotai elektros energija, pagaminta naudojant atsinaujinančius energijos išteklius, superkama iš elektros energijos gamintojų, kuriems kituose įstatymuose ir t […]
1) įmonė privalo turėti pakankamą finansinį pajėgumą, būtiną ne mažiau kaip dviejų kalendorinių mėnesių laikotarpio atsiskaitymams su gamintojais, elektros energijos gamy […]
2) įmonė privalo valdyti technines ir organizacines priemones, reikalingas laiku ir tinkamai administruoti duomenis apie gamintojų į elektros tinklus patiektą elektros en […]
3) įmonė privalo užtikrinti nupirktos elektros energijos pardavimą Elektros energijos rinkos taisyklėse nustatytais būdais ar šios elektros energijos pardavimą savo varto […]
4) įmonė privalo apskaitą, susijusią su centralizuotos elektros energijos iš atsinaujinančių energijos išteklių prekybos vykdymu, tvarkyti atskirai nuo bet kurios kitos v […]
5) įmonė įsipareigoja sudaryti centralizuotai superkamos elektros energijos, gaminamos naudojant atsinaujinančius energijos išteklius, gamybos prognozavimo ir atsiskaitym […]
6) įmonė įsipareigoja atlikti paskirtosios įmonės funkcijas laikydamasi Atsinaujinančių energijos išteklių naudojimo energijai gaminti skatinimo tvarkos apraše, Viešuosiu […]
TAR pastaba. 58 straipsnio 5 dalies redakcija, galiojanti iki 5 dalies naujos redakcijos įsigaliojimo, praėjus 2 mėnesiams po Europos Komisijos pritarimo pagal Sutarties  […]
5. Centralizuotai elektros energija, pagaminta naudojant atsinaujinančius energijos išteklius, superkama iš elektros energijos gamintojų, kuriems kituose įstatymuose ir t […]
1) yra valstybės tiesiogiai ar netiesiogiai, per kitus asmenis, kontroliuojamas energetikos srities juridinis asmuo; juridinis asmuo, kurį valstybė kontroliuoja netiesiog […]
2) privalo turėti pakankamą finansinį pajėgumą, būtiną ne mažiau kaip dviejų kalendorinių mėnesių laikotarpio atsiskaitymams su gamintojais, elektros energijos gamybai na […]
3) privalo valdyti technines ir organizacines priemones, reikalingas laiku ir tinkamai administruoti duomenis apie gamintojų į elektros tinklus patiektą elektros energiją […]
4) privalo užtikrinti nupirktos elektros energijos pardavimą Elektros energijos rinkos taisyklėse nustatytais būdais ar šios elektros energijos pardavimą savo vartotojams […]
5) privalo apskaitą, susijusią su centralizuotos elektros energijos iš atsinaujinančių energijos išteklių prekybos vykdymu, tvarkyti atskirai nuo bet kurios kitos veiklos […]
6) įsipareigoja sudaryti centralizuotai superkamos elektros energijos, gaminamos naudojant atsinaujinančius energijos išteklius, gamybos prognozavimo ir atsiskaitymo už g […]
7) turi darbuotojų veiklai vykdyti, atskirai vykdomos veiklos apskaitai tvarkyti, atsinaujinančių išteklių elektros energijos gamybos rinkos dalyviams informuoti ir konsu […]
8) juridinio asmens vadovas turi būti nepriekaištingos reputacijos, kad būtų užtikrintas patikimas ir skaidrus lėšų administravimas. Juridinio asmens vadovas negali būti  […]
9) įsipareigoja atlikti paskirtosios įmonės funkcijas laikydamasi Atsinaujinančių energijos išteklių naudojimo energijai gaminti plėtros ir skatinimo tvarkos apraše, Vieš […]
TAR pastaba. 58 straipsnio 5 dalies redakcija, įsigaliojanti praėjus 2 mėnesiams po Europos Komisijos pritarimo pagal Sutarties dėl Europos Sąjungos veikimo 108 straipsni […]
6. Nustačiusi, kad paskirtoji įmonė neatitinka šio straipsnio 5 dalyje nustatytų reikalavimų ar nesilaiko šio straipsnio 5 dalyje nustatytų veiklos sąlygų, Viešuosius int […]
7. Dėl elektros energijos iš atsinaujinančių energijos išteklių prekybos patirtos pagrįstos sąnaudos Vyriausybės nustatyta tvarka kompensuojamos iš viešuosius interesus a […]
TAR pastaba. 58 straipsnio papildymas 7 dalimi įsigalioja praėjus 2 mėnesiams po Europos Komisijos pritarimo pagal Sutarties dėl Europos Sąjungos veikimo 108 straipsnio 3 […]
8. Taryba tikrina, prižiūri ir kontroliuoja paskirtosios įmonės patirtų sąnaudų pagrįstumą.
TAR pastaba. 58 straipsnio papildymas 8 dalimi įsigalioja praėjus 2 mėnesiams po Europos Komisijos pritarimo pagal Sutarties dėl Europos Sąjungos veikimo 108 straipsnio 3 […]

### 76271ecc2614
Tool says: two units in force carry the same number.
Details: level: part; number(s) printed twice: ['5']

---

## Lietuvos Respublikos žemės ūkio paskirties žemės įsigijimo įstatymas
Citing article, long: the part in question whole, the rest shortened:
5 straipsnis. Pirmumo teisė įsigyti privačią žemės ūkio paskirties žemę
1. Pirmumo teisę įsigyti privačią žemės ūkio paskirties žemę už kainą, už kurią ji parduodama, ir kitomis tokiomis pačiomis sąlygomis, išskyrus atvejus, kai ji parduodama […]
1) žemės sklypo bendraturčiai – Civilinio kodekso 4.79 straipsnyje nustatyta tvarka;
2) parduodamo žemės sklypo naudotojas, naudojęs šią žemę žemės ūkio veiklai ne trumpiau kaip vienus metus pagal Nekilnojamojo turto registre šiam laikotarpiui įregistruot […]
3) asmuo, nuosavybės teise turintis žemės ūkio paskirties žemės sklypą, kuris ribojasi su parduodamu žemės ūkio paskirties žemės sklypu, – jeigu jis, būdamas fizinis asmu […]
>>> 2. Pirmumo teisę (išskyrus atvejus, kai pirmumo teise pasinaudoja žemės sklypo bendraturčiai Civilinio kodekso 4.79 straipsnyje nustatyta tvarka) įsigyti privačios žemės ūkio paskirties žemės, kurią pagal galiojančius detaliuosius ar specialiuosius planus planuojama panaudoti visuomenės poreikiams, taip pat žemės ūkio paskirties žemės, reikalingos valstybės biudžeto ir Europos Sąjungos lėšomis finansuojamiems valstybei nuosavybės teise priklausančių melioracijos statinių ir (ar) sistemų rekonstravimo ir projektavimo darbams atlikti ir apleistų žemės plotų mažinimo priemonėms įgyvendinti, už kainą, už kurią ji parduodama, ir kitomis tokiomis pačiomis sąlygomis turi valstybė. Kaina, kurią valstybė gali mokėti už perkamus privačios žemės ūkio paskirties žemės sklypus, negali viršyti šių žemės sklypų vidutinės rinkos vertės, apskaičiuotos atliekant vertinimą visuotiniu būdu Vyriausybės nustatyta tvarka, arba rinkos vertės, apskaičiuotos valstybės vardu veikiančios institucijos ar įmonės užsakymu, taikant Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatyme nustatytą individualų turto vertinimo būdą, jeigu pastaroji vertė yra didesnė. Nacionalinė žemės tarnyba ar valstybės įmonė Žemės ūkio duomenų centras žemės ūkio paskirties žemę, reikalingą valstybės biudžeto ir Europos Sąjungos lėšomis finansuojamiems valstybei nuosavybės teise priklausančių melioracijos statinių ir (ar) sistemų rekonstravimo ir projektavimo darbams atlikti ir apleistų žemės plotų mažinimo priemonėms įgyvendinti, vadovaudamasi Žemės įstatymu, gali nuomoti (Civilinio kodekso 6.559 straipsnyje nustatyta tvarka perimti nuomotojo teises ir pareigas, jeigu nuomos sutartis įregistruota viešajame registre) be aukciono asmeniui (-ims), teisėtai ją naudojusiam (-iems) iki žemės ūkio paskirties žemės perėjimo valstybės nuosavybėn. Sukauptos lėšos pagal šį įstatymą už išnuomotą valstybinę žemę skiriamos žemei, reikalingai valstybei nuosavybės teise priklausančių melioracijos statinių ir (ar) sistemų rekonstravimo ir projektavimo darbams atlikti ir apleistų žemės plotų mažinimo priemonėms įgyvendinti ir (ar) išpirkti.
3. Žemės savininkas apie sprendimą parduoti žemės ūkio paskirties žemės sklypą praneša pasirinktam notarui arba Nacionalinei žemės tarnybai. Pranešime apie sprendimą pard […]
4. Nacionalinė žemės tarnyba apie parduodamą žemės ūkio paskirties žemės sklypą, pardavimo sąlygas ir sąlygas, kada asmenys gali pasinaudoti pirmumo teise įsigyti parduod […]
5. Nacionalinė žemės tarnyba, gavusi rašytinį sutikimą, sprendimą pirkti žemės ūkio paskirties žemės sklypą, ne vėliau kaip per 5 darbo dienas nuo termino, per kurį asmen […]
6. Kai pirmumo teisę turintys asmenys atsisako pirkti žemės ūkio paskirties žemės sklypą arba nustatytu laiku nepateikia sutikimo pirkti žemės ūkio paskirties žemės sklyp […]
7. Žemės ūkio paskirties žemės sklypas parduodamas neatliekant šio straipsnio 3–6 dalyse nustatytų procedūrų, jeigu žemės ūkio paskirties žemės sklypo savininko pasirinkt […]
8. Jeigu žemės ūkio paskirties žemės sklypas parduotas pažeidžiant pirmumo teisę jį pirkti, suinteresuotas asmuo per 3 mėnesius nuo sužinojimo apie tai dienos arba nuo mo […]
9. Šio straipsnio 5 ir 6 dalyse nurodytos pažymos galioja vienus metus nuo jų išdavimo dienos, bet ne ilgiau, iki pasikeičia duomenys, pagal kuriuos išduotos šios pažymos […]

### ce731af9fbc9
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2026-05-01: Lietuvos Respublikos turto ir verslo vertinimo pagrindų įstatymas
Register: the cited law is not in force since 2026-05-01.

---

## Lietuvos Respublikos branduolinės (atominės) elektrinės įstatymas
Citing article, whole:
16 straipsnis. Kvalifikacijos reikalavimai
>>> ¶1 Užsienio valstybių fiziniai ir juridiniai asmenys turi teisę atlikti su projekto įgyvendinimu susijusius darbus, kuriems atlikti reikalingas Statybos įstatyme nustatytas atestatas ar teisės užsiimti atitinkama veikla pripažinimo dokumentas, prieš tai įgiję atestatą Statybos įstatymo nustatyta tvarka arba pripažinus jų kilmės valstybėje turimą teisę užsiimti analogiška veikla Lietuvos Respublikoje, vadovaujantis mutatis mutandis teisės aktuose įtvirtinta kvalifikacijos pripažinimo procedūra, taikoma Europos Sąjungos valstybių narių fiziniams, juridiniams asmenims ar kitoms organizacijoms, juridinio asmens ar kitos organizacijos padaliniams, išskyrus Statybos įstatymo [[10 straipsnio 12 dalyje]] ir 18^1 straipsnio 2 dalyje nustatytą reikalavimą pateikti kilmės valstybėje galiojantį dokumentą, patvirtinantį kilmės valstybėje turimos teisės pripažinimą, jeigu toks dokumentas jų kilmės valstybėje nėra išduodamas.

Cited law (Lietuvos Respublikos statybos įstatymas), 10 straipsnis today:
10 straipsnis. Statybos srities gaminių kontaktinis centras
1. Reglamento (ES) 2024/3110 72 straipsnyje numatytas Statybos srities gaminių kontaktinio centro (toliau – kontaktinis centras) funkcijas Lietuvos Respublikoje atlieka Vyriausybės įgaliotas viešasis juridinis asmuo.
2. Lėšos kontaktinio centro funkcijoms atlikti skiriamos ir administruojamos Lietuvos Respublikos biudžeto sandaros įstatyme nustatyta tvarka. Šios lėšos skiriamos iš Lietuvos Respublikos ekonomikos ir inovacijų ministerijai numatytų bendrųjų valstybės biudžeto asignavimų.
3. Kontaktinio centro paslaugos turi būti teikiamos pagal 2018 m. spalio 2 d. Europos Parlamento ir Tarybos reglamentą (ES) 2018/1724, kuriuo sukuriami bendrieji skaitmeniniai vartai, skirti suteikti prieigą prie informacijos, procedūrų ir pagalbos bei problemų sprendimo paslaugų, ir kuriuo iš dalies keičiamas Reglamentas (ES) Nr. 1024/2012, su visais pakeitimais.

### 9bff26891eb4
Tool says: the cited place does not exist in the other law.
Details: „10 straipsnio 12 dalyje“ → Lietuvos Respublikos statybos įstatymas 10 str. 12 d.
Reference: „10 straipsnio 12 dalyje“ at 16 str. 1 d.

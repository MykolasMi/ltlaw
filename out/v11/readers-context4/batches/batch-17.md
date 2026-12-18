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

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
170 straipsnis. Konstitucijos keitimo įstatymų projektų pateikimo ir svarstymo
ypatumai
>>> 1. 300 tūkstančių Lietuvos Respublikos piliečių, turinčių rinkimų teisę, Piliečių įstatymų leidybos iniciatyvos konstitucinio įstatymo nustatyta tvarka Seime inicijuotą Konstitucijos keitimo įstatymo projektą Seimas privalo svarstyti. Šis projektas turi būti pateiktas artimiausiame eilinės Seimo sesijos posėdyje, bet ne anksčiau kaip po 10 darbo dienų nuo jo įregistravimo Seimo posėdžių sekretoriate dienos.
2. Konstitucijos keitimo įstatymų projektai po jų pateikimo Seimo posėdyje skelbiami visuomenei svarstyti šio statuto 126 straipsnyje nustatyta tvarka.
3. Konstitucijos keitimo įstatymų projektai negali būti svarstomi ir priimami skubos ar ypatingos skubos tvarka.
4. Pagrindinis Konstitucijos keitimo įstatymų projektus svarstantis komitetas yra Teisės ir teisėtvarkos komitetas. Komitetai, Seimo paskirti papildomais svarstyti Konstitucijos keitimo įstatymo projektą, savo sprendimą dėl šio projekto privalo priimti likus ne mažiau kaip vienam mėnesiui iki šio projekto svarstymo Teisės ir teisėtvarkos komitete.
5. Teisės ir teisėtvarkos komitetas Konstitucijos keitimo įstatymo projektą privalo apsvarstyti ne vėliau kaip prieš 10 dienų iki šio projekto svarstymo Seimo posėdyje. Teisės ir teisėtvarkos komiteto priimtas sprendimas dėl Konstitucijos keitimo įstatymo projekto likus ne mažiau kaip 7 dienoms iki projekto svarstymo Seimo posėdyje turi būti išdalytas Seimo nariams, taip pat įteiktas Respublikos Prezidentui ir Vyriausybei.
6. Svarstymo Teisės ir teisėtvarkos komitete metu turi būti priimtas vienas iš šių sprendimų, kuris pateikiamas svarstyti Konstitucijos keitimo įstatymo projekto svarstymo Seimo posėdyje metu:
1) pritarti iniciatorių pateiktam Konstitucijos keitimo įstatymo projektui ir komiteto išvadoms;
2) pritarti komiteto patobulintam Konstitucijos keitimo įstatymo projektui ir komiteto išvadoms. Patobulintame Konstitucijos keitimo įstatymo projekte gali būti atlikti tik neesminiai pakeitimai, nekeičiantys Konstitucijos keitimo įstatymo projekto turinio esmės, ir (ar) redakciniai ir (ar) dėl teisės technikos reikalingi pakeitimai;
3) Konstitucijos keitimo įstatymo projektą atmesti;
4) grąžinti Konstitucijos keitimo įstatymo projektą, išskyrus piliečių teikiamą Konstitucijos keitimo įstatymo projektą, iniciatoriams tobulinti ir pasiūlyti jiems, vadovaujantis šio statuto 169 straipsnio nuostatomis, įregistruoti naują Konstitucijos keitimo įstatymo projektą.
7. Svarstant Konstitucijos keitimo įstatymo projektą, Seimo posėdyje neleidžiama riboti diskusijų dėl šio projekto, išskyrus atvejus, kai toks sprendimas priimamas ne mažesne kaip 1/3 visų Seimo narių balsų dauguma.
8. Seimo narių pasiūlymai dėl Konstitucijos keitimo įstatymo projekto, kuriais Konstitucijos keitimo įstatymo projektas būtų pakeistas taip, kad būtų iškreiptas Konstitucijos keitimo įstatymo projekto tikslas, pakeistas siūlomo konstitucinio teisinio reguliavimo mastas, taip pat kuriais siūlomos kitokios konstitucinio teisinio reguliavimo priemonės projekto tikslui pasiekti ar siūloma keisti kitą Konstitucijos nuostatą, nesvarstomi ir dėl jų nebalsuojama.
9. Seimo narių redakcinės ir (ar) su teisės technika susijusios pastabos ir pasiūlymai dėl Konstitucijos keitimo įstatymo projekto teksto, pateikti po to, kai Seimas pirmą kartą balsuodamas dėl šio projekto jam pritarė ne mažesne kaip 2/3 visų Seimo narių balsų dauguma, Seimo posėdyje nesvarstomi ir dėl jų nebalsuojama, kai Seimas antrą kartą svarsto ir balsuoja dėl Konstitucijos keitimo įstatymo projekto.
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
Nr. KT2-N1/2014, 2014-01-24, paskelbta TAR 2014-01-24, i. k. 2014-00478

### ada0d0675248
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Seimo posėdžių sekretoriatas“, kuri paskutinį teisės aktą registre priėmė 2012-06-15
Register: „Lietuvos Respublikos Seimo posėdžių sekretoriatas“ adopted 131 acts, the first 2008-05-28, the last 2012-06-15.
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

---

## Lietuvos Respublikos Konstitucinio Teismo įstatymas
Citing article, whole:
70 straipsnis. Prašymo ištirti teisės akto atitikimą Konstitucijai sugrąžinimas
¶1 pareiškėjui
>>> ¶2 Konstitucinio Teismo pirmininkas savo iniciatyva arba teisėjo siūlymu grąžina pareiškėjui prašymą, jeigu:
1) prašymas arba jo priedai neatitinka šio įstatymo 66 ir 67 straipsniuose nustatytų reikalavimų;
2) Konstitucijos 106 straipsnio ketvirtojoje dalyje nurodytas asmuo neišnaudojo visų įstatymuose nustatytų savo konstitucinių teisių ar laisvių gynybos priemonių, įskaitant teisę kreiptis į teismą;
3) Konstitucijos 106 straipsnio ketvirtojoje dalyje nurodytas asmuo nepašalino trūkumų šio įstatymo 24 straipsnio ketvirtojoje dalyje nustatytu atveju ir terminais.
¶3 Prašymo grąžinimas neatima teisės kreiptis į Konstitucinį Teismą bendra tvarka, kai bus pašalinti buvę trūkumai.

### 91410925666c
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos Konstitucinio Teismo įstatymas

---

## LIETUVOS RESPUBLIKOS PAREIGŪNŲ IR KARIŲ VALSTYBINIŲ PENSIJŲ ĮSTATYMO NR. I-693 3, 6, 7, 9, 16 STRAIPSNIŲ PAKEITIMO IR ĮSTATYMO PAPILDYMO 15^2 STRAIPSNIU ĮSTATYM
Citing article, whole:
6 straipsnis. 16 straipsnio pakeitimas
1. Pakeisti 16 straipsnio pavadinimą ir jį išdėstyti taip:
„16 straipsnis. Įstatymo įsigaliojimas ir taikymas“.
2. Pakeisti 16 straipsnio 3 dalies 1 punktą ir jį išdėstyti taip:
>>> „1) faktinis tarnybos kitų valstybių ginkluotosiose pajėgose, pasienio tarnyboje, vidaus reikalų ir kitose tarnybose (išskyrus tarnybą naikintojų būriuose ir batalionuose) laikas iki 1990 m. kovo 11 d. ir faktinis Lietuvoje veikusių SSRS karinių komisariatų pašauktų asmenų prievartinės būtinosios karinės tarnybos SSRS ginkluotosiose pajėgose, pasienio tarnyboje, vidaus reikalų ir kitose tarnybose laikas po 1990 m. kovo 11 d., jeigu asmuo už jį negauna kitos valstybės pensijos;“.
3. Pakeisti 16 straipsnio 3 dalies 2 punktą ir jį išdėstyti taip:
„2) darbo policijoje (milicijoje), Valstybės sienos apsaugos tarnyboje, vidaus tarnybos, valstybės saugumo, krašto apsaugos ir prokuratūros sistemose laikas Darbo sutarties įstatymo pagrindais, jeigu vėliau tos pareigos priskirtos pareigūno ar kario pareigoms;“.
4. Papildyti 16 straipsnio 3 dalį nauju 4 punktu:
„4) tarnybos Lietuvos Respublikos Aukščiausiosios Tarybos Apsaugos skyriuje laikas;“.
5. Papildyti 16 straipsnio 3 dalį nauju 5 punktu:
„5) tarnybos Lietuvos Respublikos valstybės institucijose ar įstaigose, kuriose tarnyba organizuota statutiniais pagrindais, laikas, nenurodytas šios dalies 2 ir 3 punktuose;“.
6. Buvusius 16 straipsnio 3 dalies 4, 5 ir 6 punktus laikyti atitinkamai 6, 7 ir 8 punktais.
7. Pakeisti 16 straipsnio 3 dalies 8 punktą ir jį išdėstyti taip:
>>> „8) mokymosi aukštosiose, specialiosiose vidurinėse, aukštesniosiose Lietuvos Respublikos policijos (vidaus reikalų), saugumo ir karo mokyklose laikas. Mokymosi analogiškose kitų valstybių mokyklose laikas gali būti įskaitytas į tarnybos laiką pensijai skirti Lietuvos Respublikos Vyriausybės nustatyta tvarka. Į tarnybos laiką pensijai skirti taip pat įskaitoma pusė mokymosi kitose aukštosiose, aukštesniosiose ir specialiosiose vidurinėse mokyklose laiko, jeigu tarp mokslo baigimo ir stojimo į tarnybą nepraėję 3 mėnesiai. Į 3 mėnesių terminą neįskaičiuojamas ligos, nėštumo ir gimdymo atostogų (moterims, kurios neturėjo teisės į nėštumo ir gimdymo atostogas, – laikotarpis, apimantis 70 kalendorinių dienų iki gimdymo ir 56 kalendorines dienas po gimdymo (komplikuoto gimdymo atveju arba gimus dviem ar daugiau vaikų – 70 kalendorinių dienų), taip pat iki 1995 m. sausio 1 d. prievolės būdu atliktos tikrosios krašto apsaugos tarnybos ar dalyvavimo kariniuose mokymuose laikas.“
8. Pakeisti 16 straipsnio 5 dalį ir ją išdėstyti taip:
>>> „5. Apskaičiuojant pareigūnų ir karių valstybines pensijas už iki 1995 m. sausio 1 d. buvusius tarnybos metus, įskaitytus į tarnybos laiką pensijai skirti, šio įstatymo 7 straipsnio 2, 3 ir 4 dalyse, taip pat šio įstatymo 9 straipsnio 1 dalyje nurodyti procentai didinami 1,8 karto. Prilyginant tarnybos laiką 25 metams pagal šio įstatymo 9 straipsnio 2 dalį, ši taisyklė taikoma tik tarnybos metams, buvusiems iki 1995 m. sausio 1 d.“
9. Papildyti 16 straipsnį 13 dalimi:
>>> „13. Į tarnybos laiką, nurodytą šio įstatymo 6 straipsnyje, taip pat įskaitomi šie laikotarpiai, buvę nuo 1995 m. sausio 1 d. iki 2003 m. gegužės 1 d.:
1) Lietuvos policijos akademijos ir aukštųjų mokyklų policijos fakultetų studentų bei Vidaus reikalų ministerijos aukštesniųjų policijos mokyklų klausytojų faktinis tarnybos laikas, jeigu asmenims, kurie mokėsi nurodytų įstaigų dieniniuose skyriuose, buvo pavesta saugoti viešąją tvarką arba vykdyti kitas pareigas, susijusias su viešosios tvarkos užtikrinimu ir palaikymu, taip pat laikas, kai minėti asmenys atliko praktiką arba stažavo vidaus reikalų, valstybės saugumo, krašto apsaugos sistemų įstaigose;
2) tarnybos laikas policijos rezerve, kai asmenys saugojo viešąją tvarką arba vykdė kitas pareigas, susijusias su viešosios tvarkos užtikrinimu ir palaikymu.“

### x8a9e09065d9
Tool says: a time limit has passed.
Details: terminas 1990-03-11 ankstesnis už priėmimo datą 2015-06-25 | limit: 1990-03-11, adopted: 2015-06-25
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS PAREIGŪNŲ IR KARIŲ VALSTYBINIŲ PENSIJŲ ĮSTATYMO NR. I-693 3, 6, 7, 9, 16 STRAIPSNIŲ PAKEITIMO IR ĮSTATYMO PAPILDYMO 15^2 STRAIPSNIU ĮSTATYMAS

### x551918e4cc0
Tool says: a time limit has passed.
Details: terminas 1995-01-01 ankstesnis už priėmimo datą 2015-06-25 | limit: 1995-01-01, adopted: 2015-06-25
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS PAREIGŪNŲ IR KARIŲ VALSTYBINIŲ PENSIJŲ ĮSTATYMO NR. I-693 3, 6, 7, 9, 16 STRAIPSNIŲ PAKEITIMO IR ĮSTATYMO PAPILDYMO 15^2 STRAIPSNIU ĮSTATYMAS

### x345770ad89a
Tool says: a time limit has passed.
Details: terminas 1995-01-01 ankstesnis už priėmimo datą 2015-06-25 | limit: 1995-01-01, adopted: 2015-06-25
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS PAREIGŪNŲ IR KARIŲ VALSTYBINIŲ PENSIJŲ ĮSTATYMO NR. I-693 3, 6, 7, 9, 16 STRAIPSNIŲ PAKEITIMO IR ĮSTATYMO PAPILDYMO 15^2 STRAIPSNIU ĮSTATYMAS

### x7bb31a12130
Tool says: a time limit has passed.
Details: terminas 1995-01-01 ankstesnis už priėmimo datą 2015-06-25 | limit: 1995-01-01, adopted: 2015-06-25
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS PAREIGŪNŲ IR KARIŲ VALSTYBINIŲ PENSIJŲ ĮSTATYMO NR. I-693 3, 6, 7, 9, 16 STRAIPSNIŲ PAKEITIMO IR ĮSTATYMO PAPILDYMO 15^2 STRAIPSNIU ĮSTATYMAS

### x1a374c0ad0d
Tool says: a time limit has passed.
Details: terminas 2003-05-01 ankstesnis už priėmimo datą 2015-06-25 | limit: 2003-05-01, adopted: 2015-06-25
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS PAREIGŪNŲ IR KARIŲ VALSTYBINIŲ PENSIJŲ ĮSTATYMO NR. I-693 3, 6, 7, 9, 16 STRAIPSNIŲ PAKEITIMO IR ĮSTATYMO PAPILDYMO 15^2 STRAIPSNIU ĮSTATYMAS

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
180^6 straipsnis. Subsidiarumo principo kontrolė
1. Už tinkamai ir laiku atliekamą subsidiarumo principo kontrolę pagal komitetų veiklos kryptis tiesiogiai yra atsakingi specializuoti komitetai.
2. Specializuotas komitetas prireikus pateikia Europos reikalų komitetui ar Užsienio reikalų komitetui (dėl sričių, nurodytų šio statuto 180^2 straipsnio 3 dalyje) išvadą dėl pagal teisėkūros procedūrą priimamo akto projekto atitikties subsidiarumo principui paprastai ne vėliau kaip per 5 savaites nuo šio akto projekto gavimo arba per 10 darbo dienų nuo Vyriausybės nuomonės, pateikiamos šio statuto 180^7 straipsnio 3 dalyje nustatyta tvarka, dėl pagal teisėkūros procedūrą priimamo akto projekto atitikties subsidiarumo principui gavimo. Seimo kanceliarijos Teisės departamentas specializuoto komiteto prašymu parengia išvadą dėl pagal teisėkūros procedūrą priimamo akto projekto atitikties subsidiarumo principui.
3. Europos reikalų komitetas arba Užsienio reikalų komitetas pagal kompetenciją savo (komiteto pirmininko) iniciatyva arba gavę Seimo Pirmininko prašymą, specializuotų komitetų išvadas, pateiktas pagal šio straipsnio 2 dalį, frakcijos kreipimąsi, Vyriausybės nuomonę, pateiktą šio statuto 180^7 straipsnio 3 dalyje nustatyta tvarka, dėl pagal teisėkūros procedūrą priimamo akto projekto atitikties subsidiarumo principui, šio akto projekto atitikties subsidiarumo principui klausimą komiteto posėdyje apsvarsto paprastai per vieną savaitę. Šiame posėdyje taip pat dalyvauja specializuotų komitetų, Seimo kanceliarijos Teisės departamento, pateikusių išvadas dėl pagal teisėkūros procedūrą priimamo akto projekto atitikties subsidiarumo principui, atstovai.
4. Jeigu Europos reikalų komitetas arba Užsienio reikalų komitetas nusprendžia, kad pagal teisėkūros procedūrą priimamo akto projektas gali prieštarauti subsidiarumo principui, Europos reikalų komiteto arba Užsienio reikalų komiteto išvada kartu su Seimo rezoliucijos dėl pagrįstos nuomonės dėl pagal teisėkūros procedūrą priimamo akto projekto prieštaravimo subsidiarumo principui projektu perduodama Seimui svarstyti plenariniame posėdyje.
>>> 5. Europos reikalų komiteto arba Užsienio reikalų komiteto išvada dėl pagal teisėkūros procedūrą priimamo akto projekto galimo prieštaravimo subsidiarumo principui turi būti apsvarstyta Seimo posėdyje ne vėliau kaip per vieną savaitę nuo šios išvados užregistravimo Seimo posėdžių sekretoriate ir, jei įmanoma, ne vėliau kaip likus vienai savaitei iki 8 savaičių termino, skaičiuojamo nuo pagal teisėkūros procedūrą priimamo akto projekto perdavimo Europos Sąjungos valstybių narių nacionaliniams parlamentams visomis oficialiomis Europos Sąjungos kalbomis, pabaigos.
6. Europos reikalų komiteto arba Užsienio reikalų komiteto pateiktas Seimo rezoliucijos dėl pagrįstos nuomonės dėl pagal teisėkūros procedūrą priimamo akto projekto prieštaravimo subsidiarumo principui projektas Seimo posėdyje svarstomas ir priimamas ypatingos skubos tvarka. Šio posėdžio metu pristatomos specializuotų komitetų ir Europos reikalų komiteto arba Užsienio reikalų komiteto išvados dėl pagal teisėkūros procedūrą priimamo akto projekto galimo prieštaravimo subsidiarumo principui.
7. Seimo rezoliucija dėl pagrįstos nuomonės dėl pagal teisėkūros procedūrą priimamo akto projekto prieštaravimo subsidiarumo principui perduodama Vyriausybei, Seimo nuolatiniam atstovui Europos Sąjungoje. Ši Seimo rezoliucija skelbiama Teisės aktų registre, jeigu Seimas nenusprendžia rezoliucijos neskelbti.
8. Europos reikalų komitetas arba Užsienio reikalų komitetas pagal kompetenciją yra atsakingi už tai, kad apie šio straipsnio 7 dalyje nurodytą Seimo rezoliuciją kuo skubiau, ne vėliau kaip per vieną savaitę nuo jos priėmimo, būtų pranešta Europos Parlamento, Europos Sąjungos Tarybos ir Europos Komisijos pirmininkams ir kitų Europos Sąjungos valstybių narių nacionaliniams parlamentams.

### 8c8bed8f0ed2
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Seimo posėdžių sekretoriatas“, kuri paskutinį teisės aktą registre priėmė 2012-06-15
Register: „Lietuvos Respublikos Seimo posėdžių sekretoriatas“ adopted 131 acts, the first 2008-05-28, the last 2012-06-15.
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

---

## Lietuvos Respublikos sveikatos sistemos įstatymas
Citing article, whole:
51 straipsnis. Sveikatos priežiūros ir farmacijos specialistų profesinis tobulinimasis
ir jo finansavimas
>>> 1. Sveikatos priežiūros ir farmacijos specialistų profesiniu tobulinimusi rūpinasi sveikatos priežiūros ir farmacinės veiklos įstaigos, įmonės, jų steigėjai bei profesinės sveikatos priežiūros ir farmacinės veiklos specialistų organizacijos. Šių specialistų rengimo ir profesinio tobulinimosi užsakovai yra Sveikatos apsaugos ministerija ir Švietimo ir mokslo ministerija.
2. Sveikatos priežiūros bei farmacijos specialistų kvalifikacijos kėlimo tvarką nustato Sveikatos apsaugos ministerija, derindama su profesinėmis sveikatos priežiūros ir farmacinės veiklos specialistų organizacijomis.
3. Valstybės ir savivaldybių sveikatos priežiūros įstaigų specialistų kvalifikacijos kėlimo ir persikvalifikavimo išlaidos Sveikatos apsaugos ministerijos nustatyta tvarka ir sąlygomis yra padengiamos iš valstybės ar savivaldybių biudžetų lėšų, jeigu šių išlaidų kitų padengimo šaltinių nenustato kiti įstatymai.
4. Kitų sveikatos priežiūros ir farmacijos įstaigų ir įmonių specialistų kvalifikacijos kėlimo, persikvalifikavimo ir profesinio tobulinimosi išlaidos padengiamos iš šių įstaigų ir įmonių ar pačių specialistų lėšų.

### dd5ae2a13bff
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos švietimo ir mokslo ministerija“, kuri paskutinį teisės aktą registre priėmė 2018-12-27
Register: „Lietuvos Respublikos švietimo ir mokslo ministerija“ adopted 5483 acts, the first 1994-08-26, the last 2018-12-27.
Adopted / register number of the citing law: Lietuvos Respublikos sveikatos sistemos įstatymas

---

## LIETUVOS RESPUBLIKOS VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO NR. I-1336 6, 10, 11, 12, 14, 15, 16, 19, 19^1, 21, 29, 30, 32, 36, 40 IR 41 STRAIPSNIŲ PAKEITIMO 
Citing article, whole:
1 straipsnis. 6 straipsnio pakeitimas
1. Pakeisti 6 straipsnio 1 dalį ir ją išdėstyti taip:
„1. Nesukakę Lietuvos Respublikos socialinio draudimo pensijų įstatyme nustatyto socialinio draudimo senatvės pensijos amžiaus (toliau – senatvės pensijos amžius) ir neturintys draudžiamųjų pajamų, valstybės tarnautojų ir profesinės karo tarnybos karių bei deleguotų asmenų sutuoktiniai – tuo laikotarpiu, kai jie gyvena užsienyje kartu su valstybės tarnautoju ar deleguotu asmeniu, jeigu pastarasis asmuo deleguotas ar valstybės tarnautojas perkeltas į pareigas Lietuvos Respublikos diplomatinėje atstovybėje, konsulinėje įstaigoje, Lietuvos Respublikos atstovybėje prie tarptautinės organizacijos, tarptautinėje ar Europos Sąjungos institucijoje arba užsienio valstybės institucijoje, pasiųstas dirbti į specialiąją misiją, ar kai jie gyvena kartu su profesinės karo tarnybos kariu, jeigu profesinės karo tarnybos karys paskirtas atlikti karo tarnybą Lietuvos Respublikos diplomatinėje atstovybėje, konsulinėje įstaigoje, Lietuvos Respublikos atstovybėje prie tarptautinės organizacijos, užsienio valstybės ar tarptautinėje karinėje arba gynybos institucijoje, taip pat Respublikos Prezidento sutuoktinis draudžiami valstybės lėšomis pensijų, motinystės, nedarbo socialiniu draudimu. Šioje dalyje nurodyti asmenys draudžiami valstybės lėšomis atitinkamai nuo valstybės tarnautojo ar profesinės tarnybos kario 0,5 pareiginės algos arba pagal delegavimo sutartį deleguoto asmens 0,5 darbo užmokesčio, arba Respublikos Prezidento 0,5 darbo užmokesčio, o kai nurodytos 0,5 pareiginės algos ar 0,5 darbo užmokesčio suma nesiekia Lietuvos Respublikos Vyriausybės patvirtintos minimaliosios mėnesinės algos, – nuo Vyriausybės patvirtintos minimaliosios mėnesinės algos. Deleguotų asmenų sutuoktiniai draudžiami tik tuo atveju, jeigu deleguotam asmeniui darbo užmokestį ir nuo jo socialinio draudimo įmokas moka asmenį delegavusi Lietuvos Respublikos deleguojančioji institucija. Nesukakęs senatvės pensijos amžiaus ir neturintis draudžiamųjų pajamų Respublikos Prezidento sutuoktinis draudžiamas Respublikos Prezidento kadencijos laikotarpiu.“
2. Pakeisti 6 straipsnio 3 dalį ir ją išdėstyti taip:
>>> „3. Nesukakęs senatvės pensijos amžiaus vienas iš neįgalaus asmens, kuriam nustatytas specialusis nuolatinės slaugos poreikis ar specialusis nuolatinės priežiūros (pagalbos) poreikis, tėvų (įtėvių) arba asmuo, paskirtas šio neįgalaus asmens globėju ar rūpintoju, slaugantys ar nuolat prižiūrintys namuose šį neįgalų asmenį (teikiantys pagalbą namuose šiam neįgaliam asmeniui), draudžiami valstybės lėšomis pensijų ir nedarbo socialiniu draudimu. Šioje dalyje nurodyti asmenys draudžiami valstybės lėšomis tik tuo atveju, jeigu jie tuo laikotarpiu neturi draudžiamųjų pajamų, socialinio draudimo įmokas skaičiuojant nuo Vyriausybės patvirtintos minimaliosios mėnesinės algos, arba jų pajamos mažesnės negu atitinkamo laikotarpio Vyriausybės patvirtintų minimaliųjų mėnesinių algų suma. Šioje dalyje nurodyti asmenys, kurių draudžiamųjų pajamų suma per atitinkamo laikotarpio kalendorinius mėnesius mažesnė už to paties laikotarpio Vyriausybės patvirtintų minimaliųjų mėnesinių algų sumą, draudžiami sumokant valstybės lėšomis trūkstamą iki atitinkamo laikotarpio Vyriausybės patvirtintų minimaliųjų mėnesinių algų sumos socialinio draudimo įmokų sumą. Ši nuostata taip pat taikoma vienam iš tėvų (įtėvių), globėjui ar rūpintojui, slaugančiam namuose visiškos negalios invalidą, pripažintą tokiu iki 2005 m. liepos 1 d. Šioje dalyje nurodyti asmenys draudžiami pensijų socialiniu draudimu valstybės lėšomis tik tuo atveju, jeigu negauna jiems patiems priklausančios socialinio draudimo pensijos, išskyrus socialinio draudimo našlių pensiją ir maitintojo netekimo pensiją, valstybinės pensijos, šalpos pensijos, socialinės pensijos arba šalpos pensijos už invalidų slaugą namuose.“
3. Pakeisti 6 straipsnio 6 dalį ir ją išdėstyti taip:
„6. Tradicinių ir kitų valstybės pripažintų religinių bendruomenių ir bendrijų dvasininkai ir vienuoliai valstybės lėšomis draudžiami pensijų socialiniu draudimu. Šioje dalyje nurodyti asmenys draudžiami valstybės lėšomis tik tuo atveju, kai jie neturi būtinojo pensijų socialinio draudimo stažo socialinio draudimo senatvės pensijai skirti, negauna socialinio draudimo pensijos ir kai jų draudžiamųjų pajamų suma per kalendorinius metus yra mažesnė už atitinkamų metų 12 Vyriausybės patvirtintų minimaliųjų mėnesinių algų sumą, sumokant valstybės lėšomis trūkstamą iki 12 Vyriausybės patvirtintų minimaliųjų mėnesinių algų sumos socialinio draudimo įmokų sumą.“

### x397b95a281d
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2020-12-23 | limit: 2005-07-01, adopted: 2020-12-23
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS VALSTYBINIO SOCIALINIO DRAUDIMO ĮSTATYMO NR. I-1336 6, 10, 11, 12, 14, 15, 16, 19, 19^1, 21, 29, 30, 32, 36, 40 IR 41 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos Konstitucinio Teismo įstatymas
Citing article, whole:
76 straipsnis. Paklausimo turinys
¶1 Paklausime turi būti nurodyta:
1) adresatas - Konstitucinis Teismas;
2) paklausėjo pavadinimas ir adresas;
3) Konstitucijos ir šio įstatymo normos, nustatančios teisę kreiptis su paklausimu į Konstitucinį Teismą;
4) veiksmai, kurių atitikimą Konstitucijai siūloma patikrinti, jų įvykdymo aplinkybės; kreipiantis dėl tarptautinės sutarties - tikslus jos pavadinimas, numeris, pasirašymo data ir kiti būtini duomenys, paskelbimo šaltinis (jeigu buvo skelbta);
5) suformuluotas prašymas Konstituciniam Teismui;
6) pridedamų dokumentų sąrašas.
¶2 Seimo paklausimas gali būti išdėstytas nutarime. Kitais atvejais prie paklausimo turi būti pridėtas Seimo nutarimas dėl paklausimo patvirtinimo.
¶3 Paklausimą pasirašo Seimo Pirmininkas arba pavaduotojas, einantis jo pareigas; Respublikos Prezidentas.
¶4 Prie paklausimo turi būti pridėta:
1) tarptautinės sutarties viso teksto nuorašas;
2) atitinkami įrodymai, pareigūnų sprendimų nuorašai;
3) dokumentų ir kitos medžiagos, surašytų ne lietuvių kalba, įstatymų nustatyta tvarka patvirtinti vertimai į lietuvių kalbą.
¶5 Prie paklausimo gali būti pridėtas siūlomų iškviesti į Konstitucinio Teismo posėdį liudytojų ir ekspertų sąrašas, specialistų išvados, dokumentas apie atstovų įgaliojimus ir jų teisę kalbėti Konstituciniame Teisme pareiškėjo vardu, taip pat kiti dokumentai ir medžiaga. Prie kiekvieno liudytojo pavardės nurodoma, kokias aplinkybes jis gali patvirtinti.
>>> ¶6 Paklausimas ir būtini jo priedai pateikiami Konstituciniam Teismui su nuorašais po 9 egzempliorius. Konstitucinio Teismo pirmininkas prireikus gali pareikalauti ir kitų priedų nuorašų – iki 9 egzempliorių. Tais atvejais, kai paklausimas ir būtini jo priedai pateikiami per E. pristatymo sistemą, kitomis elektroninių ryšių priemonėmis elektronine forma, reikalavimas pateikti 9 egzempliorius netaikomas. Paklausimai ir jų priedai Konstituciniam Teismui pateikiami šio įstatymo 41^1 straipsnyje nustatyta tvarka.

### 1171d1ef866e
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos Konstitucinio Teismo įstatymas

---

## Lietuvos Respublikos valstybinės kalbos įstatymas
Citing article, whole:
26 straipsnis.
>>> ¶1 Įsigaliojus šiam įstatymui, pripažįstami netekusiais galios:
¶2 1989 m. sausio 25 d. Lietuvos TSR Aukščiausiosios Tarybos Prezidiumo įsakas „Dėl Lietuvos TSR valstybinės kalbos vartojimo“ (Žin., 1989, Nr. 4-11);
¶3 1989 m. vasario 20 d. Lietuvos TSR Ministrų Tarybos nutarimas „Dėl priemonių Lietuvos TSR valstybinės kalbos vartojimui užtikrinti“ (Žin., 1989, Nr. 7-51).

### a6b12381ad8b
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Aukščiausiosios Tarybos Prezidiumas“, kuri paskutinį teisės aktą registre priėmė 1992-11-18
Register: „Lietuvos Respublikos Aukščiausiosios Tarybos Prezidiumas“ adopted 455 acts, the first 1980-09-24, the last 1992-11-18.
Adopted / register number of the citing law: Lietuvos Respublikos valstybinės kalbos įstatymas

---

## Lietuvos Respublikos vertybinių popierių įstatymas
Citing article, long: the part in question whole, the rest shortened:
32 straipsnis. Privalomas akcijų pardavimas ir pirkimas
1. Nuosavybės vertybinių popierių emitento akcininkas, veikdamas savarankiškai ar kartu su kitais sutartinai veikiančiais asmenimis, įsigijęs akcijų, sudarančių ne mažiau […]
2. Akcininko, veikiančio savarankiškai ar kartu su kitais sutartinai veikiančiais asmenimis, balsai skaičiuojami pagal šio įstatymo 16 straipsnio nuostatas. Jeigu emitent […]
1) sutartinai veikiantys asmenys solidariai atsako už prievolės įsigyti akcijas įvykdymą;
2) kiekvieno iš sutartinai veikiančių asmenų įsigyjamų akcijų kiekis yra proporcingas jo turimų emitento balsų kiekiui, buvusiam šio straipsnio 6 dalyje nustatyto praneši […]
3. Privalomas akcijų pardavimas ir pirkimas gali būti inicijuotas per 3 mėnesius nuo privalomo oficialaus siūlymo ar savanoriško oficialaus siūlymo įsigyti visas likusias […]
4. Siūloma akcijų kaina turi būti teisinga ir nustatoma vadovaujantis šiais principais:
1) jeigu akcininkas, veikdamas savarankiškai ar kartu su kitais sutartinai veikiančiais asmenimis, pateikęs privalomą oficialų siūlymą, įsigijo akcijų, suteikiančių ne ma […]
2) jeigu akcininkas, veikdamas savarankiškai ar kartu su kitais sutartinai veikiančiais asmenimis, pateikęs savanorišką oficialų siūlymą įsigyti visas likusias balsavimo  […]
3) kitais atvejais akcijų kaina nustatoma akcijas superkančio asmens pasirinktu būdu, užtikrinančiu teisingą superkamų akcijų kainą.
5. Nustatant kainą pagal šio straipsnio 4 dalies 2 ir 3 punktus, kaina, už kurią siūloma supirkti akcijas, turi būti pagrįsta ir iš anksto suderinta su priežiūros institu […]
6. Akcininkas, veikiantis savarankiškai ar kartu su kitais sutartinai veikiančiais asmenimis, siekdamas išpirkti visas emitento akcijas, privalo pateikti emitentui praneš […]
1) duomenys apie akcijas išperkantį akcininką, veikiantį savarankiškai ar kartu su kitais sutartinai veikiančiais asmenimis (fizinio asmens vardas, pavardė, gyvenamoji vi […]
2) akcijas išperkančio akcininko, veikiančio savarankiškai ar kartu su kitais sutartinai veikiančiais asmenimis, turimų akcijų kiekis pagal klases ir jų suteikiami balsai […]
3) akcijas išperkančio akcininko, veikiančio savarankiškai ar kartu su kitais sutartinai veikiančiais asmenimis, reikalavimas, kad kiti akcininkai parduotų visas jiems pr […]
4) už akcijas siūloma kaina ir jos nustatymo būdas;
5) akcijų išpirkimo tvarka.
7. Prie šio straipsnio 6 dalyje nurodyto pranešimo emitentui pridedami dokumentai, kuriais pagrindžiamas akcijų kainos nustatymas:
1) šio straipsnio 4 dalies 1 ir 2 punktuose nurodytais atvejais – cirkuliaras ir oficialaus siūlymo įgyvendinimo ataskaita;
2) šio straipsnio 4 dalies 3 punkte nurodytu atveju – kiti dokumentai, kuriais pagrindžiama nustatyta akcijų kaina pagal pasirinktą jos nustatymo būdą.
8. Gavęs akcijas išperkančio akcininko, veikiančio savarankiškai ar kartu su kitais sutartinai veikiančiais asmenimis, pranešimą, emitentas privalo ne vėliau kaip per 5 dienas kiekvienam akcininkui, priežiūros institucijai ir reguliuojamos rinkos operatoriui registruotu laišku išsiųsti pranešimą apie akcijų išpirkimą ir apie tai paskelbti emitento įstatuose nurodytame šaltinyje. Pranešime apie akcijų išpirkimą nurodoma:
1) emitento pavadinimas, juridinio asmens buveinė (adresas), kodas;
2) informacija, pateikta pranešime emitentui pagal šio straipsnio 6 dalį;
3) informacija, kuriame šaltinyje emitentas paskelbė apie privalomą akcijų išpirkimą (ši informacija nurodoma tik registruotu laišku siunčiamuose pranešimuose);
>>> 4) šio straipsnio [[9 dalyje]] nustatytas terminas, per kurį akcijos turi būti parduotos arba užginčyta siūloma akcijų kaina;
5) informacija apie tai, kad emitento buveinėje kiekvienas akcininkas gali susipažinti su akcijų kainos nustatymo pagrindimo dokumentais, pateiktais pagal šio straipsnio 7 dalį.
>>> 9. Per 90 dienų nuo šio straipsnio 8 dalyje reikalaujamo paskelbimo emitento įstatuose nurodytame šaltinyje dienos visi akcininkai turi parduoti savo akcijas pranešime apie akcijų išpirkimą nurodytam akcininkui, veikiančiam savarankiškai ar kartu su kitais sutartinai veikiančiais asmenimis, arba užginčyti šiame pranešime nurodytą už akcijas siūlomą kainą šio straipsnio [[13 dalyje]] nustatyta tvarka.
10. Jeigu akcininkas per šiame straipsnyje nustatytą terminą akcijų nepardavė, laikoma, kad paskutinę šio straipsnio 9 dalyje nustatyto termino dieną akcijas išperkantis  […]
11. Jeigu akcijas išperkantis akcininkas paskutinę šio straipsnio 9 dalyje nustatyto termino dieną nesumoka už akcijas pasiūlytos kainos, laikoma, kad akcininko teisė pri […]
12. Už perkamas akcijas atsiskaitoma tik pinigais.
13. Kiekvienas akcininkas per šio straipsnio 9 dalyje nustatytą terminą turi teisę kreiptis į apygardos teismą pagal bendrovės, dėl kurios akcijų teikiamas oficialus siūl […]
14. Nuosavybės vertybinių popierių emitento akcininkas turi teisę reikalauti, kad akcininkas, kuris, veikdamas savarankiškai ar kartu su kitais sutartinai veikiančiais as […]
15. Tais atvejais, kai kuris nors akcininkas reikalauja, kad akcininkas, kuris, veikdamas savarankiškai ar kartu su kitais sutartinai veikiančiais asmenimis, įsigijo akci […]
16. Jeigu akcininkas per šio straipsnio 9 dalyje nustatytą terminą neįvykdo prievolės privalomai nupirkti akcijas ir neužginčija akcijų kainos, jis privalo sumokėti 10 pr […]

### a04cb8c89dd1
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 32 str. 8 d. 4 p. siunčia į 32 str. 9 d., o 32 str. 9 d. ( vertybinių popierių įstatymas) siunčia atgal į 32 str. 8 d.
Reference: „9 dalyje“ at 32 str. 8 d. 4 p.
The other provision (32 str. 9 d.): Per 90 dienų nuo šio straipsnio 8 dalyje reikalaujamo paskelbimo emitento įstatuose nurodytame šaltinyje dienos visi akcininkai turi parduoti savo akcijas pranešime apie akcijų išpirkimą nurodytam akcininkui, veikiančiam savarankiškai ar kartu su kitais sutartinai veikiančiais asmenimis, arba užginčyti šiame pranešime nurodytą už akcijas siūlomą kainą šio straipsnio 13 dalyje nustatyta tvarka.
Adopted / register number of the citing law: Lietuvos Respublikos vertybinių popierių įstatymas

### 5d1275643e18
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 32 str. 9 d. siunčia į 32 str. 13 d., o 32 str. 13 d. ( vertybinių popierių įstatymas) siunčia atgal į 32 str. 9 d.
Reference: „13 dalyje“ at 32 str. 9 d.
The other provision (32 str. 13 d.): Kiekvienas akcininkas per šio straipsnio 9 dalyje nustatytą terminą turi teisę kreiptis į apygardos teismą pagal bendrovės, dėl kurios akcijų teikiamas oficialus siūlymas, buveinę, kad būtų nustatyta teisinga akcijų kaina.
Adopted / register number of the citing law: Lietuvos Respublikos vertybinių popierių įstatymas

---

## Lietuvos Respublikos 2006 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas
Citing article, whole:
11 straipsnis. Savivaldybių skolinimosi limitai
1. Nustatyti šiuos savivaldybės skolinimosi limitus:
1) savivaldybės skola negali viršyti 35 procentų (Vilniaus miesto savivaldybės – 50 procentų, Kauno miesto savivaldybės – 50 procentų) patvirtintų tų metų savivaldybės biudžeto pajamų (neįskaitant iš valstybės biudžeto savivaldybei skiriamų specialių tikslinių dotacijų);
2) metinio savivaldybės grynojo skolinimosi suma negali viršyti 20 procentų, iš jų metinio trumpalaikio skolinimosi suma – 10 procentų patvirtintų tų metų savivaldybės biudžeto pajamų (neįskaitant iš valstybės biudžeto savivaldybei skiriamų specialių tikslinių dotacijų);
3) grąžintina tais kalendoriniais metais savivaldybės paskolų ir palūkanų bei su paskolų ėmimu susijusių įmokų suma negali viršyti 20 procentų patvirtintų tų metų savivaldybės biudžeto pajamų (neįskaitant iš valstybės biudžeto savivaldybei skiriamų specialių tikslinių dotacijų);
4) savivaldybės garantijų limitas negali viršyti 5 procentų patvirtintų tų metų savivaldybės biudžeto pajamų (neįskaitant iš valstybės biudžeto savivaldybei skiriamų specialių tikslinių dotacijų).
2. Savivaldybėms (išskyrus Vilniaus ir Kauno miestų savivaldybes), vykdančioms projektus, finansuojamus iš Europos Sąjungos ir kitos tarptautinės finansinės paramos lėšų, šiems projektams vykdyti nustatomas papildomas 10 procentų skolos limitas, iš jų 2 procentų limitas – avansiniam šių projektų finansavimui.
3. Savivaldybėms, kurių investicijų projektai įtraukti į Valstybės investicijų 2006–2008 metų programą, Vyriausybės sprendimu gali būti nustatyti didesni skolinimosi limitai, išskyrus tas savivaldybes, kurios nemažina kreditorių įsiskolinimo.
>>> 4. Į skolinimosi limitus neįskaitomos iš valstybės biudžeto suteiktos trumpalaikės paskolos (įskaitant ir trumpalaikes beprocentes paskolas, suteiktas iki 2004 m. balandžio 1 d.) laikinam pajamų trūkumui padengti.

### x24db054d076
Tool says: a time limit has passed.
Details: terminas 2004-04-01 ankstesnis už priėmimo datą 2005-12-08 | limit: 2004-04-01, adopted: 2005-12-08
Adopted / register number of the citing law: Lietuvos Respublikos 2006 metų valstybės biudžeto ir savivaldybių biudžetų finansinių rodiklių patvirtinimo įstatymas

---

## Lietuvos Respublikos aplinkos apsaugos įstatymas
Citing article, whole:


### 0cd0084eb3c1
Tool says: a number is skipped.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos aplinkos apsaugos įstatymas

---

## Dėl Marijampolės valstybinės pieno konservų įmonės nominalaus kapitalo padidinimo
Citing article, whole:
>>> adidinti Marijampolės valstybinės pieno konservų įmonės nominalų valstybinį kapitalą nesumokėtų iki 1994 m. liepos 1 d. valstybei mokesčių ir delspinigių suma, taip pat kitų pelno rezervų 6,7 mln.

### x490fd7aa54c
Tool says: a time limit has passed.
Details: terminas 1994-07-01 ankstesnis už priėmimo datą 1994-07-21 | limit: 1994-07-01, adopted: 1994-07-21
Adopted / register number of the citing law: Dėl Marijampolės valstybinės pieno konservų įmonės nominalaus kapitalo padidinimo

---

## LIETUVOS RESPUBLIKOS ATSINAUJINANČIŲ IŠTEKLIŲ ENERGETIKOS ĮSTATYMO NR. XI-1375 1, 2, 5, 11, 13, 14, 20^1, 20^2, 22, 22^1, 26, 49, 64 STRAIPSNIŲ PAKEITIMO IR ĮST
Citing article, whole:
16 straipsnis. Įstatymo įsigaliojimas, įgyvendinimas ir taikymas
1. Šis įstatymas, išskyrus šio straipsnio 2 ir 12 dalis, įsigalioja 2024 m. sausio 1 d.
2. Lietuvos Respublikos Vyriausybė, energetikos ministras ir Valstybinė energetikos reguliavimo taryba iki 2023 m. gruodžio 31 d. priima šio įstatymo įgyvendinamuosius teisės aktus dėl šio įstatymo 5, 7, 8, 9, 10, 11 ir 12 straipsnių nuostatų įgyvendinimo.
3. Gamintojai, nurodyti šio įstatymo 5 straipsnio 3 dalyje, kurioje išdėstyta Lietuvos Respublikos atsinaujinančių išteklių energetikos įstatymo 13 straipsnio 10^1 dalis, turi teisę per 3 mėnesius nuo šio įstatymo įsigaliojimo dienos tinklų operatoriui pateikti prašymą dėl prievolių įvykdymo užtikrinimo grąžinimo. Gavęs prašymą tinklų operatorius teisės aktų nustatyta tvarka atsisako savo teisių pagal gamintojo prievolių įvykdymo užtikrinimą ir grąžina jį šiam gamintojui ar jo prievolių įvykdymo užtikrinimą išdavusiam asmeniui, o šalių teisės ir pareigos pagal ketinimų protokolą pasibaigia. Šių gamintojų įrengtoji galia paskirstoma likusiems gamintojams, nurodytiems šio įstatymo 5 straipsnio 3 dalyje, kurioje išdėstyta Atsinaujinančių išteklių energetikos įstatymo 13 straipsnio 10^1 dalis. Gamintojai, siekiantys toliau plėtoti elektros energijos gamybos pajėgumus, turi teisę teikti prašymą Valstybinei energetikos reguliavimo tarybai dėl leidimo plėtoti saulės šviesos energijos gamybos pajėgumus pratęsimo. Leidimas plėtoti saulės šviesos energijos gamybos pajėgumus pratęsiamas laikotarpiui nuo leidimo plėtoti išdavimo iki šio įstatymo įsigaliojimo. Šiuo atveju gamintojas turi kreiptis į tinklų operatorių Elektros įrenginių prijungimo prie elektros tinklų ketinimų protokole nurodyto elektrinių pastatymo termino pakoregavimo bei pratęsti prievolių įvykdymo užtikrinimo galiojimo terminą. Tokiu atveju techninis projektas planuojamai statyti elektrinei turi būti pateiktas derinti per 9 mėnesius nuo šio įstatymo įsigaliojimo dienos.
4. Šio įstatymo 8 straipsnio 4 dalyje išdėstytos Atsinaujinančių išteklių energetikos įstatymo 20^1 straipsnio 8^1 ir 8^2 dalių nuostatos taikomos asmenims, planuojantiems vykdyti veiklą Atsinaujinančių išteklių energetikos įstatymo 20^1 straipsnio 8 dalyje nustatytomis sąlygomis, elektros įrenginių prijungimo prie elektros tinklų ketinimų protokolą (toliau – ketinimų protokolas) pasirašiusiems po šio įstatymo įsigaliojimo.
5. Šio įstatymo 10 straipsnyje išdėstyto Atsinaujinančių išteklių energetikos įstatymo 20^4 straipsnio nuostatos dėl grynojo atsiskaitymo taikomos buitiniams gaminantiems vartotojams, kurie nuosavybės teise ar kitais teisėtais pagrindais valdo vėjo elektrinę arba jos dalį, ir nebuitiniams gaminantiems vartotojams, išskyrus pelno nesiekiančius juridinius asmenis ir centralizuotai valdomo valstybės turto valdytoją, kurie nuosavybės teise ar kitais teisėtais pagrindais valdo atsinaujinančius energijos išteklius naudojančią elektrinę arba jos dalį, kai šioms elektrinėms prijungimo prie energetikos tinklų prijungimo sąlygos arba leidimas plėtoti elektros energijos gamybos pajėgumus, kai planuojama vykdyti veiklą Atsinaujinančių išteklių energetikos įstatymo 20^1 straipsnio 8 dalyje nustatytomis sąlygomis, išduoti įsigaliojus šio įstatymo 9 straipsniui.
6. Šio įstatymo 10 straipsnyje išdėstyto Atsinaujinančių išteklių energetikos įstatymo 20^4 straipsnio 1 dalies 1 punkte nurodytas pirmasis apskaitos laikotarpis skaičiuojamas nuo Atsinaujinančių išteklių energetikos įstatymo 20^4 straipsnio įsigaliojimo iki 2026 m. kovo 31 d. Apskaitos laikotarpis taikomas nepaisant asmens ir elektros energijos tiekėjo sutarties dėl grynojo atsiskaitymo sudarymo datos.
7. Nebuitiniai gaminantys vartotojai, išskyrus pelno nesiekiančius juridinius asmenis ir centralizuotai valdomo valstybės turto valdytoją, nuo 2031 m. sausio 1 d. netenka teisės naudotis Atsinaujinančių išteklių energetikos įstatymo 20^1 straipsnio 2 dalyje nurodytais elektros energijos kiekio apskaitos principais. Šiems gaminantiems vartotojams taikomas grynasis atsiskaitymas.
8. Šio įstatymo 11 straipsnyje išdėstyto Atsinaujinančių išteklių energetikos įstatymo 22 straipsnio 29 dalies 1 ir 2 punktuose ir 38 dalies 2 punkte numatyti 4 ir (ar) 8 metų terminai taikomi asmenims, kurie ketinimų protokolus sudarė siekdami dalyvauti konkurse po šio įstatymo įsigaliojimo dienos.
9. Šio įstatymo 12 straipsnio 9 dalyje išdėstyto Atsinaujinančių išteklių energetikos įstatymo 22^1 straipsnio 9 dalies 1 ir 2 punktai taikomi ir ketinimų protokolams, kurie sudaryti siekiant dalyvauti konkurse, paskelbtame iki šio įstatymo įsigaliojimo dienos.
10. Šio įstatymo 14 straipsnio 2–5 dalyse išdėstyti Atsinaujinančių išteklių energetikos įstatymo 49 straipsnio 14–17 dalių nuostatų pakeitimai netaikomi, jeigu buvo pradėtos Atsinaujinančių išteklių energetikos įstatymo 49 straipsnyje nustatytos informavimo procedūros.
>>> 11. Asmenys, kuriems prijungimo sąlygos yra išduotos iki 2022 m. liepos 8 d. ir kurie iki šio įstatymo įsigaliojimo dienos nėra gavę leidimo gaminti elektros energiją, turi teisę vieną kartą leidimo plėtoti elektros energiją galiojimo laikotarpiu, o asmenys, kurie yra gavę leidimą gaminti elektros energiją, – vieną kartą per 12 mėnesių nuo leidimo gaminti elektros energiją išdavimo dienos keisti veiklą į elektros energiją gaminančio vartotojo arba į asmens, vykdančio veiklą Atsinaujinančių išteklių energetikos įstatymo 20^1 straipsnio 8 dalyje nurodytomis sąlygomis, išlaikydami turimą elektros tinklų rezervaciją. Šiuo atveju gamintojo rezervuoti elektros tinklų pralaidumai priskiriami gaminančių vartotojų arba asmenų, vykdančių veiklą Atsinaujinančių išteklių energetikos įstatymo 20^1 straipsnio 8 dalyje nustatyta tvarka ir sąlygomis, pralaidumams, atitinkamai sumažinant gamintojams galimą rezervuoti elektros tinklų pralaidumų dalį.
12. Pirmosios instancijos teismai iki šio įstatymo įsigaliojimo dienos priimtus ieškinius (pareiškimus, prašymus) išnagrinėja pagal procesines teisės normas, galiojusias iki šio įstatymo įsigaliojimo dienos. Bylose, kuriose sprendimai pirmosios instancijos teisme priimti iki šio įstatymo įsigaliojimo dienos, apeliaciniai skundai ar atskirieji skundai dėl jų išnagrinėjami pagal procesines teisės normas, galiojusias iki šio įstatymo įsigaliojimo dienos. Bylose, kuriose sprendimai pirmosios instancijos teisme priimti po šio įstatymo įsigaliojimo dienos, apeliaciniai skundai ar atskirieji skundai dėl jų išnagrinėjami pagal šio įstatymo procesines teisės normas.
13. Šio įstatymo 15 straipsnyje išdėstyto Atsinaujinančių išteklių energetikos įstatymo 64 straipsnio 6, 7 ir 8 dalių nuostatos taikomos iki šio įstatymo įsigaliojimo dienos pradėtose bylose, jeigu laikinosios apsaugos priemonės jau buvo pritaikytos, ir po šio įstatymo įsigaliojimo dienos pradėtose bylose.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
Respublikos Prezidentas Gitanas Nausėda

### x408fce1be6c
Tool says: a time limit has passed.
Details: terminas 2022-07-08 ankstesnis už priėmimo datą 2023-12-19 | limit: 2022-07-08, adopted: 2023-12-19
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS ATSINAUJINANČIŲ IŠTEKLIŲ ENERGETIKOS ĮSTATYMO NR. XI-1375 1, 2, 5, 11, 13, 14, 20^1, 20^2, 22, 22^1, 26, 49, 64 STRAIPSNIŲ PAKEITIMO IR ĮSTATYMO PAPILDYMO 14^1 IR 20^4 STRAIPSNIAI

---

## Lietuvos Respublikos finansų rinkos priežiūros sistemos pertvarkos įstatymas
Citing article, whole:
9 straipsnis. Pasiūlymai Finansų ministerijai, Draudimo priežiūros komisijai, Vertybinių popierių komisijai ir Lietuvos bankui
>>> 1. Draudimo priežiūros komisija ir Vertybinių popierių komisija iki 2011 m. gruodžio 31 d. priima sprendimus ir atlieka veiksmus, reikalingus šiam įstatymui įgyvendinti.
2. Lietuvos bankas ir Finansų ministerija priima sprendimus ir atlieka veiksmus, reikalingus šiam įstatymui įgyvendinti.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTĖ DALIA GRYBAUSKAITĖ
_________________

### 122812effa2e
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos draudimo priežiūros komisija“, kuri paskutinį teisės aktą registre priėmė 2011-12-28
Register: „Lietuvos Respublikos draudimo priežiūros komisija“ adopted 559 acts, the first 2004-01-08, the last 2011-12-28.
Adopted / register number of the citing law: Lietuvos Respublikos finansų rinkos priežiūros sistemos pertvarkos įstatymas

### 339a17eef4e3
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos vertybinių popierių komisija“, kuri paskutinį teisės aktą registre priėmė 2011-12-22
Register: „Lietuvos Respublikos vertybinių popierių komisija“ adopted 392 acts, the first 1996-11-04, the last 2011-12-22.
Adopted / register number of the citing law: Lietuvos Respublikos finansų rinkos priežiūros sistemos pertvarkos įstatymas

---

## LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMAS
Citing article, long: the part in question whole, the rest shortened:
44 straipsnis. Parama darbo vietoms steigti ar pritaikyti
1. Darbo vietoms steigti ar pritaikyti teikiama ši parama:
1) darbo vietų pritaikymo subsidijavimas;
2) vietinių užimtumo iniciatyvų projektų įgyvendinimas;
3) parama verslui kurti.
2. Šio straipsnio 1 dalies 1 punkte nurodyta parama teikiama Lietuvos Respublikos Vyriausybės ar jos įgaliotos institucijos nustatyta tvarka Užimtumo tarnybos atrinktiems […]
1) techninės pagalbos priemonėms, reikalingoms darbo vietai pritaikyti asmenims su negalia, ar darbo procese naudojamiems specialiems įrenginiams (mašinoms, aparatams, pr […]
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
8) turi paskirtą baudą už šio įstatymo 56, 56^1,^ 57, 58 ar 59^1 straipsnyje nurodytą pažeidimą, taip pat jeigu subsidijos gavėjo vadovui ar kitam atsakingam asmeniui pag […]
9. Subsidijos gavėjas privalo:
>>> 1) apmokėti ne mažiau kaip 35 procentus kiekvienos darbo vietos steigimo ar pritaikymo išlaidų, išskyrus atvejus, kai įdarbinami asmenys su negalia (už kiekvieną darbuotoją su negalia, kuriam nustatytas sunkaus neįgalumo lygis (iki 2023 m. gruodžio 31 d. – sunkus neįgalumo lygis) ar 25 procentų neviršijantis dalyvumo lygis (iki 2023 m. gruodžio 31 d. – 0–25 procentų darbingumo lygis), – 20 procentų; už darbuotoją su negalia, kuriam nustatytas vidutinio neįgalumo lygis (iki 2023 m. gruodžio 31 d. – vidutinis neįgalumo lygis) ar 30–40 procentų dalyvumo lygis (iki 2023 m. gruodžio 31 d. – 30–40 procentų darbingumo lygis), – 30 procentų), ir įsteigtą ar pritaikytą darbo vietą išlaikyti ne mažiau kaip 36 mėnesius nuo Užimtumo tarnybos siųstų asmenų įdarbinimo. Darbdavys savo sprendimu gali nustatyti didesnę, negu nurodyta šiame punkte, nuosavų lėšų dalį, skiriamą darbo vietų steigimo ar pritaikymo išlaidoms apmokėti;
2) iki vienos iš paramos darbo vietoms steigti priemonių įgyvendinimo ir finansavimo sutarties pasirašymo dienos Užimtumo tarnybai pateikti šios sutarties įvykdymo užtikr […]
3) valstybės ir nuosavoms lėšoms atsidaryti specialią sąskaitą Lietuvos Respublikoje ar kitoje Europos Sąjungos valstybėje narėje veikiančioje kredito, mokėjimo ir (ar) e […]
4) darbo vietą įsteigti ar pritaikyti ir Lietuvos Respublikos Vyriausybės ar jos įgaliotos institucijos nustatyta tvarka visiškai atsiskaityti su Užimtumo tarnyba už sute […]
5) savo lėšomis apdrausti ilgalaikį materialųjį turtą, kuriam įsigyti steigiant darbo vietą ar ją pritaikant buvo naudota subsidija, maksimaliu turto atkuriamosios vertės […]
10. Subsidijos gavėjas 36 mėnesių laikotarpį nuo darbo vietos įsteigimo ar pritaikymo dienos ir šio straipsnio 7 dalies 4 punkte nurodytais atvejais pratęstą įsteigtos da […]
1) parduoti, įkeisti, išnuomoti, dovanoti ar kitaip perleisti arba kitaip suvaržyti teises į turtą, įgytą už subsidiją darbo vietai steigti ar pritaikyti;
2) išvežti už Lietuvos Respublikos teritorijos ribų ilgalaikį materialųjį turtą, kurį įsigijo steigdamas ar pritaikydamas darbo vietas;
3) keisti įdarbinto asmens darbo vietą ar darbo funkcijas, nustatyti ne visą darbo laiką arba ne visą darbo savaitę, kaip nurodyta Lietuvos Respublikos darbo kodekse, jei […]
11. Darbo vietai steigti ar pritaikyti ir asmeniui įdarbinti vienu metu gali būti taikomas tik vienas iš šio straipsnio 1 dalyje nurodytų paramos būdų. Darbdavys negali į […]
12. Jeigu Užimtumo tarnyba nustato, kad subsidijos gavėjas pažeidė šio straipsnio 8, 9 ar 10 dalies nuostatas, jis dėl paramos gavimo iš naujo gali kreiptis ne anksčiau k […]
13. Sprendimus dėl subsidijų grąžinimo priima Užimtumo tarnyba.

### x1a44282f0b2
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2016-06-21 | limit: 2005-07-01, adopted: 2016-06-21
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMAS

### xf778b33deee
Tool says: a time limit has passed.
Details: terminas 2005-07-01 ankstesnis už priėmimo datą 2016-06-21 | limit: 2005-07-01, adopted: 2016-06-21
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS UŽIMTUMO ĮSTATYMAS

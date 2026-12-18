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

## Lietuvos Respublikos įstatymas dėl amnestijos akto
Citing article, whole:
1 straipsnis. Atleidimas nuo neatliktos laisvės atėmimo bausmės dalies
1. Nuo neatliktos laisvės atėmimo bausmės dalies atleidžiami:
1) asmenys, nuteisti iki 2 metų imtinai už nesunkius nusikaltimus;
>>> 2) asmenys, nuo 1993 m. rugpjūčio 1 d. iki 1995 m. gegužės 1 d. imtinai padarę veikas, numatytas iki 1995 m. sausio 1 d. galiojusiame Baudžiamojo kodekso [[87 straipsnyje]] (dabar Baudžiamojo kodekso [[329 straipsnis]]) už operacijų Rusijos valiuta taisyklių pažeidimą;
3) moterys, vyresni kaip 65 metų vyrai, I ir II grupių invalidai, taip pat nepilnamečiai, nuteisti iki 5 metų imtinai.
2. Nepilnamečiais pagal šį įstatymą laikomi asmenys, padarę nusikaltimą būdami nepilnamečiais, o vyresniais kaip 65 metų vyrais – asmenys, kuriems 65 metai sukako iki šio įstatymo įsigaliojimo dienos.

### 7056697ad775
Tool says: the reference is older than the law that has this title today.
Details: „329 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „329 straipsnis“ at 1 str. 1 d. 2 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

### 44490e798ef6
Tool says: the reference is older than the law that has this title today.
Details: „87 straipsnyje“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „87 straipsnyje“ at 1 str. 1 d. 2 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos įstatymas dėl amnestijos akto

---

## Lietuvos Respublikos akcinių bendrovių įstatymas
Citing article, whole:
50 straipsnis.
1. Akcinės bendrovės ir uždarosios akcinės bendrovės turi pataisyti savo įstatus pagal šį įstatymą ir įregistruoti juos per 9 mėnesius nuo šio įstatymo įsigaliojimo Įmonių rejestro įstatymo nustatyta tvarka. Per šį laiką neperregistravusios įstatų bendrovės likviduojamos Lietuvos Respublikos Vyriausybės nustatyta tvarka.
2. Akcinės bendrovės ir uždarosios akcinės bendrovės, kurių įstatinis kapitalas mažesnis už šio įstatymo nustatytą minimalų dydį, per 2 metus nuo įstatymo paskelbimo turi atitinkamai padidinti bendrovės įstatinį kapitalą. Bendrovės, neįvykdžiusios šio reikalavimo, turi būti reorganizuotos arba likviduotos Lietuvos Respublikos įstatymų nustatyta tvarka.
3. Valstybinės ir valstybinės akcinės įmonės, išskyrus valstybines įmones, kurių Lietuvos Respublikos Vyriausybė nenumato iki 2000 metų nei akcionuoti, nei privatizuoti, taip pat individualios (personalinės) įmonės, kurioms suteiktos juridinio asmens teisės, turi būti reorganizuotos į bendroves Lietuvos Respublikos Vyriausybės nustatyta tvarka ir per 9 mėnesius nuo šio įstatymo įsigaliojimo įregistruotos Lietuvos Respublikos įmonių rejestre. Nurodytas laikas įmonėms, tęsiančioms privatizavimą pagal Valstybinio turto pirminio privatizavimo įstatymą, skaičiuojamas nuo jų privatizavimo termino pabaigos. Lietuvos Respublikos Vyriausybė turi parengti ir iki 1994 m. lapkričio 1 d. pateikti Seimui tvirtinti tokių įmonių sąrašą (nurodydama įstatinį kapitalą) ir Lietuvos Respublikos valstybės ir savivaldybių įmonių įstatymo projektą.
4. Lietuvos Respublikoje įregistruoto komercinio (akcinio) banko akcijų bendra vertė kitose bendrovėse, išskyrus komercinius (akcinius) bankus ir tiesiogiai bankus aptarnaujančias bendroves, negali būti didesnė kaip 10 procentų banko pagrindinio kapitalo, įregistruoto Lietuvos banke.
5. Lietuvos Respublikos akcinių bendrovių įstatymą (Žin., 1990, Nr. 24-594; 1993, Nr. 52-996, Nr. 62-1169) pripažinti netekusiu galios.
6. Neteko galios 1994-12-31.
>>> 6. Lietuvos Respublikos valstybinių įmonių įstatymas (Žin., 1990, Nr. 30-709; 1991, Nr. 4-107; 1992, Nr. 30-914; 1993, Nr. 31-710, Nr. 32-730, Nr. 49-963, Nr. 52-995, Nr. 62-1169) galioja tik valstybinėms įmonėms, kurios įrašytos šio straipsnio trečiojoje dalyje nustatytame įmonių sąraše.
Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
RESPUBLIKOS PREZIDENTAS ALGIRDAS BRAZAUSKAS
Pakeitimai:
1.
Lietuvos Respublikos Seimas, Įstatymas
Dėl Lietuvos Respublikos akcinių bendrovių įstatymo pakeitimo
2.
Lietuvos Respublikos Seimas, Įstatymas
Dėl Lietuvos Respublikos akcinių bendrovių įstatymo papildymo
3.
Lietuvos Respublikos Seimas, Įstatymas
Dėl Lietuvos Respublikos akcinių bendrovių įstatymo 50 straipsnio pakeitimo ir papildymo
4.
Lietuvos Respublikos Seimas, Įstatymas
Dėl Lietuvos Respublikos akcinių bendrovių įstatymo pakeitimo ir papildymo
5.
Lietuvos Respublikos Seimas, Įstatymas
Dėl Lietuvos Respublikos akcinių bendrovių įstatymo 45 straipsnio laikino papildymo
6.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos akcinių bendrovių įstatymo 20, 45 straipsnių pakeitimo ir papildymo laikinasis įstatymas
7.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos akcinių bendrovių įstatymo 20 ir 27 straipsnių pakeitimo ir papildymo įstatymas
8.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos akcinių bendrovių įstatymo 43 straipsnio papildymo įstatymas
9.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos akcinių bendrovių įstatymo 10 ir 11 straipsnių papildymo įstatymas
10.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos akcinių bendrovių įstatymo pakeitimo ir papildymo įstatymas
11.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos akcinių bendrovių įstatymo 13 straipsnio papildymo įstatymas
12.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos akcinių bendrovių įstatymo 13 straipsnio pakeitimo įstatymas
13.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos akcinių bendrovių įstatymo 43 ir 45 straipsnių pakeitimo įstatymas
14.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos akcinių bendrovių įstatymo 24 ir 26 straipsnių papildymo įstatymas
15.
Lietuvos Respublikos Seimas, Įstatymas
Lietuvos Respublikos akcinių bendrovių įstatymo 10, 20, 37, 37(1), 43, 45 straipsnių pakeitimo ir papildymo įstatymas

### ca0f7de25c9f
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 1994-12-31: Lietuvos Respublikos valstybinių įmonių įstatymas
Register: the cited law is not in force since 1994-12-31.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos valstybinių įmonių įstatymas; būsena – negalioja; priimtas 1990-09-25; įsigaliojo 1990-09-30; nebegalioja nuo 1994-12-31 (https://e-tar.lt/portal/lt/legalAct/TAR.2FDA07C253CC). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos akcinių bendrovių įstatymas

---

## Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą
Citing article, whole:
2 straipsnis. Sumažinti neatliktąją bausmės dalį pusiau:
¶1 asmenims, lygtinai nuteistiems laisvės atėmimu, privalomai
>>> ¶2 įjungiant juos į darbą (Baudžiamojo kodekso [[25-1 straipsnis]]);
¶3 asmenims, lygtinai paleistiems iš laisvės atėmimo vietų
>>> ¶4 (Baudžiamojo kodekso [[54-2 straipsnis]]);
¶5 asmenims, nuteistiems laisvės atėmimu iki penkerių metų už
¶6 nusikaltimus, padarytus dėl neatsargumo. Jeigu tokių asmenų
¶7 neatliktoji bausmės dalis yra vieneri metai arba trumpesnė, tai
¶8 jie atleidžiami nuo neatliktosios bausmės;
¶9 vyrams, nuteistiems pataisos darbais be laisvės atėmimo
>>> ¶10 (Baudžiamojo kodekso [[29 straipsnis]]).

### cfe96cd91bdd
Tool says: the reference is older than the law that has this title today.
Details: „29 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „29 straipsnis“ at 2 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą

### 3de29f599219
Tool says: the reference is older than the law that has this title today.
Details: „54-2 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „54-2 straipsnis“ at 2 str. 1 d.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą

### 5749dd203807
Tool says: the reference is older than the law that has this title today.
Details: „25-1 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „25-1 straipsnis“ at 2 str.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos pažymint Lietuvos Respublikos Konstitucijos priėmimą

---

## Lietuvos Respublikos administracinių nusižengimų kodeksas
Citing article, whole:
95 straipsnis. Nelegalus darbas
1. Nelegalus darbas
užtraukia baudą darbdaviui – fiziniam asmeniui nuo dviejų tūkstančių iki penkių tūkstančių eurų ir darbdavio – juridinio asmens vadovui ar kitam atsakingam asmeniui – nuo vieno tūkstančio penkių šimtų iki penkių tūkstančių eurų.
2. Šio straipsnio 1 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą nuo penkių tūkstančių iki šešių tūkstančių eurų.
3. Nelegalus darbas atliekant statybos darbus
užtraukia baudą statytojui (užsakovui) – fiziniam asmeniui nuo penkių šimtų iki vieno tūkstančio vieno šimto eurų, statytojui (užsakovui) ar jo vienam įgaliotam rangovui – fiziniam asmeniui, kuris verčiasi ūkine komercine veikla, statytojo (užsakovo) ar jo vieno įgalioto rangovo – juridinio asmens vadovui – nuo vieno tūkstančio penkių šimtų iki penkių tūkstančių eurų.
4. Šio straipsnio 3 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą statytojui (užsakovui) – fiziniam asmeniui nuo vieno tūkstančio vieno šimto iki dviejų tūkstančių penkių šimtų penkiasdešimt eurų, statytojui (užsakovui) ar jo vienam įgaliotam rangovui – fiziniam asmeniui, kuris verčiasi ūkine komercine veikla, statytojo (užsakovo) ar jo vieno įgalioto rangovo – juridinio asmens vadovui – nuo penkių tūkstančių iki šešių tūkstančių eurų.
5. Nelegalus darbas atliekant statybos darbus, kai šiuos darbus atlieka trečiosios šalies pilietis,
užtraukia baudą darbdaviui – fiziniam asmeniui nuo dviejų tūkstančių iki penkių tūkstančių eurų ir darbdavio – juridinio asmens vadovui ar kitam atsakingam asmeniui – nuo vieno tūkstančio penkių šimtų iki penkių tūkstančių eurų.
6. Šio straipsnio 5 dalyje numatytas administracinis nusižengimas, padarytas pakartotinai,
užtraukia baudą nuo penkių tūkstančių iki šešių tūkstančių eurų.
>>> 7. Šiame straipsnyje trečiosios šalies pilietis suprantamas taip, kaip apibrėžiamas Lietuvos Respublikos užimtumo įstatyme.

### b72b4c1ded5c
Tool says: a term is said to be defined in a law that does not define it.
Details: Sąvoka „trečiosios šalies pilietis suprantamas taip“ apibrėžiama pagal  užimtumo įstatymas, bet tarp ten apibrėžtų sąvokų tokios nerasta
A possible definition in the cited law: ['heading', '30^1 str.']
Every line of the cited law that uses the term in a defining sentence: 1) darbdavio įsipareigojimą įdarbinti trečiosios šalies pilietį pagal darbo sutartį ne trumpesniam negu 6 mėnesių laikotarpiui ir mokėti mėnesinį darbo užmokestį, ne mažesnį negu 1,5 Valstybės duomenų agentūros paskutinio paskelbto kalendorinių metų vidutinio mėnesinio bruto darbo užmokesčio šalies ūkyje (įtraukiant ir individualių įmonių darbo užmokesčio duomenis) (toliau – paskutinis paskelbtas kalendorinių metų vidutinis mėnesinis BDU) dydžio, kai trečiosios šalies pilietis ketina dirbti aukštos profesinės kvalifikacijos reikalaujantį darbą, arba | 2) dirba trečiosios šalies pilietis, kuris neturi teisės likti Lietuvos Respublikos teritorijoje, būti ar gyventi ir (arba) dirbti Lietuvos Respublikoje ir (arba) kuris neturi suformuoto galiojančio skaidriai dirbančio asmens identifikavimo kodo, jeigu privalu jį turėti, arba skaidriai dirbančio asmens identifikavimo kode užšifruojamus duomenis, nurodytus Valstybinio socialinio draudimo įstatymo 15^1 straipsnio 8 dalyje, pagrindžiančių dokumentų (toliau – skaidriai dirbančio asmens identifikavimo kode užšifruojamus duomenis pagrindžiantys dokumentai) tais atvejais, kai skaidriai dirbančio asme […] | 2. Darbdavys nelaikomas pažeidusiu šio straipsnio 1 dalies 2 punktą, kai dirba trečiosios šalies pilietis, kuris neturi teisės likti Lietuvos Respublikos teritorijoje, būti ar gyventi ir (arba) dirbti Lietuvos Respublikoje, jeigu įdarbindamas trečiosios šalies pilietį ir visu jo darbo Lietuvos Respublikoje laikotarpiu saugo jo teisę likti Lietuvos Respublikos teritorijoje, būti ar gyventi ir (arba) dirbti Lietuvos Respublikoje patvirtinančių dokumentų kopijas ir pateikia jas Migracijos departamentui prie Lietuvos Respublikos vidaus reikalų ministerijos (toliau – Migracijos departamentas) ar ši […] | 6. Darbdavys, jeigu jis yra subrangovas, arba įmonė, atsiuntusi trečiosios šalies pilietį laikinai dirbti, (toliau – siunčiančioji užsienio įmonė), ne vėliau kaip prieš 1 darbo dieną iki trečiosios šalies piliečio darbo Lietuvos Respublikoje pradžios turi raštu informuoti rangovą arba įmonę Lietuvos Respublikoje, į kurią pagal paslaugų teikimo ar darbų atlikimo sutartį atsiųstas trečiosios šalies pilietis, (toliau – priimančioji Lietuvos įmonė) apie trečiosios šalies piliečio darbo Lietuvos Respublikoje pradžią, nurodydami šio trečiosios šalies piliečio vardą, pavardę ir darbo Lietuvos Respubl […] | 1. Nelegaliu darbu atliekant statybos darbus laikomi statybos darbai, kuriuos atlieka fiziniai asmenys, išskyrus trečiosios šalies piliečius, neturintys suformuoto galiojančio skaidriai dirbančio asmens identifikavimo kodo, kai privalu jį turėti, arba skaidriai dirbančio asmens identifikavimo kode užšifruojamus duomenis pagrindžiančių dokumentų tais atvejais, kai skaidriai dirbančio asmens identifikavimo kodas negali būti suformuojamas. | 3. Nelegaliu darbu trečiosios šalies piliečiams atliekant statybos darbus laikomi darbai, kai nustatomos šio įstatymo 56 straipsnio 1 dalies 2 punkte nurodytos aplinkybės ir, jas nustačius:
Adopted / register number of the citing law: Lietuvos Respublikos administracinių nusižengimų kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo tvarkos įstatymas. Lietuvos Respublikos administracinių nusižengimų kodeksas

---

## Dėl amnestijos
Citing article, whole:
4 straipsnis.
¶1 Sumažinti neatliktąją bausmės dalį 1/3, bet ne daugiau kaip 2 metais, asmenims, nuteistiems laisvės atėmimu iki septynerių metų įskaitytinai, ir ne daugiau kaip 1,5 metų asmenims, nuteistiems laisvės atėmimu nuo septynerių metų iki penkiolikos metų įskaitytinai.
¶2 Asmenims, atliekantiems laisvės atėmimo bausmę:
>>> 1) už piktnaudžiavimą oficialiais įgaliojimais (Baudžiamojo kodekso 74^2 straipsnis); susisiekimo kelių ir transporto priemonių sugadinimą (Baudžiamojo kodekso 85 straipsnis); tyčinį nužudymą (Baudžiamojo kodekso [[104 straipsnis]]); motinos tyčinį nužudymą savo naujagimio (Baudžiamojo kodekso [[106 straipsnis]]); tyčinį sunkų kūno sužalojimą (Baudžiamojo kodekso [[111 straipsnis]]); išžaginimą (Baudžiamojo kodekso [[118 straipsnio 1 ir 2 dalys]]); chuliganizmą (Baudžiamojo kodekso [[225 straipsnio 2 ir 3 dalys]]); neteisėtą narkotinių priemonių gaminimą, įsigijimą, gabenimą, siuntimą arba realizavimą (Baudžiamojo kodekso [[232^1 straipsnio 2, 3 ir 4 dalys]]); narkotinių priemonių grobimą (Baudžiamojo kodekso [[232^2 straipsnis]]); neteisėtą šaunamojo ginklo, šaudmenų ir sprogstamųjų medžiagų nešiojimą, laikymą, įsigijimą, gaminimą ir realizavimą (Baudžiamojo kodekso [[234 straipsnio 2 dalis]]); transporto priemones vairuojančių asmenų pažeidimą eismo saugumo ar transporto priemonių eksploatavimo taisyklių (Baudžiamojo kodekso 246 straipsnio 4 ir 5 dalys); vagystę (Baudžiamojo kodekso 271 straipsnio 2, 3 ir 4 dalys); plėšimą (Baudžiamojo kodekso 272 straipsnio 1 ir 2 dalys); tarnybos įgaliojimų viršijimą (Baudžiamojo kodekso 287 straipsnis); poveikį liudytojui, nukentėjusiajam, ekspertui, specialistui, revizoriui ar vertėjui (Baudžiamojo kodekso 297 straipsnis); kišimąsi į kvotėjo, tardytojo, prokuroro, teisėjo ar teismo antstolio veiklą (Baudžiamojo kodekso 298 straipsnio 3 dalis); kontrabandą (Baudžiamojo kodekso 312 straipsnis); neteisėtas finansines operacijas (Baudžiamojo kodekso 326 straipsnis); netikrų pinigų ar vertybinių popierių pagaminimą, laikymą arba paleidimą apyvarton (Baudžiamojo kodekso 327 straipsnis);
2) pažeidinėjantiems laisvės atėmimo režimą, –
¶3 šio straipsnio pirmojoje dalyje numatytas bausmės sumažinimas taikomas, jei taip nusprendžia amnestijos komisija.

### 134a1152aa34
Tool says: the reference is older than the law that has this title today.
Details: „104 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „104 straipsnis“ at 4 str. 2 d. 1 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### 1e83e1be4103
Tool says: the reference is older than the law that has this title today.
Details: „106 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „106 straipsnis“ at 4 str. 2 d. 1 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### 8c70fb5d192e
Tool says: the reference is older than the law that has this title today.
Details: „111 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „111 straipsnis“ at 4 str. 2 d. 1 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### 92bf07b3d38a
Tool says: the reference is older than the law that has this title today.
Details: „118 straipsnio 1 ir 2 dalys“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „118 straipsnio 1 ir 2 dalys“ at 4 str. 2 d. 1 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### 910c71d2934b
Tool says: the reference is older than the law that has this title today.
Details: „225 straipsnio 2 ir 3 dalys“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „225 straipsnio 2 ir 3 dalys“ at 4 str. 2 d. 1 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### e22eb82f80b7
Tool says: the reference is older than the law that has this title today.
Details: „232^1 straipsnio 2, 3 ir 4 dalys“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „232^1 straipsnio 2, 3 ir 4 dalys“ at 4 str. 2 d. 1 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### 21824c5bffe6
Tool says: the reference is older than the law that has this title today.
Details: „232^2 straipsnis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „232^2 straipsnis“ at 4 str. 2 d. 1 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

### 25b5c5f9a989
Tool says: the reference is older than the law that has this title today.
Details: „234 straipsnio 2 dalis“ → Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas baudžiamojo kodekso
Reference: „234 straipsnio 2 dalis“ at 4 str. 2 d. 1 p.
Register: the law that has this title today is in force since 2003-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos baudžiamojo kodekso patvirtinimo ir įsigaliojimo įstatymas. Baudžiamasis kodeksas; būsena – galioja; priimtas 2000-09-26; įsigaliojo 2000-10-25; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2B866DFF7D43). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Dėl amnestijos

---

## Lietuvos Respublikos civilinio kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Civilinis kodeksas
Citing article, whole:
51 straipsnis. Teisės aktų pripažinimas netekusiais galios
¶1 Įsigaliojus Civiliniam kodeksui, netenka galios šie teisės aktai:
1) Lietuvos Respublikos civilinis kodeksas (Žin., 1964, Nr.19-138; 1966, Nr.9-65, Nr.33-237; 1967, Nr.36-348; 1969, Nr.6-61, Nr.15-132; 1970, Nr.24-177; 1972, Nr.30-241; 1973, Nr.12-107, Nr.36-332; 1974, Nr.12-107, Nr.30-310, 311; 1975, Nr.9-72; 1976, Nr.19-167; 1977, Nr.6-69, Nr.15-182, Nr.30-396; 1980, Nr.3-33; 1983, Nr.34-363; 1985, Nr.8-73; 1986, Nr.18-184; 1987, Nr.36-429; 1990, Nr.20-511, Nr.35-838; 1991, Nr.5-134, Nr.23-603, Nr.33-891; 1992, Nr.29-840, Nr.32-977, 979; 1994, Nr.8-120, Nr.44-805, Nr.91-1765; 1995, Nr.3-39, Nr.7-141, Nr.55-1357, Nr.59-1467, Nr.61-1535, Nr.103-2300; 1996, Nr.73-1745, Nr.93-2185, Nr.105-2394; 1997, Nr.17-363, 364, Nr.65-1535, Nr.67-1657, Nr.99-2502, Nr.104-2620, Nr.118-3043; 1998, Nr.9-200, Nr.16-378, Nr.20-503, Nr.29-763, Nr.57-1582, Nr.59-1651, Nr.115-3233; 1999, Nr.36-1064; 2000, Nr.54-1556);
2) Lietuvos Respublikos santuokos ir šeimos kodeksas (Žin., 1969, Nr.21-186; 1973, Nr.31-275; 1976, Nr.6-55, Nr.28-248; 1980, Nr.33-473; 1983, Nr.30-322; 1984, Nr.6-68; 1985, Nr.8-73; 1989, Nr.19-213; 1991, Nr.13-333; 1993, Nr.16-403, Nr.56-1077; 1994, Nr.89-1715; 1995, Nr.55-1359; 1997, Nr.19-409, Nr.99-2507; 1999, Nr.33-944; 2000, Nr.1-1, Nr.58-1713);
>>> 3) Lietuvos Respublikos žemės nuomos įstatymas (Žin., 1994, Nr.3-41; 1998, Nr.32-855, Nr.47-1293; 1999, Nr.64-2074);
4) Lietuvos Respublikos vaiko globos įstatymas (Žin., 1998, Nr.35-933; 2000, Nr.58-1702).
¶2 Skelbiu šį Lietuvos Respublikos Seimo priimtą įstatymą.
¶3 RESPUBLIKOS PREZIDENTAS VALDAS ADAMKUS
¶4 PATVIRTINTAS
¶5 2000 m. liepos 18 d.
¶6 įstatymu Nr. VIII-1864
¶7 LIETUVOS RESPUBLIKOS
¶8 CIVILINIS KODEKSAS
¶9 PIRMOJI KNYGA
¶10 BENDROSIOS NUOSTATOS
¶11 I DALIS
¶12 CIVILINIAI ĮSTATYMAI IR JŲ TAIKYMAS
¶13 I SKYRIUS
¶14 CIVILINIAI ĮSTATYMAI IR JŲ REGLAMENTUOJAMI SANTYKIAI

### 365c6e721781
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2001-07-01: Lietuvos Respublikos žemės nuomos įstatymas
Register: the cited law is not in force since 2001-07-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos žemės nuomos įstatymas; būsena – negalioja; priimtas 1993-12-23; įsigaliojo 1994-01-12; nebegalioja nuo 2001-07-01 (https://e-tar.lt/portal/lt/legalAct/TAR.19039F7CAEEC). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos civilinio kodekso patvirtinimo, įsigaliojimo ir įgyvendinimo įstatymas. Civilinis kodeksas

---

## Lietuvos Respublikos bankų įstatymas
Citing article, whole:
96 straipsnis. Įstatymo taikymas veikiantiems bankams ir užsienio bankų padaliniams
1. Jei šis Įstatymas nustato griežtesnius ar papildomus reikalavimus veikiantiems bankams ar užsienio bankų padaliniams, negu nustatė teisės aktai iki šio Įstatymo įsigaliojimo, ir remiantis šiais reikalavimais reikia pertvarkyti banko ar užsienio banko padalinio veiklą, šie reikalavimai privalo būti įvykdyti ne vėliau kaip per vienus metus nuo šio Įstatymo įsigaliojimo dienos. Kol banko veikla nėra pertvarkyta pagal visus šio Įstatymo reikalavimus, bankas neturi teisės šio Įstatymo nustatyta tvarka kitoje Europos Sąjungos valstybėje narėje steigti filialo ar teikti finansinių paslaugų neįsteigęs filialo.
>>> 2. Šio Įstatymo normos, reglamentuojančios bankų reorganizavimą, pertvarkymą, likvidavimą, bankrotą, taikomos procedūroms, pradėtoms įsigaliojus šiam Įstatymui. Iki šio Įstatymo įsigaliojimo galiojęs Komercinių bankų įstatymas taikomas bankų reorganizavimo, likvidavimo ir bankroto procedūroms, jei sprendimai dėl banko reorganizavimo, likvidavimo ar bankroto priimti iki šio Įstatymo įsigaliojimo.
3. Jei iki šio Įstatymo įsigaliojimo priežiūros institucijai yra paduoti prašymai išduoti leidimus, jie nagrinėjami ir sprendimai priimami prašymo padavimo metu galiojusių teisės aktų nustatyta tvarka.
4. Įsigaliojus šiam Įstatymui, laikoma, kad banko licenciją turintys bankai ir Lietuvos banko išduotą leidimą veikti Lietuvos Respublikoje turintys ne Europos Sąjungos valstybėse narėse licencijuotų užsienio bankų filialai turi teisę teikti visas finansines paslaugas, jei šios teisės neriboja išduota banko licencija ar leidimas veikti ar ši teisė kitaip neapribota iki šio Įstatymo įsigaliojimo. Įsigaliojus šiam Įstatymui, banko licenciją turintiems bankams ir Lietuvos banko išduotą leidimą veikti turintiems ne Europos Sąjungos valstybėse narėse licencijuotų užsienio bankų filialams priežiūros institucijos nustatyta tvarka ir terminais turima licencija ar leidimas, nereikalaujant papildomų dokumentų, pakeičiami naujos formos licencija.
5. Įsigaliojus šiam Įstatymui, Lietuvos banko išduotą leidimą veikti Lietuvos Respublikoje turintys Europos Sąjungos valstybėse narėse licencijuotų užsienio bankų filialai turi teisę teikti finansines paslaugas ir yra prižiūrimi taip pat kaip ir užsienio bankų filialai, įsteigti pagal šio Įstatymo 20 straipsnį, o turimas Lietuvos banko išduotas leidimas veikti Lietuvos Respublikoje netenka galios. Jei, atsižvelgiant į Europos Sąjungos institucijų priimtus sprendimus, priežiūros institucijos teisės aktai nenustato kitaip, tai per 6 mėnesius nuo šio Įstatymo įsigaliojimo dienos toks Europos Sąjungos valstybėje narėje licencijuotas užsienio bankas privalo atlikti veiksmus, kad būtų įvykdytos šio Įstatymo 20 straipsnio 2 dalyje nustatytos sąlygos.

### d678480704f9
Tool says: a law that is no longer in force is cited.
Details: Minimas įstatymas, kuris nebegalioja nuo 2004-05-01: Lietuvos Respublikos komercinių bankų įstatymas
Register: the cited law is not in force since 2004-05-01.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos komercinių bankų įstatymas; būsena – negalioja; priimtas 1994-12-21; įsigaliojo 1995-01-05; nebegalioja nuo 2004-05-01 (https://e-tar.lt/portal/lt/legalAct/TAR.A52415BA2085). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos bankų įstatymas

---

## Lietuvos Respublikos bankų įstatymas
Citing article, long: the part in question whole, the rest shortened:
56^7 straipsnis. Taikymo sritis
1. Šiame skirsnyje nustatytos pareigos netaikomos pagal įstaigų gaivinimo ir pertvarkymo režimą reglamentuojančius teisės aktus vykdant įmonių jungimą ar skaidymą ir neda […]
>>> 2. Šio skirsnio nuostatos taikomos, kai bankas, finansų kontroliuojančioji bendrovė ar mišrios veiklos finansų kontroliuojančioji įmonė, kurioms taikomas Įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymo [[12^1 straipsnio 1 dalyje]] nustatytas reikalavimas dėl įrašymo į Finansų kontroliuojančiųjų bendrovių ir mišrios veiklos finansų kontroliuojančiųjų įmonių viešąjį sąrašą, reorganizuojami jungimo būdu (toliau šiame skirsnyje – jungimas), kuris numato bet kurį iš šių veiksmų:
1) viena ar daugiau įmonių, pasibaigiančių be likvidavimo procedūros, visą savo turtą ir įsipareigojimus arba jų dalį perduoda kitai veikiančiai įmonei – įsigyjančiajai įmonei – mainais už jų dalyviams išleistus vertybinius popierius ar akcijas, sudarančius tos įsigyjančiosios įmonės kapitalą, ir, kai taikytina, piniginę išmoką, neviršijančią 10 procentų tų vertybinių popierių ar akcijų nominaliosios vertės arba, jeigu nominaliosios vertės nėra, – jų finansinėse ataskaitose nurodytos vertės;
2) viena ar daugiau įmonių, pasibaigiančių be likvidavimo procedūros, visą savo turtą ir įsipareigojimus arba jų dalį perduoda kitai veikiančiai įmonei – įsigyjančiajai įmonei, kuri neišleidžia naujų akcijų, jeigu visos jungiamų įmonių akcijos tiesiogiai ar netiesiogiai priklauso vienam asmeniui arba jungiamų įmonių dalyviai turi vertybinių popierių ir akcijų tokiu pat santykiu visose jungiamose įmonėse;
3) dvi ar daugiau įmonių, pasibaigiančių be likvidavimo procedūros, visą savo turtą ir įsipareigojimus arba jų dalį perduoda naujai savo sukurtai įmonei mainais už jų dalyviams išleistus vertybinius popierius ar akcijas, sudarančius tos naujos įmonės kapitalą, ir, kai taikytina, piniginę išmoką, neviršijančią 10 procentų tų vertybinių popierių ar akcijų nominaliosios vertės arba, jeigu nominaliosios vertės nėra, – jų finansinėse ataskaitose nurodytos vertės;
4) įmonė, pasibaigianti be likvidavimo procedūros, visą savo turtą ir įsipareigojimus arba jų dalį perduoda įmonei, kuri turi visus vertybinius popierius ar akcijas, sudarančius jos kapitalą.
>>> 3. Šio skirsnio nuostatos taip pat taikomos, kai bankas, finansų kontroliuojančioji bendrovė ar mišrios veiklos finansų kontroliuojančioji įmonė, kurioms taikomas Įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymo [[12^1 straipsnio 1 dalyje]] nustatytas reikalavimas dėl įrašymo į Finansų kontroliuojančiųjų bendrovių ir mišrios veiklos finansų kontroliuojančiųjų įmonių viešąjį sąrašą, reorganizuojami skaidymo būdu (toliau šiame skirsnyje – skaidymas), kuris numato bet kurį iš šių veiksmų:
1) skaidoma įmonė, pasibaigianti be likvidavimo procedūros, visą savo turtą ir įsipareigojimus perduoda daugiau kaip vienai įmonei mainais už įsigyjančiųjų įmonių vertybinių popierių ir akcijų paskirstymą skaidomos įmonės dalyviams ir, kai taikytina, piniginę išmoką, neviršijančią 10 procentų tų vertybinių popierių ar akcijų nominaliosios vertės arba, jeigu nominaliosios vertės nėra, – jų finansinėse ataskaitose nurodytos vertės;
2) skaidoma įmonė, pasibaigianti be likvidavimo procedūros, visą savo turtą ir įsipareigojimus perduoda daugiau kaip vienai naujai įsteigtai įmonei mainais už įsigyjančiųjų įmonių vertybinių popierių ar akcijų paskirstymą skaidomos įmonės dalyviams ir, kai taikytina, piniginę išmoką, neviršijančią 10 procentų tų vertybinių popierių ar akcijų nominaliosios vertės arba, jeigu nominaliosios vertės nėra, – jų finansinėse ataskaitose nurodytos vertės;
3) atliekamas šios dalies 1 ir 2 punktuose nurodytų veiksmų derinys;
4) skaidoma įmonė dalį savo turto ir (arba) įsipareigojimų perduoda vienai ar daugiau įsigyjančiųjų įmonių mainais už skaidomos įmonės dalyviams išleidžiamus įsigyjančiųjų įmonių, skaidomos įmonės arba ir įsigyjančiųjų įmonių, ir skaidomos įmonės vertybinius popierius ar akcijas ir, kai taikytina, piniginę išmoką, neviršijančią 10 procentų tų vertybinių popierių ar akcijų nominaliosios vertės, arba, jei nominaliosios vertės nėra, – jų finansinėse ataskaitose nurodytos vertės;
5) skaidoma įmonė dalį savo turto ir (arba) įsipareigojimų perduoda vienai ar daugiau įsigyjančiųjų įmonių mainais už skaidomai įmonei išleidžiamus įsigyjančiųjų įmonių vertybinius popierius ar akcijas.
56^8^ straipsnis. Pranešimas apie jungimą ar skaidymą ir jungimo ar skaidymo vertinimas
1. Jungimą ar skaidymą vykdantys bankas, finansų kontroliuojančioji bendrovė ar mišrios veiklos finansų kontroliuojančioji įmonė, kurioms taikomas Įmonių, priklausančių f […]
2. Šio straipsnio 1 dalyje nurodyti subjektai kartu su pranešimu apie jungimą ar skaidymą priežiūros institucijai, nurodytai šio straipsnio 1 dalyje, pateikia jungimo ar  […]
3. Jeigu ketinama atlikti šio straipsnio 1 dalyje nurodytų subjektų skaidymą, priežiūros institucija, kuriai turi būti pranešama apie skaidymą ir kuri yra atsakinga už sk […]
4. Jeigu ketinama atlikti jungimą, kuriame dalyvauja tik tos pačios finansinės grupės subjektai, nurodyti šio straipsnio 1 dalyje, įskaitant kredito įstaigų grupę, kurią  […]
5. Vertinimas pagal šio Įstatymo 56^9 straipsnį neatliekamas, kai jungimui ar skaidymui atlikti reikia gauti licenciją pagal šio Įstatymo 9 straipsnį arba reikalingas įra […]
6. Priežiūros institucija raštu patvirtina šio straipsnio 1 dalyje nurodyto pranešimo arba jau pateiktų dokumentų ir (ar) duomenų, būtinų jungimo ar skaidymo vertinimui a […]
7. Priežiūros institucija turi teisę raštu prašyti pateikti jau pateiktus dokumentus ir (ar) duomenis, būtinus jungimo ar skaidymo vertinimui atlikti, patikslinančius pap […]
8. Vertinimo laikotarpio trukmės skaičiavimas sustabdomas tą dieną, kurią priežiūros institucija pateikia prašymą dėl patikslinančių papildomų dokumentų ir (ar) duomenų p […]
9. Priežiūros institucija gali pratęsti šio straipsnio 8 dalyje nurodytą vertinimo laikotarpio trukmės skaičiavimo sustabdymą ne ilgiau kaip iki 30 darbo dienų, jeigu:
1) bent vienas iš šio straipsnio 1 dalyje nurodytų subjektų yra įsisteigęs ne Europos Sąjungos valstybėje narėje arba jo veikla reglamentuojama ne Europos Sąjungos valsty […]
2) norint atlikti vertinimą, būtina apsikeisti informacija su institucijomis, atsakingomis už šio straipsnio 1 dalyje nurodytų subjektų priežiūrą pagal Pinigų plovimo ir  […]
10. Jeigu jungimas ar skaidymas laikomas sandoriu, galinčiu daryti įtaką sisteminei rizikai, kaip nurodyta šio Įstatymo 77^1 straipsnyje, šio straipsnio 1 dalyje nurodyti […]
11. Priežiūros institucija per 2 darbo dienas nuo vertinimo pabaigos dienos apie tai raštu informuoja šio straipsnio 1 dalyje nurodytus subjektus, pateikdama sprendimą pr […]
12. Jeigu atliekant jungimą ar skaidymą dalyvauja tik tos pačios finansinės grupės subjektai, nurodyti šio straipsnio 1 dalyje, o priežiūros institucija per šio straipsni […]
13. Priežiūros institucija sprendime pritarti jungimui ar skaidymui turi teisę nustatyti terminą, per kurį turi būti atliktas jungimas ar skaidymas. Įgyvendinant šios dal […]

### a52f87b5724d
Tool says: the reference is older than the law that has this title today.
Details: „12^1 straipsnio 1 dalyje“ → Lietuvos Respublikos įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymas įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymo
Reference: „12^1 straipsnio 1 dalyje“ at 56^7 str. 2 d.
Register: the law that has this title today is in force since 2004-08-11.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymas; būsena – galioja; priimtas 2004-07-15; įsigaliojo 2004-08-11; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2C94E75C224B). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos bankų įstatymas

### c6ca42299aa1
Tool says: the reference is older than the law that has this title today.
Details: „12^1 straipsnio 1 dalyje“ → Lietuvos Respublikos įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymas įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymo
Reference: „12^1 straipsnio 1 dalyje“ at 56^7 str. 3 d.
Register: the law that has this title today is in force since 2004-08-11.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos įmonių, priklausančių finansų konglomeratui, papildomos priežiūros įstatymas; būsena – galioja; priimtas 2004-07-15; įsigaliojo 2004-08-11; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.2C94E75C224B). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos bankų įstatymas

---

## Lietuvos Respublikos akcinių bendrovių įstatymas
Citing article, long: the part in question whole, the rest shortened:
78 straipsnis. Baigiamosios nuostatos
>>> 1. Šio Įstatymo 16 straipsnio 1 dalies 6 punkto, 20 straipsnio 1 dalies 6 punkto, 22 straipsnio 3 ir 4 dalių, [[26^1, 26^2 straipsnių]], 28 straipsnio 1 dalies 14 punkto, 30^2, 30^3 straipsnių, 32 straipsnio 1 dalies 10 punkto, 34 straipsnio 1 dalies 4 punkto, 2^1, 3^1 ir 9^2 dalių, 37 straipsnio 12 dalies 5, 6 ir 7 punktų, 37^3 straipsnio nuostatos netaikomos Kolektyvinio investavimo subjektų įstatyme nurodytiems kolektyvinio investavimo subjektams, išskyrus uždaro tipo kolektyvinio investavimo subjektus. Šio Įstatymo 19 straipsnio 2 dalyje nustatytas reikalavimas sudaryti kolegialų organą, atliekantį priežiūros funkcijas, netaikomas Kolektyvinio investavimo subjektų įstatyme nurodytoms investicinėms bendrovėms, kurių teisinė forma yra akcinė bendrovė, kurios akcijomis leista prekiauti reguliuojamoje rinkoje.
2. Jeigu akcinės bendrovės išleidžiamų perleidžiamųjų vertybinių popierių ar uždarosios akcinės bendrovės obligacijų bendra pardavimo vertė yra 1 milijonas eurų ir didesn […]
3. Reguliuojamos rinkos operatorius, administruojantis reguliuojamą rinką, reguliuojamos rinkos operatoriai, administruojantys daugiašales prekybos sistemas, taip pat fin […]
4. Bendrovė, išleidusi daugiabalses akcijas ir ketinanti savo akcijas įtraukti į prekybą reguliuojamoje rinkoje, mažų ir vidutinių įmonių augimo rinkoje ar daugiašalėje p […]
1) bendrovės išleistų visų akcijų skaičių ir nurodyti akcijų, įskaitant į prekybą neįtraukiamas akcijas, klases. Taip pat turi būti nurodytos kiekvienos akcijų klasės sut […]
2) akcijų perleidimo apribojimus, taip pat bendrovei žinomus akcininkų tarpusavio susitarimus, galinčius lemti tokius apribojimus;
3) akcijų suteikiamų teisių apribojimus, taip pat bendrovei žinomus akcininkų tarpusavio susitarimus, galinčius lemti tokius apribojimus;
4) bendrovei žinomus akcininkus, kuriems priklausančios daugiabalsės akcijos suteikia daugiau kaip 5 procentus balsų visuotiniame akcininkų susirinkime, ir fizinius ar ju […]
5. Pasikeitus šio straipsnio 4 dalyje nurodytai informacijai, kuri buvo pateikta prospekte, Europos Sąjungos augimo prospekte arba informaciniame dokumente, bendrovė, kur […]
6. Finansų maklerio įmonės ir reguliuojamos rinkos operatoriai, valdantys daugiašales prekybos sistemas, privalo laikytis pagal Direktyvos (ES) 2024/2810 5 straipsnio 5 d […]
7. Uždarosios akcinės bendrovės, įsteigtos iki 2014 m. sausio 1 d., kuriose yra daugiau negu vienas akcininkas ir kurių akcininkai ar duomenys apie juos nesikeitė nuo 201 […]
8. Šio Įstatymo nuostatos dėl dividendų už trumpesnį negu finansiniai metai laikotarpį skyrimo netaikomos bankams, kitoms kredito ir finansų įstaigoms, elektroninių pinig […]
9. Jeigu bendrovės steigimo sutartis ar steigimo aktas sudaryti iki 2014 m. gruodžio 31 d., tačiau bendrovei įregistruoti juridinių asmenų registre reikalingus dokumentus […]
10. Jeigu visuotinio akcininkų susirinkimo sprendimas pakeisti bendrovės įstatus priimtas iki 2014 m. gruodžio 31 d., tačiau pakeisti įstatai juridinių asmenų registro tv […]
11. Bendrovių, įsteigtų iki 2014 m. gruodžio 31 d., įstatų keitimą, kai jie keičiami dėl įstatuose nurodyto įstatinio kapitalo dydžio ir akcijų nominalios vertės išraiško […]
12. Nuo 2015 m. sausio 1 d. juridinių asmenų registrui pateikiamuose bendrovių įstatuose įstatinio kapitalo dydis ir akcijų nominali vertė turi būti nurodyti eurais euro  […]
13. Šiame straipsnyje vartojamos sąvokos suprantamos taip, kaip apibrėžiamos Finansinių priemonių rinkų įstatyme, Vertybinių popierių įstatyme.

Cited law (Lietuvos Respublikos akcinių bendrovių įstatymas): there is no heading „26^2 straipsnis“ in the law today.
Straipsnio „26^2 straipsnis“ antraštės puslapyje NĖRA. Gretimi rasti straipsniai: 25, 26, 27 (iš viso antraščių: 95).

### 0233c97142cf
Tool says: the cited place does not exist in the same law.
Details: „26^1, 26^2 straipsnių“ → Lietuvos Respublikos akcinių bendrovių įstatymas 26^2
Reference: „26^1, 26^2 straipsnių“ at 78 str. 1 d.
COMPLETE list of the article numbers printed on the official page of the cited law (95), read to the end; 26^2 is not among them: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 16^1, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 30^1, 30^2, 30^3, 31, 32, 33, 34, 35, 36, 37, 37^1, 37^2, 38, 39, 40, 41, 41^1, 42, 42^1, 43, 44, 45, 45^2, 46, 46^1, 47, 47^1, 47^2, 48, 49, 50, 51, 52, 53, 53^1, 54, 55, 56, 57, 58, 59, 60, 60^1, 61, 62, 63, 64, 65, 65^1, 66, 67, 68, 69, 70, 70^1, 71, 72, 73, 74, 75, 76, 77, 78, 79
Article 16 of the same law, named earlier in the sentence:
16 straipsnis. Neturtinės akcininkų teisės
1. Akcininkai turi šias neturtines teises:
1) dalyvauti visuotiniuose akcininkų susirinkimuose;
2) iš anksto pateikti bendrovei klausimų, susijusių su visuotinių akcininkų susirinkimų darbotvarkės klausimais;
3) pagal akcijų suteikiamas teises balsuoti visuotiniuose akcininkų susirinkimuose;
4) gauti šio Įstatymo 18 straipsnio 1 dalyje nurodytą informaciją apie bendrovę;
5) kreiptis į teismą su ieškiniu, prašydami atlyginti bendrovei žalą, kuri susidarė dėl bendrovės vadovo ir valdybos narių pareigų, nustatytų šiame ir kituose įstatymuose, taip pat bendrovės įstatuose, nevykdymo ar netinkamo vykdymo, taip pat kitais įstatymų nustatytais atvejais;
6) gauti Finansinių priemonių rinkų įstatymo 89 straipsnio 6 dalyje nurodytą informaciją apie akcinę bendrovę, kurios akcijomis leista prekiauti reguliuojamoje rinkoje;
7) kitas šio ir kitų įstatymų nustatytas neturtines teises.
2. Bendrovės įstatuose gali būti nustatytos ir kitos neturtinės teisės.
3. Teisė balsuoti visuotiniuose akcininkų susirinkimuose gali būti uždrausta ar apribota šio ir kitų įstatymų nustatytais atvejais, taip pat kai ginčijama nuosavybės teisė į akciją ir teismas taiko laikinąsias apsaugos priemones, kuriomis apribota akcininko teisė balsuoti visuotiniuose akcininkų susirinkimuose.
Adopted / register number of the citing law: Lietuvos Respublikos akcinių bendrovių įstatymas

---

## Lietuvos Respublikos advokatūros įstatymo įsigaliojimo ir įgyvendinimo įstatymas
Citing article, whole:
2 straipsnis. Advokatūros įstatyme nustatytų reikalavimų, kurie nebuvo numatyti Lietuvos Respublikos advokatūros įstatyme Nr. VIII-811 advokatams bei advokatų padėjėjams, taikymas
1. Advokatūros įstatyme advokatų padėjėjams nustatyti reikalavimai, kurie nebuvo numatyti 1998 m. birželio 25 d. priimtame Lietuvos Respublikos advokatūros įstatyme Nr.VIII-811 (toliau – Įstatymas Nr.VIII-811), netaikomi asmenims, kurie įrašyti į advokatų padėjėjų sąrašą iki Advokatūros įstatymo įsigaliojimo dienos.
2. Pagal Įstatymą Nr. VIII-811 teisėjams ir asmenims, apgynusiems socialinių mokslų teisės krypties daktaro ar habilituoto daktaro disertaciją, nustatytos lengvatinio pripažinimo advokatu sąlygos taikomos asmenims, kurie prašymus pripažinti juos advokatais yra pateikę iki Advokatūros įstatymo įsigaliojimo dienos.
>>> 3. Buvę advokatais asmenys, išbraukti iš Praktikuojančių advokatų sąrašo Įstatymo Nr. VIII-811 24 straipsnio 1, 5 ar 6 punktuose nurodytais pagrindais, jeigu nuo išbraukimo praėjo ne daugiau kaip penkeri metai, pripažįstami advokatais netaikant Advokatūros įstatymo [[7 straipsnio 3 punkte]] nustatytų reikalavimų.

### 0508df2b971a
Tool says: the reference is older than the law that has this title today.
Details: „7 straipsnio 3 punkte“ → Lietuvos Respublikos advokatūros įstatymas advokatūros įstatymo
Reference: „7 straipsnio 3 punkte“ at 2 str. 3 d.
Register: the law that has this title today is in force since 2004-04-06.
OFFICIAL REGISTER, record of the cited law (proof of whether it is in force): Lietuvos Respublikos advokatūros įstatymas; būsena – galioja; priimtas 2004-03-18; įsigaliojo 2004-04-06; nebegalioja nuo None (https://e-tar.lt/portal/lt/legalAct/TAR.9F4371AB03A3). Kitas tokio pat pavadinimo įstatymas, galiojantis šiandien: registre nerasta.
Adopted / register number of the citing law: Lietuvos Respublikos advokatūros įstatymo įsigaliojimo ir įgyvendinimo įstatymas

---

## Lietuvos Respublikos Seimo statutas
Citing article, whole:
115 straipsnis. Slaptas balsavimas
1. Tik slaptai balsuojama tada, kai renkamas Seimo Pirmininkas, Seimo Pirmininko pavaduotojai, sprendžiamas nepasitikėjimo Vyriausybe, Ministru Pirmininku ar atskiru ministru klausimas, nepasitikėjimo kuriuo nors Seimo pareigūnu arba Seimo paskirto valstybės institucijos vadovo atleidimo iš pareigų dėl nepasitikėjimo klausimas, taip pat kai balsuojama dėl kaltinimo formuluočių apkaltos proceso metu.
>>> 2. Be to, slaptai balsuojama, kai sprendžiami klausimai dėl Konstitucinio Teismo teisėjų, Konstitucinio Teismo pirmininko paskyrimo, Aukščiausiojo Teismo teisėjų, Aukščiausiojo teismo pirmininko, Aukščiausiojo Teismo skyrių pirmininkų paskyrimo ir atleidimo (išskyrus atleidimą savo noru, pasibaigus įgaliojimų laikui arba sulaukus įstatymuose nustatyto pensinio amžiaus, išrinkus į kitas pareigas arba jų sutikimu perkėlus į kitą darbą), Konstitucijos ir įstatymų numatytų valstybės pareigūnų atleidimo dėl nepasitikėjimo, Seimui atskaitingų valstybės institucijų vadovų paskyrimo, taip pat dėl pritarimo Apeliacinio teismo teisėjų, Apeliacinio teismo pirmininko ir Apeliacinio teismo skyrių pirmininkų skyrimui arba atleidimui (išskyrus atleidimą savo noru, pasibaigus įgaliojimų laikui arba sulaukus įstatymuose nustatyto pensinio amžiaus, išrinkus į kitas pareigas arba jų sutikimu perkėlus į kitą darbą).
3. Seimui nutarus, gali būti slaptas balsavimas ir kitais personalijų klausimais.
4. Slaptai balsuojama per Seimo posėdžio pertrauką.
5. Balsavimo biuletenius antspauduoja ir išduoda balsų skaičiavimo grupė. Gaudami balsavimo biuletenius, Seimo nariai pasirašo balsavimo biuletenių išdavimo lape.
6. Balsavimo vietoje turi būti slapto balsavimo kabina ir balsadėžė. Balsadėžė turi būti pastatyta taip, kad balsuojantys Seimo nariai, eidami prie jos, turėtų pereiti slapto balsavimo kabiną.

### 01487c728421
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos Seimo statutas

---

## Lietuvos Respublikos sodininkų bendrijų įstatymas
Citing article, long: the part in question whole, the rest shortened:
6 straipsnis. Mėgėjiško sodo teritorija ir jos tvarkymo bendrieji reikalavimai
1. Mėgėjų sodo teritoriją sudaro sodininkų ir kitų asmenų, įsigijusių mėgėjų sodo teritorijoje sodo sklypą, naudojama nuosavybės ar kitomis teisėmis valdomų sklypų ir ben […]
2. Kai bendrijų bendrojo naudojimo žemėje esančių kelių (gatvių) kadastriniai matavimai nėra atlikti ir nėra tokiam inžineriniam statiniui suformuoto žemės sklypo, bendri […]
3. Kai bendrijų bendrojo naudojimo žemėje esančių kelių (gatvių) kadastriniai matavimai yra atlikti ir keliai (gatvės) įregistruoti (įregistruotos) bendrijos nuosavybės t […]
4. Kai bendrijų bendrojo naudojimo žemėje esančių kelių (gatvių) kadastriniai matavimai nėra atlikti ir nėra tokiam inžineriniam statiniui suformuoto žemės sklypo, bendri […]
1) kelio (gatvės) plotis yra ne mažesnis kaip 4,5 m;
2) kelias nesibaigia akligatviu, o jeigu baigiasi akligatviu, jame yra apsisukimo aikštelė, kurios forma ir matmenys nustatyti aplinkos ministro tvirtinamuose statybos te […]
3) ir jeigu kelias atitinka bent vieną iš šių papildomų reikalavimų:
a) kerta bendrijos teritoriją;
b) jame yra vietinės ar valstybinės reikšmės kelio sankryža arba savivaldybės nuosavybės teise bendrijos teritorijoje valdomo kelio sankryža;
c) yra pagrindinis kitų bendrijos kelių atžvilgiu.
5. Vadovaujantis Žemės įstatymu, mėgėjų sodo teritorija yra priskiriama žemės ūkio paskirties žemei. Bendrijų teritorijose ir 5 km atstumu aplink jas draudžiama auginti i […]
6. Mėgėjų sodo teritorijoje žemės sklypai formuojami ir pertvarkomi pagal žemės valdos projektą ar teritorijų planavimo dokumentą Žemės įstatymo ar Teritorijų planavimo į […]
7. Sodo sklype statiniai statomi laikantis šių reikalavimų:
1) pastatai turi būti statomi ne mažesniu kaip 3 m atstumu nuo sklypo ribos, inžineriniai statiniai (išskyrus tvoras) – ne mažesniu kaip 1 m atstumu nuo sklypo ribos, tač […]
2) tvoros tarp sklypų turi atitikti statybos techninių reglamentų nustatytus tvorų reikalavimus dėl kaimyninių sklypų insoliacijos. Norint statyti šių reikalavimų neatiti […]
3) statyti tvorą ant sklypo ribos (kai tvoros konstrukcijos peržengia sklypo ribą) galima turint rašytinį kaimyninio sklypo savininko ar sodininkų bendrijos (kai sklypas  […]
8. Medžius ir krūmus mėgėjų sodo teritorijoje sodininkai tvarko ir prižiūri Želdynų įstatymo ir jo įgyvendinamųjų teisės aktų nustatyta tvarka. Atskirti sodo sklypą nuo k […]
1) aukštaūgiai medžiai, aukštesni kaip 3 m, sodinami ne mažesniu kaip 3 m atstumu nuo sodo sklypo ribos; šiaurinėje sodo sklypo dalyje arčiau kaip 5 m nuo kaimyninio sodo […]
2) žemaūgiai medžiai, užaugantys iki 3 m aukščio, sodinami ne mažesniu kaip 2 m atstumu nuo sodo sklypo ribos;
3) krūmai sodinami ne mažesniu kaip 1 m atstumu nuo sodo sklypo ribos;
4) mažesniais, negu nurodyta šios dalies 1, 2 ir 3 punktuose, atstumais medžiai ir krūmai gali būti sodinami turint rašytinį kaimyninio sodo sklypo savininko sutikimą.
9. Sodo sklype Statybos įstatymo nustatyta tvarka galima statyti ar rekonstruoti vieną vienbutį gyvenamąjį namą ir jo priklausinius arba vieną sodo namą ir jo priklausini […]
10. Mėgėjų sodo sklype statomi statiniai turi atitikti šiuos rodiklius:
1) maksimalus sklypo užstatymo tankis ir statinių išdėstymas sklype turi atitikti Aplinkos ministerijos nustatytus reikalavimus vienbučiams gyvenamiesiems pastatams;
2) gyvenamojo pastato ar sodo namo didžiausias aukštis – 8,5 m;
3) priklausinio (pastato) didžiausias aukštis – 5 m.
11. Mėgėjų sodo teritorija ir keliai (gatvės) turi būti tvarkomi taip, kad prireikus į mėgėjų sodo teritoriją atlikti pareigų specialiosiomis transporto priemonėmis galėt […]
8. Neteko galios nuo 2015-01-01
9. Neteko galios nuo 2014-05-03
12. Mėgėjų sodo teritorijoje ūkinė komercinė veikla gali būti vykdoma tik laikantis teisės aktų, nedarant žalos asmenų turtui ir gyvenamajai aplinkai, nepažeidžiant sodin […]
10. Neteko galios nuo 2014-05-03
11. Neteko galios nuo 2014-05-03

### 3c504264ae4a
Tool says: two units in force carry the same number.
Details: level: part; number(s) printed twice: ['10', '11', '8', '9']
Adopted / register number of the citing law: Lietuvos Respublikos sodininkų bendrijų įstatymas

---

## Lietuvos Respublikos vidaus tarnybos statuto patvirtinimo įstatymas
Citing article, whole:
2 straipsnis. Netekę galios teisės aktai
¶1 Įsigaliojus šiam Įstatymui, netenka galios:
1) Lietuvos Respublikos laikinojo vidaus tarnybos įstatymo (Žin., 1992, Nr. 3-34; 1995, Nr. 92-2056) I, II, III, V ir VI skirsniai;
2) Lietuvos Respublikos policijos įstatymas (Žin., 1991, Nr. 2-22);
>>> 3) Lietuvos Respublikos įstatymas „Dėl Lietuvos Respublikos policijos įstatymo [[47 straipsnio]] dalinio pakeitimo“ (Žin., 1991, Nr. 16-410);
4) Lietuvos Respublikos policijos įstatymo 12, 13, 37, 50 straipsnių pakeitimo ir papildymo 16^(3), 16^(4), 16^(5), 21^(2), 39^(2) straipsniais įstatymas (Žin., 1997, Nr. 69-1734);
5) Lietuvos Respublikos policijos įstatymo 5, 27 straipsnių pakeitimo ir papildymo įstatymas (Žin., 1998, Nr. 20-505);
6) Lietuvos Respublikos policijos įstatymo 48 straipsnio pakeitimo ir papildymo 48^(1) straipsniu įstatymas (Žin., 1998, Nr. 57-1579);
7) Lietuvos Respublikos policijos įstatymo 12, 13, 25 straipsnių pakeitimo, 16^(1), 16^(2), 21^(1) straipsnių, 27 straipsnio 5 dalies ir 39^(1) straipsnio pripažinimo netekusiais galios įstatymas (Žin., 2000, Nr. 92-2868);
8) Lietuvos Respublikos policijos įstatymo 12, 13, 25 straipsnių pakeitimo, 16^(1), 16^(2), 21^(1) straipsnių, 27 straipsnio 5 dalies ir 39^(1) straipsnio pripažinimo netekusiais galios įstatymo 1 ir 2 straipsnių pripažinimo netekusiais galios, 7 straipsnio pakeitimo bei papildymo 8^(1) straipsniu įstatymas (Žin., 2000, Nr. 109-3478);
9) Lietuvos Respublikos policijos įstatymo 8^(1) straipsnio pakeitimo įstatymas (Žin., 2001, Nr. 60-2139);
10) Lietuvos Respublikos policijos įstatymo 8^(1) straipsnio pakeitimo įstatymas (Žin., 2001, Nr. 112-4091);
11) Lietuvos Respublikos policijos įstatymo 31 straipsnio pripažinimo netekusiu galios įstatymas (Žin., 2002, Nr. 54-2117).

Cited law (Lietuvos Respublikos policijos įstatymas): there is no heading „47 straipsnis“ in the law today.
Straipsnio „47 straipsnis“ antraštės puslapyje NĖRA. Gretimi rasti straipsniai: - (iš viso antraščių: 30).

### 5301cd4f3745
Tool says: the cited place does not exist in the other law.
Details: „47 straipsnio“ → Lietuvos Respublikos policijos įstatymas 47
Reference: „47 straipsnio“ at 2 str. 1 d. 3 p.
COMPLETE list of the article numbers printed on the official page of the cited law (30), read to the end; 47 is not among them: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30
Adopted / register number of the citing law: Lietuvos Respublikos vidaus tarnybos statuto patvirtinimo įstatymas

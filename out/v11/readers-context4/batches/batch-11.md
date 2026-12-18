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

## LIETUVOS RESPUBLIKOS SPECIALIŲJŲ ŽEMĖS NAUDOJIMO SĄLYGŲ ĮSTATYMO NR. XIII-2166 7, 8, 51, 53, 140, 141 STRAIPSNIŲ, 2 IR 4 PRIEDŲ PAKEITIMO IR 142 STRAIPSNIO PRIP
Citing article, long: the part in question whole, the rest shortened:
6 straipsnis. 141 straipsnio pakeitimas
Pakeisti 141 straipsnį ir jį išdėstyti taip:
„141 straipsnis. Įstatymo taikymas
1. Jeigu iki šio įstatymo įsigaliojimo dienos Nekilnojamojo turto registre įregistruotam žemės sklypui (jo daliai), patenkančiam (-iai) į šio įstatymo V skyriuje nurodyta […]
2. Iki šio įstatymo įsigaliojimo dienos pradėti rengti teritorijų planavimo dokumentai, žemės valdos projektai, statinių ir kitos veiklos projektai turi atitikti šio įsta […]
>>> 3. Jeigu iki šio įstatymo įsigaliojimo dienos ūkinei ir (ar) kitokiai veiklai, dėl kurios turėjo būti nustatytos šiame įstatyme nurodytos teritorijos, statybą leidžiantys dokumentai išduoti, projektai, kuriems įstatymų nustatytais atvejais tokie dokumentai neišduodami, suderinti ir ši veikla vykdoma, bet šiame įstatyme nurodytos teritorijos nenustatytos ir neįrašytos į Nekilnojamojo turto kadastrą ir Nekilnojamojo turto registrą, jas nustato Vyriausybė ar Vyriausybės įgaliota institucija Vyriausybės ar Vyriausybės įgaliotos institucijos nustatyta tvarka tvirtinamuose planuose, žemėlapiuose ir (ar) schemose. Šioms teritorijoms nustatyti žemės savininko, valstybinės ar savivaldybės žemės patikėtinio sutikimas neprivalomas. Šioje dalyje nurodytos teritorijos nustatomos ir šio įstatymo (įstatymo redakcija iki 2022 m. gruodžio 31 d.) 8 straipsnio 1 dalyje ir 9 straipsnio 2 dalyje nurodyti pranešimai ir prašymai pateikiami iki 2022 m. gruodžio 31 d. šio įstatymo (įstatymo redakcija iki 2022 m. gruodžio 31 d.) 8 straipsnio 3 dalies 6 punkte nustatyta tvarka arba, pateikus šio įstatymo (įstatymo redakcija iki 2022 m. gruodžio 31 d.) 8 straipsnio 1 dalyje nurodytą pranešimą iki 2022 m. gruodžio 31 d., gali būti pateikiami šio įstatymo 9 straipsnio 1 dalyje nurodyti prašymai. Jeigu šioje dalyje nurodytos teritorijos buvo nustatytos, bet nebuvo įrašytos į Nekilnojamojo turto kadastrą ir Nekilnojamojo turto registrą iki 2022 m. gruodžio 31 d. ir (ar) nustatomos po 2022 m. gruodžio 31 d., šio įstatymo 9 straipsnio 1 dalyje nurodyti prašymai pateikiami arba šioms teritorijoms įregistruoti reikalingi duomenys perduodami iki 2026 m. gruodžio 31 d. Pranešimus ir prašymus Nekilnojamojo turto kadastro ir Nekilnojamojo turto registro tvarkytojui pateikia asmuo, suinteresuotas ūkinės ir (ar) kitokios veiklos, dėl kurios turi būti nustatytos šiame įstatyme nurodytos teritorijos, vykdymu, o kai tokio nėra, – įstatymų ar atitinkamos srities ministro (pagal jam pavestas valdymo sritis) įgaliota institucija. Žemės savininkas, valstybinės ar savivaldybės žemės patikėtinis, taip pat fizinis ar juridinis asmuo arba kita organizacija ar jų padaliniai, naudojantys žemę pagal Nekilnojamojo turto registre įregistruotą sutartį, ir (ar) nustatytoje šiame įstatyme nurodytoje teritorijoje esančių Nekilnojamojo turto registre įregistruotų nekilnojamųjų daiktų savininkai ar patikėtiniai apie nustatytas šioje dalyje nurodytas teritorijas ir jose taikomas specialiąsias žemės naudojimo sąlygas, o asmenys, turintys teisę į kompensacijas, apie teisę kreiptis į konkretų subjektą dėl šios kompensacijos sumokėjimo informuojami šio įstatymo 11 straipsnyje nustatyta tvarka. Šioje dalyje nurodytais atvejais žemės sklypo savininkui, valstybinės ar savivaldybės žemės sklypo patikėtiniui išmokamos kompensacijos, kurių dydis apskaičiuojamas pagal žemės sklypo vidutinę rinkos vertę, nustatytą Vyriausybės nustatyta tvarka taikant masinį turto vertinimą. Šios kompensacijos nemokamos, kai dėl tų pačių ar skirtingų apribojimų taikymo buvo atlyginta, jeigu teritorija (jos dalis), dėl kurios nustatymo atsiradusių apribojimų taikymo buvo atlyginta, sutampa su naujai nustatyta šiame įstatyme nurodyta teritorija (jos dalimi), kai šiame įstatyme nurodyta teritorija nustatoma tik dėl šio žemės savininko naudai vykdomos veiklos, kitais įstatymų numatytais atvejais. Šios dalies nuostatos netaikomos nustatant sanitarinės apsaugos zonas.
>>> 4. Kai sanitarinės apsaugos zona į Nekilnojamojo turto kadastrą ir Nekilnojamojo turto registrą buvo įrašyta šio įstatymo (įstatymo redakcija iki 2022 m. gruodžio 31 d.) 9 straipsnio 3 dalyje nustatytais pagrindais (ar tais pačiais pagrindais pagal teisinį reguliavimą, galiojusį iki Specialiųjų žemės naudojimo sąlygų įstatymo įsigaliojimo dienos), bet šio įstatymo 9 straipsnio 1 dalyje nurodytas prašymas arba šiai teritorijai įregistruoti reikalingi duomenys nepateikti Nekilnojamojo turto registro tvarkytojui, asmuo, suinteresuotas ūkinės ir (ar) kitokios veiklos, dėl kurios turi būti nustatyta sanitarinės apsaugos zona, vykdymu, šioje dalyje nurodytu atveju nustato šią sanitarinės apsaugos zoną poveikio visuomenės sveikatai vertinimo dokumente ir Nekilnojamojo turto registro tvarkytojui pateikia šioje dalyje nurodytus prašymus arba sanitarinės apsaugos zonai įregistruoti reikalingus duomenis. Jeigu poveikio visuomenės sveikatai vertinimo dokumente nustatyta sanitarinės apsaugos zona, palyginti su įrašytąja į Nekilnojamojo turto kadastrą ir Nekilnojamojo turto registrą, sumažėja, asmuo, suinteresuotas ūkinės ir (ar) kitokios veiklos, dėl kurios turi būti nustatyta sanitarinės apsaugos zona, vykdymu, per 3 darbo dienas nuo įgaliotos institucijos sprendimo pritarti šioje dalyje nurodytam poveikio visuomenės sveikatai vertinimo dokumentui priėmimo dienos apie nustatytą sumažėjusią sanitarinės apsaugos zoną šio įstatymo 11 straipsnio 2–4 dalyse nustatyta tvarka informuoja į šią teritoriją nebepatenkančios žemės savininkus, valstybinės ar savivaldybės žemės patikėtinius, taip pat fizinius ar juridinius asmenis arba kitas organizacijas ar jų padalinius, naudojančius žemę pagal Nekilnojamojo turto registre įregistruotą sutartį, ir (ar) nustatytoje sanitarinės apsaugos zonoje esančių Nekilnojamojo turto registre įregistruotų nekilnojamųjų daiktų savininkus ar patikėtinius. Prašymas įgaliotai institucijai priimti sprendimą dėl šioje dalyje nurodyto poveikio visuomenės sveikatai vertinimo dokumento pateikiamas iki 2024 m. gruodžio 31 d., o šio įstatymo 9 straipsnio 1 dalyje nurodyti prašymai arba šioms teritorijoms įregistruoti reikalingi duomenys Nekilnojamojo turto registro tvarkytojui pateikiami iki 2025 m. gruodžio 1 d. Šioje dalyje nurodytoms sanitarinės apsaugos zonoms nustatyti žemės savininko, valstybinės ar savivaldybės žemės patikėtinio sutikimas neprivalomas ir kompensacijos dėl specialiųjų žemės naudojimo sąlygų taikymo šiose teritorijose nemokamos, išskyrus atvejus, kai žemės sklypo ar valstybinės žemės dalis, patenkanti į poveikio visuomenės sveikatai vertinimo dokumentuose nustatytą sanitarinės apsaugos zoną, padidėja (šiais atvejais padidėjusioje, palyginti su įrašytąja į Nekilnojamojo turto kadastrą ir Nekilnojamojo turto registrą, sanitarinės apsaugos zonos dalyje taikomos šio įstatymo 53 straipsnio 1 dalyje nustatytos specialiosios žemės naudojimo sąlygos).
>>> 5. Kai sanitarinės apsaugos zona turėjo būti įrašyta į Nekilnojamojo turto kadastrą ir Nekilnojamojo turto registrą šio įstatymo (įstatymo redakcija iki 2022 m. gruodžio 31 d.) 9 straipsnio 3 dalyje nustatytais pagrindais (ar tais pačiais pagrindais pagal teisinį reguliavimą, galiojusį iki Specialiųjų žemės naudojimo sąlygų įstatymo įsigaliojimo dienos), bet nebuvo įrašyta iki 2022 m. gruodžio 31 d., asmuo, suinteresuotas ūkinės ir (ar) kitokios veiklos, dėl kurios turi būti nustatyta sanitarinės apsaugos zona, vykdymu, nustato šią sanitarinės apsaugos zoną poveikio visuomenės sveikatai vertinimo dokumente, Nekilnojamojo turto registro tvarkytojui pateikia šio įstatymo 9 straipsnio 1 dalyje nurodytus prašymus arba sanitarinės apsaugos zonai įregistruoti reikalingus duomenis ir per 3 darbo dienas nuo įgaliotos institucijos sprendimo pritarti šioje dalyje nurodytam poveikio visuomenės sveikatai vertinimo dokumentui priėmimo dienos apie nustatytą sanitarinės apsaugos zoną ir joje taikomas specialiąsias žemės naudojimo sąlygas šio įstatymo 11 straipsnio 2–4 dalyse nustatyta tvarka informuoja į šią teritoriją patenkančios žemės savininkus, valstybinės ar savivaldybės žemės patikėtinius, taip pat fizinius ar juridinius asmenis arba kitas organizacijas ar jų padalinius, naudojančius žemę pagal Nekilnojamojo turto registre įregistruotą sutartį, ir (ar) nustatytoje sanitarinės apsaugos zonoje esančių Nekilnojamojo turto registre įregistruotų nekilnojamųjų daiktų savininkus ar patikėtinius. Prašymas įgaliotai institucijai priimti sprendimą dėl šioje dalyje nurodyto poveikio visuomenės sveikatai vertinimo dokumento pateikiamas iki 2024 m. gruodžio 31 d. Šio straipsnio 4 dalyje nustatytais terminais šioje dalyje nurodyti prašymai įgaliotai institucijai teikiami kartu su Nacionalinės žemės tarnybos prie Aplinkos ministerijos direktoriaus nustatyta tvarka parengta Nacionalinės žemės tarnybos prie Aplinkos ministerijos išvada dėl galimybės nustatyti sanitarinės apsaugos zoną šio įstatymo (įstatymo redakcija iki 2022 m. gruodžio 31 d.) 9 straipsnio 3 dalyje nustatytais pagrindais (ar tais pačiais pagrindais pagal teisinį reguliavimą, galiojusį iki Specialiųjų žemės naudojimo sąlygų įstatymo įsigaliojimo dienos). Šioje dalyje nurodytoms sanitarinės apsaugos zonoms nustatyti žemės savininko, valstybinės ar savivaldybės žemės patikėtinio sutikimas neprivalomas ir kompensacijos dėl specialiųjų žemės naudojimo sąlygų taikymo šiose teritorijose nemokamos, išskyrus atvejus, kai žemės sklypo ar valstybinės žemės dalis, patenkanti į poveikio visuomenės sveikatai vertinimo dokumentuose nustatytą sanitarinės apsaugos zoną, padidėja (šiais atvejais padidėjusioje, palyginti su galėjusia būti įrašyta į Nekilnojamojo turto kadastrą ir Nekilnojamojo turto registrą šio įstatymo (įstatymo redakcija iki 2022 m. gruodžio 31 d.) 9 straipsnio 3 dalyje nustatytais pagrindais (ar tais pačiais pagrindais pagal teisinį reguliavimą, galiojusį iki Specialiųjų žemės naudojimo sąlygų įstatymo įsigaliojimo dienos) sanitarinės apsaugos zonos dalyje taikomos šio įstatymo 53 straipsnio 1 dalyje nustatytos specialiosios žemės naudojimo sąlygos).
6. Jeigu šiame įstatyme nurodytos teritorijos turi būti nustatytos dėl ūkinės ir (ar) kitokios veiklos, kuriai vykdyti iki šio įstatymo įsigaliojimo dienos šių teritorijų […]
7. Teritorijose, kuriose iki šio įstatymo įsigaliojimo dienos buvo vykdoma ūkinė ir (ar) kitokia veikla, pastatyti statiniai ir (ar) išduoti statybą leidžiantys dokumenta […]
8. Iki šio įstatymo įsigaliojimo dienos gauti žemės savininko, valstybinės ar savivaldybės žemės patikėtinio sutikimai dėl specialiųjų žemės naudojimo sąlygų įrašymo į Ne […]
9. Kai iki šio įstatymo įsigaliojimo dienos buvo gautas žemės savininko, valstybinės ar savivaldybės žemės patikėtinio sutikimas, kuriame nebuvo aptarta informavimo apie  […]
10. Kai iki šio įstatymo įsigaliojimo dienos buvo gautas žemės savininko sutikimas, kuriame nebuvo aptartas nuostolių atlyginimas, žemės savininkas dėl nuostolių, patiria […]
11. Jeigu iki šio įstatymo įsigaliojimo dienos kituose įstatymuose ar Vyriausybės nutarimuose nurodyta teritorija, kurioje turi būti taikomos specialiosios žemės naudojim […]
12. Iki 2023 m. sausio 1 d. žemės sklypui taikomos specialiosios žemės naudojimo sąlygos taikomos ir po 2023 m. sausio 1 d., iki šiame įstatyme nurodytos teritorijos, kur […]
13. Iki šio įstatymo įsigaliojimo dienos patvirtintuose teritorijų planavimo dokumentuose, žemės valdos projektuose ir (ar) statinių, kuriems išduoti statybą leidžiantys  […]
>>> 14. Valstybės registruose, kadastruose ir (ar) valstybės informacinėse sistemose kaupiami duomenys apie teritorijas, kuriose taikomos specialiosios žemės naudojimo sąlygos, Vyriausybės įgaliotos institucijos nustatyta tvarka ir sąlygomis pateikiami Nekilnojamojo turto registro tvarkytojui iki 2022 m. birželio 30 d. Šios teritorijos nuo 2023 m. sausio 1 d. laikytinos Nekilnojamojo turto registro objektais.
15. Nekilnojamojo turto kadastro ir Nekilnojamojo turto registro tvarkytojas, vadovaudamasis šiuo įstatymu, kitą dieną po jo įsigaliojimo dienos Vyriausybės įgaliotos ins […]

### x3071d349b2c
Tool says: a time limit has passed.
Details: terminas 2022-12-31 ankstesnis už priėmimo datą 2023-12-12 | limit: 2022-12-31, adopted: 2023-12-12
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SPECIALIŲJŲ ŽEMĖS NAUDOJIMO SĄLYGŲ ĮSTATYMO NR. XIII-2166 7, 8, 51, 53, 140, 141 STRAIPSNIŲ, 2 IR 4 PRIEDŲ PAKEITIMO IR 142 STRAIPSNIO PRIPAŽINIMO NETEKUSIU GALIOS ĮSTATYMAS

### x82e2465c103
Tool says: a time limit has passed.
Details: terminas 2022-12-31 ankstesnis už priėmimo datą 2023-12-12 | limit: 2022-12-31, adopted: 2023-12-12
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SPECIALIŲJŲ ŽEMĖS NAUDOJIMO SĄLYGŲ ĮSTATYMO NR. XIII-2166 7, 8, 51, 53, 140, 141 STRAIPSNIŲ, 2 IR 4 PRIEDŲ PAKEITIMO IR 142 STRAIPSNIO PRIPAŽINIMO NETEKUSIU GALIOS ĮSTATYMAS

### x5026676bea0
Tool says: a time limit has passed.
Details: terminas 2022-12-31 ankstesnis už priėmimo datą 2023-12-12 | limit: 2022-12-31, adopted: 2023-12-12
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SPECIALIŲJŲ ŽEMĖS NAUDOJIMO SĄLYGŲ ĮSTATYMO NR. XIII-2166 7, 8, 51, 53, 140, 141 STRAIPSNIŲ, 2 IR 4 PRIEDŲ PAKEITIMO IR 142 STRAIPSNIO PRIPAŽINIMO NETEKUSIU GALIOS ĮSTATYMAS

### x5931cf3fee5
Tool says: a time limit has passed.
Details: terminas 2022-12-31 ankstesnis už priėmimo datą 2023-12-12 | limit: 2022-12-31, adopted: 2023-12-12
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SPECIALIŲJŲ ŽEMĖS NAUDOJIMO SĄLYGŲ ĮSTATYMO NR. XIII-2166 7, 8, 51, 53, 140, 141 STRAIPSNIŲ, 2 IR 4 PRIEDŲ PAKEITIMO IR 142 STRAIPSNIO PRIPAŽINIMO NETEKUSIU GALIOS ĮSTATYMAS

### x7dd520f4722
Tool says: a time limit has passed.
Details: terminas 2022-06-30 ankstesnis už priėmimo datą 2023-12-12 | limit: 2022-06-30, adopted: 2023-12-12
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS SPECIALIŲJŲ ŽEMĖS NAUDOJIMO SĄLYGŲ ĮSTATYMO NR. XIII-2166 7, 8, 51, 53, 140, 141 STRAIPSNIŲ, 2 IR 4 PRIEDŲ PAKEITIMO IR 142 STRAIPSNIO PRIPAŽINIMO NETEKUSIU GALIOS ĮSTATYMAS

---

## Lietuvos Respublikos pasipriešinimo 1940-1990 metų okupacijoms dalyvių teisinio statuso pripažinimo ir karių savanorių karinių laipsnių bei apdovanojimų prilygi
Citing article, whole:
2 straipsnis. Karių savanorių karinių ir partizanų laipsnių prilyginimas
sausumos ir karinių oro pajėgų karių laipsniams
>>> 1. Karių savanorių turėti kariniai ir partizanų laipsniai prilyginami šiems Lietuvos Respublikos sausumos ir karinių oro pajėgų karių laipsniams:
>>> Karių savanorių kariniai ir Sausumos ir karinių oro pajėgų
partizanų laipsniai karių laipsniai
eilinis eilinis
grandinis grandinis
>>> jaunesnysis puskarininkis seržantas
puskarininkis vyresnysis seržantas
viršila viršila
jaunesnysis leitenantas leitenantas
leitenantas vyresnysis leitenantas
kapitonas kapitonas
majoras majoras
pulkininkas leitenantas pulkininkas leitenantas
pulkininkas pulkininkas
generolas brigados generolas.
2. Kariams savanoriams dimisijos karių laipsnius Lietuvos gyventojų genocido ir rezistencijos tyrimo centro teikimu tvirtina:
1) nuo eilinio iki pulkininko leitenanto imtinai - krašto apsaugos ministras;
2) pulkininko ir generolo - Respublikos Prezidentas krašto apsaugos ministro teikimu.

### 82c8dbc02ed6
Tool says: the same word twice.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos pasipriešinimo 1940-1990 metų okupacijoms dalyvių teisinio statuso pripažinimo ir karių savanorių karinių laipsnių bei apdovanojimų prilyginimo įstatymas

### 64c71e292066
Tool says: the same word twice.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos pasipriešinimo 1940-1990 metų okupacijoms dalyvių teisinio statuso pripažinimo ir karių savanorių karinių laipsnių bei apdovanojimų prilyginimo įstatymas

### 6d5d2d604db6
Tool says: the same word twice.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos pasipriešinimo 1940-1990 metų okupacijoms dalyvių teisinio statuso pripažinimo ir karių savanorių karinių laipsnių bei apdovanojimų prilyginimo įstatymas

### 50cbdfc30df9
Tool says: the same word twice.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos pasipriešinimo 1940-1990 metų okupacijoms dalyvių teisinio statuso pripažinimo ir karių savanorių karinių laipsnių bei apdovanojimų prilyginimo įstatymas

### c4b2cab05b83
Tool says: the same word twice.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos pasipriešinimo 1940-1990 metų okupacijoms dalyvių teisinio statuso pripažinimo ir karių savanorių karinių laipsnių bei apdovanojimų prilyginimo įstatymas

### b1ddb6e7c4ba
Tool says: the same word twice.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos pasipriešinimo 1940-1990 metų okupacijoms dalyvių teisinio statuso pripažinimo ir karių savanorių karinių laipsnių bei apdovanojimų prilyginimo įstatymas

### 9581fa773542
Tool says: the same word twice.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos pasipriešinimo 1940-1990 metų okupacijoms dalyvių teisinio statuso pripažinimo ir karių savanorių karinių laipsnių bei apdovanojimų prilyginimo įstatymas

---

## Lietuvos Respublikos valstybės herbo, kitų herbų ir herbinių ženklų įstatymas
Citing article, whole:
5 straipsnis. Lietuvos valstybės herbo naudojimas
1. Lietuvos valstybės herbą dokumentų blankuose, herbiniuose antspauduose, antraštiniuose puslapiuose, institucijų ir įstaigų leidiniuose bei iškabose naudoja:
1) Lietuvos Respublikos Seimas, jam atskaitingos valstybės institucijos, Seimo kanceliarija;
2) Respublikos Prezidentas ir Respublikos Prezidento kanceliarija;
3) Lietuvos Respublikos Vyriausybė, Vyriausybės kanceliarija, ministerijos, Vyriausybės įstaigos, įstaigos prie ministerijų, Vyriausybės atstovai ir Vyriausybės įgaliotiniai;
4) Lietuvos Respublikos Konstitucinis Teismas;
5) Lietuvos Respublikos teismai, Nacionalinė teismų administracija;
6) Lietuvos Respublikos generalinė prokuratūra, teritorinės prokuratūros, Lietuvos Respublikos valstybės saugumo departamentas, jo teritorinės įstaigos ir specialios paskirties įstaigos prie Lietuvos Respublikos valstybės saugumo departamento, Lietuvos Respublikos specialiųjų tyrimų tarnyba ir jos teritoriniai padaliniai, Lietuvos Respublikos vadovybės apsaugos tarnyba, Policijos departamentas prie Lietuvos Respublikos vidaus reikalų ministerijos ir kitos policijos įstaigos;
7) Lietuvos Respublikos diplomatinės atstovybės, konsulinės įstaigos ir šių atstovybių bei įstaigų padaliniai, taip pat specialiosios misijos, esančios užsienio valstybėse;
8) Lietuvos heraldikos komisija;
9) valstybinės mokslo, tyrimo ir studijų institucijos bei švietimo įstaigos;
10) savivaldybių, neturinčių nustatyta tvarka patvirtinto savivaldybės herbo, institucijos, savivaldybių institucijoms pavaldžios įstaigos, savivaldybės administracijos padaliniai, valstybės tarnautojai bei darbuotojai;
11) savivaldybių, turinčių nustatyta tvarka patvirtintą savo herbą, administracijos padaliniai, įgyvendinantys valstybines (perduotas savivaldybėms) funkcijas, seniūnai, įstatymų nustatyta tvarka atlikdami notarinius veiksmus ir tvirtindami oficialiesiems testamentams prilyginamus testamentus, kaimo gyvenamųjų vietovių ir miestų, kuriuose nėra civilinės metrikacijos įstaigų, seniūnijų (išskyrus savivaldybių centrų seniūnijas) seniūnai, registruodami mirtis;
12) notarai, antstoliai.
2. Lietuvos valstybės herbas naudojamas:
1) Respublikos Prezidento vėliavoje;
2) Lietuvos kariuomenės, jos pajėgų rūšių, junginių, dalinių, kitų savarankiškų karinių vienetų vėliavose ir štandartuose;
3) Lietuvos Respublikos Konstitucinio Teismo teisėjų ir kitų teismų teisėjų herbiniuose ženkluose, prokuroro herbiniame ženkle;
4) asmens tapatybės kortelėse, pasuose, vairuotojo, valstybės tarnautojo ir kituose oficialiuose pažymėjimuose bei dokumentuose;
5) Lietuvos Respublikos vyriausiosios rinkimų komisijos nustatyta tvarka pastatuose, kuriuose vyksta balsavimas, vykdant rinkimus ir referendumus, taip pat Lietuvos Respublikos vyriausiosios rinkimų komisijos patvirtintuose rinkimų ir referendumų dokumentuose;
6) valstybės sienos ženkluose.
3. Lietuvos valstybės herbas gali būti naudojamas:
1) Lietuvos banko blankų dokumentuose, herbiniame antspaude, iškaboje, antraštiniuose puslapiuose ir leidiniuose;
2) ant pinigų;
3) krašto apsaugos sistemos karių ir statutinių valstybės tarnautojų uniformų skiriamuosiuose ženkluose;
4) ant pašto ženklų;
5) ant motorinių transporto priemonių ir jų priekabų valstybinio registracijos numerio ženklų.
4. Valstybės herbas nuolat iškabintas:
1) Lietuvos Respublikos Seimo posėdžių salėje;
2) Lietuvos Respublikos Vyriausybės posėdžių salėje;
3) Lietuvos Respublikos Konstitucinio Teismo posėdžių salėje;
4) Lietuvos Respublikos Aukščiausiojo Teismo, jo senato ir kitų teismų posėdžių salėse;
5) Lietuvos Respublikos vyriausiosios rinkimų komisijos posėdžių salėje;
6) Lietuvos Respublikos Seimo Pirmininko darbo kabinete;
7) Respublikos Prezidento rezidencijos darbo kabinete;
8) Lietuvos Respublikos Ministro Pirmininko darbo kabinete;
>>> 9) Lietuvos Respublikos Konstitucinio Teismo pirmininko darbo kabinete;
10) Lietuvos Respublikos teismų pirmininkų darbo kabinetuose;
11) Lietuvos Respublikos generalinio prokuroro darbo kabinete;
12) Lietuvos banko valdybos pirmininko darbo kabinete;
13) Lietuvos kariuomenės vado, Gynybos štabo viršininko, kariuomenės pajėgų rūšių ir karinių dalinių vadų darbo kabinetuose;
14) Lietuvos Respublikos diplomatinių atstovybių ir konsulinių įstaigų bei jų padalinių, specialiųjų misijų, esančių užsienio valstybėse, vadovų darbo kabinetuose.
5. Lietuvos Respublikos įstatymuose gali būti numatyta ir kitų juridinių asmenų, turinčių teisę naudoti Lietuvos valstybės herbą, taip pat kitų Lietuvos valstybės herbo naudojimo atvejų.
6. Antspaudų su Lietuvos valstybės herbu apyvartą reglamentuoja Lietuvos Respublikos antspaudų apyvartos įstatymas.

### 228b99c49b1c
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos valstybės herbo, kitų herbų ir herbinių ženklų įstatymas

---

## Lietuvos Respublikos iš valstybės ir savivaldybių biudžetų išlaikomų įstaigų ir akcinės bendrovės "Lietuvos energija" skolų pripažinimo valstybės vidaus skola i
Citing article, whole:
4 straipsnis. Valstybės vidaus skolos nustatymas
1. Biudžetinių įstaigų vadovai privalo iki 1997 m. gruodžio 10 d. pateikti Valstybės kontrolei (iš Lietuvos valstybės biudžeto išlaikomos įstaigos) ir savivaldybių kontrolieriams (iš savivaldybių biudžetų išlaikomos įstaigos) jų vadovaujamų, taip pat pavaldžių įstaigų kreditorių ir debitorių sąrašus, pagrįstus atsiskaitymų pagal 1997 m. sausio 1 d. būklę inventorizavimo duomenimis.
2. Valstybės kontrolė ir savivaldybių kontrolieriai išvadas dėl biudžetinių įstaigų skolų pagrįstumo pateikia Finansų ministerijai iki 1997 m. gruodžio 31 d.
>>> 3. Lietuvos Respublikos Vyriausybė, remdamasi Valstybės kontrolės ir savivaldybių kontrolierių pateiktomis išvadomis dėl biudžetinių įstaigų skolų, susidariusių iki 1997 m. sausio 1 d., pagrįstumo ir Valstybinės energetikos išteklių kainų ir energetinės veiklos kontrolės komisijos išvada dėl akcinės bendrovės “Lietuvos energija” skolos, susidariusios už 1996 m. ketvirtame ketvirtyje lengvatinėmis kainomis tiektą šilumos energiją, ir vadovaudamasi šiuo įstatymu, nustato bendrą valstybės vidaus skolos sumą.

### xa57a97cca2d
Tool says: a time limit has passed.
Details: terminas 1997-01-01 ankstesnis už priėmimo datą 1997-05-20 | limit: 1997-01-01, adopted: 1997-05-20
Adopted / register number of the citing law: Lietuvos Respublikos iš valstybės ir savivaldybių biudžetų išlaikomų įstaigų ir akcinės bendrovės "Lietuvos energija" skolų pripažinimo valstybės vidaus skola ir šios skolos padengimo įstatymas

---

## Lietuvos Respublikos ligos ir motinystės socialinio draudimo įstatymas
Citing article, whole:
16 straipsnis. Teisė gauti motinystės išmoką nėštumo ir gimdymo atostogų laikotarpiu
1. Teisę gauti motinystės išmoką turi asmuo, kuris:
1) yra apdraustas motinystės socialiniu draudimu, išskyrus atvejus, numatytus šio straipsnio 3 dalyje;
>>> 2) įstatymų nustatyta tvarka yra išėjęs jam suteiktų nėštumo ir gimdymo atostogų arba nėštumo ir gimdymo laikotarpiu, išskyrus atvejus, numatytus šio straipsnio [[3 dalyje]];
3) iki pirmosios nėštumo ir gimdymo atostogų dienos turi ne trumpesnį kaip 12 mėnesių per paskutinius 24 mėnesius motinystės socialinio draudimo stažą, išskyrus šio straipsnio 2 dalyje numatytą atvejį.
2. Jeigu apdraustasis asmuo neturi reikiamo motinystės socialinio draudimo stažo, nes stažo skaičiavimo laikotarpiu jam buvo suteiktos vaiko priežiūros atostogos, motinystės socialinio draudimo stažas jam skaičiuojamas iš 24 mėnesių laikotarpio, buvusio iki vaikui, kurio priežiūrai apdraustajam asmeniui suteiktos atostogos, sukako dveji metai.
3. Asmeniui, turinčiam šio straipsnio 1 dalyje nurodytą motinystės socialinio draudimo stažą ir per 24 mėnesius iki pirmosios nėštumo ir gimdymo atostogų dienos tapusiam neapdraustu asmeniu (pasibaigus darbo sutarčiai, jį atleidus iš tarnybos, jam nutraukus individualią ar kitą veiklą, sporto, atlikėjo veiklą arba pasibaigus draudimui pagal autorinę sutartį, taip pat Valstybinio socialinio draudimo įstatymo 5 straipsnio 2 dalies antrajame sakinyje nurodytiems asmenims sustabdžius veiklą ir apie tai informavus mokesčių administratorių centrinio mokesčių administratoriaus nustatyta tvarka ar įgijus likviduojamo ar bankrutuojančio asmens statusą), motinystės išmoka mokama šio įstatymo 17 straipsnyje nustatyta tvarka. Motinystės išmoka asmeniui, turinčiam šio straipsnio 1 dalyje nurodytą motinystės socialinio draudimo stažą, taip pat skiriama, jeigu nėštumo ir gimdymo atostogos prasideda prieš tai gimusio, globojamo ar įvaikinto vaiko auginimo iki 3 metų laikotarpiu.
Nr. KT23-N13/2018, 2018-12-19, paskelbta TAR 2018-12-19, i. k. 2018-20843
4. Pagrindas skirti motinystės išmoką nėštumo ir gimdymo atostogų laikotarpiu yra nėštumo ir gimdymo atostogų pažymėjimas, išduotas pagal sveikatos apsaugos ministro ir socialinės apsaugos ir darbo ministro patvirtintas Elektroninių nedarbingumo pažymėjimų bei elektroninių nėštumo ir gimdymo atostogų pažymėjimų išdavimo taisykles, arba darbdavio suteiktos 14 kalendorinių dienų nėštumo ir gimdymo atostogos pagal Darbo kodekso 132 straipsnio 1 dalį ar 30 kalendorinių dienų atostogos pagal Darbo kodekso 132 straipsnio 2 dalį.
4^1. Įmotėms, kurioms darbdavys suteikė 30 kalendorinių dienų atostogas pagal Darbo kodekso 132 straipsnio 2 dalį, motinystės išmoka skiriama mutatis mutandis taikant šio įstatymo 19 ir 21 straipsnių nuostatas. Šios dalies nuostatos mutatis mutandis taikomos neturinčioms darbo ar tarnybos santykių įmotėms.
5. Nėščiai moteriai, neturinčiai teisės gauti motinystės išmokos iš Valstybinio socialinio draudimo fondo lėšų, mokama vienkartinė išmoka nėščiai moteriai pagal Lietuvos Respublikos išmokų vaikams įstatymą.

### e049f0640a6c
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 16 str. 1 d. 2 p. siunčia į 16 str. 3 d., o 16 str. 3 d. ( ligos ir motinystės socialinio draudimo įstatymas) siunčia atgal į 16 str. 1 d.
Reference: „3 dalyje“ at 16 str. 1 d. 2 p.
The other provision (16 str. 3 d.): Asmeniui, turinčiam šio straipsnio 1 dalyje nurodytą motinystės socialinio draudimo stažą ir per 24 mėnesius iki pirmosios nėštumo ir gimdymo atostogų dienos tapusiam neapdraustu asmeniu (pasibaigus darbo sutarčiai, jį atleidus iš tarnybos, jam nutraukus individualią ar kitą veiklą, sporto, atlikėjo veiklą arba pasibaigus draudimui pagal autorinę sutartį, taip pat Valstybinio socialinio draudimo įstatymo 5 straipsnio 2 dalies antrajame sakinyje nurodytiems asmenims sustabdžius veiklą ir apie tai
Adopted / register number of the citing law: Lietuvos Respublikos ligos ir motinystės socialinio draudimo įstatymas

---

## Lietuvos Respublikos gyventojų pajamų mokesčio įstatymas
Citing article, whole:
23 straipsnis. Pajamų mokesčio iš A klasės pajamų apskaičiavimo, išskaičiavimo ir sumokėjimo tvarka
1. Nuolatinis Lietuvos gyventojas, Lietuvos vienetas, nuolatinė buveinė arba nenuolatinis Lietuvos gyventojas, vykdantis individualią veiklą per nuolatinę bazę, kaip mokestį išskaičiuojantys asmenys išmokėdami išmokas, pagal mokesčio mokėjimo tvarką priskiriamas gyventojo A klasės pajamoms, privalo apskaičiuoti, išskaičiuoti ir sumokėti į biudžetą šio Įstatymo nustatytą pajamų mokestį, jeigu šios išmokos pagal šio Įstatymo nuostatas nėra priskiriamos neapmokestinamosioms pajamoms. Jei su darbo santykiais arba jų esmę atitinkančiais santykiais susijusios išmokos už atitinkamą mokestinio laikotarpio mėnesį mokamos dalimis, tai pajamų mokestis išskaičiuojamas išmokant paskutinę šios išmokos dalį (nuo bendros už tą mėnesį išmokėtų dalių sumos), išskyrus su darbo santykiais arba jų esmę atitinkančiais santykiais susijusias išmokas, išmokamas už atitinkamo mokestinio laikotarpio gruodžio mėnesį, kai pajamų mokestis turi būti apskaičiuotas nuo per tą mėnesį išmokėtų dalių sumos, jeigu paskutinė išmokos dalis bus išmokėta vėliau negu to mėnesio paskutinę dieną. Jeigu paskutinė su darbo santykiais arba jų esmę atitinkančiais santykiais susijusi išmokos už atitinkamą mokestinio laikotarpio mėnesį dalis neišmokėta per 10 darbo dienų tam mėnesiui pasibaigus, tai pajamų mokestis turi būti apskaičiuotas nuo per tą mėnesį išmokėtų dalių sumos.
2. Kai gyventojas pateikia laisvos formos prašymą mokestį išskaičiuojančiam asmeniui dėl NPD taikymo ir pagal šio Įstatymo 20 straipsnio nuostatas tokiam gyventojui mokestiniu laikotarpiu gali būti taikomas NPD, tai jam priklausantį NPD mokestį išskaičiuojantis asmuo atima skaičiuodamas apmokestinamąsias su darbo santykiais arba jų esmę atitinkančiais santykiais susijusias pajamas šio Įstatymo 20 straipsnio nustatyta tvarka.
3. Nuolatinis Lietuvos gyventojas, Lietuvos vienetas, nuolatinė buveinė arba nenuolatinis Lietuvos gyventojas, vykdantis individualią veiklą per nuolatinę bazę, kaip mokestį išskaičiuojantys asmenys nuo išmokų, pagal mokesčio mokėjimo tvarką priskiriamų gyventojo A klasės pajamoms, išmokėtų iki atitinkamo mokestinio laikotarpio mėnesio 15 dienos, išskaičiuotą pajamų mokestį privalo sumokėti į biudžetą iki to paties mėnesio 15 dienos, o nuo išmokų, išmokėtų po atitinkamo mokestinio laikotarpio mėnesio 15 dienos, išskaičiuotas pajamų mokestis turi būti sumokėtas iki to paties mėnesio paskutinės dienos.
>>> 4. Jei mokestį išskaičiuojantis asmuo su darbo santykiais arba jų esmę atitinkančiais santykiais susijusias išmokas už atitinkamą mokestinio laikotarpio mėnesį moka dalimis ir per tą atitinkamo mokestinio laikotarpio mėnesį išmoka visą išmoką, tai šio straipsnio 1 dalyje nustatyta tvarka išskaičiuotą pajamų mokestį mokestį išskaičiuojantis asmuo privalo sumokėti į biudžetą iki to mėnesio 15 dienos (jeigu paskutinė išmokos dalis išmokėta iki to mėnesio 15 dienos) arba iki to mėnesio paskutinės dienos (jeigu paskutinė išmokos dalis išmokėta po to mėnesio 15 dienos).
>>> 5. Jei mokestį išskaičiuojantis asmuo su darbo santykiais arba jų esmę atitinkančiais santykiais susijusias išmokas už atitinkamą mokestinio laikotarpio mėnesį moka dalimis ir paskutinė išmokos dalis išmokėta per mėnesio, einančio po mėnesio, už kurį mokamos su darbo santykiais arba jų esmę atitinkančiais santykiais susijusios pajamos, 10 darbo dienų, tai šio straipsnio 1 dalyje nustatyta tvarka išskaičiuotą pajamų mokestį mokestį išskaičiuojantis asmuo privalo sumokėti į biudžetą iki mėnesio, kurį išmokėta paskutinė išmokos dalis, 15 dienos, išskyrus su darbo santykiais arba jų esmę atitinkančiais santykiais susijusias išmokas, išmokamas už atitinkamo mokestinio laikotarpio gruodžio mėnesį, kai pajamų mokestis nuo per tą mėnesį išmokėtų dalių sumos turi būti sumokėtas į biudžetą iki atitinkamo mokestinio laikotarpio gruodžio mėnesio paskutinės dienos, jeigu paskutinė išmokos dalis išmokėta vėliau negu to mėnesio paskutinę dieną.
>>> 6. Jei mokestį išskaičiuojantis asmuo su darbo santykiais arba jų esmę atitinkančiais santykiais susijusias išmokas už atitinkamą mokestinio laikotarpio mėnesį moka dalimis ir paskutinė išmokos dalis neišmokėta per mėnesio, einančio po mėnesio, už kurį mokamos su darbo santykiais arba jų esmę atitinkančiais santykiais susijusios pajamos, 10 darbo dienų, tai laikoma, kad šio straipsnio 1 dalyje nustatyta tvarka išskaičiuotą pajamų mokestį mokestį išskaičiuojantis asmuo privalėjo sumokėti į biudžetą iki mėnesio, už kurį mokamos su darbo santykiais arba jų esmę atitinkančiais santykiais susijusios pajamos, 15 dienos (jeigu paskutinė išmoka išmokėta iki to mėnesio 15 dienos) arba iki to mėnesio paskutinės dienos (jeigu paskutinė išmoka išmokėta po to mėnesio 15 dienos).
7. Apskaičiuojant pajamų mokestį nuo išmokamos išmokos, pagal pajamų mokesčio mokėjimo tvarką priskiriamos gyventojo A klasės pajamoms, šio Įstatymo 6 straipsnyje nustatyti tarifai taikomi atsižvelgiant tik į tos išmokamos išmokos dydį. Kai išmokos, pagal pajamų mokesčio mokėjimo tvarką priskiriamos gyventojo A klasės pajamoms, iš to paties mokestį išskaičiuojančio asmens gaunamos periodiškai, gyventojo prašymu mokestį išskaičiuojantis asmuo šio Įstatymo 6 straipsnyje nustatytus tarifus taiko, atsižvelgdamas į bendrą per mokestinį laikotarpį gyventojui to išskaičiuojančio asmens išmokėtą ir (ar) planuojamą išmokėti išmokų sumą.

### 331141347925
Tool says: the same word twice.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos gyventojų pajamų mokesčio įstatymas

### 000a61d941f2
Tool says: the same word twice.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos gyventojų pajamų mokesčio įstatymas

### dfd1ec46c428
Tool says: the same word twice.
Details: 
Adopted / register number of the citing law: Lietuvos Respublikos gyventojų pajamų mokesčio įstatymas

---

## Lietuvos Respublikos tautinio paveldo produktų įstatymas
Citing article, whole:
14 straipsnis. Tautinio paveldo produktų sertifikavimas ir ženklinimas
1. Kaip tautinio paveldo produktai gali būti sertifikuojami prie I grupės priskirti tradiciniai gaminiai, prie II grupės priskirti tradicinių veislių augalai, gyvūnai ar jų produktai, gamtos gėrybių produktai, taip pat prie III grupės priskirtos tradicinės paslaugos, tradicinės mugės, atitinkančios šio straipsnio 2–7 dalyse nustatytus reikalavimus ir žemės ūkio ministro tvirtinamą tautinio paveldo produktų, būdingų Lietuvos etnografiniam regionui ar konkrečiai vietovei, specifikaciją.
2. Kaip tautinio paveldo produktai sertifikuojami tradiciniai gaminiai, jeigu jie atitinka:
1) šiuos istoriškumo kriterijus:
a) tradiciniai gaminiai gaminami ir (arba) tradicinis amatas perduodamas iš kartos į kartą;
>>> b) tradiciniai gaminiai buvo gaminami ir (arba) tradiciniu amatu buvo verčiamasi iki 1925 m. gruodžio 31 d.;
2) vieną iš šių kilmės (paplitimo) reikalavimų:
a) tradiciniai gaminiai gaminami ir (arba) tradiciniu amatu verčiamasi visoje Lietuvoje ar Lietuvos etnografiniame regione (-uose);
b) tradiciniai gaminiai gaminami ir (arba) tradiciniu amatu verčiamasi konkrečioje vietovėje ir yra tai patvirtinanti istorinė archyvinė medžiaga;
3) vieną iš šių gamybos ar organizavimo būdo reikalavimų:
a) tradiciniai gaminiai pagaminti naudojant rankų darbą ir (arba) senąsias gamybos technologijas ir tradicines žaliavas;
b) tradiciniai gaminiai pagaminti naudojant naujas gamybos technologijas, kurios nepakeičia gaminio gamybos būdo, receptūros ir unikalių savybių, ir tradicines žaliavas.
>>> 3. Kaip tautinio paveldo produktai sertifikuojami tradicinių veislių augalai. Tradicinėmis augalų veislėmis pripažįstamos veislės, pradėtos auginti iki 1925 m. gruodžio 31 d. ir augintos ne mažiau kaip 50 metų.
4. Kaip tautinio paveldo produktai sertifikuojami tradicinių veislių gyvūnai. Tradicinėmis gyvūnų veislėmis pripažįstamos veislės, kurios yra saugotinos pagal žemės ūkio ministro tvirtinamą Lietuvos ūkinių gyvūnų genetinių išteklių išsaugojimo programą ir kurių visų organizmo paveldėtų faktorių visuma susiformavo dėl selekcijos, aplinkos, laiko sąveikos ir išlaikė veislės susiformavimo pradžioje turėtą genotipą.
5. Kaip tautinio paveldo produktai sertifikuojami tradicinių veislių augalų, gyvūnų produktai ir gamtos gėrybių produktai, jeigu jie atitinka šiuos reikalavimus:
1) jie gauti ir (arba) pagaminti pagal šio straipsnio 2 dalies 3 punkto reikalavimus;
2) jie gauti ir (arba) pagaminti naudojant tradicinį rinkimo, ruošimo, saugojimo ir pateikimo būdą.
6. Kaip tautinio paveldo produktai sertifikuojamos tradicinės paslaugos, jeigu jos atitinka šiuos istoriškumo reikalavimus:
1) tradicinė paslauga teikiama iš kartos į kartą;
>>> 2) tradicinė paslauga buvo teikiama iki 1925 m. gruodžio 31 d.;
3) tradicinė paslauga yra žinoma kaip etninės kultūros gyvoji tradicija.
7. Kaip tautinio paveldo produktai sertifikuojamos tradicinės mugės, jeigu jos atitinka šiuos reikalavimus:
>>> 1) tradicinė mugė vyko iki 1940 m. gruodžio 31 d., ir tai patvirtinama renginio dokumentine medžiaga ar atitiktį tradicijai patvirtinančiais archyviniais įrašais;
2) daugiau kaip pusė tradicinėje mugėje parduodamų gaminių ir teikiamų paslaugų yra tautinio paveldo produktai;
3) tradicinės mugės pagrindinis tikslas – tautinio paveldo produktų realizavimas ir tradicinių amatų demonstravimas.
8. Sertifikuojamas tradicinio amatininko tautinio paveldo produktas gali būti priskiriamas prie A arba B kategorijos tautinio paveldo produktų vadovaujantis šio įstatymo 12 straipsnio nuostatomis.
9. Sertifikuojamas juridinio asmens ar jo padalinio tautinio paveldo produktas, išskyrus tradicinę mugę, tradicinės veislės augalą ar gyvūną, priskiriamas prie B kategorijos tautinio paveldo produktų, nepriklausomai nuo to, kokios kategorijos tautinio paveldo produkto sertifikatas išduotas tradiciniam amatininkui – juridinio asmens ar jo padalinio dalyviui, vadovui arba darbuotojui.
10. Sertifikuojant juridinio asmens ar jo padalinio tradicinę mugę, tradicinės veislės augalą ar gyvūną, šio straipsnio 9 dalies nuostata netaikoma ir tradicinė mugė, tradicinės veislės augalas, gyvūnas priskiriami prie A kategorijos tautinio paveldo produktų.
11. Tautinio paveldo produktai privalo būti ženklinami žemės ūkio ministro nustatyta tvarka.

### xb496b8df37b
Tool says: a time limit has passed.
Details: terminas 1925-12-31 ankstesnis už priėmimo datą 2007-06-26 | limit: 1925-12-31, adopted: 2007-06-26
Adopted / register number of the citing law: Lietuvos Respublikos tautinio paveldo produktų įstatymas

### xe70b70dba29
Tool says: a time limit has passed.
Details: terminas 1925-12-31 ankstesnis už priėmimo datą 2007-06-26 | limit: 1925-12-31, adopted: 2007-06-26
Adopted / register number of the citing law: Lietuvos Respublikos tautinio paveldo produktų įstatymas

### x63a58986c01
Tool says: a time limit has passed.
Details: terminas 1925-12-31 ankstesnis už priėmimo datą 2007-06-26 | limit: 1925-12-31, adopted: 2007-06-26
Adopted / register number of the citing law: Lietuvos Respublikos tautinio paveldo produktų įstatymas

### xdc7d4dd2ef7
Tool says: a time limit has passed.
Details: terminas 1940-12-31 ankstesnis už priėmimo datą 2007-06-26 | limit: 1940-12-31, adopted: 2007-06-26
Adopted / register number of the citing law: Lietuvos Respublikos tautinio paveldo produktų įstatymas

---

## Lietuvos Respublikos Lietuvos šaulių sąjungos įstatymas
Citing article, whole:
56 straipsnis. LŠS turtas
¶1 LŠS turtą sudaro:
>>> 1) valstybės ar savivaldybių institucijų sprendimais grąžinti išlikę LŠS nekilnojamieji daiktai, kuriuos ji nuosavybės teise turėjo iki 1940 m. birželio 15 d.;
2) LŠS lėšos ir už jas įsigytas turtas;
3) dovanotas LŠS turtas;
4) pagal testamentą kaip palikimas gautas turtas;
5) kitais teisėtais būdais įgytas turtas.

### x7fb6e230331
Tool says: a time limit has passed.
Details: terminas 1940-06-15 ankstesnis už priėmimo datą 1997-07-02 | limit: 1940-06-15, adopted: 1997-07-02
Adopted / register number of the citing law: Lietuvos Respublikos Lietuvos šaulių sąjungos įstatymas

---

## LIETUVOS RESPUBLIKOS PAREIGŪNŲ IR KARIŲ VALSTYBINIŲ PENSIJŲ ĮSTATYMO NR. I-693 12, 13, 14, 15 IR 16 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS
Citing article, whole:
5 straipsnis. 16 straipsnio pakeitimas
¶1 Pakeisti 16 straipsnio 3 dalies 8 punktą ir jį išdėstyti taip:
>>> ¶2 „8) mokymosi aukštosiose, specialiosiose vidurinėse, aukštesniosiose Lietuvos Respublikos policijos (vidaus reikalų), saugumo ir karo bei analogiškose kitų užsienio valstybių mokyklose laikas. Į tarnybos laiką pensijai skirti taip pat įskaitoma pusė mokymosi kitose aukštosiose, aukštesniosiose ir specialiosiose vidurinėse mokyklose laiko, jeigu tarp mokslo baigimo ir stojimo į tarnybą nepraėję 3 mėnesiai. Į 3 mėnesių terminą neįskaičiuojamas ligos, nėštumo ir gimdymo atostogų (moterims, kurios neturėjo teisės į nėštumo ir gimdymo atostogas, – laikotarpis, apimantis 70 kalendorinių dienų iki gimdymo ir 56 kalendorines dienas po gimdymo (komplikuoto gimdymo atveju arba gimus dviem ar daugiau vaikų – 70 kalendorinių dienų), taip pat iki 1995 m. sausio 1 d. prievolės būdu atliktos tikrosios krašto apsaugos tarnybos ar dalyvavimo kariniuose mokymuose laikas.“

### x5c64ffb06f8
Tool says: a time limit has passed.
Details: terminas 1995-01-01 ankstesnis už priėmimo datą 2017-12-07 | limit: 1995-01-01, adopted: 2017-12-07
Adopted / register number of the citing law: LIETUVOS RESPUBLIKOS PAREIGŪNŲ IR KARIŲ VALSTYBINIŲ PENSIJŲ ĮSTATYMO NR. I-693 12, 13, 14, 15 IR 16 STRAIPSNIŲ PAKEITIMO ĮSTATYMAS

---

## Lietuvos Respublikos valstybinių pensijų įstatymas
Citing article, whole:
5 straipsnis. Teisė į pirmojo laipsnio valstybines pensijas arba antrojo laipsnio valstybines pensijas ir šių valstybinių pensijų skyrimo ir mokėjimo sąlygos
1. Teisę į pirmojo laipsnio valstybines pensijas turi:
1) asmenys, kuriems pagal Lietuvos Respublikos pasipriešinimo 1940–1990 metų okupacijoms dalyvių teisinio statuso įstatymą pripažintas kario savanorio teisinis statusas;
2) asmenys, kuriems paskirta Lietuvos nacionalinė kultūros ir meno premija arba Lietuvos nacionalinė literatūros, meno ir architektūros premija;
>>> 3) asmenys, ėję Lietuvos Respublikos Seimo Pirmininko, Lietuvos Respublikos Ministro Pirmininko, Lietuvos Respublikos Konstitucinio Teismo pirmininko, Lietuvos Aukščiausiojo Teismo pirmininko pareigas;
4) asmenys, kurie yra olimpinių žaidynių čempionai, paralimpinių žaidynių čempionai, kurčiųjų žaidynių čempionai (aukso medalių laimėtojai).
2. Teisę į antrojo laipsnio valstybines pensijas turi:
1) motina (įmotė) arba tėvas (įtėvis), išauginę (vaikų mirties atveju – ne mažiau kaip iki 8 metų) 5 ar daugiau vaikų (įvaikių), (toliau kartu – daugiavaikiai motina arba tėvas);
2) asmenys, kuriems suteiktas garbės donoro vardas;
3) asmenys, kuriems pagal Pasipriešinimo 1940–1990 metų okupacijoms dalyvių statuso įstatymą pripažintas laisvės kovų dalyvio teisinis statusas;
4) olimpinių žaidynių prizininkai, paralimpinių žaidynių prizininkai, kurčiųjų žaidynių prizininkai (sidabro, bronzos medalių laimėtojai), olimpinių sporto šakų pasaulio čempionai, į paralimpinių ar kurčiųjų žaidynių programą įtrauktos sporto šakos rungties pasaulio čempionai (aukso medalių laimėtojai).
3. Pirmojo laipsnio valstybinės pensijos ir antrojo laipsnio valstybinės pensijos skiriamos ir mokamos teisę į jas turintiems asmenims, jeigu jie yra Lietuvos Respublikos piliečiai ir yra sukakę Socialinio draudimo pensijų įstatyme nustatytą senatvės pensijos amžių (toliau – senatvės pensijos amžius) arba pripažinti netekusiais 60 ar daugiau procentų dalyvumo (iki 2023 m. gruodžio 31 d. – netekusiais 60 ar daugiau procentų darbingumo; iki 2005 m. birželio 30 d. – I ar II grupės invalidais).

### ddf69c17148e
Tool says: an institution that no longer exists is named.
Details: Minima institucija „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“, kuri paskutinį teisės aktą registre priėmė 2013-12-04
Register: „Lietuvos Respublikos Konstitucinio Teismo pirmininkas“ adopted 583 acts, the first 2003-11-10, the last 2013-12-04.
Adopted / register number of the citing law: Lietuvos Respublikos valstybinių pensijų įstatymas

---

## Lietuvos Respublikos socialinės paramos mokiniams įstatymas
Citing article, whole:
6 straipsnis. Pajamų socialinei paramai mokiniams gauti apskaičiavimas
1. Vidutinės pajamos vienam asmeniui apskaičiuojamos:
1) pagal 3 kalendorinių mėnesių iki kreipimosi dėl socialinės paramos mokiniams mėnesio pajamas, nustatytas Piniginės socialinės paramos nepasiturintiems gyventojams įstatymo 17 straipsnyje;
>>> 2) pagal kreipimosi dėl socialinės paramos mokiniams mėnesio pajamas, jeigu bent vieno iš bendrai gyvenančių asmenų arba vieno gyvenančio asmens pajamų šaltinis ar bendrai gyvenančių asmenų sudėtis, palyginti su 3 praėjusiais kalendoriniais mėnesiais, pasikeitė, išskyrus šio straipsnio [[2 dalyje]] nurodytus atvejus.
2. Jeigu per 3 kalendorinius mėnesius, praėjusius iki kreipimosi dėl socialinės paramos mokiniams mėnesio, buvo gauta vienkartinė išmoka (premija, vienkartinė netekto darbingumo kompensacija, išeitinė išmoka ir kitos faktiškai gautos vienkartinės pajamos, išskyrus kompensaciją už nepanaudotas atostogas) ar iš karto už 2 ir daugiau kalendorinių mėnesių išmokėtos kas mėnesį gaunamos išmokos, vidutinės pajamos vienam asmeniui apskaičiuojamos šio straipsnio 1 dalies 1 punkte nustatyta tvarka.
3. Jeigu kreipimosi dėl mokinių nemokamo maitinimo mėnesį bent vieno iš bendrai gyvenančių asmenų arba vieno gyvenančio asmens pajamų šaltinis ar bendrai gyvenančių asmenų sudėtis, palyginti su 3 praėjusiais kalendoriniais mėnesiais, pasikeitė, išskyrus šio straipsnio 2 dalyje nurodytus atvejus, mokiniams nemokamas maitinimas skiriamas pagal praėjusio mėnesio iki kreipimosi dėl mokinių nemokamo maitinimo mėnesio pajamas ir teikiamas, kol bus pateikta informacija apie kreipimosi mėnesio pajamas ir priimtas naujas sprendimas dėl nemokamo maitinimo skyrimo, bet ne ilgiau kaip 2 mėnesius nuo užpildyto socialinės apsaugos ir darbo ministro patvirtintos formos prašymo-paraiškos gauti socialinę paramą mokiniams (toliau – patvirtintas prašymas-paraiška) pateikimo dienos.
4. Jeigu bendrai gyvenantys asmenys ar vienas gyvenantis asmuo gauna piniginę socialinę paramą pagal Piniginės socialinės paramos nepasiturintiems gyventojams įstatymą, vidutinės pajamos vienam asmeniui apskaičiuojamos pagal pajamas, kurios paskutinį kartą buvo nurodytos skiriant piniginę socialinę paramą, įskaitant paskirtos socialinės pašalpos dydį, išskyrus papildomai paskirtos socialinės pašalpos dydį, ir neįskaitant būsto šildymo išlaidų, geriamojo vandens išlaidų ir karšto vandens išlaidų kompensacijų dydžio.

### 27f6a820f4f1
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 6 str. 1 d. 2 p. siunčia į 6 str. 2 d., o 6 str. 2 d. ( socialinės paramos mokiniams įstatymas) siunčia atgal į 6 str. 1 d. 1 p.
Reference: „2 dalyje“ at 6 str. 1 d. 2 p.
The other provision (6 str. 2 d.): Jeigu per 3 kalendorinius mėnesius, praėjusius iki kreipimosi dėl socialinės paramos mokiniams mėnesio, buvo gauta vienkartinė išmoka (premija, vienkartinė netekto darbingumo kompensacija, išeitinė išmoka ir kitos faktiškai gautos vienkartinės pajamos, išskyrus kompensaciją už nepanaudotas atostogas) ar iš karto už 2 ir daugiau kalendorinių mėnesių išmokėtos kas mėnesį gaunamos išmokos, vidutinės pajamos vienam asmeniui apskaičiuojamos šio straipsnio 1 dalies 1 punkte nustatyta tvarka.
Adopted / register number of the citing law: Lietuvos Respublikos socialinės paramos mokiniams įstatymas

---

## Lietuvos Respublikos pensijų kaupimo įstatymas
Citing article, whole:
5 straipsnis. Dalyvio teisės
1. Dalyvis turi teisę:
1) rinktis kitą negu jo gimimo datą atitinkantį tikslinės grupės pensijų fondą ar kitą pensijų kaupimo bendrovę;
2) gauti iš pensijų kaupimo bendrovės informaciją apie jo pensijos sąskaitoje įrašytus pensijų fondo vienetus ir jų vertę, lėšų investavimo strategiją ir pagal ją gautą investicinę grąžą, pensijų kaupimo bendrovės ir pensijų fondo audito išvadą ir kitą šiame įstatyme nustatytą informaciją;
3) sustabdyti pensijų įmokų pervedimus į pensijos sąskaitą šio įstatymo 13 straipsnyje nustatyta tvarka;
4) gauti šiame įstatyme nustatytas pensijų išmokas pagal savo vardu pensijų fonde sukaupto pensijų turto dydį;
5) gauti savo vardu pensijų fonde sukauptą pensijų turtą šio įstatymo 4 straipsnio 8 dalies 5 punkte nustatytu pagrindu;
>>> 6) vieną kartą per visą dalyvavimo pensijų kaupime laikotarpį gauti 25 procentų dydžio savo vardu pensijų fonde sukaupto pensijų turto dalį, bet ne didesnę kaip paties dalyvio lėšomis įmokėtų šio įstatymo 8 straipsnio 1 dalyje nustatyto dydžio pensijų įmokų sumą, šio įstatymo [[29^1 straipsnio 4 dalyje]] nustatyta tvarka (toliau – turto dalies išmokėjimas);
7) iki senatvės pensijos amžiaus sukakties dienos likus 5 ar mažiau metų, kreiptis dėl turto išmokėjimo priešpensinio amžiaus asmeniui ir gauti išmoką iš savo vardu pensijų fonde sukaupto pensijų turto šio įstatymo 29^1 straipsnio 5 dalyje nustatyta tvarka;
8) šio įstatymo nustatyta tvarka nukelti pensijų išmokos mokėjimo pradžią;
9) testamentu palikti jam priklausančią pensijų turto dalį;
10) kitas šiame ir kituose įstatymuose, standartinėse pensijų fondų taisyklėse ir pensijų kaupimo sutartyje nustatytas teises.
Nr. KT21-N3/2024, 2024-03-07, paskelbta TAR 2024-03-07, i. k. 2024-04342
2. Šio straipsnio 1 dalyje nustatytas teises dalyvis turi ir tuo atveju, kai jo vardu nemokamos pensijų įmokos.

### 84c6a417b29a
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 5 str. 1 d. 6 p. siunčia į 29^1 str. 4 d., o 29^1 str. 4 d. ( pensijų kaupimo įstatymas) siunčia atgal į 5 str. 1 d. 6 p.
Reference: „29^1 straipsnio 4 dalyje“ at 5 str. 1 d. 6 p.
The other provision (29^1 str. 4 d.): VSDF valdybai pateikus informaciją, kad dalyvis jo dalyvavimo pensijų kaupime laikotarpiu yra pasinaudojęs šio įstatymo 5 straipsnio 1 dalies 6 punkte nustatyta turto dalies išmokėjimo teise, pensijų kaupimo bendrovė šio straipsnio 6 dalyje nustatyta tvarka priima sprendimą neišmokėti turto dalies ir apie šį sprendimą informuoja dalyvį.
Adopted / register number of the citing law: Lietuvos Respublikos pensijų kaupimo įstatymas

---

## Lietuvos Respublikos žemės reformos įstatymas
Citing article, whole:
7 straipsnis. Valstybinės žemės suteikimas nuosavybėn neatlygintinai
1. Žemė Vyriausybės nustatyta tvarka suteikiama nuosavybėn neatlygintinai Lietuvos Respublikos piliečiams:
1) išsikeliantiems iš savininkams grąžinamų gyvenamųjų namų, - žemės sklypai individualiai statybai;
2) kurių šeimos buvo įkeldintos į Lietuvos Respublikos teritoriją po 1939 metų iš nuosavybės teise turėtų ūkių Lenkijos ir Vokietijos tuometinėse teritorijose, - žemės sklypai pagal šio įstatymo 10 straipsnyje nustatytą eilę žemei įsigyti, bet ne didesnio ploto, negu šie asmenys turėjo žemės nuosavybės teise arba gavo naudotis įkeldinant juos į Lietuvos Respublikos teritoriją, ir ne didesni kaip 150 ha bendro ploto.
3) činšo teise naudojantiems žemę miestuose.
>>> 2. Religinėms bendrijoms, bendruomenėms ir centrams, kurie veikė iki 1940 m. liepos 21 d., o jų nekilnojamasis turtas pagal TSRS (LTSR) įstatymus buvo nacionalizuotas ar kitaip neteisėtai nusavintas, ir kurie nuosavybės teise turi pastatų ir kitų statinių, Vyriausybės nustatyta tvarka suteikiami nuosavybėn neatlygintinai jų naudojami šiems pastatams ir kitiems statiniams eksploatuoti teritorijų planavimo dokumentuose ar žemės valdos projektuose nustatytų ribų žemės sklypai.
Lietuvos Respublikos Konstitucinis Teismas, Nutarimas
2006-05-12, Žin., 2006, Nr. 54-1965 (2006-05-16)

### x8b37e998c1c
Tool says: a time limit has passed.
Details: terminas 1940-07-21 ankstesnis už priėmimo datą 1991-07-25 | limit: 1940-07-21, adopted: 1991-07-25
Adopted / register number of the citing law: Lietuvos Respublikos žemės reformos įstatymas

---

## Lietuvos Respublikos Europos darbo tarybų įstatymas
Citing article, whole:
7 straipsnis. Darbuotojų skaičiaus nustatymo tvarka
1. Europos Sąjungos įmonės darbuotojų Lietuvos Respublikoje skaičius nustatomas sudedant visų darbo santykiais su ta įmone ir visais Lietuvos Respublikoje veikiančiais tos įmonės padaliniais susijusių asmenų skaičių. Europos Sąjungos įmonių grupės darbuotojų Lietuvos Respublikoje skaičius apskaičiuojamas sudedant visų darbo santykiais su Europos Sąjungos įmonių grupės įmone, kurios buveinė yra Lietuvos Respublikoje, ir su Lietuvos Respublikoje veikiančiais jos ir kitų grupės įmonių padaliniais susijusių asmenų skaičių.
2. Jeigu Europos Sąjungos įmonės ar Europos Sąjungos įmonių grupės kontroliuojančiosios įmonės buveinė yra ne Lietuvos Respublikoje, Europos Sąjungos įmonės ar Europos Sąjungos įmonių grupės darbuotojų skaičius Lietuvos Respublikoje nustatomas sudedant visų darbo santykiais su Lietuvos Respublikoje veikiančiais tos įmonės padaliniais ar su Lietuvos Respublikoje buveinę turinčiomis Europos Sąjungos įmonių grupės įmonėmis ir Lietuvos Respublikoje veikiančiais šių įmonių padaliniais susijusių asmenų skaičių. Ta pati tvarka taikoma ir nustatant Lietuvos Respublikoje veikiančio Europos Sąjungos įmonės padalinio darbuotojų skaičių.
>>> 3. Nustatant darbuotojų skaičių šio straipsnio 1 ar 2 dalyje nustatyta tvarka, imamas paskutinių dvejų metų darbuotojų skaičiaus vidurkis, skaičiuojant atitinkamai nuo šio įstatymo 14 straipsnio 2 dalyje nurodyto pareiškimo gavimo arba nuo šio įstatymo [[12 straipsnyje]] nurodyto darbuotojų atstovų reikalavimo gavimo. Nustatant darbuotojų skaičių, neatsižvelgiama į jų darbo stažą toje įmonėje ar padalinyje ir į tai, ar darbuotojas dirba visą darbo dieną.
4. Nustatant darbuotojų Lietuvos Respublikoje skaičių, neįskaitomi darbuotojai, kurie darbuotojų skaičiaus nustatymo dieną yra išėję vaiko priežiūros atostogų.
5. Europos Sąjungos įmonės, jos padalinio, taip pat Europos Sąjungos įmonių grupės, jos įmonės ar padalinio darbuotojų skaičius kitoje valstybėje narėje nustatomas pagal tos kitos valstybės narės teisės aktus ir (arba) nusistovėjusią tvarką.
6. Bendras Europos Sąjungos įmonės ar Europos Sąjungos įmonių grupės darbuotojų valstybėse narėse skaičius gaunamas sudedant darbuotojų Lietuvos Respublikoje skaičių ir darbuotojų kiekvienoje kitoje valstybėje narėje skaičių.
ANTRASIS SKIRSNIS
DARBUOTOJŲ INFORMAVIMO IR KONSULTAVIMO PAGRINDAI

### 503f07f1401f
Tool says: two provisions refer to each other in a circle.
Details: Abipusis nukreipimas: 7 str. 3 d. siunčia į 12 str., o 12 str. 1 d. ( Europos darbo tarybų įstatymas) siunčia atgal į 7 str.
Reference: „12 straipsnyje“ at 7 str. 3 d.
The other provision (12 str. 1 d.): Centrinė vadovybė ir kito lygmens vadovybė darbuotojų atstovų reikalavimu ne vėliau kaip per 30 dienų privalo pateikti informaciją apie Europos Sąjungos įmonės ar Europos Sąjungos įmonių grupės struktūrą, šių įmonių teisinį statusą, atstovavimo tvarką, informaciją apie darbuotojų atstovus, kurie atstovaus įmonių arba jų kontroliuojamųjų įmonių darbuotojams sudarant Europos darbo tarybą, ir šio įstatymo 7 straipsnio nustatyta tvarka apskaičiuotus:
Adopted / register number of the citing law: Lietuvos Respublikos Europos darbo tarybų įstatymas
